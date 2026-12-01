#!/usr/bin/env python3
"""Audit technique / on-page / GEO d'un site.

Usage :
    python3 tools/audit_site.py https://www.exemple.fr [--max-pages 60] [--out audits]

Produit audits/<domaine>/crawl.json et audits/<domaine>/resume.md
Vérifie : redirections, robots.txt (dont bots IA), sitemap, llms.txt, statut des pages,
title/meta/H1/canonical/noindex, données structurées JSON-LD, texte présent dans le HTML brut
(lisible par les crawlers IA sans JS), images sans alt, liens, téléphone/NAP, temps de réponse.
"""
import argparse
import json
import re
import sys
import time
from collections import Counter, deque
from pathlib import Path
from urllib.parse import urljoin, urlparse, urldefrag

import requests
from bs4 import BeautifulSoup

UA = "Mozilla/5.0 (compatible; SiteAudit/1.0)"
AI_BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "Perplexity-User",
           "ClaudeBot", "Claude-SearchBot", "Claude-User", "Google-Extended", "Applebot-Extended",
           "CCBot", "Bytespider", "meta-externalagent", "MistralAI-User", "Bingbot", "Googlebot"]
PHONE_RE = re.compile(r"(?:\+33\s?|0)[1-9](?:[\s.\-]?\d{2}){4}")
SKIP_EXT = re.compile(r"\.(jpg|jpeg|png|gif|webp|svg|pdf|zip|mp3|mp4|avi|mov|css|js|ico|xml|doc|docx)$", re.I)

session = requests.Session()
session.headers.update({"User-Agent": UA, "Accept-Language": "fr-FR,fr;q=0.9"})


def get(url, **kw):
    t0 = time.time()
    try:
        r = session.get(url, timeout=20, **kw)
        return r, round(time.time() - t0, 2)
    except requests.RequestException as e:
        return e, round(time.time() - t0, 2)


def parse_robots(text):
    """Retourne {user-agent: [(directive, valeur)]} simplifié."""
    groups, current, last_was_ua = {}, [], False
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if ":" not in line:
            continue
        k, v = [x.strip() for x in line.split(":", 1)]
        k = k.lower()
        if k == "user-agent":
            if not last_was_ua:
                current = []
            current.append(v)
            groups.setdefault(v, [])
            last_was_ua = True
        else:
            last_was_ua = False
            for ua in current:
                groups.setdefault(ua, []).append((k, v))
    return groups


def bot_status(groups, bot):
    rules = groups.get(bot)
    src = bot
    if rules is None:
        rules, src = groups.get("*", []), "*"
    disallow_all = any(k == "disallow" and v == "/" for k, v in rules)
    return {"regle_appliquee": src, "bloque_tout": disallow_all}


def jsonld_types(soup):
    types = []
    for s in soup.find_all("script", type="application/ld+json"):
        try:
            data = json.loads(s.string or "")
        except (json.JSONDecodeError, TypeError):
            types.append("JSON-LD_INVALIDE")
            continue
        stack = [data]
        while stack:
            d = stack.pop()
            if isinstance(d, list):
                stack.extend(d)
            elif isinstance(d, dict):
                t = d.get("@type")
                if t:
                    types.extend(t if isinstance(t, list) else [t])
                stack.extend(v for v in d.values() if isinstance(v, (dict, list)))
    return types


