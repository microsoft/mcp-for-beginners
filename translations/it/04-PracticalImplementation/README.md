# Implementazione pratica

[![Creare, testare e distribuire applicazioni MCP](../../../translated_images/it/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Usa il codice sorgente con versione indicato qui sotto se il video mostra la sintassi di un SDK precedente.

Questo capitolo trasforma i concetti di MCP in strumenti, risorse, prompt e
client funzionanti. Inizia con un esempio locale, verifica il comportamento del protocollo, poi
valuta i controlli aggiuntivi necessari per una distribuzione remota.

Questa lezione fa riferimento alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Intermedio. **Tempo di esercitazione stimato:** 60–120 minuti,
esclusi configurazione, download e provisioning del cloud.

## Prima di iniziare

Completa prima le lezioni di [test](../03-GettingStarted/08-testing/README.md) e
[distribuzione](../03-GettingStarted/09-deployment/README.md) e deployment.
Dovresti essere in grado di eseguire un server locale, usare un client per chiamare uno strumento e
spiegare perché l'accesso remoto richiede autenticazione e autorizzazione. Scegli
un linguaggio che sai leggere; non è necessario installare tutti gli ambienti di esecuzione.

Un **SDK** (kit di sviluppo software) è un insieme di librerie per creare
software. **stdio** (standard input/output) consente a un client di scambiare messaggi
con un processo avviato da esso. Una **cache** memorizza un risultato per un eventuale riutilizzo; i metadati della
cache indicano a un client se può riutilizzare il risultato e per quanto tempo. Un
**gateway** si interpone tra un client e un server e può controllare o instradare le
richieste di rete.

## Obiettivi di apprendimento

Al termine di questa lezione, sarai in grado di:

- Implementare funzionalità MCP con un SDK ufficiale.
- Eseguire il debug e testare interazioni reali tra client e server.
- Creare strumenti, risorse e prompt riutilizzabili.
- Progettare un flusso di lavoro che combina più strumenti.
- Spiegare la paginazione, la gestione degli errori e i limiti della distribuzione remota.

## Esercitazione: scegli un esempio

1. Seleziona una riga e segui le relative istruzioni di configurazione e test. Python è un
   buon punto di partenza se vuoi vedere insieme un server e un client.
2. Individua uno strumento registrato e segui i suoi input nella chiamata del client
   e nel risultato. Poi trova una risorsa o un prompt, se l'esempio ne espone uno.
3. Esegui nei test dell'esempio una verifica con input non valido. Individua se l'errore è
   di convalida, dello strumento o di connessione.
4. Torna qui per l'esercizio e la verifica delle conoscenze qui sotto.

I file README degli esempi usano comandi PowerShell; eseguili dalle directory
indicate. Configurazione e dipendenze variano a seconda del linguaggio.

| Esempio | SDK di riferimento | Ambiente di esecuzione di riferimento | Obiettivo |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | SDK .NET `10.0.404` | Server HTTP e orchestrazione locale con Aspire |
| [Java](samples/java/containerapp/README.md) | SDK Java `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Integrazione Spring e limiti del provider |
| [JavaScript](samples/javascript/README.md) | Server modulare/client `2.4.0` | Node.js `26.14.0` | Strumento di completamento, modello di risorsa, eventi |
| [TypeScript](samples/typescript/README.md) | Server modulare/client `2.4.0` | Node.js `26.14.0` | Controparte tipizzata e test condivisi del protocollo |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Strumenti, risorse, prompt, client completo |
| [Paginazione](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Pagine di catalogo limitate e cursori convalidati |
| [Memorizzazione nella cache](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` e `cacheScope` suggerimenti, modalità di cache, archivi condivisi |

Questi sono obiettivi di convalida, non una garanzia che ogni host o
servizio esterno supporti questa revisione. Le versioni degli SDK e quelle del protocollo sono
numeri di versione distinti. Segui le istruzioni di configurazione e le evidenze di ciascun esempio.

Gli strumenti di completamento per Node e Python usano `demo-model` e risposte simulate.
Non chiamano un provider né dimostrano la qualità, la latenza o l'utilizzo di token
di un modello reale. I test iniettano i confini del provider, ove applicabile; le chiamate live al cloud
restano verifiche separate.

Riferimenti ufficiali:

- [Panoramica degli SDK](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [SDK Java](https://github.com/modelcontextprotocol/java-sdk)
- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)
- [Specifica attuale](https://modelcontextprotocol.io/specification/2026-07-28/)

## Implementare le primitive del server

**Le risorse** espongono il contesto tramite URI. Elenca le risorse o i modelli di risorsa,
quindi leggi un URI specifico. L'esempio Python espone `models://` e un
`greeting://{name}` modello. L'accesso alle risorse richiede comunque autorizzazione quando
i dati non sono pubblici.

**I prompt** forniscono messaggi riutilizzabili che un'applicazione può presentare a un
modello. Il prompt Python `review_code` inserisce il codice fornito in una richiesta di revisione;
non esegue il codice e non effettua la revisione.

**Gli strumenti** espongono operazioni richiamabili con schemi di input. Un modello può proporre una
chiamata, ma l'host controlla l'esecuzione, l'approvazione dell'utente e l'accesso. Convalida
gli argomenti, autorizza l'operazione richiesta e restituisci un errore visibile in caso di
errore. La convalida dello schema da sola non autorizza un'azione.

Consulta il codice sorgente collegato invece di copiare frammenti più vecchi relativi a `.tool(...)`inizializzazione,
o callback dal server al client. Gli esempi Node usano la registrazione modulare dell'SDK
e il moderno punto di `serveStdio` ingresso. Il client Python fissa
la revisione e invia esplicitamente la richiesta di individuazione, evitando la cache di individuazione sintetica fissata dell'SDK.
dell'SDK.

## Testare il comportamento del protocollo

Il protocollo moderno non usa `initialize`,
`notifications/initialized`, né `Mcp-Session-Id`. Ogni richiesta contiene i metadati relativi alla
versione e al client. I server implementano `server/discover`, restituiscono i metadati del
server e rifiutano le revisioni non supportate.

I test avviano client e server reali. Alcuni scambiano messaggi tra
processi tramite stdio; altri inviano richieste HTTP a un indirizzo di loopback, che
rimane sul tuo computer. Alcuni test esaminano anche i messaggi originali,
inclusi il tipo di risultato e i metadati della cache, anziché limitarsi alla visualizzazione formattata di Inspector.
di Inspector.

La suite condivisa Node installa entrambe le varianti linguistiche, compila TypeScript
ed esegue i test da JavaScript. Anche la suite Python avvia i programmi di paginazione
e memorizzazione nella cache. Per i comandi esatti, consulta i rispettivi README.

Tieni i log fuori da stdout per i server stdio. Analizza un errore prima di riprovare;
ripetere una scrittura senza una chiave operativa dell'applicazione e una riconciliazione può
ripeterne gli effetti collaterali. Una chiave operativa è un identificatore che l'applicazione
usa per riconoscere i tentativi ripetuti della stessa scrittura; per garantire questa protezione, il server deve verificarla e registrarla.
La riconciliazione consiste nel verificare se la scrittura ha già avuto effetto
prima di decidere cosa fare. Per elenchi più ampi, segui l'esercizio di
paginazione [indicato qui](pagination/README.md).

## Configurazione della CLI di Inspector

Inspector è uno strumento facoltativo per inviare richieste a un server MCP; i
test degli esempi non ne hanno bisogno. Segui le [istruzioni per compilare dai sorgenti](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
per compilare Inspector `2.18.0`, quindi imposta il percorso della CLI in PowerShell:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Torna alla directory dell'esempio scelto ed esegui i comandi CLI documentati.
Specifica sempre `--protocol-era modern`: altrimenti, i comandi ad hoc usano per impostazione predefinita la modalità
legacy. `--connect-timeout 15000` indica i millisecondi. Usa un'unica opzione variadica
`--tool-arg` per più `key=value` argomenti.

Questo compila la CLI, non l'applicazione web interattiva. Usa solo
dati di esempio non sensibili e controlla le dipendenze prima di usare dati privati.

## Proteggere una distribuzione remota

Gli esempi locali con stdio si basano sull'avvio di processi fidati. Spostarne uno dietro un
listener di rete non aggiunge automaticamente autenticazione o autorizzazione.
Per Streamable HTTP, ogni richiesta deve includere un `Mcp-Method` corrispondente e, ove
necessario, `Mcp-Name` gli header. Un gateway deve preservare il corpo e i metadati
necessari, convalidare o inoltrare la challenge di autenticazione appropriata e
non reintrodurre l'ID di sessione rimosso o il flusso `/sse` legacy.

Azure API Management è un esempio di gateway. Può applicare criteri e
limitare la frequenza delle richieste, ma il server deve comunque verificare che il token sia stato emesso
per esso e che il chiamante possa eseguire l'operazione richiesta. Non inoltrare direttamente a un servizio downstream un token
destinato a un'altra risorsa.
Rimuovi le credenziali e i corpi delle richieste sensibili dai log.

Dopo aver superato i test dell'esempio locale, svolgi questa esercitazione sulla distribuzione:

1. Seleziona l'esempio HTTP e documentane la porta effettiva, l'endpoint e l'ambiente di esecuzione.
2. Distribuisci il codice sorgente attuale, non un modello esterno legacy dato per scontato che sia
   compatibile con il protocollo. Conserva i segreti nell'archivio segreti della piattaforma.
3. Configura HTTPS e autorizzazione prima di aprire l'accesso pubblico. Verifica che
   il token sia destinato a questo server e conceda solo le autorizzazioni necessarie al
   chiamante.
4. Configura la gestione degli header delle richieste da parte del gateway e limita le dimensioni/delle richieste,
   i tempi di esecuzione e la frequenza delle richieste.
5. Da un client SDK reale, verifica l'individuazione e un'operazione consentita attraverso
   il gateway. Verifica anche che token mancanti, audience errate e autorizzazioni
   insufficienti, nonché header del nome del metodo/in conflitto causino un errore.
6. Verifica le procedure di pulizia, rotazione delle credenziali e osservabilità senza registrare
   token o contenuti privati grezzi.

Gli esempi locali non configurano una distribuzione remota, un provider di identità
o criteri del gateway. Verifica ognuno di questi elementi separatamente prima di esporre un servizio.
Il provisioning delle risorse può comportare costi; usa una sottoscrizione di test e rimuovi le
risorse al termine.

Consulta la [specifica di autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e le [lezioni sulla sicurezza](../02-Security/README.md) prima della distribuzione.

## Esercitazione

Progetta un flusso di lavoro per un problema del tuo ambito:

1. Individua tre o quattro operazioni utili e le autorizzazioni necessarie.
2. Disegna le interazioni tra host, provider del modello, client MCP e server.
3. Implementa un'operazione usando il modello SDK effettivamente adottato da un esempio eseguibile.
4. Aggiungi un prompt che descriva come usare l'operazione senza concedere autorità aggiuntiva.
5. Verifica l'esecuzione riuscita, l'input non valido, il rifiuto e una richiesta ripetuta.
6. Decidi quale stato richiede un identificatore esplicito, una scadenza o una chiave operativa.

## Verifica la comprensione

1. Qual è la differenza tra uno strumento, una risorsa e un prompt?
2. Perché la convalida dello schema da sola non autorizza una chiamata a uno strumento?
3. Che cosa deve fare un client con un cursore di paginazione?

**Verifica:** Uno strumento esegue un'operazione, una risorsa fornisce contesto e un
prompt fornisce messaggi riutilizzabili. L'autorizzazione determina separatamente se
il chiamante può eseguire l'operazione. Passa il cursore invariato finché
il server non restituisce un cursore successivo.

## Riepilogo e prossimi passi

Hai seguito un'operazione MCP locale e valutato cosa cambia al confine di rete.
Continua con [la paginazione](pagination/README.md) e
[la memorizzazione nella cache](caching/README.md) per esercitazioni facoltative specifiche, quindi metti in pratica ciò che
hai imparato nelle
[best practice](../08-BestPractices/README.md) e nei
[casi di studio](../09-CaseStudy/README.md). Per un approfondimento facoltativo, consulta gli
[argomenti avanzati](../05-AdvancedTopics/README.md).

**Lezione precedente:** [Distribuzione di server MCP](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->