#!/usr/bin/env python3
"""Relevé GEO : interroge des moteurs de réponse IA avec des prompts métier et mesure
le taux d'apparition d'une marque et les domaines cités.

Usage :
    python3 tools/geo_probe.py --brand "Nom Marque" --domain exemple.fr \
        --prompts audits/exemple.fr/prompts.txt --runs 3 --city Nantes \
        [--engines perplexity,openai] [--openai-model gpt-4.1-mini]

prompts.txt : un prompt par ligne (lignes vides et # ignorées).
Les clés API sont injectées par le proxy de la session (aucune clé dans le code).
Sorties : audits/<domaine>/geo-<date>.json et .md

Rappel méthodo (knowledge/02-geo-2026.md) : les réponses IA sont très volatiles →
on mesure une FRÉQUENCE d'apparition sur plusieurs runs, jamais une « position ».
"""
import argparse
import json
import os
import re
import time
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlparse

import requests

DUMMY = "Bearer proxy-injected"  # remplacé par le proxy


def ask_perplexity(prompt, model="sonar"):
    r = requests.post("https://api.perplexity.ai/chat/completions",
                      headers={"Authorization": DUMMY, "Content-Type": "application/json"},
                      json={"model": model, "messages": [{"role": "user", "content": prompt}]},
                      timeout=90)
    r.raise_for_status()
    d = r.json()
    text = d["choices"][0]["message"]["content"]
    urls = d.get("citations") or [s.get("url") for s in d.get("search_results", []) if s.get("url")]
    return text, urls


def ask_openai(prompt, model, city=None):
    tool = {"type": "web_search"}
    if city:
        tool["user_location"] = {"type": "approximate", "country": "FR", "city": city}
    r = requests.post("https://api.openai.com/v1/responses",
                      headers={"Authorization": DUMMY, "Content-Type": "application/json"},
                      json={"model": model, "input": prompt, "tools": [tool]}, timeout=120)
    r.raise_for_status()
    d = r.json()
    text, urls = "", []
    for item in d.get("output", []):
        for c in item.get("content", []) or []:
            if c.get("type") == "output_text":
                text += c.get("text", "")
                urls += [a.get("url") for a in c.get("annotations", []) if a.get("url")]
    return text, urls


def dom(u):
    return urlparse(u).netloc.replace("www.", "") if u else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--brand", required=True, help="Nom(s) de marque, séparés par |")
    ap.add_argument("--domain", required=True)
    ap.add_argument("--prompts", required=True)
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--city")
    ap.add_argument("--engines", default="perplexity,openai")
    ap.add_argument("--openai-model", default=os.environ.get("GEO_OPENAI_MODEL", "gpt-4.1-mini"))
    ap.add_argument("--competitors", default="", help="Noms concurrents séparés par |")
    ap.add_argument("--out", default="audits")
    a = ap.parse_args()

    prompts = [l.strip() for l in Path(a.prompts).read_text().splitlines()
               if l.strip() and not l.startswith("#")]
    brand_re = re.compile("|".join(re.escape(b.strip()) for b in a.brand.split("|")), re.I)
    comps = [c.strip() for c in a.competitors.split("|") if c.strip()]
    target = a.domain.replace("www.", "")
    engines = [e.strip() for e in a.engines.split(",")]

    rows, cited = [], defaultdict(Counter)
    for p in prompts:
        for e in engines:
            for run in range(a.runs):
                try:
                    text, urls = ask_perplexity(p) if e == "perplexity" else ask_openai(p, a.openai_model, a.city)
                    err = None
                except Exception as ex:  # noqa: BLE001
                    text, urls, err = "", [], str(ex)[:200]
                doms = [dom(u) for u in urls if u]
                cited[e].update(set(doms))
                rows.append({"prompt": p, "moteur": e, "run": run + 1, "erreur": err,
                             "marque_citee": bool(brand_re.search(text)),
                             "domaine_cite": target in doms,
                             "concurrents": [c for c in comps if re.search(re.escape(c), text, re.I)],
                             "domaines": doms, "reponse": text[:1500]})
                time.sleep(1)

    out = Path(a.out) / target
    out.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y-%m-%d")
    (out / f"geo-{stamp}.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2))

    md = [f"# Relevé GEO — {a.brand} ({target}) — {stamp}", "",
          f"{len(prompts)} prompts × {len(engines)} moteurs × {a.runs} runs", ""]
    md += ["| Moteur | Réponses OK | Marque citée | Domaine cité en source |", "|---|---|---|---|"]
    for e in engines:
        ok = [r for r in rows if r["moteur"] == e and not r["erreur"]]
        n = max(len(ok), 1)
        md.append(f"| {e} | {len(ok)} | {sum(r['marque_citee'] for r in ok) / n:.0%} | "
                  f"{sum(r['domaine_cite'] for r in ok) / n:.0%} |")
    if comps:
        md += ["", "## Part de voix concurrents (mentions dans les réponses)"]
        allc = Counter(c for r in rows for c in r["concurrents"])
        md += [f"- {c} : {allc.get(c, 0)}" for c in comps]
    md += ["", "## Par prompt"]
    for p in prompts:
        pr = [r for r in rows if r["prompt"] == p and not r["erreur"]]
        md.append(f"- **{p}** → marque {sum(r['marque_citee'] for r in pr)}/{len(pr)}")
    for e in engines:
        md += ["", f"## Domaines les plus cités — {e}"]
        md += [f"- {d} ({c})" for d, c in cited[e].most_common(20)]
    errs = [r for r in rows if r["erreur"]]
    if errs:
        md += ["", f"## Erreurs ({len(errs)})", f"- {errs[0]['moteur']}: {errs[0]['erreur']}"]
    (out / f"geo-{stamp}.md").write_text("\n".join(md))
    print("\n".join(md[:12]))
    print(f"\n→ {out}/geo-{stamp}.md")


if __name__ == "__main__":
    main()