def analyse_page(url, html):
    soup = BeautifulSoup(html, "lxml")
    title = (soup.title.string or "").strip() if soup.title else ""
    md = soup.find("meta", attrs={"name": re.compile("^description$", re.I)})
    robots = soup.find("meta", attrs={"name": re.compile("^robots$", re.I)})
    canon = soup.find("link", rel=lambda v: v and "canonical" in v)
    h1 = [h.get_text(" ", strip=True) for h in soup.find_all("h1")]
    h2 = [h.get_text(" ", strip=True) for h in soup.find_all("h2")]
    imgs = soup.find_all("img")
    types = jsonld_types(soup)
    has_microdata = bool(soup.find(attrs={"itemtype": True}))
    for t in soup(["script", "style", "noscript"]):
        t.decompose()
    text = soup.get_text(" ", strip=True)
    links = [urldefrag(urljoin(url, a["href"]))[0] for a in soup.find_all("a", href=True)]
    return {
        "title": title, "title_len": len(title),
        "meta_description": (md.get("content", "").strip() if md else ""),
        "meta_robots": robots.get("content", "") if robots else "",
        "canonical": canon.get("href", "") if canon else "",
        "h1": h1, "h2": h2[:15],
        "mots_html_brut": len(text.split()),
        "jsonld_types": types, "microdata": has_microdata,
        "images": len(imgs), "images_sans_alt": sum(1 for i in imgs if not i.get("alt")),
        "telephones": sorted(set(PHONE_RE.findall(text)))[:5],
        "lien_tel": any(l.startswith("tel:") for l in links),
        "faq_detectee": bool(re.search(r"\b(FAQ|questions fréquentes)\b", text, re.I)),
        "lang": (BeautifulSoup(html, "lxml").html or {}).get("lang", "") if html else "",
        "_links": links,
    }


