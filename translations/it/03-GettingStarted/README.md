# Per iniziare

Questa lezione è basata su [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Crea il tuo primo server MCP](../../../translated_images/it/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Fai clic sull’immagine qui sopra per guardare il video di questa lezione)_

## Il tuo percorso di apprendimento

Completa prima [i concetti fondamentali](../01-CoreConcepts/README.md). Poi segui queste
lezioni in ordine. Un **server** espone strumenti o dati; un **client** si connette
a esso. Un modello linguistico di grandi dimensioni (LLM) è facoltativo per le prime due lezioni.
Stdio indica input e output standard: i flussi che un host usa per scambiare
messaggi con un processo server locale.

1. [Crea il tuo primo server](01-first-server/README.md).
2. [Crea un client](02-client/README.md).
3. [Aggiungi un LLM al tuo client](03-llm-client/README.md).
4. [Usa un server in Visual Studio Code](04-vscode/README.md).
5. [Usa il trasporto stdio locale](05-stdio-server/README.md).
6. [Usa Streamable HTTP](06-http-streaming/README.md).
7. [Esamina ed esegui il debug di un server](13-mcp-inspector/README.md).

Poi approfondisci [la sicurezza MCP](../02-Security/README.md), poi
[l’autenticazione semplice](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md), e
[la sicurezza di Microsoft Entra](../05-AdvancedTopics/mcp-security-entra/README.md).
Torna qui per [i test](08-testing/README.md) e il
[deployment](09-deployment/README.md), poi continua con
[l’implementazione pratica](../04-PracticalImplementation/README.md).

### Percorsi facoltativi

Esplora [Microsoft Foundry Toolkit](07-aitk/README.md) oppure
[altri host MCP](12-mcp-hosts/README.md) dopo aver avviato un server locale.
Dopo il percorso fondamentale, prova [l’uso avanzato dei server](10-advanced/README.md),
[le richieste senza stato e gli handle espliciti](17-stateless-core/README.md),
[l’input utente con più round trip](18-multi-round-trip/README.md) (inclusi
la modalità URL: fai una richiesta nel browser senza esporre le credenziali),
[le sottoscrizioni e gli eventi di modifica](19-subscriptions/README.md),
[migrare un peer di novembre e dimostrare quale protocollo è stato eseguito](20-migrate-legacy-peer/README.md), oppure
[MCP Apps](15-mcp-apps/README.md). Questi argomenti vanno oltre il percorso per principianti.

Le demo autonome di Sampling sono state rimosse. Vedi
[dove è stata spostata la lezione 3.14](14-sampling/README.md): chiedi a un utente nella 3.18 oppure chiama
direttamente un modello nella 5.6.

**Facoltativo – è richiesto il cloud:** [Che cos’è Foundry Toolbox?](16-foundry-toolbox/README.md)
elenca gli strumenti in un toolbox di Microsoft Foundry. Richiede risorse Azure (a pagamento)
e non fa parte del percorso gratuito per principianti.

Il Model Context Protocol (MCP) è un protocollo aperto che standardizza il modo in cui le applicazioni forniscono contesto agli LLM. Pensa a MCP come a una porta USB-C per le applicazioni di IA: offre un modo standardizzato per connettere i modelli di IA a diverse origini dati e strumenti.

## Obiettivi di apprendimento

Al termine di questa lezione, sarai in grado di:

- Configurare ambienti di sviluppo MCP in C#, Java, Python, TypeScript e JavaScript
- Creare e distribuire server MCP di base con funzionalità personalizzate (risorse, prompt e strumenti)
- Creare applicazioni host che si connettono ai server MCP
- Testare ed eseguire il debug delle implementazioni MCP
- Comprendere i problemi di configurazione più comuni e le relative soluzioni
- Connettere le implementazioni MCP ai servizi LLM più diffusi

## Configurazione dell’ambiente MCP

