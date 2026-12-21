# Inventario della migrazione MCP 2026-07-28

Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Data dell’inventario:** 2026-12-04.
**Baseline:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Stato:** inventario con migrazione di livello 1, rimozione di livello 2 e risultati degli esempi di livello 3;
non è un certificato di completamento dell’intero repository.
I risultati del livello 1 (della migrazione) sono registrati in
[Risultati del livello 1](#layer-1-outcomes-migration-pr). Le eliminazioni effettive sono registrate
nel [registro delle rimozioni](#removal-ledger) e
[i risultati del livello 2](#layer-2-outcomes-removal-pr). I nuovi esempi eseguibili e
le lacune rimanenti sono registrati nei [risultati del livello 3](#layer-3-outcomes-feature-pr).

## Ambito e metodo

Prima di modificare qualsiasi file del repository, sono stati enumerati tutti i 13.887 percorsi tracciati.
I file di testo, comprese tutte le traduzioni tracciate, sono stati cercati per individuare gli schemi richiesti relativi a
versione, ciclo di vita, Roots, Sampling, Logging, trasporto, Tasks e progressi.
I manifest delle dipendenze sono stati inventariati separatamente dai risultati delle ricerche per parola chiave.
L’inventario ha rilevato 77 manifest, 160 README di esempio in inglese o/voci di moduli di esempio
in Markdown, 156 file in inglese che corrispondono a termini del protocollo vecchi o nuovi e
2.896 file tradotti corrispondenti in 55 directory di lingue.
Si tratta di conteggi di file, non di conteggi di esempi non funzionanti.

Le ricerche includevano `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, archivi di sessione,
instradamento persistente, `roots/list`, `list_roots`, `listRoots`, callback Roots/di modifica
e notifiche, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, sottoscrizioni alle risorse, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`e progressi dal client al server.
L’insieme delle estensioni includeva anche notebook, script, manifest e file di lock.

La maggior parte degli esempi è già stata trasferita con modifiche precedenti. La presenza di una parola corrispondente non
dimostra un comportamento legacy sul protocollo. Ad esempio, i test negativi verificano che un’intestazione rimossa sia assente; la lezione Apps ha uno strumento ordinario chiamato
; e Java `ping`usa
per un generatore di chiavi. Nessuno di questi è un keep-alive del protocollo. `initialize` per un generatore di chiavi. Nessuno di questi è un keep-alive del protocollo.

## Fonti autorevoli e differenze rispetto alla richiesta

Da consultare prima di classificare gli esempi:

- [Changelog finale](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Registro delle funzionalità deprecate](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Articolo del blog sulla release candidate](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Deprecazioni dell’SDK Python](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Lezione di migrazione esistente](../01-CoreConcepts/mcp-2026-07-28.md)
- [Regole definitive per le versioni](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Regole MRTR definitive](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Estensione Tasks](https://modelcontextprotocol.io/extensions/tasks)

| Gruppo di funzionalità richiesto | Stato verificato e conseguenze sull’implementazione |
| --- | --- |
| Handshake, intestazione della sessione del protocollo, keep-alive del protocollo | Rimossi dal core moderno; mantenere i test negativi e la documentazione di compatibilità intenzionale, non l’uso attivo raccomandato. |
| Funzionalità Roots, Sampling, Logging | Deprecate, non rimosse; la prima rimozione ammissibile è una revisione a partire dal 2027-07-28. Non introdurle nei nuovi esempi. |
| Sostituzione di Sampling | Il registro normativo raccomanda le API dirette dei provider. MRTR modifica la modalità di recapito del payload Sampling ancora deprecato; non rende Sampling una funzionalità attiva e non deprecata. Preferire gli esempi esistenti con provider diretti. |
| Elicitation | Usare MRTR. I `inputRequests` valori finali contengono `method` e `params`; non copiare la forma obsoleta del blog RC `type`/`schema` . |
| Sostituzione di Roots | Usare argomenti espliciti degli strumenti, URI delle risorse o configurazione del server. Una richiesta Roots incorporata è supporto di compatibilità, non il nuovo design preferito. |
| Metadati della richiesta | La versione del protocollo e le capacità del client sono obbligatorie; l’identità del client è SHOULD, non MUST. Inviare l’identità in questi esempi. Non è autenticazione. |
| Individuazione e instradamento HTTP | Implementare l’individuazione; rispecchiare il metodo e la versione del protocollo nelle intestazioni HTTP. `Mcp-Name` si applica alle operazioni denominate, non indiscriminatamente a ogni RPC. |
| Risultati e suggerimenti per la cache | I normali risultati del core usano `complete`; MRTR usa `input_required`. I risultati di individuazione completata e memorizzabili nella cache/list/e read richiedono `ttlMs` e `cacheScope`; non tutti i risultati sono memorizzabili nella cache. |
| Tasks | L’estensione introduce `resultType: "task"`. Mantenerlo invece di forzare ogni risposta a `complete`get/update/cancel; le operazioni di risultato list rimosse/non sono sostituti. |
| Notifiche e streaming | Usare sottoscrizioni alle risposte POST con adesione esplicita per le modifiche. L’avanzamento va dal server al client ed è associato alla richiesta. Nessuna GET autonoma o ripresa della riproduzione degli eventi/. |
| Log | Preferire il logging del linguaggio su stderr e OpenTelemetry. Il logging del protocollo per richiesta resta un comportamento di compatibilità deprecato, non un nuovo esempio di osservabilità. |
| Autorizzazione e schemi | Convalidare un issuer presente prima di riscattare il codice; associare le credenziali all’issuer; preferire CIMD/alla preregistrazione tramite DCR. Usare il supporto effettivo a JSON Schema 2020-12, compresi i riferimenti locali e la convalida con limiti. |
| Verifica letterale delle corrispondenze zero | Incompatibile con le traduzioni mantenute, il rapporto storico di migrazione richiesto/e i richiami, i test negativi e i payload di compatibilità incorporati validi. Riportare le corrispondenze grezze e classificare ogni eccezione; non eliminare test utili né riscrivere la cronologia per ottenere artificialmente zero corrispondenze. |

L’affermazione del registro delle funzionalità deprecate secondo cui non è stata rimossa alcuna funzionalità *secondo
la politica del ciclo di vita* non annulla le rimozioni incompatibili presenti nel changelog.
Fa fede la specifica finale, non il blog storico sulla release candidate.

## Supporto degli SDK

Sono state verificate le note di rilascio, anziché dedurre il supporto del protocollo da una versione
principale. Il livello minimo di supporto e la destinazione/bloccata e testata del repository sono distinti.
Mantenere le destinazioni attuali richieste da [AGENTS.md](../AGENTS.md), anziché
retrocedere gli esempi già migrati a una prima release con supporto.
Nessun esempio è LEGACY solo perché manca un compilatore locale o un mirror dei pacchetti.

| SDK | Primo supporto stabile dimostrato dalle note di rilascio | Destinazione esistente del repository | Avvertenze |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Usare `MCPServer` e la versione moderna `Client`; esaminare il traffico effettivo di individuazione. |
| TypeScript/SDK modulare JavaScript | [core 2.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) e i pacchetti modulari corrispondenti | 2.4.0; adattatore Node 2.1.2 | Il vecchio adattatore monolitico/legacy non è la destinazione. Gli adattatori dei pacchetti hanno versioni indipendenti. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Verificare l’individuazione/e la negoziazione per richiesta, non solo i riferimenti ai pacchetti. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Usare `io.modelcontextprotocol.modern`. Le note di rilascio dichiarano esplicitamente che le estensioni moderne del client non sono ancora supportate. |
| Spring AI | [Release verificata con supporto: 2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | È presente un valore esplicito `MODERN` nelle configurazioni del server. La prima release con supporto non è stata determinata in modo indipendente. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` da solo seleziona ancora il ciclo di vita legacy; usare il ciclo di vita esplicito di individuazione. |
| Inspector | [2.17.0, versione stabile attuale](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | La release include correzioni di sicurezza. Non sostituirla con il valore predefinito di un mirror più vecchio. |

## Inventario e decisioni sugli esempi

I percorsi con parentesi graffe enumerano cartelle sorelle, non altri progetti non esaminati.
`ok` significa che nell’inventario statico non è stato individuato alcun uso vietato attivo; l’esecuzione
resta **NON VERIFICATA** fino alla registrazione qui sotto. Una versione dell’SDK con supporto non è un’
affermazione che ogni estensione facoltativa sia implementata. I manifest di test condivisi ereditano
l’SDK del relativo esempio; gli esempi che usano solo SDK cloud non sono SDK di server MCP.

| file/cartella | lezione | linguaggio/SDK | funzionalità usate | stato (rimosse/deprecate/ok) | l’SDK supporta 2026-07-28? (Sì/No + versione) | decisione (MIGRARE / RIMUOVERE / LEGACY / MANTENERE) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Sicurezza | SDK modulare TypeScript | HTTP moderno, CIMD, verifiche dell’issuer, compatibilità DCR esplicita | ok | Sì, 2.4.0 | MANTENERE |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Primo server | C#, Spring AI, Python, Rust, TypeScript | Individuazione, strumenti, stdio/HTTP, metadati | ok | Sì, 2.4.0 / 2.1.0 con Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | MANTENERE |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Client | C#, Java, Python, Rust, TypeScript | Individuazione moderna e chiamate alla calcolatrice | ok | Sì, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | MANTENERE |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Elenco dei client | C#, Java, Python, TypeScript | Esempi moderni di client coperti dalle suite | ok | Sì, la suite proprietaria fissa la versione | MANTENERE |
| `03-GettingStarted/02-client/client_example_rust.rs` | Elenco di client orfano | Rust | Legacy `serve()` e percorso inesistente dell’esempio di calcolatrice sorello | rimosso | Sì, rmcp 3.12.1 supporta la sostituzione | RIMUOVERE: completato nel livello 2; duplicato della soluzione Rust eseguibile |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Client del modello | C#, Java, Python, Rust, TypeScript | Integrazione diretta del provider e instradamento degli strumenti | ok | Sì, i manifest proprietari usano le destinazioni attuali | MANTENERE |
| `03-GettingStarted/04-vscode/solution` | VS Code | Configurazione dell’host | Avvio della calcolatrice locale | ok | Sì, server moderni referenziati; supporto dell’host separato | MANTENERE |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Trasporto locale moderno | ok | Sì, 2.4.0 / 2.3.0 | MANTENERE |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Server modulare attuale, ma descrizione del pacchetto obsoleta | ok | Sì, 2.4.0 | MIGRARE: correggere l’etichetta della specifica e verificare l’eseguibile. **Completato nel livello 1:** `package.json` la descrizione ora indica 2026-07-28; build, protocollo stdio grezzo e Inspector 2.17.0 verificati (vedere i risultati) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | HTTP in streaming | C#, Python | Progressi associati alla richiesta e chiamate stateless | ok | Sì, 2.4.0 / 2.3.0 | MANTENERE |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | HTTP in streaming | Java/Spring AI | Client moderno, server MODERN, progressi | ok | Sì, 2.2.0 / Spring AI 2.1.0 | MANTENERE |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | HTTP in streaming | Rust | Individuazione esplicita, HTTP stateless | ok | Sì, 3.12.1 | MANTENERE |
| `03-GettingStarted/07-aitk/solution` | Assegnazione del toolkit | Elenco Python | Strumento radice quadrata della calcolatrice | ok | Sì, soluzione Python 2.3.0 referenziata | MANTENERE |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Server avanzato | Python/TypeScript | Schemi e gestori di strumenti di basso livello | ok | Sì, 2.3.0 / 2.4.0 | MANTENERE |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Autenticazione bearer locale | Python/TypeScript | Endpoint moderno protetto | ok | Sì, 2.3.0 / 2.4.0 | MANTENERE |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | Laboratorio JWT | Librerie JWT, nessun SDK MCP | Esercizi di verifica dei token | ok | Sì, tramite gli esempi di autenticazione moderna associati; nessuna dipendenza MCP autonoma | MANTENERE |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Autenticazione con ambito | Python/TypeScript | Token di accesso JWT e strumenti moderni | ok | Sì, 2.3.0 / 2.4.0 | MANTENERE |
| `03-GettingStarted/14-sampling/code/python` | Richieste al modello gestite dal client | Python | MRTR che incorpora Sampling deprecato, callback del provider, confronto con LLM diretto | deprecato | Sì, 2.3.0; non è un’eccezione dovuta a un SDK non supportato | RIMUOVERE: completato nel livello 2; sostituzioni collegate con provider diretti ed elicitation |
| `03-GettingStarted/14-sampling/solution/python` | Assegnazione per la descrizione del prodotto | Python | Stesso payload Sampling deprecato tramite MRTR | deprecato | SÌ, 2.3.0 | RIMUOVI: già fatto nel livello 2; i punti didattici utili sono mantenuti nella nota sostitutiva |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | Risorse UI, host isolato in sandbox, chiamate agli strumenti dell'app | ok | SÌ, core 2.4.0; ext-apps 2.0.4 | MANTIENI; distinguere il nome dello strumento dell'app dalla RPC core rimossa |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Avvio delle app | wrapper npm | Avvia progetto figlio | ok | SÌ tramite manifest figlio | MANTIENI |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/SDK del provider | Individuazione di Toolbox tramite servizio esterno | ok | SÌ, MCP 2.3.0; servizio attivo non verificato | MANTIENI |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Calcolatrici | Tutte e sei le lingue principali | Strumenti, individuazione, trasporti moderni | ok | SÌ, versioni bloccate della destinazione attuale | MANTIENI |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Controlli condivisi | C#, Node, Python | Comportamento moderno positivo e asserzioni negative sui metodi rimossi | ok | SÌ, versioni bloccate dagli esempi proprietari | MIGRA solo i test associati agli esempi/rimossi; mantieni le asserzioni negative |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Distribuzione pratica | C#/Aspire | HTTP moderno e impostazioni predefinite dei servizi | ok | SÌ, MCP 2.4.0; i progetti infrastrutturali non hanno dipendenze MCP | MANTIENI |
| `04-PracticalImplementation/samples/java/containerapp` | Sicurezza dei contenuti | Java/LangChain4j | Chiamate moderne agli strumenti e provider esterno di sicurezza | ok | SÌ, client moderno configurato; il provider richiede credenziali | MANTIENI |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Server pratici | JavaScript, TypeScript, Python | Strumenti moderni/risorse/prompt | ok | SÌ, 2.4.0 / 2.3.0 | MANTIENI |
| `04-PracticalImplementation/pagination` | Paginazione | Python | Elencazione limitata e cursori | ok | SÌ, suite Python condivisa 2.3.0 | MANTIENI |
| `05-AdvancedTopics/samples` e requirements radice | Suite avanzata condivisa | Python | Handle espliciti, elicitation MRTR, avanzamento, provider diretto, trasporto in coda | ok | SÌ, 2.3.0 | MANTIENI; estendi separatamente la copertura linguistica |
| `05-AdvancedTopics/mcp-root-contexts` | Contesto esplicito | Suite Python condivisa | Argomenti espliciti/risorse e handle autorizzati, non la funzionalità Roots | ok | SÌ, 2.3.0 | MANTIENI: è già una valida sostituzione |
| `05-AdvancedTopics/mcp-sampling` | Generazione tramite provider diretto | Suite Python condivisa | API Responses del provider, non Sampling del protocollo | ok | SÌ, 2.3.0 | MANTIENI: sostituzione raccomandata dal registry |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | Server protetto MODERNO | ok | SÌ, 2.2.0 / 2.1.0 | MANTIENI |
| `05-AdvancedTopics/web-search-mcp` | Ricerca sul web | Suite Python condivisa | Strumenti di ricerca e chiamate dirette al provider | ok | SÌ, 2.3.0 | MANTIENI |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Integrazione con agenti | Python/notebook | Bridge MCP locale e confine cloud | ok | SÌ, versione bloccata condivisa 2.3.0; servizio attivo non verificato | MANTIENI |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Agente ospitato | Provider/SDK per agenti | Approvazione della toolbox esterna e ricerca degli strumenti | ok | Nessun SDK server MCP diretto; protocollo esterno non verificato | MANTIENI, conservando esplicitamente le note sulle versioni del servizio |
| `06-CommunityContributions/samples/python` | Contributo CSV | Python | Strumenti moderni e input CSV con limiti | ok | SÌ, 2.3.0 | MANTIENI |
| `07-LessonsfromEarlyAdoption/samples/python` | Scenari di adozione iniziale | Python | Strumenti moderni e test isolati dal provider | ok | SÌ, 2.3.0 | MANTIENI |
| `08-BestPractices/samples/python` | Procedure consigliate | Python | Convalida degli strumenti, comportamento con limiti, metadati moderni | ok | SÌ, 2.3.0 | MANTIENI |
| `08-BestPractices/reliability-sidecars/python` | Sidecar per l'affidabilità | Python, nessuna dipendenza MCP | Tentativi applicativi e idempotenza | ok | Nessun SDK di rete; utilizzabile insieme ai server moderni | MANTIENI |
| `09-CaseStudy/docs-mcp/solution/python` | Recupero della documentazione | Python | Strumenti moderni per la documentazione e piani di studio | ok | SÌ, 2.3.0 | MANTIENI |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Documentazione dell'editor | Configurazione dell'host | Server esterno in VS Code | ok | Host esterno/comportamento del server non verificato | MANTIENI |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` e pyproject radice | Laboratori sui flussi di lavoro | Python | Browser/meteo/Strumenti GitHub, individuazione, approvazioni esplicite | ok | SÌ, 2.3.0 | MANTIENI |
| `11-MCPServerHandsOnLabs/solution` e requirements-test | Database/Laboratori RAG | Python | Strumenti moderni, MRTR, chiamata deprecata di logging del protocollo | deprecato | SÌ, 2.3.0 | MIGRA l'emissione dei log su stderr e aggiorna i controlli dipendenti/documentazione. **Completato nel livello 1:** `sales_summary` log su stderr tramite `logging`; test di rete, cinque README dei laboratori e `VALIDATION.md` aggiornati (vedi risultati) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Testo didattico in inglese | Programma didattico | Documentazione e frammenti inline | Spiegazioni attuali e riferimenti storici alla/deprecazione | ok | Applica ai frammenti la tabella degli SDK di riferimento | MIGRA le raccomandazioni residue/solo navigazione; conserva gli avvisi accurati |
| `01-CoreConcepts/mcp-2026-07-28.md` | Cosa è cambiato | Confronto storico | Esempi wire precedenti/e successivi intenzionali | ok | Non è un esempio legacy eseguibile | MANTIENI; non eliminare mai |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Documentazione storica | Documentazione | Revisioni precedenti e limitazioni registrate | ok | Esempi non eseguibili | MANTIENI la cronologia; aggiungi i risultati attuali |
| `translations/**`, `translated_images/**` | Programma didattico generato | Copie generate | Riferimenti a protocolli meno recenti, comprese lezioni in inglese già rimosse | deprecato/riferimenti rimossi | Non dedurre il supporto degli SDK dal testo tradotto | MANTIENI invariato; rigenera dalle fonti inglesi interessate |

In questo inventario iniziale non ci sono esempi LEGACY confermati con SDK non supportati.
Non aggiungere un falso avviso legacy a un SDK compatibile con le versioni moderne perché l'esecuzione
non riesce su questa macchina. Le funzionalità mancanti vanno indicate nella tabella delle lacune.

## Registro delle rimozioni

Il livello 2 elimina i seguenti file dalla base del livello 1. I percorsi riportati sono
annotazioni storiche, non collegamenti a file che non esistono più. La lezione protetta
sulle novità e le traduzioni generate restano invariate.

| Area effettivamente rimossa o mantenuta | Motivo | Sostituzione |
| --- | --- | --- |
| ELIMINA `03-GettingStarted/02-client/client_example_rust.rs` | Ciclo di vita legacy; duplicato del client Rust moderno eseguibile e privo di un manifest autonomo/per i test; fa riferimento a un server fratello inesistente | [Soluzione Rust moderna](../03-GettingStarted/02-client/solution/rust/README.md); la lezione sul client mantiene quel collegamento e aggiunge una nota sostitutiva |
| ELIMINA `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | Il trasporto MRTR è moderno, ma Sampling resta deprecato; il confronto con il provider diretto duplica gli insegnamenti esistenti sulla generazione | [Client di modelli tramite provider diretto](../03-GettingStarted/03-llm-client/README.md), [generazione diretta](../05-AdvancedTopics/mcp-sampling/README.md), e [elicitation MRTR](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| ELIMINA `03-GettingStarted/14-sampling/solution/README.md` e `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | L'assegnazione sul prodotto ripropone la stessa funzionalità deprecata e dipende dall'helper del provider eliminato | [Nota sostitutiva della lezione](../03-GettingStarted/14-sampling/README.md); nessuna assegnazione duplicata né collegamento a futuri esempi non funzionante |
| RIMUOVI sezioni e frammenti tutorial da `03-GettingStarted/14-sampling/README.md` | Il vecchio testo presentava erroneamente MRTR come un modo per rendere Sampling attuale | Breve nota sostitutiva nel percorso esistente, con riferimenti al provider diretto/all'elicitation attuale e alla deprecazione normativa/e ai collegamenti al changelog |
| ELIMINA `03-GettingStarted/tests/python/test_sampling.py`; sostituisci solo i controlli di protezione indipendenti dalle funzionalità | Catalogo specifico dell'esempio/i controlli del provider non hanno più un esempio di riferimento; eliminare le verifiche di protezione della continuazione non correlate ridurrebbe la copertura | [Fixture di elicitation usata solo nei test](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [Regressioni MRTR](../../../03-GettingStarted/tests/python/test_mrtr.py), e test esistenti del [provider diretto](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` mantiene il vincolo sul soggetto autenticato |
| Lezioni autonome su Roots/Nomi delle cartelle delle lezioni su Sampling nel Modulo 05 | Non da rimuovere: i contenuti insegnano già l'uso di contesti espliciti/API dirette | Mantieni le sostituzioni attuali e chiarisci le note sulla deprecazione |
| Strumento dell'app denominato `ping` | Non è una RPC core rimossa; i nomi ordinari `tools/call` sono definiti dall'applicazione | Mantieni le funzionalità Apps; chiarisci o rinomina solo se necessario per evitare confusione |

Sono stati rimossi 15 file in totale: l'elenco Rust, 13 file di codice della lezione 14 e/file di documentazione
del test Sampling. Il percorso della lezione resta una breve nota.
Nessuna versione SDK modificata; la rimozione di due manifest obsoleti non costituisce un aggiornamento di versione.

Le correzioni alla navigazione in ingresso riguardano la radice `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, le lezioni sul client e sul server avanzato, Apps
la navigazione, la documentazione dei test Python condivisi e la voce `changelog.md`
attuale. I riferimenti ai percorsi di audit del changelog/restano nella cronologia, non come collegamenti attivi
o istruzioni. `.github/samples.json` non registra più nessuno dei due
esempi eliminati; i controlli degli snippet nella documentazione non si aspettano più blocchi Python
nella nota sostitutiva e le regressioni di selezione CI rifiutano le radici ritirate.

L'integrità della continuazione, la scadenza delle richieste/il vincolo sul chiamante e la ripetizione identica
restano coperti tramite l'elicitation dell'SDK reale. La fixture di test non è un
nuovo esempio lacunoso, un sistema di approvazione di produzione o una sostituzione per il livello 3.

## Mappa del programma didattico

Le lingue si riferiscono al codice sorgente eseguibile o agli snippet dimostrativi, non alle traduzioni.
Il Modulo 03 supporta normalmente Python, TypeScript, C#, Java e Rust; la calcolatrice JavaScript
è anch'essa un esempio di primo piano. Il Modulo 05 è composto perlopiù da Python, oltre a Java
per OAuth e Python/C# per gli agenti ospitati. Le omissioni linguistiche qui sotto non indicano problemi degli SDK.

| Modulo/lezione | Concetti | Lingue o formato |
| --- | --- | --- |
| 00 Introduzione; glossario | Host, client, server, terminologia | Concettuale |
| 01 Concetti fondamentali; cosa è cambiato | Strumenti/risorse/prompt, metadati, individuazione, differenze storiche | Python, JavaScript, C#, snippet Java; diagrammi di migrazione |
| 02 Sicurezza; controlli di sicurezza; procedure consigliate e pagine di consultazione rapida | Confini di autorizzazione, prompt injection, fiducia, ambiti | Concetti, esempio CIMD TypeScript |
| 02 Azure Content Safety e guida all'implementazione | Confine di sicurezza del provider | Concetti collegati a esempi pratici |
| 03.01 Primo server | Strumenti e trasporti | Python, TypeScript, C#, Java, Rust |
| 03.02 Client | Individuazione, elenco degli strumenti/invocazione | Python, TypeScript, C#, Java, Rust |
| 03.03 Client LLM | Integrazione diretta del provider gestita dal client | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Configurazione dell'host | JSON e collegamenti a server eseguibili |
| 03.05 Stdio | Trasporto di processi locali, gestione di stderr | Python, TypeScript, C# |
| 03.06 HTTP in streaming | HTTP senza stato, avanzamento con ambito della richiesta | Python, C#, Java, Rust |
| 03.07 Toolkit | Host/esperimenti con i modelli | Assegnazione Python e indicazioni per l'host |
| 03.08 Test | Asserzioni di rete e mock del provider | Suite condivise Python, Node, C#, Java, Rust |
| 03.09 Distribuzione | Distribuzione senza stato e autorizzazione | Concettuale |
| 03.10 Avanzato | Strumenti di basso livello e convalida | Python, TypeScript |
| 03.11 Autenticazione semplice | Bearer/token di accesso JWT, ambiti | Python, TypeScript |
| 03.12 Host | Configurazione specifica dell'host | JSON e indicazioni |
| 03.13 Inspector | Individuazione, esecuzione e debug degli strumenti | Comandi di Inspector |
| 03.14 Nota sostitutiva di Sampling | Riferimenti al provider diretto e all'elicitation; tutorial deprecato rimosso nel livello 2 | Solo riferimento; nessuna demo Sampling eseguibile |
| 03.15 Apps | Risorsa UI, strumenti, host isolato in sandbox | Solo TypeScript |
| 03.16 Foundry Toolbox | Strumenti di toolbox esterna | Python; cloud necessario |
| 03.17 Core senza stato | Individuazione, metadati, handle espliciti, listener round-robin, suggerimenti di cache privata | Python, TypeScript, C# |
| 03.18 Input multi-round-trip | Elicitation, decisioni dell'utente, stato protetto, ID dei tentativi, limiti di ripetizione | Python, TypeScript, C# |
| 03 Calcolatrici | Implementazioni degli strumenti, errori, controlli moderni di rete | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Implementazione pratica; paginazione | Strumenti/risorse/prompt, sicurezza dei contenuti, distribuzione, paginazione | Python, TypeScript, JavaScript, C#, Java; paginazione in Python |
| 05.01 Integrazione | Confini del provider | Python condiviso |
| 05.02 Multimodale | Immagine tipizzata/audio/contenuto testuale | Python condiviso |
| 05.03 OAuth | MCP moderno protetto da OAuth | Java/Spring AI |
| 05.04 Contesto esplicito | Argomenti consentiti, URI delle risorse, handle con scadenza | Python condiviso |
| 05.05 Instradamento | Instradamento applicativo; indicazioni sulle intestazioni | Python condiviso; nessun gateway di intestazioni eseguibile |
| 05.06 Generazione diretta | API diretta del provider, budget, gestione degli errori | Python condiviso |
| 05.07 Scalabilità | Repliche e stato dell’applicazione | Concettuale; nessun esempio eseguibile di round-robin |
| 05.08 Sicurezza | Autorizzazione per operazione | Collegamenti e indicazioni per Python |
| 05.09 Ricerca sul Web | Strumenti basati su provider | Python |
| 05.10 Streaming in tempo reale | Avanzamento limitato/annullamento | Python condiviso; nessun esempio eseguibile di sottoscrizione |
| 05.11 Ricerca in tempo reale | Query sensibili al contesto | Python condiviso |
| 05.12 Entra | Identità e autorizzazione | Indicazioni; confine cloud |
| 05.13 Integrazione con agenti Foundry | Bridge MCP e isolamento dei provider | Python/notebook |
| 05.14 Ingegneria del contesto | Budget di contesto e recupero | Python condiviso |
| 05.15 Trasporto personalizzato | Coda in-process che trasporta messaggi MCP effettivi | Python |
| 05.16 Funzionalità del protocollo | Individuazione, elicitation MRTR, avanzamento, suggerimenti per la cache | Python condiviso |
| 05.17 Agenti avversari | Strumenti condivisi, ruoli di ragionamento contrapposti | Python condiviso |
| 05.18 Agente ospitato | Individuazione della toolbox, approvazioni, ricerca degli strumenti | Python, C#; cloud necessario |
| 06 Community | Progettazione dei contributi e strumenti CSV con ambito limitato | Python |
| 07 Adozione iniziale; server Microsoft | Compromessi degli scenari e confini del/servizio host | Scenari Python e indicazioni concettuali |
| 08 Best practice; sidecar per l’affidabilità | Convalida, tentativi, idempotenza, annullamento | Python |
| 09 Indice dei casi di studio | Pattern di produzione e avvertenze | Concettuale |
| 09 Azure DevOps/YouTube | Automazione esterna e approvazione delle scritture | Concettuale/esterno |
| 09 API Management | Gateway da API a strumento | Esterno/indicazioni cloud |
| 09 Docs MCP, scenari 1-3 | Recupero, piani di studio, integrazione con l’editor | Python e configurazione dell’host |
| 09 Publora | Pubblicazione remota e autorizzazione | Indicazioni per servizi esterni |
| 09 Agenti di viaggio | Orchestrazione degli agenti | Indicazioni per esempi esterni |
| 10 Laboratorio 1 | Modelli e host | Configurazione del toolkit |
| 10 Laboratorio 2 | Strumenti del browser e client del modello | Python |
| 10 Laboratorio 3 | Server meteo e Inspector | Python |
| 10 Laboratorio 4 | GitHub autorizzato/Automazione di VS Code | Python |
| 11.00 Introduzione | Integrazione con database | Soluzione retail condivisa in Python |
| 11.01 Architettura | Repository/confini dei provider | Soluzione retail condivisa in Python |
| 11.02 Sicurezza | Autorizzazione dei negozi e multi-tenancy | Soluzione retail condivisa in Python |
| 11.03 Configurazione | Dipendenze e servizi locali | Python, SQL, container |
| 11.04 Database | Schema, sicurezza delle righe, vettori | SQL |
| 11.05 Server MCP | Ciclo di vita moderno e MRTR | Python |
| 11.06 Strumenti | Query retail con ambito limitato | Python |
| 11.07 Ricerca semantica | Confine degli embedding e recupero | Python, PostgreSQL/pgvector |
| 11.08 Test | Integrazione di protocollo e database | Python |
| 11.09 VS Code | Configurazione dell’host locale | JSON |
| 11.10 Distribuzione | Confine remoto protetto | Indicazioni; l’esempio locale usa stdio |
| 11.11 Monitoraggio | Log e metriche dell’applicazione | Python; il logging del protocollo richiede la migrazione |
| 11.12 Best practice | Autorizzazione, gestione degli errori, operazioni | Soluzione condivisa in Python |
| 12 Strumenti; 12.01 App Copilot | Configurazione dell’host e approvazione degli strumenti | Configurazione e indicazioni |

## Analisi delle lacune

P1 riguarda il server principale/la correttezza del client e la sostituzione dell’insegnamento rimosso.
P2 comprende estensioni facoltative, approfondimento operativo e maggiore parità tra linguaggi.
P3 riguarda la pedagogia supplementare. I percorsi proposti non sono link finché non esistono.
Una ricerca nell’intero repository non ha trovato alcun esempio eseguibile esplicito di `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, né di JSON Schema `2020-12` esercitazione.
Il supporto implicito dell’SDK non equivale a una lezione che esercita quella funzionalità.

| concetto | attualmente trattato? (dove) | lacuna | esempio proposto | modulo di destinazione | linguaggi | priorità (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Richieste senza stato e handle espliciti | [03.17](../03-GettingStarted/17-stateless-core/README.md), aggiunti nel livello 3 | Completato per tre linguaggi; la persistenza distribuita è fuori ambito | Archivio applicativo condiviso, handle esplicito del carrello, due listener, nessuna affinità | 03 | Python, TypeScript, C# | P1 |
| Individuazione e selezione della versione | [03.17](../03-GettingStarted/17-stateless-core/README.md), aggiunte nel livello 3 | Completato per tre linguaggi; le versioni esatte di Python sono verificate in CI | Individuazione STDIO reale, errori per versioni di apertura non supportate, recupero HTTP, solo client SDK moderni | 03 | Python, TypeScript, C# | P1 |
| Elicitation MRTR | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), aggiunta nel livello 3 | Completata per tre linguaggi; le versioni esatte di Python sono verificate in CI | Input utente non sensibile, accettazione/rifiuto/annullamento, stato protetto, eco esatta e nuovi ID | 03 | Python, TypeScript, C# | P1 |
| Sostituzione di Roots | [03.17](../03-GettingStarted/17-stateless-core/README.md), aggiunta nel livello 3 | Completata per tre linguaggi | Chiavi di documenti consentite come argomenti ordinari; nessun percorso arbitrario né funzionalità Roots | 03 | Python, TypeScript, C# | P1 |
| Sostituzione di Sampling | Client provider diretti in 03.03; generazione in 05.06; [nota sulla sostituzione](../03-GettingStarted/14-sampling/README.md) | Completata riutilizzando e aggiungendo collegamenti al contesto di input utente/tra linguaggi | Nessun esempio duplicato del payload Sampling; MRTR non annulla la deprecazione di Sampling | 03 e 05 | Client Python, TypeScript e C esistenti#, Java, Rust | P1 |
| Sottoscrizioni alle modifiche | Prosa nelle lezioni sul/protocollo e sullo streaming | Nessuno stream opt-in eseguibile, riconoscimento, tagging delle notifiche o pulizia alla disconnessione | `mcp-subscriptions` | 05 | Python, TypeScript, C# dopo la verifica del sorgente | P2 |
| Estensione Tasks | Prosa delle lezioni sui concetti fondamentali e sulla migrazione | Nessun ciclo di vita eseguibile per attività durevoli:/get/update/cancel | `mcp-tasks` con negoziazione esplicita dell’estensione ed errori terminali | 05 | Python, TypeScript, C# dopo la verifica del sorgente; confermata la lacuna dell’estensione client moderna di Java 2.2 | P2 |
| MCP Apps | Server TypeScript eseguibile/host in 03.15 | Python/C# parità e matrice degli host | Estendere la lezione esistente, non creare un’altra copia TypeScript | 03.15 | Python, C# solo se le API dell’SDK dell’estensione sono verificate | P2 |
| Ambito della cache e intestazioni di routing | [03.17](../03-GettingStarted/17-stateless-core/README.md) gateway e verifiche del protocollo | Coerenza delle intestazioni/Suggerimenti privati con TTL zero trattati; l’isolamento dei cache hit resta rinviato | Nessuna implementazione della cache né affermazione di riutilizzo della cache verificato | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry e stderr | Logger stderr e prosa sul monitoraggio | Nessun esercizio di propagazione del contesto di trace; il retail continua a emettere log di protocollo deprecati | `mcp-observability`, esplicito `_meta` contesto e acquisizione di stderr | 05 | Python, TypeScript, C# dopo la verifica del sorgente | P2 |
| Rafforzamento dell’autorizzazione | Esempio CIMD TypeScript e test dell’issuer | Ulteriore parità tra linguaggi; non si può presumere che il servizio di autenticazione esterno sia stato verificato | Estendere la lezione di autenticazione esistente anziché duplicarla | 02 | Python, C# dopo aver verificato il supporto dell’SDK di autenticazione | P2 |
| JSON Schema 2020-12 completo | Schemi generati ordinari | Nessuna dimostrazione mirata di `$defs`/`$ref`/composizione e output non oggetto | `mcp-json-schema` con risoluzione dei riferimenti solo locale e limiti di convalida | 05 | Python, TypeScript, C# dopo la verifica del sorgente | P2 |
| Prima/dopo la migrazione | Lezione protetta 01 sulle novità | Nessuna differenza di migrazione affiancata eseguibile | Aggiungere una differenza annotata alla lezione esistente dopo aver verificato gli esempi sostitutivi | 01 | Prima Python; non ripristinare le raccomandazioni legacy | P3 |

## Piano di verifica e prove

**Inventario completato:** scansione completa dei file tracciati, manifest degli SDK, mappa degli argomenti in inglese,
confronto con le specifiche ufficiali e verifiche del supporto nelle note di rilascio.
**Prove di esecuzione del livello 1:** registrate in
[Risultati del livello 1](#layer-1-outcomes-migration-pr). Gli esempi che il livello 1 non ha
modificato non sono stati rieseguiti e le precedenti dichiarazioni sui test del repository non costituiscono prove aggiornate
.

La ricognizione iniziale dell’ambiente ha rilevato solo un launcher Python di Windows Store, nessun comando
Node/npm/Java/Maven/Rust nel PATH e un launcher .NET senza alcun
SDK installato segnalato. Il tentativo di inventario Python non ha avviato un processo Python ed
è stato interrotto; l’inventario completato ha usato PowerShell e/.NET.
Provare a predisporre strumenti isolati dopo aver riscontrato carenze concrete, senza
modificare le impostazioni condivise del computer. Non attribuire l’indisponibilità di un runtime a una
sandbox né etichettare erroneamente l’esempio come LEGACY.

Per ogni esempio modificato o/nuovo, registrare: SDK esatto,/runtime, comando di compilazione/e test,
codice di uscita, errori di versione del protocollo, metadati della richiesta,/suggerimenti per la cache, `resultType`, funzionalità esposte
ed esito con Inspector 2.17.0. Gli avvisi di deprecazione devono causare il fallimento.
Per HTTP grezzo, convalidare le intestazioni richieste e l’assenza di stato della sessione del protocollo.
Simulare i confini dei provider solo nei test; riportare separatamente le verifiche con provider reali.
Terminare ogni processo avviato per la verifica.

Eseguire la convalida locale dei target dei link e dei frammenti in inglese e nelle traduzioni,
distinguendo i problemi preesistenti delle traduzioni dalle regressioni. I file di traduzione
non possono essere corretti manualmente. La disponibilità dei link esterni è una verifica di rete
separata; una ricerca Markdown basata solo sulla sintassi non verifica i link.
Non dichiarare che non esistono link non funzionanti finché una categoria non è stata verificata o continua a non superare i controlli.

## Risultati del livello 1 (PR di migrazione)

Data: 2026-12-04. Branch `leestott-migrate-samples-mcp-2026-07-28`.

### Modifiche apportate

| Percorso | Modifica | Motivo |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` log `sales_summary row_count=<n>` tramite Python `logging` (stderr) anziché `ctx.session.send_log_message` | La funzionalità Logging del protocollo è deprecata dal 2026-07-28; l’helper dell’SDK ha generato `MCPDeprecationWarning` (4 avvisi nell’esecuzione di riferimento) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Le chiamate `logging.basicConfig(level=logging.INFO)` nel punto di ingresso del server di test | Rendere osservabile la riga stderr nel test sul protocollo |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` la fixture acquisisce stderr; `test_wire_mrtr_and_stderr_logging` verifica che non ci siano `notifications/message` anche con `io.modelcontextprotocol/logLevel: info`, verifica la riga stderr e verifica che il tentativo ripetuto non invii notifiche di log | Sostituisce l’asserzione secondo cui arriva una notifica di log del protocollo |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Il testo della lezione ora specifica che i log degli operatori vanno su stderr e che non vengono emesse notifiche di log del protocollo; `08-Testing` mostra un comando `-W error` pytest | Mantenere coerenti le lezioni in inglese con il codice |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Righe aggiornate e sottosezione «ri-convalida del 2026-12-04» | Registrare la discrepanza e le prove |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` indica 2026-07-28 (era 2025-11-25) | Etichetta obsoleta; il codice utilizzava già `serveStdio` con `legacy: "reject"` |
| `changelog.md` | Nuova voce «4 dicembre 2026» | Convenzione del repository per le modifiche significative |

### Aggiornamenti delle versioni degli SDK

Nessuno. Ogni manifest corrisponde già alle versioni target fissate in AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 con adapter Node 2.1.2, C# 2.4.0 su net10.0, SDK Java
2.2.0 con Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Le versioni minime supportate nella tabella degli SDK qui sopra sono riportate separatamente e non è stato eseguito alcun downgrade.
nella tabella degli SDK qui sopra sono riportate separatamente e non è stato eseguito alcun downgrade.

### Punti di ingresso verificati (revisione statica, nessuna modifica necessaria)

| Area | Prove | Risultato |
| --- | --- | --- |
| TypeScript/client JavaScript | `versionNegotiation` fissati alla versione 2026-07-28 | Moderno; nessuna modifica |
| TypeScript/server stdio JavaScript | `serveStdio(..., { legacy: "reject" })` | Moderno; nessuna modifica |
| TypeScript/server HTTP JavaScript | `createMcpHandler` trasporto per richiesta | Moderno; nessuna modifica |
| C# | Ogni client imposta `McpClientOptions { ProtocolVersion = "2026-07-28" }`; i server HTTP usano `WithHttpTransport(o => o.Stateless = true)` | Moderno; nessuna modifica |
| Java | Ogni import è `io.modelcontextprotocol.modern.*`; i server Spring AI selezionano `MODERN` | Moderno; nessuna modifica |
| Server stdio Rust (`01-first-server/solution/rust`, `samples/rust`) | Chiamano `.serve(stdio())` ma impostano `supported_protocol_versions()` su `[V_2026_07_28]` solo. In rmcp 3.12.1 `serve_server_with_ct_inner` risponde `server/discover`, accetta la prima richiesta con `_meta`completo inline `initialize` e rifiuta `negotiate_protocol_version` perché `serve()` non trova alcuna versione con handshake. L’avvertenza dell’inventario si applica al lato client. | Moderno secondo la lettura del sorgente; **NON VERIFICATO tramite esecuzione** (nessuna toolchain Rust predisposta; nessun file Rust modificato) |
| Python `docs_client.py` | Il valore predefinito è `PROTOCOL_VERSION` con un vero `send_discover`; `--legacy-server` è facoltativo per un endpoint esterno esplicito, stampa un avviso su stderr e viene rifiutato per la demo inclusa | Opzione di compatibilità intenzionale; nessuna modifica |
| Python `ClientSession(*streams)` in `05-AdvancedTopics/samples/queue_transport.py` | Eseguito con `python -W error`: l'individuazione elenca 2026-07-28, `tools/list` e `tools/call` terminano correttamente, codice di uscita 0 | Moderno; nessuna modifica |
| Orfano `client_example_rust.rs`, cartelle di campionamento lezione-14 | Non toccato | Appartengono al livello di rimozione |

### Evidenze di convalida

Gli ambienti di runtime host sono stati predisposti in una cartella di sessione isolata; nessun
ambiente è stato modificato. Python 3.13.17 (pacchetto NuGet ufficiale), Node 26.14.0
(SHA-256 verificato rispetto all'ufficiale `SHASUMS256.txt`) e npm 11.21.3.

| Verifica | Comando (dalla directory indicata) | Risultato |
| --- | --- | --- |
| Stato di base dei Labs prima della correzione | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` in `11-MCPServerHandsOnLabs/solution` | 39 superati, 1 ignorato, 4 `MCPDeprecationWarning` da `server.py:99` |
| Il filtro intercetta il vecchio codice | Stesso comando con il vecchio `server.py` ripristinato | 4 non superati |
| Labs dopo la correzione | Stesso comando | 39 superati, 1 ignorato, nessun avviso (esecuzione finale 2026-12-04 16:42 UTC) |
| Installazione e compilazione dei Labs (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Nessun requisito non soddisfatto; codice di uscita 0 |
| Compilazione stdio TypeScript | `npm ci` poi `npm run build` in `03-GettingStarted/05-stdio-server/solution/typescript` | Codice di uscita 0 |
| Protocollo stdio TypeScript | JSON-RPC grezzo su stdio | `server/discover` restituisce `resultType: "complete"` con `supportedVersions: ["2026-07-28"]`; `tools/list` e `tools/call` riescono; `ping` e `initialize` restituiscono -32601; stdout contiene solo JSON-RPC |
| Inspector stdio TypeScript | CLI Inspector 2.17.0, `--protocol-era modern`, `tools/list` e `tools/call` | Riesce |
| Esempio di trasporto in coda | `python -W error queue_transport.py` in `05-AdvancedTopics/samples` | Codice di uscita 0 |
| Lint Markdown | `markdownlint-cli2` sui 7 file Markdown modificati, rispetto alla base | 351 segnalazioni prima e dopo; nessuna nuova segnalazione (tutte preesistenti, principalmente MD013/MD022/MD032 nelle vecchie `changelog.md` voci) |
| Collegamenti locali e frammenti | Script sui 7 file Markdown modificati | 80 collegamenti locali verificati, 0 mancanti, 0 frammenti non validi |

### Elementi NON VERIFICATI e impedimenti

- **Test del database Labs.** Un test viene ignorato perché `TEST_DATABASE_URL` non è impostato. PostgreSQL live/e pgvector non erano disponibili.
- **Locale `httpx2` bloccata.** `requirements-test.txt` blocca la versione 2.17.0; l'unico indice raggiungibile (è un proxy Microsoft obsoleto per i pacchetti) arriva al massimo alla versione 2.16.2 e `files.pythonhosted.org` non riesce a completare l'handshake TLS da questo host. La suite Labs locale è stata eseguita con la versione 2.16.2. Non sono stati usati flag per ignorare TLS né installazioni globali. **Aggiornamento della CI upstream comunicato dal coordinatore:** [job Labs Linux del livello 1](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) ha installato la versione esatta `mcp==2.3.0` e `httpx2==2.17.0`; `python -m pytest -q` ha restituito `39 passed, 1 skipped in 3.00s` a `2026-12-04T16:51:34.6614726Z`. Questo risolve l'esecuzione offline dei Labs con versione esatta bloccata nella CI, ma non il limite del mirror locale.
- **Inspector per il server Labs.** Non rieseguito per questa modifica; l'esecuzione registrata in precedenza è in `VALIDATION.md`. Il test del protocollo stdio verifica lo stesso comportamento.
- **Modalità web di Inspector.** Inspector 2.17.0 usa per impostazione predefinita l'era del protocollo legacy, quindi le esecuzioni CLI ad hoc con server che supportano solo la versione moderna vengono rifiutate a meno che non `--protocol-era modern` venga passato. Gli `npm run inspector` script e i README esistenti non sono stati modificati; gli utenti selezionano l'era moderna nell'interfaccia. Registrato solo come osservazione.
- **Blocco della versione stdio TypeScript.** `serveStdio` blocca la connessione alla versione della prima richiesta. Una `protocolVersion` come prima richiesta restituisce -32022, ma una versione diversa dopo una prima richiesta valida non viene rifiutata. Questo corrisponde alla nota di migrazione di TypeScript SDK 2.4.0 e non è un difetto dell'esempio.
- **Non eseguito nel livello 1:** Java, C# ed esempi Rust (nessun JDK/Maven, .NET SDK o toolchain Rust predisposti, e nessuno di questi codici è stato modificato), oltre alle suite degli esempi che il livello 1 non ha toccato. Non interpretarli come lacune di supporto o stato LEGACY.
- **Riferimento di base dei collegamenti del repository (comunicato dal coordinatore).** Sono stati esaminati 8.375 file Markdown tracciati e 36.470 possibili destinazioni locali, filtrando 56 falsi positivi nel codice inline. Destinazioni locali mancanti: inglese 0, traduzioni generate 2.413 (per esempio `translations/ar/01-CoreConcepts/README.md:71` a `./mcp-2026-07-28-release-candidate.md`, e `translations/ar/02-Security/README.md:492` a `./mcp-security-best-practices-2025.md`). Questi precedono questo lavoro e non possono essere modificati manualmente. I collegamenti HTTP esterni (54.630 occorrenze) e 973 collegamenti contenenti frammenti non sono stati verificati, quindi non si afferma che non vi siano «collegamenti non funzionanti» a livello di repository.

### Eccezioni rilevate dalla ricerca classificata

Non viene intenzionalmente eseguita una ricerca letterale con zero corrispondenze. Le occorrenze rimanenti al di fuori
della lezione di migrazione protetta sono:

- Asserzioni negative che verificano l'assenza di `Mcp-Session-Id` : `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, e i test Java e Rust.
- `05-AdvancedTopics/tests/test_advanced.py:195`, che asserisce che `ping` e `logging/setLevel` vengono rifiutati.
- Testo storico o esplicativo `2025-11-25` in `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` e `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lezione-14 `sampling_callback` e `03-GettingStarted/tests/python/test_sampling.py` erano presenti nel livello 1; entrambi sono stati rimossi nel livello 2.
- Tutti i `translations/` contenuti, che vengono rigenerati anziché modificati.

### File inglesi che richiedono la rigenerazione delle traduzioni

Si traducono solo i file Markdown. `translations/` non è stato modificato.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Le modifiche non Markdown (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) e questo rapporto di lavoro non richiedono rigenerazione.

## Risultati del livello 2 (PR di rimozione)

Data: 2026-12-04. Branch `leestott-mcp-invalid-sample-removals`.
Base: `leestott-migrate-samples-mcp-2026-07-28` a
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Il [registro delle rimozioni](#removal-ledger) documenta ogni eliminazione effettiva e la relativa
sostituzione. Nessun aggiornamento dell'SDK, nuovo esempio del programma formativo o modifica manuale delle traduzioni.

### Evidenze di convalida delle rimozioni

Runtime locale: CPython 3.13.17 isolato; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, e httpx2 **2.16.2**.
La versione del provider è un sostituto diagnostico, non la versione
OpenAI 3.61.0 bloccata nel repository; vedere la limitazione seguente. Nessun manifest è stato retrocesso.
Node 26.14.0 esegue direttamente il launcher memorizzato nella cache di Inspector 2.17.0, con
`MCP_CATALOG_PATH` limitato agli artefatti di sessione anziché alla cartella home dell'utente.
Tutti i comandi seguenti vengono eseguiti dalla radice del repository, salvo diversa indicazione.

| Verifica | Comando o evidenza | Risultato |
| --- | --- | --- |
| Prosecuzione mirata/regressioni di autenticazione | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 superati in 4,20 s; nessun avviso |
| Suite Python superstite del Modulo 03 | Stessi flag di avviso con `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 superati in 39,72 s; stdio dell'SDK reale/HTTP, confine del provider diretto simulato, nessun avviso |
| Raccolta, dipendenze, sintassi | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 raccolti; nessun requisito non soddisfatto; codice di uscita 0 |
| Selezione della suite e registro | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 superati; selezionate 30 radici di suite eseguibili; nessuna radice di esempio ritirata |
| Sostituzione MRTR corrente esistente | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Codice di uscita 0; `Protocol: 2026-07-28 complete`, sette strumenti, risultati delle risorse/prompt, `beginner brief about weather`, tre osservazioni |
| Inspector, fixture solo per i test | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; ripetizione con `--method tools/call --tool-name list_records` | Elenca `record` e `list_records`; restituisce un elenco vuoto, `isError: false`; codice di uscita 0 |
| Inspector, server MRTR superstite | Stesso `tools/list` comando con `05-AdvancedTopics/samples/advanced_server.py` | Sette strumenti attuali; codice di uscita 0. L'elicitation interattiva è stata verificata dai test del client SDK/e non da questa chiamata CLI |
| Tutti i collegamenti e le ancore locali inglesi | Sola lettura `md_link_audit.py --english` dalla sessione del livello 1, con rapporto JSON in questa sessione | 177 file Markdown inglesi, 1.696 collegamenti locali, 0 destinazioni mancanti, 0 frammenti non validi; 1.061 collegamenti esterni non recuperati |
| Destinazioni locali dell'intero repository | Audit PowerShell di riferimento inline del coordinatore/dopo aver predisposto le eliminazioni | 8.372 file Markdown, 36.370 possibili destinazioni locali, 0 mancanti in inglese; 2.468 mancanti nelle traduzioni generate |
| File protetti ed eliminazioni | `git diff --cached --exit-code` per le traduzioni, le immagini tradotte, la lezione sulle novità e entrambe le lezioni sostitutive del Modulo 05; verifiche dell'esistenza sul filesystem per tutti i percorsi eliminati | Contenuti protetti invariati; destinazioni eliminate assenti |

Copertura mantenuta: risultati intermedi `input_required` e completati, individuazione,
suggerimenti della cache, errori di versione non supportata, funzionalità di elicitation mancante,
manomesso/stato scaduto, argomenti modificati, riutilizzo dello strumento errato, associazione
del soggetto autenticato, input/rifiutato/annullato e ripetizione identica.
I nuovi tentativi di autorizzazione grezzi ora usano ID JSON-RPC nuovi. Le asserzioni di protocollo negative esistenti
per le intestazioni rimosse/e i metodi restano invariate.

### Limiti rimanenti per le rimozioni

- **Il lint Markdown non è pulito.** Il valore predefinito `markdownlint-cli2` nei dieci
  file Markdown modificati rileva 757 segnalazioni rispetto alle 747 della base del
  livello 1. Solo MD013 (lunghezza della riga di 80 colonne) compare nelle righe aggiunte, soprattutto nelle
  tabelle di evidenze richieste dell'inventario; nessun nuovo errore relativo a regole diverse dalla lunghezza./Il repository richiede lunghezze ragionevoli, non un limite rigido. La
  formattazione esistente non è stata riscritta nell'ambito di questo livello di rimozione.
  Insieme di dipendenze locali esatto: NON VERIFICATO
- **Il proxy dei pacchetti configurato.** offre OpenAI solo fino alla versione 3.60.0, quindi l'installazione del requisito invariato
  non riesce. PyPI diretto non supera l'handshake TLS con
  `openai==3.61.0` . L'esecuzione dei 47 test usa OpenAI 3.60.0 a scopo diagnostico;
  `files.pythonhosted.org`non conferma la versione esatta del provider bloccata.
  Non sono stati usati override TLS non sicuri, modifiche alle impostazioni della macchina condivisa o modifiche alla versione bloccata nel repository.
  Le traduzioni generate devono essere rigenerate
- **Le 2.468 destinazioni locali.** mancanti comprendono le 2.413 della base più
  55 nuovi collegamenti obsoleti **rimanda ancora a**:
  `translations/<language>/03-GettingStarted/02-client/README.md` . Il sorgente inglese del client ora punta alla soluzione eseguibile. Rigenerare
  tutte le 55 versioni corrispondenti anziché modificarle manualmente o mantenere un finto shim di codice. `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  Ambito dei collegamenti
  L'audit regex dell'intero repository non recupera i suoi 54.491
- **possibili collegamenti esterni né convalida i suoi 981 collegamenti contenenti frammenti..** L'audit inglese separato convalida i frammenti Markdown locali, non tutte le
  ancore tradotte né un sito renderizzato completo. I conteggi dei possibili collegamenti differiscono
  dall'audit iniziale perché i falsi positivi nel codice inline vengono filtrati prima.
  Si tratta di zero riferimenti locali inglesi non funzionanti, non di zero collegamenti non funzionanti nell'intero repository.
  Runtime degli esempi invariati
  Rust, Java e C
- **non sono stati eseguiti localmente;.** non è installato alcun SDK corrispondente e il relativo sorgente non è stato modificato.# Le chiamate live al provider e l'autorizzazione cloud restano
  NON VERIFICATE
  in assenza di **credenziali. La nuova fixture è solo per i test, non è una nuova lezione distribuibile.** e
  .
- **Non si dichiara intenzionalmente un conteggio letterale pari a zero con grep.** Le parole delle funzionalità rimosse
  rimangono nei test negativi, nei record storici, nelle spiegazioni di deprecazione,
  nella lezione protetta what's-changed, nelle traduzioni immutabili e nel nome
  dello strumento Apps. Le implementazioni attive di Sampling della lezione 14 sono state eliminate; i nomi
  non sono stati oscurati per ottenere artificialmente un conteggio pari a zero.

### Fonti inglesi per la rigenerazione del livello 2

Rigenerare queste fonti inglesi modificate nelle lingue generate elencate
di seguito; non modificare manualmente i file tradotti:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Riconciliare o rimuovere, tramite il flusso di lavoro di traduzione, le controparti generate obsolete di queste fonti eliminate
tramite il flusso di lavoro di traduzione:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Questo rapporto di lavoro e i file di configurazione/e di test/di fixture non Markdown non
richiedono la rigenerazione delle traduzioni. I link generati esistenti possono rimanere obsoleti
fino all'esecuzione di quel flusso di lavoro; in questa PR non vengono presentati come corretti.

### Richiesta di pulizia delle traduzioni: bloccata

Un'attività successiva ha richiesto l'eliminazione delle traduzioni obsolete. Un controllo dei percorsi tracciati
ha rilevato **165 file tradotti effettivamente orfani**: i tre percorsi README inglesi eliminati
hanno ciascuno una controparte in tutte le 55 lingue generate.
I 55 README radice tradotti della lezione 14 hanno ancora una fonte inglese (ora
la nota sostitutiva), così come i 55 file delle lezioni client contenenti link Rust
obsoleti. Questi 110 file devono essere rigenerati, non eliminati integralmente.

Il flusso di lavoro documentato di Co-op Translator non è presente in questo branch:
`.github/workflows/` contiene solo `samples-ci.yml`. Anche l'elenco dei flussi di lavoro attivi del repository
non include un flusso di lavoro di pulizia/delle traduzioni. Di conseguenza,
non è stato possibile eseguire la pulizia automatizzata. Non sono state apportate modifiche manuali ai file generati né
usate soluzioni alternative con script di eliminazione. I manutentori del repository devono ripristinare
il processo di traduzione approvato per riconciliare i 165 file orfani e
rigenerare le fonti interessate; questa PR non sostiene che ciò sia avvenuto.

## Risultati del livello 3 (PR della funzionalità)

Data: 2026-12-04. I nuovi esempi usano i pin di destinazione esistenti del repository anziché effettuare il downgrade ai requisiti minimi della prima versione supportata. Nessuna traduzione generata viene modificata.
Nessuna traduzione generata viene modificata.

### Esempio di core senza stato

Aggiunto [03.17](../03-GettingStarted/17-stateless-core/README.md) con server Python,
TypeScript e C# e client SDK. Due listener HTTP indipendenti
condividono un archivio in-process con limiti; un terzo listener inoltra le richieste a rotazione.
Questo dimostra la condivisione degli handle tra listener, non l'archiviazione persistente tra processi separati.
Tutti i listener sono limitati al loopback. Le credenziali didattiche pubbliche non costituiscono
autenticazione reale e `clientInfo` non fornisce mai il proprietario.

| Implementazione | Nuovi pin | Evidenze di compilazione/ed esecuzione | Inspector 2.17.0, STDIO moderno |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Cinque test superati con Python 3.13.17; `-W error`l'httpx2 locale era 2.16.2, quindi la convalida HTTP con il pin esatto è **NON VERIFICATA** | `tools/list` e `tools/call create_basket` superata nello stesso ambiente diagnostico |
| TypeScript | client modulare/server/core 2.4.0; adapter node 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; cinque test superati su Node 26.14.0 | `tools/list` e `tools/call create_basket` superato |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | compilazione con SDK 10.0.404: zero avvisi/errori; cinque test superati | `tools/list` e `tools/call create_basket` superato |

I comandi sono nel README di ciascun linguaggio. Il driver di test comune della libreria standard
esegue implementazioni SDK effettive e registra il traffico HTTP effettivo dei client SDK.
Verifica la discovery, i metadati su ogni richiesta, le intestazioni di routing corrispondenti,
le intestazioni `complete`, gli hint privati dell'elenco degli strumenti con TTL zero, l'ordinamento stabile degli strumenti,/gli hint dell'elenco degli strumenti con TTL zero, l'ordinamento stabile degli strumenti,
versione non supportata (`-32022`), metadati mancanti (`-32602`), intestazione denominata
non corrispondente (`-32020`), continuazione tra repliche, rifiuto del proprietario errato, chiavi di documento
non consentite, aggiunte idempotenti e rifiuto ai confini HTTP locali.
Processi STDIO puliti verificano separatamente il rifiuto della versione di apertura.

La revisione ha individuato un bug nel gateway TypeScript mascherato dalla
normalizzazione delle intestazioni del registratore di test. Richieste chunked dirette hanno riprodotto l'HTTP 500 prima
della correzione. Ora il gateway rimuove l'intestazione `Transfer-Encoding` in ingresso
insieme a `Content-Length` prima di inoltrare il corpo memorizzato nel buffer con `fetch`.
Il test condiviso tra repliche invia richieste effettive di creazione e continuazione chunked
direttamente attraverso tutti e tre i gateway, senza il registratore.

Il ripristino del pin esatto di Python non è riuscito tramite il proxy configurato, che si ferma
a httpx2 2.16.2. Un nuovo tentativo sicuro tramite PyPI ha individuato la versione 2.17.0, ma l'handshake TLS
con files.pythonhosted.org non è riuscito. I pin non sono stati abbassati e la verifica TLS
non è stata disattivata. In seguito la CI con il pin esatto è stata superata, come riportato sotto. I log di arresto di C di Inspector# includono la cancellazione della sottoscrizione automatica; i comandi terminano con codice zero.
Non si tratta di un avviso di deprecazione né di una lezione sulle sottoscrizioni testata.
Non si tratta di un avviso di deprecazione né di una lezione sulle sottoscrizioni testata.

### Esempio con più round trip

Aggiunto [03.18](../03-GettingStarted/18-multi-round-trip/README.md) negli stessi tre
linguaggi con gli stessi pin SDK/e runtime. Lo strumento di sola `preview_note` lettura
richiede una scelta di stile non sensibile. Python e/TypeScript mostrano esplicitamente i nuovi tentativi;
C# usa il gestore di input dell'SDK. Tutti i client attendono una decisione.

| Implementazione | Protezione dello stato e gestione delle capacità | Evidenze di compilazione/ed esecuzione | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, chiave casuale, associazione al chiamante/della richiesta, TTL di dieci minuti; controllo esplicito della capacità del modulo | Cinque test superati con `-W error`; l'httpx2 locale 2.16.2 implica che la convalida esatta con 2.17.0 è **NON VERIFICATA** | Discovery STDIO moderna e `tools/list` superata |
| TypeScript | codec firmato dell'SDK, chiave casuale, associazione al chiamante/e al metodo, argomento dello strumento/verificato, TTL; l'SDK controlla ogni nuova richiesta di input | Compilazione superata; cinque test superati | Discovery STDIO moderna e `tools/list` superata |
| C# | Protezione dei dati temporanea e limitata nel tempo, associazione al chiamante/e al metodo/e all'argomento/dello strumento; eccezione esplicita per la capacità | Compilazione: zero avvisi/errori; cinque test superati | Discovery STDIO moderna e `tools/list` superata |

La copertura include risultati grezzi `input_required` e `complete` risultati, capacità del modulo/disponibile solo tramite URL
controlli della capacità alla nuova richiesta, accettazione/rifiuto/annullamento, stile non valido
risposta mancante, stato modificato, scadenza, chiamante diverso/argomento e
riproduzione sicura dell'anteprima di sola lettura. I client SDK effettivi vengono esercitati tramite
STDIO e HTTP, inclusi rifiuto/annullamento/e input non riconosciuto. Il traffico HTTP registrato
dimostra ID di nuovo tentativo nuovi, eco esatta dello stato, argomenti invariati,
`inputResponses`capacità del modulo, metadati e intestazioni di routing.
Le esecuzioni di Inspector dimostrano solo la discovery, **non** il completamento interattivo.

Python e C# rifiutano la capacità del modulo mancante a ogni chiamata dello strumento. TypeScript
controlla una nuova richiesta di input; un risultato completo dopo una risposta esistente non
richiede un altro controllo della capacità di input. Nessun linguaggio tratta l'integrità dello stato come
garanzia di utilizzo singolo. I token TypeScript sono firmati, non crittografati. Tutte le chiavi
sono locali al processo; non si dichiara di aver testato identità di produzione, archivio di nonce persistente, servizio
di chiavi distribuito o provider esterno.

### Lacune residue e limiti della convalida

- L'implementazione P1 e la parità con i linguaggi principali sono presenti. L'esecuzione esatta delle
  dipendenze Python resta bloccata dall'ambiente locale, non da una lacuna dell'SDK;
  la CI Linux con pin esatti per entrambi i nuovi esempi Python è stata successivamente superata.
  La CI Linux del livello 2 ha installato separatamente mcp 2.3.0 e superato 47 test condivisi
  ([esecuzione 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  ciò non costituisce una prova per questi nuovi esempi né per httpx2 2.17.0.
- P2: sottoscrizioni, Tasks, propagazione OpenTelemetry, esercitazioni avanzate con JSON Schema
  isolamento dei risultati dalla cache e ulteriore parità linguistica di autenticazione/delle app
  sono rinviati. Gli esempi Apps TypeScript e/CIMD esistenti non vengono duplicati.
  Il limite dell'estensione del client moderno di Java 2.2 resta la lacuna, già accertata separatamente,
  nelle note di rilascio; non sono state dedotte nuove affermazioni su SDK non supportati.
- Entrambe le famiglie sono registrate nel meccanismo CI degli esempi esistente. Le modifiche al
  driver condiviso selezionano tutti e sei gli esempi; i test specifici della lezione selezionano le
  tre varianti linguistiche corrispondenti. La suite dei selettori supera 53 test.
- Tutti gli otto nuovi README superano markdownlint-cli2 0.24.2 con MD013 disabilitato,
  poiché questo repository non impone un limite rigido alla lunghezza delle righe. La documentazione delle dipendenze
  `node_modules` è esclusa.
- Le destinazioni locali inglesi e i frammenti dei titoli vengono controllati separatamente dagli URL esterni e dalle
  traduzioni generate. L'audit delle fonti in staging ha controllato
  185 file inglesi e 1.748 link locali: zero destinazioni mancanti e zero
  frammenti non validi; 1.087 link esterni non sono stati recuperati. La disponibilità HTTP esterna e la
  correzione delle traduzioni generate restano **NON VERIFICATE** qui; permane il blocco della pulizia del livello 2.
  Non si dichiara che non vi siano link non funzionanti in tutto il repository.
- L'audit ripetuto dei pattern nei file tracciati continua a rilevare spiegazioni storiche,
  test negativi, contenuti di compatibilità esistenti e traduzioni generate.
  I nuovi server non implementano le operazioni rimosse; le asserzioni di assenza nel
  driver condiviso sono intenzionali. L'inventario storico non viene cancellato per
  produrre artificialmente un risultato letterale senza corrispondenze.

### Follow-up di sicurezza

La verifica delle issue aperte non ha rilevato issue ordinarie aperte che segnalino un difetto di sicurezza.
Gli avvisi Dependabot 1599/e 1601 identificano `python-dotenv==1.2.1` nel client di modello Python
e nelle soluzioni di autenticazione con ambito. Un commit separato fissa entrambi alla versione 1.2.2,
la prima versione corretta per
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
I sei test mirati del client di modello e/dell'autenticazione sono stati superati trattando gli avvisi come errori.
Questi esempi caricano file dotenv; non è stato rilevato l'uso delle API di riscrittura interessate dall'avviso,
quindi non si afferma che gli esempi siano sfruttabili.

I controlli GitHub in tempo reale segnalano gli avvisi 1599/e 1601 ancora aperti, finché questa correzione non raggiunge il branch predefinito
e non viene eseguita una nuova scansione. Gli avvisi 1602/e 1603 risultano ora corretti dopo che la rimozione della lezione 14
è arrivata su main; il 1310 era già corretto. Nessun avviso è stato chiuso manualmente.

L'ultimo ripristino npm ha inoltre rilevato due avvisi `cross-spawn` transitivi in
entrambi i nuovi lockfile TypeScript: uno critico
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
e uno di gravità elevata [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Entrambi interessano la versione risolta 7.0.6 e sono corretti nella 7.1.0. I client degli esempi
avviano eseguibili corretti anziché accettare comandi arbitrari; il
risultato relativo alla dipendenza non implica che sia stato dimostrato uno sfruttamento degli esempi.

Il mirror npm configurato non contiene la versione 7.1.0 e il TLS del registro npm diretto non è riuscito.
Seguendo la convenzione già adottata nella lezione 3.05, entrambi i nuovi manifest ora applicano un override
`cross-spawn` con l'archivio della versione upstream 7.1.0 al commit immutabile
`515dc55a97592a3d96745b8ed47d084baff00f1f`. Il tag di rilascio annotato è stato verificato
tramite GitHub; la firma GPG del tag non è stata verificata. npm ha generato le voci del lockfile e
i valori di integrità SHA-512, e `npm ci` ha verificato l'archivio. `npm ls cross-spawn`
in ciascun esempio viene riportata solo la versione 7.1.0. Entrambe le compilazioni e tutti e dieci i test TypeScript
sono stati superati di nuovo. I pin dell'SDK MCP non sono cambiati.

Un successivo `npm audit --json` tentativo è fallito con HTTP 429 tramite il proxy di audit
configurato. Dopo il raggiungimento di tale limite di frequenza non è stato tentato l'audit duplicato del secondo esempio.
Pertanto un nuovo audit npm completo è **NON VERIFICATO**, e non costituisce un'affermazione di assenza di vulnerabilità;
gli intervalli specifici dei due avvisi e la versione upstream corretta sono stati
verificati indipendentemente tramite GitHub.

### Evidenze CI dopo l'apertura della PR della funzionalità

[Esecuzione 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
completata con successo alla revisione `271314b463f09e460101b68ab10130c1373491f5`,
prima del follow-up separato su cross-spawn. Tutti e sei i job dei nuovi esempi sono stati superati.
Il job Python senza stato `145239511138` ha installato `httpx2==2.17.0` e superato
cinque test in 5.978 s; il job MRTR `145239511018` ha installato lo stesso pin esatto e
superato cinque test in 9.536 s. Ciò risolve l'esecuzione con pin esatto per quelle
fonti Python invariate senza nascondere il limite del mirror locale.
Il job Python condiviso `145239515462` ha installato dotenv 1.2.2 e superato 47 test.
Le successive modifiche alle sole dipendenze TypeScript sono state ricompilate e ritestate
localmente; questa esecuzione CI precedente non costituisce una prova per i lockfile finali.

### Fonti inglesi per la rigenerazione del livello 3

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

Il rapporto di lavoro e i file di/configurazione del codice/e dei test non richiedono traduzione.
Il livello di rimozione è già stato integrato tramite PR 1353; la PR della funzionalità è destinata a main
senza rebase né includere nuovamente tali eliminazioni.

## Separazione delle PR e rigenerazione delle traduzioni

1. `chore(samples): migrate to MCP spec 2026-07-28`: questo inventario, le migrazioni residue
   migrazioni, test dipendenti/documentazione e prove effettive di convalida.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: rimozioni nell'ambito approvato
   rimozioni, note sulle sostituzioni, link e registrazioni delle suite; elencare i motivi.
3. `feat(samples): add MCP 2026-07-28 samples`: prima gli esempi P1, un commit per
   nuovo esempio, parità linguistica eseguibile, quindi P2 solo ove supportato e verificato.

Ogni PR deve includere le tabelle pertinenti, le modifiche effettive alle versioni (comprese
"none" se le versioni bloccate corrispondono già), le prove di esecuzione, le lacune irrisolte e i
file inglesi esatti che richiedono la rigenerazione delle traduzioni.
Le PR successive dipendono dal livello precedente; non integrare nuovi contenuti prima che il
livello di rimozione sia stato esaminato. Non integrare automaticamente alcuna PR.

L'elenco effettivo delle fonti inglesi del livello 1 si trova in
[Esiti del livello 1](#english-files-needing-translation-regeneration); quello del livello 2
si trova in [Esiti del livello 2](#english-sources-for-layer-2-regeneration).
Il livello 3 deve aggiungere il proprio `git diff --name-only` elenco. Le lingue generate corrispondenti
sono: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Potrebbe essere necessaria la rigenerazione anche per le migrazioni inglesi precedenti a questa istantanea:
2.896 traduzioni corrispondenti contengono ancora terminologia di protocollo. Questo numero è
un indicatore d'inventario, non la prova che tutte queste traduzioni siano errate.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->