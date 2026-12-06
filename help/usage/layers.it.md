# Estensione dei layer

Questa modalità inquadra la mappa su alcuni layer del progetto, ad esempio la tua zona di studio,
qualunque cosa mostri la mappa di QGIS.

Fai clic sul pulsante **estensione dei layer** ![](../assets/button_layers_extent.png){ width=20 } della
barra degli strumenti, oppure su **Plugin → AutoLayoutTool → Crea un nuovo layout basato
sull'estensione dei layer selezionati…**. Una finestra elenca i layer del progetto, nei loro gruppi.

## Scegliere i layer

- Seleziona i layer la cui estensione deve essere coperta dalla mappa. Selezionare un gruppo seleziona
  tutti i suoi layer.
- **Seleziona tutti** e **Deseleziona tutti** cambiano tutti i layer in una volta.
- I layer visibili sono selezionati all'apertura della finestra, **tranne i servizi online e i tile**
  (WMS, WMTS, tile XYZ come OpenStreetMap, servizi ArcGIS, WCS, WFS, OGC API Features, tile
  vettoriali): una mappa di base copre spesso il mondo intero e darebbe una mappa del mondo. Puoi
  comunque selezionarli.
- I layer senza estensione (layer vuoto o non valido) sono in grigio. Le tabelle senza geometria non
  sono elencate.

Il pulsante **OK** è disponibile non appena almeno un layer è selezionato.

!!! note "I layer selezionati servono solo a inquadrare"
    I layer selezionati servono solo a calcolare la zona della mappa. Come nelle altre modalità, la
    mappa e la legenda mostrano i layer **visibili** in QGIS. Un layer nascosto in QGIS può essere
    selezionato: inquadra la mappa, ma non vi compare.

## Spazio intorno

**Spazio intorno (% su ogni lato)** aggiunge spazio intorno ai layer: 5 % (il valore predefinito)
aggiunge il 5 % della larghezza a sinistra e a destra, e il 5 % dell'altezza in alto e in basso, perché
gli elementi non tocchino la cornice della mappa. Il valore va da 0 a 50 %; l'ultimo valore usato viene
ricordato.

## Dettagli

- I layer in un'altra proiezione vengono riproiettati in quella del progetto prima di combinarne le
  estensioni. Un layer che non può essere riproiettato viene ignorato, con un messaggio.
- Un punto isolato dà una zona di 1 km × 1 km intorno a sé; punti allineati danno una zona quadrata.
- Se il progetto non ha nessun layer, o nessun layer con un'estensione spaziale, la finestra non si
  apre e un messaggio ne indica il motivo.
