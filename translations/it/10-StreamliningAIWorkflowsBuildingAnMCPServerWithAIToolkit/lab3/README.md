# Lab 3: creare e correggere un server meteo

Pubblica uno strumento meteo tipizzato, una risorsa e un prompt con l'SDK MCP **2.3.0**,
quindi esaminali tramite stdio e Streamable HTTP.
Questa lezione si basa su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Livello:** Intermedio. **Durata:** 45–90 minuti, esclusi configurazione, download
e provisioning del cloud.

## Obiettivi di apprendimento

- Dichiarare vincoli di input e output strutturati degli strumenti.
- Distinguere gli errori di esecuzione degli strumenti dagli errori di protocollo JSON-RPC.
- Esporre una risorsa e un prompt insieme a uno strumento.
- Eseguire il debug di un server che usa il protocollo corrente senza l'handshake legacy.
- Connettere un host desktop compatibile senza presupporre la presenza di file Toolkit generati.

## Prerequisiti

Completa [Lab 2](../lab2/README.md). Usa CPython **3.13.17**, facoltativo
debugpy **1.8.22**, e Inspector, facoltativo, **2.18.0** con Node.js **26.14.0 LTS**.
Tutti i comandi di installazione/e avvio sono nel [README dell'esempio meteo](code/weather_mcp/README.md).

## Esaminare il server

Uno **strumento MCP** esegue un'operazione, una **risorsa** fornisce dati identificati da
un URI e un **prompt** è un modello di messaggio riutilizzabile. Uno schema descrive
i campi e i vincoli che un client può esaminare prima di chiamare uno strumento.

Apri [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` è la classe server di alto livello nell'SDK 2.x; sostituisce la
`FastMCP` denominazione della versione 1.x. La `get_weather` funzione accetta una località non vuota e con limiti
e restituisce un modello Pydantic `Weather` modello. L'SDK genera sia gli schemi di input
sia quelli di output e produce `structuredContent`.

Lo strumento restituisce dati didattici deterministici anziché una previsione casuale.
Il suo `source` campo indica che il risultato non è una condizione meteo in tempo reale. Le
località vuote o composte solo da spazi generano errori; un errore non viene restituito come stringa valida.

La `weather://guide` risorsa documenta questa limitazione. Il `weather_report`
prompt chiede al modello di dichiararla. Elenca e richiama tutti e tre i tipi di funzionalità
con Inspector; non confondere un modello di prompt con un'istruzione per eseguire
automaticamente uno strumento.

## Eseguire e connettersi

Segui [la procedura di configurazione dell'esempio](code/weather_mcp/README.md#install-and-run).
Il punto di ingresso supporta `stdio`, `http`e l'alias `streamable-http` .
HTTP è in ascolto su `http://127.0.0.1:3001/mcp`, con controlli espliciti di Host/e Origin,
risposte JSON e richieste senza stato.

In Toolkit Agent Builder con il protocollo corrente, aggiungi questo endpoint come server MCP Streamable HTTP personalizzato e seleziona una distribuzione di modelli disponibile. Chiedi:
Verifica che la risposta dichiari che i dati sono sintetici.
`What does the Seattle weather fixture say, and is it a live forecast?`
Verifica che la risposta dichiari che i dati sono sintetici.

Se non disponi di una distribuzione approvata, salta Agent Builder e usa
Inspector o i test automatizzati qui sotto. L'esempio non include un profilo
per l'avvio automatico in Agent Builder.

## Eseguire il debug e verificare

Usa [la configurazione di Inspector e i comandi CLI](../inspector/README.md).
Individua il server, elenca gli strumenti/e le risorse/e i prompt, richiama `get_weather`e leggi
`weather://guide`e recupera `weather_report` con un argomento di località.
Esamina il contenuto strutturato dello strumento e gli hint di cache disponibili. La CLI di Inspector
può omettere l'involucro del messaggio sul wire `resultType: "complete"`.
Per Seattle, aspettati `temperature_c` 21, `condition` `Sunny`e un `source`
che identifica il risultato come dato dimostrativo. Gli stessi valori non sono una
previsione per alcuna città.

Le [istruzioni di debug dell'esempio](code/weather_mcp/README.md#debug-and-test)
avviano debugpy solo sull'interfaccia loopback. Imposta un breakpoint in `get_weather`, connetti
VS Code e richiamalo dal client. L'avvio di un processo di debug non dimostra
che un host con interfaccia grafica si sia connesso.

Dall'ambiente di convalida nella directory principale del modulo, esegui:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Queste sono vere route dell'SDK, non semplici chiamate alla funzione Python. I test coprono
i metadati correnti e le intestazioni di routing, le risorse/i prompt, gli input non validi,
l'errore di risorsa mancante `-32602`e richieste HTTP indipendenti senza
inizializzazione o ID di sessione.

## Verifica e risoluzione dei problemi

Perché esporre sia uno strumento sia una risorsa? Lo strumento restituisce un'osservazione strutturata
per una località; la risorsa spiega come interpretarla. Il
prompt è un modello e non richiama lo strumento. Una località vuota è
un errore, non una previsione.

Se la porta HTTP è occupata o Inspector non riesce a connettersi, arresta l'altro listener
e controlla l'URL e il trasporto nella
[sezione sulla risoluzione dei problemi dell'esempio](code/weather_mcp/README.md#troubleshooting).

Hai esplorato tutti e tre i tipi di funzionalità e i relativi limiti. Torna a
[la lezione precedente: Lab 2](../lab2/README.md), oppure prosegui con
[Lab 4: automatizzare un flusso di lavoro di sviluppo](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->