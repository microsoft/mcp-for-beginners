# Model Context Protocol (MCP) per principianti

![MCP per principianti](../../translated_images/it/mcp-beginners.2ce2b317996369ff.webp) 

[![Collaboratori GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Segnalazioni GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Richieste pull di GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Le richieste pull sono benvenute](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Classifica MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Osservatori GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Fork GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Stelle GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord di Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Questo programma didattico open source introduce i fondamenti del Model Context Protocol (MCP) attraverso esempi pratici e multilingue in .NET (C#), Java, TypeScript, JavaScript, Rust e Python. È pensato per gli sviluppatori e si concentra su tecniche pratiche per creare flussi di lavoro IA modulari, scalabili e sicuri, dalla prima richiesta a un server fino a individuazione, autorizzazione, test, distribuzione, instradamento e scalabilità.

## Cosa imparerai

- Spiegare gli host, i client, i server MCP e le relative funzionalità.
- Spiegare il funzionamento del modello MCP senza stato e basato sulle richieste: non è necessario configurare una sessione, i server si descrivono tramite `server/discover`, e ogni richiesta include i propri metadati.
- Creare e testare un server MCP e connettere un client.
- Applicare le procedure di sicurezza alle applicazioni MCP.
- Usare MCP in progetti pratici ed esplorare modelli avanzati.

## Avvio rapido

Sono necessarie conoscenze di base di programmazione, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)e [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), che include npm.

1. Clona il repository e aprilo in VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Per scaricare il repository senza traduzioni, segui le istruzioni per sparse-checkout in [Supporto multilingue](#multi-language-support).
2. Installa e compila l'esempio [del primo server TypeScript](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Esegui `npm run inspector` come descritto nell'esempio. Usa la versione corretta di Inspector 2.18.0, seleziona il protocollo moderno, connettiti e richiama `add` con `1` e `2`; il risultato dovrebbe essere `3`. La [guida di Inspector](./03-GettingStarted/13-mcp-inspector/README.md) spiega lo strumento e l'avviso di sicurezza della versione 2.17.0.

   Se il pacchetto Inspector non è disponibile nel tuo registro, segui le [istruzioni per la compilazione dai sorgenti](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), quindi esegui questo comando dalla directory dell'esempio, sostituendo `<inspector-cli-path>` con il percorso della CLI compilata:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Prosegui con la lezione [sul primo server](./03-GettingStarted/01-first-server/README.md) e il [percorso di apprendimento](#your-learning-journey). Per usare un altro linguaggio, scegli un esempio di [calcolatrice](#basic-mcp-calculator-samples), ad esempio la [calcolatrice Python](./03-GettingStarted/samples/python/README.md).

## Versione MCP

Questo programma didattico è basato sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP usa versioni del protocollo basate sulla data; consulta [il versionamento delle specifiche](https://modelcontextprotocol.io/specification/versioning) e [Novità in MCP](./01-CoreConcepts/mcp-2026-07-28.md) per i dettagli.

La versione `2026-07-28` rimuove l'handshake e la `initialize` sessione del protocollo. Non si apre una sessione prima di chiamare uno strumento: ogni richiesta include la versione del protocollo e le funzionalità del client, e un client può chiamare `Mcp-Session-Id` per primo per scoprire le funzionalità supportate da un server. Le applicazioni possono comunque mantenere il proprio stato; semplicemente, MCP non richiede che il protocollo lo trasporti. Le lezioni che mantengono intenzionalmente il comportamento precedente sono contrassegnate come legacy. `server/discover` Stato corrente

## Al 4 dicembre 2026, le lezioni e gli esempi di prima parte nei moduli 00-12 sono basati su MCP

. I server, gli host e i provider esterni citati nelle lezioni potrebbero supportare altre revisioni. `2026-07-28`Controlli automatizzati

- **Il:** flusso di lavoro di convalida degli esempi [di](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([ha superato 60 processi il](../../.github/workflows/samples-ci.yml)) al commit `main` ; è stato saltato un processo condizionale. Include Rust, Java, JavaScript e TypeScript, .NET e Python. Alcuni processi sono suite di test condivise che coprono più esempi. Le modifiche successive vengono convalidate nelle rispettive richieste pull. `7977ad14`Cosa non dimostrano i controlli
- **Eseguono compilazioni e test offline. Non eseguono ogni frammento di codice delle lezioni né verificano provider di modelli o cloud in tempo reale, flussi di accesso o strumenti grafici. Controlla i prerequisiti di ogni lezione per individuare i passaggi che richiedono account o risorse personali.:** Dettagli e cronologia
- **Il:** registro delle modifiche [elenca le modifiche al programma didattico per data. Il](./changelog.md) rapporto di risoluzione [registra l'ambito della verifica e le lacune rimanenti, mentre il](./REMEDIATION_REPORT.md) rapporto di audit [è il riferimento storico del 2 dicembre.](./AUDIT_REPORT.md) Traduzioni
- **Solo i file inglesi vengono aggiornati manualmente. Le copie tradotte vengono generate e potrebbero non includere le modifiche inglesi più recenti.:** Il tuo percorso di apprendimento

## Segui queste fasi nell'ordine oppure usa la tabella del programma didattico per scegliere un argomento.

Comprendere

1. **Inizia con:** l'introduzione [e](./00-Introduction/README.md) i concetti fondamentali [Creare](./01-CoreConcepts/README.md).
2. **Crea un:** primo server [client](./03-GettingStarted/01-first-server/README.md), [e un](./03-GettingStarted/02-client/README.md)client LLM [. Poi esplora](./03-GettingStarted/03-llm-client/README.md)VS Code [stdio](./03-GettingStarted/04-vscode/README.md), [Streamable HTTP](./03-GettingStarted/05-stdio-server/README.md), [e](./03-GettingStarted/06-http-streaming/README.md)Inspector [. Facoltativamente, prova il](./03-GettingStarted/13-mcp-inspector/README.md)Foundry Toolkit [e altri](./03-GettingStarted/07-aitk/README.md) host MCP [Proteggere](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Approfondisci:** la sicurezza [l'autenticazione semplice](./02-Security/README.md), [OAuth](./03-GettingStarted/11-simple-auth/README.md), [e](./05-AdvancedTopics/mcp-oauth2-demo/README.md)Microsoft Entra ID [Applicare](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Esplora:** i test [la distribuzione](./03-GettingStarted/08-testing/README.md), [l'implementazione pratica](./03-GettingStarted/09-deployment/README.md), [le procedure consigliate](./04-PracticalImplementation/README.md), [e](./08-BestPractices/README.md)i casi di studio [Approfondire](./09-CaseStudy/README.md).
5. **Scegli tra i restanti:** argomenti avanzati [contributi della community](./05-AdvancedTopics/README.md), [lezioni sull'adozione anticipata](./06-CommunityContributions/README.md), [workshop](./07-LessonsfromEarlyAdoption/README.md), [laboratori sui database](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [e](./11-MCPServerHandsOnLabs/README.md)strumenti [. Facoltativamente, esplora](./12-tooling/README.md)l'uso avanzato del server [l'elicitation MRTR](./03-GettingStarted/10-advanced/README.md), [e](./05-AdvancedTopics/mcp-protocol-features/README.md)MCP Apps [Programma didattico completo](./03-GettingStarted/15-mcp-apps/README.md).

## I tempi sono stime indicative per la pianificazione, non durate misurate, ed escludono configurazione, download e provisioning del cloud. Gli indici servono per la navigazione e non sono lezioni aggiuntive con durata stimata.

Principiante **presuppone nessuna esperienza con MCP;** intermedio **presuppone che tu sappia creare uno strumento locale;** avanzato **presuppone che tu sappia proteggere e testare uno strumento. Ogni lezione collegata specifica i propri prerequisiti.** Modulo

| Argomento | Descrizione | Collegamento | Livello | Tempo stimato | Introduzione a MCP |
|--------|-------|-------------|------|-------|----------------|
| 00 | Panoramica del Model Context Protocol e della sua importanza nelle pipeline di IA | Leggi di più | [Principiante](./00-Introduction/README.md) | 20–40 min | Glossario MCP |
| 0.1 | Definizioni in linguaggio semplice di host, client, server, individuazione, autorizzazione e altri termini fondamentali | Glossario | [Principiante](./00-Introduction/glossary.md) | Riferimento | Spiegazione dei concetti fondamentali |
| 01 | Approfondimento dei concetti fondamentali di MCP | Leggi di più | [Principiante](./01-CoreConcepts/README.md) | 20–40 min | Novità in MCP |
| 1.1 | Protocollo senza stato, framework Extensions e funzionalità deprecate nella specifica attuale (2026-07-28) | Guida | [Principiante](./01-CoreConcepts/mcp-2026-07-28.md) | 20–40 min | Sicurezza in MCP |
| 02 | Minacce alla sicurezza e procedure consigliate; le checklist aziendali sono facoltative | Leggi di più | [Principiante](./02-Security/README.md) | 20–40 min | Autorizzazione CIMD e DCR |
| 2.1 | Confronto tra la registrazione CIMD preferita e il fallback DCR deprecato, usando un server MCP protetto | Esempio | [Avanzato](./02-Security/samples/cimd-dcr-auth/README.md) | 60–120 min | Introduzione a MCP |
| 03 | Configurazione dell'ambiente, server di base | client, integrazione/Leggi di più | [Principiante](./03-GettingStarted/README.md) | Navigazione | Primo server |
| 3.1 | Crea il tuo primo server MCP | Guida | [Principiante](./03-GettingStarted/01-first-server/README.md) | 45–90 min | Primo client |
| 3.2 | Sviluppa un client MCP di base | Guida | [Principiante](./03-GettingStarted/02-client/README.md) | 45–90 min | Client con LLM |
| 3.3 | Integra i modelli linguistici di grandi dimensioni | Guida | [Principiante](./03-GettingStarted/03-llm-client/README.md) | 45–90 min | Integrazione con VS Code |
| 3.4 | Usa i server MCP in VS Code | Guida | [Principiante](./03-GettingStarted/04-vscode/README.md) | 45–90 min | Server stdio |
| 3.5 | Crea server usando il trasporto stdio | Guida | [Principiante](./03-GettingStarted/05-stdio-server/README.md) | 45–90 min | Streaming HTTP |
| 3.6 | Implementa lo streaming HTTP in MCP | Guida | [Principiante](./03-GettingStarted/06-http-streaming/README.md) | 45–90 min | Microsoft Foundry Toolkit |
| 3.7 | Usa Microsoft Foundry Toolkit con MCP | Guida | [Principiante](./03-GettingStarted/07-aitk/README.md) | 45–90 min | Test |
| 3.8 | Testa l'implementazione del tuo server MCP | Guida | [Intermedio](./03-GettingStarted/08-testing/README.md) | 45–90 min | Distribuzione |
| 3.9 | Distribuisci server MCP in produzione | Guida | [Intermedio](./03-GettingStarted/09-deployment/README.md) | 60–120 min | Uso avanzato del server |
| 3.10 | Usa server avanzati per funzionalità avanzate e un'architettura migliorata | Guida | [Avanzato](./03-GettingStarted/10-advanced/README.md) | 60–120 min | Autenticazione semplice |
| 3.11 | Un capitolo che mostra l'autenticazione fin dall'inizio e il controllo degli accessi basato sui ruoli (RBAC) | Guida | [Intermedio](./03-GettingStarted/11-simple-auth/README.md) | 60–120 min | Host MCP |
| 3.12 | Configura Claude Desktop, Cursor, Cline e altri host MCP | Guida | [Principiante](./03-GettingStarted/12-mcp-hosts/README.md) | 45–90 min | MCP Inspector |
| 3.13 | Esegui il debug e testa i server MCP con lo strumento Inspector | Guida | [Principiante](./03-GettingStarted/13-mcp-inspector/README.md) | 30–45 min | Chiedi a un utente o a un modello |
| 3.14 | spostato (Mantenuto per i vecchi segnalibri: chiedi a un utente in 3.18, chiedi a un modello in 5.6 o 3.3) | Dove andare ora | [Riferimento](./03-GettingStarted/14-sampling/README.md) | 5 min | MCP Apps |
| 3.15 | Crea MCP Apps | Guida | [Avanzato](./03-GettingStarted/15-mcp-apps/README.md) | 60–120 min | Cos'è Foundry Toolbox? |
| 3.16 | Facoltativo – è necessario il cloud | **Elenca gli strumenti in un toolbox di Microsoft Foundry con MCP Inspector e Python; è necessario Azure.** risorse a pagamento (Guida) | [Intermedio](./03-GettingStarted/16-foundry-toolbox/README.md) | 30–45 min | ? |
| 3.17 | Richieste senza stato e handle espliciti | Discovery, metadati, carrelli associati al chiamante e due repliche dietro un routing round-robin; Python, TypeScript, C#, oltre alle versioni Java e Rust dello scambio principale | [Guida](./03-GettingStarted/17-stateless-core/README.md) | Intermedio | 45–60 min |
| 3.18 | Input utente su più round trip | Elicitazione, consenso esplicito, stato di continuazione protetto e nuovi tentativi sicuri; la modalità URL pone domande nel browser senza esporre le credenziali; Python, TypeScript, C#, oltre a un client Java equivalente per la modalità URL | [Guida](./03-GettingStarted/18-multi-round-trip/README.md) | Intermedio | 45–60 min |
| 3.19 | Sottoscrizioni ed eventi di modifica | Ascoltare le modifiche, confermare la ricezione, filtrare, riascoltare dopo l'interruzione di uno stream e deduplicare i nuovi tentativi con una chiave operazione; Python | [Guida](./03-GettingStarted/19-subscriptions/README.md) | Intermedio | 30–45 min |
| 3.20 | Migrare un peer di novembre | Esaminare peer vecchi e nuovi, eseguire il fallback solo quando consentito e mai in caso di errore di autorizzazione, e dimostrare quale revisione è stata eseguita con una traccia wire; laboratorio Python con schede di migrazione per Python, TypeScript, C#, Java e Rust | [Guida](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Avanzato | 60–75 min |
| 04 | Implementazione pratica | SDK, debug, test, modelli di prompt riutilizzabili | [Scopri di più](./04-PracticalImplementation/README.md) | Intermedio | 60–120 min |
| 4.1 | Paginazione | Gestire grandi insiemi di risultati con la paginazione basata su cursore | [Guida](./04-PracticalImplementation/pagination/README.md) | Intermedio | 45–90 min |
| 4.2 | Caching | Memorizzare nella cache un catalogo senza condividere i dati di un tenant: `ttlMs`, `cacheScope`cache private per contesto di autorizzazione e invalidazione in caso di modifica | [Guida](./04-PracticalImplementation/caching/README.md) | Intermedio | 30–45 min |
| 05 | Argomenti avanzati in MCP | IA multimodale, scalabilità, uso aziendale | [Scopri di più](./05-AdvancedTopics/README.md) | Avanzato | Navigazione |
| 5.1 | Integrazione con Azure | Integrazione di MCP con Azure | [Guida](./05-AdvancedTopics/mcp-integration/README.md) | Avanzato | 60–120 min |
| 5.2 | Multimodalità | Lavorare con più modalità | [Guida](./05-AdvancedTopics/mcp-multi-modality/README.md) | Avanzato | 60–120 min |
| 5.3 | Demo OAuth2 | Implementare l'autenticazione OAuth2 | [Guida](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Intermedio | 60–120 min |
| 5.4 | Contesto esplicito | Usare argomenti, URI di risorse e handle generati dal server; Roots legacy è deprecato in MCP `2026-07-28` | [Guida](./05-AdvancedTopics/mcp-root-contexts/README.md) | Avanzato | 60–120 min |
| 5.5 | Routing | Strategie di routing MCP | [Guida](./05-AdvancedTopics/mcp-routing/README.md) | Avanzato | 60–120 min |
| 5.6 | Chiamare direttamente un modello | Generare contenuti direttamente con un provider di modelli, con limiti di costo e consenso separato; Sampling legacy è deprecato in MCP `2026-07-28` | [Guida](./05-AdvancedTopics/mcp-sampling/README.md) | Avanzato | 60–120 min |
| 5.7 | Scalabilità | Scalare le implementazioni MCP | [Guida](./05-AdvancedTopics/mcp-scaling/README.md) | Avanzato | 60–120 min |
| 5.8 | Sicurezza | Considerazioni avanzate sulla sicurezza | [Guida](./05-AdvancedTopics/mcp-security/README.md) | Avanzato | 60–120 min |
| 5.9 | Ricerca sul web | Implementare funzionalità di ricerca sul web | [Guida](./05-AdvancedTopics/web-search-mcp/README.md) | Avanzato | 60–120 min |
| 5.10 | Streaming in tempo reale | Creare funzionalità di streaming in tempo reale | [Guida](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Avanzato | 60–120 min |
| 5.11 | Ricerca in tempo reale | Implementare la ricerca in tempo reale | [Guida](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Avanzato | 60–120 min |
| 5.12 | Autenticazione Entra ID | Autenticazione con Microsoft Entra ID | [Guida](./05-AdvancedTopics/mcp-security-entra/README.md) | Intermedio | 60–120 min |
| 5.13 | Integrazione con Foundry | Integrare con Microsoft Foundry | [Guida](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Avanzato | 60–120 min |
| 5.14 | Progettazione del contesto | Tecniche per una progettazione efficace del contesto | [Guida](./05-AdvancedTopics/mcp-contextengineering/README.md) | Avanzato | 60–120 min |
| 5.15 | Trasporto MCP personalizzato | Implementazioni di trasporto personalizzate | [Guida](./05-AdvancedTopics/mcp-transport/README.md) | Avanzato | 60–120 min |
| 5.16 | Funzionalità del protocollo | Notifiche di avanzamento, annullamento, modelli di risorse | [Guida](./05-AdvancedTopics/mcp-protocol-features/README.md) | Avanzato | 60–120 min |
| 5.17 | Ragionamento multi-agente avversariale | Due agenti sostengono tesi opposte usando strumenti MCP condivisi, con valutazione da parte di un agente giudice | [Guida](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Avanzato | 60–120 min |
| 5.18 | Agente ospitato con Foundry Toolbox | **Facoltativo – è necessario il cloud.** Agente ospitato Python o .NET che usa una toolbox Foundry, con controllo di approvazione lato chiamante, blocco della versione e ricerca degli strumenti; richiede Azure (risorse a pagamento) | [Guida](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Avanzato | 60–90 min |
| 5.19 | Estensioni beta | **Elettivo.** Confrontare Skills, Server Cards ed Events per fase del ciclo di vita; eseguire una fixture Events locale in modalità poll | [Guida](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Avanzato | 45–60 min |
| 5.20 | Estensione Tasks | Restituire un'attività, non una promessa: aderire, eseguire polling, fornire input, annullare e riprendere dopo un riavvio (Estensione beta); Python, C# | [Guida](./05-AdvancedTopics/mcp-tasks/README.md) | Avanzato | 60–75 min |
| 5.21 | Policy del gateway | Autorizzare la richiesta effettivamente inoltrata dal gateway: verificare il routing e `Mcp-Param-*` gli header rispetto al body, autorizzare in base al token, elevare gli scope, propagare il contesto di traccia W3C e ritentare in sicurezza le scritture perse; Python, TypeScript; policy APIM facoltativa | [Guida](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Avanzato | 75–90 min |
| 5.22 | Autenticazione aziendale (elettivo) | Chi ha emesso questo token e per chi? Confrontare la delega utente, le credenziali client (M2M) e lo scambio Enterprise-Managed Authorization ID-JAG per emittente e destinatario, solo con emittenti locali; Python, TypeScript | [Guida](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Avanzato | 60–90 min |
| 06 | Contributi della community | Come contribuire all'ecosistema MCP | [Guida](./06-CommunityContributions/README.md) | Intermedio | 20–40 min |
| 6.1 | La discovery non equivale alla fiducia | Convalidare una voce del registro, fissare le definizioni degli strumenti e mantenere la discovery separata dalle autorizzazioni | [Guida](./06-CommunityContributions/discover-vs-trust/README.md) | Intermedio | 45–60 min |
| 07 | Lezioni dalle prime adozioni | Storie di implementazioni reali | [Guida](./07-LessonsfromEarlyAdoption/README.md) | Intermedio | 20–40 min |
| 7.1 | Server MCP Microsoft | Esplorare esempi di server MCP Microsoft | [Guida](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Intermedio | 20–40 min |
| 08 | Procedure consigliate per MCP | Prestazioni, tolleranza ai guasti, resilienza | [Guida](./08-BestPractices/README.md) | Intermedio | 20–40 min |
| 8.1 | Sidecar per l'affidabilità | Esplorare i pattern di affidabilità | [Guida](./08-BestPractices/reliability-sidecars/README.md) | Intermedio | 60–120 min |
| 8.2 | Progettazione degli strumenti | Progettare strumenti che un modello possa scegliere e di cui un client possa fidarsi: risultati strutturati, limiti dello schema, definizioni fissate | [Guida](./08-BestPractices/tool-design/README.md) | Intermedio | 60–90 min |
| 09 | Casi di studio MCP | Esempi di implementazione pratica | [Guida](./09-CaseStudy/README.md) | Intermedio | 20–40 min |
| 9.1 | Caso di studio MCP sulla documentazione | Esplorare uno scenario con un server di documentazione | [Guida](./09-CaseStudy/docs-mcp/README.md) | Intermedio | 45–90 min |
| 10 | Workshop pratico | Creare un server MCP con Microsoft Foundry Toolkit | [Workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Intermedio | Navigazione |
| 10.1 | Modelli e agenti | Esplorare modelli e agenti | [Laboratorio 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Intermedio | 45–90 min |
| 10.2 | Agente browser | Collegare un agente browser | [Laboratorio 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Intermedio | 45–90 min |
| 10.3 | Server meteo | Creare un server meteo | [Laboratorio 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Intermedio | 45–90 min |
| 10.4 | Flusso di lavoro di sviluppo | Automatizzare un flusso di lavoro Git e dell'editor | [Laboratorio 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Intermedio | 45–90 min |
| 11 | Integrazione del database con un server MCP | Percorso formativo pratico completo di 13 laboratori per l'integrazione con PostgreSQL | [Laboratori](./11-MCPServerHandsOnLabs/README.md) | Avanzato | Navigazione |
| 11.1 | Introduzione | Panoramica di MCP con integrazione del database e caso d'uso di analisi retail | [Laboratorio 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Avanzato | 45–90 min ciascuno |
| 11.2 | Architettura di base | Comprendere l'architettura dei server MCP, i livelli del database e i pattern di sicurezza | [Laboratorio 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Avanzato | 45–90 min ciascuno |
| 11.3 | Sicurezza e multi-tenancy | Sicurezza a livello di riga, autenticazione e accesso ai dati multi-tenant | [Laboratorio 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Avanzato | 45–90 min ciascuno |
| 11.4 | Configurazione dell'ambiente | Configurare l'ambiente di sviluppo, Docker e le risorse Azure | [Laboratorio 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Avanzato | 45–90 min ciascuno |
| 11.5 | Progettazione del database | Configurazione di PostgreSQL, progettazione dello schema retail e dati di esempio | [Laboratorio 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Avanzato | 45–90 min ciascuno |
| 11.6 | Implementazione del server MCP | Creare un server con integrazione del database | [Laboratorio 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Avanzato | 45–90 min ciascuno |
| 11.7 | Sviluppo degli strumenti | Creare strumenti per interrogare il database e ispezionare lo schema | [Laboratorio 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Avanzato | 45–90 min ciascuno |
| 11.8 | Ricerca semantica | Implementare embedding vettoriali con Azure OpenAI e pgvector | [Laboratorio 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Avanzato | 45–90 min ciascuno |
| 11.9 | Test e debug | Strategie di test, strumenti di debug e approcci di convalida | [Laboratorio 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Avanzato | 45–90 min ciascuno |
| 11.10 | Integrazione con VS Code | Configurare l'integrazione MCP di VS Code e l'uso della chat IA | [Laboratorio 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Avanzato | 45–90 min ciascuno |
| 11.11 | Strategie di distribuzione | Distribuzione con Docker, Azure Container Apps e considerazioni sulla scalabilità | [Laboratorio 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Avanzato | 45–90 min ciascuno |
| 11.11a | Due repliche reali | **Elettivo.** Eseguire la stessa chiamata su due processi replica con un archivio condiviso, riavviarne uno, ritentare in sicurezza e correlare le tracce; modello Azure facoltativo con budget limitato | [Guida](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Avanzato | 45–60 min |
| 11.12 | Monitoraggio | Application Insights, registrazione, monitoraggio delle prestazioni | [Laboratorio 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Avanzato | 45–90 min ciascuno |
| 11.13 | Procedure consigliate | Ottimizzazione delle prestazioni, rafforzamento della sicurezza e suggerimenti per la produzione | [Laboratorio 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Avanzato | 45–90 min ciascuno |
| 12 | Strumenti | Collegare i server MCP alle applicazioni host | [Guida](./12-tooling/README.md) | Intermedio | 20–40 min |
| 12.1 | App Copilot | Usare server MCP nell'app Copilot | [Guida](./12-tooling/01-copilot-app/README.md) | Intermedio | 45–90 min |

## Progetti di codice di esempio

Scegli un esempio di calcolatrice per iniziare, poi esplora le implementazioni pratiche.

### Esempi di base di calcolatrici MCP

| Linguaggio | Descrizione | Link |
|----------|-------------|------|
| C# | Esempio di server MCP | [Visualizza il codice](./03-GettingStarted/samples/csharp/README.md) |
| Java | Calcolatrice MCP | [Visualizza il codice](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | Demo MCP | [Visualizza il codice](./03-GettingStarted/samples/javascript/README.md) |
| Python | Server MCP | [Visualizza il codice](./03-GettingStarted/samples/python/README.md) |
| TypeScript | Esempio MCP | [Visualizza il codice](./03-GettingStarted/samples/typescript/README.md) |
| Rust | Esempio MCP | [Visualizza il codice](./03-GettingStarted/samples/rust/README.md) |

### Implementazioni MCP avanzate

| Linguaggio | Descrizione | Collegamento |
|----------|-------------|------|
| C# | Esempio avanzato | [Visualizza il codice](./04-PracticalImplementation/samples/csharp/README.md) |
| Java con Spring | Esempio di app containerizzata | [Visualizza il codice](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Esempio avanzato | [Visualizza il codice](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Implementazione complessa | [Visualizza il codice](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Esempio di container | [Visualizza il codice](./04-PracticalImplementation/samples/typescript/README.md) |

## Nozioni di base essenziali

MCP è un protocollo: un insieme condiviso di regole per lo scambio di informazioni. Un **host** è un'applicazione che gestisce le interazioni con un modello e crea un **client** MCP per ogni **server** MCP a cui si connette. Ogni client comunica con un solo server. I server espongono funzionalità come strumenti, risorse e prompt. Il modello stesso non è il client MCP.

## Aiuto e risorse

- Usa la [guida allo studio](./study_guide.md) per una mappa visiva e percorsi di apprendimento consigliati, il [glossario](./00-Introduction/glossary.md) per i termini meno familiari e il [changelog](./changelog.md) per gli aggiornamenti del programma.
- Unisciti al [Discord di Microsoft Foundry](https://discord.gg/nTYy5BXMWG) per discutere di MCP oppure visita il [forum per sviluppatori di Microsoft Foundry](https://aka.ms/foundry/forum) per inviare feedback sul prodotto e segnalare errori.
- Esplora la [documentazione di MCP](https://modelcontextprotocol.io/) e la [community MCP](https://modelcontextprotocol.io/community/communication).

### Supporto multilingue

#### Traduzioni curate con [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabo](../ar/README.md) | [Bengalese](../bn/README.md) | [Bulgaro](../bg/README.md) | [Birmano (Myanmar)](../my/README.md) | [Cinese (Semplificato)](../zh-CN/README.md) | [Cinese (Tradizionale, Hong Kong)](../zh-HK/README.md) | [Cinese (Tradizionale, Macao)](../zh-MO/README.md) | [Cinese (Tradizionale, Taiwan)](../zh-TW/README.md) | [Croato](../hr/README.md) | [Ceco](../cs/README.md) | [Danese](../da/README.md) | [Olandese](../nl/README.md) | [Estone](../et/README.md) | [Finlandese](../fi/README.md) | [Francese](../fr/README.md) | [Tedesco](../de/README.md) | [Greco](../el/README.md) | [Ebraico](../he/README.md) | [Hindi](../hi/README.md) | [Ungherese](../hu/README.md) | [Indonesiano](../id/README.md) | [Italiano](./README.md) | [Giapponese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Coreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malese](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalese](../ne/README.md) | [Pidgin nigeriano](../pcm/README.md) | [Norvegese](../no/README.md) | [Persiano (Farsi)](../fa/README.md) | [Polacco](../pl/README.md) | [Portoghese (Brasile)](../pt-BR/README.md) | [Portoghese (Portogallo)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumeno](../ro/README.md) | [Russo](../ru/README.md) | [Serbo (Cirillico)](../sr/README.md) | [Slovacco](../sk/README.md) | [Sloveno](../sl/README.md) | [Spagnolo](../es/README.md) | [Swahili](../sw/README.md) | [Svedese](../sv/README.md) | [Tagalog (Filippino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thailandese](../th/README.md) | [Turco](../tr/README.md) | [Ucraino](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamita](../vi/README.md)

> **Preferisci clonare il repository localmente??**
>
> Questo repository include traduzioni in oltre 50 lingue, che aumentano notevolmente le dimensioni del download. Per clonarlo senza le traduzioni, usa lo sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> In questo modo avrai tutto ciò che serve per completare il corso, con un download molto più rapido.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Contribuire alla community di apprendimento

Questo programma diventa sempre più valido grazie ai contributi di studenti come te! Che tu corregga un refuso, suggerisca una spiegazione più chiara o aggiunga un nuovo esempio, il tuo contributo aiuta altri principianti ad avere successo.

Ringraziamo il Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) per aver contribuito con esempi di codice.

La procedura di contribuzione è pensata per essere accogliente e offrire supporto. La maggior parte dei contributi richiede un Contributor License Agreement (CLA), ma gli strumenti automatizzati ti guideranno agevolmente nel processo.

## 📜 Apprendimento open source

L'intero programma è disponibile con licenza MIT [LICENZA](../../LICENSE), il che significa che puoi usarlo, modificarlo e condividerlo liberamente. Questo sostiene la nostra missione di rendere le conoscenze su MCP accessibili agli sviluppatori di tutto il mondo.
## 🤝 Linee guida per i contributi

Questo progetto accoglie contributi e suggerimenti. La maggior parte dei contributi richiede di accettare un
Contributor License Agreement (CLA) in cui dichiari di avere il diritto di concederci, e di concederci effettivamente,
i diritti di utilizzo del tuo contributo. Per i dettagli, visita <https://cla.opensource.microsoft.com>.

Quando invii una pull request, un bot CLA determinerà automaticamente se devi fornire
un CLA e contrassegnerà la PR di conseguenza (ad esempio con un controllo di stato o un commento). Ti basterà seguire le istruzioni
fornite dal bot. Dovrai farlo una sola volta per tutti i repository che usano il nostro CLA.

Questo progetto ha adottato il [Codice di condotta Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/).
Per ulteriori informazioni, consulta le [FAQ sul Codice di condotta](https://opensource.microsoft.com/codeofconduct/faq/) oppure
contatta [opencode@microsoft.com](mailto:opencode@microsoft.com) per qualsiasi altra domanda o commento.

---

*Pronto a iniziare il tuo percorso con MCP? Comincia con [Modulo 00 - Introduzione a MCP](./00-Introduction/README.md) e muovi i primi passi nel mondo dello sviluppo con il Model Context Protocol!*



## 🎒 Altri corsi
Il nostro team realizza altri corsi! Scopri:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j per principianti](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js per principianti](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain per principianti](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenti
[![AZD per principianti](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA Edge per principianti](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP per principianti](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agenti IA per principianti](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serie sull'IA generativa
[![IA generativa per principianti](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA generativa (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![IA generativa (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![IA generativa (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Apprendimento di base
[![Apprendimento automatico per principianti](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Data Science per principianti](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![IA per principianti](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Sicurezza informatica per principianti](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Sviluppo web per principianti](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT per principianti](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Sviluppo XR per principianti](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serie Copilot
[![Copilot per la programmazione in coppia con l'IA](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot per C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Avventura Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->