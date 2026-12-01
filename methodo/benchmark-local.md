# Méthode de benchmark du marché local

## 1. Définir le marché
- **Requêtes cœur** (10–30) : `[métier] [ville]`, `[métier] près de moi`, `[service] [quartier]`,
  `meilleur [métier] [ville]`, `prix [service] [ville]`, `[produit] occasion [ville]`, etc.
- **Zone** : ville principale + communes de la zone de chalandise.
- **Prompts IA** (10–20) : « Quel est le meilleur [métier] à [ville] ? », « Où acheter/apprendre
  [X] à [ville] pour un débutant ? », « Compare [concurrent A] et [concurrent B] ».

## 2. Identifier les concurrents réels
- Concurrents **Local Pack/Maps** (top 3 sur les requêtes cœur, plusieurs points de la zone).
- Concurrents **organiques** (top 10) — y compris annuaires et plateformes (PagesJaunes,
  Superprof, Doctolib, Leboncoin, marketplaces) qui captent la demande.
- Concurrents **IA** : marques citées par ChatGPT/Perplexity/AI Overviews.
- Concurrents **Ads** : annonceurs sur les requêtes cœur (WebSearch + Centre de transparence
  publicitaire Google : adstransparency.google.com).

## 3. Grille de comparaison (une ligne par acteur)
| Indicateur | Client | Conc. A | Conc. B | Conc. C | Source |
|---|---|---|---|---|---|
| Note GBP / nb avis / avis 90 derniers jours | | | | | Maps |
| Catégorie principale GBP | | | | | GBP |
| Positions Local Pack (requêtes cœur) | | | | | SERP |
| Positions organiques (requêtes cœur) | | | | | SERP |
| Citée dans les réponses IA (x/20 prompts) | | | | | tests |
| Nb pages indexées / pages services | | | | | `site:` / crawl |
| Données structurées | | | | | audit_site.py |
| Performance mobile (LCP/INP) | | | | | PSI |
| Contenus différenciants (blog, vidéo, outils) | | | | | visite |
| Liens/mentions locales (presse, assos) | | | | | recherche |
| Présence Ads | | | | | SERP / Transparency |
| Offre / prix affichés / CTA | | | | | visite |

## 4. Analyse
- **Écarts bloquants** (le client est absent là où le marché se décide).
- **Avantages exploitables** (expertise, ancienneté, offre unique, histoire).
- **Espaces vides** : requêtes/intentions/formats que personne ne couvre bien → c'est là
  que se trouvent les pistes innovantes.
- **Effet plateforme** : si les annuaires/marketplaces dominent, stratégie double :
  être excellent *sur* ces plateformes ET construire l'actif propre.

## 5. Restitution
Tableau de comparaison + carte des forces + 3 conclusions maximum.
