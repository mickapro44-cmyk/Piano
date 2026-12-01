# Audit SEO · GEO · SEA · Local — Rénov'Fermetures
*https://www.renovfermetures.fr · Menuiserie extérieure (fenêtres, volets, portes, portails, pergolas, stores) · Angers + 40 km · Audit du 1er décembre 2026*
*Objectif fixé : **plus d'appels et de demandes de devis via le site.***

> Périmètre des données : crawl complet du site (21 pages), registre des entreprises (API recherche-entreprises), annuaire RGE officiel ADEME, recherches Google/annuaires, crawl de 2 concurrents.
> **Non accessibles** : Search Console, GA4/GTM (contenu du conteneur), fiche Google Business Profile en direct, PageSpeed (domaine bloqué). Les points qui en dépendent sont marqués « à vérifier ».

---

## 1. Synthèse dirigeant

**Score estimé : 49/100 — fragile** (Technique 15/20 · Contenu 13/20 · GEO 5/15 · Local 9/25 · Autorité 3/10 · Conversion 4/10)

Le site est **propre techniquement et bien rédigé** (pages services de 1 000–1 600 mots, schema riche, HTML rapide). Le problème n'est pas le site en lui-même : c'est **la confiance et le chemin vers l'appel/le devis**.

**Les 3 freins principaux**
1. 🔴 **Risque de confiance lié à la reprise.** L'ancienne société RENOV'FERMETURES (SIREN 413 501 255, créée en 1997) fait l'objet d'une procédure collective (liquidation judiciaire du 23/12/2025 relayée par les annuaires). L'activité est exploitée depuis 2025 par **OUVERTURE SYSTEM ANGERS** (SIREN 101 481 430). Résultat : certains annuaires indiquent l'établissement « probablement fermé définitivement », et **les moteurs IA associent déjà la marque à une liquidation** (constaté lors de nos recherches). Un prospect qui vérifie avant d'appeler… n'appelle pas.
2. 🔴 **Mention « Certifié RGE » non vérifiable.** Ni OUVERTURE SYSTEM ANGERS ni l'ancienne société n'apparaissent dans l'annuaire RGE officiel de l'ADEME (vérifié le 01/12/2026 par SIREN). Or le site affiche « Certifié RGE + Garantie » sur toutes les pages, et le schema indique « certifiée Qualibat et RGE ». **Risque juridique** (pratique commerciale trompeuse, art. L121-2 du Code de la consommation) **et commercial** (un client qui vise MaPrimeRénov'/CEE découvrira l'écart).
3. 🔴 **Le chemin vers la conversion fuit.** Le numéro fixe en en-tête (02 41 27 30 30) **n'est pas cliquable** (il renvoie vers /contact/), « Contactez-nous au 06 08… » renvoie aussi vers /contact/ au lieu de lancer l'appel, **un 3e numéro (02 28 30 11 64) apparaît sur la page Fenêtres** — la page la plus stratégique —, et **aucune page service ne contient de formulaire** : tout passe par /contact/ (7 champs).

**Les 3 leviers à plus fort potentiel**
1. **Avis Google** : 4,3/5 sur ~9 avis (donnée annuaire, à confirmer sur la fiche) contre 4,9/132 (ACB Portes et Fenêtres), 5/74 (Epure Ouverture), 4,8/51 (Lorenove), 4,6/336 (Komilfo, PagesJaunes). C'est le premier facteur de choix et de classement dans Maps.
2. **Conversion sur chaque page service** : formulaire court intégré + barre d'appel mobile + numéro unique cliquable.
3. **Réalisations = preuves locales** : les 9 chantiers montrés en vignettes sur l'accueil deviennent des pages (commune, produit, avant/après, délai, fourchette de budget, avis du client). Les concurrents ont 167 (ACB) et 201 (Ateliers Michel) URLs contre 20 ici.

**Gain attendu** : sans accès à GA4/GSC, impossible de chiffrer la base actuelle. Hypothèse de travail à valider : les correctifs de conversion (semaines 1–2) augmentent le taux de contact du trafic existant ; les avis et les réalisations augmentent le trafic Maps/organique à 3–6 mois. Le suivi mis en place en semaine 1 donnera la base de référence.

---

## 2. Le marché local (Angers, menuiserie extérieure)

