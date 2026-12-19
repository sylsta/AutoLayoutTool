---
hide:
  - navigation
---

# AutoLayoutTool

![Logotipo de AutoLayoutTool](assets/AutoLayoutTool_logo.png){ align=right width=96 }

**AutoLayoutTool** es un complemento de QGIS que crea una composición de impresión con un clic: un mapa
de la zona elegida, con una leyenda, una barra de escala y una flecha norte. El tamaño del mapa se
calcula para ocupar la página dentro de los márgenes, y la orientación de la página (vertical u
horizontal) sigue la forma de la zona.

[Primeros pasos](quickstart.md){ .md-button .md-button--primary }
[Instalación](install.md){ .md-button }

![AutoLayoutTool en acción](https://raw.githubusercontent.com/sylsta/AutoLayoutTool/main/AutoLayoutTool/resources/help/AutoLayoutTool_visual_demo.gif)

## Tres formas de elegir la zona

| Modo | Zona del mapa |
|---|---|
| Extensión actual | Lo que muestra el mapa de QGIS |
| Rectángulo | Un rectángulo dibujado en el mapa |
| Extensión de capas | La extensión de las capas marcadas en una lista, con un espacio alrededor |

Véase [Crear una composición](usage/create.md) y [Extensión de capas](usage/layers.md).

## Funciones principales

- Orientación de la página elegida según la forma de la zona; tamaño de página tomado de la
  configuración o del tamaño predeterminado de QGIS.
- Mapa lo más grande posible dentro de los márgenes, centrado en la página.
- Leyenda con las capas y grupos visibles, barra de escala en una unidad adecuada (m, km, ft, mi),
  flecha norte.
- Esquina del mapa de cada elemento, título de la leyenda, margen, nombre de la composición y tamaño de
  página ajustables en la [configuración](usage/settings.md).
- Escala redondeada (1:25 000, 1:50 000…) y leyenda limitada a lo que muestra el mapa; ambas opciones se
  pueden desactivar.
- QGIS 3.0 a 4.99, interfaz en árabe, chino, español, francés, griego, inglés, italiano, portugués y
  ruso.

## Cómo citar

Si utiliza AutoLayoutTool en su trabajo, cítelo así:

> Théry, S. *AutoLayoutTool: one-click print layout creator for QGIS* [QGIS plugin]. CNRS, UMR 5281
> ART-Dev. <https://doi.org/10.13140/RG.2.2.25576.55047/1>

Añada la versión utilizada. El archivo [CITATION.cff](https://github.com/sylsta/AutoLayoutTool/blob/main/CITATION.cff) contiene todos los metadatos de
citación; en GitHub, el botón *Cite this repository* da la referencia en APA y BibTeX.

Autor: Sylvain Théry ([ORCID](https://orcid.org/0000-0001-5511-7343), [HAL](https://cv.hal.science/sylvain-thery),
[Google Scholar](https://scholar.google.fr/citations?user=n4aZu84AAAAJ)).
