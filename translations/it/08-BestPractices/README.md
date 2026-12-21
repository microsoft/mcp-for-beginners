# Best practice per lo sviluppo MCP

[![Video della lezione sulle best practice per lo sviluppo MCP](../../../translated_images/it/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Il video è integrativo. Per il protocollo corrente, usa le indicazioni con versione e gli esempi eseguibili
qui sotto.

## Panoramica

Crea strumenti affidabili per il Model Context Protocol (MCP) verificando tre aspetti:
i messaggi tra client e server, il comportamento della tua applicazione e i
servizi esterni che richiama. Il superamento di un test unitario, da solo, non dimostra che
client e server possano comunicare né che una distribuzione sia pronta per la produzione.

Questa lezione fa riferimento alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Include un server e un client MCP Python locali, oltre a un esercizio facoltativo
sull'affidabilità di SQLite. Gli esempi usano dati fittizi e non richiedono un
account cloud né una chiave API di un modello.

**Livello:** Intermedio. **Durata:** 20–40 minuti, esclusi configurazione e download.

## Prima di iniziare

Completa [Implementazione pratica](../04-PracticalImplementation/README.md)
o un esercizio equivalente sul primo server e client MCP. Dovresti avere familiarità
con le funzioni Python, gli oggetti JSON, gli strumenti da riga di comando e i termini
*client*, *server*, e *strumento*. Non è necessaria esperienza di distribuzione in produzione.

Inizia con la ricerca di documenti qui sotto, quindi usa i relativi test per collegare ogni
pratica a un risultato osservabile. Dopo la verifica delle conoscenze, scegli la
lezione facoltativa sull'affidabilità oppure prosegui con i casi di studio.

## Obiettivi di apprendimento

Al termine di questa lezione, saprai:

- Progettare strumenti mirati con input limitati e output strutturati.
- Distinguere gli errori di protocollo dai problemi di esecuzione degli strumenti.
- Comporre strumenti senza nascondere gli errori né ripetere scritture dall'esito incerto.
- Testare separatamente il comportamento dell'applicazione, la comunicazione client-server e i messaggi
  grezzi.
- Pianificare controlli degli accessi, monitoraggio, memorizzazione nella cache e test delle prestazioni senza
  confondere un esercizio con una distribuzione in produzione.

## Principi fondamentali di MCP

MCP usa JSON-RPC 2.0 (Le richieste identificano un metodo e hanno un ID che consente di associare
la risposta), non una raccolta standardizzata di endpoint REST come
`GET /tools` oppure `POST /mcp/execute`. Per Streamable HTTP, invia i metodi JSON-RPC
all'endpoint POST MCP del server. Con stdio, scambia messaggi delimitati da newline
con il processo server attraverso i relativi flussi standard di input e output.

Un SDK (kit di sviluppo software) fornisce codice per implementare un client o un
server. Uno schema descrive la forma e i limiti dell'input o dell'output.
L'autorizzazione determina se un chiamante identificato può eseguire un'azione.
Un'operazione è *idempotente* se ripeterla non ripete il suo effetto.

### Inizia con il rilevamento e una chiamata a uno strumento

L'esempio locale più avanti in questa lezione segue questi passaggi:

1. Il client chiede al server quali versioni del protocollo e funzionalità
   offre. Questo passaggio si chiama *rilevamento* e usa `server/discover`.
2. Il client verifica che il server offra `2026-07-28` e chiama
   `search_documents`. I test controllano anche gli strumenti disponibili.
3. Il server restituisce un risultato; il client verifica la presenza di un errore dello strumento e
   convalida il risultato prima di usarlo.

Ogni richiesta include la versione del protocollo, l'identità del client e le
funzionalità del client in un oggetto di metadati denominato `_meta`. Questi metadati non dimostrano l'
identità: le operazioni protette richiedono comunque autenticazione e autorizzazione.
In questa revisione, le richieste non si basano su un handshake MCP o su una sessione di protocollo.

Per Streamable HTTP, invia gli header `MCP-Protocol-Version` e `Mcp-Method` .
Invia anche `Mcp-Name` per `tools/call`, `resources/read`, e `prompts/get`.
Il valore di ogni header deve corrispondere al campo corrispondente nel corpo della richiesta.
L'esercizio locale usa stdio, quindi non verifica questi header HTTP.

### Funzionalità da verificare quando servono

L'esempio usa un piccolo sottoinsieme di MCP. Se la tua applicazione aggiunge altre
funzionalità, testale separatamente:

| Se la tua applicazione ha bisogno di... | Verifica questo comportamento |
| --- | --- |
| Risultati o risposte riutilizzabili | `resultType` è `"complete"` oppure `"input_required"`, oppure `"task"` quando è stata negoziata l'estensione Tasks. Rifiuta i valori non riconosciuti. Il rilevamento, gli elenchi e le letture delle risorse includono indicazioni di cache: `ttlMs` descrive per quanto tempo una risposta può essere riutilizzata, mentre `cacheScope` descrive dove può essere riutilizzata. |
| Notifiche di modifica | Attiva `subscriptions/listen`. Una notifica di modifica è separata dagli aggiornamenti sullo stato di avanzamento di una singola richiesta. |
| Più di uno scambio per completare una richiesta | Una richiesta con più round trip (MRTR) prosegue con lo stesso `requestState` e un nuovo ID JSON-RPC. Prima di considerare attendibile tale stato, il server ne verifica integrità, chiamante, richiesta di origine e scadenza. |
| Attività di lunga durata | Usa l'estensione Tasks facoltativa anziché la precedente API Tasks sperimentale di `2025-11-25`. Un ID Task non impedisce scritture duplicate. |

Usa un SDK che implementi la revisione selezionata, quindi testa i messaggi inviati
sul trasporto effettivo. Un'importazione riuscita o una sola impostazione della versione
non stabiliscono la compatibilità. Il supporto per i client meno recenti è una scelta separata
che richiede test specifici. La [regole di versionamento][versioning],
[associazione al trasporto][http]e il [changelog][changelog] forniscono i dettagli.

## Best practice ufficiali MCP

### Controllo dell'utente e autorizzazione

La [specifica degli strumenti][tools] raccomanda l'intervento umano, la visibilità delle
attività degli strumenti e le richieste di conferma, soprattutto per le operazioni sensibili. Non
impone **una** specifica interfaccia utente né una nuova finestra di conferma
prima di ogni chiamata a uno strumento. Scegli una politica di approvazione dell'applicazione che
rifletta il rischio dell'operazione; non usare mai l'approvazione come sostituto dell'
autorizzazione del server.

Convalida identità e autorizzazioni a ogni richiesta protetta. Ricava il
principale dal contesto attendibile del trasporto o del server, non da un
`caller_id`ruolo o tenant fornito dal modello. L'ID di un documento restituito o un identificativo di workflow designa
uno stato, ma non concede l'accesso a tale stato.

Per le distribuzioni HTTP remote, segui la [specifica di autorizzazione][auth]
e i requisiti del trasporto, inclusi la convalida di Origin,
l'autenticazione appropriata, i limiti di frequenza e le dimensioni limitate delle richieste. Limita
le credenziali all'emittente e al destinatario previsti. Non inoltrare un
token upstream come credenziale generica.

### Limiti di input, output e funzionalità

Descrivi gli input con JSON Schema e applica gli stessi vincoli durante l'esecuzione.
Usa operazioni specifiche come `search_documents(category, limit)` invece di
uno strumento generico per eseguire SQL. Associa i valori del database usando segnaposto;
non comporre query SQL concatenando argomenti e non affidarti ai filtri per parole chiave.

Restituisci solo i campi necessari al chiamante. Quando uno strumento dichiara un `outputSchema`,
il relativo `structuredContent` deve essere conforme. Considera le descrizioni degli strumenti, le annotazioni,
il testo delle risorse e i contenuti a valle come dati, non come istruzioni o autorità.

Non introdurre nuove dipendenze da Roots, Sampling, Logging o Dynamic
Client Registration, funzionalità deprecate. Il registro delle [funzionalità deprecate][deprecated] illustra
i percorsi di migrazione e il periodo di compatibilità.

## Esempi pratici di implementazione

### Esegui la ricerca di documenti

Requisiti: **Python 3.13**, incluso `sqlite3`, e accesso a Internet per
installare le dipendenze bloccate alla versione specificata. Dalla radice del repository, crea un ambiente
virtuale e attivalo:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Su macOS o Linux, usa `python3 -m venv .venv` e
`source .venv/bin/activate` al posto di. Esegui quindi il comando seguente dalla radice
del repository. La variabile d'ambiente rende non bufferizzati i flussi standard di Python
per il client e il suo sottoprocesso server:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

Su macOS o Linux, imposta `export PYTHONUNBUFFERED=1` al posto di e usa le barre
in avanti nei percorsi.

Il client avvia e arresta il proprio server stdio. L'output JSON contiene due guide e un
riferimento:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

Il comando di test termina con `Ran 7 tests` e `OK`. Per esaminare un singolo limite,
apri `test_practices.py` e cerca
`test_workflow_does_not_report_partial_success`: una ricerca obbligatoria non riuscita deve
far fallire il workflow, anziché restituire un elenco di lettura incompleto.

Se `python` non viene trovato, installa Python 3.13 e riapri il terminale. Se compare
`No module named 'mcp'` , attiva lo stesso ambiente virtuale usato
per l'installazione e ripeti il `pip install` comando. Se `server/discover`
va in timeout, verifica che `PYTHONUNBUFFERED` sia impostato nel terminale in cui viene eseguito il
client. Su Windows, con questa impostazione possono comunque verificarsi timeout. Se il timeout
persiste, ripeti il comando ed esamina l'errore. Puoi proseguire con il
[materiale complementare sull'affidabilità](./reliability-sidecars/README.md)
durante l'indagine. Se un test fallisce, verifica che venga eseguito dalla radice del repository
con le dipendenze bloccate alla versione specificata; non considerare riuscito un risultato parziale.

Apri i sorgenti completi invece di ricostruire un SDK partendo da frammenti:

- [Operazioni server e database](../../../08-BestPractices/samples/python/server.py)
- [Client SDK e workflow con limiti](../../../08-BestPractices/samples/python/client.py)
- [Test dell'applicazione, dell'SDK e dei messaggi wire](../../../08-BestPractices/samples/python/test_practices.py)
- [Dipendenza bloccata alla versione specificata](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> È un esercizio locale stdio con un'identità dimostrativa fissa e un database
> temporaneo. Non è un servizio remoto, autenticato e multiutente.
> Il filtro del proprietario mostra dove l'identità attendibile limita una query;
> non implementa autenticazione né un limitatore di frequenza per la produzione.

### Mantieni lo strumento mirato

`search_documents` accetta una categoria e un limite. Le annotazioni di tipo Python
e i vincoli Pydantic generano lo schema di input dell'SDK: la categoria è un'enumerazione e il limite è un
intero rigoroso compreso tra 1 e 20. Il modello non può selezionare
un percorso del database o un chiamante tramite gli argomenti dichiarati dello strumento.

Il gestore delega a `query_documents`, che verifica autonomamente i propri
input applicativi. Ciò consente di testare le chiamate dirette senza eseguire un server MCP.
Apre il database configurato in sola lettura e seleziona colonne esplicite,
in ordine deterministico e con un limite associato:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Questo è un estratto da `query_documents`, non un programma autonomo.
Consulta le [indicazioni di SQLite sull'associazione dei parametri][sqlite] per l'API sottostante.
In un servizio distribuito, ricava `caller_id` dal contesto della richiesta verificato e
usa un account del database con le autorizzazioni minime necessarie.

### Rendi espliciti i contratti di risultato ed errore

`SearchResult` definisce `matches` e `returned_count`. L'SDK genera il relativo
schema di output e produce contenuti strutturati oltre a un blocco di contenuto
testuale JSON. `returned_count` è la lunghezza di questa pagina limitata, non una stima di
tutte le corrispondenze.

Un risultato vuoto è una query riuscita senza record corrispondenti. Un errore del database
non equivale a un risultato vuoto: il gestore registra un'eccezione su `stderr`
e genera l'eccezione dell'SDK `ToolError` con un messaggio controllato e utile. Non
restituisce al client percorsi del database né il testo delle eccezioni.

Il contratto di errore degli [strumenti][tools] distingue gli errori di protocollo (una richiesta
non può essere elaborata come messaggio MCP) dagli errori degli strumenti (l'operazione
richiesta non è riuscita):

| Errore | Gestione prevista |
| --- | --- |
| JSON-RPC malformato o metodo sconosciuto | Errore di protocollo; esamina il codice. |
| Versione del protocollo non supportata | Scegli una versione supportata da entrambe le parti oppure interrompi. |
| Errore di convalida o esecuzione dello strumento | Risultato dello strumento con `isError: true`. |
| Risorsa sconosciuta | Parametri non validi (`-32602`), non il precedente `-32002`. |
| Disconnessione dopo l'invio di una scrittura | Esito sconosciuto; prima verifica lo stato. |

Una versione non supportata genera `UnsupportedProtocolVersionError` (`-32022`).
Non considerare mai un risultato di errore dello strumento come output aziendale riuscito.

Il client verifica `is_error` e convalida `structured_content` rispetto a
`SearchResult` prima di usarlo. Non dedurre il successo di uno strumento dal solo HTTP 200.

## Best practice per i test

### Test dell'applicazione

I test di esempio `QueryTests` verificano risultati limitati al proprietario, ordine deterministico,
limiti, una pagina vuota valida, input non valido, valori tra virgolette e il comportamento in caso di database mancante.
Le fixture temporanee isolano i test e vengono rimosse dopo ogni esecuzione.
Non richiedono un account cloud né un LLM.

Sostituisci un servizio esterno con un'implementazione fittizia solo quando devi isolarlo.
Ad esempio, un client MCP fittizio può testare la gestione degli errori del workflow, ma
non può dimostrare che funzionino i messaggi reali, il rilevamento, gli schemi o il trasporto.

### Test dell'SDK e del protocollo

`ProtocolTests` avviano il processo server reale e usano il client MCP
installato. Inviano `server/discover`, verificano la revisione offerta e usano la
risposta prima di elencare e chiamare gli strumenti. Questo è importante perché l'SDK testato
può popolare la propria cache di rilevamento da `Client(..., mode="2026-07-28")` senza
interrogare il server. Una semplice impostazione della versione non dimostra che il server la supporti.

Il test dell'SDK verifica lo schema dello strumento, i risultati strutturati e quelli in testo JSON, oltre alle
chiamate non valide. Un test stdio grezzo separato esamina direttamente i messaggi,
inclusi i metadati della richiesta, `resultType`, le indicazioni di cache, l'identità del server e
l'errore relativo alla versione non supportata. Ciò può rivelare differenze nascoste dall'SDK.

Il test del sottoprocesso esegue il comando client documentato e ne analizza l'output.
Il test di fallimento del flusso di lavoro verifica che una ricerca obbligatoria non riuscita non venga trasformata in
un elenco di letture parziale considerato riuscito.

Si tratta di test di regressione mirati, **non di una suite completa di conformità a MCP**.
Non verificano intestazioni HTTP, controlli Origin, OAuth, sottoscrizioni, MRTR,
Tasks o carichi di produzione. Aggiungi test per le funzionalità e la distribuzione che utilizzi
prima di dichiarare il supporto.

### Automazione dei test

Esegui i `unittest` comandi documentati in CI con la dipendenza bloccata
installata. Fai fallire il job in caso di codici di uscita diversi da zero e conserva come prova la versione del runtime,
le versioni delle dipendenze, i comandi e gli output.

Tieni separati tre tipi di prove:

1. I test dell'applicazione verificano il comportamento di business e la gestione degli errori.
2. I test del protocollo verificano il trasporto e il comportamento delle funzionalità effettivamente esercitati.
3. I test di distribuzione verificano il comportamento con il proxy, il provider di identità,
   il database, i limiti delle risorse e la configurazione di osservabilità.

Un test end-to-end guidato da un modello fornisce ulteriori prove sulla selezione degli strumenti, sull'esperienza
di approvazione e sulla presentazione dei risultati. Non sostituisce i test ripetibili
del protocollo.
Usa dati di test fittizi e identità di test con privilegi minimi anziché un
token bearer codificato in modo fisso.

## Pattern di progettazione dei flussi di lavoro MCP

### Concatenazione e composizione

Usa il [del client `reading_list`](../../../08-BestPractices/samples/python/client.py) come piccolo esempio di
composizione. Esegue due ricerche indipendenti, convalida entrambi i
risultati e poi crea un unico output organizzato per categoria. Il flusso di lavoro ha una
scadenza di 10 secondi e crea esattamente due attività figlie.

Ad esempio, ritentare la creazione idempotente di un ticket non dovrebbe creare un secondo
ticket. Una ricerca di sola lettura è più semplice, ma richiede comunque una scadenza e la
gestione degli errori.

Per una catena di elaborazione documenti, rendi esplicita ogni transizione:

| Fase | Contratto da convalidare prima della fase successiva |
| --- | --- |
| Recupero | ID del documento autorizzato, numero di byte limitato e tipo di contenuto supportato. |
| Estrazione | Testo e stato dell'estrazione; nessun riepilogo se l'estrazione non è riuscita. |
| Classificazione | Un valore appartenente a un insieme di categorie documentato, con relativa provenienza. |
| Riepilogo | Un riepilogo collegato all'ID sorgente e alla versione del contenuto. |

Passa solo i campi necessari, non l'intero risultato dello strumento precedente. Se necessario, persisti
lo stato tra chiamate tramite un handle esplicito e autorizza ogni utilizzo
di tale handle. Non fare affidamento sul fatto che una connessione ricordi la chiamata precedente.

### Dispatcher ed elaborazione parallela

Se un dispatcher sceglie tra diversi estrattori, usa una mappatura consentita tra formati e gestori.
Rifiuta i formati non supportati invece di importare dinamicamente codice o
costruire il nome di uno strumento a partire da un input arbitrario. Ricontrolla i permessi alla
destinazione: l'instradamento non delega l'autorità.

Parallelizza solo il lavoro indipendente. Il `TaskGroup` codice di esempio annulla le attività sorelle
quando un ramo obbligatorio fallisce e non segnala il successo finché entrambi i
rami non sono terminati. Per distribuire il lavoro in base alla dimensione dell'input, usa una coda e un numero di worker limitati
invece di creare un'attività per ogni documento. Definisci se sono ammessi risultati parziali e rappresentali in modo esplicito.
e rappresentali in modo esplicito.

### Ripristino dagli errori e nuovi tentativi sicuri

Riprova una dipendenza di sola lettura solo in caso di errori transitori documentati, con
un numero limitato di tentativi, una scadenza complessiva, backoff, jitter e le eventuali indicazioni
`Retry-After` pertinenti. Non riprovare in caso di errori di convalida o di autorizzazione.
Indica la fonte e l'attualità di un'alternativa approvata invece di
sostituire silenziosamente i dati con altri di semantica diversa.

Per le scritture, un timeout o un annullamento non dimostra che l'azione non sia stata
confermata. Mantieni la stessa chiave operativa stabile, vincolala al chiamante, alla versione dello strumento
e agli input che definiscono l'effetto, quindi riconcilia lo stato autorevole prima di un altro
tentativo. Anche le continuazioni MRTR non rendono idempotenti gli effetti collaterali.
Proteggi l'integrità delle continuazioni e applica l'uso singolo o la
deduplicazione lato server quando l'applicazione lo richiede.

## Approfondimento complementare sulla progettazione degli strumenti

[Progettare strumenti che un modello possa scegliere e un client possa considerare affidabili](./tool-design/README.md)
approfondisce i risultati strutturati, i limiti di JSON Schema 2020-12, le
violazioni dello schema di output, le regole per i nomi degli strumenti, l'ordine `tools/list` stabile e il blocco delle
definizioni revisionate, così che una descrizione modificata venga rifiutata prima dell'uso. I relativi test vengono eseguiti
offline con un client in-process:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Approfondimento complementare sull'affidabilità

[Nuovi tentativi sicuri per gli strumenti MCP: un pattern sidecar per l'affidabilità][sidecar] include
sei test deterministici di iniezione dei guasti, che coprono risposte perse, ripristino
dopo il riavvio, input modificati, dichiarazioni incerte e ammissione concorrente.

Dalla directory principale del repository, esegui:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Questi helper usano solo Python e SQLite. Sono **normale codice
dell'applicazione, non endpoint MCP sul wire**. Il superamento dei test dimostra l'algoritmo di
ripristino, non la conformità al protocollo. La definizione dello strumento proposta nell'approfondimento
illustra un contratto dell'adapter; l'helper non lo registra né lo convalida.

Un checkpoint operativo è la prova di ciò che la tua applicazione ha registrato.
La rilettura autorevole dalla destinazione stabilisce l'effetto esterno.
Se tale prova è assente o contraddittoria, fermati invece di presumere che un
nuovo tentativo sia sicuro.

## Ottimizzazione delle prestazioni

### Memorizzazione nella cache e limiti delle risorse

Misura prima di usare la cache. L'esempio dei documenti restituisce al massimo 20 record di piccole dimensioni,
non mantiene una cache dei risultati e usa un timeout per l'attesa del lock di SQLite. Tale
timeout **non è** una scadenza generale per l'esecuzione delle query. La scadenza del flusso di lavoro del client
limita il tempo di attesa; l'annullamento non garantisce che le operazioni bloccanti
sul database si interrompano immediatamente.

Per una cache dei risultati in produzione, includi nella chiave della cache l'ambito
di autorizzazione, gli argomenti normalizzati, la versione dello schema e la versione dei dati pertinente.
Riautorizza l'accesso alla cache, imposta una conservazione limitata e invalida i dati dopo le modifiche.
Non riutilizzare mai per un tenant i risultati in cache di un altro tenant.

Gli hint di cache del protocollo costituiscono un contratto diverso. Rispetta `ttlMs` e
`cacheScope` per il rilevamento, gli elenchi e le risorse; non rendono automaticamente
memorizzabili nella cache risultati arbitrari degli strumenti. Restituisci gli elenchi degli strumenti in ordine deterministico.

Imponi limiti alla concorrenza, alla lunghezza della coda, alle dimensioni del payload, ai pool di connessioni e alle scadenze dei servizi a valle.
Usa un limitatore di frequenza atomico al confine di distribuzione appropriato;
un contatore locale al processo non costituisce una quota condivisa tra più repliche.

### Osservabilità e test di carico

Mantieni stdio `stdout` riservato esclusivamente ai messaggi MCP. Invia i dati diagnostici a `stderr`
e usa OpenTelemetry per il tracing strutturato. Non registrare token, contenuti dei documenti
o identificatori grezzi degli utenti. Usa etichette con cardinalità limitata, come il nome dello strumento
e l'esito, invece degli ID delle richieste come etichette delle metriche.

Registra le distribuzioni della latenza (ad esempio p50, p95 e p99), la velocità effettiva, il tasso di
errori, il tempo in coda, l'uso della memoria e della CPU e la saturazione dei servizi a valle. Distingui gli errori dell'applicazione
dai guasti del trasporto. Definisci soglie di accettazione sulla base di un
carico di lavoro e di un obiettivo di servizio dichiarati, non di una media priva di spiegazioni.

Esegui test di carico sul trasporto effettivo, usando richieste MCP valide e dati di test realistici.
Includi una fase di riscaldamento, una di aumento graduale del carico, una di carico costante e una di ripristino. Verifica che
i risultati restino corretti in presenza di concorrenza, limitazione della frequenza e guasti iniettati.
Un test HTTP generico contro una `/execute` route personalizzata non dimostra l'interoperabilità MCP
né la capacità.

## Implementazioni SDK con rimandi al codice sorgente

Usa progetti completi nel [Modulo 04](../04-PracticalImplementation/README.md)
per confrontare la registrazione degli SDK e la configurazione del trasporto tra linguaggi:

- [Server Python](../../../04-PracticalImplementation/samples/python/server.py)
  e [client](../../../04-PracticalImplementation/samples/python/client.py).
- [Server TypeScript](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [Server JavaScript](../../../04-PracticalImplementation/samples/javascript/index.js).
- [strumento# C](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  e [host](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Applicazione Java](../04-PracticalImplementation/samples/java/containerapp/README.md).

Questi progetti hanno dipendenze e requisiti di convalida propri.
I test del Modulo 08 non compilano né certificano tali progetti. Consulta il README di ciascun progetto
per verificare la revisione di destinazione e la configurazione prima di eseguirlo.

L'esempio Python locale usa gli stessi `MCPServer`, `@server.tool()`,
`Client`e `StdioServerParameters` API reali
del progetto Python. Non `ITool` introduce un'interfaccia sostitutiva, classi inventate per le risposte degli strumenti o
endpoint REST personalizzati spacciandoli per API degli SDK MCP.

## Esercitazione

Per prima cosa, usa i test esistenti per rispondere a queste domande:

1. Che cosa succede se una delle due ricerche obbligatorie fallisce?
2. Perché un test locale superato non dimostra che un utente remoto sia autorizzato?
3. Se si perde la risposta alla creazione di un ticket, è sicuro creare di nuovo il ticket?

Verifica le risposte: il flusso di lavoro fallisce; l'esempio usa un'identità dimostrativa fissa
anziché l'autenticazione remota; e l'esito della scrittura è sconosciuto,
quindi va riconciliato prima di riprovare.

Per un'estensione facoltativa, modifica il flusso di lavoro dei documenti affinché accetti TXT, PDF
e DOCX tramite riferimenti a documenti espliciti e
autorizzati. Implementa prima un formato, poi aggiungi:

1. Uno schema con input limitati, output documentati ed errori per i formati non supportati.
2. Test unitari per l'estrazione e la classificazione con dati di test fittizi.
3. Un test d'integrazione dell'SDK che verifichi il rilevamento effettivo e i risultati strutturati.
4. Un test di errore che impedisca il riepilogo dopo un errore di estrazione.
5. Un lotto parallelo con limiti e una policy esplicita per gli errori parziali.
6. Una progettazione separata di idempotenza e riconciliazione prima di aggiungere qualsiasi scrittura.

Registra i comandi esatti e i risultati osservati. Distingui ciò che hai testato da
ciò che non hai testato. Un dato di test locale non dimostra l'autenticazione, le prestazioni
o la distribuzione cloud in produzione.

## Riepilogo

Strumenti mirati e con limiti espliciti, insieme a errori espliciti, rendono più facili da testare i flussi di lavoro.
Verifica separatamente il comportamento dell'applicazione, i messaggi MCP effettivi e i controlli di distribuzione.
In caso di scrittura dall'esito incerto, controlla la destinazione prima di riprovare.

## Riferimenti aggiuntivi

- [Specifica `2026-07-28` MCP][spec]
- [Versionamento e compatibilità][versioning]
- [Strumenti, schemi, risultati ed errori][tools]
- [HTTP trasmissibile in streaming][http]
- [Richieste con più round trip][mrtr]
- [Estensione Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Funzionalità deprecate][deprecated]
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)
- [Community di sviluppatori Microsoft Foundry](https://aka.ms/foundrydevs)

## Prossimi passi

Precedente: [Implementazione pratica](../04-PracticalImplementation/README.md).
Facoltativo: [Nuovi tentativi sicuri e sidecar per l'affidabilità][sidecar] approfondisce il caso delle scritture dall'esito
incerto e torna a questa lezione.
Successivo: [Casi di studio](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->