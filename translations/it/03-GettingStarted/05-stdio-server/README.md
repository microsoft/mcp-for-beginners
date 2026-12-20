# Server MCP con trasporto stdio

Questa lezione fa riferimento alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Principiante. **Stima della durata:** 45–90 minuti, esclusa la configurazione.
**Prerequisito:** [Il tuo primo server](../01-first-server/README.md).

**Percorso:** [Precedente: VS Code](../04-vscode/README.md) |
[Successiva: Streamable HTTP](../06-http-streaming/README.md).

Usa **stdio** quando un client avvia un processo server locale. Usa
**Streamable HTTP** per un server ospitato separatamente, con autenticazione
e controlli di sicurezza HTTP. Nessuno dei due trasporti è universalmente più sicuro
o più veloce: scegli in base al perimetro della tua distribuzione.

Il trasporto stdio trasmette i messaggi MCP tramite l'input e l'output
standard del processo figlio. Il trasporto HTTP+SSE legacy è deprecato; ciò non
rende deprecate le risposte SSE nell'attuale Streamable HTTP.

## Panoramica

Questa lezione spiega come creare e usare server MCP con il trasporto stdio.

## Obiettivi di apprendimento

Al termine di questa lezione, sarai in grado di:

- Creare un server MCP con il trasporto stdio.
- Eseguire il debug di un server MCP con Inspector.
- Usare un server MCP con Visual Studio Code.
- Scegliere stdio per un processo locale gestito dal client e HTTP per un server ospitato.


## Trasporto stdio: funzionamento

Il trasporto stdio è uno dei due trasporti standard della specifica MCP
`2026-07-28`. Ecco come funziona:

- **Comunicazione semplice**: Il server legge i messaggi JSON-RPC dall'input standard (`stdin`) e invia i messaggi all'output standard (`stdout`).
- **Basato su processi**: Il client avvia il server MCP come processo secondario.
- **Formato dei messaggi**: I messaggi sono singole richieste, notifiche o risposte JSON-RPC, delimitate da caratteri di nuova riga.
- **Registrazione**: Il server PUÒ scrivere stringhe UTF-8 nell'output standard degli errori (`stderr`) a scopo di registrazione.

### Requisiti principali:
- I messaggi DEVONO essere delimitati da caratteri di nuova riga e NON DEVONO contenere caratteri di nuova riga incorporati
- Il server NON DEVE scrivere in `stdout` nulla che non sia un messaggio MCP valido
- Il client NON DEVE scrivere nell' `stdin` del server nulla che non sia un messaggio MCP valido

### TypeScript

L' [esempio TypeScript](#typescript-stdio-server-example) usa l'entry point moderno
di servizio invece di una connessione di handshake legacy.

### Python

