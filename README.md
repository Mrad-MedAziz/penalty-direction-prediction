# Penalty Direction Prediction

Étude pilote personnelle, version 1 clôturée le 28 novembre 2026.

**Question :** l'historique individuel des directions de penalties prédit-il mieux le prochain tir que l'historique global disponible au même moment ? Le volet secondaire explore la faisabilité de mesures corporelles avant la frappe.

Commencer par [l'objectif scientifique](OBJECTIF.md) et le [rapport final](output/pdf/rapport_final.pdf). Le rapport est écrit en [LaTeX](reports/rapport_final.tex), avec une présentation inspirée du rapport personnel *separable-data*. Une copie textuelle du contenu est conservée dans [reports/rapport_final.md](reports/rapport_final.md) ; la source compilée est le fichier `.tex`.

## Résultats et limites

| Évaluation commune aux deux méthodes | Globale | Individuelle |
| --- | --- | --- |
| Tournoi 2022 seul, 13 tentatives | 7/13 | 6/13 |
| Historique enrichi, mêmes 13 tentatives | 8/13 | 8/13 |
| Historique enrichi, 21 tentatives | 14/21 | 12/21 |

Les 21 tentatives proviennent de 12 joueurs ; la couverture historique est sélective. Ces résultats sont descriptifs. Les scores des modèles corporels sont **provisoires après échec de l'audit des poses** : ils ne valident pas une prédiction biomécanique. L'orientation réelle du pied et la distance pied-ballon n'ont pas fait l'objet d'une évaluation quantitative validée.

Les [résultats CSV](reports/resultats_finaux.csv) comportent une colonne `status`. L'[état des expériences](reports/etat_des_experiences.csv) distingue les volets terminés et incomplets.

## Reproduction locale

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
python run_pilot.py --from-csv data/processed/penalties.csv --output-dir output/reproduction/pilot
python -m tools.verify_project --skip-media-audit --output-dir output/reproduction/verification
```

La reproduction sur les CSV sauvegardés ne nécessite pas de réseau. La commande ci-dessus reproduit les scores à partir des CSV publiés et signale explicitement que l'audit des médias est ignoré. Dans l'espace de travail complet uniquement, `python -m tools.verify_project` contrôle aussi les empreintes des 1 478 fichiers sources, photos et annotations. Les vidéos, les photos et les caches restent locaux ; les outils d'annotation ne fonctionnent qu'avec ces médias. `requirements-lock.txt` décrit l'environnement installé à la clôture, y compris les outils optionnels de rapport.

Pour récupérer à nouveau les événements du pilote : `python run_pilot.py`. Cette commande nécessite le réseau et écrit dans `data/processed`. Pour relancer l'extension : `python -m experiments.expand_history` ; consulter d'abord son protocole dans `docs/protocols`.

## Organisation

- `run_pilot.py` : point d'entrée du pilote ; `list_competitions.py` reste un raccourci compatible.
- `src/` : extraction, géométrie, historiques et évaluation.
- `experiments/` : extension, sensibilité et essais de modèles corporels.
- `tools/` : préparation des images, annotations, audit et vérification finale.
- `tests/` : tests logiciels ; ils ne vérifient pas l'identité anatomique des poses.
- `data/`, `photos_*` : données et images originales conservées.
- `docs/protocols/`, `docs/exploration/` : protocoles et journaux intermédiaires ; le rapport final indique le statut scientifique actuel.
- `reports/` : sources du rapport, résultats finaux et manifestes de vérification.
- `PYTHON_REFERENCE.md` : glossaire des fonctions Python discutées pendant le projet.

Les pages d'annotation HTML restent à la racine pour préserver leurs liens vers les images.

## Compiler le rapport LaTeX

```bash
python -m pip install -r requirements-report.txt
python -m tools.install_tectonic  # installateur fourni pour macOS uniquement
python -m tools.build_report
```

Un Tectonic déjà installé dans le PATH convient aussi. La première compilation télécharge les paquets LaTeX. Le PDF et les aperçus de contrôle sont produits dans `output/pdf/`. Le texte du rapport et ses résultats sont à modifier dans `reports/rapport_final.tex` avant recompilation.

## Sources et contributions

Données fournies par **StatsBomb Open Data** : https://github.com/statsbomb/open-data.

<img src="https://raw.githubusercontent.com/statsbomb/open-data/master/img/SB%20-%20Icon%20Lockup%20-%20Colour%20positive.png" alt="StatsBomb" width="200">

Conditions de la source : https://github.com/statsbomb/open-data/blob/master/LICENSE.pdf. Les données dérivées restent soumises aux conditions de leur source ; elles ne sont pas présentées comme des données créées dans ce projet.

Extension épinglée au commit `4b73468fc5b0f1950f9f66fada70ad3a4f9327cb`.

Li et Pifer, *EPL Penalty Kick Data Recorded by a Computer Vision Model*, v1 : https://doi.org/10.17632/brx9bsxnpx.1. Respecter les licences et les droits distincts des vidéos tierces.

Questions, hypothèses, annotations et développement discuté par Mohamed Aziz Mrad. Une assistance IA a été utilisée dans le projet, notamment pour l'optimisation du code, l'exécution des tests et le repérage des données invalides. Les poses automatiques proviennent du jeu publié, sans entraînement d'un détecteur dans ce projet.

Le rapport décrit les commandes de contrôle utilisées dans l’espace de travail complet ; pour un clone GitHub sans médias, utiliser la commande `--skip-media-audit` ci-dessus.
