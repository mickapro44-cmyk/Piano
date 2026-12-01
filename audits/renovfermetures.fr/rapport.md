# Rénov'Fermetures — Plan d'action « plus d'appels et de devis » (v2)
*https://www.renovfermetures.fr · Menuiserie extérieure · Angers + 40 km · 1er décembre 2026*
*v2.1 (ajout §2 bis : analyse technique, structure et contenu approfondie). v2 = v1 relue de façon critique : faits corrigés, score supprimé, priorités réordonnées, modèle de retour chiffré, limites explicites. La v1 reste dans l'historique git.*

---

## 0. Ce qu'il faut savoir avant de lire

**Ce qui est vérifié** (crawl du site, registre des entreprises, annuaire RGE ADEME, BODACC via annuaires légaux, recherches web) :
- Le site (19 pages uniques, WordPress + Elementor) est propre et bien rédigé. Son problème est la **conversion** et la **confiance**, pas la technique.
- Le site est édité par **OUVERTURE SYSTEM ANGERS** (SIREN 101 481 430, créée le 23/02/2025, gérant S. Bretaud).
- L'ancienne société **RENOV'FERMETURES** (SIREN 413 501 255, créée en 1997, à la même adresse) est en **liquidation judiciaire** : jugement d'ouverture du 17/12/2025, publié au BODACC le 23/12/2025, liquidatrice SELARL Mélanie Krebs. **Aucun avis de cession trouvé.** Le lien juridique entre les deux sociétés n'est pas établi.
- **Aucune des deux sociétés ne figure dans l'annuaire RGE de l'ADEME** au 01/12/2026, alors que le site affiche « Certifié RGE ».

**Ce qui n'a PAS pu être vérifié** et qui peut changer les priorités : trafic réel (GA4, Search Console), volume d'appels et d'appels manqués, fiche Google Business Profile en direct, propriétaires des numéros 02 41 27 30 30 et 02 28 30 11 64, capacité de l'équipe, panier moyen, taux de signature.

➜ **Le plan commence donc par 30 minutes d'échange avec le gérant (§1).** Sans ces réponses, toute estimation reste une hypothèse.

---

## 1. Étape 0 — Questions au gérant (30 min, avant toute action)