| Acteur | Note Google / avis* | Site (URLs) | Points forts constatés |
|---|---|---|---|
| **Rénov'Fermetures** | 4,3 / ~9 | 20 | Showroom, 1997, gamme large, pages services longues |
| ACB Portes et Fenêtres (St-Barthélemy) | 4,9 / 124–132 | ~167 | Formulaire sur les pages services, schema HomeAndConstructionBusiness, page Somfy |
| Epure Ouverture | 5 / 74 (affiché) | n.c. | Avis mis en avant, pages par produit |
| Lorenove Angers | 4,8 / 51 | réseau national | Marque nationale + agence locale |
| Fenêtrier de l'Anjou | 4,6 / 54 | n.c. | Réseau Decostory |
| Komilfo (Beaucouzé) | 4,6 / 336 (PagesJaunes) | réseau | Volume d'avis massif, pergolas/stores |
| Les Ateliers Michel (Solabaie) | 4,9 / 10 | ~201 | Blog/articles, schema Article/Person |
| Fenêtres d'Anjou (Janneau) | n.c. | réseau | Fabricant local, garantie 20 ans |
| Fenêtres sur Loir | n.c. | n.c. | RGE Qualibat depuis 2003, aides MaPrimeRénov' expliquées |

*Notes relevées sur annuaires/sites le 01/12/2026, à confirmer sur Google Maps.

**Conclusions**
1. Le marché est **saturé d'acteurs bien notés** : avec 9 avis, Rénov'Fermetures est invisible dans la comparaison que font les prospects (et les IA, qui reprennent ces notes).
2. **Personne n'affiche de prix** sur les pages fenêtres analysées (0 montant en € chez les 4 sites testés) → espace vide à occuper.
3. Les concurrents qui gagnent produisent **du volume de preuves** (pages, avis, réalisations), pas forcément de meilleurs textes.

---

## 3. Diagnostic détaillé

### 3.1 Technique (15/20)
- 🟢 WordPress 7.1 + Elementor 4.4 (thème Hello), hébergement o2switch, temps de réponse moyen 0,87 s, robots.txt correct (aucun bot IA bloqué), sitemap présent, 0 erreur 4xx/5xx, 1 seul H1 par page (sauf mentions légales).
- 🟠 **Liens internes vers des URLs redirigées** : le menu pointe vers `/fenetres-sur-mesure-en-pvc-a-angers/`, `/volets-roulants-sur-mesure/`… qui redirigent (301) vers les URLs hiérarchiques. → Mettre les URLs finales dans le menu et les liens.
- 🟠 `/maintenance-temporaire/` est dans le sitemap → la retirer (noindex ou suppression).
- 🟠 Page de pièce jointe indexable `/store-banne-clair-2-a-nort-sur-erdre-webp/` → désactiver les pages de médias (Yoast/Rank Math : « rediriger les attachements »).
- 🟠 70 images sans attribut `alt` (sur 26 pages crawlées).
- 🟠 HTML de 253 Ko sur l'accueil (Elementor) → vérifier les Core Web Vitals mobiles (INP/LCP) dans PageSpeed Insights / Search Console.
- ⚪ Redirection http→https : non vérifiable depuis notre environnement, à contrôler.

### 3.2 Contenu (13/20)
- 🟢 Une page par famille de produits + sous-pages matériaux (PVC, alu, bois, polymère), FAQ, zone citée (Avrillé, Trélazé, Bouchemaine, Beaucouzé, St-Barthélemy).
- 🔴 **Aucun prix, aucune fourchette** — c'est la première question des prospects et le contenu le plus cité par les IA.
- 🔴 **Réalisations non exploitées** : 9 vignettes (Avrillé, Rochefort-sur-Loire, Angers…) sans page dédiée.
- 🟠 Aucune page « aides / financement / TVA » (à rédiger seulement après clarification du RGE).
- 🟠 Pas de contenu « réparation/dépannage » hors page SAV, alors que des concurrents captent « réparation volet roulant Angers ».
- 🟠 Allégations à étayer : « Fabrication 100 % française » (citer les fabricants, ex. Armen mentionné dans un avis), « Garantie » (laquelle, combien d'années, quel assureur décennal ?).

### 3.3 GEO — visibilité dans les IA (5/15)
- 🔴 Les IA trouvent d'abord **la liquidation de l'ancienne entité** et des fiches « fermé » → elles ne recommandent pas l'entreprise, voire la déconseillent.
- 🔴 La marque n'apparaît pas dans les réponses de type « quelle entreprise choisir pour changer ses fenêtres à Angers » (ACB, Epure, Lorenove, Fenêtrier de l'Anjou, Windo, Ateliers Michel ressortent).
- 🟢 Schema Organization + Service + FAQPage + PostalAddress présent, contenu lisible sans JavaScript.
- 🟠 Type schema générique (`Organization`) au lieu de `HomeAndConstructionBusiness`, sans horaires, sans géolocalisation, sans `sameAs`.

