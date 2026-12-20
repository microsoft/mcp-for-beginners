# Impaginazione e grandi insiemi di risultati

Questa lezione si basa su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Intermedio. **Tempo stimato:** 45–90 minuti, esclusa la configurazione
e i download. Usa CPython `3.13.17` e l’SDK ufficiale `mcp` SDK `2.3.0`.

Prima di iniziare, completa [implementazione pratica](../README.md) oppure sentiti
a tuo agio nell’eseguire un client e un server Python tramite i flussi standard di/input/output
(`stdio`). Un cursore è un segnalibro fornito dal server per la pagina successiva; un
cursore opaco è un valore che il client tratta senza interpretarlo.

Impara a restituire pagine limitate, mantenere un cursore opaco, preservare un ordinamento stabile
eseguibili
[server](../../../../04-PracticalImplementation/pagination/server.py) e [client](../../../../04-PracticalImplementation/pagination/client.py) usano l’SDK ufficiale.

## Perché usare la paginazione?

Restituire un intero database o una directory può esaurire la memoria, ritardare la prima
risposta utile e superare il limite di contesto o di richieste di un client. Recupera e
elabora una pagina limitata alla volta.

MCP supporta la paginazione tramite cursore su `tools/list`, `resources/list`,
`prompts/list`, e `resources/templates/list`. Una pagina contiene voci e,
quando esiste un’altra pagina, `nextCursor`. Il client invia esattamente quel valore
`cursor` nella richiesta successiva. Un valore assente o null `nextCursor` termina la scansione.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Esegui l’esempio completo

Da questa directory, usa Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Il client avvia il proprio sottoprocesso e stampa in JSON i nomi di tutti e dodici gli elementi.
La suite di test copre questo catalogo, un caso di test con cursore vuoto, il laboratorio sulla memorizzazione nella cache
e l’esempio pratico in Python.
Cerca `"items": ["Item 001", ... "Item 012"]` e
`"supported_versions"` contenente `2026-07-28`. Il JSON esatto viene stampato su
una sola riga. Per interrompere in anticipo, premi Ctrl+C.

Se PowerShell blocca l’attivazione, usa direttamente l’interprete:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
poi `.\.venv\Scripts\python.exe client.py` e
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` dopo
l’installazione. Se un’importazione non riesce, verifica che il comando di installazione sia andato a buon fine
nell’ambiente attivo.

**Risoluzione dei problemi su Windows:** Il rilevamento può scadere anche con
`PYTHONUNBUFFERED=1`. Se il client o i test scadono mentre attendono
`server/discover`, controlla le versioni di Python e `mcp` , registra l’errore
e non dare per scontato che il catalogo sia stato percorso.

Il catalogo è pubblico, immutabile e volutamente ridotto: dodici risorse
servite in pagine da quattro. Non dimostra le prestazioni di un database né
l’autorizzazione. Entrambi gli endpoint sono processi stdio locali, non servizi remoti.

## Comprendere l’implementazione

### Callback del server

[server.py](../../../../04-PracticalImplementation/pagination/server.py) usa la `on_list_resources` callback
di basso livello dell’SDK perché deve controllare esplicitamente la paginazione. Una callback è una funzione che l’
SDK chiama quando arriva una richiesta. Questa callback riceve i parametri di
paginazione e restituisce un `ListResourcesResult`. L’SDK aggiunge i dettagli del server
e i suggerimenti sulla cache: private significa che il risultato non è destinato a una cache condivisa,
mentre una durata pari a zero significa che non deve essere riutilizzato come risultato aggiornato.

Il server riconosce solo i segnalibri esatti che può emettere per la versione del catalogo
versione `v1`. Non converte mai un input arbitrario in un offset di elenco senza controlli.
Un cursore vuoto, malformato, fuori intervallo o obsoleto restituisce `-32602`
(`Invalid Params`), invece di ricominciare silenziosamente dalla prima pagina. Questo
server non emette mai `""`, quindi in questo caso un cursore vuoto è semplicemente un cursore che non ha
emesso. Un altro server può emettere `""` come cursore valido; vedi
[Distinguere un cursore vuoto da uno omesso](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` risolve solo gli URI presenti nello stesso catalogo; anche un
elemento sconosciuto restituisce `-32602`.

La rappresentazione in forma di stringa di questi segnalibri non è un’API client. I client
non devono analizzarli, incrementarli o crearne di propri.

### Percorso del client

[client.py](../../../../04-PracticalImplementation/pagination/client.py) seleziona il protocollo attuale e invia
`server/discover` per chiedere quali funzionalità supporta il server. L’SDK conserva anche un risultato di rilevamento
precompilato quando si seleziona una versione. Quel risultato locale
da solo non dimostra che il server abbia ricevuto una richiesta, quindi il client verifica e
usa la risposta effettiva.

Il percorso poi:

1. Richiede la prima pagina senza cursore.
2. Elabora le voci restituite e ne legge le risorse.
3. Passa `next_cursor` senza modificarlo.
4. Si interrompe solo quando non esiste un cursore successivo. Il controllo è `cursor is None`, quindi
   un cursore con stringa vuota continua il percorso.
5. Rifiuta un cursore ripetuto invece di entrare in un ciclo infinito.

L’helper `iter_pages(client)` di supporto in [client.py](../../../../04-PracticalImplementation/pagination/client.py) implementa i passaggi 1,
3, 4 e 5 e restituisce una pagina alla volta.

Questa piccola dimostrazione accumula i nomi di dodici elementi per rendere leggibile l’output.
Per insiemi di dati grandi, elabora o restituisci ogni pagina all’interno del ciclo invece di
conservare tutte le voci. Inoltre, limita il numero totale di pagine, il tempo trascorso e le letture delle risorse a valle in base al budget della tua applicazione.
risorse a valle in base al budget della tua applicazione.