def crawl(start, max_pages):
    host = urlparse(start).netloc.replace("www.", "")
    seen, finals, queue, pages = set(), set(), deque([(start, 0)]), []
    while queue and len(pages) < max_pages:
        url, depth = queue.popleft()
        if url in seen:
            continue
        seen.add(url)
        r, dt = get(url, allow_redirects=True)
        if isinstance(r, Exception):
            pages.append({"url": url, "erreur": str(r)[:200]})
            continue
        final = r.url.rstrip("/")
        entry = {"url": url, "url_finale": r.url, "statut": r.status_code, "temps_s": dt,
                 "redirections": len(r.history), "profondeur": depth,
                 "x_robots_tag": r.headers.get("X-Robots-Tag", "")}
        if final in finals:
            # Redirection interne vers une page déjà analysée : on la signale sans la recompter
            entry["doublon_de"] = r.url
            pages.append(entry)
            continue
        finals.add(final)
        if r.status_code == 200 and "html" in r.headers.get("Content-Type", ""):
            info = analyse_page(r.url, r.text)
            for l in info.pop("_links"):
                p = urlparse(l)
                if p.scheme in ("http", "https") and p.netloc.replace("www.", "") == host \
                        and not SKIP_EXT.search(p.path) and l not in seen:
                    queue.append((l.split("?")[0], depth + 1))
            entry.update(info)
        pages.append(entry)
    return pages


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--max-pages", type=int, default=60)
    ap.add_argument("--out", default="audits")
    a = ap.parse_args()
    start = a.url if a.url.startswith("http") else "https://" + a.url
    p = urlparse(start)
    root = f"{p.scheme}://{p.netloc}"
    domain = p.netloc.replace("www.", "")
    out = Path(a.out) / domain
    out.mkdir(parents=True, exist_ok=True)

    report = {"site": start, "date": time.strftime("%Y-%m-%d")}
    # Redirections http -> https
    r, _ = get(f"http://{p.netloc}", allow_redirects=True)
    report["http_vers_https"] = (not isinstance(r, Exception)) and r.url.startswith("https")
    # robots.txt
    r, _ = get(root + "/robots.txt")
    robots_txt = r.text if not isinstance(r, Exception) and r.status_code == 200 else ""
    groups = parse_robots(robots_txt)
    report["robots_txt_present"] = bool(robots_txt)
    report["bots"] = {b: bot_status(groups, b) for b in AI_BOTS}
    sitemaps = re.findall(r"(?im)^\s*sitemap:\s*(\S+)", robots_txt) or [root + "/sitemap.xml"]
    # sitemap
    sm = []
    for s in sitemaps[:3]:
        r, _ = get(s)
        if not isinstance(r, Exception) and r.status_code == 200:
            locs = re.findall(r"<loc>\s*([^<]+?)\s*</loc>", r.text)
            sm.append({"url": s, "nb_loc": len(locs), "index": "<sitemapindex" in r.text})
        else:
            sm.append({"url": s, "statut": getattr(r, "status_code", str(r)[:80])})
    report["sitemaps"] = sm
    # llms.txt
    r, _ = get(root + "/llms.txt")
    report["llms_txt"] = (not isinstance(r, Exception)) and r.status_code == 200 \
        and "html" not in r.headers.get("Content-Type", "")

    pages = crawl(start, a.max_pages)
    report["pages"] = pages
    ok = [x for x in pages if x.get("statut") == 200 and "title" in x]
    titles = Counter(x["title"] for x in ok)
    report["synthese"] = {
        "pages_crawlees": len(pages),
        "pages_html_200": len(ok),
        "erreurs_4xx_5xx": [x["url"] for x in pages if x.get("statut", 0) >= 400],
        "pages_redirigees": [x["url"] for x in pages if x.get("redirections")],
        "noindex": [x["url"] for x in ok if "noindex" in (x["meta_robots"] + x.get("x_robots_tag", "")).lower()],
        "sans_title": [x["url"] for x in ok if not x["title"]],
        "title_trop_long": [x["url"] for x in ok if x["title_len"] > 60],
        "titles_dupliques": [t for t, c in titles.items() if c > 1 and t],
        "sans_meta_description": [x["url"] for x in ok if not x["meta_description"]],
        "h1_absent_ou_multiple": [x["url"] for x in ok if len(x["h1"]) != 1],
        "contenu_mince_<300_mots": [x["url"] for x in ok if x["mots_html_brut"] < 300],
        "sans_donnees_structurees": [x["url"] for x in ok if not x["jsonld_types"] and not x["microdata"]],
        "types_schema": Counter(t for x in ok for t in x["jsonld_types"]).most_common(),
        "images_sans_alt": sum(x["images_sans_alt"] for x in ok),
        "telephones_trouves": sorted({t for x in ok for t in x["telephones"]}),
        "pages_avec_lien_tel": sum(1 for x in ok if x["lien_tel"]),
        "temps_moyen_s": round(sum(x["temps_s"] for x in ok) / max(len(ok), 1), 2),
        "profondeur_max": max((x["profondeur"] for x in ok), default=0),
    }
    (out / "crawl.json").write_text(json.dumps(report, ensure_ascii=False, indent=2))

    s = report["synthese"]
    blocked = [b for b, v in report["bots"].items() if v["bloque_tout"]]
    md = [f"# Résumé crawl — {domain} ({report['date']})", "",
          f"- HTTP→HTTPS : {'oui' if report['http_vers_https'] else 'NON'}",
          f"- robots.txt : {'présent' if report['robots_txt_present'] else 'ABSENT'} · bots bloqués : {', '.join(blocked) or 'aucun'}",
          f"- Sitemaps : {sm}", f"- llms.txt : {'oui' if report['llms_txt'] else 'non'}",
          f"- Pages crawlées : {s['pages_crawlees']} (HTML 200 : {s['pages_html_200']}) · profondeur max {s['profondeur_max']} · temps moyen {s['temps_moyen_s']} s",
          f"- Types schema : {s['types_schema'] or 'AUCUN'}",
          f"- Téléphones : {s['telephones_trouves']} · pages avec lien tel: {s['pages_avec_lien_tel']}",
          f"- Images sans alt : {s['images_sans_alt']}", ""]
    for k in ["erreurs_4xx_5xx", "pages_redirigees", "noindex", "sans_title", "title_trop_long",
              "titles_dupliques", "sans_meta_description", "h1_absent_ou_multiple",
              "contenu_mince_<300_mots", "sans_donnees_structurees"]:
        md.append(f"## {k} ({len(s[k])})")
        md += [f"- {u}" for u in s[k][:25]] + [""]
    md.append("## Pages")
    md.append("| URL | Statut | Title | H1 | Mots | Schema |")
    md.append("|---|---|---|---|---|---|")
    for x in ok:
        md.append(f"| {x['url']} | {x['statut']} | {x['title'][:60]} | {' / '.join(x['h1'])[:50]} | {x['mots_html_brut']} | {', '.join(x['jsonld_types'])[:50]} |")
    (out / "resume.md").write_text("\n".join(md))
    print("\n".join(md[:12]))
    print(f"\n→ {out}/crawl.json et {out}/resume.md")


if __name__ == "__main__":
    sys.exit(main())
