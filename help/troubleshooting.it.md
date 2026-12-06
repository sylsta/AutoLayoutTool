# Risoluzione dei problemi

AutoLayoutTool mostra i suoi messaggi nella barra dei messaggi, sopra la mappa. I dettagli sono scritti
nel registro di QGIS: **Visualizza → Pannelli → Messaggi di log**, scheda *AutoLayoutTool*. Allega
questo registro a ogni segnalazione di errore.

| Messaggio | Causa e soluzione |
|---|---|
| *Nessun dato caricato - interruzione* | La zona della mappa è vuota (nessun layer, o una mappa senza estensione). Carica un layer o ingrandisci i tuoi dati. |
| *Fai clic e trascina sulla mappa per disegnare un rettangolo* | Lo strumento rettangolo ha ricevuto un semplice clic. Premi il pulsante del mouse, trascina, poi rilascia. |
| *Il margine (… mm) è troppo grande per il formato della pagina - interruzione* | I margini non lasciano spazio alla mappa. Riduci il margine o scegli una pagina più grande nelle [impostazioni](usage/settings.md). |
| *Formato di pagina '…' sconosciuto - uso del formato predefinito di QGIS* | Il formato salvato non esiste in questo QGIS. Scegli di nuovo un formato nelle impostazioni. |
| *Nessun layer nel progetto* / *Nessun layer con estensione spaziale nel progetto* | La modalità estensione dei layer richiede almeno un layer con geometrie. |
| *Il layer '…' non può essere riproiettato - ignorato* | Il layer non può essere convertito nella proiezione del progetto; controlla la sua proiezione. |
| *Impossibile calcolare un'estensione per i layer selezionati* | Nessuno dei layer selezionati ha un'estensione utilizzabile. |
| *Creazione del layout non riuscita: …* | Errore imprevisto. Segnalalo con il contenuto del registro. |

## La mappa di base dà una mappa del mondo

Nella modalità estensione dei layer, deseleziona i servizi online e i tile (OpenStreetMap, WMS…): la loro
estensione è spesso il mondo intero. Sono deselezionati per impostazione predefinita.

## La legenda elenca troppi layer

La legenda mostra i layer visibili in QGIS. Nascondi i layer che non vuoi prima di creare il layout,
oppure modifica la legenda nella finestra del layout.

## Segnalare un errore

Segnala gli errori nel [sistema di segnalazione](https://github.com/sylsta/AutoLayoutTool/issues), con
la tua versione di QGIS, i passaggi per riprodurre il problema e il contenuto della scheda
*AutoLayoutTool* del registro.