## Distinguere un cursore vuoto da uno omesso

Una richiesta senza `cursor` chiede la prima pagina. Una richiesta con
`cursor: ""` chiede la pagina indicata dal server tramite la stringa vuota.
Sono richieste diverse, quindi vanno trattate in modo diverso.

La [specifica di paginazione](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
afferma:

- I client **DEVONO** trattare i cursori come token opachi.
- Una stringa vuota è un cursore valido e pertanto **NON DEVONO** considerarla la
  fine dei risultati.
- I client **DOVREBBERO** considerare un `nextCursor` assente come la fine dei risultati.
- I cursori non validi **DOVREBBERO** produrre un errore con codice `-32602`.
- I client **NON DEVONO** presupporre una dimensione fissa delle pagine.

La [specifica della memorizzazione nella cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
aggiunge che i server **DEVONO** applicare lo stesso `cacheScope` a tutte le pagine di risposta
di una determinata richiesta di elenco.

Esercizio: in Python, confrontare il cursore con `None`. `if not cursor` e
`if cursor:` entrambi trattano `""` come «nessuna altra pagina», quindi il percorso si interrompe in anticipo
e scarta silenziosamente il resto dell’elenco. In TypeScript, confrontare con
`undefined` anziché verificare la veridicità del valore.

I [test di paginazione](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) usano un piccolo
server di prova il cui primo `nextCursor` è `""`. Ogni caso viene verificato
separatamente:

| Test | Richiesta | Cosa dimostra |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Nessun cursore | Il server restituisce la prima pagina e il suo `nextCursor` è `""`, il che significa che seguono altri risultati. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Il server restituisce la seconda pagina, non la prima. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Il percorso invia un cursore assente, poi `""`, poi `page-3`, restituisce tutti e cinque gli elementi e ogni pagina ha lo stesso `ttlMs` e `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Prima pagina memorizzata nella cache, poi `cursor: ""` | Il client SDK ha memorizzato nella cache solo la pagina senza cursore. La `""` richiesta ha comunque raggiunto il server. |

Per verificare tu stesso i test, modifica `if cursor is None` in `iter_pages` in
`if not cursor` e avviali. Il test del percorso fallisce perché viene recuperata solo la prima
pagina. Ripristina la modifica al termine.

## Scegliere una strategia per i cursori

| Dati | Approccio adatto | Limite importante |
| --- | --- | --- |
| Catalogo immutabile | Segnalibri esatti con versione | Rifiutare versioni obsolete |
| Tabella soggetta a modifiche | Chiave stabile più criterio di spareggio | Definire il comportamento di inserimento/ed eliminazione |
| Report di snapshot, fissato a un determinato momento | ID dello snapshot e ultima chiave | Far scadere gli snapshot conservati |
| Query privata | Stato protetto e associato al chiamante | Autorizzare nuovamente ogni pagina |

Quando le righe condividono un valore di ordinamento, un criterio di spareggio è un ulteriore valore univoco,
come l’ID di un elemento, che garantisce un ordine coerente.

Opaco non significa cifrato o impossibile da indovinare. Un cursore non è un’autenticazione
né un’autorizzazione a leggere un elemento. Base64 rappresenta i dati come testo ed è facilmente
decodificabile; non è una cifratura. Base64 da solo non garantisce né integrità né
riservatezza. Per i dati sensibili, vincola qualsiasi stato del cursore al
chiamante verificato, alla query, all’ordine di ordinamento, alla versione del set di dati e alla scadenza. Rifiuta stati alterati o
scaduti ed evita di inserire segreti nei cursori.

Per i database, applica l’ordinamento, i filtri e i limiti di pagina all’origine dei dati.
Caricare tutte le righe e poi estrarne una porzione non risolve la pressione sulla memoria.
Non dare per scontato che l’ordine di iterazione di una directory rimanga stabile tra le richieste di pagina.

## Convalidare il comportamento

I [test del protocollo](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) usano client SDK effettivi
e sottoprocessi. Verificano che:

- Tutte e tre le pagine siano limitate, ordinate, complete e senza sovrapposizioni.
- L’ultima pagina non abbia un cursore di continuazione.
- Una richiesta ripetuta della prima pagina sia deterministica.
- I cursori non validi e obsoleti generino un errore invece di restituire una pagina che sembri valida.
- Le risorse elencate possano essere lette; quelle sconosciute generino un errore.
- Siano presenti i tipi di risultato attuali e i campi della cache.

I [test di paginazione](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) verificano
separatamente i cursori omessi e quelli con stringa vuota, come descritto in
[Distinguere un cursore vuoto da uno omesso](#tell-an-empty-cursor-from-an-omitted-one).
Da questa directory, esegui entrambi i file:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Con la [configurazione di Inspector CLI](../README.md#inspector-cli-setup), esegui:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Il comando list di Inspector può seguire automaticamente i cursori e mostrare tutte
le dodici voci. Usa i test dell’SDK per esaminare le singole pagine da quattro voci.

## Proseguire nell’apprendimento

**Verifica:** Perché un client deve passare `nextCursor` senza modificarlo? Il server
determina il significato del segnalibro; costruirlo o modificarlo può selezionare la
pagina sbagliata o causare un errore di cursore non valido.

Hai seguito tre pagine limitate e hai imparato che un cursore non è una
concessione di autorizzazione. Torna a [implementazione pratica](../README.md), oppure
prosegui con [le best practice](../../08-BestPractices/README.md) e
[i casi di studio](../../09-CaseStudy/README.md). Per approfondire la gestione del contesto,
consulta la lezione facoltativa su [progettazione del contesto](../../05-AdvancedTopics/mcp-contextengineering/README.md) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->