### 3.4 SEO local (9/25)
- 🔴 **NAP incohérent** : 3 numéros sur le site (02 41 27 30 30 en en-tête, 06 08 42 37 21 en lien d'appel et dans le schema, 02 28 30 11 64 sur la page Fenêtres) ; adresse « 7 rue Vaucanson » sur Facebook et certains annuaires contre « 10 rue Vaucanson » ailleurs.
- 🔴 Annuaires obsolètes ou négatifs : 123pages « probablement fermé définitivement », PagesJaunes 5/5 sur 17 avis datant de 2017–2020.
- 🔴 Volume et récence des avis très faibles (≈9 avis Google ; 74 % des consommateurs ne regardent que les avis des 3 derniers mois — BrightLocal 2026).
- ⚪ Fiche Google Business Profile à contrôler : propriétaire = nouvelle société ? statut « ouvert » ? catégorie principale (« Entreprise de fenêtres » / « Installateur de fenêtres ») ? horaires lun–sam 9h–18h ? photos récentes ?

### 3.5 Autorité (3/10)
- Peu de mentions tierces récentes ; aucune présence presse locale ou partenaire identifiée ; Facebook seulement.

### 3.6 Conversion & mesure (4/10)
- 🔴 En-tête : « 02 41 27 30 30 » → lien vers /contact/ (pas `tel:`).
- 🔴 « Contactez-nous au 06 08 42 37 21 » → lien vers /contact/ (pas `tel:`).
- 🔴 Page Fenêtres : « Contactez-nous au 02 28 30 11 64 » — numéro étranger à l'entreprise (indicatif 02 28 = Loire-Atlantique), probablement un copier-coller.
- 🔴 0 formulaire sur les 17 pages services ; formulaire unique sur /contact/ avec 7 champs (prénom, nom, ville, téléphone, e-mail, type de projet, message).
- 🟢 Promesse forte : « Devis gratuit, retour sous 48 h », showroom, 5 étapes d'accompagnement, Microsoft Clarity installé (enregistrements de sessions disponibles).
- ⚪ GTM (GTM-T5QX9X4M) + Site Kit + CookieAdmin présents ; **à vérifier** : événements « clic tel », « envoi formulaire », Consent Mode v2, conversions importées dans Google Ads.

---

## 4. Plan d'action priorisé (objectif : appels + devis)

| # | Action | Levier | Impact | Effort | Délai | KPI |
|---|---|---|---|---|---|---|
| 1 | **Clarifier le RGE** : si la qualification n'est pas au nom d'OUVERTURE SYSTEM ANGERS, retirer immédiatement « Certifié RGE » (site + schema) ; lancer la demande Qualibat RGE pour la nouvelle société ; réafficher avec le n° de certificat une fois obtenue | Confiance / légal | Très fort | Faible | 24 h | Mention conforme |
| 2 | **Numéro unique, cliquable partout** : choisir LE numéro (idéalement le fixe historique 02 41 27 30 30 s'il est actif, sinon le 06), `tel:` en en-tête + boutons, supprimer le 02 28 30 11 64, aligner schema/GBP/annuaires | Conversion / NAP | Très fort | Faible | 1 j | Clics tel |
| 3 | **Mesure** : événements GTM `clic_tel`, `clic_mail`, `envoi_formulaire` → GA4 (conversions clés) ; vérifier Consent Mode v2 dans CookieAdmin ; suivi des appels (numéro de suivi ou « appels depuis GBP ») | Pilotage | Fort | Faible | 2 j | Base de référence |
| 4 | **Formulaire court sur chaque page service** (4 champs : prénom, téléphone, commune, projet pré-rempli selon la page + photo facultative) + texte « Rappel sous 24 h ouvrées » | Conversion | Très fort | Moyen | 1 sem. | Demandes de devis |
| 5 | **Barre d'action mobile fixe** : [📞 Appeler] [📝 Devis gratuit] (+ WhatsApp si l'équipe peut répondre) | Conversion | Fort | Faible | 2 j | Clics tel mobile |
| 6 | **Page « Qui sommes-nous / la reprise »** : nouvelle direction (Sébastien Bretaud) depuis 2025, même adresse, même savoir-faire, équipe, ce qui est garanti (assurance décennale de la nouvelle société, SAV, clients de l'ancienne entité) → lien depuis l'accueil et la page SAV | Confiance / GEO | Fort | Faible | 1 sem. | Taux de contact, réponses IA |
| 7 | **Campagne d'avis Google** : demander l'avis à chaque fin de chantier (SMS + QR code sur la facture et le PV de réception), répondre à tous ; objectif +6 à 10 avis/mois ; afficher la note réelle sur le site (widget à jour) | Local / confiance | Très fort | Faible | Démarre S1 | Avis/mois, note |
| 8 | **Nettoyage local** : GBP (propriété, statut ouvert, catégories, horaires, photos, produits), PagesJaunes, Facebook (10 rue Vaucanson), 123pages (faire retirer « fermé »), Bing Places, Apple Business | Local / GEO | Fort | Faible | 2 sem. | Cohérence NAP |
| 9 | **Réalisations en pages** : 1 page par chantier (commune, produit, matériau, avant/après, délai, fourchette, avis du client) ; 2 par mois minimum | SEO local / GEO / confiance | Fort | Moyen | 30–90 j | Trafic, leads |
| 10 | **Pages « Prix »** : « Prix d'une fenêtre posée à Angers en 2026 », « Prix pergola bioclimatique », « Prix porte de garage », avec fourchettes réelles et facteurs de prix | SEO / GEO / conversion | Fort | Moyen | 30–60 j | Positions, leads |

### Quick wins (≤ 30 jours) — techniques, pour le webmaster
- Remplacer les liens `href="/contact/"` des numéros par `href="tel:+33241273030"` (ou le numéro retenu) dans l'en-tête Elementor et les CTA « Contactez-nous au… ».
- Corriger « 02 28 30 11 64 » sur `/fenetres-sur-mesure-a-angers/`.
- Widget « Formulaire » Elementor Pro en *template global*, inséré sous le hero et en fin de chaque page service ; champ caché « page d'origine ».
- Section mobile fixe (Elementor : position fixe en bas, visible < 768 px).
- Menu : liens vers les URLs finales (supprimer les redirections internes).
- Retirer `/maintenance-temporaire/` du sitemap, rediriger les pages de pièces jointes.
- Remplir les `alt` des 70 images (produit + matériau + commune).
- Schema : `@type` `HomeAndConstructionBusiness`, `telephone` unique, `openingHours` « Mo-Sa 09:00-18:00 », `geo`, `areaServed` (communes), `sameAs` (Facebook, PagesJaunes, GBP) ; supprimer « RGE » tant que non prouvé.

### Chantiers (30–90 jours)
- Pages Réalisations (modèle Elementor unique + type de contenu dédié) et pages Prix.
- Page « Dépannage / réparation volets roulants et portes de garage » (requêtes urgentes = appels).
- Pages communes **seulement avec des réalisations réelles dans la commune** (pas de pages dupliquées qui ne changent que le nom de la ville).
- Une fois le RGE obtenu : page « Aides 2026 : MaPrimeRénov', CEE, TVA réduite » avec le numéro de certificat.

### Pistes innovantes (différenciantes à Angers)
1. **Estimateur de budget en ligne** (« Votre fenêtre PVC posée : entre X et Y € ») avec demande de devis à la fin → aucun concurrent local ne le propose ; capte des leads plus qualifiés.
2. **« Visio-devis »** : le client envoie photos/vidéo de ses fenêtres depuis son mobile, pré-chiffrage sous 48 h → reprend la promesse « vous ne pouvez pas vous déplacer ? » déjà présente.
3. **Rendez-vous showroom réservable en ligne** (créneaux du lundi au samedi) : le showroom est un avantage concurrentiel peu exploité.
4. **Baromètre local annuel** (« prix moyen d'un remplacement de fenêtres à Angers 2026 », à partir des devis réels anonymisés) → reprises presse locale (Ouest-France, Courrier de l'Ouest) et citations IA.
5. **Vidéos courtes de pose** (YouTube Shorts + fiche Google) : une par chantier, 30 s → les mentions YouTube sont le signal le plus corrélé à la visibilité IA (Ahrefs 2026).

---

## 5. Plan SEA (proposition)
- **Prérequis** : actions 2 et 3 (numéro unique + mesure des conversions).
- **Budget de test** : 600–1 000 €/mois pendant 3 mois.
- **Structure** : campagne Search, mots-clés en exact et expression (« fenêtre pvc angers », « remplacement fenêtres angers », « volet roulant angers », « porte de garage angers », « pergola bioclimatique angers », « réparation volet roulant angers »), rayon 30 km autour du showroom, diffusion aux horaires d'ouverture pour les annonces d'appel.
- **Composants** : appel (numéro unique), lieu (relié à la fiche Google), accroches « Showroom à Angers », « Devis sous 48 h », « Depuis 1997 ».
- **Saisonnalité** : pergolas et stores au printemps ; fenêtres et portes d'entrée en automne et hiver.
- **Conversions** : appels de plus de 60 s, formulaires, clics `tel:` sur mobile.
- **Pas d'AI Max ni de Performance Max** avant 20–30 conversions par mois (cf. `knowledge/03-sea-2026.md`). Les CPC sont à valider dans le Planificateur de mots-clés : aucun chiffre français vérifié ici.
- **Pas d'annonce « éligible MaPrimeRénov' »** sans certificat RGE valide.

---

## 6. Pilotage (tableau mensuel)
| KPI | Source | Cible M+3 |
|---|---|---|
| Appels (site + fiche Google) | GA4 `clic_tel` + statistiques GBP | Base S1 → +X % |
| Demandes de devis | GA4 `envoi_formulaire` | Base S1 → +X % |
| Taux de conversion du site | GA4 | ≥ 3–5 % (repère interne à confirmer) |
| Avis Google | Fiche Google | +20 avis, note ≥ 4,6 |
| Positions Maps sur 6 requêtes clés | Grille géo (Local Falcon / BrightLocal) | Top 3 sur Angers centre |
| Citations IA | Relevé `tools/geo_probe.py` (clés API à réparer) ou tests manuels | Marque citée sur ≥ 3/15 prompts |

---

## Annexes
- Données brutes : `audits/renovfermetures.fr/crawl.json`, `resume.md`.
- Concurrents crawlés : `audits/acb-portes-et-fenetres.fr/`, `audits/lesateliersmichel.fr/`.
- Registre : recherche-entreprises.api.gouv.fr — 413 501 255 (RENOV'FERMETURES, 1997) ; 101 481 430 (OUVERTURE SYSTEM ANGERS, enseigne RENOV'FERMETURES, créée le 23/02/2025, gérant S. Bretaud).
- RGE : jeu de données ADEME « Liste des entreprises RGE », 0 résultat pour les deux SIREN au 01/12/2026.
- Sources marché : [PagesJaunes Rénov' Fermetures](https://www.pagesjaunes.fr/pros/08025997) · [Pappers](https://www.pappers.fr/entreprise/renovfermetures-413501255) · [123pages](https://www.123pages.fr/professionnels/AQoDQlReXEQ) · [Artizo](https://renov-fermetures.artizo.fr/) · [PagesJaunes fenêtres Angers](https://www.pagesjaunes.fr/annuaire/angers-49/fenetres) · [Epure Ouverture](https://epure-ouverture.fr/fenetre/) · [Lorenove Angers](https://www.fenetres-lorenove.fr/agence/angers) · [Fenêtrier de l'Anjou](https://www.decostory.fr/fenetrier-de-lanjou/) · [ACB](https://acb-portes-et-fenetres.fr/fenetres/) · [Fenêtres sur Loir](https://www.fenetres-sur-loir.fr/fenetres-angers/) · [PagesJaunes pergolas Angers](https://www.pagesjaunes.fr/annuaire/angers-49/pergola).
