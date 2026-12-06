---
hide:
  - navigation
---

# AutoLayoutTool

![Logo di AutoLayoutTool](assets/AutoLayoutTool_logo.png){ align=right width=96 }

**AutoLayoutTool** è un plugin di QGIS che crea un layout di stampa con un clic: una mappa della zona
scelta, con una legenda, una barra della scala e una freccia nord. La dimensione della mappa è calcolata
per occupare la pagina entro i margini, e l'orientamento della pagina (verticale od orizzontale) segue
la forma della zona.

[Guida rapida](quickstart.md){ .md-button .md-button--primary }
[Installazione](install.md){ .md-button }

![AutoLayoutTool in azione](https://raw.githubusercontent.com/sylsta/AutoLayoutTool/main/AutoLayoutTool/resources/help/AutoLayoutTool_visual_demo.gif)

## Tre modi per scegliere la zona

| Modalità | Zona della mappa |
|---|---|
| Estensione corrente | Ciò che mostra la mappa di QGIS |
| Rettangolo | Un rettangolo disegnato sulla mappa |
| Estensione dei layer | L'estensione dei layer selezionati in un elenco, con uno spazio intorno |

Vedi [Creare un layout](usage/create.md) e [Estensione dei layer](usage/layers.md).

## Funzionalità principali

- Orientamento della pagina scelto in base alla forma della zona; formato della pagina preso dalle
  impostazioni o dal formato predefinito di QGIS.
- Mappa il più grande possibile entro i margini, centrata sulla pagina.
- Legenda con i layer e i gruppi visibili, barra della scala in un'unità adatta (m, km, ft, mi), freccia
  nord.
- Angolo della mappa di ogni elemento, titolo della legenda, margine, nome del layout e formato della
  pagina regolabili nelle [impostazioni](usage/settings.md).
- QGIS 3 e QGIS 4, interfaccia in arabo, cinese, francese, greco, inglese, italiano, portoghese, russo e
  spagnolo.
