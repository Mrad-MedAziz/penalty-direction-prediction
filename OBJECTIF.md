# Objectif scientifique et clôture

**Version 1 clôturée le 28 novembre 2026.**

## Question principale

L'historique individuel des directions de penalties permet-il de mieux prédire
la direction du penalty suivant qu'un historique global disponible au même moment ?

## Objectifs réalisés

- Construire une chaîne reproductible d'extraction, de géométrie et de classification.
- Comparer deux méthodes sur exactement les mêmes penalties de joueurs déjà observés.
- Interdire l'utilisation du tir courant et des autres matches du même jour dans
  l'historique disponible ; conserver les tentatives antérieures du même match.
- Étendre la couverture historique et documenter ses limites.
- Vérifier la sensibilité aux limites de la zone centrale.

## Objectif secondaire exploratoire

Examiner si des images avant la frappe permettent de mesurer des indices corporels
exploitables. Les essais de pose ont révélé des problèmes d'identité du joueur
suivi, d'occultation, de repères anatomiques et de synchronisation. Ils ne constituent
pas une validation de prédiction biomécanique. Les angles manuels restent des
mesures dans l'image, non des angles physiques calibrés.

## Conclusion autorisée

Sur l'échantillon enrichi, la méthode globale obtient 14/21 et la méthode individuelle
12/21. Ces résultats descriptifs ne démontrent ni supériorité générale ni absence
d'information dans les habitudes individuelles. Les observations sont peu nombreuses,
partiellement dépendantes et issues d'une couverture sélective.

## Suite éventuelle, hors de cette version

Vérifier indépendamment les images et les étiquettes, annoter talon/pointe/ballon
au moment choisi avant contact, puis tester une règle figée sur de nouveaux tirs
avec des joueurs distincts. Ne pas développer cette suite pour embellir les scores
existants. Aucun nouvel objectif de précision chiffrée n'est fixé sans justification.
