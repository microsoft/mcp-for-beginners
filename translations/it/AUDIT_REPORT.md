# Verifica di audit del curriculum MCP

> **Baseline storica, 2 dicembre 2026:** Questo rapporto parziale conserva le
> istantanee e gli esiti di esempio dell’audit originale; non è un rapporto sullo stato attuale della migrazione
> né un nulla osta di sicurezza. Consultare il
> [rapporto di correzione](./REMEDIATION_REPORT.md) per le modifiche successive, l’attuale
> copertura della verifica e gli ostacoli rimanenti. Il rapporto complementare viene
> fornito separatamente nella [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> il relativo collegamento richiede che tale PR venga integrata.
>
> **Rettifica, 3 dicembre 2026:** L’ispezione dell’audit di coordinamento dello
> stato effettivo di ciascun record ha rilevato che entrambe le esportazioni da 185 record contenevano
> **184 avvisi aperti** (21 critici, 45 alti, 96 medi, 22 bassi) e un avviso medio
> già corretto il 23 ottobre, prima di questo audit. Una query paginata indipendente
> ha confermato questi stati. Il banner push con conteggio 184 era
> corretto; 185 record restituiti non significavano 185 avvisi aperti. Non viene attribuita alle patch proposte alcuna chiusura effettiva.
> I conteggi originali riportati di seguito sono mantenuti
> come dati storici, non come totali corretti dello stato attuale; consultare il
> [rapporto di correzione](./REMEDIATION_REPORT.md) per la riconciliazione finale.
> Gli avvisi Dependabot ignorati,
> gli avvisi aperti di analisi del codice e gli avvisi di sicurezza del repository hanno restituito ciascuno
> zero; questi conteggi non dimostrano la copertura degli scanner. L’analisi dei segreti
> ha restituito HTTP 404 e le impostazioni di sicurezza HTTP 403/404, quindi tali aspetti
> rimangono **NON VERIFICATI**. Le patch nelle PR aperte non costituiscono chiusure effettive degli avvisi.

## Riepilogo esecutivo

**Stato: parziale; non costituisce un nulla osta di sicurezza.** Questo audit è partito da
`main` alle `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` del 2 dicembre,
2026. Le traduzioni generate e le immagini tradotte sono state escluse.
Le descrizioni delle correzioni si riferiscono alle pull request preparate, non a modifiche già
integrate in `main`.

La specifica attuale è ancora la **2026-07-28**. Diversi esempi testati
usano tale revisione; otto server JavaScript/TypeScript testati continuano a negoziare
2025-11-25. Si tratta di esempi di compatibilità legacy, non di implementazioni del protocollo attuale.
implementazioni.

Entrambe le istantanee GitHub paginate contengono **185 avvisi Dependabot aperti**.
Non sono stati ignorati avvisi, non sono state integrate pull request e nessun segreto è stato
ruotato. L’analisi dei segreti non era accessibile; una risposta vuota agli avvisi di analisi del codice
non dimostra che CodeQL copra il repository.

| Gravità | Attivi prima | Attivi dopo | Nuovi fuori dall’intervallo originale localmente | Già risolti nel main sottoposto ad audit | Ancora interessati o non aggiornati localmente |
|---|---:|---:|---:|---:|---:|
| Critici | 21 | 21 | 4 | 2 | 15 |
| Alti | 45 | 45 | 36 | 0 | 9 |
| Medi | 97 | 97 | 89 | 1 | 7 |
| Bassi | 22 | 22 | 20 | 0 | 2 |
| Totale | 185 | 185 | 149 | 3 | 33 |

Questi sono **conteggi di singole istanze di avviso**, non vulnerabilità uniche. I confronti locali degli
intervalli non equivalgono a risoluzioni GitHub, a una nuova scansione completa degli avvisi
o alla prova di sfruttabilità. I conteggi GitHub rimangono invariati finché
i manutentori non integrano le modifiche applicabili e GitHub non ricalcola gli avvisi.

Il rapporto complementare riservato contiene il registro dei 185 avvisi, i confronti
tra versioni originali e finali, gli identificativi degli avvisi, i gruppi di correzioni, i singoli
ostacoli e l’inventario completo. Le esportazioni autenticate grezze degli avvisi e i
candidati redatti rilevati dall’analisi dei segreti non vengono deliberatamente **inclusi in questo repository
pubblico**, in conformità con [SECURITY.md](./SECURITY.md).
Il rapporto complementare e le prove dei comandi sono conservati con la sessione di audit.

## Baseline

Le fonti ufficiali sono state verificate il **2026-12-02 UTC**. La versione di un pacchetto non è una versione del
protocollo e un annuncio di rilascio non dimostra che un esempio venga compilato.

| Componente | Ultima versione stabile osservata | Fonte e qualificazione |
|---|---|---|
| Specifica MCP | 2026-07-28 | [Specifiche](https://modelcontextprotocol.io/specification), [registro delle modifiche](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [del rilascio](https://modelcontextprotocol.io/specification/2026-07-28/changelog). La cronologia completa e paginata dei rilasci non conteneva versioni o RC più recenti; 2026-07-28-RC precede il rilascio finale. |
| Python `mcp` | 2.3.0 | [Rilascio ufficiale](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 o versione successiva. |
| SDK TypeScript suddiviso | 2.4.0 | [Rilascio ufficiale](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core e server-legacy sono pacchetti distinti. Il rilascio dell’adattatore Node è 2.1.2. |
| SDK TypeScript monolitico `@modelcontextprotocol/sdk` | 1.32.2 | [Rilascio ufficiale](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Non installare un SDK monolitico inesistente versione 2.4.0. |
| C# `ModelContextProtocol` | 2.4.0 | [Rilascio ufficiale](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). L’esecuzione del runtime rimane non verificata in questa sede. |
| SDK Java | 2.2.0 | [Rilascio ufficiale](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Rilascio ufficiale](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI e l’SDK Java sottostante hanno numeri di versione diversi. |
| Rust `rmcp` | 3.12.1 | [Rilascio ufficiale](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Assente | Nei moduli inglesi sottoposti ad audit non sono stati trovati manifest delle dipendenze Go tracciati. |
| MCP Inspector | Rilascio 2.17.0 | [Rilascio ufficiale](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Il mirror npm configurato riportava la versione 2.16.0; la parità di pubblicazione e l’esecuzione di Inspector 2.17.0 sono **NON VERIFICATE**. |
| Autorizzazione | 2026-07-28 | [Requisiti ufficiali di autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Best practice di sicurezza | 2026-07-28 | [Indicazioni ufficiali sulla sicurezza](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Registro degli avvisi

Il registro riservato contiene una riga per ogni avviso attivo, inclusi fonte,
numero, GHSA/CVE, gravità e punteggio CVSS fornito, pacchetto, ecosistema, manifest,
modulo, intervallo interessato, versione corretta, relazione e ambito della dipendenza,
PR Dependabot, anzianità in giorni UTC, versioni di baseline e finali e disposizione.
I campi mancanti sono contrassegnati come **NON VERIFICATI**, e non vengono dedotti.

L’esportazione include tutte le pagine degli avvisi Dependabot aperti e ignorati, degli avvisi
aperti di analisi del codice e degli avvisi di sicurezza del repository. Entrambe le istantanee hanno restituito:

| Fonte | Risultato osservato |
|---|---|
| Avvisi Dependabot aperti | 185: 179 npm, 2 pip, 4 Rust |
| Avvisi Dependabot ignorati | 0 |
| Avvisi aperti di analisi del codice | 0; attivazione dello scanner e copertura dei linguaggi non verificate |
| Avvisi aperti di analisi dei segreti | **NON VERIFICATO: HTTP 404**, disabilitata o inaccessibile |
| Avvisi di sicurezza del repository | 0 |
| PR Dependabot aperte | 0; nessuna PR Dependabot da esaminare o integrare |

Tre avvisi attivi sono obsoleti rispetto ai `main` file di lock. L’
appendice riservata registra le prove precise e raccomanda un ricalcolo prima di
valutare un `inaccurate` ignoramento. Non vengono conteggiati tra le correzioni.
Gli altri gruppi irrisolti hanno un ruolo responsabile nominato, un ostacolo esplicito e
una mitigazione provvisoria; il repository non ha assegnato alcun responsabile individuale.

### Pull request preparate

| Ambito | Pull request | Istanze di avviso originali appena risolte | Limiti |
|---|---|---:|---|
| Modulo 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Tutti e 12 i test di autenticazione sono superati; ciò non equivale a dichiarare pulito npm audit. |
| Modulo 03 npm e calcolatrici | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Due comandi di test segnaposto non riescono; l’installazione pulita di basic-host è bloccata; la migrazione dell’SDK legacy è incompleta. |
| File di lock del laboratorio del modulo 10 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Sono state rimosse anche due voci orfane di file di lock già corrette; le azioni Git/desktop esterne non sono state eseguite. |

È stata usata la risoluzione nativa del gestore di pacchetti. I valori di integrità SHA512 esistenti
sono stati mantenuti per gli artefatti npm invariati. I lock Python conservano gli URL
e gli hash originali degli artefatti pubblici; i relativi grafi delle dipendenze corrispondono alla `uv`
rigenerazione nativa. Non sono stati introdotti intenzionalmente URL di registro specifici dei mirror.
Il modulo 04 non presenta modifiche nette alle dipendenze: il tentativo di aggiornamento non ha risolto
gli avvisi rimanenti.

## Inventario

L’inventario statico contiene **77 possibili radici di esempi/di laboratorio** e **46
manifest delle dipendenze** nei moduli da 00 a 12. Alcune radici sono lezioni contenitore
o laboratori con codice incorporato; non si afferma che siano 77 applicazioni eseguibili indipendentemente
né che siano stati enumerati esaustivamente tutti i frammenti di codice racchiusi in blocchi.

<!-- audit:inventory-summary -->

| Tipo rilevato | Radici candidate |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/frammenti incorporati | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

L’inventario riservato fornisce i campi richiesti per ogni radice: modulo, percorso,
linguaggio, runtime dichiarato, dichiarazione dell’SDK MCP e versione risolta, se
disponibili, versioni del protocollo menzionate e osservate, segnali di trasporto, stato della
revisione dell’autenticazione, rilevamento dei test, stato della revisione delle istruzioni/di esecuzione nel README e conteggi degli avvisi
per gravità. Le corrispondenze di parole chiave non dimostrano di per sé una corretta autorizzazione
o un comportamento corretto del trasporto.

### Versioni fissate e decisioni di compatibilità

- I pacchetti TypeScript modulari attuali dell’esempio di autenticazione si risolvono all’SDK 2.4.0;
  gli intervalli dei relativi manifest sono compatibili con questa versione stabile.
- Gli esempi testati con l’SDK monolitico 1.x restano legacy. Mantenerne le etichette finché
  importazioni, API, manifest, client e verifiche del protocollo non vengono migrati insieme; una
  compilazione TypeScript riuscita, da sola, non è sufficiente.
- Il vincolo della versione Python del `<2` caso di studio tutela la compatibilità di Chainlit/Semantic Kernel
  . Una nuova risoluzione con vincoli è stata superata `pip-audit`. Rimuovere
  il vincolo senza testare l’integrazione è **NON VERIFICATO**.
- Le dichiarazioni Rust `rmcp` 2.1.0 sono precedenti alla versione stabile 3.12.1. Gli esempi Java che usano Spring
  AI 2.0.2 sono precedenti alla 2.1.0. La compatibilità e la correzione con tali vincoli
  richiedono le toolchain mancanti; non è stato applicato alcun aggiornamento principale non testato.
- Le dichiarazioni C# alla versione 2.4.0 corrispondono alla baseline SDK osservata, ma il ripristino dei pacchetti, le
  compilazioni, i test e l’esecuzione del protocollo restano **NON VERIFICATI**.
- Le dipendenze di Inspector includono componenti SDK meno recenti e prerelease. La
  discrepanza del mirror impedisce di affermare che sia stato installato l’Inspector più recente.

L’appendice riservata include l’indice delle versioni fissate per riga sorgente e le relative decisioni.
Le menzioni nel testo non vengono automaticamente considerate vincoli effettivi sulle dipendenze.

## Conformità alle specifiche

Gli stati riportati di seguito si applicano alle **prove citate**, non a ogni occorrenza nel
repository. La correttezza della documentazione è distinta dalla conformità a runtime.

<!-- audit:conformance -->

| Requisito | Valutazione | Prove nel file/e alle righe | Qualificazione |
|---|---|---|---|
| Core stateless e metadati delle richieste | Corretto nella guida; il codice legacy rimane | `01-CoreConcepts/mcp-2026-07-28.md:73` | Superati sette controlli moderni di discovery Python; otto destinazioni JS/TS testate usano ancora l’handshake legacy. |
| Errori di discovery e di versione | Corretto nella guida e nel sottoinsieme moderno testato | `01-CoreConcepts/mcp-2026-07-28.md:73` | Sette destinazioni hanno rifiutato una versione non supportata con -32022. |
| Intestazioni di routing e GET rimosso/supporto alla ripresa | Corretto nella guida; gli altri esempi HTTP NON VERIFICATI | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | I test HTTP di autenticazione sono superati; non esiste un’asserzione di conformità HTTP estesa a tutto il repository. |
| Richieste e risposte di input MRTR | Esempio errato corretto | `01-CoreConcepts/mcp-2026-07-28.md:106` | L’esempio ora usa il metodo/params e uno schema a oggetto; InputRequiredResult convalidato rispetto ai tipi MCP 2.3.0. |
| resultType obbligatorio | Aggiunta la spiegazione mancante; sottoinsieme testato corretto | `01-CoreConcepts/mcp-2026-07-28.md:135` | Tutte le risposte smoke moderne riuscite osservate includono complete. |
| Ping e/setLevel | rimossi | `01-CoreConcepts/mcp-2026-07-28.md:151` | Documentato il livello di log per richiesta; l’assenza di questi metodi non è stata verificata in modo esaustivo. |
| Task ed estensioni | Corretto nella guida; corrette le etichette della guida di studio | `01-CoreConcepts/mcp-2026-07-28.md:170` | Le integrazioni sperimentali di Tasks non sono state eseguite integralmente. |
| Campi della cache ed elenchi deterministici | Corretta la spiegazione incompleta; comportamento osservato nel sottoinsieme testato | `01-CoreConcepts/mcp-2026-07-28.md:144` | Esaminate le risposte smoke moderne memorizzabili nella cache; gli elenchi ripetuti degli strumenti hanno mantenuto l’ordine all’interno di ciascun processo. |
| Errore risorsa mancante -32602 | Corretto nella guida; copertura degli errori a runtime NON VERIFICATA | `01-CoreConcepts/mcp-2026-07-28.md:225` | Non si afferma che sia stato testato il ramo relativo alle risorse mancanti di ogni server. |
| Campionamento 3.14 | Avviso di deprecazione e sostituzione corretti | `03-GettingStarted/14-sampling/README.md:4` | Le chiamate sostitutive basate sul provider risultano NON VERIFICATE senza credenziali. |
| Radici 5.4 | Avviso di deprecazione e sostituzione corretti | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Le radici non sono esplicitamente un meccanismo di controllo degli accessi. |
| Campionamento 5.6 | Avviso di deprecazione e sostituzione corretti | `05-AdvancedTopics/mcp-sampling/README.md:4` | Ottimizzazione/gli esempi con provider non sono stati eseguiti in modo esaustivo. |
| Handle espliciti tra chiamate | Corretto nella guida; aggiunto chiarimento sull'autorizzazione | `01-CoreConcepts/mcp-2026-07-28.md:93` | Documentati il binding del chiamante, l'autorizzazione per operazione, la scadenza e la revoca. |
| Host/client/server/terminologia del modello | Corretto nelle definizioni fondamentali campionate; revisione globale NON VERIFICATA | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Un host crea componenti client; l'intento del modello non costituisce di per sé un'implementazione del trasporto MCP. |

<!-- /audit:conformance -->

Sette target Python hanno accettato il rilevamento del 2026-07-28 e rifiutato una
versione non supportata con `-32022`; otto target JavaScript/TypeScript hanno negoziato invece la versione legacy
equivalente. Le richieste `tools/list` ripetute hanno mantenuto un ordine stabile all'interno di
ogni processo testato. Ciò non dimostra l'ordinamento tra istanze né tutti gli
scenari della suite di conformità.

## Risultati dei campioni

**SUPERATO** qui significa che il controllo indicato è stato superato, non che ogni scenario
end-to-end richiesto sia stato superato. **CORRETTO** indica un difetto riprodotto e corretto
. **NON SUPERATO** significa che un controllo eseguito non è stato superato. **BLOCCATO** significa che la copertura richiesta
è incompleta. Segue la matrice completa per radice.

<!-- audit:sample-results -->

| Radice | Controlli eseguiti | Stato | Precisazione |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | Bundle npm SUPERATO | BLOCCATO | I controlli di compilazione e/installazione sono stati superati; la copertura completa dell'integrazione/del campione resta incompleta |
| `03-GettingStarted/01-first-server/solution/dotnet` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/01-first-server/solution/java` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/01-first-server/solution/python` | stdio SUPERATO (2026-07-28) | BLOCCATO | Test smoke stdio superato; non è una validazione completa del README/cloud/HTTP |
| `03-GettingStarted/01-first-server/solution/rust` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/01-first-server/solution/typescript` | Bundle npm SUPERATO; stdio SUPERATO (2025-11-25) | BLOCCATO | Test smoke stdio superato; non è una validazione completa del README/cloud/HTTP |
| `03-GettingStarted/02-client` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/02-client/solution/dotnet` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/02-client/solution/java` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/02-client/solution/python` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/02-client/solution/rust` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/02-client/solution/server` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/02-client/solution/typescript` | Bundle npm SUPERATO; stdio SUPERATO (2025-11-25) | BLOCCATO | Test smoke stdio superato; non è una validazione completa del README/cloud/HTTP |
| `03-GettingStarted/03-llm-client/solution/dotnet` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/03-llm-client/solution/java` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/03-llm-client/solution/python` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/03-llm-client/solution/rust` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/03-llm-client/solution/typescript` | Bundle npm SUPERATO; stdio SUPERATO (2025-11-25) | BLOCCATO | Test smoke stdio superato; non è una validazione completa del README/cloud/HTTP |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio SUPERATO (2026-07-28) | BLOCCATO | Test smoke stdio superato; non è una validazione completa del README/cloud/HTTP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Bundle npm SUPERATO; stdio SUPERATO (2025-11-25) | BLOCCATO | Test smoke stdio superato; non è una validazione completa del README/cloud/HTTP |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/06-http-streaming/solution/python` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/10-advanced/code/python` | stdio SUPERATO (2026-07-28) | BLOCCATO | Test smoke stdio superato; non è una validazione completa del README/cloud/HTTP |
| `03-GettingStarted/10-advanced/code/typescript` | Bundle npm NON SUPERATO | NON SUPERATO | Compilazione superata; il test dichiarato è un segnaposto che non viene superato |
| `03-GettingStarted/11-simple-auth/code/basic/python` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | Bundle npm SUPERATO | BLOCCATO | I controlli di compilazione e/installazione sono stati superati; la copertura completa dell'integrazione/del campione resta incompleta |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | Bundle npm SUPERATO | BLOCCATO | I controlli di compilazione e/installazione sono stati superati; la copertura completa dell'integrazione/del campione resta incompleta |
| `03-GettingStarted/11-simple-auth/solution/python` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/11-simple-auth/solution/typescript` | Bundle npm SUPERATO | BLOCCATO | I controlli di compilazione e/installazione sono stati superati; la copertura completa dell'integrazione/del campione resta incompleta |
| `03-GettingStarted/14-sampling/code/python` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/14-sampling/solution/python` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | Bundle npm NON SUPERATO | NON SUPERATO | Compilazione superata; il test dichiarato è un segnaposto che non viene superato |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | Bundle npm NON SUPERATO | BLOCCATO | Installazione pulita bloccata dall'indisponibilità di un artefatto richiesto nel mirror |
| `03-GettingStarted/samples/csharp/src` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/samples/java/calculator` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/samples/javascript` | Bundle npm SUPERATO; stdio SUPERATO (2025-11-25) | CORRETTO | Corretto il problema riprodotto del protocollo stdout; superata la regressione per aritmetica e divisione per zero |
| `03-GettingStarted/samples/python` | stdio SUPERATO (2026-07-28); 2 test pytest e controlli diretti della/funzione di protocollo SUPERATI | SUPERATO | Controlli stdio della calcolatrice superati; non è una certificazione generale di conformità |
| `03-GettingStarted/samples/rust` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `03-GettingStarted/samples/typescript` | Bundle npm SUPERATO; stdio SUPERATO (2025-11-25) | CORRETTO | Corretto il problema riprodotto del protocollo stdout; superata la regressione per aritmetica e divisione per zero |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `04-PracticalImplementation/samples/java/containerapp` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `04-PracticalImplementation/samples/javascript` | Bundle npm SUPERATO; stdio SUPERATO (2025-11-25) | BLOCCATO | Test smoke stdio superato; non è una validazione completa del README/cloud/HTTP |
| `04-PracticalImplementation/samples/python` | stdio SUPERATO (2026-07-28) | BLOCCATO | Test smoke stdio superato; non è una validazione completa del README/cloud/HTTP |
| `04-PracticalImplementation/samples/typescript` | Bundle npm SUPERATO; stdio SUPERATO (2025-11-25) | BLOCCATO | Test smoke stdio superato; non è una validazione completa del README/cloud/HTTP |
| `05-AdvancedTopics` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `05-AdvancedTopics/mcp-oauth2-demo` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `05-AdvancedTopics/web-search-mcp` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `08-BestPractices/reliability-sidecars/python` | 6 casi unittest SUPERATI | SUPERATO | Esercizio documentato di affidabilità locale testato; non si dichiara alcuna integrazione con servizi ospitati |
| `09-CaseStudy/docs-mcp/solution/python` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio SUPERATO (2026-07-28) | BLOCCATO | Test smoke stdio superato; non è una validazione completa del README/cloud/HTTP |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | Bundle npm SUPERATO | BLOCCATO | I controlli di compilazione e/installazione sono stati superati; la copertura completa dell'integrazione/del campione resta incompleta |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOCCATO (2026-07-28) | BLOCCATO | Rilevamento/test meteo mock superato; gli strumenti Git esterni e di VS Code non sono stati invocati deliberatamente |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | Bundle npm SUPERATO | BLOCCATO | I controlli di compilazione e/installazione sono stati superati; la copertura completa dell'integrazione/del campione resta incompleta |
| `11-MCPServerHandsOnLabs/00-Introduction` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `11-MCPServerHandsOnLabs/01-Architecture` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `11-MCPServerHandsOnLabs/02-Security` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `11-MCPServerHandsOnLabs/03-Setup` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `11-MCPServerHandsOnLabs/04-Database` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | Runtime NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione iniziale pulita, con il solo README, runtime,/chiamate agli strumenti o integrazioni richiesti non testati completamente |
| `11-MCPServerHandsOnLabs/06-Tools` | RUNTIME NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione pulita richiesta, basata solo sul README; runtime/chiamate agli strumenti o integrazioni non testati completamente |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | RUNTIME NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione pulita richiesta, basata solo sul README; runtime/chiamate agli strumenti o integrazioni non testati completamente |
| `11-MCPServerHandsOnLabs/08-Testing` | RUNTIME NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione pulita richiesta, basata solo sul README; runtime/chiamate agli strumenti o integrazioni non testati completamente |
| `11-MCPServerHandsOnLabs/09-VS-Code` | RUNTIME NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione pulita richiesta, basata solo sul README; runtime/chiamate agli strumenti o integrazioni non testati completamente |
| `11-MCPServerHandsOnLabs/10-Deployment` | RUNTIME NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione pulita richiesta, basata solo sul README; runtime/chiamate agli strumenti o integrazioni non testati completamente |
| `11-MCPServerHandsOnLabs/11-Monitoring` | RUNTIME NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione pulita richiesta, basata solo sul README; runtime/chiamate agli strumenti o integrazioni non testati completamente |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | RUNTIME NON VERIFICATO; solo inventario statico | BLOCCATO | Configurazione pulita richiesta, basata solo sul README; runtime/chiamate agli strumenti o integrazioni non testati completamente |

<!-- /audit:sample-results -->

### Comandi e output osservato

| Verifica | Comandi | Evidenze osservate |
|---|---|---|
| Verifiche dei progetti npm | In ciascuno dei 17 progetti: `npm ci --ignore-scripts --no-audit --no-fund`, build dichiarato e test dichiarati, se presenti | 14 gruppi di comandi superati, 3 non superati. La maggior parte dei progetti non ha test. Gli script del ciclo di vita sono stati disabilitati intenzionalmente, quindi non si tratta dell'esecuzione letterale di ogni procedura di configurazione descritta nel README. |
| Test di regressione della calcolatrice | JavaScript `npm test`; TypeScript `npm test` build, poi esecuzione del test condiviso | Entrambi superati. Prima della correzione, il testo di avvio su stdout causava un errore nell'analisi JSON. Sono verificati tutti e quattro gli strumenti aritmetici e la divisione per zero. |
| Autenticazione TypeScript | `npm run build` e `npm test` | Build e 12 test superati. L'accesso tramite provider di autorizzazione esterno non è stato testato. |
| Calcolatrice Python | `python -m pytest -q`; test esistenti `test_calculator.py` | Due test pytest e verifiche dirette delle funzioni del protocollo/superati. |
| Sidecar di affidabilità | `python -m unittest discover` nella sua directory di esempio | Sei test superati, inclusi casi di errore/riavvio/e concorrenza. |
| Test rapido del protocollo Stdio | Avvio locale della sessione `smoke-stdio.py` di ciascun server e invio di JSON-RPC | 14 SUPERATI, 1 BLOCCATO. Sono stati verificati il rilevamento o l'inizializzazione legacy, l'elenco ripetuto degli strumenti, chiamate sicure agli strumenti sottoposte a revisione, risorse esposte,/template di risorse e prompt. I campi moderni obbligatori di `resultType` e cache sono stati esaminati. |
| Sintassi Python | Analisi di tutti i file Python inglesi tracciati con `ast.parse` | Analizzati 39 file. Ciò non dimostra la correttezza in esecuzione. |
| Ripristino dei lock di laboratorio | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Ripristinati entrambi i lock canonici finali; 38 pacchetti ciascuno. I test rapidi hanno usato esattamente questi ambienti di laboratorio. |

I progetti avanzati TypeScript e MCP Apps my-app vengono compilati, ma gli script
di test dichiarati sono segnaposto non funzionanti. Basic-host non riesce a completare una
installazione pulita perché il mirror configurato restituisce 404 per un artefatto obbligatorio.
Non nascondere silenziosamente questi errori né dichiarare che gli esempi sono stati testati completamente.

Node 24.23.0 e Python 3.13.14 sono stati usati in strumenti di audit isolati. L'host
disponeva di un runtime .NET ma non dell'SDK .NET, e non aveva una toolchain/Java/Maven o Rust/Cargo./toolchain.
Queste build, questi test, gli scanner nativi e i controlli del protocollo in tempo reale sono **NON VERIFICATI**.
Non sono state apportate modifiche globali ai runtime sulla macchina condivisa.

Codice basato su cloud, ritiro dei modelli/disponibilità della distribuzione, Azure
configurazione, flussi OAuth con provider in tempo reale, isolamento RLS del database, interazione con VS Code
e comportamento HTTP al di fuori dei test di autenticazione restano **NON VERIFICATI**.
Non sono state fornite credenziali. Gli alias di distribuzione non devono essere considerati
ID canonici dei modelli. Non tutti gli snippet del README sono stati compilati o confrontati con
la relativa implementazione e non sono stati aggiunti test rapidi mancanti a tutti i laboratori.

## Risultati relativi alla sicurezza

### Revisione dei contenuti

La [guida alla sicurezza del sorgente](./02-Security/mcp-security-best-practices.md)
copre già la convalida dell'audience dei token, l'assenza di passthrough, gli handle vincolati al chiamante,
il privilegio minimo, i limiti degli input, le modifiche alle definizioni degli strumenti e il consenso del proxy.
L' [esempio di autenticazione](./02-Security/samples/cimd-dcr-auth/README.md) distingue
la convalida del server delle risorse dalle responsabilità del server di/autorizzazione,
privilegia CIMD, documenta PKCE e i controlli SSRF e include test eseguiti per JWT e
ambiti. Queste osservazioni non costituiscono una revisione completa di ogni snippet relativo alla sicurezza.

<!-- audit:security-coverage -->

| Argomento | Valutazione | Evidenza/di file e riga |
|---|---|---|
| OAuth 2.1 / PKCE | Presente nella configurazione di autenticazione; flusso con provider in tempo reale NON VERIFICATO | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Metadati delle risorse protette e indicatori delle risorse | Presenti nelle indicazioni sull'autenticazione; interoperabilità tra provider NON VERIFICATA | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Convalida dell'audience / assenza di passthrough | Presente; test di ambito/JWT superati nell'esempio di autenticazione | `02-Security/mcp-security-best-practices.md:42` |
| Convalida dell'emittente RFC 9207 | Corretta la regola condizionale per emittente mancante; flusso browser del client NON VERIFICATO | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD preferito / DCR deprecato | Presente; classificazione dei meccanismi testata | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Confused deputy | Presente; implementazione completa del proxy NON VERIFICATA | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Documentato come responsabilità del server di autorizzazione; ampiezza dell'implementazione NON VERIFICATA | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Dirottamento di sessioni e handle | Presente per gli handle; tutte le sessioni legacy conservate NON VERIFICATE | `02-Security/mcp-security-best-practices.md:56` |
| Prompt injection, avvelenamento e rug pull | Limiti/Sono presenti controlli sulle modifiche ai metadati; efficacia NON VERIFICATA | `02-Security/mcp-security-best-practices.md:76` |
| Privilegio minimo e convalida degli input | Presenti; ciò non prova che ogni esempio incorporato li applichi | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origine / DNS rebinding | NON VERIFICATO in tutti gli esempi HTTP | `03-GettingStarted/11-simple-auth/README.md:235` |
| Gestione dei segreti e registrazione dei token/registrazione dei dati personali | Copertura parziale dello scanner; cronologia e tutti i percorsi di logging NON VERIFICATI | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID e RLS del database | Testo selezionato esaminato; isolamento dei tenant e flusso di identità in tempo reale NON VERIFICATI | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Il testo didattico corretto spiega il rifiuto condizionale dell'`iss` emittente mancante,
lo stato MRTR protetto da integrità e l'autorizzazione per ogni operazione sugli handle.
Gli esempi incorporati di database, OAuth avanzato, Entra ID e altri esempi estesi
richiedono ancora verifiche in esecuzione e una revisione semantica riga per riga. Non si afferma che
tutta la gestione delle autorizzazioni, della shell, di SQL, dei percorsi dei file, di Origin, della registrazione dei token o dei dati personali
sia sicura.

### Copertura della revisione del codice

L'helper per la revisione della sicurezza disponibile in questo ambiente accettava solo file modificati
e ha rifiutato la revisione di base quando il diff iniziale era vuoto. Pertanto
la sua risposta a diff vuoto **non è** una valutazione delle vulnerabilità di base.
Qui non si afferma che sia stata confermata in modo indipendente alcuna nuova vulnerabilità nel sorgente di base.

| # | Gravità | File | Righe | Vulnerabilità | Livello di attendibilità |
|---|----------|------|-------|---------------|------------|

Una tabella vuota indica una **revisione di base incompleta,**, non un rischio nullo per il repository.
Gli avvisi noti sulle dipendenze sono elencati integralmente nel Registro degli avvisi riservato.
Le potenziali vulnerabilità del sorgente devono essere segnalate a MSRC, non tramite issue pubbliche.

### Scanner di dipendenze e segreti

| Scanner | Risultato | Limiti della copertura |
|---|---|---|
| `npm audit --package-lock-only --json` | Tentativo effettuato per tutti i 17 manifest npm; in gran parte bloccato da HTTP 429 presso il servizio di audit configurato | Un audit successivo riuscito del progetto di autenticazione segnala comunque un avviso noto irrisolto. L'accesso diretto al registro non è riuscito per un errore TLS. L'errore non equivale a un risultato senza vulnerabilità; la copertura dei nuovi avvisi resta non verificata. |
| `pip-audit` | Nessuna vulnerabilità nota in tutti e cinque i file manifest Python/obiettivi di risoluzione esaminati | Ambiente della calcolatrice, requisiti avanzati, requisiti vincolati del caso di studio ed entrambi gli ambienti di laboratorio esattamente bloccati. pip, inizialmente non aggiornato, è stato aggiornato nell'ambiente isolato e sottoposto nuovamente ad audit. Si tratta di nuove risoluzioni o verifiche esatte dell'ambiente, secondo quanto indicato, non di una scansione di tutti i lock storici. |
| Scansione nativa NuGet | **NON VERIFICATO** | `dotnet list package --vulnerable --include-transitive` richiede l'SDK non disponibile. |
| OWASP dependency-check | **NON VERIFICATO** | Java/toolchain Maven non disponibile. |
| `cargo audit` | **NON VERIFICATO** | Rust/toolchain Cargo non disponibile. Quattro avvisi Rust restano documentati. |
| `govulncheck` | Non applicabile | Nessun manifest Go rilevato. |
| Gitleaks 8.30.1 | Tre candidati redatti nell'albero di lavoro | Il triage privato ha identificato una sostituzione di shell non segreta e due JWT scaduti nella documentazione. La validità delle firme e l'accettazione attuale di quei token restano non verificate; nessuno è stato confermato come credenziale attiva. Escluse le traduzioni generate, le dipendenze e le build. La cronologia Git non è stata analizzata. |

Le scansioni supplementari completate non hanno individuato nuovi avvisi applicativi confermati
oltre a quelli nel registro attivo. Le scansioni native incomplete significano che ciò non costituisce
la prova che GitHub abbia rilevato ogni problema. Se un candidato è una credenziale reale, consideralo
compromesso: il proprietario deve ruotarlo immediatamente e decidere se
riscrivere la cronologia. Non copiare i valori dei token in issue, PR o in questo rapporto.

### Impostazioni di sicurezza del repository

Le impostazioni sono state solo esaminate; non ne è stata modificata alcuna.

| Impostazione | Osservazione | Azione consigliata |
|---|---|---|
| Avvisi Dependabot | Accesso in lettura funzionante a 185 avvisi attivi; endpoint delle impostazioni HTTP 404 | Un amministratore dovrebbe confermare le impostazioni e consentire il ricalcolo dopo i merge. |
| Aggiornamenti di sicurezza | **NON VERIFICATO: HTTP 404** | È necessaria la verifica di un amministratore; l'assenza di PR Dependabot aperte non dimostra che gli aggiornamenti siano disabilitati. |
| Aggiornamenti di versione | Nessun elemento tracciato `.github/dependabot.yml` o `.yaml` trovato | Aggiungere copertura per ogni directory di manifest e ogni ecosistema dopo la revisione dei responsabili della manutenzione. |
| Configurazione predefinita di CodeQL/linguaggi | **NON VERIFICATO: HTTP 403**, è necessaria l'autorizzazione di un amministratore; non è stato trovato alcun workflow CodeQL tracciato | Confermare la configurazione effettiva e la copertura dei linguaggi presenti. |
| Scansione dei segreti/protezione push | **NON VERIFICATA**: endpoint degli avvisi 404; impostazioni di sicurezza del repository assenti dalla risposta | L'amministratore deve distinguere le funzionalità disabilitate dall'accesso insufficiente. |
| Segnalazione privata delle vulnerabilità | L'API ha restituito esplicitamente `enabled: false` | Confermare la policy con i responsabili della manutenzione; MSRC è il canale di segnalazione documentato. Non abilitare un canale di segnalazione concorrente senza approvazione. |

## Problemi nella documentazione

Il controllo dei link ha analizzato **158 file Markdown in inglese,**, rilevando **599 occorrenze di link locali
e** 601 destinazioni esterne univoche **prima del nuovo rapporto.** prima del nuovo rapporto.
Ha rilevato 583 percorsi locali esistenti e 16 occorrenze di percorsi mancanti. Per le destinazioni esterne
i risultati sono stati: 530 raggiungibili, 34 HTTP 404/410 candidati confermati con GET,
27 risposte HTTP non verificate, 9 errori di rete e 1 URL di esempio locale/ignorato.
Un 404 autenticato o dipendente dal contesto potrebbe non indicare che la risorsa è stata ritirata.

<!-- audit:links -->

| Origine | Destinazione | Riscontro |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Percorso mancante (4 occorrenze) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Percorso mancante (2 occorrenze) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Percorso mancante (2 occorrenze) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Percorso mancante (4 occorrenze) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Percorso mancante (2 occorrenze) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Percorso mancante (2 occorrenze) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 404; sostituzione NON VERIFICATA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 404; sostituzione NON VERIFICATA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 404; sostituzione NON VERIFICATA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 404; sostituzione NON VERIFICATA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 404; sostituzione NON VERIFICATA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 404; sostituzione NON VERIFICATA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 404; sostituzione NON VERIFICATA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 404; sostituzione NON VERIFICATA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 404; sostituzione NON VERIFICATA |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 404; sostituzione NON VERIFICATA |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 404; sostituzione NON VERIFICATA |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 404; sostituzione NON VERIFICATA |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 404; sostituzione NON VERIFICATA |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 404; sostituzione NON VERIFICATA |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; sostituzione NON VERIFICATA |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; sostituzione NON VERIFICATA |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; sostituzione NON VERIFICATA |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; sostituzione NON VERIFICATA |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; sostituzione NON VERIFICATA |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; sostituzione NON VERIFICATA |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; sostituzione NON VERIFICATA |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; sostituzione NON VERIFICATA |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; sostituzione NON VERIFICATA |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; sostituzione NON VERIFICATA |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; sostituzione NON VERIFICATA |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; sostituzione NON VERIFICATA |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; sostituzione NON VERIFICATA |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; sostituzione NON VERIFICATA |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; sostituzione NON VERIFICATA |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; sostituzione NON VERIFICATA |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; sostituzione NON VERIFICATA |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; sostituzione NON VERIFICATA |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; sostituzione NON VERIFICATA |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; sostituzione NON VERIFICATA |

<!-- /audit:links -->

I collegamenti HTML grezzi, le ancore dei titoli, gli URL generati dinamicamente e gli URL all'interno di
esempi delimitati da fence non sono stati verificati in modo esaustivo. Le prove limitate conservano
tutte le corrispondenze/tra URL e sorgenti. Non è stato ipotizzato alcun URL sostitutivo al solo scopo di superare una
verifica.

Il README principale e la guida allo studio rimandano ora a questo audit e distinguono gli esempi legacy dalla disponibilità attuale degli SDK. Il changelog registra queste correzioni.
Il changelog registra queste correzioni.
I README delle due calcolatrici documentano il loro effettivo protocollo legacy, i test e i requisiti di stderr. Gli altri snippet e la tabella completa del programma non sono stati
confrontati in modo esaustivo con ogni dipendenza modificata.
confrontati in modo esaustivo con ogni dipendenza modificata.

PR #1279 aggiorna i requisiti minimi di TypeScript dei README del primo server, del client e del client LLM
a Node.js 20, in linea con l'adattatore Hono bloccato, anziché promettere la compatibilità con Node.js 18. Tutti gli intervalli delle versioni di Node accettate nei lockfile di questi progetti
includono 20.0.0; si tratta di un controllo dei metadati, non di un'esecuzione su Node.js 20.
includono 20.0.0; si tratta di un controllo dei metadati, non di un'esecuzione su Node.js 20.

## Interventi correttivi prioritari

| Priorità | Azione | Modulo responsabile/ruolo | Impegno |
|---|---|---|---|
| Critica | Esaminare e unire le tre PR circoscritte, quindi interrogare nuovamente gli avvisi; non dare per scontata la chiusura automatica | Responsabili dei moduli 02, 03 e 10 | M |
| Critica | Risolvere i gruppi di avvisi rimanenti e convalidare ogni percorso interessato; gli impedimenti sono nel registro ad accesso limitato | Responsabili dei moduli 03, 04 e 10 e dell'esempio Rust | L |
| Alta | Esaminare in via riservata i possibili segreti e gli avvisi di scansione dei segreti inaccessibili; ruotare le credenziali solo se ne viene identificata una reale | Responsabile della sicurezza del repository, proprietari delle credenziali | M |
| Alta | Completare la revisione di base della sicurezza del codice sorgente, le scansioni degli ecosistemi nativi, i controlli HTTP e cloud/e dei database, nonché le installazioni pulite basate solo sui README | Tutti i responsabili degli esempi | L |
| Alta | Migrare gli esempi degli SDK legacy con test di regressione a livello di protocollo; mantenere le etichette legacy esplicite finché non saranno verificati | Moduli 03, 04, 09, 10 | L |
| Media | Sostituire i test segnaposto non riusciti e aggiungere i test smoke mancanti; completare le prove di esecuzione per ciascun esempio | Modulo 03 e laboratori rimanenti | L |
| Media | Riconciliare tre avvisi obsoleti con i grafici delle dipendenze del branch predefinito prima di qualsiasi chiusura giustificata | Amministratore della sicurezza del repository | S |
| Media | Confermare le impostazioni di sicurezza e aggiungere la copertura degli aggiornamenti di versione sotto la supervisione dei responsabili | Amministratori del repository | M |
| Bassa | Correggere i collegamenti locali confermati e verificare i sostituti per i candidati esterni con errore 404 | Moduli da 02 a 12 e navigazione principale | M |
| Bassa | Rigenerare le traduzioni dopo l'unione delle modifiche approvate alle sorgenti inglesi | Responsabili dell'automazione delle traduzioni | S |

## Decisioni umane

- Assegnare responsabili tenuti a rendere conto per i gruppi di avvisi irrisolti e per l'esecuzione incompleta degli esempi; i ruoli dei responsabili in questo rapporto non sono assegnazioni a persone specifiche.
  esecuzione incompleta degli esempi; i ruoli dei responsabili in questo rapporto non sono assegnazioni a persone specifiche.
- Decidere se mantenere le lezioni legacy o finanziare migrazioni degli SDK convalidati integralmente.
- Ripristinare l'accesso agli artefatti corretti non disponibili oppure scegliere sostituti supportati
  dopo una revisione della compatibilità. Non aggirare i controlli dei certificati.
- Decidere se chiudere gli avvisi solo dopo aver esaminato le prove limitate relative all'applicabilità
  non è stata effettuata alcuna chiusura in questa sede.
- Se un possibile segreto è autentico, ruotarlo e decidere se sia necessario riscrivere la cronologia. Non è stata tentata alcuna rotazione delle credenziali né alcuna operazione distruttiva sulla cronologia.
  Non è stata tentata alcuna rotazione delle credenziali né alcuna operazione distruttiva sulla cronologia.
- Chiedere a un amministratore di verificare le impostazioni di scansione inaccessibili e di decidere se la segnalazione privata disabilitata sia intenzionale in base ai criteri MSRC.
  in base ai criteri MSRC.
- Fornire ambienti di test cloud e database approvati/e credenziali tramite
  canali sicuri per le restanti convalide dal vivo.

## Prove e verdetto

La sessione di audit conserva le esportazioni degli avvisi con timestamp, prima/dopo, gli errori API,
i metadati ufficiali delle release, l'inventario e il JSON dei pin, i log dei comandi npm,
`pip-audit` gli output, i risultati esatti dei controlli delle richieste stdio, i risultati dei controlli dei collegamenti e un
rapporto Gitleaks redatto. Il documento complementare ad accesso limitato rimanda a questi artefatti
senza includere credenziali o registri di sicurezza grezzi autenticati.

**Aggiornato all'ultima specifica MCP: parzialmente. Tutti gli esempi funzionano:
non dimostrato. Sicuro: non dimostrato.** La baseline è aggiornata e
sono stati corretti specifici difetti didattici e delle calcolatrici, ma otto server osservati
utilizzano ancora un protocollo legacy e una parte sostanziale della copertura di esecuzione e sicurezza/non è verificata. L'ultima interrogazione dal vivo mostra ancora
non è verificata. L'ultima interrogazione dal vivo mostra ancora **185 avvisi Dependabot aperti:
21 critici, 45 alti, 97 medi e 22 bassi**. Tre PR spostano ora 149 istanze originali
di avvisi al di fuori degli intervalli segnalati localmente; altri tre avvisi dal vivo risultavano già risolti nel main oggetto dell'audit, mentre 33 restano interessati o non risolti
localmente. Il numero di rilevamenti della scansione dei segreti è sconosciuto, non zero.
Il numero di rilevamenti della scansione dei segreti è sconosciuto, non zero.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->