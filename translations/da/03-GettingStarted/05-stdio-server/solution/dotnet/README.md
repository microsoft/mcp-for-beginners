# MCP stdio-server – .NET-løsning

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med det officielle C# SDK 2.4.1.

## Oversigt

Denne løsning kommunikerer via standard input og output i stedet for at åbne en HTTP-lytter. SDK'et implementerer discovery, versions- og kapabilitetsmetadata for hver anmodning samt `resultType` felter.

## Det lærer du

Start en stdio-server, og undersøg dens fire værktøjer.

## Forudsætninger

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) til Inspector 2.18.0
- Grundlæggende forståelse af .NET dependency injection
- Gennemgå [stdio-lektionen](../../README.md).

## Konfigurationsvejledning

Kør disse kommandoer fra denne mappe.

### Trin 1: Gendan afhængigheder

```bash
dotnet restore
```

### Trin 2: Byg projektet

```bash
dotnet build
```

## Kørsel af serveren

Stdio-serveren kører anderledes end den gamle HTTP-baserede server. I stedet for at starte en webserver kommunikerer den via stdin/stdout:

```bash
dotnet run
```

**Vigtigt**: Serveren ser ud til at hænge – det er normalt! Den venter på JSON-RPC-meddelelser fra stdin.
Serveren logger de angivne navne og tal til stderr. Brug ikke-følsomme
eksempler, og gennemgå logfilerne, før du deler dem.

## Test af serveren

Følg [.NET-testvejledningen](../../../tests/dotnet/README.md) fra en fuld klon af repositoriet for at udføre automatiserede kontroller. Den fastlåser protokolversionen `2026-07-28` og tester discovery og alle fire værktøjer.

### Metode 1: Brug MCP Inspector (Anbefalet)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Dette vil:
1. Starte din server som en underproces
2. Åbne en webgrænseflade til test
3. Give dig mulighed for at teste alle serverens værktøjer interaktivt

### Metode 2: Direkte test fra kommandolinjen

Vis værktøjerne uden at åbne den interaktive brugergrænseflade:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Hvis dit npm-register ikke indeholder den fastlåste Inspector-version,
[.NET-testvejledningen](../../../tests/dotnet/README.md) forklarer, hvordan du
bygger den fra kildekoden. Behold `--protocol-era modern` for at undgå CLI'ens ældre
standardindstilling.

### Tilgængelige værktøjer

Serveren stiller disse værktøjer til rådighed:

- **add_numbers(a, b)**: Læg to tal sammen
- **multiply_numbers(a, b)**: Multiplicer to tal
- **get_greeting(name)**: Generér en personlig hilsen
- **get_server_info()**: Hent oplysninger om serveren

C# metoderne kaldes `AddNumbers`, `MultiplyNumbers`, og så videre; MCP C# SDK'et offentliggør dem i snake_case, så brug disse navne, når du kalder værktøjerne.

### Test med Claude Desktop

Hvis du vil bruge denne server med Claude Desktop, skal du tilføje denne konfiguration til din `claude_desktop_config.json`:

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

Byg først projektet, og brug den absolutte sti til den kompilerede DLL, fordi Claude
Desktop ikke starter serveren fra denne mappe. Det sørger også for, at byggeoutput
holdes ude af stdio-protokolstrømmen.

## Projektstruktur

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Valg af transport

Denne konsolapplikation bruger `Host.CreateApplicationBuilder()` og `WithStdioServerTransport()`. Til en netværkstjeneste skal du bruge det separate eksempel med [Streamable HTTP](../../../06-http-streaming/solution/dotnet/README.md), som bruger ASP.NET Core og `app.MapMcp()`.

**Bemærkning om den ældre løsning:** HTTP+SSE er forældet. Streamable HTTP understøttes stadig; det er ikke den samme transport som den forældede HTTP+SSE-tilgang.

## Udviklingsfunktioner

- **Dependency Injection**: Fuld DI-understøttelse af tjenester og logning
- **Struktureret logning**: Korrekt logning til stderr ved hjælp af `ILogger<T>`
- **Værktøjsattributter**: Ren værktøjsdefinition ved hjælp af `[McpServerTool]` attributter
- **Asynkron understøttelse**: Alle værktøjer understøtter asynkrone handlinger
- **Fejlhåndtering**: Robust fejlhåndtering og logning

## Udviklingstip

- Brug `ILogger` til logning (skriv aldrig direkte til stdout)
- Byg med `dotnet build` før test
- Test med Inspector for visuel fejlfinding
- Al logning sendes til stderr: `Program.cs` indstiller `LogToStandardErrorThreshold = LogLevel.Trace` på konsolloggeren, hvis standardmål er stdout
- Serveren håndterer signaler om kontrolleret nedlukning

Denne løsning demonstrerer stdio-transport med .NET og den aktuelle MCP
specifikation.

## Fejlfinding

Hvis Inspector ikke kan starte serveren, skal du kontrollere, at `dotnet build` er gennemført, og at
den kompilerede DLL findes på stien vist ovenfor.

## Tjek din forståelse

Hvorfor skal serverlogfiler sendes til stderr? Stdout indeholder MCP-meddelelser til klienten.

## Opsummering

Serveren håndterer værktøjskald via stdio uden at åbne en HTTP-port.

## Næste trin

Fortsæt med [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->