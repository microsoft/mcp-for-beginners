# Distribuire server MCP

Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Intermedio. **Stima della durata:** 60–120 minuti, esclusa la configurazione
e il provisioning. **Prerequisito:** [Test](../08-testing/README.md) e la fase di
sicurezza descritta nel [percorso di apprendimento](../README.md#your-learning-path).

**Percorso:** [Precedente: Test](../08-testing/README.md) |
[Successivo: Implementazione pratica](../../04-PracticalImplementation/README.md).

Prepara un pacchetto del server MCP attuale prima di scegliere una piattaforma di hosting. Un aggiornamento
del solo pacchetto non basta: i client distribuiti devono usare il rilevamento moderno e
inviare metadati delle richieste e intestazioni di routing HTTP a ogni chiamata.

## Obiettivi di apprendimento

- Scegliere tra un sottoprocesso locale e un servizio di rete.
- Creare un pacchetto containerizzato del server attuale incluso nel repository.
- Individuare i controlli di autorizzazione e di rete necessari prima della distribuzione sul cloud.

## Sottoprocessi locali

Un host stdio avvia direttamente il server. Compila prima il
[primo server TypeScript](../01-first-server/solution/typescript/README.md)
con Node.js 26.14.0 LTS:
Esegui questi comandi da `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Configura l'host per avviare `node` con il percorso assoluto di `build/index.js`.
Usa un host che supporti `2026-07-28`; i client personalizzati devono fissare quella revisione.
Non inviare la diagnostica di avvio a stdout.

## Container HTTP locali

Usa il [calcolatore Java](../samples/java/calculator/README.md),
incluso nel repository, che implementa MCP moderno anziché un server meteo legacy non correlato.
Il suo Dockerfile viene compilato con Java 25 e Maven 3.9.16.

Da `03-GettingStarted/samples/java/calculator`, esegui:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

L'override dell'indirizzo consente al servizio di ricevere traffico **all'interno del container**.
La porta host rimane accessibile solo tramite loopback. Non modificare l'associazione della porta host per
`0.0.0.0` né esporla su Internet: questo calcolatore locale non è un servizio remoto
autenticato.

Connetti Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Il moderno Streamable HTTP usa richieste POST autonome, non `/sse`,
`initialize`, ID di sessione o uno stream GET di notifiche autonomo. L'SDK
imposta `MCP-Protocol-Version`, `Mcp-Method`e, per le operazioni denominate,
`Mcp-Name`, in modo coerente con il corpo JSON-RPC.

## Distribuzione sul cloud

I servizi container, Kubernetes e le piattaforme serverless idonee possono ospitare
lo stesso protocollo. Prima di esporre questo esempio locale, implementa e verifica:

1. HTTPS e autorizzazione conformi agli
   [attuali requisiti di autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Policy esatte per Host e Origin attendibili per l'endpoint distribuito.
1. Archiviazione dei segreti, convalida dell'audience dei token e autorizzazione per ogni operazione.
1. Limiti delle richieste, annullamento, timeout, probe di integrità e logging su stderr o tramite telemetria.
1. Archiviazione durevole condivisa per gli handle applicativi espliciti, quando necessario, con
   associazione al chiamante, scadenza e autorizzazione per ogni operazione.

Non usare le sessioni del protocollo come identità o autorizzazione. Configura il
client per l'endpoint `/mcp` distribuito e verifica il rilevamento, ogni
strumento esposto, il rifiuto delle intestazioni di routing e l'errore per versione non supportata `-32022`.

**Limiti della convalida:** I test locali del protocollo Java vengono eseguiti senza risorse cloud.
La creazione dell'immagine Docker, il provisioning della piattaforma, l'ingresso pubblico e
l'autorizzazione cloud effettiva devono comunque essere verificati nel tuo ambiente.
Questo esercizio non prevede distribuzioni sul cloud né la creazione di risorse a pagamento.

## Risoluzione dei problemi

Se il container locale non si avvia, controlla l'output di Docker e verifica se la porta
8080 è già in uso. Se Inspector non riesce a connettersi, controlla che il container
sia in esecuzione e che la porta host sia associata a loopback.

## Verifica la comprensione

1. Perché nell'esempio del container la porta host viene associata a `127.0.0.1`?
2. Una sessione del protocollo MCP è un meccanismo di autenticazione?

L'associazione a loopback limita l'accesso da altri host. Le sessioni del protocollo non sono
un meccanismo di autenticazione; applica invece l'autorizzazione a ogni operazione.

## Riepilogo

Esegui i server locali con esposizione limitata e verifica i controlli del trasporto e
dell'autorizzazione prima di distribuire un server per l'accesso remoto.

## Risorse aggiuntive

- [Panoramica di Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [Requisiti del trasporto MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Best practice per la sicurezza MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Prossimi passi

Continua con [l'implementazione pratica](../../04-PracticalImplementation/README.md).
Per un approfondimento facoltativo, esplora gli [argomenti avanzati sui server](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->