Il [laboratorio Python](#step-1-create-a-basic-stdio-server) crea un `MCPServer`
(chiamato `FastMCP` in SDK 1.x), registra gli strumenti con i decoratori e avvia il trasporto
stdio con `server.run(transport="stdio")`.

### .NET

Questo frammento configura il trasporto; l'esempio completo qui sotto definisce anche la
classe `Tools` .

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

// The console logger writes to stdout by default; stdout carries the JSON-RPC
// messages, so send all log output to stderr instead
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

var app = builder.Build();
await app.RunAsync();
```

A differenza dei server che usano il trasporto HTTP+SSE legacy, i server stdio:

- Non richiedono la configurazione di un server Web né endpoint HTTP
- Vengono avviati dal client come processi secondari
- Comunicano tramite i flussi stdin/e stdout
- Sono più semplici da implementare e sottoporre a debug

## Esercizio: creare un server stdio

Per creare il nostro server, dobbiamo tenere presenti due aspetti:

- Il client avvia il server come processo secondario e comunica con esso tramite stdin/e stdout, quindi non sono necessari server Web né endpoint HTTP.
- stdout è riservato ai messaggi JSON-RPC, quindi tutti i log devono essere inviati a stderr.

## Laboratorio: creare un semplice server MCP stdio

In questo laboratorio creerai un server stdio locale con strumenti che un client MCP può chiamare.

### Prerequisiti

- Python 3.10 o versione successiva
- SDK Python MCP: `pip install "mcp[cli]>=2.3.0,<3"`
- Conoscenze di base della programmazione asincrona

## Differenze principali rispetto all'approccio SSE deprecato

Qui, l'approccio deprecato indica il trasporto HTTP+SSE legacy, non il
formato di risposta SSE usato da Streamable HTTP.

**Trasporto stdio (Standard attuale):**

- Semplice modello a processo secondario: il client avvia il server come processo figlio
- Comunicazione tramite i flussi stdin/e stdout con messaggi JSON-RPC
- Non richiede la configurazione di un server HTTP
- Nessun listener di rete per il processo server locale
- Debug e sviluppo più semplici

**Trasporto HTTP+SSE** (deprecato a partire da
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Richiede un server HTTP con endpoint SSE
- Configurazione più complessa con infrastruttura di server Web
- Ulteriori considerazioni sulla sicurezza per gli endpoint HTTP
- Ora sostituito da Streamable HTTP per gli scenari basati sul Web

### Creare un server con trasporto stdio

Per creare il nostro server stdio, dobbiamo:

1. **Importare le librerie necessarie** - Servono i componenti del server MCP e il trasporto stdio
2. **Creare un'istanza del server** - Definire il server con le relative funzionalità
3. **Definire gli strumenti** - Aggiungere le funzionalità che vogliamo esporre
4. **Configurare il trasporto** - Configurare la comunicazione stdio
5. **Eseguire il server** - Avviare il server e gestire i messaggi

Costruiamolo passo dopo passo:

### Passaggio 1: creare un server stdio di base

```python
import logging

from mcp.server import MCPServer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the server
server = MCPServer("example-stdio-server")

@server.tool()
def get_greeting(name: str) -> str:
    """Generate a personalized greeting"""
    return f"Hello, {name}! Welcome to MCP stdio server."

if __name__ == "__main__":
    # Run the server over the stdio transport
    server.run(transport="stdio")
```

### Passaggio 2: aggiungere altri strumenti

Aggiungi queste funzioni a `server.py` prima del blocco `if __name__ == "__main__"`
. Altrimenti il server si avvia prima che vengano registrate.

```python
@server.tool()
def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers"""
    return a + b

@server.tool()
def calculate_product(a: int, b: int) -> int:
    """Calculate the product of two numbers"""
    return a * b

@server.tool()
def get_server_info() -> dict:
    """Get information about this MCP server"""
    return {
        "server_name": "example-stdio-server",
        "version": "1.0.0",
        "transport": "stdio",
        "capabilities": ["tools"]
    }
```

### Passaggio 3: eseguire il server

Salva il codice come `server.py` ed eseguilo dalla riga di comando:

```bash
python server.py
```

Il server si avvierà e attenderà l'input da stdin. Comunica tramite messaggi JSON-RPC usando il trasporto stdio.

### Passaggio 4: testare con Inspector

Puoi testare il server con MCP Inspector:

1. Avvia Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Seleziona l'era del protocollo **moderno** e connettiti al server
3. Testa gli strumenti che hai creato

## Debug del server stdio

### Usare MCP Inspector

MCP Inspector è uno strumento utile per eseguire il debug e testare i server MCP. Ecco come usarlo con il server stdio:

1. **Avvia Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Seleziona la modalità del protocollo moderno e connettiti**, quindi testa il server:
   - Visualizza le funzionalità del server
   - Testa gli strumenti con parametri diversi
   - Monitora i messaggi JSON-RPC
   - Esegui il debug dei problemi di connessione

Se il tuo registro npm non fornisce Inspector 2.18.0, consulta l'
[alternativa di compilazione dal sorgente della CLI](../13-mcp-inspector/README.md#installation).

### Usare VS Code

Inspector avvia un proprio processo server. Un avvio di debug separato di VS Code
avvia un processo diverso, quindi i relativi punti di interruzione non rileveranno il server di Inspector
. Usa i log di stderr oppure collega un debugger al processo avviato dal
client.

### Suggerimenti comuni per il debug

- Usa `stderr` per i log: non scrivere mai in `stdout` perché è riservato ai messaggi MCP
- Assicurati che tutti i messaggi JSON-RPC siano delimitati da caratteri di nuova riga
- Inizia testando strumenti semplici, prima di aggiungere funzionalità complesse
- Usa Inspector per verificare i formati dei messaggi

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Connettere il server stdio a Claude Desktop

Dopo aver creato il server MCP stdio, puoi connetterlo a Claude Desktop
come host separato, se il client MCP supporta la versione del protocollo del server.
Per VS Code con Copilot, segui la
[lezione su VS Code](../04-vscode/README.md) invece.

### Configurazione

1. **Aggiungi una voce per un server MCP** a `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) oppure `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Crea il file se non esiste e conserva le voci già presenti.
   Sostituisci il percorso di esempio con il percorso assoluto del server:

   ```json
   {
     "mcpServers": {
       "example-stdio-server": {
         "command": "python",
         "args": ["path/to/your/server.py"]
       }
     }
   }
   ```

   Imposta `command` sull'eseguibile Python dell'ambiente in cui hai
   installato le dipendenze del server. Nei percorsi Windows, esegui l'escape delle barre rovesciate
   come `\\` in JSON.

2. **Riavvia Claude**: Chiudi e riapri Claude per caricare la nuova configurazione del server.

3. **Testa la connessione**: Avvia una conversazione con Claude e prova a usare gli strumenti del server:
   - "Puoi salutarmi usando lo strumento di saluto?"
   - "Calcola la somma di 15 e 27"
   - "Quali sono le informazioni sul server?"

### Esempio di server stdio TypeScript

La soluzione [TypeScript](solution/typescript/README.md) inclusa nel repository implementa questi quattro strumenti. Il suo entry point completo è:

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### Esempio di server stdio .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);

builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

var app = builder.Build();
await app.RunAsync();

[McpServerToolType]
public class Tools
{
    [McpServerTool, Description("Get a personalized greeting")]
    public string GetGreeting(string name)
    {
        return $"Hello, {name}! Welcome to MCP stdio server.";
    }

    [McpServerTool, Description("Calculate the sum of two numbers")]
    public int CalculateSum(int a, int b)
    {
        return a + b;
    }
}
```

## Riepilogo

In questa lezione aggiornata hai imparato a:

- Creare server MCP locali usando l'attuale **trasporto stdio**
- Distinguere il trasporto HTTP+SSE deprecato da stdio e Streamable HTTP
- Creare strumenti chiamabili dai client MCP
- Eseguire il debug del server con MCP Inspector
- Integrare il server stdio con VS Code e Claude

Stdio evita di aprire un listener HTTP per un processo figlio locale. Non
sostituisce l'autorizzazione, la progettazione sicura degli strumenti o il trasporto HTTP moderno per
le distribuzioni remote.


## Esercizio: testare il server stdio

Ora che hai creato il server stdio, testiamolo per assicurarci che funzioni correttamente.

### Prerequisiti

1. Assicurati di avere Node.js e npm disponibili per Inspector 2.18.0.
2. Salva il codice del server come `server.py`.

### Testare con Inspector

1. **Avvia Inspector con il tuo server**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Apri l'interfaccia Web**, seleziona la modalità del protocollo moderno e connettiti.

3. **Testa gli strumenti**: 
   - Prova lo strumento `get_greeting` con nomi diversi
   - Testa lo strumento `calculate_sum` con numeri diversi
   - Chiama lo strumento `get_server_info` per visualizzare i metadati del server

4. **Monitora la comunicazione**: Inspector mostra i messaggi JSON-RPC scambiati tra client e server.

### Cosa dovresti vedere

Quando il server si avvia correttamente, dovresti vedere:
- Le funzionalità del server elencate in Inspector
- Gli strumenti disponibili per i test
- Scambi di messaggi JSON-RPC riusciti
- Le risposte degli strumenti visualizzate nell'interfaccia

### Problemi comuni e soluzioni

**Il server non si avvia:**
- Verifica che tutte le dipendenze siano installate: `pip install "mcp[cli]>=2.3.0,<3"`
- Verifica la sintassi e l'indentazione di Python
- Controlla la presenza di messaggi di errore nella console

**Gli strumenti non vengono visualizzati:**
- Assicurati che siano presenti i `@server.tool()` decoratori
- Verifica che le funzioni degli strumenti siano definite prima di `main()`
- Verifica che il server sia configurato correttamente

**Problemi di connessione:**
- Assicurati che il server usi correttamente il trasporto stdio
- Verifica che non ci siano altri processi che causano interferenze
- Verifica la sintassi del comando Inspector

## Compito

Aggiungi uno strumento locale al server e testalo con diversi input. Se
decidi di chiamare un'API esterna, evita di inviare dati sensibili e considera la sua
risposta non attendibile.
## Soluzione

[Soluzione](./solution/README.md) Ecco una possibile soluzione con codice funzionante.

## Concetti chiave

Di seguito sono riportati i concetti chiave di questo capitolo:

- Il trasporto stdio è il meccanismo consigliato per i server MCP locali.
- Il trasporto stdio consente una comunicazione fluida tra server e client MCP tramite i flussi di input e output standard.
- Puoi usare sia Inspector sia Visual Studio Code per interagire direttamente con i server stdio, semplificando il debug e l'integrazione.

## Verifica la tua comprensione

Dove deve scrivere i log diagnostici un server stdio? Usa stderr; stdout trasporta
i messaggi MCP al client.

## Esempi 

- [Calcolatrice Java](../samples/java/calculator/README.md)
- [Calcolatrice .NET](../../../../03-GettingStarted/samples/csharp)
- [Calcolatrice JavaScript](../samples/javascript/README.md)
- [Calcolatrice TypeScript](../samples/typescript/README.md)
- [Calcolatrice Python](../../../../03-GettingStarted/samples/python) 

## Prossimi passi

Ora che hai imparato a creare server MCP con il trasporto stdio, puoi esplorare argomenti più avanzati:

- **Successivo**: [Streaming HTTP con MCP (Streamable HTTP)](../06-http-streaming/README.md) - Scopri l'altro meccanismo di trasporto supportato per i server remoti
- **Avanzate**: [Procedure consigliate per la sicurezza MCP](../../02-Security/README.md) - Implementa la sicurezza nei tuoi server MCP
- **Produzione**: [Strategie di distribuzione](../09-deployment/README.md) - Distribuisci i tuoi server in produzione

## Risorse aggiuntive

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [Specifiche MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Specifica corrente
- [Documentazione degli SDK MCP](https://github.com/modelcontextprotocol) - Riferimenti agli SDK per tutti i linguaggi
- [Esempi della community](../../06-CommunityContributions/README.md) - Altri esempi di server forniti dalla community

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->