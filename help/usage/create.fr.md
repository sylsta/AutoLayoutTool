# Créer une mise en page

AutoLayoutTool crée une mise en page à partir d'une zone de la carte, choisie de trois façons. La mise
en page est la même quel que soit le mode : seule la zone de la carte change.

| Bouton | Mode | Entrée du menu (**Extensions → AutoLayoutTool**) | Raccourci |
|---|---|---|---|
| ![Emprise courante](../assets/button_layout.png){ width=24 } | Emprise courante | Création d'une mise en page basée sur l'extension courante du projet | ++ctrl+exclam++ |
| ![Rectangle](../assets/button_rectangle.png){ width=24 } | Rectangle | *(barre d'outils seulement)* | |
| ![Emprise de couches](../assets/button_layers_extent.png){ width=24 } | Emprise de couches | Création d'une mise en page basée sur l'emprise des couches sélectionnées… | |

## Emprise courante

La carte de la mise en page montre ce que montre la carte de QGIS. Zoomer et se déplacer d'abord sur la
carte de QGIS, puis cliquer sur le bouton.

## Rectangle

1. Cliquer sur le bouton rectangle ![](../assets/button_rectangle.png){ width=20 } de la barre
   d'outils : il reste enfoncé.
2. Sur la carte de QGIS, appuyer sur le bouton de la souris, faire glisser, puis relâcher : la mise en
   page est créée à partir du rectangle dessiné.

L'outil reste actif : on peut dessiner plusieurs rectangles à la suite. Cliquer de nouveau sur le
bouton pour le quitter. Un simple clic, sans glisser, ne dessine rien : AutoLayoutTool demande de
cliquer et faire glisser.

## Emprise de couches

Une fenêtre liste les couches du projet : la carte de la mise en page couvre l'emprise des couches
cochées, avec une zone tampon autour. Voir [Emprise de couches](layers.md).

## Contenu de la mise en page

- **Page** : le format choisi dans les [réglages](settings.md) (par défaut, celui que QGIS donne aux
  nouvelles mises en page), en paysage quand la zone est plus large que haute, en portrait sinon.
- **Carte** : aussi grande que possible sur la page, la marge étant respectée de chaque côté, et
  centrée. La marge est exacte sur un axe et plus grande sur l'autre, puisque la carte garde les
  proportions de la zone.
- **Légende** : les couches visibles du projet, dans leurs groupes. Les groupes sans couche visible
  sont omis. La légende est accrochée par son coin au coin de la carte : elle reste dans la carte
  quelle que soit sa taille.
- **Barre d'échelle** : son unité est choisie par QGIS d'après la projection et l'échelle de la carte :
  mètres ou kilomètres pour les projections métriques et géographiques, pieds ou miles pour les
  projections impériales.
- **Flèche du nord**.

Chaque élément peut être placé dans un autre coin de la carte, ou omis : voir [Réglages](settings.md).

## Nom de la mise en page

La mise en page reçoit le nom choisi dans les réglages (*Mise en page automatique* par défaut). Si une mise en
page ou un rapport de ce nom existe déjà, AutoLayoutTool demande quoi faire :

- **Supprimer l'existante** : l'ancienne mise en page est remplacée ;
- **Créer '*nom* (1)'** : la nouvelle mise en page reçoit le premier numéro libre ;
- **Annuler** : rien n'est créé.
