# Impostazioni

Apri le impostazioni con il pulsante **impostazioni** ![](../assets/button_config.png){ width=20 } della
barra degli strumenti, **Plugin → AutoLayoutTool → Configurazione personalizzata di AutoLayoutTool**,
oppure ++ctrl+"*"++.

## Opzioni del layout

| Impostazione | Predefinito | Ruolo |
|---|---|---|
| Freccia nord | Angolo superiore sinistro | Angolo della mappa dove si trova la freccia nord, oppure *Nessuno* |
| Barra della scala | Angolo superiore destro | Angolo della barra della scala, oppure *Nessuno* |
| Legenda | Angolo inferiore sinistro | Angolo della legenda, oppure *Nessuno* |
| Titolo della legenda | Legenda | Titolo mostrato in cima alla legenda |
| Margine (mm) | 10 | Spazio minimo tra la mappa e il bordo della pagina (da 0 a 200 mm) |
| Nome del layout | Layout automatico | Nome dei layout creati |
| Dimensione del layout | Predefinito di QGIS | Formato della pagina (A4, A3, Letter…); *Predefinito di QGIS* usa il formato che QGIS assegna ai nuovi layout, indicato tra parentesi |
| Scala della mappa arrotondata | sì | Arrotonda la scala al valore superiore: 1:25 000, 1:50 000… La mappa mantiene le sue dimensioni e mostra un po' più dell'area scelta |
| Legenda limitata a ciò che mostra la mappa | sì | Nasconde i simboli e i layer non visibili sulla mappa |

Il titolo della legenda e il nome del layout predefiniti sono mostrati nella lingua di QGIS. Una
volta modificati, vengono mantenuti così come sono stati scritti.

Due elementi non possono condividere un angolo: scegliere un angolo già usato imposta l'altro elemento
su *Nessuno*.

Quando il margine non lascia spazio alla mappa nel formato scelto, non viene creato nessun layout e un
messaggio lo indica.

## Opzioni dell'interfaccia

**Mostra l'icona di configurazione nella barra degli strumenti** e **Mostra l'icona di aiuto nella barra
degli strumenti** nascondono o mostrano questi due pulsanti. Le voci del menu restano disponibili.

## Salvare le impostazioni

- **OK** applica le impostazioni fino alla chiusura di QGIS.
- **Salva valori** le conserva per le sessioni successive. Sono salvate nel tuo profilo QGIS: gli
  aggiornamenti del plugin le conservano.
- **Ripristina valori predefiniti** rimette i valori predefiniti nella finestra; i valori salvati
  vengono eliminati facendo clic su **OK**, e conservati se fai clic su **Annulla**.

La finestra si apre con le impostazioni in uso, comprese quelle applicate con **OK** senza salvarle;
**Annulla** non le modifica.

## Guida visiva

Il pulsante **aiuto** ![](../assets/button_help.png){ width=20 } della barra degli strumenti, **Plugin →
AutoLayoutTool → Guida visiva di AutoLayoutTool** oppure ++ctrl+shift+f4++ mostra un'animazione del
plugin al lavoro.

## Guida online

**Plugin → AutoLayoutTool → Guida online di AutoLayoutTool** apre questa documentazione nel browser
web, nella lingua di QGIS se disponibile, altrimenti in inglese.
La stessa voce si trova nel menu di QGIS **Aiuto → Plugin → AutoLayoutTool**.
