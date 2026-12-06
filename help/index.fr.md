---
hide:
  - navigation
---

# AutoLayoutTool

![Logo d'AutoLayoutTool](assets/AutoLayoutTool_logo.png){ align=right width=96 }

**AutoLayoutTool** est une extension QGIS qui crée une mise en page en un clic : une carte de la zone
choisie, avec une légende, une barre d'échelle et une flèche du nord. La taille de la carte est
calculée pour occuper la page dans les marges, et l'orientation de la page (portrait ou paysage) suit
la forme de la zone.

[Prise en main](quickstart.md){ .md-button .md-button--primary }
[Installation](install.md){ .md-button }

![AutoLayoutTool en action](https://raw.githubusercontent.com/sylsta/AutoLayoutTool/main/AutoLayoutTool/resources/help/AutoLayoutTool_visual_demo.gif)

## Trois façons de choisir la zone

| Mode | Zone de la carte |
|---|---|
| Emprise courante | Ce qu'affiche la carte de QGIS |
| Rectangle | Un rectangle dessiné sur la carte |
| Emprise de couches | L'emprise des couches cochées dans une liste, avec une zone tampon autour |

Voir [Créer une mise en page](usage/create.md) et [Emprise de couches](usage/layers.md).

## Principales fonctionnalités

- Orientation de la page choisie d'après la forme de la zone ; format de page tiré des réglages ou du
  format par défaut de QGIS.
- Carte aussi grande que possible dans les marges, centrée sur la page.
- Légende avec les couches et groupes visibles, barre d'échelle dans une unité adaptée (m, km, ft, mi),
  flèche du nord.
- Coin de la carte de chaque élément, titre de la légende, marge, nom de la mise en page et format de
  page réglables dans les [réglages](usage/settings.md).
- QGIS 3 et QGIS 4, interface en anglais, arabe, chinois, espagnol, français, grec, italien, portugais
  et russe.
