# Lab 2: collega un agente browser agli strumenti MCP moderni

Crea un agente di automazione del browser che individua gli strumenti e naviga in una pagina con
Playwright, e invia facoltativamente i risultati degli strumenti a un modello Microsoft Foundry.
Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Livello:** Intermedio. **Durata:** 45–90 minuti, esclusi configurazione, download
e provisioning del cloud.

## Obiettivi di apprendimento

- Distinguere l'host dell'agente, il client MCP, il server e l'API del provider del modello.
- Individuare le funzionalità del server senza il vecchio handshake di inizializzazione.
- Navigare in una pagina ed estrarre i contenuti visibili con un vero browser headless.
- Convertire gli schemi tipizzati degli strumenti MCP e i risultati in messaggi per il provider del modello.
- Limitare le autorizzazioni, i costi e i cicli di chiamata degli strumenti.

## Prerequisiti

Completa [Lab 1](../lab1/README.md), quindi installa CPython **3.13.17**.
L'esempio fissa le versioni di MCP SDK **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
e debugpy, facoltativo **1.8.22**. I comandi di installazione, entrambi i trasporti e i test
si trovano nell' [esempio eseguibile](code/README.md).

## Come funziona lo strumento browser

Il [server browser](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) usa l'SDK Python e avvolge
l'API Chromium di Playwright. Playwright controlla un browser da Python. L'
unico strumento del server, `inspect_lesson_page`, carica una pagina inclusa
tramite l'intercettazione delle richieste di Playwright; tutte le altre richieste del browser vengono
interrotte. Non servono account, scraping di siti web, caricamenti di file o modifiche a siti
reali. Si tratta di un adattatore per browser volutamente limitato, non di un sostituto
di tutti gli strumenti del progetto esterno Playwright MCP.

## Esegui e analizza l'agente

1. Segui [la configurazione dell'esempio](code/README.md#install-and-run) e avvia `agent.py`
   senza `--model`.
2. Trova `MCP 2026-07-28` e `"resultType": "complete"` nell'output.
   Il risultato strutturato ha il titolo `MCP browser lesson` e tre
   intestazioni: `Browser automation with MCP`, `Discover`, e `Inspect`.
3. Confronta il testo restituito con [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Modifica il
   testo nella tua copia locale, esegui di nuovo l'agente e osserva le modifiche all'output.
   Ripristina il testo originale al termine.

Apri [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). La connessione fissa la versione di
`mode="2026-07-28"` e invia `client.session.send_discover("2026-07-28")`
in modo esplicito, quindi convalida e adotta la risposta. Un risultato di individuazione memorizzato nella cache o sintetico non costituisce una prova sufficiente di una risposta del server.
Lo SDK aggiunge a ogni richiesta la versione del protocollo e le funzionalità del client;
non esiste un handshake di inizializzazione né una sessione di protocollo implicita.
L'integrazione del modello elenca gli strumenti e passa ciascuno

al provider, `input_schema` registra gli ID delle chiamate agli strumenti dell'assistente, chiama lo strumento scelto e poi restituisce il
risultato strutturato completo in un messaggio dello strumento corrispondente. Gli strumenti sconosciuti e gli
argomenti non validi generano errori espliciti. Otto cicli del modello limitano il loop.
Collega un modello o un host visuale

## Il

percorso opzionale del modello [usa Azure OpenAI in Microsoft Foundry Models tramite l'API](code/README.md#optional-microsoft-foundry-inference)
. Fornisci il nome della tua `/openai/v1/` distribuzione tramite
. Eseguire con `AZURE_OPENAI_DEPLOYMENT`consente di sostenere costi di inferenza; l'esecuzione predefinita non lo fa. `--model`
Per un host visuale desktop, avvia

e aggiungi un server personalizzato `browser_server.py http` Streamable HTTP all'indirizzo
. Usa `http://127.0.0.1:3001/mcp`Inspector 2.18.0
[o una versione del Toolkit che supporti](../inspector/README.md) il protocollo attuale. Non selezionare tutti gli strumenti di un catalogo esterno solo
per riuscire a stabilire una connessione. Verifica l'individuazione e abilita solo lo strumento necessario
per questo esercizio.
Se l'host invia ancora

, non dimostra che questo laboratorio utilizzi il percorso del protocollo attuale. `initialize`Usa il client Python bloccato a una versione specifica, invece di eseguire un downgrade silenzioso.
Gli agenti ospitati in Foundry remoti non possono accedere a questo endpoint loopback.
Verifica e rifletti

## Dalla directory del modulo, usa il

comando di test completo [Il test del browser esegue Chromium reale sulla fixture inclusa; i test del provider](../README.md#install-and-test-the-complete-module).
usano l'effettivo OpenAI SDK con risposte HTTP tipizzate e routing reale degli strumenti MCP.
Non vengono utilizzate credenziali cloud.
Spiega quale confine impedisce ai contenuti della pagina di trasformarsi in istruzioni,

perché questo strumento non ha un parametro URL arbitrario e in che modo i campi
differiscono dai messaggi di chat del provider.
`resultType`/`structuredContent` Verifica

**Il modello riceve il testo della pagina come dati non attendibili dello strumento, mentre il:** server limita la navigazione alla pagina inclusa. Il risultato MCP descrive la
chiamata dello strumento; i messaggi del provider trasportano la conversazione e la risposta dello strumento.
Le sole istruzioni del modello non costituiscono un confine di protezione.
Se Chromium non è disponibile, ripeti il comando di installazione del browser nell'ambiente

dell'esempio. Per errori di connessione o del provider, consulta la
risoluzione dei problemi dell'esempio
[.](code/README.md#troubleshooting).

Hai individuato un server e analizzato una pagina con limiti definiti. Torna
alla [lezione precedente: Lab 1](../lab1/README.md), oppure continua con
[Lab 3: crea e sottoponi a debug un server meteo](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->