# Argomenti avanzati di MCP

Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gli esempi Python usano **3.13.17** e l’SDK ufficiale `mcp` SDK **2.3.0**.
L’esempio OAuth usa Java **25.0.5.1+2**, Spring AI **2.1.0**, e MCP Java
SDK **2.2.0**. Vedi [esempi eseguibili](./samples/README.md) per tutte le versioni dei provider
e [configurazione OAuth](./mcp-oauth2-demo/README.md) per le versioni di Maven e Spring Boot.

[![MCP avanzato: agenti IA sicuri, scalabili e multimodali](../../../translated_images/it/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Seleziona l’immagine per guardare il video della lezione.

Esplora l’integrazione multimodale, la scalabilità, la sicurezza e l’integrazione
aziendale nel Model Context Protocol (MCP) .

## Dove si inserisce questo modulo

La numerazione dei moduli non indica l’ordine in cui leggere tutte le lezioni. Torna a questo
indice in due momenti del percorso guidato:

1. **Fase 3: autorizzazione.** Completa [il modulo 02 sulla sicurezza](../02-Security/README.md)
   e [l’autenticazione semplice](../03-GettingStarted/11-simple-auth/README.md).
   Poi segui [OAuth](./mcp-oauth2-demo/README.md) e
   [Microsoft Entra ID](./mcp-security-entra/README.md), in quest’ordine. Poi torna
   ai test [e alla distribuzione](../03-GettingStarted/08-testing/README.md) .
2. **Fase 5: argomenti avanzati.** Dopo [il modulo 09](../09-CaseStudy/README.md),
   torna qui e scegli le altre lezioni in base ai tuoi obiettivi. Inizia con
   [l’integrazione](./mcp-integration/README.md), oppure scegli un argomento dalla tabella.

Le lezioni su OAuth ed Entra sono di livello intermedio; le altre sono avanzate.
Prevedi circa **60–120 minuti per lezione**, senza includere configurazione, download
e provisioning cloud. L’indice serve per orientarsi, non indica la durata delle lezioni.

## Panoramica

Usa gli esempi locali per imparare il comportamento del protocollo, quindi valuta separatamente identità,
disponibilità del servizio e capacità prima della distribuzione.

Le lezioni eseguibili usano il rilevamento moderno e metadati per ogni richiesta, senza handshake di
inizializzazione né sessione di protocollo. Gli esempi deprecati di Roots e Sampling
sono stati sostituiti da un contesto esplicito e chiamate dirette ai provider.
Tasks è un’estensione facoltativa, non una funzionalità sperimentale di base.
Una richiesta con più round trip (MRTR) consente a un server di chiedere input aggiuntivo e al
client di ripetere l’operazione con la risposta.

## Obiettivi didattici

Al termine di questa lezione, sarai in grado di:

- Implementare funzionalità multimodali nei framework MCP
- Progettare architetture MCP scalabili per scenari con elevata domanda
- Applicare le best practice di sicurezza in linea con i principi di sicurezza di MCP
- Integrare MCP con sistemi e framework IA aziendali
- Ottimizzare le prestazioni e l’affidabilità negli ambienti di produzione

## Lezioni e progetti di esempio

| Collegamento | Titolo | Descrizione |
| ------ | ------- | ------------- |
| [5.1 Integrazione con Azure](./mcp-integration/README.md) | Integrare con Azure | Scopri come integrare il tuo server MCP in Azure |
| [5.2 Esempio multimodale](./mcp-multi-modality/README.md) | Esempi MCP multimodali | Esempi di audio, immagini e risposte multimodali |
| [5.3 Esempio OAuth2 per MCP](./mcp-oauth2-demo/README.md) | Demo OAuth2 | Autorizzazione locale associata alle risorse e strumenti MCP reali; la distribuzione in Azure richiede configurazione e convalida separate. |
| [5.4 Contesto esplicito](./mcp-root-contexts/README.md) | Contesto esplicito | Trasmettere il contesto tramite argomenti, URI di risorse e handle autorizzati generati dal server |
| [5.5 Routing](./mcp-routing/README.md) | Routing | Scopri i diversi tipi di routing |
| [5.6 Chiamare direttamente un modello](./mcp-sampling/README.md) | Chiamare direttamente un modello | Sostituire Sampling, ormai deprecato, con chiamate ai provider limitate e configurate esplicitamente |
| [5.7 Scalabilità](./mcp-scaling/README.md) | Scalabilità | Scopri la scalabilità |
| [5.8 Sicurezza](./mcp-security/README.md) | Sicurezza | Proteggi il tuo server MCP |
| [5.9 Esempio di ricerca sul Web](./web-search-mcp/README.md) | Ricerca Web MCP | Server e client MCP Python integrati con SerpAPI per ricerche in tempo reale sul Web, sulle notizie e sui prodotti, oltre a domande e risposte. Illustra l’orchestrazione di più strumenti, l’integrazione di API esterne e una gestione robusta degli errori. |
| [5.10 Streaming in tempo reale](./mcp-realtimestreaming/README.md) | Streaming | Lo streaming di dati in tempo reale è diventato essenziale nel mondo odierno, basato sui dati, in cui aziende e applicazioni richiedono accesso immediato alle informazioni per prendere decisioni tempestive. |
| [5.11 Ricerca Web in tempo reale](./mcp-realtimesearch/README.md) | Ricerca Web | Scopri come MCP trasforma la ricerca Web in tempo reale fornendo un approccio standardizzato alla gestione del contesto tra modelli IA, motori di ricerca e applicazioni. |
| [5.12 Autenticazione Entra ID per server Model Context Protocol](./mcp-security-entra/README.md) | Autenticazione Entra ID | Microsoft Entra ID offre una solida soluzione cloud per la gestione delle identità e degli accessi, contribuendo a garantire che solo utenti e applicazioni autorizzati possano interagire con il server MCP. |
| [5.13 Integrazione degli agenti Microsoft Foundry](./mcp-foundry-agent-integration/README.md) | Integrazione con Microsoft Foundry | Scopri come integrare i server Model Context Protocol con gli agenti Microsoft Foundry, abilitando una potente orchestrazione degli strumenti e funzionalità IA aziendali con connessioni standardizzate a fonti di dati esterne. |
| [5.14 Progettazione del contesto](./mcp-contextengineering/README.md) | Progettazione del contesto | Le opportunità future delle tecniche di progettazione del contesto per i server MCP, tra cui l’ottimizzazione del contesto, la gestione dinamica del contesto e strategie per un’efficace progettazione dei prompt nei framework MCP. |
| [5.15 Trasporto personalizzato MCP](./mcp-transport/README.md) | Trasporto personalizzato | Scopri come implementare meccanismi di trasporto personalizzati per scenari di comunicazione MCP specializzati. |
| [5.16 Approfondimento sulle funzionalità del protocollo](./mcp-protocol-features/README.md) | Funzionalità del protocollo | Approfondisci le funzionalità avanzate del protocollo, tra cui notifiche di avanzamento, annullamento delle richieste, modelli di risorse e schemi di gestione degli errori. |
| [5.17 Ragionamento avversario multi-agente](./mcp-adversarial-agents/README.md) | Agenti avversari | Usa due agenti con posizioni opposte, che condividono un unico set di strumenti MCP, per individuare allucinazioni, far emergere casi limite e ottenere risultati meglio calibrati tramite un dibattito strutturato. |
| [5.18 Agente ospitato con Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Facoltativo: è richiesto il cloud.** Crea un agente ospitato in Python o .NET che ottenga gli strumenti da un toolbox di Microsoft Foundry, chiedi conferma all’utente prima di usare strumenti che richiedono approvazione, blocca le versioni del toolbox e usa la ricerca degli strumenti. Richiede risorse Azure (a pagamento). |
| [5.19 Estensioni beta](./mcp-beta-extensions/README.md) | Estensioni | **Facoltativo.** Confronta Skills, Server Cards ed Events in base alla fase del ciclo di vita e alla data, quindi esegui un fixture Events locale in modalità polling. Nessuna di queste funzionalità è obbligatoria nel nucleo. |
| [5.20 Estensione Tasks: restituisci un’attività, non una promessa](./mcp-tasks/README.md) | Estensioni | Negozia l’estensione Beta Tasks, restituisci un handle persistente dell’attività per una chiamata lunga a uno strumento, quindi interroga lo stato e fornisci input con `tasks/update`, annulla e riprendi dopo un riavvio. Tasks resta inutilizzato se non viene attivato esplicitamente. |
| [5.21 Criteri del gateway: autorizza la richiesta effettivamente inoltrata dal gateway](./mcp-gateway-policy/README.md) | Gateway | Verifica routing e `Mcp-Param-*` intestazioni rispetto al corpo, autorizza usando il token, richiedi ambiti aggiuntivi quando necessario, propaga il contesto di tracciamento W3C e riprova in sicurezza le scritture perse. Python e TypeScript, con criteri APIM facoltativi. |
| [5.22 Autenticazione aziendale: chi ha emesso questo token e per chi?](./mcp-enterprise-auth/README.md) | Autorizzazione aziendale (facoltativa) | Confronta delega utente, credenziali client e lo scambio Enterprise-Managed Authorization ID-JAG in base a emittente e destinatario, usando solo emittenti locali. Python, TypeScript. |
## Esecuzione e convalida

Per gli esempi Python locali, apri PowerShell in `05-AdvancedTopics` e
crea e attiva un ambiente virtuale:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

Il client stampa il protocollo selezionato, gli strumenti, una risorsa e il risultato di un’osservazione limitata. Il comando di test mostra un riepilogo dei risultati
superati/non superati. Se un
criterio di PowerShell impedisce l’attivazione, usa `.\.venv\Scripts\python.exe`
al posto di `python` in ogni comando. Se non è possibile installare una dipendenza,
controlla la versione di Python e l’errore del pacchetto prima di riprovare.

Su Windows con Python 3.13.14, il client stdio e il notebook offline sono andati in timeout durante il rilevamento senza
; impostandolo come mostrato, è stato possibile `PYTHONUNBUFFERED=1`eseguirli entrambi. La causa sottostante è sconosciuta e la soluzione alternativa potrebbe comportarsi
in modo diverso con Python 3.13.17. Se il rilevamento continua ad andare in timeout, usa l’
esercizio con coda in-process e segnala l’errore, invece di considerare l’esecuzione
riuscita.
La

pagina degli esempi [associa ogni lezione al codice sorgente eseguibile.](./samples/README.md) I test usano client MCP ufficiali reali con confini dei provider cloud simulati.
I test usano confini dei provider cloud/simulati.
Il [notebook offline](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
non richiede credenziali cloud. Per l’integrazione degli agenti, usa il bridge Python
e l’esercizio di protocollo offline.

**NON VERIFICATO:** Azure live,/Foundry, provider di identità esterni, SerpAPI
e la distribuzione del broker non sono stati testati qui, poiché le risorse
e le credenziali necessarie non erano disponibili. Le caratteristiche di carico non sono state misurate;
misurale in base alla tua distribuzione.
I dati locali sintetici sono etichettati esplicitamente e non vengono
mai usati come ripiego in produzione. Gli esempi HTTP aritmetici locali non sono distribuzioni protette;
usa l’esempio OAuth per un trasporto protetto e consulta i requisiti di
[autorizzazione](./mcp-security/README.md) in vigore.

## Riferimenti aggiuntivi

Per le informazioni più aggiornate sugli argomenti MCP avanzati, consulta:

- [Documentazione MCP](https://modelcontextprotocol.io/)
- [Specifica MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Repository GitHub](https://github.com/modelcontextprotocol)
- [Open Worldwide Application Security Project (rischi) OWASP][owasp] -
  Rischi per la sicurezza e misure di mitigazione
- [Workshop sulla sicurezza Sherpa](https://azure-samples.github.io/sherpa/) -
  Formazione pratica sulla sicurezza

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Concetti chiave

- Le implementazioni MCP multimodali ampliano le capacità dell’IA oltre l’elaborazione del testo
- Adatta le distribuzioni aziendali con una scalabilità orizzontale e verticale misurata
- Misure di sicurezza complete proteggono i dati e garantiscono un controllo degli accessi adeguato
- Integra Azure OpenAI e Microsoft Foundry tramite confini espliciti
- Ottimizza l’architettura e gestisci le risorse con attenzione

## Esercizio

Progetta un’implementazione MCP di livello aziendale per un caso d’uso specifico:

1. Individua i requisiti multimodali del tuo caso d’uso
2. Definisci i controlli di sicurezza necessari per proteggere i dati sensibili
3. Progetta un’architettura scalabile in grado di gestire carichi variabili
4. Pianifica i punti di integrazione con i sistemi IA aziendali
5. Documenta i potenziali colli di bottiglia delle prestazioni e le strategie di mitigazione

## Risorse aggiuntive

- [Documentazione di Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Documentazione di Microsoft Foundry](https://learn.microsoft.com/azure/foundry/)

---

## Prossimi passi

Nella fase 3, inizia con [OAuth](./mcp-oauth2-demo/README.md). Nella fase 5,
inizia con [l’integrazione](./mcp-integration/README.md) oppure usa la tabella delle lezioni
per scegliere un argomento avanzato. Dopo aver completato gli argomenti scelti, prosegui con
[i contributi della community](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->