| # | Question | Pourquoi c'est bloquant |
|---|---|---|
| 1 | Avez-vous un certificat RGE (Qualibat ou autre) **au nom d'OUVERTURE SYSTEM ANGERS** ? Si oui, lequel et depuis quand ? | La mention « Certifié RGE » doit être prouvée (pratique commerciale trompeuse, art. L121-2 C. conso) ; c'est aussi le droit d'annoncer les aides. |
| 2 | Quel est le lien avec l'ancienne société RENOV'FERMETURES : rachat du fonds, de la marque, location-gérance, simple reprise d'enseigne ? | Il conditionne le droit d'utiliser « depuis 1997 / 29 ans d'expérience » et ce qu'on peut dire publiquement. **Faire valider la formulation par l'expert-comptable ou l'avocat.** |
| 3 | À qui appartiennent le 02 41 27 30 30 et le 02 28 30 11 64 ? Lequel est sur la fiche Google ? | Choisir le numéro unique (risque : la ligne fixe appartenait peut-être à l'ancienne société). |
| 4 | Combien d'appels par semaine ? Combien sont manqués (sur chantier) ? Qui rappelle et quand ? | Les appels manqués sont souvent la première fuite chez un artisan, avant le site. |
| 5 | Qui gère la fiche Google ? Est-elle au nom de la nouvelle société, marquée « ouverte » ? | C'est le premier canal d'appels pour un menuisier local. |
| 6 | Carnet de commandes actuel (en semaines) ? Combien de chantiers par mois pouvez-vous absorber en plus ? | **La capacité plafonne le gain** (voir §5). |
| 7 | Panier moyen HT, taux de signature des devis, produits les plus rentables ? | Paramètres du modèle de retour ; orientent vers les produits à pousser. |
| 8 | Accès GA4, Search Console, GTM, fiche Google à partager ? | Base de référence pour mesurer. |

---

## 2. Les blocages, par ordre de gravité

| Gravité | Blocage | Preuve | Statut |
|---|---|---|---|
| 🔴 | « Certifié RGE » affiché sans certificat trouvé | ADEME : 0 résultat pour les deux SIREN | Vérifié ; certificat récent possible (Q1) |
| 🔴 | Annuaires et web dominés par la liquidation de l'ancienne société (123pages « probablement fermé », Pappers, Societe.com) | Annuaires consultés | Vérifié. L'impact sur les réponses IA a été **observé une fois** (résumé de recherche), à confirmer par des tests répétés |
| 🔴 | Numéro d'en-tête 02 41 27 30 30 non cliquable (lien vers /contact/) ; « Contactez-nous au 06 08… » non cliquable | Crawl | Vérifié |
| 🔴 | 3 numéros différents sur le site, dont 02 28 30 11 64 uniquement sur la page Fenêtres | Crawl | Vérifié ; l'origine du 02 28 est **inconnue** (Q3) |
| 🔴 | Aucun formulaire sur les pages produits ; un seul formulaire de 7 champs sur /contact/ | Crawl | Vérifié |
| 🟠 | ≈ 9 avis Google (4,3/5) contre 74 à 336 chez les concurrents | Annuaires et sites tiers | **Fiabilité moyenne** (notes relayées ou affichées par les concurrents eux-mêmes) |
| 🟠 | NAP incohérent : 10 contre 7 rue Vaucanson selon les sources | Annuaires | À confirmer sur chaque fiche |
| 🔴 | **Pages de 3,1 Mo de HTML** : les 4 pages matériaux de fenêtres (PVC, alu, bois, polymère) pèsent ~3,1 Mo chacune, dont ~2,9 Mo d'images encodées en base64 dans des icônes SVG Elementor (widget « Icône »). Portes de garage 1,3 Mo, portails 1,5 Mo, Fenêtres 1,1 Mo, volets battants 0,8 Mo, stores 0,8 Mo. Une page normale : 170–250 Ko | Mesure directe | Vérifié — voir §2 bis |
| 🔴 | **Lien de menu cassé** : « Fenêtres en Bois » pointe vers la page PVC → la page Bois n'est pas accessible depuis le menu | Mesure directe | Vérifié |
| 🟡 | Menu pointant vers des URLs redirigées ; `/maintenance-temporaire/` dans le sitemap ; page de pièce jointe indexable ; 47 images sans `alt` ; schema `Organization` générique | Crawl | Vérifié ; effet mineur sur les appels |

---

## 2 bis. Technique, structure et contenu — analyse approfondie (ajout v2.1)

> La v2 traitait ces sujets comme secondaires sans les avoir creusés : c'était une erreur. Voici l'analyse page par page.

### Technique
| Constat | Mesure | Correctif | Effort |
|---|---|---|---|
| **Images en base64 dans des SVG** (widget Icône Elementor contenant une photo) | 4 pages à 3,1 Mo de HTML ; 6 autres entre 0,75 et 1,5 Mo | Remplacer ces widgets par des widgets Image (WebP, `loading="lazy"`, dimensions) : HTML ramené à ~200 Ko | 1–2 h |
| Logo chargé 3 fois en `fetchpriority="high"` (en-têtes desktop, mobile, sticky) | Accueil | Une seule priorité haute (le logo visible) ; aucune pour les autres | 15 min |
| 37–40 fichiers CSS (385 Ko) et 18 fichiers JS (829 Ko), 5 scripts bloquants dans le `<head>` | Accueil, Fenêtres | Elementor : « Chargement CSS amélioré », « DOM optimisé », désactiver les widgets inutilisés ; plugin de cache/minification avec report du JS (à tester page par page) | 2–4 h |
| Google Fonts chargées depuis Google | Toutes pages | Elementor → « Charger les polices Google localement » (performance + RGPD) | 10 min |
| Images lourdes (jusqu'à 240 Ko, JPG) | Accueil 1,8 Mo d'images | WebP/AVIF à la taille d'affichage | 1 h |
| Core Web Vitals réels inconnus | PageSpeed inaccessible ici | Mesurer dans PageSpeed Insights / Search Console avant et après | 15 min |

*Pourquoi ça compte pour les appels* : sur mobile en 4G, 3 Mo de HTML avant le premier affichage, c'est plusieurs secondes d'écran blanc sur **les pages produits les plus vendeuses**. L'effet attendu est surtout sur le **taux de conversion et le rebond** ; l'effet sur le classement Google existe mais est secondaire.

### Structure
- 🔴 Lien de menu « Fenêtres en Bois » → page PVC (à corriger) ; liens du menu vers les URLs finales (6 redirections internes).
- 🟠 Pas de rubrique **Réalisations** ni **Prix/Conseils** dans le menu : les deux contenus les plus demandés par les prospects n'ont pas de place.
- 🟠 Maillage : les pages produits ne renvoient pas vers des chantiers du même produit ; à créer (produit → réalisations → produit + contact).
- 🟡 Hiérarchie d'URLs hétérogène (fenêtres et volets avec sous-pages, le reste à plat ; `poseur-de-stores-bannes-…` contre `pergolas-sur-mesure-…`) : **ne pas changer les URLs** (risque > bénéfice), seulement corriger les liens.
- 🟡 Balisage des titres : les sur-titres « [ FAQ - … ] » sont des H2 ; « Notre meilleure publicité… » est un H2 répété avec les mêmes avis sur 9 pages → sur-titres en paragraphe stylé, avis spécifiques au produit de la page.

### Contenu
- 🟢 Pas de contenu dupliqué : les pages produits partagent peu de phrases (8 sur ~30), 61 questions FAQ toutes différentes.
- 🔴 **Contenu argumentaire mais sans faits vérifiables** : « choix n°1 », « isolation performante », « garantie exceptionnelle »… sans coefficient Uw/Sw, épaisseur, vitrage, affaiblissement acoustique, durée de garantie en années, fabricant (seul Wizeo est cité pour les volets), délai de fabrication et de pose, fourchette de prix. Or ce sont ces faits qui **rassurent le prospect** et que **les IA citent** (seule tactique GEO validée expérimentalement : chiffres et sources). → Un tableau « caractéristiques & garanties » par page.
- 🟠 Pages manquantes à forte intention commerciale :
  1. Portes-fenêtres et baies coulissantes / à galandage (citées dans le schema, aucune page) — panier élevé ;
  2. Fenêtres mixtes bois-alu (une réalisation existe déjà) ;
  3. Dépannage / réparation de volets roulants et portes de garage, y compris pour les non-clients (requêtes urgentes = appels) ;
  4. Motorisation (volets, portails, Somfy ou marque utilisée) ;
  5. Réalisations (hub + une page par chantier), Prix (3 pages), Secteur protégé / ABF (cf. phase 4).
- 🟡 Méta-descriptions de l'accueil et de /entreprise/ quasi identiques (« …Découvrez l'histoire de… » sur l'accueil) ; titres sans la marque ni bénéfice → ex. « Fenêtres PVC sur mesure à Angers – Devis sous 48 h | Rénov'Fermetures ».
- 🟡 Coquilles visibles : « Personnalisations totale », « clotûre », « L' Aluminium », « quelques un de nos chantiers ».

---

## 3. Plan d'action en 4 phases, avec décisions à chaque étape

### Phase 1 — Arrêter les fuites (semaine 1, environ 1,5 j de travail)
1. **RGE** : retirer la mention (site et schema) tant que le certificat de la nouvelle société n'est pas produit. Lancer la demande si nécessaire. Réafficher avec le numéro de certificat dès qu'il est obtenu.
2. **« Depuis 1997 »** : garder ou reformuler selon la réponse Q2. Sans base juridique, préférer « l'équipe et le savoir-faire » à « l'entreprise depuis 1997 ».
3. **Numéro unique** en lien `tel:` partout (en-tête, CTA, pied de page, schema). Supprimer les autres numéros. Aligner la fiche Google et PagesJaunes.
4. **Mesure** : événements GTM `clic_tel` / `envoi_formulaire` → GA4 ; vérifier Consent Mode v2 dans CookieAdmin ; activer le suivi des appels de la fiche Google. Exploiter **Microsoft Clarity, déjà installé** : regarder 20 enregistrements mobiles pour voir où les visiteurs abandonnent.
4 bis. **Technique express (≈ 3 h)** : supprimer les images base64 des widgets Icône (10 pages), corriger le lien « Fenêtres en Bois », liens du menu vers les URLs finales, polices Google en local, logo prioritaire unique. Mesurer PageSpeed mobile avant/après.
5. **Appels manqués** : renvoi d'appel ou SMS automatique « Nous sommes sur chantier, rappel avant 18 h » + rappel garanti le jour même. *Souvent le meilleur retour pour le moins d'effort chez un artisan ; à confirmer avec Q4.*

### Phase 2 — Capter (semaines 2 à 4, environ 2 j)
6. **Formulaire de 4 champs** (prénom, téléphone, commune, projet pré-rempli selon la page, photo facultative) sur chaque page produit. Modèle Elementor global avec champ caché « page d'origine ».
7. **Barre d'action fixe sur mobile** : « Appeler » et « Devis gratuit ».
8. **Fiche Google** : propriétaire, statut ouvert, catégorie principale « Installateur de fenêtres » (à comparer aux 3 premiers concurrents dans Maps), horaires du lundi au samedi de 9 h à 18 h, photos de chantiers récents, produits. **Nettoyer** PagesJaunes, Facebook, 123pages, Bing Places, Apple Business.
9. **Avis** : SMS et QR code à la réception du chantier, réponse personnalisée à chaque avis. Objectif réaliste : **4 à 8 avis par mois**, à ajuster selon le nombre de chantiers.
   - Le volume des concurrents (ACB 132, Komilfo 336) restera hors de portée avant 12 à 24 mois.
   - En revanche, la **récence** est jouable tout de suite : 74 % des consommateurs ne lisent que les avis des 3 derniers mois (BrightLocal 2026), et la récence est passée au 11ᵉ rang des facteurs de classement local (Whitespark 2026).

**Décision fin du mois 1** : le suivi des appels et formulaires fonctionne-t-il, et quelle est la base mesurée ? Si oui, lancer la phase 3 et le test Google Ads.

### Phase 3 — Accélérer et prouver (mois 2 à 4)
10. **Google Ads, test de 3 mois** à 600–1 000 €/mois :
    - campagnes Search en exact et expression, rayon de 30 km, composants d'appel et de lieu ;
    - conversions : appels de plus de 60 s et formulaires ;
    - **budget modulé selon le carnet de commandes** : réduit au-delà de 8 semaines de travail, augmenté en dessous de 4.
11. **Réalisations en pages** : 2 par mois (commune, produit, avant/après, délai, fourchette de prix, avis du client).
12. **Pages prix** : fenêtre posée, porte de garage, pergola bioclimatique, avec les vraies fourchettes de l'entreprise.
12 bis. **Enrichir les 13 pages produits** : tableau caractéristiques & garanties (chiffres fabricant), avis clients propres au produit, liens vers les réalisations du même produit ; titres et méta-descriptions réécrits ; coquilles corrigées.
12 ter. **Créer les pages manquantes** par ordre de valeur : portes-fenêtres & baies coulissantes → dépannage volets/portes de garage → mixte bois-alu → motorisation. Ajouter « Réalisations » et « Prix & conseils » au menu.

**Décision fin du mois 4** : un client signé via Google Ads coûte-t-il moins de 20 % de la marge d'un chantier ? Si oui, on garde ou on augmente le budget. Sinon, on arrête ou on restructure.

### Phase 4 — Se différencier (mois 3 à 9) : ce que les concurrents n'ont pas
13. **Spécialiste des fenêtres en secteur protégé à Angers.**
    - Le Site patrimonial remarquable d'Angers a été approuvé le 31/01/2019 et son PSMV le 16/10/2024. Tout changement de menuiserie y exige une déclaration préalable et l'avis de l'Architecte des Bâtiments de France, avec 2 mois d'instruction (sources : UDAP 49, ministère de la Culture).
    - Offre « nous montons votre déclaration préalable et le dossier ABF » + page experte (règles, matériaux acceptés, délais, réalisations en centre ancien).
    - Les réalisations du site vont déjà dans ce sens : fenêtre PVC stylisée années 1930, fenêtres bois.
    - *Pourquoi c'est défendable* : il faut un savoir-faire réel, les paniers sont élevés, la concurrence est faible sur ce créneau, et le sujet est très « citable » par les IA.
    - *À valider* : l'équipe doit avoir les produits adaptés (bois, profils fins) et l'envie de le faire.
14. **Transparence des prix** : estimateur de budget en fin de page produit (fourchette, puis devis). Aucun des concurrents dont j'ai vérifié la page fenêtres n'affiche de prix. *Facile à copier : c'est un avantage de 6 à 12 mois, pas un avantage durable.*
15. **Rendez-vous showroom réservable en ligne**, avec le gérant visible (photo, vidéo de présentation). Le showroom est un avantage physique que les réseaux nationaux ont aussi, mais pas les petits poseurs.

*Retirés de la v1 car trop faibles pour un acteur de cette taille* : baromètre de prix pour la presse (peu de chances d'être repris), pages par commune (risque de pages « doorway » si elles ne s'appuient pas sur des chantiers réels), argument « 167 et 201 URLs chez les concurrents » (le volume de pages n'est pas une cause de performance).

---

## 4. La vraie différence avec les concurrents, une fois tout en place

| Dimension | Aujourd'hui | Après les phases 1 à 3 | Après la phase 4 |
|---|---|---|---|
| Parcours d'appel et de devis | En retard (ACB a déjà des formulaires sur ses pages) | **À égalité** | À égalité |
| Avis | Très en retard (9 contre 74 à 336) | **Toujours en retard en volume** (≈ 30–50 à 6 mois), compétitif en récence | Compétitif en récence |
| Confiance (RGE, entreprise) | Fragile | Assainie (si Q1 et Q2 sont clarifiées) | Assainie |
| Différenciation | Faible (« sur-mesure, local, depuis 1997 », ce que tous disent) | Faible | **Réelle sur 2 créneaux** : secteur protégé et transparence des prix |

**Lecture honnête** : les phases 1 à 3 **rattrapent un retard**, elles ne créent pas d'avantage. Seule la phase 4 différencie, et seul le créneau « secteur protégé » est difficile à copier.

---

## 5. Retour estimé, avec hypothèses explicites

**Formule** (à recalculer avec les vraies données) : `CA additionnel = leads additionnels × part qualifiée × taux de signature × panier moyen HT`

Gain mensuel à M+6, toutes actions en place. *Toutes les valeurs sont des hypothèses, pas des mesures.*

| Levier (leads additionnels par mois) | Pessimiste | Médian | Optimiste |
|---|---|---|---|
| Conversion du site (tel cliquable, formulaires, barre mobile) | +2 | +5 | +10 |
| Appels manqués récupérés | +1 | +2 | +4 |
| Fiche Google (avis, photos, NAP) | +2 | +4 | +8 |
| Contenus (réalisations, prix), encore en montée à 6 mois | 0 | +2 | +4 |
| Google Ads 800 €/mois (coût par lead supposé 130 / 80 / 50 €) | +6 | +10 | +16 |
| **Total leads additionnels / mois** | **+11** | **+23** | **+42** |
| Part qualifiée (zone, budget, projet réel) | 50 % | 60 % | 70 % |
| Taux de signature | 20 % | 25 % | 30 % |
| **Chantiers additionnels / mois** | **≈ 1** | **≈ 3,5** | **≈ 9** |
| Panier moyen HT | 3 500 € | 4 500 € | 5 500 € |
| **CA additionnel / an** | **≈ 45 k€** | **≈ 185 k€** | **≈ 580 k€ (plafonné par la capacité)** |

**Coûts** :
- Google Ads : 7,2 à 12 k€/an, plus le temps de gestion.
- Développement des phases 1 et 2 : environ 3,5 jours (réalisable par le prestataire actuel du site, Micka-Labs, crédité en pied de page).
- Phase 3 : environ 0,5 j par mois de contenus.
- Phase 4 : 3 à 6 jours.

**Lecture** :
- **Pessimiste** : au mieux à l'équilibre sur Google Ads, positif sur le reste. Les actions des phases 1 et 2 sont rentables même dans ce cas, car presque gratuites.
- **Médian** : environ +40 % par rapport au dernier CA publié de l'ancienne société (438 k€ en 2018, seule référence disponible). C'est **probablement au-delà de la capacité** d'une équipe de 3 à 5 personnes (tranche d'effectif de l'ancienne société).
- **Conséquence** : le vrai levier n'est pas « plus de leads » mais **mieux choisir ses chantiers**. Une fois le carnet rempli, il faut orienter vers les paniers et marges élevés (secteur protégé, pergolas, aluminium) et répondre plus vite, plutôt qu'acheter du volume.
- **Variable la plus incertaine** : le trafic actuel du site. Une semaine de données GA4 réduit l'incertitude plus que n'importe quelle analyse supplémentaire.

---

## 6. Limites de cette analyse
1. Pas d'accès à GA4, Search Console, fiche Google ni volumes de mots-clés (pas d'outil Semrush ou Ahrefs dans l'environnement) : les priorités reposent sur des constats qualitatifs.
2. Les notes des concurrents viennent d'annuaires ou de leurs propres sites : elles servent d'ordre de grandeur, pas de mesure.
3. L'association « IA = liquidation » a été observée sur un seul test. L'outil de relevé GEO automatisé ne fonctionne pas tant que les clés API OpenAI et Perplexity ne sont pas valides.
4. Les aspects juridiques (RGE, lien avec l'ancienne société, communication sur la reprise) sont des **signaux de risque**, pas un avis juridique : ils doivent être validés par un professionnel.
5. Le modèle de retour repose sur des hypothèses de taux de transformation non mesurées pour cette entreprise.
6. La v1 attribuait un score de 49/100 issu d'une grille interne : il a été retiré car il donnait une fausse impression de précision.

---

## 7. Pilotage
| KPI | Source | Fréquence | Seuil de décision |
|---|---|---|---|
| Appels (site + fiche Google) et appels manqués | GA4, GBP, opérateur | Hebdomadaire | Base au mois 1 |
| Demandes de devis | GA4 `envoi_formulaire` | Hebdomadaire | Base au mois 1 |
| Coût par chantier signé via Google Ads | Ads + CRM simple (tableur) | Mensuelle | < 20 % de la marge d'un chantier |
| Avis Google (nombre et nombre sur les 90 derniers jours) | Fiche Google | Mensuelle | ≥ 4 par mois |
| Carnet de commandes (semaines) | Gérant | Mensuelle | Pilote le budget Google Ads |
| Citations IA (15 prompts × 3 runs) | `tools/geo_probe.py` ou tests manuels | Trimestrielle | Disparition de « liquidation » dans les réponses |

## Annexes et sources
- Données : `crawl.json`, `resume.md` (crawl corrigé : 19 pages uniques, 0 titre dupliqué, 47 images sans `alt`).
- Registre : [annuaire-entreprises 413 501 255](https://annuaire-entreprises.data.gouv.fr/entreprise/renov-fermetures-renov-fermetures-413501255) · [Pappers](https://www.pappers.fr/entreprise/renovfermetures-413501255) · [Societe.com](https://www.societe.com/societe/renov-fermetures-413501255.html) · recherche-entreprises.api.gouv.fr (101 481 430).
- RGE : jeu de données ADEME « Liste des entreprises RGE » (data.ademe.fr), requête par SIREN le 01/12/2026.
- Secteur protégé : [UDAP du Maine-et-Loire](https://www.culture.gouv.fr/regions/drac-pays-de-la-loire/la-direction-regionale-des-affaires-culturelles-drac-des-pays-de-la-loire/pole-patrimoines-architecture-et-espaces-proteges-drac-pays-de-la-loire/udap-unites-departementales-de-l-architecture-et-du-patrimoine-des-pays-de-la-loire/udap-du-maine-et-loire) · [FAQ UDAP 49](https://www.culture.gouv.fr/regions/drac-pays-de-la-loire/la-direction-regionale-des-affaires-culturelles-drac-des-pays-de-la-loire/pole-patrimoines-architecture-et-espaces-proteges-drac-pays-de-la-loire/udap-unites-departementales-de-l-architecture-et-du-patrimoine-des-pays-de-la-loire/udap-du-maine-et-loire/questions-recurrentes) · [FAQ travaux en site protégé](https://www.culture.gouv.fr/catalogue-des-demarches-et-subventions/mes-travaux-en-site-protege/foire-aux-questions).
- Marché : [PagesJaunes fenêtres Angers](https://www.pagesjaunes.fr/annuaire/angers-49/fenetres) · [ACB](https://acb-portes-et-fenetres.fr/fenetres/) · [Epure Ouverture](https://epure-ouverture.fr/fenetre/) · [Lorenove Angers](https://www.fenetres-lorenove.fr/agence/angers) · [Fenêtrier de l'Anjou](https://www.decostory.fr/fenetrier-de-lanjou/) · [123pages](https://www.123pages.fr/professionnels/AQoDQlReXEQ).
- Références méthodo : `knowledge/04-seo-local-2026.md` (BrightLocal 2026, Whitespark 2026), `knowledge/03-sea-2026.md`.
