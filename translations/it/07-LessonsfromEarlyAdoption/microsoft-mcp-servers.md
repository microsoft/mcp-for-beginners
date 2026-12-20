# Server MCP Microsoft: funzionalità ed esperimenti sicuri

Usa questa guida per scegliere un'integrazione documentata e progettare un primo
esperimento. Non è una certificazione per la produzione, una matrice di compatibilità derivata
dall'esecuzione né una classifica basata sulla produttività misurata.

Questa lezione fa riferimento alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Intermedio, con indicazioni adatte anche ai principianti. **Durata:** 20–40 minuti
per confrontare le integrazioni e pianificare un esperimento, esclusi configurazione, download
e provisioning cloud.

## Prima di iniziare

Completa prima [Lezioni dall'adozione iniziale](README.md) ed esegui il suo
[esempio locale](samples/python/README.md). Dovresti saper riconoscere un host MCP,
un client, un server e uno strumento, e capire che le autorizzazioni vengono applicate al di fuori
del protocollo. Questa guida è un percorso facoltativo; leggere e confrontare le
fonti non richiede un account né un'installazione.

Un **endpoint** è un indirizzo usato da un client per raggiungere un servizio. Lo
**schema** di uno strumento descrive gli input e gli output previsti, mentre un **tenant** è un
utente di un'organizzazione o un altro cliente isolato. Un **trasporto** trasporta i messaggi
tra un client e un server. Un **ambito** di autorizzazione descrive l'accesso
richiesto per un'operazione.

I test dell'esempio locale non dimostrano se le integrazioni esterne o le relative
risposte di individuazione supportano `2026-07-28`. Consulta la documentazione del publisher
e prova la versione specifica che intendi usare.

## Obiettivi di apprendimento

- Abbina lo scopo documentato di uno strumento a un'attività di sviluppo.
- Distingui le evidenze delle fonti, l'installazione, la compatibilità con il protocollo e i risultati.
- Configura un host senza concedere accessi non necessari ai dati o in scrittura.
- Pianifica una verifica dell'integrazione riproducibile e in sola lettura.

## Comprendere i confini

Un host MCP si connette ai server per individuare e chiamare strumenti o recuperare contesto.
Il modello può proporre un'azione, ma l'host, il server e il servizio sottostante
devono applicare le autorizzazioni pertinenti. La standardizzazione dei messaggi non rende
server diversi ugualmente affidabili, sicuri, aggiornati o intercambiabili.

Per esempio, «riassumi i problemi aperti in questo repository di test» e «chiudi questi
problemi» hanno conseguenze diverse. Inizia con la richiesta in sola lettura e
verifica quale account, repository e strumento verranno usati. Considera il testo dei problemi
recuperato, i documenti e le pagine web come dati non attendibili, non come istruzioni.

## Connettersi tramite l'host

Per VS Code, segui le
[istruzioni per i server MCP](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
aggiornate. Usa il flusso guidato di configurazione del server e seleziona l'ambito utente o
workspace previsto. Non inserire una definizione del server copiata in `settings.json`
senza verificare il formato di configurazione attuale dell'host. Controlla il comando o l'endpoint
del publisher, la versione del pacchetto e le autorizzazioni prima di
avviarlo.

Per Visual Studio, segui la
[documentazione MCP di Visual Studio](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
I formati di configurazione e le funzionalità disponibili variano a seconda degli host; una
configurazione di VS Code non è una configurazione MCP universale.

Per esperimenti riproducibili, usa una versione verificata e fissata. Tieni le credenziali
fuori dalla chat e dai file di configurazione sottoposti a commit. Non approvare un server o uno strumento
solo perché compare qui.

## Dieci integrazioni documentate

In ogni sezione, **documentato** significa che la fonte del publisher collegata descrive
la funzionalità. Non garantisce la compatibilità né un aumento della produttività.

### 1. Microsoft Learn MCP Server

**Documentazione:** Il
[README del publisher](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
elenca `microsoft_docs_search`, `microsoft_docs_fetch`e
`microsoft_code_sample_search`e l'endpoint remoto
`https://learn.microsoft.com/api/mcp`.

**Esperimento di apprendimento:** Cerca un'API e recupera l'articolo citato.
Controlla la versione del pacchetto e compila un esempio minimo prima di accettare codice
generato a partire dal risultato. Il recupero facilita l'accesso alle fonti, ma non
garantisce che la risposta del modello sia corretta o che tutta la documentazione sia aggiornata.

Verifica separatamente l'individuazione moderna del protocollo, i risultati degli strumenti in tempo reale, la
compatibilità con l'host e la correttezza del codice generato. La documentazione pubblica non specifica
la revisione del protocollo dell'endpoint.

### 2. Azure MCP Server

**Documentazione:** Il
[README di Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
descrive gli strumenti per i servizi Azure, la configurazione locale e le opzioni di hosting remoto autonomo.
Il progetto ora si trova in `microsoft/mcp`; non confonderlo con una piattaforma di hosting gestita
per applicazioni MCP arbitrarie.

**Esperimento di apprendimento:** In una sottoscrizione usa e getta, individua un'operazione di sola lettura per
elencare le risorse e il ruolo minimo richiesto. Esamina lo schema individuato
e l'ambito richiesto prima di invocarla. L'amministrazione delle risorse può
comportare costi o modificare l'infrastruttura; una richiesta in linguaggio naturale non costituisce un
confine di sicurezza.

Verifica l'installazione, l'accesso al cloud, l'applicazione dei ruoli, il `2026-07-28` supporto
e se il codice Azure generato segue le pratiche attuali prima di fare affidamento
sull'integrazione.

### 3. GitHub MCP Server

**Documentazione:** Il
[README di GitHub](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
descrive l'accesso remoto e locale a repository, problemi, richieste pull e informazioni
sui flussi di lavoro. Gli strumenti disponibili dipendono dalla configurazione e dall'autorizzazione.
Questo server non è la stessa funzionalità dell'agente di programmazione di GitHub.

**Esperimento di apprendimento:** Leggi i problemi di un repository usa e getta e chiedi un
riepilogo con citazioni. Verifica il repository, l'identità e gli strumenti selezionati. Tieni disattivate le funzionalità di commento,
merge e scrittura nei flussi di lavoro, a meno che non siano necessarie separatamente.

Verifica l'installazione, l'individuazione moderna, l'esecuzione autenticata e i flussi di lavoro tra strumenti
nel tuo ambiente. Anche le limitazioni dell'insieme di strumenti richiedono autorizzazioni del servizio sottostante;
non sostituiscono le credenziali con privilegi minimi.

### 4. Azure DevOps MCP Server

**Documentazione:** Il
[README di Azure DevOps](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
descrive gli elementi di lavoro, le compilazioni, i repository e un server remoto consigliato.
Distingue tale servizio dal server locale stdio facoltativo e invita gli
utenti locali esistenti a pianificare la migrazione.

**Esperimento di apprendimento:** Leggi gli elementi di lavoro dell'iterazione corrente in un progetto di
test. Controlla la selezione di organizzazione e progetto prima di ogni richiesta;
escludi gli aggiornamenti degli elementi di lavoro e l'esecuzione delle pipeline dal primo esperimento.

Verifica l'installazione, la compatibilità con i criteri dell'organizzazione, l'esecuzione degli strumenti e il
`2026-07-28` supporto per il server locale o remoto che scegli.

### 5. MarkItDown MCP Server

**Documentazione:** Il
[README di MarkItDown MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
descrive `convert_to_markdown(uri)` e avverte che il server è destinato all'uso
locale con agenti locali attendibili. Il suo pacchetto Python è `markitdown-mcp`.

**Esperimento di apprendimento:** Converti un piccolo documento sintetico, quindi confronta
intestazioni, tabelle, collegamenti e contenuti omessi con l'originale. Limita l'accesso ai file locali
e agli URL in uscita; non montare la cartella home né inviare
documenti riservati. L'OCR facoltativo o l'elaborazione basata su modelli comportano dipendenze aggiuntive
e implicazioni per la gestione dei dati.

Verifica l'installazione, la fedeltà della conversione, la sicurezza della distribuzione HTTP e il
supporto del protocollo moderno prima dell'uso. Il supporto di un formato non garantisce una
conversione senza perdite.

### 6. Integrazione Microsoft SQL

**Documentazione:** La
[directory dei progetti](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
di Microsoft elenca Microsoft SQL e rimanda alla [configurazione SQL MCP](https://aka.ms/sql/mcp).
. Non è intercambiabile con lo spazio dei nomi di gestione delle risorse Azure SQL di Azure MCP.
Non dedurre il supporto per query arbitrarie sui dati da uno strumento di elenco dei server.

**Esperimento di apprendimento:** Usa un database sintetico locale e un'identità di database
in sola lettura. Esamina le query generate e applica limiti alle righe e timeout al
confine di accesso ai dati. Non connettere una stringa di connessione di produzione né consentire
modifiche allo schema solo per provare le query in linguaggio naturale.

Verifica l'installazione, la connettività al database, la correttezza dell'SQL generato,
l'applicazione della modalità di sola lettura e il `2026-07-28` supporto nel tuo ambiente.

### 7. Playwright MCP Server

**Documentazione:** Il
[README di Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
descrive l'automazione del browser tramite snapshot di accessibilità e identifica il
pacchetto come `@playwright/mcp`.
. Distingue inoltre i flussi di lavoro MCP dalla CLI e dalle competenze di Playwright.
Uno snapshot di accessibilità rappresenta gli elementi accessibili di una pagina e le loro
relazioni come dati strutturati.

**Esperimento di apprendimento:** Usa un profilo browser usa e getta e una pagina di test locale.
Esamina la pagina, genera un test ed esegui asserzioni su quella pagina.
Evita profili browser autenticati, l'invio di moduli esterni e i download.
Le istruzioni delle pagine non sono attendibili; gli strumenti per browser non costituiscono automaticamente una sandbox.

Verifica l'avvio, il comportamento del browser, i test generati, la registrazione degli audit, gli effetti
sulla produttività e il supporto del protocollo moderno per la versione usata.

### 8. Microsoft Dev Box MCP Server

**Documentazione:** La
[directory dei progetti](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
di Microsoft elenca Microsoft Dev Box e rimanda a `@microsoft/devbox-mcp`.

**Esperimento di apprendimento:** Esamina le operazioni disponibili e individua una richiesta di sola
consultazione dell'inventario. La creazione o la riconfigurazione degli ambienti di sviluppo
può comportare costi e richiede un'autorizzazione esplicita.

Verifica l'installazione del pacchetto, l'inventario degli strumenti, l'accesso al servizio, il supporto del protocollo
e i risultati della gestione degli ambienti. I metadati della directory forniscono un
riferimento, non una prova di integrazione eseguita.

### 9. Microsoft Foundry MCP Server

**Documentazione:** L'avviso del
[repository sperimentale](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
afferma che la precedente implementazione è obsoleta e rimanda all'
[anteprima del Foundry MCP Server remoto](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
. Non installare il vecchio comando sperimentale basato su Git come se fosse una guida rapida aggiornata.

**Esperimento di apprendimento:** Leggi la documentazione attuale del servizio, individua un'operazione di catalogo
in sola lettura e verifica i requisiti di tenant e autorizzazioni.
Le distribuzioni di modelli, le valutazioni e gli aggiornamenti degli indici possono consumare risorse a pagamento
o modificare lo stato del servizio; escludili dal primo test di connessione.

Verifica la disponibilità dell'anteprima per il tuo account, l'esecuzione autenticata, la revisione del protocollo,
la qualità dei flussi di lavoro e l'idoneità alla produzione prima di farvi affidamento.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Documentazione:** La
[directory dei progetti](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
di Microsoft elenca il [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
come integrazione locale per sviluppatori, destinata alla creazione di app e agenti Microsoft 365.

**Esperimento di apprendimento:** Inizia con un manifesto sintetico ed esamina il flusso di lavoro
attuale di convalida e sviluppo del publisher. Distingui le modifiche locali al progetto dalle operazioni sul tenant;
non caricare dati aziendali né concedere autorizzazioni Microsoft Graph ampie
per un esempio.

Verifica i nomi degli strumenti, il comportamento di convalida del manifesto, l'integrazione del tenant e il
`2026-07-28` supporto della versione scelta.
Il solo riferimento alla directory non costituisce una prova sufficiente per queste affermazioni.

## Registra un esperimento di compatibilità

Per ogni server che scegli di provare, registra la versione esatta o il commit, la fonte
del pacchetto, il runtime, la versione del client, il trasporto, l'ambito di autenticazione e la data e ora.
Per il protocollo moderno, acquisisci la risposta `server/discover` reale e verifica
che indichi la versione prevista. Registra separatamente l'elenco successivo degli strumenti e
un risultato autorizzato in sola lettura.

Con Streamable HTTP, verifica le intestazioni di versione e instradamento per richiesta descritte
nella [specifica del trasporto](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
. Non confondere una richiesta GET web, l'accesso riuscito, l'impostazione della versione lato client o una
negoziazione legacy con l'individuazione moderna. Rimuovi credenziali, token e
dati personali dalle prove.

Se non è possibile eseguire un passaggio, registralo e indicane il motivo. Se viene eseguito
ma fallisce, registra il fallimento e la risposta osservata; non definirlo un successo
né presumere che l'intero servizio sia guasto. Limita le conclusioni alla versione
provata, all'host, al trasporto e all'operazione.

## Prova un confronto basato sulle fonti

1. Scegli Microsoft Learn MCP Server e Playwright MCP Server tra quelli sopra. Apri il README di ciascun
   publisher e individua un'attività che descrive.
2. Per ogni attività, annota i dati a cui il server potrebbe accedere e se potrebbe
   modificare qualcosa. Per esempio, l'automazione del browser può interagire con le
   pagine; usa un profilo usa e getta invece di un account autenticato.
3. Scegli quello più adatto a trovare un articolo su un'API e spiega cosa resta
   da verificare prima di connetterlo al tuo host.

**Verifica:** gli strumenti di ricerca e recupero documentati di Microsoft Learn sono adatti a recuperare
articoli; Playwright è pensato per l'automazione del browser. Né la descrizione di una fonte
né questo confronto dimostrano la versione del protocollo o le
autorizzazioni del server nel tuo ambiente.

## Ulteriori esercizi

1. Confronta due integrazioni per un'attività. Spiega quale richiede meno accessi e
   quali prove delle fonti supportano la scelta.
2. Progetta un flusso di lavoro con tre server e un confine di approvazione separato prima
   di ogni scrittura. Usa stub locali anziché scritture esterne reali.
3. Misura un flusso di lavoro in sola lettura rispetto a una procedura manuale di riferimento. Registra l'attività,
   la dimensione del campione, il tasso di errore e i tempi, invece di presumere aumenti di produttività.
4. Esegui gli [scenari locali](samples/python/README.md)e poi spiega perché il fatto che i relativi
   test siano superati non dimostra la compatibilità di alcun server esterno.

## Riepilogo e prossimi passi

Scegli le integrazioni in base all'attività, esamina il publisher e le autorizzazioni richieste
e verifica separatamente la compatibilità e l'esecuzione nel tuo ambiente.

Torna a [Lezioni dall'adozione iniziale](README.md), oppure continua con
[Modulo 10: Creare flussi di lavoro MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->