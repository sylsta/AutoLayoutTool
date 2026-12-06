# Creare un layout

AutoLayoutTool crea un layout a partire da una zona della mappa, scelta in tre modi. Il layout è lo
stesso in tutte le modalità: cambia solo la zona della mappa.

| Pulsante | Modalità | Voce del menu (**Plugin → AutoLayoutTool**) | Scorciatoia |
|---|---|---|---|
| ![Estensione corrente](../assets/button_layout.png){ width=24 } | Estensione corrente | Crea un nuovo layout basato sull'estensione corrente | ++ctrl+exclam++ |
| ![Rettangolo](../assets/button_rectangle.png){ width=24 } | Rettangolo | *(solo nella barra degli strumenti)* | |
| ![Estensione dei layer](../assets/button_layers_extent.png){ width=24 } | Estensione dei layer | Crea un nuovo layout basato sull'estensione dei layer selezionati… | |

## Estensione corrente

La mappa del layout mostra ciò che mostra la mappa di QGIS. Prima ingrandisci e spostati sulla mappa di
QGIS, poi fai clic sul pulsante.

## Rettangolo

1. Fai clic sul pulsante rettangolo ![](../assets/button_rectangle.png){ width=20 } della barra degli
   strumenti: resta premuto.
2. Sulla mappa di QGIS, premi il pulsante del mouse, trascina, poi rilascia: il layout viene creato a
   partire dal rettangolo disegnato.

Lo strumento resta attivo: puoi disegnare più rettangoli di seguito. Fai di nuovo clic sul pulsante per
uscirne. Un semplice clic, senza trascinare, non disegna nulla: AutoLayoutTool chiede di fare clic e
trascinare.

## Estensione dei layer

Una finestra elenca i layer del progetto: la mappa del layout copre l'estensione dei layer
selezionati, con uno spazio intorno. Vedi [Estensione dei layer](layers.md).

## Contenuto del layout

- **Pagina**: il formato scelto nelle [impostazioni](settings.md) (per impostazione predefinita, quello
  che QGIS assegna ai nuovi layout), orizzontale quando la zona è più larga che alta, verticale
  altrimenti.
- **Mappa**: il più grande possibile sulla pagina, rispettando il margine su ogni lato, e centrata. Il
  margine è esatto su un asse e più grande sull'altro, perché la mappa mantiene le proporzioni della
  zona.
- **Legenda**: i layer visibili del progetto, nei loro gruppi. I gruppi senza layer visibili sono
  omessi. La legenda è ancorata per il suo angolo all'angolo della mappa: resta nella mappa qualunque
  sia la sua dimensione.
- **Barra della scala**: la sua unità è scelta da QGIS in base alla proiezione e alla scala della mappa:
  metri o chilometri per le proiezioni metriche e geografiche, piedi o miglia per quelle imperiali.
- **Freccia nord**.

Ogni elemento può essere posizionato in un altro angolo della mappa, oppure omesso: vedi
[Impostazioni](settings.md).

## Nome del layout

Il layout riceve il nome scelto nelle impostazioni (*Layout automatico* per impostazione predefinita).
Se esiste già un layout o un report con questo nome, AutoLayoutTool chiede cosa fare:

- **Elimina esistente**: il layout precedente viene sostituito;
- **Crea '*nome* (1)'**: il nuovo layout riceve il primo numero libero;
- **Annulla**: non viene creato nulla.
