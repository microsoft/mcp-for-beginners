# Registro delle modifiche: programma MCP per principianti

Questo documento registra tutte le modifiche significative apportate al programma del Model Context Protocol (MCP) per principianti. Le modifiche sono documentate in ordine cronologico inverso (dalle più recenti alle meno recenti).

## 10 dicembre 2026

### Aggiornamento degli strumenti, degli esempi di modelli e delle dipendenze

- Aggiunto un esercizio facoltativo di [ricerca del codice in locale](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  che usa un repository usa e getta e un client e un server Python stdio. Spiega
  le autorizzazioni dei processi, le cache locali e l'esposizione dei dati dei modelli.
- Aggiornate le indicazioni correnti su Inspector e i comandi eseguibili alla versione corretta di
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  La versione precedente 2.17.0 è interessata da un
  [avviso upstream](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  I registri storici di convalida mantengono le versioni sottoposte ai test.
- Sostituiti gli esempi con modelli deprecati nella configurazione di Foundry Toolbox
  e nella [lezione sulla generazione diretta](./05-AdvancedTopics/mcp-sampling/README.md)
  con `gpt-5.6-sol`. L'esempio di generazione usa il parametro reasoning effort della Responses API
  invece di temperature e spiega i limiti dei token di output.
- Aggiornate le dipendenze di OpenAI, httpx2 e Azure Identity negli esempi interessati.
  Il modulo 10 ora verifica la coerenza del file di lock e convalida le installazioni `uv` e
  con hash verificato `pip` in CI.
- Bloccata la versione della dipendenza del modulo 11 `httpx2` a `2.17.1`, compatibile con l'ambiente di esecuzione Python 3.13 documentato
  e aggiunta `aiohttp`, necessaria per Azure Identity asincrono.
- Riparati i [C# collegamenti della lezione sul client](./03-GettingStarted/02-client/README.md)
  agli esempi ufficiali di prompt e risorse.

## 5 dicembre 2026

### Risolvere i problemi rilevati in vista della pubblicazione

- Aggiornato l'override immutabile `cross-spawn` alla versione upstream 7.1.1
  e aggiornati i file di lock npm interessati per il
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Questo sostituisce la precedente mitigazione 7.1.0 per il nuovo avviso pubblicato;
  il registro della migrazione datato rimane invariato.
- Rimosse le proprietà baggage non approvate prima di inoltrare le richieste al provider
  e rifiutati più metodi di autenticazione del client su entrambi gli endpoint
  locali dei token. I test di regressione Python e TypeScript coprono le correzioni.
- Aggiornato il modello Microsoft per la segnalazione delle vulnerabilità e ignorate le varianti
  locali dell'ambiente, gli output di compilazione annidati e le cache di pytest, mantenendo
  i modelli dei file di ambiente.
- Rimossi dal controllo del codice sorgente tre file generati di MCP Apps. Le istruzioni
  dell'esempio ora compilano il bundle UI prima dell'avvio; la compilazione pulita e il
  test delle risorse basato sull'SDK rigenerano l'output necessario.
- Corretti i riepiloghi di conformità correnti e aggiornate le prove CI degli esempi nel README
  con l'ultima esecuzione 37/37 sul branch principale; inoltre, corretti i collegamenti di due badge Watch
  e Star non funzionanti. I risultati delle verifiche precedenti, con data, restano invariati.

### Completare il controllo di conformità/client-server

- Aggiunto un driver Python basato sull'SDK, limitato al loopback, per tutti i 32 scenari client obbligatori upstream,
  senza una baseline di errori, mantenendo i registri wire per ogni scenario.
- Aggiunto un client negativo che deve fallire il controllo esatto dei metadati mancanti.
  I test del runner rifiutano prove mancanti, successi imprevisti ed errori non correlati.
- Corretto il gateway Python canonico che bufferizza le risposte alle sottoscrizioni e aggiunti
  i metadati dell'identità della replica. Ora passano quattro controlli, riducendo la baseline da
  34 a 30; le lacune rimanenti sono esplicite e non si dichiara una conformità completa.
- La successiva correzione dell'origine loopback riduce la baseline a 29 controlli,
  ciascuno contrassegnato come `not implemented in lesson scope`. Il fixture di riferimento separato
  supera 37/37 scenari server obbligatori senza baseline; il relativo
  risultato non certifica l'esempio della lezione sul basket.
- Aggiornati la [documentazione del controllo](./.github/conformance/README.md), la lezione
  di test, la matrice delle funzionalità e il rapporto di implementazione. Questo sostituisce la
  precedente affermazione sul controllo limitato al server; i risultati storici restano nella cronologia Git.

### Conservare le prove datate di interoperabilità remota

- Aggiunte le [osservazioni wire di Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  relative a un probe di discovery di luglio rifiutato e a una connessione legacy distinta ed esplicita,
  che ha negoziato 2025-06-18 ed elencato gli strumenti. Nessuna chiamata a strumenti o credenziale.
- Aggiunti un observer facoltativo e cinque test offline che rifiutano downgrade silenziosi,
  distinguono gli errori di autorizzazione e impediscono di descrivere un catalogo legacy come
  prova di luglio. La CI degli esempi li riesegue anche quando cambia una cattura.
- Aggiornati la matrice delle funzionalità e il rapporto di implementazione, mantenendo le
  avvertenze sugli endpoint ospitati Foundry e l'osservazione del 3 dicembre.

## 4 dicembre 2026

### Colmare le lacune di produzione nel documento decisionale

- Aggiunti laboratori pratici, ciascuno con fixture locali e test negativi:
  - [Task durevoli](./05-AdvancedTopics/mcp-tasks/README.md): facoltativi,
    handle persistenti, `tasks/update` input, intento di annullamento e un
    chiamante diverso non autorizzato.
  - [Politiche del gateway](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    routing e `Mcp-Param-*` intestazioni verificate rispetto al corpo, elevazione dell'ambito,
    e contesto di traccia W3C.
  - [Modulo facoltativo sull'autenticazione aziendale](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    delega dell'utente, credenziali del client e scambio EMA ID-JAG, con
    tre destinatari distinti.
  - [Discover non equivale a fiducia](./06-CommunityContributions/discover-vs-trust/README.md):
    convalida locale `server.json` estensioni Beta contrassegnate per fase e un modulo facoltativo Skills che
    confronta una skill attendibile con una modificata.
  - [Migrazione di un peer di novembre](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    tracce vecchie e nuove, errore in caso di downgrade silenzioso e scheda di migrazione
    per linguaggio. Le soluzioni Python, TypeScript, C#, Rust e Java usano gli stessi peer bloccati, ciascuna con il proprio SDK, e dimostrano
    tutte che un errore di autorizzazione non seleziona mai la revisione
    precedente.
  - [Due repliche reali](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    e [progettazione degli strumenti](./08-BestPractices/tool-design/README.md).
- Estese le lezioni esistenti:
  - La 3.18 aggiunge un flusso di consenso in modalità URL.
  - La 3.19 aggiunge deduplicazione a livello di applicazione e un registratore wire.
  - La 5.4 dà ora priorità agli argomenti espliciti, agli URI delle risorse e all'autorizzazione.
  - La 5.6 è stata rinominata «Chiamare direttamente un modello».
  - Le frasi sul ciclo di vita nelle lezioni 3.2 e 3.13 non affermano più che la prima
    richiesta sia sempre la stessa.
- Portata la lezione sul core senza stato in Java e Rust e quella sui molteplici round trip
  in Java. Tutti e cinque i linguaggi ora riproducono una trascrizione wire condivisa nella
  CI degli esempi.
- Rilevato che il metodo `serveStdio` dell'SDK TypeScript 2.4.0 smette di controllare la versione del protocollo
  dopo la prima richiesta moderna. L'esempio TypeScript del core senza stato
  aggiunge un controllo per richiesta, contrassegnato come tale, che restituisce `-32022`, mentre la
  [scheda di migrazione TypeScript](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  spiega il motivo.
- Aggiornati gli esempi e i test C# dalla versione `ModelContextProtocol` 2.4.0 alla 2.4.1.
- Aggiunto un flusso di lavoro di conformità upstream bloccato alla versione
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. Esegue il server della lezione 3.17
  rispetto a una baseline registrata di errori noti, richiede che un server fixture
  superi tutti gli scenari obbligatori e che un server deliberatamente compromesso
  fallisca i controlli di versione.
- Aggiornato `AGENTS.md`: l'ambito 00–12, la matrice SDK datata e la
  distinzione tra Inspector, ripristino dei pacchetti e risultati di conformità.
- Aggiunte versioni TypeScript dei laboratori di
  [caching](./04-PracticalImplementation/caching/typescript/README.md),
  del [criterio del gateway](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  e del contratto fondamentale del modulo facoltativo di
  [autenticazione aziendale](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Ognuno viene eseguito nella CI degli esempi.
- Aggiunte tracce catturate allo [streaming in tempo reale](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  e ai [sidecar di affidabilità](./08-BestPractices/reliability-sidecars/README.md):
  «chiedi di nuovo più tardi», «avvisami quando cambia il catalogo» e «dimmi come procede
  questa richiesta», affiancati, ciascuno con una traccia di errore.
- Aggiunta una [matrice delle funzionalità](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  che specifica le prove, oppure il motivo per cui non sono VERIFICATE, per ogni casella del linguaggio.

### Aggiungere laboratori su sottoscrizioni e caching

- Aggiunta la [lezione 3.19](./03-GettingStarted/19-subscriptions/README.md) in
  Python: uno `subscriptions/listen` stream con un filtro per risorsa, il filtro
  confermato e l'ID della sottoscrizione, l'espulsione dalla cache alla `ResourceUpdated`,
  chiusura regolare del server e un nuovo ascolto con recupero, perché gli eventi persi
  non vengono riprodotti. Otto test SDK vengono eseguiti in CI, inclusi EOF del trasporto
  improvviso, nuova connessione, riconciliazione della cache obsoleta e aggiornamenti dopo il ripristino.
- Aggiunto il [laboratorio sul caching](./04-PracticalImplementation/caching/README.md) al
  modulo 4: `ttlMs` e `cacheScope` suggerimenti, `use`/`refresh`/`bypass` modalità della cache
  espulsione dei cursori obsoleti e archivi condivisi partizionati. Le partizioni private della cache
  includono le credenziali convalidate e il contesto di autorizzazione effettivo,
  non solo un ID utente. I test di regressione coprono ambiti ridotti, rotazione dei token,
  modifiche alle politiche e cambiamenti di tenant per lo stesso soggetto.
- Corretto il registro dei messaggi di Inspector (un esempio che inizia con la discovery, non un
  handshake obbligatorio), le note della lezione sul client relative a `ping` e discovery, i requisiti della
  lezione sulla sicurezza `_meta` e gli elementi di rafforzamento OAuth, nonché
  la formulazione sul ripristino delle sottoscrizioni e sulle fasi delle estensioni nella guida 2026-07-28.
  Le best practice ora riportano il `task` tipo di risultato dell'estensione Tasks.

### Inoltrare richieste suddivise in chunk attraverso il nuovo gateway

- Corretto il gateway TypeScript della lezione 3.17, che restituiva HTTP 500 per richieste chunked valide,
  rimuovendo l'intestazione transfer-encoding in ingresso prima di inoltrare
  il corpo bufferizzato. I test tra repliche ora inviano richieste chunked direttamente
  attraverso il gateway di ogni linguaggio, senza il registratore di test.

### Correggere la dipendenza che avvia processi nei nuovi esempi

- Bloccata la versione della dipendenza transitiva di entrambi i nuovi esempi TypeScript `cross-spawn` alla
  versione upstream 7.1.0 verificata, in linea con gli esempi esistenti.
  Questo corregge [l'iniezione di comandi nei file batch di Windows](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  e [l'iniezione di argomenti in Windows](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  senza modificare le versioni bloccate dell'SDK MCP.

### Aggiungere esempi di elicitation con più round trip

- Aggiunta la [lezione 3.18](./03-GettingStarted/18-multi-round-trip/README.md) in
  Python, TypeScript e C#: scelta di uno stile non sensibile con decisioni
  esplicite dell'utente, stato protetto, ID di nuovo tentativo aggiornati e ripetizione esatta dello stato.
- Aggiunti controlli di funzionalità, accettazione,/rifiuto,/annullamento, input malformato, manomissione, scadenza,
  associazione degli argomenti del/chiamante e riproduzione, usando server e client SDK reali. L'anteprima è di sola lettura; la protezione dello stato non impone un uso singolo.
  Collegate le nuove lezioni sull'elicitation e sul contesto esplicito dalla
- Nota sulla sostituzione di Sampling
  [Gli esempi con provider diretto restano la sostituzione consigliata per la generazione.](./03-GettingStarted/14-sampling/README.md).
  Aggiungere esempi moderni senza stato

### Aggiunta la

- lezione 3.17 [in Python,](./03-GettingStarted/17-stateless-core/README.md) TypeScript e C
  : discovery effettiva, metadati di richiesta indipendenti, handle del basket#associati esplicitamente al chiamante, documenti consentiti e due listener SDK
  dietro un gateway round-robin.
  Aggiunti test wire e client SDK per continuazione tra repliche, proprietà,
- coerenza delle intestazioni, errori di versione e suggerimenti di cache privata. L'esempio usa
  identità didattiche loopback e archiviazione condivisa in-process, non autenticazione
  di produzione né persistenza distribuita.
  Correggere le dipendenze vulnerabili di dotenv

### Aggiornate le soluzioni Python per client di modelli e autenticazione con ambito da

- alla
  `python-dotenv==1.2.1` , la prima versione corretta per `1.2.2`CVE-2026-28684
  [L'avviso riguarda il seguire i collegamenti simbolici durante la](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  riscrittura; questi `.env` esempi caricano file di ambiente anziché chiamare le API di scrittura interessate.
  Gli altri due avvisi dotenv facevano riferimento ai manifest della lezione 3.14, eliminati nel
- livello di rimozione. GitHub ora segnala gli avvisi 1602
  e 1603 come risolti dopo che le rimozioni/sono arrivate al branch predefinito; non sono stati chiusi manualmente.
  Rimuovere gli esempi MCP autonomi non validi

### Rimosso l'elenco orfano del client Rust: il suo ciclo di vita legacy e il percorso

- inesistente del file affiancato sono sostituiti dal
  client Rust moderno
  [eseguibile](./03-GettingStarted/02-client/solution/rust/README.md).
- Rimossi il codice Sampling autonomo della lezione 3.14, l'esercizio di prodotto e il
  confronto duplicato con provider diretto. Sampling resta deprecato anche
  all'interno di MRTR; [la sostituzione](./03-GettingStarted/14-sampling/README.md)
  rimanda ai client con provider diretto, alla generazione diretta e all'elicitation corrente.
- Aggiornati la navigazione e l’appartenenza alla suite di esempi. L’integrità della continuazione,
  la scadenza, il binding del chiamante/e i controlli anti-replay restano in un
  fixture di test solo per l’elicitation; non è necessario alcun payload Sampling deprecato.
- Mantenuta la [lezione sulle novità](./01-CoreConcepts/mcp-2026-07-28.md),
  lezione 05 sui contesti espliciti e sulla generazione diretta, oltre alle voci
  storiche qui sotto. Nessuna versione dell’SDK è cambiata e non è stato aggiunto alcun nuovo esempio al programma didattico.
- I file di traduzione non sono stati modificati. Le rimozioni esatte, i link sostitutivi,
  i limiti di convalida e le fonti di rigenerazione sono riportati nel
  [registro della migrazione](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Verifica della migrazione degli esempi MCP del 2026-07-28

Una verifica di tutti gli esempi rispetto alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
ha rilevato che il repository usa già gli SDK di destinazione, quindi la migrazione è limitata. L’
inventario completo e i risultati sono disponibili in
[working/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Server dei laboratori di database (`11-MCPServerHandsOnLabs/solution`)** non usa più
  la funzione helper deprecata dell’SDK per i log del protocollo. Lo strumento di report registra un conteggio di righe sanificato su stderr tramite il
  modulo Python `logging` , poiché la funzionalità Logging
  è deprecata nella specifica 2026-07-28. I test wire e il testo del laboratorio
  in inglese sono stati aggiornati di conseguenza e la suite ora passa con gli avvisi di deprecazione
  trattati come errori.
- **Server TypeScript stdio (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  la descrizione del pacchetto ora indica la specifica 2026-07-28 anziché la 2025-11-25.
  Il codice usava già il moderno `serveStdio` punto di ingresso.
- Nessuna versione dell’SDK è cambiata; le versioni bloccate esistenti corrispondono già agli obiettivi attuali.

## 3 dicembre 2026

Le voci di questa data sono elencate dalla più recente alla meno recente.

### Copertura di Microsoft Foundry Toolbox (fasi 1–3)

Unite il 3 dicembre 2026 in tre PR impilate:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (fase 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (fase 2) e
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (fase 3),
ciascuna basata sulla precedente.

- **Spiegata la differenza tra Foundry Toolkit, Toolbox e bridge MCP** nella lezione 3.7 e
  nella lezione 5.13. Aggiunte voci di glossario collegate tra loro per Foundry Toolkit, Foundry
  Toolbox e bridge MCP, portando il
  [glossario](./00-Introduction/glossary.md) a 45 termini (#1335).
- **Aggiunta la lezione facoltativa 3.16,
  [Che cos’è Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  contrassegnata come *Facoltativa – richiede il cloud*. Elenca gli strumenti di una toolbox usando MCP
  Inspector e un client Python, spiega che `require_approval=always`
  non blocca una chiamata sull’endpoint e include passaggi per la pulizia. I test offline
  sono in `03-GettingStarted/tests/python/test_toolbox.py`; le esecuzioni dal vivo
  su una toolbox reale non sono state effettuate (#1336).
- **Aggiunta la lezione facoltativa 5.18,
  [Agente ospitato con Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  contrassegnata come *Facoltativa – richiede il cloud*, con esempi solo in Python e .NET. Un
  chiamante chiede all’utente prima di qualsiasi strumento che richieda approvazione e nega la richiesta quando nessuno
  può rispondere. La lezione tratta anche il blocco delle versioni, la ricerca degli strumenti e
  l’accesso per conto dell’utente, segnala le funzionalità Preview e include
  passaggi per la pulizia. I test offline di approvazione vengono eseguiti in CI (pytest per Python e un esecutore di test rapido
  .NET); non sono state effettuate esecuzioni dal vivo su una toolbox reale
  (#1337).
- **Elencate entrambe le lezioni come *Facoltativa – richiede il cloud*** nel README principale,
  nella guida allo studio e negli elenchi delle lezioni dei moduli 03 e 05. Ogni voce
  specifica che la lezione richiede risorse Azure (a pagamento). Il registro di convalida degli esempi
  (`.github/samples.json`) ora include l’esempio Python della lezione 3.16 e i progetti .NET della
  lezione 5.18; Dependabot controlla i pacchetti NuGet in
  `05-AdvancedTopics`.
- **Convalida del branch principale:** Al `main` commit `8c13e61`, l’
  [esecuzione della convalida degli esempi](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  ha superato tutti e 31 i job (un job di selezione e 30 job dei progetti di esempio). Questi
  includono i test Python del modulo 03, che coprono la lezione 3.16, e i job
  Python e .NET della lezione 5.18. L’
  [esecuzione di CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  ha superato tutte e sei le analisi dei linguaggi. Le esecuzioni di convalida degli esempi per i due commit di merge precedenti
  sono state annullate perché il workflow annulla un’esecuzione in corso
  quando arriva un push più recente. I test degli esempi vengono eseguiti offline; nessuno ha usato una
  toolbox attiva, risorse Azure o un modello distribuito.
- La compatibilità di Toolbox con MCP `2026-07-28` non è stata testata in questo
  corso. Il problema di monitoraggio,
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334), è stato
  chiuso con una nota che indica che la convalida sarà approfondita con il team Toolbox. Qui non è riportato alcun risultato di test di compatibilità.
  Nessun risultato di test di compatibilità è riportato qui.
- Le modifiche alle fonti inglesi richiedono la ritraduzione automatica, inclusi la nuova
  lezione e i README degli esempi. Le traduzioni generate e le immagini
  tradotte non sono state modificate.

### Percorso di apprendimento per principianti e stato attuale

Unito nelle PR [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
fino a [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332), una
PR per area. Si è trattato soprattutto di una modifica alla documentazione, ma quattro PR hanno anche
modificato codice, notebook o test (elencati di seguito).

- **Riorientato il README principale** verso un avvio rapido, obiettivi di apprendimento, un percorso di apprendimento in cinque fasi,
  stime di livello e durata e prerequisiti essenziali.
  I contenuti sullo stato di manutenzione sono stati rimossi dal testo per gli studenti e inseriti in questo
  changelog e nel [rapporto di correzione](./REMEDIATION_REPORT.md).
- **Aggiunto un glossario** di 42 termini fondamentali in
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) e aggiornata
  la [guida allo studio](./study_guide.md) con percorsi di apprendimento, incluso un
  percorso rapido (00, 01, 03.01, 03.02, 03.13, poi 02) con stime dei tempi.
- **Revisionati tutti e 13 i moduli (00-12)** per i principianti, con obiettivi più chiari,
  prerequisiti e passaggi successivi. Ogni PR del modulo elenca le fonti inglesi
  modificate.
- **Modificati codice e test insieme alle lezioni:**
  - Le chiamate agli strumenti suggerite dal modello ora richiedono l’approvazione nelle soluzioni client LLM
    per tutte e cinque le lingue; la lezione MCP Apps indica i controlli
    (#1332).
  - La soluzione TypeScript simple-auth gestisce i file di token in un modulo dedicato
    e include test dei token (#1332).
  - Aggiunto un test per la calcolatrice Python
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) e un
    test del documento del laboratorio di database
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - Revisionati due notebook del modulo 05 (#1323) e aggiornato il registro di convalida degli esempi
    e i relativi test (`.github/samples.json`) Convalida del branch principale (#1332).
- **Al:** commit `main` , l’ `5fea3b7`esecuzione della convalida degli esempi
  [ha superato tutti e 29 i job](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  un job di selezione e 28 job dei progetti di esempio (, e l’)esecuzione di CodeQL
  [ha superato tutte e sei le analisi dei linguaggi. Questi conteggi riguardano solo quei workflow.](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  Non dimostrano che ogni frammento di lezione venga eseguito e non includono provider
  attivi, strumenti grafici o tecnologie assistive, la privacy dei file di token su
  Windows né la chiusura di eventuali avvisi di sicurezza.
  Le modifiche alle fonti inglesi richiedono la ritraduzione automatica. Nessuna modifica alle traduzioni
- è stata integrata dal 2 dicembre, quindi le copie tradotte potrebbero non riflettere ancora questi
  aggiornamenti. Le traduzioni generate e le immagini tradotte non sono state modificate.
  Migrazione MCP 2026-07-28, copertura CI e aggiornamenti delle dipendenze

### Uniti il 3 dicembre 2026 nelle PR

fino a
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) Migrati le lezioni e gli esempi di prima parte nei moduli 00-12
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **a MCP** : richieste stateless,
  `2026-07-28`, metadati delle richieste, `server/discover`, e linee guida riviste su autorizzazione e sicurezza. PR dei
  `resultType`moduli:
  , e [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
  [#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302) (01),
  [#1284](https://github.com/microsoft/mcp-for-beginners/pull/1284) (02),
  [#1289](https://github.com/microsoft/mcp-for-beginners/pull/1289) (03),
  [#1301](https://github.com/microsoft/mcp-for-beginners/pull/1301) (04),
  [#1285](https://github.com/microsoft/mcp-for-beginners/pull/1285) (05),
  [#1296](https://github.com/microsoft/mcp-for-beginners/pull/1296) (06),
  [#1298](https://github.com/microsoft/mcp-for-beginners/pull/1298) (07),
  [#1297](https://github.com/microsoft/mcp-for-beginners/pull/1297) (08),
  [#1286](https://github.com/microsoft/mcp-for-beginners/pull/1286) (09),
  [#1290](https://github.com/microsoft/mcp-for-beginners/pull/1290) (10),
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)Sostituiti gli esempi obsoleti o non supportati
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **API inventate,** (canali secondari legacy e affermazioni non supportate su statistiche e conformità
  con esempi attuali eseguibili.) Uniti gli aggiornamenti delle dipendenze specifici per i moduli
  per i moduli 02, 03, 04 e
- **, e** . La
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)migrazione completa del modulo 04 in
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))1301 sostituisce l’aggiornamento minimo
  1282. #Aggiunte la convalida degli esempi e la copertura degli aggiornamenti #in
- **PR** : un registro degli esempi, convalida nativa filtrata per percorso, individuazione dei manifest e
  [copertura Dependabot. È stato aggiunto anche il #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)rapporto di correzione
  Comandi mancanti, codici di uscita diversi da zero e rilevamento di test vuoto causano un errore anziché
  essere ignorati. [Uniti gli aggiornamenti dei documenti storici](./REMEDIATION_REPORT.md).
  in
  PR
- **Uniti gli aggiornamenti di routine delle dipendenze** 2.1.0 in
  [l’esempio di autenticazione DCR #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **CIMD:** `@modelcontextprotocol/node` , Spring Boot starter parent 4.2.0
  e pydantic, httpx e python-dotenv/1314 fino a (#1304)Le patch unite non dimostrano che gli avvisi di sicurezza GitHub siano stati chiusi. (#1313),
  I responsabili della manutenzione devono confermare lo stato degli avvisi, la scansione dei segreti e le impostazioni effettive di (#CodeQL con accesso autorizzato alla scheda Security. I dettagli non sono inclusi in questo #1317).
- file pubblico.
  Riferimenti storici e navigazione delle correzioni
  Contrassegnato il
  rapporto di verifica

### come riferimento storico del 2 dicembre, senza riscriverne i conteggi originali o gli esiti relativi agli esempi.

- Inserito un collegamento al [rapporto di correzione](./AUDIT_REPORT.md) per le modifiche successive, la copertura delle verifiche attuali e gli ostacoli rimanenti. Questo
  documento di accompagnamento è stato integrato nella
- PR [Chiarite le responsabilità di host, client, server e modello nel README principale](./REMEDIATION_REPORT.md) e nella guida allo studio. Le sole versioni dell’SDK non dimostrano la conformità.
  Registrata la fotografia storica, risalente all’inizio del 3 dicembre, degli avvisi Dependabot paginati
  record restituiti, uno dei quali già corretto
  [come dato storico, non come stato attuale degli #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- avvisi. Le patch aperte non equivalgono a chiusure effettive; le impostazioni di scansione dei segreti
  e di sicurezza non accessibili restano non verificate.
- 2 dicembre 2026 (185
  Verifica della convalida e chiarimenti sul protocollo) Aggiunto un
  rapporto di verifica
  datato, con un riferimento

## basato su fonti ufficiali, inventario degli esempi, risultati osservati dei comandi, lacune nella copertura e

### attività successive prioritarie. Si tratta di una verifica parziale, non di un’autorizzazione di sicurezza

- né dell’affermazione che tutti gli esempi funzionino. [Corretto l’](./AUDIT_REPORT.md) esempio MRTR, i campi obbligatori result e cache,
  le rimozioni del trasporto, i requisiti di individuazione e i controlli dell’emittente delle risposte di autorizzazione.
  Chiarite la protezione dell’integrità e il binding del chiamante per lo stato riproposto.
  Distinti gli esempi dell’SDK legacy mantenuti intenzionalmente dalla disponibilità degli SDK attuali
- e corretti nella guida allo studio i riferimenti a Tasks e SSE. `2026-07-28` Corretto l’esempio MRTR, i campi result e cache obbligatori,
  le rimozioni del trasporto, i requisiti di individuazione e i controlli dell’emittente delle risposte di autorizzazione. Chiarite la protezione dell’integrità e il binding del chiamante per lo stato riproposto.
  Distinti gli esempi dell’SDK legacy mantenuti intenzionalmente dalla disponibilità degli SDK attuali
- e corretti nella guida allo studio i riferimenti a Tasks e SSE.
  Chiarite le responsabilità di host, client, server e modello nel README principale e nella guida allo studio. Le sole versioni dell’SDK non dimostrano la conformità.
- Preparati fix separati per dipendenze e calcolatrice con ambito di modulo; il loro
  stato di verifica e unione è riportato nel rapporto di audit e, per la
  migrazione successiva, nel [rapporto di risoluzione](./REMEDIATION_REPORT.md).
- Uniti inoltre il 2 dicembre: il client Python ora segue la paginazione del
  catalogo degli strumenti ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  sono stati corretti i collegamenti non funzionanti alle risorse di sicurezza avanzata
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), gli esempi Python
  sono stati allineati alle versioni supportate dell’SDK MCP
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272))e
  sono stati integrati i consueti aggiornamenti delle dipendenze (#1257 fino a #1269 e #1273 fino a
  #1276).
- Le modifiche alla versione inglese richiedono la ritraduzione automatica. Le traduzioni generate
  e le immagini tradotte non sono state modificate.

## 9 settembre 2026

### Allineamento alla specifica finale MCP 2026-07-28

Aggiornato il curriculum inglese, passando dalle indicazioni della release candidate e della `2025-11-25`
versione di base alla specifica MCP `2026-07-28` finale.

- **Aggiornati**: i riferimenti alla versione corrente, i collegamenti alla specifica, le indicazioni sulle richieste
  stateless, `server/discover`le intestazioni HTTP Streamable e il ciclo di vita dell’estensione Tasks in
  38 file di documentazione in inglese.
- **Corretto**: Elicitation ora usa `elicitation/create`, Sampling usa
  `sampling/createMessage`, e `InputRequiredResult.resultType` usa
  `"input_required"`.
- **Sostituita**: la lezione imprecisa sullo stato della conversazione Root Context con una
  lezione Roots conforme al protocollo, che tratta suggerimenti informativi sul file system, il
  flusso corrente con più round trip, i confini di sicurezza e le opzioni di migrazione.
- **Chiarito che**: Roots, Sampling, Logging e Dynamic Client Registration sono
  deprecati in `2026-07-28`, con le sostituzioni consigliate e la prima
  data di rimozione documentate.
- **Contrassegnati**: gli esempi che dipendono ancora da MCP `2025-11-25`, HTTP+SSE,
  handshake di inizializzazione o sessioni di protocollo: sono mantenuti come esempi di
  compatibilità legacy, anziché essere presentati come implementazioni attuali.
- **Indicazioni sulla sicurezza**: Aggiornate le guide di sicurezza autonome per usare
  l’autorizzazione per richiesta e handle espliciti dello stato dell’applicazione, anziché
  ID di sessione del protocollo rimossi. I Client ID Metadata Documents sono ora il
  metodo di registrazione preferito; DCR è documentato solo per compatibilità.
- **Materiale di supporto**: Aggiornati la guida allo studio, la checklist per i collaboratori,
  il caso di studio Publora e il caso di studio APIM. La procedura guidata APIM ora consiglia
  il suo endpoint HTTP Streamable `/mcp` corrente invece di quello deprecato `/sse`.
- **Collegamenti canonici**: Sostituiti gli URL ritirati e di bozza della specifica nei file Markdown
  sorgente in inglese con collegamenti versionati, `2026-07-28` mantenendo i collegamenti espliciti
  alle versioni legacy quando un esempio è vincolato a strumenti meno recenti.
- **Nomi file stabili**: Rinominata la guida alla specifica finale e due guide di sicurezza per
  rimuovere i suffissi relativi alla release candidate e all’anno, quindi aggiornati tutti i collegamenti ipertestuali inglesi
  ai relativi percorsi stabili.
- **Nuovo esempio di autorizzazione**: Aggiunto un
  [server di risorse MCP TypeScript `2026-07-28` testato](./02-Security/samples/cimd-dcr-auth/README.md)
  che confronta i Client ID Metadata Documents preferiti con il fallback deprecato di Dynamic
  Client Registration. L’esempio include l’individuazione RFC 9728, la convalida JWKS,
  ambiti per strumento, dodici test e una procedura guidata di configurazione Auth0.
- **Ambito della traduzione**: Sono stati modificati solo i file sorgente inglesi; le
  traduzioni generate e le immagini tradotte restano invariate, poiché vengono tradotte automaticamente.

## 29 luglio 2026

### Nuovo complemento per il Modulo 08: sidecar di affidabilità e nuovi tentativi sicuri

Aggiunta una lezione complementare indipendente dal fornitore per gli strumenti MCP che producono effetti nel
mondo reale, allineata alla `2026-07-28` specifica finale.

- **Nuova**: La [lezione complementare sui sidecar di affidabilità][reliability-sidecar]
  usa la storia di un ticket di assistenza, due diagrammi Mermaid e un flusso
  decisionale per i tentativi ripetuti, per illustrare chiavi operative stabili, ammissione atomica dei duplicati,
  riconciliazione, prove e confini dell’estensione Tasks.
- **Nuovo**: Un esercizio di iniezione dei guasti con Python e SQLite della libreria standard
  usa archivi separati per operazioni e ticket per dimostrare la perdita di una risposta
  dopo il commit di un effetto esterno. Sei test deterministici coprono duplicazioni
  ingenue, ripristino controllato dopo il riavvio, conflitti di payload, risultati memorizzati nella cache,
  richieste attive e ammissione concorrente dei duplicati.
- **Aggiornato**: Il Modulo 08 ora rimanda alla lezione complementare e identifica il
  modello di richiesta `2026-07-28` finale stateless, distingue l’osservabilità OpenTelemetry
  dalla funzionalità di logging MCP deprecata e limita il suo
  esempio generico di nuovi tentativi alle operazioni di sola lettura.
- **Facoltativo**: La lezione associa i suoi concetti trasferibili a un’implementazione della community
  contrassegnata, senza rendere il servizio ospitato o una chiamata di rete parte
  dell’esercizio.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2 luglio 2026

### Nuova lezione: la release candidate della specifica MCP 2026-07-28

Aggiunta una trattazione della prossima `2026-07-28` release candidate della specifica MCP (annunciata il 21 maggio 2026; rilascio finale previsto per il 28 luglio 2026), riassunta a partire dal [post ufficiale di annuncio](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). La versione di riferimento del curriculum resta **la specifica MCP 2025-11-25** fino alla pubblicazione della nuova versione; questa è quindi presentata come indicazione per il futuro, non come revisione delle lezioni esistenti.

- **Nuovo**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — una lezione completa che tratta il nucleo stateless del protocollo (la rimozione dell’ `initialize` handshake e `Mcp-Session-Id`), le nuove `Mcp-Method`/`Mcp-Name` intestazioni di routing, `ttlMs`/`cacheScope` i metadati di caching, W3C Trace Context in `_meta`, il framework formale Extensions, (MCP Apps e la nuova estensione Tasks), sei SEP per rafforzare l’autorizzazione, la deprecazione di Roots,/Sampling,/Logging e il passaggio completo a JSON Schema 2020-12 per gli schemi degli strumenti.
- **Aggiornati** con richiami alle nuove lezioni orientati al futuro:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): nota sulla versione del protocollo, sezioni Sampling,/Roots,/Logging,/Tasks e «What's next»
  - [02-Security/README.md](./02-Security/README.md): richiamo al rafforzamento dell’autorizzazione
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): richiamo al trasporto stateless
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): richiamo alla deprecazione di Sampling
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): richiamo alla deprecazione di Logging e all’estensione Tasks
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): richiamo al routing/delle sessioni stateless
  - [README.md](./README.md): nota «Guardando al futuro» nella sezione sulla specifica e una nuova `1.1` voce nella tabella dei moduli del curriculum
  - [study_guide.md](./study_guide.md): punto dedicato alle novità future nella panoramica dei concetti fondamentali e nota aggiuntiva con data
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): richiamo nella mappa dei trasporti, prima del `mcp-session-id` modello di richiesta stateless
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): richiamo nella panoramica del modulo su Root Contexts,/sulle deprecazioni di Sampling e sull’estensione Tasks
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): richiamo al rafforzamento dell’autorizzazione

## 24 giugno 2026

### Nuova lezione: usare MCP nell’app Copilot

- [Sezione Strumenti](./12-tooling/README.md) Aggiunta la sezione sugli strumenti.
- [MCP nell’app Copilot](./12-tooling/01-copilot-app/README.md)

## 16 giugno 2026

### Allineamento alla specifica MCP e convalida degli esempi

Convalidato il curriculum rispetto all’attuale **specifica MCP 2025-11-25** e agli SDK ufficiali più recenti, quindi corretti i restanti riferimenti obsoleti alla specifica e verificato che gli esempi principali siano ancora compilabili ed eseguibili.

#### Correzioni delle versioni della specifica (2025-06-18 / 2025-03-26 → 2025-11-25)

Aggiornati i contenuti inglesi che indicavano ancora una revisione precedente della specifica come *standard/corrente* , e reindirizzati i collegamenti ai percorsi canonici `modelcontextprotocol.io` della specifica:
- **05-AdvancedTopics/mcp-security/README.md**: Aggiornati il banner «Standard corrente», l’introduzione, il titolo dei principi fondamentali di sicurezza, il titolo dei requisiti obbligatori, la sezione Microsoft Entra ID, i collegamenti a Riferimenti e risorse e l’avviso conclusivo sulla sicurezza (8 riferimenti) alla versione 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Aggiornato il collegamento alla specifica in Risorse aggiuntive e il banner «Standard corrente» alla versione 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Sostituito il collegamento obsoleto a `2025-03-26` security-and-trust con la pagina corrente delle migliori pratiche di sicurezza 2025-11-25
- **03-GettingStarted/14-sampling/README.md**: Aggiornato il collegamento ufficiale alla documentazione Sampling alla versione 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Aggiornato il riferimento al «protocollo MCP corrente» al presente e il collegamento alla specifica in Risorse aggiuntive alla versione 2025-11-25 (le note storiche sulla deprecazione di SSE sono state mantenute per accuratezza)

#### Convalida degli esempi con gli SDK correnti

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` risolto `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` superato senza errori di tipo — le API `McpServer`/`StdioServerTransport` esistenti restano valide
- **Python (03-GettingStarted/01-first-server/solution/python)**: Convalidato in un `.venv` isolato `mcp[cli]` (1.27.2); `py_compile` superato e `FastMCP.list_tools()` restituito correttamente `add` e gli `subtract` strumenti
- Verificato che tutti gli esempi `@modelcontextprotocol/sdk` si risolvano negli intervalli di versione (`>=1.26.0` / `^1.26.0` / `^1.27.0`) correnti `1.29.0` senza modifiche incompatibili alle API

#### Allineamento dei vincoli delle dipendenze (colmare le lacune nelle versioni)

Aggiornati i vincoli obsoleti degli SDK affinché ogni esempio usi la versione corrente di MCP, in linea con la convenzione adottata in tutto il repository:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Aggiornato `@modelcontextprotocol/sdk` da `^1.8.0` → `>=1.26.0` e aggiornata la descrizione obsoleta del `"updated for MCP 2025-06-18"` pacchetto a `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** e **lab4/code/github_mcp_server/pyproject.toml**: Aggiornato il vincolo esatto `mcp==1.23.0` → `mcp>=1.26.0`; rigenerati entrambi i `uv.lock` file (`uv lock`) affinché i file di lock usino la versione corrente di `mcp 1.27.2` e restino sincronizzati con i manifest

#### Analisi delle lacune del curriculum — copertura delle funzionalità dell’ultima specifica

Verificato che il curriculum copra già tutte le primitive introdotte o/ampliate in MCP 2025-11-25, quindi non restano lacune nei contenuti:
- **Sampling**: Lezione 03-GettingStarted/14-sampling e 05-AdvancedTopics/mcp-sampling
- **Elicitation (inclusa la modalità URL)**: Documentata in 01-CoreConcepts e 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Documentati in 00-Introduction, 01-CoreConcepts e 05-AdvancedTopics/mcp-root-contexts
- **Tasks (operazioni sperimentali di lunga durata)**: Documentate in 01-CoreConcepts e 05-AdvancedTopics/mcp-protocol-features
- **Annotazioni degli strumenti** (`readOnlyHint` / `destructiveHint`): Documentate in 01-CoreConcepts e 05-AdvancedTopics/mcp-protocol-features

### Rafforzamento della sicurezza e risoluzione delle vulnerabilità delle dipendenze

Eseguita una verifica completa della sicurezza su tutti i manifest delle dipendenze e sul codice sorgente degli esempi, quindi risolti tutti gli avvisi npm segnalati e un problema a livello di codice. Dopo la risoluzione, i `npm audit` rapporti indicano **0 vulnerabilità** in ogni directory sottoposta ad audit.

#### Vulnerabilità delle dipendenze npm (transitive) — Risolte

Verificati tutti i 15 file `package-lock.json` inclusi nel repository. Le vulnerabilità erano limitate alle dipendenze transitive richieste dallo strumento di sviluppo MCP Inspector, dal client OpenAI e dall’SDK MCP; ora sono tutte risolte senza compromettere gli esempi:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** e **lab3/code/weather_mcp/inspector**: Aggiornato `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), eliminando le vulnerabilità incluse nei pacchetti `ajv`, `brace-expansion`, `diff`, `path-to-regexp` e `ws` un’entry npm `overrides` per forzare la versione corretta di `shell-quote@1.8.4` e rimuovere l’ultima vulnerabilità critica presente in `concurrently`; rigenerati entrambi i file di lock (ora 0 vulnerabilità)
- **03-GettingStarted/samples/typescript**: `npm audit fix` aggiornata la dipendenza transitiva `qs` (moderata) a una versione corretta
- **03-GettingStarted/samples/javascript**: `npm audit fix` aggiornata la dipendenza transitiva `hono` (moderata) a una versione corretta
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` aggiornata la dipendenza transitiva `form-data` (alta) a una versione corretta
- **03-GettingStarted/11-simple-auth/solution/typescript**: Generato il file `package-lock.json` in modo che il progetto sia riproducibile e verificabile (0 vulnerabilità)

#### Correzione di sicurezza a livello di codice (OWASP A03: Injection)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Rimosso `shell=True` dal `open_in_vscode` strumento. In precedenza, `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` consentiva ai metacaratteri della shell in un percorso di cartella di essere interpretati come parte del `cmd.exe` (vettore di command injection). Ora avvia direttamente il `Code.exe` percorso risolto con la cartella come argomento — senza shell — con un comportamento funzionalmente equivalente e sicuro

#### Verifica delle dipendenze Python

- Verificati tutti i file requirements Python con `pip-audit`. `05-AdvancedTopics` e `03-GettingStarted/samples/python` rilevate **nessuna vulnerabilità nota** (i cui `mcp` / `httpx` / `pydantic` / `python-dotenv` intervalli di versione corrispondono alle versioni corrette attuali)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` ha segnalato la dipendenza transitiva **`werkzeug` 3.1.1** con tre avvisi di sicurezza `safe_join` DoS dovuti ai nomi di dispositivo Windows — `CVE-2025-66221`, `CVE-2026-21860`, e `CVE-2026-27199` (tutti risolti nella versione 3.1.6). Aggiunto un vincolo di sicurezza esplicito `werkzeug>=3.1.6` per ottenere la versione corretta; verificato che il vincolo venga risolto correttamente con lo `chainlit` / `mcp` / `semantic-kernel` stack

### Ridenominazione del prodotto

Aggiornati tutti i contenuti del programma per riflettere la ridenominazione dei prodotti Microsoft:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Aggiornato il link alla community Discord
- **AGENTS.md**: Aggiornato il riferimento al server Discord
- **README.md**: Aggiornati i riferimenti all’ecosistema tecnologico
- **study_guide.md**: Aggiornati i riferimenti ai case study
- **05-AdvancedTopics/README.md**: Aggiornati il titolo e la descrizione del modulo 5.13
- **05-AdvancedTopics/mcp-integration/README.md**: Aggiornati l’intestazione della sezione e la descrizione
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Aggiornati il titolo completo del modulo e i contenuti
- **05-AdvancedTopics/mcp-security-entra/README.md**: Aggiornato il collegamento di riferimento incrociato
- **07-LessonsfromEarlyAdoption/README.md**: Aggiornati i riferimenti ai case study
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Aggiornati l’intestazione della sezione 9, i badge e le funzionalità
- **08-BestPractices/README.md**: Aggiornato il link alla community Discord
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Aggiornato il riferimento al canale Discord
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Aggiornato il riferimento alla distribuzione del modello
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Aggiornata la tabella AI Services
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Aggiornati i riferimenti alle risorse

#### AI Toolkit / AITK → Estensione Microsoft Foundry Toolkit per VS Code
- **README.md**: Aggiornati i riferimenti al programma principale
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Aggiornati il titolo del modulo, la panoramica e tutte le intestazioni del modulo
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Aggiornati il titolo, gli obiettivi di apprendimento, le istruzioni di configurazione e le risorse
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Aggiornati il titolo, gli obiettivi di apprendimento, la tabella degli host MCP e i riferimenti incrociati
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Aggiornati il titolo, i badge, i prerequisiti e le risorse
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Aggiornati i riferimenti ad Agent Builder e il link per i commenti
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Aggiornati i prerequisiti e i riferimenti all’estensione

---

## 11 aprile 2026

### Nuova lezione, correzioni alla documentazione e aggiornamenti delle dipendenze

#### Aggiunti nuovi contenuti al programma

**Modulo 05 - Argomenti avanzati**
- **Lezione 5.17: ragionamento multi-agente avversariale con MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): nuova guida completa sul modello del dibattito avversariale per sistemi multi-agente
  - Diagramma di architettura Mermaid: due agenti → server MCP condiviso → trascrizione del dibattito → giudice → verdetto
  - Server degli strumenti MCP condiviso (`web_search` + `run_python`) implementato in Python e TypeScript
  - Prompt di sistema contrapposti (A FAVORE / CONTRARIO / Giudice) con requisiti espliciti per l’uso degli strumenti
  - Orchestratore del dibattito in Python, TypeScript e C# per gestire i turni e instradare gli argomenti
  - Collegamento MCP `ClientSession` dell’orchestratore a chiamate reali degli strumenti
  - Tabella dei casi d’uso (rilevamento delle allucinazioni, modellazione delle minacce, revisione della progettazione API, verifica dei fatti, scelta delle tecnologie)
  - Considerazioni sulla sicurezza: esecuzione in sandbox, convalida delle chiamate agli strumenti, limitazione della frequenza, registrazione degli audit
  - Esercizio strutturato con tre scenari pratici (revisione del codice, decisione architetturale, moderazione dei contenuti)

#### Correzioni alla documentazione

**Modulo 03 - Introduzione**
- **05-stdio-server/README.md**: Corretto l’esempio incompleto di server stdio TypeScript — aggiunta l’istanza di trasporto mancante (`new StdioServerTransport()`) e `server.connect(transport)` la chiamata, per uniformarli agli esempi Python e .NET nella stessa sezione
- **14-sampling/README.md**: Corretto un refuso — corretto `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Aggiornamenti al programma

**README.md principale**
- Aggiunta la voce 5.17 (Ragionamento multi-agente avversariale con MCP) alla tabella del programma, con un link diretto alla nuova lezione

**05-AdvancedTopics/README.md**
- Aggiunta la riga della lezione 5.17 alla tabella delle lezioni

**study_guide.md**
- Aggiunto l’argomento sul ragionamento multi-agente avversariale alla mappa mentale e alla descrizione testuale degli argomenti avanzati

#### Correzioni al codice e alla sicurezza

**Modulo 05 - Agenti avversariali (`mcp-adversarial-agents`)**
- **Correzione di sicurezza — command injection**: Sostituita `execSync` l’interpolazione della shell con `execFile` + `promisify` nello strumento TypeScript `run_python` , eliminando la superficie di attacco della command injection (Il codice controllato dall’LLM viene ora passato come elemento letterale di argv, senza coinvolgere la shell)
- **Collegamento del ciclo degli strumenti MCP**: Aggiornato l’orchestratore del dibattito Python affinché utilizzi `AsyncAnthropic` client (sostituendo la chiamata sincrona bloccante `Anthropic`), passando un `ClientSession` direttamente a ogni turno dell’agente, recuperando le definizioni degli strumenti tramite `session.list_tools()` a ogni turno e inviando i `tool_use` blocchi tramite `session.call_tool()` in un ciclo finché il modello non restituisce una risposta testuale finale

#### Aggiornamenti delle dipendenze

- Aggiornato `hono` alla versione 4.12.12 in più pacchetti (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Aggiornato `@hono/node-server` dalla versione 1.19.11 alla 1.19.13 nei pacchetti TypeScript
- Aggiornato `cryptography` dalla versione 46.0.5 alla 46.0.7 nei pacchetti Python (laboratori 3 e 4 di 10-StreamliningAIWorkflows)
- Aggiornato `lodash` dalla versione 4.17.23 alla 4.18.1 nell’inspector di 10-StreamliningAIWorkflows

#### Traduzioni

- Sincronizzate le traduzioni in oltre 48 lingue con le ultime modifiche alla fonte (aggiornamento i18n)

---

## 5 febbraio 2026

### Convalida dell’intero repository e miglioramenti alla navigazione

#### Aggiunti nuovi contenuti al programma

**Modulo 03 - Introduzione**
- **12-mcp-hosts/README.md**: Nuova guida completa alla configurazione degli host MCP
  - Esempi di configurazione per Claude Desktop, VS Code, Cursor, Cline e Windsurf
  - Modelli di configurazione JSON per tutti i principali host
  - Tabella comparativa dei tipi di trasporto (stdio, SSE/HTTP, WebSocket)
  - Risoluzione dei problemi comuni di connessione
  - Buone pratiche di sicurezza per la configurazione degli host

- **13-mcp-inspector/README.md**: Nuova guida al debug di MCP Inspector
  - Metodi di installazione (npx, npm globale, dal codice sorgente)
  - Connessione ai server tramite stdio e HTTP/SSE
  - Test dei flussi di lavoro di strumenti, risorse e prompt
  - Integrazione di VS Code con MCP Inspector
  - Scenari di debug comuni con relative soluzioni

**Modulo 04 - Implementazione pratica**
- **pagination/README.md**: Nuova guida all’implementazione della paginazione
  - Modelli di paginazione basata su cursore in Python, TypeScript e Java
  - Gestione della paginazione lato client
  - Strategie di progettazione dei cursori (opachi o strutturati)
  - Consigli per l’ottimizzazione delle prestazioni

**Modulo 05 - Argomenti avanzati**
- **mcp-protocol-features/README.md**: Nuova analisi approfondita delle funzionalità del protocollo
  - Implementazione delle notifiche di avanzamento
  - Modelli di annullamento delle richieste
  - Modelli di risorse con schemi URI
  - Gestione del ciclo di vita del server
  - Controllo del livello di registrazione
  - Modelli di gestione degli errori con codici JSON-RPC

#### Correzioni alla navigazione (Aggiornati oltre 24 file)

**README dei moduli principali**
 Ora include link sia alla prima lezione SIA al modulo successivo

**File secondari di 02-Security**
- Tutti e 5 i documenti supplementari sulla sicurezza ora includono la navigazione «Prossimi passi»:

**File di 09-CaseStudy**
- Tutti i file dei case study ora includono una navigazione sequenziale:

**Laboratori di 10-StreamliningAI**
Aggiunta la sezione «Prossimi passi» alla panoramica del modulo 10 e al modulo 11

#### Correzioni al codice e ai contenuti

**Aggiornamenti di SDK e dipendenze**
Corretta la versione vuota di openai impostandola su `^4.95.0`
Aggiornato l’SDK da `^1.8.0` a `>=1.26.0`
Aggiornati i vincoli di versione di mcp a `>=1.26.0`

**Correzioni al codice**
Corretto il modello non valido `gpt-4o-mini` in `gpt-4.1-mini`

**Correzioni ai contenuti**
Corretto il link non funzionante `READMEmd` → `README.md`, corretta l’intestazione del programma `Module 1-3` → `Module 0-3`, corretto il percorso con distinzione tra maiuscole e minuscole
Rimosso il duplicato corrotto dei contenuti del case study 5

**Miglioramenti alla guida per principianti**
Aggiunti un’introduzione adeguata, obiettivi di apprendimento e prerequisiti per principianti

#### Aggiornamenti al programma

**README.md principale**
- Aggiunte le voci 3.12 (Host MCP), 3.13 (MCP Inspector), 4.1 (Paginazione), 5.16 (Funzionalità del protocollo) alla tabella del programma

**README dei moduli**
Aggiunte le lezioni 12 e 13 all’elenco delle lezioni
Aggiunta la sezione Guide pratiche con un link alla paginazione
Aggiunte le lezioni 5.15 (Trasporto personalizzato) e 5.16 (Funzionalità del protocollo)

**study_guide.md**
- Aggiornata la mappa mentale con tutti i nuovi argomenti: configurazione degli host MCP, MCP Inspector, strategie di paginazione, approfondimento sulle funzionalità del protocollo

## 28 gennaio 2026

### Verifica della conformità alla specifica MCP 2025-11-25

#### Potenziamento dei concetti fondamentali (01-CoreConcepts/)
- **Nuovo primitivo client - Roots**: Aggiunta una documentazione completa sul primitivo client Roots, che consente ai server di comprendere i confini del file system e le autorizzazioni di accesso
- **Annotazioni degli strumenti**: Aggiunta documentazione sulle annotazioni del comportamento degli strumenti (`readOnlyHint`, `destructiveHint`) per migliorare le decisioni relative all’esecuzione degli strumenti
- **Chiamate agli strumenti nel campionamento**: Aggiornata la documentazione sul campionamento per includere `tools` e `toolChoice` i parametri per l’invocazione degli strumenti guidata dal modello durante le richieste di campionamento
- **Elicitazione in modalità URL**: Aggiunta documentazione sull’elicitazione basata su URL per le interazioni web esterne avviate dal server
- **Attività (Sperimentale)**: Aggiunta una nuova sezione che documenta la funzionalità sperimentale Tasks per i wrapper di esecuzione durevole e il recupero differito dei risultati
- **Supporto per le icone**: Segnalato che strumenti, risorse, modelli di risorsa e prompt possono ora includere icone come metadati aggiuntivi

#### Aggiornamenti della documentazione
- **README.md**: Aggiunti il riferimento alla versione MCP Specification 2025-11-25 e una spiegazione della gestione delle versioni basata sulla data
- **study_guide.md**: Aggiornata la mappa del curriculum per includere Tasks e Tool Annotations nella sezione Concetti fondamentali; aggiornata la data del documento

#### Verifica della conformità alle specifiche
- **Versione del protocollo**: Verificato che tutti i riferimenti nella documentazione rimandino all'attuale MCP Specification 2025-11-25
- **Allineamento dell'architettura**: Confermata l'architettura a due livelli (Livello dati + livello di trasporto) accuratezza della documentazione
- **Documentazione delle primitive**: Convalidate le primitive del server (Risorse, prompt, strumenti) e le primitive del client (Sampling, Elicitation, Logging, Roots)
- **Meccanismi di trasporto**: Verificata l'accuratezza della documentazione sui trasporti STDIO e Streamable HTTP
- **Indicazioni sulla sicurezza**: Confermato l'allineamento con l'attuale documentazione MCP Security Best Practices

#### Principali funzionalità di MCP 2025-11-25 documentate
- **Individuazione tramite OpenID Connect**: Individuazione del server di autenticazione tramite OIDC
- **Documenti di metadati dell'ID client OAuth**: Meccanismo di registrazione dei client consigliato
- **JSON Schema 2020-12**: Dialetto predefinito per le definizioni degli schemi MCP
- **Sistema di livelli degli SDK**: Formalizzati i requisiti per il supporto delle funzionalità e la manutenzione degli SDK
- **Struttura di governance**: Formalizzati i gruppi di lavoro e i gruppi di interesse nella governance MCP

### Aggiornamento sostanziale della documentazione sulla sicurezza (02-Sicurezza/)

#### Workshop del MCP Security Summit (Sherpa) Integrazione
- **Nuova risorsa formativa pratica**: Aggiunta un'integrazione completa con il [Workshop del MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) in tutta la documentazione sulla sicurezza
- **Copertura del percorso della spedizione**: Documentata l'intera progressione da campo a campo, dal Base Camp al Summit
- **Allineamento OWASP**: Tutte le indicazioni sulla sicurezza ora corrispondono ai rischi della OWASP MCP Azure Security Guide

#### Integrazione di OWASP MCP Top 10
- **Nuova sezione**: Aggiunta alla README principale sulla sicurezza una tabella dei rischi OWASP MCP Top 10 con le mitigazioni Azure
- **Documentazione basata sui rischi**: Aggiornato mcp-security-controls-2025.md con riferimenti ai rischi OWASP MCP per ciascun ambito di sicurezza
- **Architettura di riferimento**: Aggiunti collegamenti all'architettura di riferimento e ai modelli di implementazione della OWASP MCP Azure Security Guide

#### File di sicurezza aggiornati
- **README.md**: Aggiunti una panoramica del workshop Sherpa, una tabella del percorso della spedizione, una sintesi dei rischi OWASP MCP Top 10 e una sezione di formazione pratica
- **mcp-security-controls-2025.md**: Aggiornata l'intestazione a febbraio 2026, aggiunti riferimenti ai rischi OWASP (MCP01-MCP08), corretta l'incoerenza nella versione delle specifiche
- **mcp-security-best-practices-2025.md**: Aggiunta una sezione sulle risorse Sherpa e OWASP, aggiornata la data
- **mcp-best-practices.md**: Aggiunta una sezione di formazione pratica con link a Sherpa e OWASP
- **azure-content-safety-implementation.md**: Aggiunto il riferimento OWASP MCP06, l'allineamento a Sherpa Camp 3 e una sezione sulle risorse aggiuntive

#### Nuovi link alle risorse aggiunti
- [Workshop del MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Pagine dedicate ai singoli rischi OWASP MCP (MCP01-MCP10)

### Allineamento dell'intero curriculum a MCP Specification 2025-11-25

#### Modulo 03 - Introduzione
- **Documentazione degli SDK**: Aggiunto Go SDK all'elenco ufficiale degli SDK; aggiornati tutti i riferimenti agli SDK per allinearli a MCP Specification 2025-11-25
- **Chiarimento sui trasporti**: Aggiornate le descrizioni dei trasporti STDIO e HTTP Streaming con riferimenti espliciti alle specifiche

#### Modulo 04 - Implementazione pratica
- **Aggiornamenti degli SDK**: Aggiunto Go SDK; aggiornato l'elenco degli SDK con il riferimento alla versione delle specifiche
- **Specifiche di autorizzazione**: Aggiornato il link alle specifiche di autorizzazione MCP alla versione attuale 2025-11-25

#### Modulo 05 - Argomenti avanzati
- **Nuove funzionalità**: Aggiunta una nota sulle nuove funzionalità di MCP Specification 2025-11-25 (Tasks, Tool Annotations, Elicitation in modalità URL, Roots)
- **Risorse sulla sicurezza**: Aggiunti ai riferimenti aggiuntivi i link a OWASP MCP Top 10 e al workshop Sherpa

#### Modulo 06 - Contributi della community
- **Elenco degli SDK**: Aggiunti gli SDK Swift e Rust; aggiornato il link alle specifiche alla versione 2025-11-25
- **Riferimento alle specifiche**: Aggiornato il link a MCP Specification con l'URL diretto alle specifiche

#### Modulo 07 - Lezioni dalle prime adozioni
- **Aggiornamenti delle risorse**: Aggiunti ai riferimenti aggiuntivi il link a MCP Specification 2025-11-25 e OWASP MCP Top 10

#### Modulo 08 - Best practice
- **Versione delle specifiche**: Aggiornato il riferimento a MCP Specification alla versione 2025-11-25
- **Risorse sulla sicurezza**: Aggiunti ai riferimenti aggiuntivi OWASP MCP Top 10 e il workshop Sherpa

#### Modulo 10 - Ottimizzazione dei flussi di lavoro IA
- **Aggiornamento del badge**: Modificato il badge della versione MCP: dalla versione dell'SDK (1.9.3) alla versione delle specifiche (2025-11-25)
- **Link alle risorse**: Aggiornato il link a MCP Specification; aggiunto OWASP MCP Top 10

#### Modulo 11 - Laboratori pratici sui server MCP
- **Riferimento alle specifiche**: Aggiornato il link a MCP Specification alla versione 2025-11-25
- **Risorse sulla sicurezza**: Aggiunto OWASP MCP Top 10 alle risorse ufficiali

## 18 dicembre 2025

### Aggiornamento della documentazione sulla sicurezza - MCP Specification 2025-11-25

#### MCP Security Best Practices (02-Security/mcp-best-practices.md) - Aggiornamento della versione delle specifiche
- **Aggiornamento della versione del protocollo**: Aggiornato il riferimento all'ultima MCP Specification 2025-11-25 (pubblicata il 25 novembre 2025)
  - Aggiornati tutti i riferimenti alle versioni delle specifiche da 2025-06-18 a 2025-11-25
  - Aggiornati i riferimenti alle date dei documenti dal 18 agosto 2025 al 18 dicembre 2025
  - Verificato che tutti gli URL delle specifiche rimandino alla documentazione attuale
- **Convalida dei contenuti**: Convalida completa delle best practice di sicurezza rispetto agli standard più recenti
  - **Soluzioni di sicurezza Microsoft**: Verificati la terminologia attuale e i link relativi a Prompt Shields (in precedenza "Rilevamento del rischio di jailbreak"), Azure Content Safety, Microsoft Entra ID e Azure Key Vault
  - **Sicurezza OAuth 2.1**: Confermato l'allineamento con le best practice di sicurezza OAuth più recenti
  - **Standard OWASP**: Convalidato che i riferimenti a OWASP Top 10 for LLMs siano ancora attuali
  - **Servizi Azure**: Verificati tutti i link alla documentazione Microsoft Azure e le relative best practice
- **Allineamento agli standard**: Confermato che tutti gli standard di sicurezza citati siano aggiornati
  - NIST AI Risk Management Framework
  - ISO 27001:2022
  - Best practice di sicurezza OAuth 2.1
  - Framework di sicurezza e conformità Azure
- **Risorse per l'implementazione**: Convalidati tutti i link e le risorse delle guide all'implementazione
  - Modelli di autenticazione di Azure API Management
  - Guide all'integrazione di Microsoft Entra ID
  - Gestione dei segreti con Azure Key Vault
  - Pipeline DevSecOps e soluzioni di monitoraggio

### Garanzia della qualità della documentazione
- **Conformità alle specifiche**: Verificato che tutti i requisiti di sicurezza MCP obbligatori (DEVONO/NON DEVONO) siano allineati alle specifiche più recenti
- **Attualità delle risorse**: Verificati tutti i link esterni alla documentazione Microsoft, agli standard di sicurezza e alle guide all'implementazione
- **Copertura delle best practice**: Confermata la copertura completa di autenticazione, autorizzazione, minacce specifiche dell'IA, sicurezza della catena di fornitura e modelli aziendali

## 6 ottobre 2025

### Ampliamento della sezione introduttiva – Uso avanzato dei server e autenticazione semplice

#### Uso avanzato dei server (03-GettingStarted/10-advanced)
- **Aggiunto un nuovo capitolo**: Introdotta una guida completa all'uso avanzato dei server MCP, che comprende sia le architetture di server normali sia quelle di basso livello.
  - **Server normali e server di basso livello**: Confronto dettagliato ed esempi di codice in Python e TypeScript per entrambi gli approcci.
  - **Progettazione basata su gestori**: Spiegazione della gestione di strumenti basata su gestori/risorse/e prompt per implementazioni di server scalabili e flessibili.
  - **Modelli pratici**: Scenari reali in cui i modelli di server di basso livello sono vantaggiosi per funzionalità e architetture avanzate.

#### Autenticazione semplice (03-GettingStarted/11-simple-auth)
- **Aggiunto un nuovo capitolo**: Guida dettagliata all'implementazione dell'autenticazione semplice nei server MCP.
  - **Concetti di autenticazione**: Spiegazione chiara delle differenze tra autenticazione e autorizzazione e della gestione delle credenziali.
  - **Implementazione dell'autenticazione di base**: Modelli di autenticazione basati su middleware in Python (Starlette) e TypeScript (Express), con esempi di codice.
  - **Passaggio alla sicurezza avanzata**: Indicazioni per iniziare con l'autenticazione semplice e passare a OAuth 2.1 e RBAC, con riferimenti ai moduli sulla sicurezza avanzata.

Queste aggiunte forniscono indicazioni pratiche e operative per creare implementazioni di server MCP più solide, sicure e flessibili, collegando i concetti fondamentali ai modelli avanzati per gli ambienti di produzione.

## 29 settembre 2025

### Laboratori di integrazione dei database per server MCP - Percorso formativo pratico completo

#### 11-MCPServerHandsOnLabs - Nuovo programma completo di integrazione dei database
- **Percorso formativo completo con 13 laboratori**: Aggiunto un programma pratico completo per creare server MCP pronti per la produzione con l'integrazione di database PostgreSQL
  - **Implementazione in scenari reali**: Caso d'uso di analisi di Zava Retail che illustra modelli di livello aziendale
  - **Percorso di apprendimento strutturato**:
    - **Laboratori 00-03: Fondamenti** - Introduzione, architettura di base, sicurezza e multi-tenancy, configurazione dell'ambiente
    - **Laboratori 04-06: Creazione del server MCP** - Progettazione del database e dello schema, implementazione del server MCP, sviluppo degli strumenti  
    - **Laboratori 07-09: Funzionalità avanzate** - Integrazione della ricerca semantica, test e debug, integrazione con VS Code
    - **Laboratori 10-12: Produzione e best practice** - Strategie di distribuzione, monitoraggio e osservabilità, best practice e ottimizzazione
  - **Tecnologie aziendali**: Framework FastMCP, PostgreSQL con pgvector, embedding di Azure OpenAI, Azure Container Apps, Application Insights
  - **Funzionalità avanzate**: Sicurezza a livello di riga (RLS), ricerca semantica, accesso ai dati multi-tenant, embedding vettoriali, monitoraggio in tempo reale

#### Standardizzazione della terminologia - Conversione da moduli a laboratori
- **Aggiornamento completo della documentazione**: Aggiornati sistematicamente tutti i file README in 11-MCPServerHandsOnLabs per usare la terminologia "Lab" invece di "Module"
  - **Intestazioni delle sezioni**: Aggiornato "What This Module Covers" in "What This Lab Covers" in tutti e 13 i laboratori
  - **Descrizione dei contenuti**: Sostituito "This module provides..." con "This lab provides..." in tutta la documentazione
  - **Obiettivi di apprendimento**: Aggiornato "By the end of this module..." in "By the end of this lab..." 
  - **Link di navigazione**: Convertiti tutti i riferimenti "Module XX:" in "Lab XX:" nei rimandi e nei link di navigazione
  - **Monitoraggio del completamento**: Aggiornato "After completing this module..." in "After completing this lab..."
  - **Riferimenti tecnici mantenuti**: Mantenuti i riferimenti ai moduli Python nei file di configurazione (ad es., `"module": "mcp_server.main"`)

#### Miglioramento della guida allo studio (study_guide.md)
- **Mappa visiva del curriculum**: Aggiunta una nuova sezione "11. Database Integration Labs" con una rappresentazione visiva completa della struttura dei laboratori
- **Struttura del repository**: Aggiornata da dieci a undici sezioni principali, con una descrizione dettagliata di 11-MCPServerHandsOnLabs
- **Indicazioni sul percorso di apprendimento**: Migliorate le istruzioni di navigazione per includere le sezioni da 00 a 11
- **Copertura delle tecnologie**: Aggiunti dettagli sull'integrazione di FastMCP, PostgreSQL e dei servizi Azure
- **Risultati di apprendimento**: Messo in evidenza lo sviluppo di server pronti per la produzione, i modelli di integrazione dei database e la sicurezza aziendale

#### Miglioramento della struttura della README principale
- **Terminologia basata sui laboratori**: Aggiornata la README.md principale in 11-MCPServerHandsOnLabs per adottare coerentemente la struttura "Lab"
- **Organizzazione del percorso di apprendimento**: Progressione chiara dai concetti fondamentali all'implementazione avanzata fino alla distribuzione in produzione
- **Orientamento al mondo reale**: Enfasi sull'apprendimento pratico e operativo con modelli e tecnologie di livello aziendale

### Miglioramenti alla qualità e alla coerenza della documentazione
- **Enfasi sull'apprendimento pratico**: Rafforzato in tutta la documentazione l'approccio pratico basato sui laboratori
- **Attenzione ai modelli aziendali**: Evidenziate le implementazioni pronte per la produzione e le considerazioni sulla sicurezza aziendale
- **Integrazione delle tecnologie**: Copertura completa dei moderni servizi Azure e dei modelli di integrazione dell'IA
- **Progressione dell'apprendimento**: Percorso chiaro e strutturato dai concetti di base alla distribuzione in produzione

## 26 settembre 2025

### Miglioramento dei casi di studio - Integrazione con GitHub MCP Registry

#### Casi di studio (09-CaseStudy/) - Attenzione allo sviluppo dell'ecosistema
- **README.md**: Ampliata notevolmente con un caso di studio completo su GitHub MCP Registry
  - **Caso di studio su GitHub MCP Registry**: Nuovo caso di studio completo sul lancio di GitHub MCP Registry nel settembre 2025
    - **Analisi del problema**: Analisi dettagliata delle difficoltà legate alla frammentazione nell'individuazione e nella distribuzione dei server MCP
    - **Architettura della soluzione**: Approccio di registro centralizzato di GitHub con installazione in VS Code con un solo clic
    - **Impatto aziendale**: Miglioramenti misurabili nell'inserimento degli sviluppatori e nella produttività
    - **Valore strategico**: Attenzione alla distribuzione modulare degli agenti e all'interoperabilità tra strumenti
    - **Sviluppo dell'ecosistema**: Posizionamento come piattaforma fondamentale per l'integrazione agentica
  - **Struttura dei casi di studio migliorata**: Aggiornati tutti e sette i casi di studio con formattazione coerente e descrizioni complete
    - Agenti di viaggio Azure AI: attenzione all'orchestrazione multi-agente
    - Integrazione con Azure DevOps: attenzione all'automazione dei flussi di lavoro
    - Recupero della documentazione in tempo reale: implementazione di un client console Python
    - Generatore interattivo di piani di studio: app Web conversazionale Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Conclusione completa**: Sezione conclusiva riscritta, che mette in evidenza sette casi di studio in diverse dimensioni di implementazione di MCP
    - Integrazione aziendale, orchestrazione multi-agente, produttività degli sviluppatori
    - Sviluppo dell’ecosistema, categorizzazione delle applicazioni educative
    - Approfondimenti sui modelli architetturali, sulle strategie di implementazione e sulle best practice
    - Enfasi su MCP come protocollo maturo e pronto per la produzione

#### Aggiornamenti della guida allo studio (study_guide.md)
- **Mappa visiva del programma didattico**: Mappa mentale aggiornata per includere GitHub MCP Registry nella sezione Casi di studio
- **Descrizione dei casi di studio**: Descrizioni generiche ampliate con analisi dettagliate di sette casi di studio completi
- **Struttura del repository**: Sezione 10 aggiornata per riflettere la copertura completa dei casi di studio, con dettagli specifici sull’implementazione
- **Integrazione del changelog**: Aggiunta una voce del 26 settembre 2025 per documentare l’aggiunta di GitHub MCP Registry e i miglioramenti ai casi di studio
- **Aggiornamenti della data**: Data nel piè di pagina aggiornata per riflettere la revisione più recente (26 settembre 2025)

### Miglioramenti della qualità della documentazione
- **Miglioramento della coerenza**: Formato e struttura dei casi di studio standardizzati in tutti e sette gli esempi
- **Copertura completa**: I casi di studio spaziano ora dagli scenari aziendali alla produttività degli sviluppatori e allo sviluppo dell’ecosistema
- **Posizionamento strategico**: Maggiore attenzione a MCP come piattaforma fondamentale per la distribuzione di sistemi agentici
- **Integrazione delle risorse**: Risorse aggiuntive aggiornate per includere il collegamento a GitHub MCP Registry

## 15 settembre 2025

### Ampliamento degli argomenti avanzati - Trasporti personalizzati e progettazione del contesto

#### Trasporti personalizzati MCP (05-AdvancedTopics/mcp-transport/) - Nuova guida avanzata all’implementazione
- **README.md**: Guida completa all’implementazione di meccanismi di trasporto MCP personalizzati
  - **Trasporto Azure Event Grid**: Implementazione completa di un trasporto serverless basato su eventi
    - C#, TypeScript e Python, con integrazione di Azure Functions
    - Modelli di architettura basata su eventi per soluzioni MCP scalabili
    - Ricevitori webhook e gestione dei messaggi basata su push
  - **Trasporto Azure Event Hubs**: Implementazione di un trasporto streaming ad alta velocità
    - Funzionalità di streaming in tempo reale per scenari a bassa latenza
    - Strategie di partizionamento e gestione dei checkpoint
    - Batching dei messaggi e ottimizzazione delle prestazioni
  - **Modelli di integrazione aziendale**: Esempi architetturali pronti per la produzione
    - Elaborazione MCP distribuita su più istanze di Azure Functions
    - Architetture di trasporto ibride che combinano più tipi di trasporto
    - Strategie di durabilità, affidabilità e gestione degli errori dei messaggi
  - **Sicurezza e monitoraggio**: Integrazione con Azure Key Vault e modelli di osservabilità
    - Autenticazione con identità gestita e accesso con privilegi minimi
    - Telemetria di Application Insights e monitoraggio delle prestazioni
    - Interruttori automatici e modelli di tolleranza agli errori
  - **Framework di test**: Strategie complete di test per trasporti personalizzati
    - Test unitari con oggetti sostitutivi e framework di mocking
    - Test di integrazione con Azure Test Containers
    - Considerazioni sui test di prestazioni e di carico

#### Progettazione del contesto (05-AdvancedTopics/mcp-contextengineering/) - Disciplina emergente dell’IA
- **README.md**: Analisi completa della progettazione del contesto come campo emergente
  - **Principi fondamentali**: Condivisione completa del contesto, consapevolezza delle decisioni operative e gestione della finestra di contesto
  - **Allineamento al protocollo MCP**: In che modo la progettazione di MCP affronta le sfide della progettazione del contesto
    - Limiti della finestra di contesto e strategie di caricamento progressivo
    - Determinazione della pertinenza e recupero dinamico del contesto
    - Gestione del contesto multimodale e considerazioni sulla sicurezza
  - **Approcci di implementazione**: Architetture a thread singolo e multi-agente
    - Tecniche di suddivisione in blocchi e prioritizzazione del contesto
    - Strategie di caricamento progressivo e compressione del contesto
    - Approcci a livelli per il contesto e ottimizzazione del recupero
  - **Framework di misurazione**: Metriche emergenti per valutare l’efficacia del contesto
    - Considerazioni sull’efficienza dell’input, le prestazioni, la qualità e l’esperienza utente
    - Approcci sperimentali all’ottimizzazione del contesto
    - Metodologie di analisi dei guasti e miglioramento

#### Aggiornamenti alla navigazione del programma didattico (README.md)
- **Struttura dei moduli migliorata**: Tabella del programma didattico aggiornata per includere i nuovi argomenti avanzati
  - Aggiunta la progettazione del contesto (5.14) e i trasporti personalizzati (5.15) come voci
  - Formattazione coerente e collegamenti di navigazione in tutti i moduli
  - Descrizioni aggiornate per riflettere l’ambito attuale dei contenuti

### Miglioramenti alla struttura delle directory
- **Standardizzazione dei nomi**: Rinominato "mcp transport" in "mcp-transport" per uniformarlo alle altre cartelle degli argomenti avanzati
- **Organizzazione dei contenuti**: Tutte le cartelle 05-AdvancedTopics seguono ora una convenzione di denominazione coerente (mcp-[topic])

### Miglioramenti della qualità della documentazione
- **Allineamento alle specifiche MCP**: Tutti i nuovi contenuti fanno riferimento alla specifica MCP corrente 2025-06-18
- **Esempi multilingue**: Esempi di codice completi in C#, TypeScript e Python
- **Orientamento aziendale**: Modelli pronti per la produzione e integrazione con il cloud Azure in tutto il contenuto
- **Documentazione visiva**: Diagrammi Mermaid per visualizzare architetture e flussi

## 18 agosto 2025

### Aggiornamento completo della documentazione - Standard MCP 2025-06-18

#### Best practice per la sicurezza di MCP (02-Security/) - Modernizzazione completa
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Riscrittura completa, allineata alla specifica MCP 2025-06-18
  - **Requisiti obbligatori**: Aggiunti requisiti espliciti MUST/e MUST NOT della specifica ufficiale, con chiari indicatori visivi
  - **12 pratiche fondamentali di sicurezza**: Riorganizzato l’elenco di 15 elementi in domini di sicurezza completi
    - Sicurezza dei token e autenticazione con integrazione di provider di identità esterni
    - Gestione delle sessioni e sicurezza del trasporto con requisiti crittografici
    - Protezione dalle minacce specifiche dell’IA con integrazione di Microsoft Prompt Shields
    - Controllo degli accessi e autorizzazioni secondo il principio del privilegio minimo
    - Sicurezza dei contenuti e monitoraggio con integrazione di Azure Content Safety
    - Sicurezza della catena di fornitura con verifica completa dei componenti
    - Sicurezza OAuth e prevenzione del deputy confuso con implementazione di PKCE
    - Risposta agli incidenti e ripristino con funzionalità automatizzate
    - Conformità e governance in linea con le normative
    - Controlli di sicurezza avanzati con architettura zero trust
    - Integrazione con l’ecosistema di sicurezza Microsoft tramite soluzioni complete
    - Evoluzione continua della sicurezza con pratiche adattive
  - **Soluzioni di sicurezza Microsoft**: Indicazioni di integrazione migliorate per Prompt Shields, Azure Content Safety, Entra ID e GitHub Advanced Security
  - **Risorse per l’implementazione**: Collegamenti completi alle risorse suddivisi tra documentazione ufficiale MCP, soluzioni di sicurezza Microsoft, standard di sicurezza e guide all’implementazione

#### Controlli di sicurezza avanzati (02-Security/) - Implementazione aziendale
- **MCP-SECURITY-CONTROLS-2025.md**: Revisione completa con un framework di sicurezza di livello aziendale
  - **9 domini di sicurezza completi**: Esteso da controlli di base a un framework aziendale dettagliato
    - Autenticazione e autorizzazione avanzate con integrazione di Microsoft Entra ID
    - Sicurezza dei token e controlli contro il passthrough convalidati in modo completo
    - Controlli di sicurezza delle sessioni con prevenzione del dirottamento
    - Controlli di sicurezza specifici per l’IA, con prevenzione dell’iniezione di prompt e dell’avvelenamento degli strumenti
    - Prevenzione degli attacchi del deputy confuso con sicurezza dei proxy OAuth
    - Sicurezza dell’esecuzione degli strumenti con sandboxing e isolamento
    - Controlli di sicurezza della catena di fornitura con verifica delle dipendenze
    - Controlli di monitoraggio e rilevamento con integrazione SIEM
    - Risposta agli incidenti e ripristino con funzionalità automatizzate
  - **Esempi di implementazione**: Aggiunti blocchi di configurazione YAML dettagliati ed esempi di codice
  - **Integrazione con le soluzioni Microsoft**: Copertura completa dei servizi di sicurezza Azure, GitHub Advanced Security e gestione delle identità aziendali

#### Sicurezza degli argomenti avanzati (05-AdvancedTopics/mcp-security/) - Implementazione pronta per la produzione
- **README.md**: Riscrittura completa per l’implementazione della sicurezza aziendale
  - **Allineamento alle specifiche correnti**: Aggiornato alla specifica MCP 2025-06-18 con requisiti di sicurezza obbligatori
  - **Autenticazione avanzata**: Integrazione di Microsoft Entra ID con esempi completi per .NET e Java Spring Security
  - **Integrazione della sicurezza IA**: Implementazione di Microsoft Prompt Shields e Azure Content Safety, con esempi Python dettagliati
  - **Mitigazione avanzata delle minacce**: Esempi completi di implementazione per
    - la prevenzione degli attacchi del deputy confuso con PKCE e convalida del consenso dell’utente
    - la prevenzione del passthrough dei token con convalida del pubblico e gestione sicura dei token
    - la prevenzione del dirottamento delle sessioni con associazione crittografica e analisi comportamentale
  - **Integrazione della sicurezza aziendale**: Monitoraggio di Azure Application Insights, pipeline di rilevamento delle minacce e sicurezza della catena di fornitura
  - **Checklist di implementazione**: Distinzione chiara tra controlli di sicurezza obbligatori e consigliati, con i vantaggi dell’ecosistema di sicurezza Microsoft

### Qualità della documentazione e allineamento agli standard
- **Riferimenti alle specifiche**: Tutti i riferimenti aggiornati alla specifica MCP corrente 2025-06-18
- **Ecosistema di sicurezza Microsoft**: Indicazioni di integrazione migliorate in tutta la documentazione sulla sicurezza
- **Implementazione pratica**: Aggiunti esempi di codice dettagliati in .NET, Java e Python con modelli aziendali
- **Organizzazione delle risorse**: Classificazione completa della documentazione ufficiale, degli standard di sicurezza e delle guide all’implementazione
- **Indicatori visivi**: Indicazione chiara dei requisiti obbligatori rispetto alle pratiche consigliate


#### Concetti fondamentali (01-CoreConcepts/) - Modernizzazione completa
- **Aggiornamento della versione del protocollo**: Aggiornato per fare riferimento alla specifica MCP corrente 2025-06-18, con versionamento basato sulla data (formato AAAA-MM-GG)
- **Revisione dell’architettura**: Descrizioni di Host, Client e Server migliorate per riflettere gli attuali modelli architetturali MCP
  - Gli Host sono ora definiti chiaramente come applicazioni IA che coordinano più connessioni client MCP
  - I Client sono descritti come connettori di protocollo che mantengono relazioni uno-a-uno con i server
  - I Server sono stati ampliati con scenari di distribuzione locale e remota
- **Riorganizzazione delle primitive**: Revisione completa delle primitive server e client
  - Primitive del server: Risorse (fonti di dati), Prompt (modelli), Strumenti (funzioni eseguibili) con spiegazioni ed esempi dettagliati
  - Primitive del client: Campionamento (completamenti LLM), Elicitazione (input dell’utente), Registrazione (debug/monitoraggio)
  - Aggiornato con gli attuali modelli di individuazione (`*/list`), recupero (`*/get`)ed esecuzione (`*/call`) dei metodi
- **Architettura del protocollo**: Introdotto un modello architetturale a due livelli
  - Livello dati: base JSON-RPC 2.0 con gestione del ciclo di vita e primitive
  - Livello di trasporto: STDIO (locale) e Streamable HTTP con SSE (remoto) meccanismi di trasporto
- **Framework di sicurezza**: Principi di sicurezza completi, inclusi il consenso esplicito dell’utente, la protezione della privacy dei dati, la sicurezza dell’esecuzione degli strumenti e la sicurezza del livello di trasporto
- **Modelli di comunicazione**: Messaggi di protocollo aggiornati per mostrare i flussi di inizializzazione, individuazione, esecuzione e notifica
- **Esempi di codice**: Esempi multilingue aggiornati (.NET, Java, Python, JavaScript) per riflettere gli attuali modelli degli SDK MCP

#### Sicurezza (02-Security/) - Revisione completa della sicurezza  
- **Allineamento agli standard**: Pieno allineamento ai requisiti di sicurezza della specifica MCP 2025-06-18
- **Evoluzione dell’autenticazione**: Documentata l’evoluzione dai server OAuth personalizzati alla delega a provider di identità esterni (Microsoft Entra ID)
- **Analisi delle minacce specifiche dell’IA**: Copertura migliorata delle moderne superfici di attacco dell’IA
  - Scenari dettagliati di attacchi tramite prompt injection, con esempi reali
  - Meccanismi di avvelenamento degli strumenti e schemi di attacco "rug pull"
  - Attacchi di avvelenamento della finestra di contesto e di confusione del modello
- **Soluzioni di sicurezza IA Microsoft**: Copertura completa dell’ecosistema di sicurezza Microsoft
  - AI Prompt Shields con tecniche avanzate di rilevamento, spotlighting e delimitazione
  - Modelli di integrazione di Azure Content Safety
  - GitHub Advanced Security per la protezione della catena di fornitura
- **Mitigazione avanzata delle minacce**: Controlli di sicurezza dettagliati per
  - il dirottamento delle sessioni, con scenari di attacco specifici per MCP e requisiti crittografici per gli ID di sessione
  - i problemi del deputy confuso negli scenari di proxy MCP, con requisiti espliciti di consenso
  - le vulnerabilità del passthrough dei token, con controlli di convalida obbligatori
- **Sicurezza della catena di fornitura**: Copertura ampliata della catena di fornitura dell’IA, inclusi modelli di base, servizi di embedding, provider di contesto e API di terze parti
- **Sicurezza di base**: Integrazione migliorata con i modelli di sicurezza aziendale, inclusa l’architettura zero trust e l’ecosistema di sicurezza Microsoft
- **Organizzazione delle risorse**: Collegamenti completi alle risorse classificati per tipologia (Documentazione ufficiale, standard, ricerca, soluzioni Microsoft, guide all’implementazione)

### Miglioramenti della qualità della documentazione
- **Obiettivi di apprendimento strutturati**: Obiettivi di apprendimento migliorati con risultati specifici e attuabili 
- **Riferimenti incrociati**: Aggiunti collegamenti tra argomenti correlati di sicurezza e concetti fondamentali
- **Informazioni aggiornate**: Tutti i riferimenti alle date e i collegamenti alle specifiche aggiornati agli standard correnti
- **Indicazioni per l’implementazione**: Aggiunte in entrambe le sezioni linee guida di implementazione specifiche e attuabili

## 16 luglio 2025

### Miglioramenti al README e alla navigazione
- Navigazione del programma didattico nel README.md completamente riprogettata
- Sostituiti i tag `<details>` con un formato basato su tabelle, più accessibile
- Create opzioni di layout alternative nella nuova cartella "alternative_layouts"
- Aggiunti esempi di navigazione basati su schede, tab e fisarmoniche
- Sezione sulla struttura del repository aggiornata per includere tutti i file più recenti
- Sezione "Come usare questo programma didattico" migliorata con raccomandazioni chiare
- Collegamenti alle specifiche MCP aggiornati agli URL corretti
- Aggiunta la sezione Progettazione del contesto (5.14) alla struttura del programma didattico

### Aggiornamenti della guida allo studio
- Guida allo studio completamente rivista per allinearla alla struttura corrente del repository
- Aggiunte nuove sezioni per client e strumenti MCP e per i server MCP più diffusi
- Mappa visiva del programma didattico aggiornata per rappresentare accuratamente tutti gli argomenti
- Descrizioni degli argomenti avanzati migliorate per includere tutte le aree specialistiche
- Sezione Casi di studio aggiornata per riflettere gli esempi effettivi
- Aggiunto questo changelog completo

### Contributi della community (06-CommunityContributions/)
- Aggiunte informazioni dettagliate sui server MCP per la generazione di immagini
- Aggiunta una sezione completa sull’uso di Claude in VSCode
- Aggiunte istruzioni per configurare e usare il client terminale Cline
- Sezione sui client MCP aggiornata per includere tutte le opzioni client più diffuse
- Esempi di contributo migliorati con campioni di codice più accurati

### Argomenti avanzati (05-AdvancedTopics/)
- Cartelle degli argomenti specialistici organizzate con convenzioni di denominazione coerenti
- Aggiunti materiali ed esempi sulla progettazione del contesto
- Aggiunta documentazione sull’integrazione degli agenti Foundry
- Documentazione sull’integrazione di sicurezza di Entra ID migliorata

## 11 giugno 2025

### Creazione iniziale
- Rilasciata la prima versione del programma didattico MCP for Beginners
- Creata la struttura di base per tutte le 10 sezioni principali
- Implementata la mappa visiva del programma didattico per la navigazione
- Aggiunti i primi progetti di esempio in diversi linguaggi di programmazione

### Per iniziare (03-GettingStarted/)
- Creati i primi esempi di implementazione di server
- Aggiunte indicazioni per lo sviluppo di client
- Incluse istruzioni per l’integrazione di client LLM
- Aggiunta la documentazione sull’integrazione con VS Code
- Implementati gli eventi inviati dal server (SSE) esempi di server

### Concetti fondamentali (01-CoreConcepts/)
- Aggiunta una spiegazione dettagliata dell’architettura client-server
- Creata la documentazione sui componenti chiave del protocollo
- Documentati i modelli di messaggistica in MCP

## 23 maggio 2025

### Struttura del repository
- Inizializzato il repository con una struttura di cartelle di base
- Creati file README per ciascuna sezione principale
- Configurata l’infrastruttura per le traduzioni
- Aggiunti file immagine e diagrammi

### Documentazione
- Creato il file README.md iniziale con una panoramica del programma didattico
- Aggiunti CODE_OF_CONDUCT.md e SECURITY.md
- Configurato SUPPORT.md con indicazioni su come ottenere assistenza
- Creata una struttura preliminare per la guida allo studio

## 15 aprile 2025

### Pianificazione e struttura
- Pianificazione iniziale del programma didattico MCP for Beginners
- Definiti gli obiettivi di apprendimento e il pubblico di riferimento
- Definita la struttura del programma didattico in 10 sezioni
- Sviluppata una struttura concettuale per esempi e casi di studio
- Creati i primi esempi prototipo per i concetti chiave

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->