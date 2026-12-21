# Rapporto sul divario di produzione: resoconto dell’implementazione

Questa lezione è allineata alla [specifica MCP del 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Data del rapporto:** 2026-12-05.
**Brief:** «MCP per principianti: cosa manca ancora al corso attuale per la produzione»,
verificato `063e064` rispetto alla revisione stabile del 2026-07-28.
**Branch di base:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Ambito:** fonti in inglese nei moduli 00–12, documenti nella root e CI. Nessun file in
`translations/` né in `translated_images/` è stato modificato.

> [!NOTE]
> Questo rapporto sostituisce le dichiarazioni sulle lacune ancora aperte contenute in
> [nell’inventario di migrazione del 2026-07-28](mcp-2026-07-28-migration.md) nei punti in cui i due
> sono in disaccordo. L’inventario è mantenuto invariato come cronologia di audit datata.

## Come leggere i risultati

**Il controllo del client/server è ora implementato.** Riconciliazione del piano
del 5 dicembre ha rilevato che il controllo originale verificava solo i server. Il seguito
aggiunge tutti i 32 scenari client upstream richiesti e un client negativo, mantenendo
le evidenze. Le 36 righe della matrice risultano OK secondo i criteri dei/fixture
riportati sotto, ma ciò non certifica la prontezza per la produzione. Cinque errori server
canonici sono stati corretti; **29 rimangono esplicitamente classificati come non
implementati nell’ambito della lezione**.

- **Testato** significa che un test incluso nel repository esercita il comportamento e ha superato il test nell’
  ambiente riportato sotto.
- **Insegnato** significa che una lezione spiega la regola, ma nessun esempio del corso offre una superficie
  eseguibile per verificarla. La ragione è indicata.
- **NON VERIFICATO** significa che un controllo non è stato eseguito, con l’indicazione del motivo.
- Uno stato OK nella matrice delle lacune significa che l’azione raccomandata nel brief è stata
  eseguita e che il relativo fixture o test è stato superato. Non certifica ogni
  implementazione presente nel corso.

## Ambiente

| Strumento | Versione utilizzata | Obiettivo del repository |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (non disponibile sulla macchina di compilazione; NON VERIFICATO sulla patch esatta) |
| `mcp` (SDK Python) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| SDK .NET | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Conformità upstream | `@modelcontextprotocol/conformance@0.2.0-alpha.12` a `c37eec8` | Vedi [pin di conformità](#open-decisions-and-defaults) |

Tutte le esecuzioni locali sono state effettuate su Windows 11. Il ripristino dei pacchetti ha usato un mirror interno, quindi un ripristino pubblico da npm o PyPI è
NON VERIFICATO.

L’ambiente locale riportato sopra è distinto dalle
[esecuzioni osservate di GitHub Actions](#observed-github-actions). Le
[osservazioni remote datate](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
hanno utilizzato lo stesso client Python, senza credenziali né chiamate agli strumenti.

## Riproduzione della sezione 10

| Comando | Risultato |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 test OK, inclusi/l’accettazione dell’origine localhost 127.0.0.1 e il rifiuto di un’origine esterna |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 test OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 superati |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 superati |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 superati |

Tutti e cinque i comandi sono stati eseguiti di nuovo il 5 dicembre, dopo le modifiche alle osservazioni remote.
Dopo la modifica dell’origine loopback, sono stati rieseguiti i test del protocollo 3.17 e le due esecuzioni
del server upstream: il server della lezione ha 29 errori noti, 0 inattesi e 0 obsoleti
nei controlli di baseline, mentre il fixture di riferimento supera tutti i 37 scenari richiesti
senza baseline. La suite di migrazione estesa ha inoltre superato separatamente **25 test,
21 sottotest**; e i suoi cinque test di osservazione usano solo loopback o frame congelati.

Il probe di disponibilità HTTP 3.18 non va più in timeout alla prima esecuzione a freddo. La correzione
è in [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
e nessuna asserzione è stata indebolita.

### CI degli esempi e suite dei linguaggi

Il runner degli esempi è [`samples_ci.py`](../../../.github/scripts/samples_ci.py), gestito
da [`samples.json`](../../../.github/samples.json). I test unitari del runner sono superati (55 OK,
inclusa la selezione della suite di migrazione offline quando cambia una cattura remota).
Si tratta dei risultati delle singole suite, non di una percentuale di superamento complessiva del corso.

| Ecosistema | Risultato | Non eseguito e motivo |
| --- | --- | --- |
| npm (TypeScript) | Superato | Nessuno |
| pip (Python) | Superato | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` NON VERIFICATO (richiede l’host AI Toolkit). Il comando della suite del modulo 05 è superato (33 superati), ma l’installazione CI è NON VERIFICATA perché il mirror è indietro rispetto a `openai==3.61.0`, un pin upstream di Dependabot |
| NuGet (.NET) | Superato | Nessuno |
| Maven (Java) | Superato | Nessuno |
| Cargo (Rust) | Superato | `03-llm-client` e il `06-http-streaming` server HTTP richiedono un compilatore C per `ring`/`aws-lc-sys`; NON VERIFICATO su questa macchina |
| Conformità upstream | Esecuzioni locali successive: superati i 32 scenari client richiesti (402 controlli); superati i 37 scenari richiesti del server fixture; entrambi i controlli negativi falliscono esattamente come previsto; il server canonico ha 29 errori noti, 0 inattesi e 0 obsoleti | Le precedenti GitHub Actions a `def2bac38` coprivano solo i server e 34 errori canonici; non attestano il seguito |

Un `pytest` in `05-AdvancedTopics` serviva a raccogliere le cartelle dei laboratori
in modo ricorsivo, facendo sì che i nomi di `client.py` e `server.py` entrassero in conflitto.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) ora lo limita
alla suite del modulo, in linea con il comando CI. I laboratori mantengono i propri
`unittest` comandi.

### GitHub Actions osservate

L’esecuzione di [conformità](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
si è conclusa correttamente il **2026-12-05 alle 01:58:02 UTC** per
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. I log mostrano:

- Server canonico: 34 errori noti in baseline, 0 inattesi, 0 obsoleti.
- Server fixture: nessun controllo obbligatorio non superato.
- Fixture negativo: codice di uscita 1 esattamente per i tre controlli di versione previsti.

L’esecuzione CI degli [esempi](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
per la stessa revisione si è conclusa correttamente il **2026-12-05 alle 02:08:12 UTC**:
tutti i **58 job** sono stati completati correttamente (la selezione più 57 job degli esempi). Sono inclusi i
test di autenticazione TypeScript, i driver wire, le suite Python/e dei contratti .NET e Java/e Rust.
Il workflow è stato eseguito su `ubuntu-24.04`; i cinque job dei linguaggi della lezione 3.20, compresi
i nuovi test offline di osservazione remota, sono stati superati. Si tratta dei
risultati dei job del workflow, non di una percentuale di superamento dei casi di test dell’intero corso.

Queste esecuzioni sostituiscono le evidenze precedenti in `da9ffd081`, compresa la precedente
riserva sulla verifica Linux in sospeso riportata nel rapporto. Attestano solo la revisione indicata;
né un job in coda né il superamento di una revisione precedente certificano un commit più recente.

### Seguito sulla conformità, 5 dicembre

Il nuovo controllo del [client](../.github/conformance/README.md#sdk-client-and-negative-client)
non ha una baseline di errori. Tutti i 32 scenari richiesti sono superati, compresi i
casi con issuer negativo, l’aumento dello scope, i metadati, la replica degli header e MRTR.
Sette scenari informativi aggiuntivi non sono esplicitamente supportati da questo
driver; i relativi errori upstream sono conservati separatamente.

Il client con metadati mancanti fallisce solo con
`request-metadata:sep-2575-client-populates-meta`. Sette test del runner coprono
risultati mancanti, superamenti imprevisti ed errori errati. Due test con gateway reale
coprono il flusso di sottoscrizione corretto e i metadati di identità. Tutti e cinque i comandi della sezione 10
mantengono i conteggi di superamento registrati dopo le modifiche.

La baseline canonica è scesa da 34 a 29 dopo aver corretto le risposte listen bufferizzate,
aggiunto i metadati di versione della replica e consentito origini solo loopback
nelle implementazioni HTTP dei linguaggi per la versione 3.17.
Ogni voce rimanente è contrassegnata come `not implemented in lesson scope`; il
campione del paniere a due strumenti non espone le funzionalità del fixture upstream in questione.
Separatamente, il fixture di riferimento completo supera tutti i 37 scenari server richiesti
senza baseline. Il risultato del fixture non certifica l’esempio della lezione.

Il mock client fissato `json-schema-ref-no-deref` richiede che venga selezionato esplicitamente un ciclo di vita
precedente. Il superamento dimostra una gestione sicura, `$ref` non il supporto del protocollo wire di luglio
. Il driver registra questa eccezione insieme alle altre evidenze wire.

## Matrice delle lacune aggiornata

Ogni riga conserva la formulazione del brief per l’area. I numeri di riga nel brief si riferiscono
al commit sottoposto ad audit.

| Area della specifica | Prima | Ora | Evidenza | Residui o blocchi |
| --- | --- | --- | --- | --- |
| Envelope delle richieste moderne ed errori di versione | OK | OK | Envelope annotato in [primo server](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) controlli `-32022` con `supported`/`requested` | Nessuno |
| Il client deve prima effettuare la discovery? | ERRATO | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) ora afferma «questo client esegue prima la discovery» e mostra due prime richieste valide; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) invia `tools/list` come prima richiesta moderna in cinque linguaggi | Nessuno |
| Campi di identità e autenticazione | INCOERENTE | OK | [Sicurezza](../02-Security/README.md) e [Concetti fondamentali](../01-CoreConcepts/README.md) concordano: l’identità è una SHOULD e una convenzione degli esempi. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Nessuno |
| Compatibilità stdio e fallback | SUPERFICIALE | OK | Peer congelati nella [lezione 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 test, comprese le protezioni per l’osservazione remota) oltre alle implementazioni TypeScript, C#, Rust e Java. Gli errori di autorizzazione sono distinti dal fallback | Le osservazioni remote non certificano il supporto hosted di luglio |
| Nessuna sessione; handle emessi dal server | OK | OK | Formulazione «ticket di reclamo» in [3.17](../03-GettingStarted/17-stateless-core/README.md); l’handle del chiamante A viene negato al chiamante B in [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Nessuno |
| Header HTTP obbligatori e GET obsoleto | OK | OK | Casi negativi sugli header riutilizzati in [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), compreso `test_tools_list_without_mcp_name_passes` | Nessuno |
| Replica di parametri personalizzati e criteri del gateway | SUPERFICIALE | OK | [Laboratorio gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md): annotazione non segreta `region`, annotazioni valide/e non valide, difformità del body; Python (44 test) e [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Il criterio APIM facoltativo non è applicato a un gateway attivo (NON VERIFICATO; nessuna risorsa a pagamento) |
| Risposta SSE persa, nuovi tentativi | SUPERFICIALE | OK | Test delle risposte perse del gateway (un nuovo ID richiesta non ripete la scrittura); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [tracce realtime](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Le tracce realtime usano trasporti in memoria |
| Sottoscrizioni e notifiche di richiesta | SUPERFICIALE | OK | [Lezione 3.19](../03-GettingStarted/19-subscriptions/README.md): conferma, filtro, ID di sottoscrizione, interruzione e nuova sottoscrizione, `test_graceful_close_then_relisten_and_refetch`; [registratore wire](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | solo Python |
| Campi di cache e ordinamento stabile degli strumenti | OK | OK | Controlli 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Nessuno |
| Cache privata, paginazione, costi della cache dei prompt | SUPERFICIALE | OK | [Laboratorio di caching](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: conteggi a cache fredda,/calda/e scaduta, cursori distinti, cambio chiamante, un’unica `listChanged` invalidazione, MRTR mai memorizzato nella cache, stabilità del prefisso del prompt misurata separatamente); [Implementazione TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | La stabilità del prefisso del prompt è misurata in byte, non in cache hit del provider |
| Errori di risorse e riservati | OK | OK | Riferimento rapido agli errori in [la guida del 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) include `-32021`, server legacy `-32002` e l’intervallo riservato | Nessuno |
| Metodi rimossi e Logging deprecato | OK | OK | Nota sui livelli di log sulla scheda di riferimento; `ping` e `logging/setLevel` restituisce `404` con `-32601` in [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Nessuno |
| Propagazione delle tracce nel passaggio MCP | SUPERFICIALE | OK | W3C `traceparent`/`tracestate`/`baggage` asserzioni nei test del gateway; tracce correlate tra due processi in [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Non viene eseguito alcun backend di esportazione |
| MRTR e `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) rifiuta un valore sconosciuto e limita «assenza significa completo» ai peer precedenti | Nessuno |
| Elicitazione in modalità URL | SUPERFICIALE | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): destinazione esatta, consenso, nessun prefetch, nessun segreto nei frame, nuovo tentativo per l’esito, nessun `elicitation/complete`; parità con Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Non viene avviato alcun browser; la destinazione è un fixture di loopback |
| Roots/Sampling come concetti di compatibilità | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) mantiene il proprio URL e il redirect; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) presenta per primi gli argomenti espliciti; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) è «Chiama direttamente un modello» | Nessuno |
| Negoziazione generica delle estensioni | SUPERFICIALE | OK | Stessa richiesta con e senza l’estensione in [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) e [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); fallback in caso di mancato supporto EMA | Nessuno |
| Criteri di rilascio delle estensioni | OBSOLETO | OK | Experimental, Beta e Stable, e supporto di pacchetto rispetto a quello wire e host, in [la guida del 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Nessuno |
| Async Tasks | SUPERFICIALE | OK | [laboratorio Tasks](../05-AdvancedTopics/mcp-tasks/README.md): opt-in, immediato rispetto a task, riavvio, polling con jitter, `tasks/update`, risultato terminale, intenzione di annullamento, chiamante errato; Python (21 test) e C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | specifica Tasks fissata alla versione `ext-tasks@cc9aaac`; nessun laboratorio Tasks per TypeScript o Rust |
| MCP Apps | OK | OK | Confronto con host senza interfaccia utente in [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Nessuno |
| Autenticazione gestita aziendale ed estensione M2M | MANCANTE | OK | [opzionale per l’uso aziendale](../05-AdvancedTopics/mcp-enterprise-auth/README.md): sette trascrizioni HTTP, Python (33 test) e TypeScript (13); tre destinatari distinti, rifiuto del destinatario errato e fallback in caso di mancato supporto | Solo emittenti locali: Entra e Okta reali, asserzioni SAML e quelli del fixture `server/discover` NON VERIFICATI |
| Skills, Server Cards, Events | MANCANTE | OK | [Pagina di confronto](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) con fase e data; un’opzione circoscritta in [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 test); verifiche di card e skill in [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Le skill vengono testate solo lato host |
| OAuth, metadati delle risorse, CIMD/DCR | OK | OK | Ordine di registrazione indicato in [Sicurezza](../02-Security/README.md); il test di fallback DCR è mantenuto | Nessuno |
| Verifiche di confusione RFC 9207 | OK | OK | La lezione rimanda al `flow.test.ts` caso e nomina i tre emittenti | Nessuno |
| Ambiti e step-up | SUPERFICIALE | OK | Unione degli ambiti, tentativi ripetuti limitati, il rifiuto mantiene l’accesso esistente: test di step-up del gateway | Nessun flusso browser PKCE (NON VERIFICATO) |
| Token di aggiornamento e individuazione dell’emittente basata sul percorso | SUPERFICIALE | OK | Ordine di individuazione degli emittenti con percorso e token di aggiornamento rifiutato nei test aziendali; nessuno dei due amplia l’accesso | Nessuno |
| Inoltro dei token, deputy, SSRF, furto degli handle | OK | OK | «Dirottamento dell’handle di stato» per endpoint moderni in [Sicurezza](../02-Security/README.md) | Nessuno |
| Avvelenamento degli strumenti, output degli strumenti con iniezioni, catena di fornitura | SUPERFICIALE | OK | Controllo offline in [distinguere la scoperta dalla fiducia](../06-CommunityContributions/discover-vs-trust/README.md): una descrizione modificata richiede una nuova approvazione, l’output resta un dato; verifiche di progettazione degli strumenti | Nessuno |
| Registro/individuazione/pubblicazione | SUPERFICIALE | OK | Locale `server.json` convalidato rispetto a uno schema fissato; identità del pacchetto e namespace riconciliati; nessun invio pubblico | Nessuno |
| Inspector, contratti e regressione | SUPERFICIALE | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) ora include 32 scenari obbligatori per i client SDK e 37 scenari obbligatori per i server fixture, registrazioni wire conservate e controlli negativi con errore esatto per entrambi i ruoli; [risultati successivi](#conformance-follow-up-december-5) | Il server canonico mantiene 29 verifiche etichettate `not implemented in lesson scope`; il risultato positivo del fixture non lo certifica. Un mock client upstream è esplicitamente legacy; sette scenari informativi non sono supportati da questo driver. Inspector 2.17.0 resta NON VERIFICATO |
| Scalabilità orizzontale, serverless e costi/latenza | SUPERFICIALE | OK | [Laboratorio a due repliche](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): processi separati, archivio condiviso, replica riciclata, latenza e tracce correlate (7 test) | La distribuzione ACA è un’opzione facoltativa, non eseguita (NON VERIFICATO; a pagamento) |
| Progettazione degli strumenti e risultati strutturati | SUPERFICIALE | OK | [Progettazione degli strumenti](../08-BestPractices/tool-design/README.md) (37 test): output di array e scalari, errore di schema, composizione limitata, solo locale `$ref` | La scelta dello strumento da parte del modello usa uno stub deterministico, non un modello attivo |
| Cursore di paginazione vuoto | OK | OK | Cursori vuoti e omessi verificati separatamente in [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Nessuno |
| Migrazione tra linguaggi | INCOERENTE | OK | Una [trascrizione wire condivisa](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [schede](../../../03-GettingStarted/20-migrate-legacy-peer/cards) per linguaggio; [matrice delle funzionalità](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) con [acquisizioni Learn datate](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) e una sonda moderna prevista come non supportata | Go e Ruby sono solo note di riferimento; le revisioni ospitate di Foundry restano NON VERIFICATE |
| Linee guida per i contributori e aggiornamento delle evidenze | OBSOLETO | OK | [AGENTS.md](../AGENTS.md) usa 00–12, la riga C# 2.4.1 e una regola esplicita di sostituzione | Nessuno |

## Copertura della checklist normativa

| Voce della checklist | Lezione | Test | Risultato |
| --- | --- | --- | --- |
| M1 Nessuna sessione; gli handle non sono autorizzazioni | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Sicurezza](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (al chiamante B è negato l’handle del chiamante A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testato |
| M2 Nessuna inizializzazione; per richiesta `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [primo server](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Testato |
| M3 `server/discover`; regole della sonda stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) e porte | Testato |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testato (Python) |
| M5 Nessun `ping`/`logging/setLevel`; per richiesta `logLevel` | [guida del 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Testato |
| M6 Tasks in opt-in; recupero/aggiornamento/annullamento | [laboratorio Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Testato |
| M7 MRTR `input_required`, ID nuovo, stato opaco vincolato | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Testato |
| M8 `resultType`; valore sconosciuto rifiutato; assente solo per i peer meno recenti | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Testato |
| M9 Nessuna ripresa SSE; nuovo ID; sicurezza della riproduzione a livello applicativo | [Laboratorio del gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecar](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testato |
| m1 Negoziazione delle estensioni | [laboratorio Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [opzione Beta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Testato |
| m2 Chiavi di traccia W3C in `_meta` | [Laboratorio del gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md), [due repliche](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testato |
| m3 Deterministico `tools/list` ordine | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testato |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; non credenziali | [Laboratorio del gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Testato |
| m5 `ttlMs`/`cacheScope`; cache private; TTL non equivale al polling | [Laboratorio di caching](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Testato |
| m6 Risorsa mancante `-32602`; accetta il vecchio `-32002` | [guida del 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` testato; accettare `-32002` è oggetto di insegnamento (nessun fixture di server di risorse precedente) |
| m7 RFC 9207 `iss` | [Sicurezza](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; test aziendali | Testato |
| m8 DCR `application_type` | [Sicurezza](../02-Security/README.md), [trascrizione aziendale 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` test DCR; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testato |
| m9 Credenziali associate all’emittente | [Sicurezza](../02-Security/README.md) | `flow.test.ts`; test aziendali Python e TypeScript | Testato |
| m10 JSON Schema 2020-12; qualsiasi valore JSON; nessuna rete `$ref`; composizione con limiti | [Progettazione degli strumenti](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); test dello schema di output 3.20 | Testato |
| m11 No `elicitation/complete`; modalità URL per input sensibili | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Testato |
| m12 Allocazione degli errori | [guida del 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway, `-32021` Tasks, `-32022` 3.17 | Testato; viene insegnato «non emettere mai `-32002` o `-32042`» |
| D1 Roots, Sampling, logging del protocollo | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Sostituzioni testate: diniego esplicito dell'handle in `test_advanced.py`; per richiesta `logLevel` in [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Sostituzioni testate; viene insegnata la data di idoneità 2027-07-28, non una promessa di rimozione |
| D2 HTTP+SSE legacy | [guida del 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Legacy bare `404` in `05-AdvancedTopics/tests/conftest.py` | Testato |
| D3 Sampling `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Nessuno | Insegnato: nessun esempio attuale invia Sampling |
| D4 Compatibilità DCR soltanto | [Sicurezza](../02-Security/README.md) | Test di fallback DCR mantenuto | Testato |
| Limiti numerici PR 2710 | [guida del 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Nessuno | Insegnato: correzione di un generatore di schema senza superficie runtime |
| Ciclo di vita SEP-2596, processo SEP-1850 | [guida del 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Nessuno | Insegnato come processo, non come RPC |
| Token di aggiornamento SEP-2207 | [Opzionale per le aziende](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test del token di aggiornamento rifiutato | Testato |
| Accumulo degli ambiti SEP-2350 | [Laboratorio gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Test step-up | Testato |
| Ordine dei metadati AS SEP-2351 | [Opzionale per le aziende](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test dell'emittente con percorso | Testato |
| PR 2463 elenco = insieme autorizzato, può essere vuoto | [guida del 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [laboratorio sulla memorizzazione nella cache](../04-PracticalImplementation/caching/README.md) | Cambio del chiamante in `test_caching.py` | Insegnato; si verificano gli elenchi per chiamante, ma non un elenco autorizzato vuoto |
| Paginazione: cursore vuoto, un ambito, jitter/backoff | [Paginazione](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Testato |
| Annullamento e framing HTTP | [Funzionalità del protocollo](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` vuoto) | Testato |
| keep-alive SSE, `X-Accel-Buffering: no` | [Funzionalità del protocollo](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Testato |
| Durata di stdio, arresto, unicità degli ID richiesta | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [realtime](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | test di chiusura di stdin; test degli ID richiesta in [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Testato |
| Nessun segreto nei moduli; Roots non impone vincoli; completamenti limitati a 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Test sui segreti nei frame in `test_url_mode.py` | Moduli testati; il limite di 100 viene spiegato (nessun esempio del corso implementa il completamento) |
| SEP-2484 è un criterio di ammissione SEP | [README di conformità](../.github/conformance/README.md) | Nessuno | Insegnato |
| Estensione: Apps (Stabile) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Progetto host Apps esistente | Insegnato con un confronto con un host senza UI |
| Estensione: EMA, credenziali client (Stabile) | [Opzionale per le aziende](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testato (emittenti locali) |
| Estensione: Tasks (Beta) | [Laboratorio Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` è l'ID del task; l'annullamento non equivale al completamento | Testato |
| Estensione: Skills, Server Cards, Events (Beta) | [Pagina di confronto](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Testato (opzionale) |
| Estensione: sperimentale | [Pagina di confronto](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Nessuno | Insegnato: fissare le revisioni, solo opzioni facoltative |

## Riepilogo delle modifiche

| Sezione breve | Voce | Cosa è cambiato | File | Test | Risultato |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Lacuna 1: cache privata | Client della cache con due entità; una `listChanged` invalidazione; MRTR mai memorizzato nella cache | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Superato |
| §1, §6.2 | Lacuna 2: ascolto e ripristino | Lezione 3.19 con due flussi acquisiti, nuovo ascolto e chiave operazione | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Superato |
| §1, §6.3 | Lacuna 3: Tasks durevoli | Laboratorio Tasks in Python e C# (Pacchetto Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Superato |
| §1, §6.5 | Lacuna 4: gateway | `x-mcp-header` mirroring, criteri autenticati, step-up e traccia W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Superato |
| §1, §6.7 | Lacuna 5: criterio di migrazione | Lezione 3.20 con peer bloccati in cinque linguaggi | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Superato |
| §2 | Schede di migrazione degli SDK | Schede TypeScript, Python, C#, Rust e Java;/nota di riferimento Ruby; note su livelli e strumenti | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Suite della lezione 3.20 | Superato |
| §2, §4 | C# 2.4.1 | Versioni bloccate spostate da 2.4.0 dopo i test di regressione; aggiunto il pacchetto Tasks | `.csproj` file nei moduli 03–05 | Suite NuGet | Superato |
| §3 | Righe della matrice delle lacune | Tutte le 36 righe sono ora OK con note residue | Vedi [matrice delle lacune](#updated-gap-matrix) | Come elencato | Superato |
| §4 | Probe di preparazione 3.18 | Il probe attende una risposta effettiva; nessuna asserzione è stata indebolita | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | esecuzione §10 | Superato |
| §4 | Parità Java e Rust | Java 3.17 solo core/fixture 3.18 e porting Java 3.20 per peer obsoleti; Rust 3.17 con la selezione Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Suite Maven e Cargo | Superato |
| §4 | Avvertenze per gli ambienti ospitati | Le pagine Foundry indicano che la revisione di un endpoint ospitato non è attestata | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Nessuno (testo) | Completato |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Etichette di navigazione obsolete ritirate, URL mantenuti; frasi sul ciclo di vita riscritte | README delle lezioni | Nessuno (testo) | Completato |
| §5 | Realtime e sidecar | «Chiedi di nuovo più tardi», «dimmi quando cambia», «dimmi come procede», affiancati, con una traccia di errore ciascuno | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Superato |
| §6.4 | Consenso per la modalità URL | Modalità modulo rispetto a modalità URL, destinazione esatta, consenso, nessun prefetch, nuovo tentativo per ottenere l'esito | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Superato |
| §6.6 | Discover non equivale a fiducia | Registry, Server Cards, `server/discover` e `tools/list` confrontati; locale `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Superato |
| §6.8 | Opzionale per le aziende | Delega utente, M2M, EMA ID-JAG, tre audience, fallback | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Superato |
| §6.9 | Due repliche | Processi separati, archivio condiviso, replica riciclata, latenza e tracce | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Superato; ACA NON VERIFICATO |
| §3 | Progettazione degli strumenti | Risultati strutturati e sicurezza dello schema | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Superato |
| §3 | Estensioni beta | Confronto con etichette di fase e un'opzione facoltativa Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Superato |
| §3, §7 | Criterio di conformità | Suite client e server bloccate; controlli negativi; streaming/identità/correzione dell'origine nel server canonico | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 scenari client, 37 scenari del server di fixture, entrambi i controlli negativi e test di regressione del gateway | Fixture superate senza problemi; l'esempio della lezione conserva 29 verifiche di base con ambito esplicitamente definito |
| §7 Successivamente | Osservazioni remote datate | Acquisiti un probe di discovery di luglio rifiutato e una connessione legacy scelta in modo indipendente che negozia 2025-06-18; nessuna credenziale o chiamata a strumenti | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Cinque `RemoteObservationTests` nel suite di migrazione di 25 test; solo peer locali e frame conservati | Superato; nessuna asserzione sul supporto remoto di luglio |
| §8 | Copertura | Ogni voce della checklist è mappata | Vedi [copertura](#coverage-of-the-normative-checklist) | Come elencato | Completato |
| §0.7 | Indicazioni per i collaboratori | Ambito 00–12, tabella SDK datata, regola di sostituzione | [AGENTS.md](../AGENTS.md), [changelog](../changelog.md) | Nessuno (testo) | Completato |
| §10 | Correzione della raccolta | Bare `pytest` in module 05 esegue solo la suite del modulo | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 superati | Superato |

## Definizioni di completamento della roadmap

| Fase | Definizione di completamento | Stato |
| --- | --- | --- |
| Ora | Nessuna affermazione universale sul handshake o sulla prima chiamata nel percorso dell'apprendente | Raggiunto: lezioni su Inspector e client riscritte; la trascrizione condivisa invia `tools/list` prima |
| Ora | Il test della cache fallisce se le chiavi vengono condivise tra entità | Raggiunto: `test_caching.py` test di partizione e cambio del chiamante |
| Ora | CI indica la versione upstream esatta, la revisione e lo scenario; una fixture negativa fa fallire il job | Raggiunto: `conformance.yml` blocca versione, revisione e insieme di requisiti; `broken_server.py` fallisce `sep-2575`. [Evidenze di GitHub Actions](#observed-github-actions) alla revisione indicata |
| Ora | Patch .NET valutata | Completato: 2.4.1 revisionato e pin aggiornati |
| Prossimo | Acquisiti due flussi separati | Completato: registratore wire 3.19 |
| Prossimo | Un'attività sopravvive al riavvio del client; le attività non vengono usate senza opt-in | Completato: `test_tasks.py` |
| Prossimo | Intestazione/corpo e identità coerenti e verificati | Completato: test del gateway |
| Prossimo | Nessun test richiede credenziali di produzione | Solo emittenti locali, peer loopback e dati congelati |
| Più avanti | Matrice delle funzionalità con prove o una motivazione NON VERIFICATA per ogni cella | Completato: [matrice delle funzionalità](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Più avanti | Osservazioni remote datate | Completato per l'endpoint pubblico Learn: [istantanee con data UTC e riproduzione](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) separano la sonda di luglio, prevista come non supportata, dal catalogo del 2025-06-18. Foundry e gli host interattivi restano NON VERIFICATI |
| Più avanti | Ricontrollare le estensioni Beta e l'obiettivo di marzo 2027 dopo la pubblicazione | Rinviato finché non esiste una revisione stabile con tag, come richiesto dal brief |

### Accettazione implementativa riconciliata

Il gate di smoke test del server della fase Now non costituiva l'intera raccomandazione del §3. Il
seguito fornisce il client SDK consapevole degli scenari, tutti i 32 scenari client richiesti, un job CI client separato e i risultati conservati. Le
limitazioni di conformità
[limitazioni di conformità](../.github/conformance/README.md#read-the-results-with-care)
distinguono ancora la copertura completa dei fixture dal server del basket canonico e
gli scenari informativi non supportati dagli errori richiesti.

Le voci implementative precedentemente aperte sono state riconciliate con i relativi commit
e le prove di esecuzione. Il tracciamento delle traduzioni è escluso su richiesta dell'utente
perché le traduzioni vengono generate automaticamente.

## Decisioni aperte e impostazioni predefinite

I manutentori dovrebbero confermare queste impostazioni predefinite.

1. **Gate di interoperabilità richiesto:** Python più TypeScript. L'obiettivo canonico
   di conformità è il server Python della lezione 3.17.
2. **Estensioni garantite:** Apps (Stabili) e Tasks (Beta). Tutto il resto è
   facoltativo.
3. **Distribuzione cloud a pagamento:** facoltativa, non un risultato oggetto di valutazione.
4. **Nessuna garanzia per ogni cella:** I limiti delle estensioni Java, le due
   avvertenze sull'hosting e il modulo Go mancante sono indicati nella matrice delle funzionalità.
5. **Pin di conformità:** il brief indicava v0.1.16, precedente al set di requisiti di luglio. Il gate fissa
   il gate fissa `0.2.0-alpha.12` a `c37eec8` con
   `--requirements 2026-07-28`. Sostituirlo con la prima versione stabile che
   include il set di luglio.

### Note per i manutentori

- TypeScript, C# e Rust `Auto` ricorrono a `initialize` dopo una connessione stdio
  `-32010`. I laboratori impediscono questo downgrade; questa protezione è una pratica, non una regola della
  specifica. Non è ancora stata aperta alcuna issue upstream.
- In alcuni file lock compare il proxy npm interno all'indirizzo `resolved` URL.
- Gli esempi di Aspire e Foundry recuperano ancora transitivamente versioni meno recenti dei pacchetti MCP.
- `openai==3.61.0` (un pin Dependabot upstream) non era presente nel
  mirror della macchina di build; non è stato possibile riprodurre localmente l'installazione CI del modulo 05.
- markdownlint (regole predefinite) non rileva nuove violazioni rispetto al commit di base, tranne la lunghezza della riga
  del commit (MD013, già presente nella baseline) e un MD034 in
  `08-BestPractices/tool-design/README.md`.
  `test_lesson_readme_lists_every_fixture_request` verifica che il README
  contenga alla lettera ogni richiesta di fixture.

## Elementi NON VERIFICATI

| Elemento | Motivo |
| --- | --- |
| Esecuzioni locali di Windows con Python 3.13.17 | In locale era disponibile solo la versione 3.13.14; il workflow Linux osservato è configurato per la 3.13.17 |
| Ripristini da npm e PyPI pubblici | I ripristini hanno utilizzato un mirror interno |
| Scenari informativi del gate client | Sette estensioni non implementate/casi successivi al rilascio sono mantenuti come non supportati e non valutati per luglio. Gli scenari richiesti vengono esercitati |
| Inspector 2.17.0 | Richiede una sessione interattiva del browser |
| Criterio APIM | Non applicato; richiederebbe un gateway a pagamento |
| Distribuzione ACA a due repliche | Opzione facoltativa a pagamento |
| Entra o Okta reali, SAML, flusso browser PKCE | Solo emittenti locali, per scelta progettuale |
| Esempi Rust locali su Windows che richiedono un compilatore C | Nessun compilatore sulla macchina locale; i relativi job CI di esempio sono stati superati su Linux alla revisione indicata |
| Integrazione dell'host AI Toolkit del modulo 10 | Il relativo job CI di esempio offline è stato superato; ciò non verifica il vero host AI Toolkit |
| Revisioni ospitate di Foundry e interoperabilità con host interattivi | L'osservazione remota datata riguarda solo l'endpoint pubblico Learn e il client SDK Python; non sono stati utilizzati endpoint tenant, credenziali reali, Inspector o VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` da un peer reale | La suite usa direttamente l'SDK; nessun peer congelato invia questi errori, quindi un trasporto stub li copre |
| Specifica Tasks oltre `ext-tasks@cc9aaac` | L'estensione Beta potrebbe cambiare |
| Tasks di TypeScript o Rust; Rust 3.18; sottoscrizioni non Python | Al di fuori dei linguaggi richiesti dal brief |

## Seguito sulle traduzioni

Escluso su richiesta dell'utente: le traduzioni vengono generate automaticamente.
Non sono stati modificati file tradotti né configurazioni di traduzione.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->