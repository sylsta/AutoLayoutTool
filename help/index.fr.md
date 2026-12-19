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
- Échelle arrondie (1:25 000, 1:50 000…) et légende limitée à ce que montre la carte ; les deux sont
  désactivables.
- QGIS 3.0 à 4.99, interface en anglais, arabe, chinois, espagnol, français, grec, italien, portugais
  et russe.

## Citer AutoLayoutTool

Si vous utilisez AutoLayoutTool dans vos travaux, merci de le citer :

> Théry, S. *AutoLayoutTool: one-click print layout creator for QGIS* [QGIS plugin]. CNRS, UMR 5281
> ART-Dev. <https://doi.org/10.13140/RG.2.2.25576.55047/1>

Ajoutez la version utilisée. Le fichier [CITATION.cff](https://github.com/sylsta/AutoLayoutTool/blob/main/CITATION.cff) contient toutes les métadonnées de
citation ; sur GitHub, le bouton *Cite this repository* donne la référence en APA et en BibTeX.

Auteur : Sylvain Théry ([ORCID](https://orcid.org/0000-0001-5511-7343), [HAL](https://cv.hal.science/sylvain-thery),
[Google Scholar](https://scholar.google.fr/citations?user=n4aZu84AAAAJ)).
