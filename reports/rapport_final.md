# Goalkeeper Project
## Historique des penalties et faisabilité des indices corporels

Rapport de clôture - version 1 - 28 novembre 2026

### Objectif

Évaluer si les directions précédemment observées d'un joueur permettent de mieux prédire son prochain penalty qu'un historique global disponible au même moment. En complément, examiner si des images avant la frappe permettent de mesurer des indices corporels exploitables.

### Synthèse

L'expérience principale est une étude pilote descriptive, reproductible en Python. Elle utilise les 64 penalties de la Coupe du monde masculine 2022 disponibles dans StatsBomb Open Data. Le premier comparateur prédit la direction la plus fréquente dans l'historique global ; le second utilise l'historique du tireur, avec repli sur le premier si nécessaire. Les comparaisons sont effectuées sur les mêmes tentatives de joueurs disposant déjà d'au moins une observation admissible.

| Historique et population évaluée | Méthode globale | Méthode individuelle |
| --- | --- | --- |
| Tournoi seul, 13 tentatives | 7/13 (53,8 %) | 6/13 (46,2 %) |
| Historique enrichi, mêmes 13 tentatives | 8/13 (61,5 %) | 8/13 (61,5 %) |
| Historique enrichi, 21 tentatives admissibles | 14/21 (66,7 %) | 12/21 (57,1 %) |

L'historique supplémentaire augmente la couverture mais ne démontre pas d'avantage de la méthode individuelle. Le résultat sur 21 observations ne doit pas être comparé au résultat sur 13 comme si seul le modèle avait changé : la population évaluée change aussi. La comparaison sur les mêmes 13 tentatives sépare cette variation de composition.

### Statut des deux volets

- Historique : calculs reproduits sur les fichiers sauvegardés, résultats descriptifs établis pour cet échantillon.
- Vidéo : mesures manuelles et essais de modèles exploratoires. L'audit a révélé des poses incorrectes ou invérifiables ; les scores de développement ne constituent pas une validation fiable des indices du tireur.
- Orientation du pied et distance pied-ballon : pas d'expérience quantitative validée à l'échelle du jeu d'images. Les exemples manuels ne suffisent pas à attribuer une accuracy.

### Conclusion principale

La personnalisation par simple comptage des directions n'améliore pas les résultats dans cet échantillon. Cela ne prouve ni la supériorité générale de l'historique global, ni l'absence d'information dans les habitudes individuelles. Le volet vidéo montre surtout que la qualité des repères et le choix du moment d'observation doivent précéder la comparaison de modèles.

<!-- pagebreak -->

## Méthode historique et vérifications

### Données et géométrie

Les matches sont triés par date et heure de début, puis les penalties par leur index d'événement. Chaque ligne reste reliée à son match, au joueur et à la période, y compris pour les séances de tirs au but. Le filtre utilise le type de tir Penalty.

À partir du départ (x0, y0) et de la fin observée (x1, y1), la coordonnée horizontale au but est estimée par : y_but = y0 + (120 - x0) × (y1 - y0) / (x1 - x0). Si x1 est inférieur ou égal à x0, ou si les coordonnées sont absentes ou non finies, aucune estimation n'est utilisée. L'extrapolation linéaire n'est pas une reconstruction de trajectoire.

La convention est celle du tireur : gauche pour les petites valeurs de y, droite pour les grandes. La zone centrale est comprise entre 38,95 et 41,05. Les valeurs hors de l'intervalle 36 à 44 sont étiquetées Out. La hauteur est ignorée : Out signifie ici un dépassement horizontal, pas une frappe au-dessus de la barre. Les limites sont exprimées dans la grille normalisée de la source.

### Historique disponible et évaluation

Les tentatives Out, sans direction ou sans identifiant de joueur ne sont pas utilisées. Pour une tentative donnée, l'historique comprend les jours précédents et les tentatives antérieures du même match ; les autres matches du même jour sont exclus. La prédiction est produite avant d'ajouter la tentative courante. Les égalités de fréquence sont départagées par la direction la plus récemment observée dans l'ordre retenu.

L'accuracy est le nombre de prédictions correctes divisé par le nombre de tentatives évaluées. Le dénominateur est commun aux deux méthodes et exige des prédictions présentes. Il n'y a pas de découpage aléatoire entraînement/test : l'historique croît séquentiellement.

### Extension de couverture

