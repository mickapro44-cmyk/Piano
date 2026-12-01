# Méthode d'audit SEO / GEO / SEA / Local — grille 100 points

> Objectif : un diagnostic **prouvé par les données**, comparé au marché local, débouchant sur
> un plan priorisé. Chaque constat = preuve (capture, URL, chiffre) + impact + recommandation.

## 0. Cadrage (avant toute analyse)
- Activité, offre phare, panier moyen / valeur d'un client (LTV), marge.
- Zone de chalandise (rayon, villes, quartiers), mobilité de la cible.
- Objectifs mesurables : appels, formulaires, RDV, ventes, visites magasin.
- Accès possibles : Search Console, GA4, GBP, Google Ads, Bing Webmaster Tools, CMS.
- Historique : refonte, migrations, chutes de trafic (croiser avec les dates des updates Google).
- **Vérifications légales systématiques** (leçon de l'audit renovfermetures.fr, 12/2026) :
  - Registre : `https://recherche-entreprises.api.gouv.fr/search?q=<nom>` → SIREN, date de création,
    reprise ou nouvelle entité, procédure collective (une liquidation de l'ancienne entité pollue
    les annuaires et les réponses IA).
  - RGE : `https://data.ademe.fr/data-fair/api/v1/datasets/6x4i1u8yqh1sfhis83l1gw6f/lines?q=<SIREN ou SIRET>`
    → toute mention « RGE » sur le site doit être prouvée (risque de pratique commerciale trompeuse).
  - Cohérence entre les mentions légales et le SIREN réel.

## 1. Technique & indexabilité — 20 pts
| Critère | Pts | Comment vérifier |
|---|---|---|
| HTTPS, redirections propres (http→https, www/non-www, 1 seul saut) | 2 | audit_site.py |
| robots.txt valide, ne bloque ni CSS/JS ni pages clés ; politique bots IA consciente (GPTBot, OAI-SearchBot, ChatGPT-User, PerplexityBot, ClaudeBot, Google-Extended) | 3 | robots.txt |
| Sitemap XML présent, déclaré, à jour, sans 3xx/4xx | 2 | sitemap |
| Indexation : pages clés indexées, pas de noindex/canonical erroné, pas de duplication | 4 | GSC / `site:` |
| Core Web Vitals mobile (LCP < 2,5 s, INP < 200 ms, CLS < 0,1) | 3 | PageSpeed Insights / CrUX |
| Rendu : contenu principal présent dans le HTML initial (pas dépendant du JS) — crucial pour les crawlers IA qui n'exécutent pas le JS | 3 | audit_site.py (ratio texte HTML brut) |
| Architecture : pages stratégiques à ≤ 3 clics, maillage interne, pas d'orphelines | 2 | crawl |
| Mobile, accessibilité de base (lang, alt, contrastes) | 1 | crawl |

## 2. Contenu & intention — 20 pts
| Critère | Pts |
|---|---|
| Une page dédiée par service/offre majeure et par intention (prix, avis, comparatif, "près de moi") | 5 |
| Title (≤ 60 car., mot-clé + ville + bénéfice), meta description incitative, H1 unique | 3 |
| Profondeur et utilité réelle (répond aux questions, prix, process, FAQ, objections) | 4 |
| E-E-A-T : auteur/équipe identifiés, preuves (diplômes, années, photos réelles, cas, chiffres) | 4 |
| Fraîcheur (dates, actus, événements), absence de contenu mince/dupliqué/IA générique | 2 |
| Médias originaux (photos, vidéos, audio) optimisés | 2 |

## 3. GEO — visibilité dans les moteurs de réponse IA — 15 pts
| Critère | Pts |
|---|---|
| Taux d'apparition de la marque sur 15–20 prompts métier locaux × ChatGPT, Gemini/AI Mode/Ask Maps, Perplexity, Le Chat (3 runs chacun — les réponses sont très volatiles) | 4 |
| Contenu citable : réponses directes en tête de section, chiffres concrets (prix, délais, résultats), sources ; pages ciblées par sous-question (fan-out) ; contenu dans le HTML sans JS | 4 |
| Entité cohérente : NAP identique, Bing Places (source ChatGPT/Copilot), Apple Business (Siri), PagesJaunes (app ChatGPT), Yelp/Facebook, `sameAs` | 3 |
| Mentions tierces : presse locale, YouTube, associations, comparatifs, avis multi-plateformes (corrélation mentions > liens) | 3 |
| Données structurées cohérentes (utiles pour Google/entités ; **aucun effet causal prouvé sur les citations IA** — ne pas survendre) | 1 |

> ⚠️ llms.txt : non noté (97 % jamais lus, Google ne l'utilise pas). Ne jamais le vendre comme levier.

## 4. SEO local — 25 pts
| Critère | Pts |
|---|---|
| GBP : revendiquée, catégorie principale optimale + secondaires, horaires, services/produits, attributs, description | 6 |
| Avis : volume, note, **récence**, vélocité, réponses du propriétaire, mots-clés dans les avis | 6 |
| Photos/vidéos GBP régulières, posts, Q&A/infos | 3 |
| Classement Local Pack sur la grille géographique (heatmap) vs concurrents | 4 |
| Citations NAP cohérentes (PagesJaunes, Apple, Bing, Waze, annuaires sectoriels) | 3 |
| Pages locales utiles (pas de doorways), liens locaux (presse, associations, partenaires) | 3 |

## 5. Autorité & marque — 10 pts
| Critère | Pts |
|---|---|
| Profil de liens : domaines référents pertinents/locaux vs concurrents, pas de toxiques | 4 |
| Demande de marque (recherches de marque, Trends), mentions non liées | 3 |
| Présence sociale/vidéo active et cohérente | 3 |

## 6. Conversion & mesure — 10 pts
| Critère | Pts |
|---|---|
| CTA clairs (appel, RDV, devis, essai), click-to-call mobile, formulaire court | 3 |
| Preuves sociales au-dessus de la ligne de flottaison, prix ou fourchettes | 2 |
| Tracking : GA4 + conversions clés, Consent Mode v2, appels suivis, GSC reliée | 3 |
| SEA : comptes existants, structure, conversions importées, termes de recherche, part d'impression | 2 |

**Lecture du score** : < 40 critique · 40–59 fragile · 60–74 correct · 75–89 solide · ≥ 90 leader.

## 7. Livrable
Utiliser `templates/rapport-audit.md`. Toujours : synthèse dirigeant (1 page), top 10 actions,
benchmark local, quick wins 30 j, plan 90 j, pistes innovantes, plan SEA, KPI et tableau de suivi.
