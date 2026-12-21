# Esempio di contributo CSV locale

Questa lezione è rivolta a [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Intermedio. **Tempo stimato:** 45–90 minuti, esclusi la configurazione e
il download delle dipendenze.

Questo server scritto per il curriculum usa l'SDK ufficiale Python per dimostrare
un contributo utile senza database, modelli, chiave API o servizi di rete.
Utilizza `mcp==2.3.0` e CPython `3.13.17`. La versione minima di Python dell'SDK
è la 3.10; gli altri runtime non sono stati convalidati completamente per questo esempio.

## Cosa farai

Esegui un client che avvia un server locale, ne individua lo strumento e gli chiede di
riepilogare, filtrare e convertire CSV (valori separati da virgole) testo. Poi modifica
il filtro del client e prevedi il risultato. Ti serviranno conoscenze di base di Python, JSON,
terminale e chiamate agli strumenti MCP acquisite nella
[lezione della community](../../README.md).

Ti servirà una copia locale di questo repository, CPython `3.13.17`, un terminale,
e accesso alla rete per installare i pacchetti bloccati a versioni specifiche. Non servono un account o una chiave API.
Usa dati sintetici: non inserire dati CSV personali o riservati nel codice di esempio, nei problemi pubblici o nei log.
di esempio.

## Configurazione ed esecuzione

Dalla directory radice del repository, entra nella directory dell'esempio e crea un ambiente Python isolato. L'installazione dei pacchetti richiede accesso alla rete; l'esecuzione dell'esempio no.
L'installazione dei pacchetti richiede accesso alla rete; l'esecuzione dell'esempio no.
L'esecuzione dell'esempio non richiede accesso alla rete.

In Windows PowerShell, con la versione di CPython selezionata in `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

Su macOS o Linux:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Controlla l'output della versione prima di continuare. I test e il client sono stati eseguiti su
Linux con CPython `3.13.17`. I passaggi precisi per creare un nuovo ambiente virtuale e usare
CPython `3.13.17` su macOS e Windows sono **NON VERIFICATI** perché non sono stati eseguiti. In Windows con CPython
, si sono verificati timeout intermittenti durante l'individuazione e `3.13.14`l'arresto; non indicano necessariamente un errore di configurazione.
l'arresto; non indicano necessariamente un errore di configurazione.
Per il solo utilizzo a runtime, installa `requirements.txt` invece; il comando di test
richiede `requirements-test.txt`.

Il client avvia `csv_server.py` con lo stesso interprete, invia un effettivo
`server/discover`, verifica e adotta il risultato, elenca lo strumento e chiama tutte le
tre operazioni. Fissa la revisione moderna; non ripiega su un handshake di inizializzazione
legacy. Gli errori vengono propagati anziché essere stampati
come risultati riusciti. Il server scrive i messaggi del protocollo solo su stdout;
la diagnostica dell'SDK va su stderr.

L'output JSON include `protocol: "2026-07-28"`, uno strumento denominato
`csv_processor`, un riepilogo con `rowCount: 2`, un filtro che restituisce Grace a
New York e due record convertiti. `supported_versions` è l'effettivo
elenco annunciato dal server, non un'aspettativa codificata a priori che supporti
una sola revisione.

## Prova un filtro diverso

1. Apri `client.py` in un editor di testo. Trova `filter_value="York"` e modifica
   `York` in `London`. Salva il file.
2. Dalla directory dell'esempio, riesegui il client usando lo stesso interprete:
   `.\.venv\Scripts\python.exe client.py` in PowerShell oppure
   `.venv/bin/python client.py` su macOS/e Linux.
3. In `results.filter`, aspettati `filteredRowCount` che sia `1` e `data` che
   contenga Ada a Londra invece di Grace a New York. Il riepilogo e
   la conversione continueranno a contenere entrambi i record.
4. Modifica `London` di nuovo in `York` e salva. Riesegui il client e i test per
   ripristinare e verificare l'esempio originale.

Perché il filtro ha trovato Londra? Verifica se il valore del filtro compare
come sottostringa letterale con distinzione tra maiuscole e minuscole nel campo `city` .

## Risoluzione dei problemi

- **La versione di Python è diversa o il comando non viene trovato:** installa CPython
  `3.13.17` e assicurati che l'interprete con versione specifica sia nel percorso del terminale.
  Ricrea l'ambiente virtuale con quell'interprete.
- **L'installazione dei pacchetti non riesce:** controlla l'accesso alla rete e riesegui il comando di installazione
  da questa directory. I requisiti dei test installano anche l'SDK.
- **`No module named mcp` oppure `pytest`:** usa Python dell'ambiente virtuale
  indicato sopra e installa `requirements-test.txt` in quell'ambiente.
- **`server/discover` va in timeout:** verifica che l'ambiente virtuale usi la
  versione di Python e le dipendenze documentate, quindi riprova. Il client attende
  dieci secondi per una risposta; l'avvio lento del server può superare tale limite.
- **Errore relativo alle intestazioni CSV o alla larghezza delle righe:** fornisci intestazioni univoche e non vuote
  e lo stesso numero di campi in ogni riga. Vedi i limiti riportati sotto.
- **Il client o i test non riescono dopo l'esperimento con il filtro:** ripristina `York` in
  `client.py`; il test del client documentato si aspetta l'esempio originale.

## Contratto dello strumento

Tutte le chiamate richiedono `csv_data` (testo CSV) e `operation`.

| Operazione | Argomenti aggiuntivi | Risultato strutturato |
| --- | --- | --- |
| `summary` | Nessuno | Colonne, conteggi, prime cinque righe di esempio |
| `filter` | `filter_column`, `filter_value` | Conteggi e record corrispondenti |
| `convert` | Nessuno | `columns`, `rowCount`, tutte le righe in `data` |

I campi del riepilogo sono `columns`, `columnCount`, `rowCount`, e `sampleRows`.
I campi del filtro sono `originalRowCount`, `filteredRowCount`, e `data`.

Il filtro cerca una **sottostringa letterale** , non un'espressione regolare
. Un valore di filtro vuoto corrisponde a ogni riga. Gli argomenti di filtro per
un'altra operazione sono errori. La conversione conserva i valori come stringhe,
inclusi identificatori come `"001"`. Un CSV con la sola intestazione è valido e restituisce
zero righe di dati.

Il server accetta al massimo 16.384 byte UTF-8, 100 righe di dati e 32 colonne.
Le intestazioni devono essere non vuote e univoche e ogni record deve avere la stessa larghezza
dell'intestazione. Sono supportate virgole e nuove righe tra virgolette. I record vuoti senza campi
vengono rifiutati come incompatibili per larghezza. Input mancanti, operazioni non supportate,
CSV non valido e superamento dei limiti producono risultati di errore visibili per lo strumento.

Il server non accetta URL, non apre file, non valuta formule né deduce
tipi di dati numerici. La conversione restituisce record compatibili con JSON; non
esporta un foglio di calcolo. Questi sono limiti a livello applicativo, non limiti
di dimensione dei messaggi o di frequenza a livello di trasporto. Un host dovrebbe comunque limitare i messaggi in ingresso,
la concorrenza e le risorse complessive del processo. Questo esercizio locale non
dimostra la distribuzione HTTP remota, l'autenticazione o la pubblicazione nel registro
o l'integrazione con l'interfaccia dell'host.

## Test

`python -m pytest -q` verifica l'SDK ufficiale installato usando veri sottoprocessi
stdio, non un trasporto simulato. Copre l'individuazione, lo schema di input generato,
tutte e tre le operazioni, il filtraggio letterale, i campi tra virgolette, i valori
stringa conservati, i risultati vuoti, l'input non valido, i limiti esatti e le violazioni dei limiti,
e il client documentato. Un test del protocollo grezzo verifica i metadati moderni,
gli envelope completi dei risultati e il rifiuto di versioni non supportate
senza inviare `initialize`.

Non è previsto un passaggio di compilazione/per questi file sorgente Python. Installazione,
importazioni, test e un'esecuzione end-to-end del client sono le verifiche eseguibili
pertinenti; non si tratta di una build di distribuzione pacchettizzata.

## Riferimenti

Il comportamento CSV è codice del curriculum, non una libreria standard MCP integrata.
Per esplorare le API dell'SDK utilizzate qui, consulta:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, schemi derivati dai tipi e nome ufficiale del pacchetto.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  registrazione degli strumenti e servizio stdio.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` per gli errori applicativi visibili.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  modalità client fissata a una versione specifica e individuazione tipizzata/elenco/risultati delle chiamate.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` e `adopt`.

Riferimento del protocollo:
[Versionamento e compatibilità MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Punti chiave

Il client individua uno strumento locale e lo chiama con testo CSV. Il server
restituisce risultati strutturati, conserva le stringhe e rifiuta input non validi.

## Prossimi passi

Torna alla [lezione della community](../../README.md), oppure prosegui con
[Lezioni dalle prime adozioni](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->