Une fenêtre fixe du 1er janvier 2018 au 19 novembre 2022 a été définie avant de calculer les résultats enrichis. Parmi 392 matches masculins disponibles, 242 mentionnaient dans leur composition au moins un des 51 tireurs du tournoi. Leurs événements ont fourni 158 penalties, dont 153 admissibles. Huit tireurs disposent ainsi d'un historique pré-tournoi observé. Toutes les tentatives des matches sélectionnés alimentent l'historique global, pas uniquement celles de ces huit joueurs.

Les sources sont conservées et rattachées au commit StatsBomb 4b73468fc5b0f1950f9f66fada70ad3a4f9327cb. Aucun échec de récupération n'a été enregistré. Cette couverture est sélective : l'absence d'observation ne signifie pas qu'un joueur n'a jamais tiré de penalty.

### Robustesse et portée

| Zone centrale, mêmes 21 tentatives | Globale | Individuelle |
| --- | --- | --- |
| Étroite : 39,30 à 40,70 | 14/21 | 12/21 |
| Initiale : 38,95 à 41,05 | 14/21 | 12/21 |
| Large : 38,60 à 41,40 | 11/21 | 11/21 |

L'avantage observé n'est donc pas invariant à la définition des classes. Les 21 tentatives proviennent de 12 joueurs : Messi en fournit 7, Mbappé 3, Kane 2 et neuf autres une chacune. Elles ne sont pas des répétitions indépendantes. L'exclusion exploratoire de Messi et Mbappé du seul calcul du score donne 8/11 contre 5/11 ; l'historique reste inchangé. Aucun de ces petits sous-groupes ne justifie une conclusion générale ou causale.

<!-- pagebreak -->

## Exploration vidéo et audit de qualité

### Source et indices examinés

Un second jeu de données, distinct de StatsBomb, fournit 4 396 lignes de pose issues de 88 penalties et 101 séquences caméra. Les coordonnées épaules, hanches, genoux et chevilles sont des estimations publiées par Li et Pifer, et non un détecteur entraîné dans ce projet. Plusieurs vues peuvent correspondre au même tir.

Les essais ont utilisé une seule vue arrière/centrale C par tir et une pose observée au moins trois images avant le marqueur de contact de la source. Des décalages de cinq et sept images ont aussi été examinés. La correspondance du marqueur avec le vrai contact, la vitesse des ralentis et le point de vue exact des étiquettes L/R n'ont pas été entièrement vérifiés.

Trois groupes ont été comparés séparément puis ensemble : inclinaison apparente du torse ; projection de la ligne des hanches ; géométrie de la jambe non frappante, choisie d'après la latéralité indiquée par la source. Les distances sont normalisées par la longueur projetée du torse. Ce ne sont ni une rotation de hanche en 3D, ni une longueur anatomique réelle, ni l'axe talon-pointe du pied.

### Scores de développement : provisoires après audit

Sur les 33 tirs initialement complets, chaque modèle était entraîné sur les 32 autres avant de prédire le tir tenu à l'écart. Standardisation et interactions étaient calculées dans l'entraînement uniquement. La régression logistique utilisait C = 1, sans recherche de paramètres. L'arbre était limité à une profondeur de 2 et au moins 5 exemples d'entraînement par feuille. Les vues et images d'un même tir n'étaient pas réparties entre entraînement et test ; l'absence d'identité des joueurs empêche de garantir une séparation par joueur.

| Indices | Régression logistique | Arbre peu profond |
| --- | --- | --- |
| Torse | 16/33 | 15/33 |
| Projection des hanches | 11/33 | 13/33 |
| Géométrie de la jambe | 14/33 | 10/33 |
| Combinaison | 12/33 | 13/33 |

Le comparateur majoritaire obtient 17/33. La régression avec interactions par paires obtient 12/33. Aucun de ces essais ne dépasse ce comparateur, mais ils ne permettent pas de conclure à l'inutilité des indices corporels.

### Pourquoi ces scores ne sont pas validés

Une vérification par superposition des poses a identifié le gardien à la place du tireur dans le tir source 74. D'autres images présentent des jambes occultées ou des correspondances incertaines. Les tirs 9, 57, 74 et 97 ont été signalés pour exclusion prudente. Les 29 autres restent un sous-ensemble provisoirement examiné, pas une vérité terrain validée ; aucun nouveau score sur ces 29 cas n'est revendiqué.

Les tests logiciels n'avaient pas détecté ces erreurs sémantiques. Ils contrôlent le calcul et les séparations d'évaluation, pas l'identité réelle des articulations. Les résultats précédents restent archivés pour traçabilité et portent un statut provisoire dans le récapitulatif final.

