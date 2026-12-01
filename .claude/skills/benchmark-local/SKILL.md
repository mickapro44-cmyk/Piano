---
name: benchmark-local
description: Cartographie concurrentielle d'un marché local (Local Pack, organique, IA, Ads) pour une activité dans une ville. Utiliser pour comparer un site à ses concurrents locaux ou étudier un marché local.
argument-hint: <activité> <ville> [url client]
---

# Benchmark marché local : $ARGUMENTS

Suis `methodo/benchmark-local.md` et appuie-toi sur `knowledge/04-seo-local-2026.md` et
`knowledge/02-geo-2026.md`.

1. Liste 15–25 requêtes cœur (transactionnelles, « près de moi », prix, meilleur, quartiers)
   et 10–20 prompts IA.
2. WebSearch sur chaque requête → concurrents récurrents, plateformes/annuaires dominants.
3. Pour 3–5 concurrents : site (`python3 tools/audit_site.py`), GBP (note, avis, catégorie),
   contenus différenciants, présence Ads (Ads Transparency Center), mentions presse.
4. Remplis la grille comparative ; identifie écarts bloquants, avantages, **espaces vides**.
5. Sauve dans `audits/benchmark-<activite>-<ville>.md` et résume les 3 conclusions clés en chat.

Ne jamais inventer de chiffres : écrire « non vérifié » si une donnée n'est pas accessible.
