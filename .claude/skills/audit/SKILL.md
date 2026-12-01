---
name: audit
description: Audit SEO/GEO/SEA/local complet d'un site web, comparé à son marché local, avec plan d'action priorisé et pistes innovantes. Utiliser quand l'utilisateur demande d'auditer, analyser, étudier ou diagnostiquer un site.
argument-hint: <url> [ville] [activité]
---

# Audit complet de site : $ARGUMENTS

Lis d'abord `CLAUDE.md`, `methodo/audit-site.md`, `methodo/benchmark-local.md`,
`methodo/pistes-innovantes.md` et les fichiers `knowledge/` pertinents.

## Étapes
1. **Cadrage** : déduis activité, zone et cible depuis le site ; liste les hypothèses.
   Pose au maximum 3 questions à l'utilisateur seulement si elles changent le diagnostic
   (objectif business, budget Ads, accès GSC/GA4/GBP).
2. **Crawl** : `python3 tools/audit_site.py <url> --max-pages 80`, puis lis
   `audits/<domaine>/resume.md`. Ouvre les pages clés (accueil, services, contact, tarifs) pour
   juger le contenu, la proposition de valeur, les preuves et les CTA.
3. **SERP réelles** (WebSearch) : 10–20 requêtes cœur locales → qui ressort en organique,
   annuaires/plateformes, présence du client.
4. **Local** : fiche GBP (note, nb avis, catégorie, photos), PagesJaunes, Apple, Bing, Yelp,
   Facebook ; cohérence NAP.
5. **GEO** : formule 15–20 prompts locaux ; teste ce qui est testable via WebSearch/Perplexity
   (`api.perplexity.ai` est connecté) et note les sources citées. Indique clairement ce qui n'a
   pas pu être testé et le protocole pour que l'utilisateur le fasse.
6. **Benchmark** : 3–5 concurrents réels → grille de `methodo/benchmark-local.md`
   (lance `tools/audit_site.py` sur chacun si utile).
7. **Scoring** sur 100 avec la grille ; chaque constat = preuve + impact + reco.
8. **Plan** : top 10 actions (impact × effort × délai × KPI), quick wins 30 j, chantiers 90 j,
   ≥ 3 pistes innovantes, plan SEA chiffré si pertinent.
9. **Livrable** : `templates/rapport-audit.md` → `audits/<domaine>/rapport.md`.
   Résume en chat : score, 3 freins, 3 leviers, chemin du rapport.

Règles : ne rien inventer (note GBP, positions, volumes) ; signaler ✅/🧪/💭 ; dater ;
revérifier par WebSearch toute info `knowledge/` sensible au temps.
