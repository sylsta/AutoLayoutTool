# Dépannage

AutoLayoutTool affiche ses messages dans la barre de messages, au-dessus de la carte. Le détail est
écrit dans le journal de QGIS : **Vue → Panneaux → Journal des messages**, onglet *AutoLayoutTool*.
Joindre ce journal à un signalement de bug.

| Message | Cause et solution |
|---|---|
| *Aucune donnée chargée - abandon* | La zone de la carte est vide (aucune couche, ou carte sans emprise). Charger une couche ou zoomer sur les données. |
| *Cliquez et faites glisser sur la carte pour dessiner un rectangle* | L'outil rectangle a reçu un simple clic. Appuyer sur le bouton de la souris, faire glisser, puis relâcher. |
| *La marge (… mm) est trop grande pour le format de page - abandon* | Les marges ne laissent pas de place à la carte. Réduire la marge ou choisir un format plus grand dans les [réglages](usage/settings.md). |
| *Format de page '…' inconnu - utilisation du format par défaut de QGIS* | Le format enregistré n'existe pas dans ce QGIS. Choisir de nouveau un format dans les réglages. |
| *Le projet ne contient aucune couche* / *Aucune couche du projet n'a d'emprise spatiale* | Le mode emprise de couches a besoin d'au moins une couche avec des géométries. |
| *La couche '…' n'a pas pu être reprojetée - ignorée* | La couche ne peut pas être convertie dans la projection du projet ; vérifier sa projection. |
| *Impossible de calculer une emprise pour les couches sélectionnées* | Aucune des couches cochées n'a d'emprise utilisable. |
| *Échec de la création de la mise en page : …* | Erreur inattendue. La signaler avec le contenu du journal. |

## Le fond de carte donne une carte du monde

En mode emprise de couches, décocher les services en ligne et les tuiles (OpenStreetMap, WMS…) : leur
emprise est souvent le monde entier. Ils sont décochés par défaut.

## La légende liste trop de couches

La légende montre les couches visibles dans QGIS. Masquer les couches inutiles avant de créer la mise
en page, ou modifier la légende dans le composeur.

## Signaler un bug

Signaler les bugs sur le [gestionnaire de tickets](https://github.com/sylsta/AutoLayoutTool/issues),
avec la version de QGIS, les étapes pour reproduire le problème et le contenu de l'onglet
*AutoLayoutTool* du journal.
