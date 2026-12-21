# MCP stdio-server – .NET-løsning

Denne leksjonen tar for seg [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med den offisielle C# SDK 2.4.1.

## Oversikt

Denne løsningen kommuniserer via standard inn- og utdata i stedet for å åpne en HTTP-lytter. SDK-et håndterer oppdagelse, versjons- og kapabilitetsmetadata for hver forespørsel, og `resultType` felt.

## Dette lærer du

Start en stdio-server og undersøk de fire verktøyene.

## Forutsetninger

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) for Inspector 2.18.0
- Grunnleggende forståelse av .NET-avhengighetsinjeksjon
- Gå gjennom [stdio-leksjonen](../../README.md).

## Oppsett

Kjør disse kommandoene fra denne katalogen.

### Trinn 1: Gjenopprett avhengigheter

```bash
dotnet restore
```

### Trinn 2: Bygg prosjektet

```bash
dotnet build
```

## Kjøring av serveren

Stdio-serveren kjøres på en annen måte enn den gamle HTTP-baserte serveren. I stedet for å starte en webserver kommuniserer den via stdin/stdout:

```bash
dotnet run
```

**Viktig**: Det ser ut som serveren henger – dette er normalt! Den venter på JSON-RPC-meldinger fra stdin.
Serveren logger oppgitte navn og tall til stderr. Bruk ikke-sensitive
eksempler, og gå gjennom loggene før du deler dem.

## Testing av serveren

Følg [testinstruksjonene for .NET](../../../tests/dotnet/README.md) fra en fullstendig klone av repositoriet for automatiserte kontroller. De låser protokollversjonen `2026-07-28` og tester oppdagelse og alle de fire verktøyene.

### Metode 1: Bruke MCP Inspector (Anbefalt)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Dette vil:
1. Starte serveren som en underprosess
2. Åpne et nettgrensesnitt for testing
3. La deg teste alle serververktøyene interaktivt

### Metode 2: Direkte testing fra kommandolinjen

Vis verktøyene uten å åpne det interaktive brukergrensesnittet:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Hvis npm-registeret ditt ikke inneholder den fastlåste Inspector-utgaven,
[forklarer testinstruksjonene for .NET](../../../tests/dotnet/README.md) hvordan du kan
bygge den fra kildekoden. Behold `--protocol-era modern` for å unngå CLI-ens eldre
standardverdi.

### Tilgjengelige verktøy

Serveren tilbyr disse verktøyene:

- **add_numbers(a, b)**: Legg sammen to tall
- **multiply_numbers(a, b)**: Multipliser to tall
- **get_greeting(name)**: Generer en personlig hilsen
- **get_server_info()**: Hent informasjon om serveren

C# metodene kalles `AddNumbers`, `MultiplyNumbers`og så videre; MCP C# SDK-et publiserer dem i snake_case, så bruk disse navnene når du kaller verktøyene.

### Testing med Claude Desktop

Hvis du vil bruke denne serveren med Claude Desktop, legger du til denne konfigurasjonen i `claude_desktop_config.json`:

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

Bygg først, og bruk den absolutte banen til den kompilerte DLL-filen, fordi Claude
Desktop ikke starter serveren fra denne mappen. Dette sørger også for at byggutdata
holdes utenfor stdio-protokollstrømmen.

## Prosjektstruktur

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Valg av transport

Denne konsollapplikasjonen bruker `Host.CreateApplicationBuilder()` og `WithStdioServerTransport()`. For en nettverkstjeneste kan du bruke det separate eksempelet med [Streamable HTTP](../../../06-http-streaming/solution/dotnet/README.md), som bruker ASP.NET Core og `app.MapMcp()`.

**Merknad om eldre løsninger:** HTTP+SSE er foreldet. Streamable HTTP støttes fortsatt; det er ikke samme transport som den foreldede HTTP+SSE-tilnærmingen.

## Utviklingsfunksjoner

- **Avhengighetsinjeksjon**: Full DI-støtte for tjenester og logging
- **Strukturert logging**: Riktig logging til stderr ved hjelp av `ILogger<T>`
- **Verktøyattributter**: Ryddig verktøydefinisjon ved hjelp av `[McpServerTool]` attributter
- **Asynkron støtte**: Alle verktøy støtter asynkrone operasjoner
- **Feilhåndtering**: Robust feilhåndtering og logging

## Utviklingstips

- Bruk `ILogger` til logging (skriv aldri direkte til stdout)
- Bygg med `dotnet build` før testing
- Test med Inspector for visuell feilsøking
- All logging går til stderr: `Program.cs` setter `LogToStandardErrorThreshold = LogLevel.Trace` på konsollloggeren, som som standard skriver til stdout
- Serveren håndterer signaler for kontrollert avslutning

Denne løsningen demonstrerer stdio-transport med .NET og den gjeldende MCP
spesifikasjonen.

## Feilsøking

Hvis Inspector ikke kan starte serveren, må du kontrollere at `dotnet build` er fullført, og at
den kompilerte DLL-filen finnes på banen som er vist ovenfor.

## Test forståelsen din

Hvorfor bør serverlogger skrives til stderr? Stdout overfører MCP-meldinger til klienten.

## Sammendrag

Serveren håndterer verktøykall via stdio uten å åpne en HTTP-port.

## Hva nå?

Fortsett med [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->