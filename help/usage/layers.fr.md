# Emprise de couches

Ce mode cadre la carte sur certaines couches du projet, par exemple votre zone d'étude, quoi
qu'affiche la carte de QGIS.

Cliquer sur le bouton **emprise de couches** ![](../assets/button_layers_extent.png){ width=20 } de la
barre d'outils, ou sur **Extensions → AutoLayoutTool → Création d'une mise en page basée sur
l'emprise des couches sélectionnées…**. Une fenêtre liste les couches du projet, dans leurs groupes.

## Choisir les couches

- Cocher les couches dont l'emprise doit être couverte par la carte. Cocher un groupe coche toutes ses
  couches.
- **Tout cocher** et **Tout décocher** cochent ou décochent toutes les couches d'un coup.
- Les couches visibles sont cochées à l'ouverture de la fenêtre, **sauf les services en ligne et les
  tuiles** (WMS, WMTS, tuiles XYZ comme OpenStreetMap, services ArcGIS, WCS, WFS, OGC API Features,
  tuiles vectorielles) : un fond de carte couvre souvent le monde entier et donnerait une carte du
  monde. On peut tout de même les cocher.
- Les couches sans emprise (couche vide ou invalide) sont grisées. Les tables sans géométrie ne sont
  pas listées.

Le bouton **OK** est disponible dès qu'au moins une couche est cochée.

!!! note "Les couches cochées servent seulement au cadrage"
    Les couches cochées servent uniquement à calculer la zone de la carte. Comme dans les autres modes,
    la carte et la légende montrent les couches **visibles** dans QGIS. Une couche masquée dans QGIS
    peut être cochée : elle cadre la carte, mais n'y apparaît pas.

## Zone tampon

**Zone tampon (% de chaque côté)** ajoute de l'espace autour des couches : 5 % (la valeur par défaut) ajoute
5 % de la largeur à gauche et à droite, et 5 % de la hauteur en haut et en bas, pour que les entités ne
touchent pas le cadre de la carte. La valeur va de 0 à 50 % ; la dernière valeur utilisée est
mémorisée.

## Détails

- Les couches dans une autre projection sont reprojetées dans celle du projet avant de combiner leurs
  emprises. Une couche qui ne peut pas être reprojetée est ignorée, avec un message.
- Un point isolé donne une zone de 1 km × 1 km autour de lui ; des points alignés donnent une zone
  carrée.
- Quand le projet n'a aucune couche, ou aucune couche ayant une emprise, la fenêtre ne s'ouvre pas et
  un message en donne la raison.
