# Client di elicitation in modalità URL in Java

> Questa lezione si basa sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questo è un porting in Java di `url_client.py`, il client della lezione
[laboratorio sulla modalità URL](../../README.md#run-the-url-mode-lab). Usa solo la moderna
API (`io.modelcontextprotocol.modern`) dell'ufficiale
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
e comunica con il server Python `url_server.py`. Per questo laboratorio non esiste un server Java.

Il client mostra il nome del server, l'URL completo e l'host di destinazione, quindi
chiede conferma prima di aprire qualsiasi elemento. Non invia mai una richiesta all'URL stesso e
conosce l'esito solo riprovando la `tools/call`.

## Prerequisiti

- Temurin JDK 25 (verificato con 25.0.5.1+2) e Maven 3.9.x.
- L'ambiente [della soluzione Python](../python/README.md) esegue
  `url_server.py` e il controllo di parità.

## Compilazione e test

In `solution/java`:

```powershell
mvn -B -ntp verify
```

Attendi `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` e
`BUILD SUCCESS`. La compilazione scrive `target/url-client.jar`.

## Esecuzione

Con STDIO, il client avvia `../python/url_server.py` con `python` da
tuo `PATH`. Attiva l'ambiente Python, quindi in `solution/java`:

```powershell
java -jar target/url-client.jar
```

Aggiungi `--python <path>` per usare un altro interprete, `--no-browser` per stampare l'
URL invece di aprire un browser, oppure `--city` per cambiare città.

Digita `open`. Si apre la pagina nel browser predefinito. Accedi come `local-process`,
inserisci una chiave inventata, ad esempio `demo-key-12345`, e seleziona **Connetti**. Torna a
il terminale e premi Invio.

Per HTTP, avvia il server in `solution/python` con l'ambiente attivo:

```powershell
python -W error url_server.py --http
```

Quindi, in un altro terminale in `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Il client invia `Bearer local-alice`, quindi accedi alla pagina come `local-alice`.
Questa esecuzione ha usato `--no-browser`, e Invio è stato premuto una volta prima che il passaggio del browser
fosse completato. La porta e l'ID del link cambiano a ogni esecuzione:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

Riavvia il server, esegui di nuovo il client e digita `decline` per visualizzare chiaramente un risultato
non riuscito:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Verifica la parità con il client Python

Con l'ambiente Python attivo, in `solution/java`, dopo la compilazione:

```powershell
python -W error parity_check.py
```

Attendi `Ran 6 tests` e `OK`. Ogni scenario avvia un nuovo `url_server.py`,
perché il server memorizza una chiave connessa. Lo script digita le
risposte della persona e simula il browser: carica la pagina, quindi invia il modulo con
il proprio `Origin`. Non si apre alcun browser reale. I test dimostrano che:

- `test_http_open_connect_and_retry`: una volta mascherati porte e ID dei link, le
  trascrizioni Java e Python sono identiche. Entrambe mostrano il consenso, un
  tentativo anticipato, il passaggio del browser e poi `complete:`.
- `test_http_decline`: trascrizioni identiche che terminano con `error: decline:`.
- `test_http_unrecognized_answer_cancels`: trascrizioni identiche; una
  risposta non riconosciuta annulla l'operazione e non apre mai il browser.
- `test_stdio_open_connect_and_retry`: trascrizioni identiche su STDIO, con
  l' `local-process` accesso.
- `test_unknown_result_type_is_invalid_not_complete`: un proxy modifica il
  finale `resultType` in `mystery`, e il client Java fallisce invece di
  stampare un risultato.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: un proxy rimuove
  il `resultType`finale, e il client Java accetta il risultato come completo.
  Vedi [Cosa fa e cosa non fa qui l'SDK Java](#what-the-java-sdk-does-and-doesnt-do-here).

I test JUnit in `UrlClientTest` coprono l'ispezione degli URL, l'escape dei caratteri di controllo
e dei caratteri simili, il consenso e il mancato doppio accesso a un link.

## Passaggi dell'esercizio e prove

Questi sono i sei passaggi dell'esercizio di parità Java della lezione.

1. **Pubblicizzare `elicitation.url` a ogni richiesta.** Il client registra solo
   un gestore URL con `ToolSpec.urlElicitation`, e l'SDK crea le funzionalità client di ciascuna
   richiesta a partire dai gestori registrati. `url_server.py`
   rifiuta una richiesta senza `elicitation.url` con `-32021` prima di creare
   un link, così sia la prima chiamata sia il tentativo anticipato lo dimostrano.
2. **Mostrare il server, l'URL completo e l'host, quindi chiedere.** Vedi
   `UrlModeUser.consent`; le trascrizioni corrispondono a quelle del client Python.
3. **Aprire solo dopo `open`.** Solo `open` chiama `java.awt.Desktop.browse` (oppure
   stampa l'URL con `--no-browser`). Il client non ha alcun percorso di codice che invii
   una richiesta all'URL. `onlyOpenStartsTheBrowser` verifica la regola del consenso.
4. **Riprovare la chiamata originale.** Ogni `callOnce()` invia una nuova richiesta JSON-RPC
   con un nuovo ID. Il tentativo mantiene gli stessi argomenti, l'esatto `requestState`,
   e `inputResponses.connect`. Il server accetta lo stato sigillato, che
   associa al chiamante e agli argomenti, e completa l'operazione.
5. **Rifiutare un `resultType`.** sconosciuto. L'SDK fa questo, come
   `test_unknown_result_type_is_invalid_not_complete` mostra. Un
   `resultType` assente è una lacuna nota, descritta più avanti.
6. **Stampare le stesse righe del client Python.** I quattro test delle trascrizioni
   confrontano l'output completo, comprese le righe `complete:` e `error: decline:` .

## Cosa fa e cosa non fa qui l'SDK Java

- **Fa:** `ToolSpec.callOnce()` restituisce un `CallToolResult` oppure un
  `InputRequiredResult`, quindi il client esegue autonomamente i cicli e stampa ogni
  `input_required` riga, come fa il client Python. `call()` eseguirebbe i cicli
  al posto tuo tramite il gestore registrato; vedi
  [Eseguire autonomamente i cicli](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Fa:** Ogni richiesta dichiara solo le modalità di elicitation per cui esiste un
  gestore. Questo client dichiara solo la modalità URL. Il client Python dichiara insieme le modalità modulo
  e URL, perché il suo SDK le pubblicizza entrambe per una singola callback.
- **Non fa:** Rifiutare un `resultType`assente. Dal 2026-07-28, un risultato
  include `resultType`, e un client considera un valore assente come `complete` solo
  per i server che eseguono revisioni precedenti. Java SDK 2.2.0 decodifica un valore assente come
  `complete` per ogni server e i record decodificati non indicano se il valore
  era assente, quindi questo client non può aggiungere il controllo. `url_client.py` lo rifiuta.
- **Diverso per scelta progettuale:** La fine dell'input nel terminale viene considerata `cancel`.
  Il client Python si interrompe con un `EOFError`.
- **Diverso per scelta progettuale:** Il client analizza gli URL con `java.net.URI`, che
  è più rigoroso di quello di Python, `urlsplit`. Annulla un URL che `URI` non è possibile analizzare.
  Legge l'host dall'autorità non elaborata, quindi anche gli host non ASCII mostrano l'avviso relativo al
  Punycode.
- **NON VERIFICATO:** Aprire un browser reale con `Desktop.browse`. I controlli automatizzati
  usano `--no-browser`, quindi non viene avviato alcun browser.
- **Non trattati:** Un server Java in modalità URL, la modalità modulo, Tasks e altre
  estensioni.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->