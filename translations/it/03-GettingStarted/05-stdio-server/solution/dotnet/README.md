# Server MCP stdio - soluzione .NET

Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) con l'SDK C# SDK 2.4.1.

## Panoramica

Questa soluzione comunica tramite input e output standard anziché aprire un listener HTTP. L'SDK implementa l'individuazione, i metadati della versione e delle funzionalità per ogni richiesta e i `resultType` campi.

## Cosa imparerai

Avviare un server stdio ed esaminarne i quattro strumenti.

## Prerequisiti

- [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) per Inspector 2.18.0
- Conoscenze di base dell'inserimento delle dipendenze in .NET
- Consulta la [lezione sullo stdio](../../README.md).

## Istruzioni di configurazione

Esegui questi comandi da questa directory.

### Passaggio 1: Ripristina le dipendenze

```bash
dotnet restore
```

### Passaggio 2: Compila il progetto

```bash
dotnet build
```

## Esecuzione del server

Il server stdio funziona in modo diverso dal vecchio server basato su HTTP. Invece di avviare un server web, comunica tramite stdin/stdout:

```bash
dotnet run
```

**Importante**: Il server sembrerà bloccarsi: è normale! È in attesa di messaggi JSON-RPC da stdin.
Il server registra su stderr i nomi e i numeri forniti. Usa
esempi non sensibili e controlla i log prima di condividerli.

## Test del server

Per i controlli automatizzati, segui [le istruzioni per i test .NET](../../../tests/dotnet/README.md) di un clone completo del repository. Fissano la versione del protocollo `2026-07-28` e verificano l'individuazione e tutti e quattro gli strumenti.

### Metodo 1: Usare MCP Inspector (Consigliato)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Questo consentirà di:
1. Avviare il server come sottoprocesso
2. Aprire un'interfaccia web per i test
3. Testare interattivamente tutti gli strumenti del server

### Metodo 2: Test diretto dalla riga di comando

Elenca gli strumenti senza aprire l'interfaccia interattiva:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Se il tuo registro npm non contiene la versione fissata di Inspector, le
[istruzioni per i test .NET](../../../tests/dotnet/README.md) spiegano come
compilarlo dal codice sorgente. Mantieni `--protocol-era modern` per evitare il comportamento predefinito legacy della CLI
.

### Strumenti disponibili

Il server offre questi strumenti:

- **add_numbers(a, b)**: Somma due numeri
- **multiply_numbers(a, b)**: Moltiplica due numeri
- **get_greeting(name)**: Genera un saluto personalizzato
- **get_server_info()**: Ottieni informazioni sul server

I metodi C# si chiamano `AddNumbers`, `MultiplyNumbers`e così via; l'SDK MCP C# li pubblica in snake_case, quindi usa questi nomi quando richiami gli strumenti.

### Test con Claude Desktop

Per usare questo server con Claude Desktop, aggiungi questa configurazione al tuo `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

Compila prima il progetto e usa il percorso assoluto del file DLL compilato, perché Claude
Desktop non avvia il server da questa cartella. In questo modo anche l'output della compilazione
rimane fuori dal flusso del protocollo stdio.

## Struttura del progetto

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Scelta del trasporto

Questa applicazione console usa `Host.CreateApplicationBuilder()` e `WithStdioServerTransport()`. Per un servizio di rete, usa l'esempio separato di [HTTP Streamable](../../../06-http-streaming/solution/dotnet/README.md), che usa ASP.NET Core e `app.MapMcp()`.

**Nota sulle funzionalità legacy:** HTTP+SSE è deprecato. HTTP Streamable è ancora supportato; non è lo stesso trasporto dell'approccio HTTP+SSE deprecato.

## Funzionalità di sviluppo

- **Inserimento delle dipendenze**: Supporto completo per DI per i servizi e la registrazione dei log
- **Registrazione strutturata**: Registrazione corretta su stderr tramite `ILogger<T>`
- **Attributi degli strumenti**: Definizione chiara degli strumenti tramite `[McpServerTool]` attributi
- **Supporto asincrono**: Tutti gli strumenti supportano le operazioni asincrone
- **Gestione degli errori**: Gestione e registrazione degli errori senza interruzioni

## Suggerimenti per lo sviluppo

- Usa `ILogger` per la registrazione dei log (non scrivere mai direttamente su stdout)
- Compila con `dotnet build` prima di eseguire i test
- Esegui i test con Inspector per il debug visivo
- Tutti i log vengono inviati a stderr: `Program.cs` imposta `LogToStandardErrorThreshold = LogLevel.Trace` nel logger della console, la cui destinazione predefinita è stdout
- Il server gestisce correttamente i segnali di arresto

Questa soluzione mostra il trasporto stdio con .NET e la specifica MCP
attuale.

## Risoluzione dei problemi

Se Inspector non riesce ad avviare il server, verifica che `dotnet build` sia stato completato e che
il file DLL compilato esista nel percorso indicato sopra.

## Verifica la tua comprensione

Perché i log del server devono essere inviati a stderr? Stdout trasporta i messaggi MCP al client.

## Riepilogo

Il server gestisce le chiamate agli strumenti tramite stdio senza aprire una porta HTTP.

## Prossimi passi

Continua con [HTTP Streamable](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->