Prima di iniziare a lavorare con MCP, è importante preparare l’ambiente di sviluppo e comprendere il flusso di lavoro di base. Questa sezione ti guiderà attraverso i passaggi iniziali di configurazione per assicurarti di iniziare con MCP senza difficoltà.

### Prerequisiti

Prima di iniziare a sviluppare con MCP, assicurati di avere:

- **Ambiente di sviluppo**: Per il linguaggio scelto (C#, Java, Python, TypeScript o JavaScript)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm o qualsiasi editor di codice moderno
- **Gestori di pacchetti**: NuGet, Maven/Gradle, pip o npm/yarn
- **Chiavi API**: Solo per gli esempi che chiamano un servizio di IA esterno; il primo
  server e client locali non ne hanno bisogno. Non inserire le chiavi nel controllo del codice sorgente.


### SDK ufficiali

Nei prossimi capitoli vedrai soluzioni create con Python, TypeScript,
Java e .NET. Ecco gli SDK ufficiali.

Il supporto SDK per MCP `2026-07-28` viene distribuito in modo indipendente per ciascun linguaggio.
Prima di eseguire un esempio, controlla la versione del pacchetto e le note di rilascio dell’SDK
per verificare quali revisioni del protocollo sono supportate. Consulta l’
[elenco ufficiale degli SDK](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Gestito in collaborazione con Microsoft
- [SDK Java](https://github.com/modelcontextprotocol/java-sdk) - Gestito in collaborazione con Spring AI
- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - L’implementazione ufficiale di TypeScript
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk) - L’implementazione ufficiale di Python (`MCPServer`, denominato `FastMCP` prima di SDK 2.x)
- [SDK Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - L’implementazione ufficiale di Kotlin
- [SDK Swift](https://github.com/modelcontextprotocol/swift-sdk) - Gestito in collaborazione con Loopwork AI
- [SDK Rust](https://github.com/modelcontextprotocol/rust-sdk) - L’implementazione ufficiale di Rust
- [SDK Go](https://github.com/modelcontextprotocol/go-sdk) - L’implementazione ufficiale di Go

## Verifica ciò che hai imparato

1. Qual è la differenza tra un client MCP e un server MCP?
2. Quale trasporto avvia un server locale come sottoprocesso?
3. Cosa dovresti approfondire prima di esporre un server ad altri utenti?

Un client MCP si connette a un server, che espone funzionalità come gli strumenti.
Il trasporto stdio usa un sottoprocesso locale. Approfondisci la fase dedicata alla sicurezza prima di
rendere disponibile un server ad altri.

## Concetti chiave

- La configurazione di un ambiente di sviluppo MCP è semplice grazie agli SDK specifici per ogni linguaggio
- La creazione di server MCP comporta la creazione e la registrazione di strumenti con schemi chiari
- I client MCP si connettono ai server e ai modelli per sfruttare funzionalità estese
- Il test e il debug sono essenziali per realizzare implementazioni MCP affidabili
- Le opzioni di deployment spaziano dallo sviluppo locale alle soluzioni basate sul cloud

## Esercitazioni

Abbiamo una serie di esempi che integra gli esercizi che troverai in tutti i capitoli di questa sezione. Inoltre, ogni capitolo include esercizi e compiti specifici.

- [Calcolatrice Java](./samples/java/calculator/README.md)
- [Calcolatrice .NET](./samples/csharp/README.md)
- [Calcolatrice JavaScript](./samples/javascript/README.md)
- [Calcolatrice TypeScript](./samples/typescript/README.md)
- [Calcolatrice Python](./samples/python/README.md)

## Risorse aggiuntive

- [Crea agenti con Model Context Protocol in Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## E adesso?

Inizia con la prima lezione: [Creare il tuo primo server MCP](01-first-server/README.md)

Dopo Inspector, segui le fasi dedicate alla sicurezza e ai test nel
[tuo percorso di apprendimento](#your-learning-path) prima di continuare con il Modulo 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->