### Annotations manuelles et hypothèses

Les clics manuels ont permis de calculer des vecteurs dans l'image. La comparaison de pied entre les photos 3 et 5 de la séquence 3 a été écartée : les repères ne sont pas suffisamment identifiables dans la photo 3. Le tir 95 est un exemple dont l'issue était déjà connue. L'essai aveugle 01 a été enregistré avant révélation de l'étiquette, mais reste non scoré tant que le point de vue et le timing ne sont pas confirmés. Aucun de ces exemples ne valide une règle prédictive.

<!-- pagebreak -->

## Bilan, reproduction et perspectives

### Ce qui est terminé

La chaîne historique extrait les événements, estime les directions, construit les historiques sans utiliser la tentative courante, produit les deux prédictions et exporte leurs comparaisons. L'extension historique, la sensibilité des limites centrales et les contrôles d'export sont documentés. La clôture distingue explicitement ces résultats des essais vidéo provisoires.

La suite comporte 46 tests logiciels : géométrie, données manquantes, extraction, séparation de l'historique, départage des égalités, comparaison sur des lignes communes et propriétés des variables corporelles. Une vérification complémentaire reproduit les scores historiques, contrôle les identifiants, les données archivées et la conservation de 1 478 fichiers sources, images et annotations.

### Reproduire les résultats principaux

Depuis le dossier du projet, activer l'environnement Python et installer les dépendances. Le fichier requirements-lock.txt enregistre l'environnement de clôture ; requirements.txt liste les dépendances directes. La reproduction sur CSV ne nécessite pas de réseau.

```text
source .venv/bin/activate
python -m pytest -q
python run_pilot.py --from-csv data/processed/penalties.csv --output-dir output/reproduction/pilot
python -m tools.verify_project
```

Les scripts de recherche sont rangés dans experiments/, les outils d'images dans tools/, les protocoles et journaux intermédiaires dans docs/. Les résultats du rapport sont dans reports/resultats_finaux.csv. La colonne status distingue les calculs historiques reproduits des scores de pose provisoires. Les CSV de données brutes de calcul et les annotations originales n'ont pas été remplacés.

### Développement ultérieur proposé, non réalisé

Une suite pertinente doit vérifier les conventions des étiquettes, l'identité du tireur suivi et le dernier instant admissible avant contact. Elle doit définir talon, pointe et centre du ballon, conserver les cas impossibles à mesurer, et tester une règle figée sur de nouveaux tirs. Un protocole avec joueurs distincts entre entraînement et évaluation permettrait d'étudier la généralisation. Les idées de changement de côté après un échec, d'interaction entre distance au ballon et inclinaison, et de pose temporelle restent des hypothèses exploratoires.

### Mise en perspective de la littérature

L'étude d'El Kailani et collaborateurs sur 142 penalties rapporte 89,44 % d'alignement entre pied d'appui et trajectoire, 49,29 % pour le torse et 33,80 % pour la tête. Ses descriptions au moment de la frappe et ses taux de compatibilité ne sont pas des accuracies de classification sur des tirs tenus à l'écart. Elle motive la question, mais ne valide pas les mesures ni les résultats de ce projet [3].

### Contributions, sources et limites de présentation

Le porteur du projet a formulé les questions, développé des hypothèses à partir des images, écrit et discuté des fonctions Python, et réalisé des annotations manuelles. Une assistance IA a été utilisée dans le projet, notamment pour l'optimisation du code, l'exécution des tests et le repérage des données invalides. Les repères de pose automatiques sont ceux de la source publiée. Ce travail est une étude pilote personnelle, sans revendication de résultat biomécanique établi, de nouveau réseau neuronal ou de performance opérationnelle de gardien.

[1] StatsBomb Open Data. https://github.com/statsbomb/open-data. Le commit de l'extension est indiqué page 2. Respecter les conditions d'usage et d'attribution de la source.

[2] Li, F. et Pifer, N. D. EPL Penalty Kick Data Recorded by a Computer Vision Model, version 1. https://doi.org/10.17632/brx9bsxnpx.1. Licence annoncée CC BY 4.0 ; des droits distincts peuvent s'appliquer aux vidéos tierces.

[3] El Kailani et collaborateurs, 2025. https://doi.org/10.7752/jpes.2025.11267. Source primaire consultée pour les pourcentages et définitions.
