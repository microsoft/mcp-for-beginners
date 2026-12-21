# MCP stdio-server – .NET-i lahendus

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) koos ametliku C# SDK-ga 2.4.1.

## Ülevaade

See lahendus suhtleb standardse sisendi ja väljundi kaudu, selle asemel et avada HTTP-kuulari. SDK tegeleb avastamise, päringupõhiste versiooni- ja võimekusmetaandmete ning `resultType` väljadega.

## Mida õpid

Käivita stdio-server ja uuri selle nelja tööriista.

## Eeltingimused

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (käituskeskkond 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) Inspectori 2.18.0 jaoks
- .NET-i sõltuvussüstimise algteadmised
- Vaata üle [stdio-õppetund](../../README.md).

## Seadistusjuhised

Käivita need käsud sellest kataloogist.

### 1. samm: sõltuvuste taastamine

```bash
dotnet restore
```

### 2. samm: projekti kompileerimine

```bash
dotnet build
```

## Serveri käivitamine

stdio-server töötab teisiti kui vana HTTP-põhine server. Veebiserveri käivitamise asemel suhtleb see stdin/stdout-i kaudu:

```bash
dotnet run
```

**Tähtis**: Näib, et server hangub – see on normaalne! See ootab stdin-i kaudu JSON-RPC-sõnumeid.
Server logib esitatud nimed ja arvud stderr-i. Kasuta mittetundlikke
näiteid ja vaata logid enne jagamist üle.

## Serveri testimine

Automaatsete kontrollide jaoks järgi juhiseid, mis on kirjas jaotises [.NET-i testimisjuhised](../../../tests/dotnet/README.md) täielikust hoidla kloonist. Need fikseerivad protokolli versiooni `2026-07-28` ning testivad avastamist ja kõiki nelja tööriista.

### 1. meetod: MCP Inspectoriga (Soovitatav)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

See teeb järgmist:
1. Käivitab serveri alamprotsessina
2. Avab testimiseks veebiliidese
3. Võimaldab kõiki serveri tööriistu interaktiivselt testida

### 2. meetod: otse käsurealt testimine

Loetle tööriistad interaktiivset kasutajaliidest avamata:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Kui sinu npm-i registris pole fikseeritud Inspectori väljalaset, siis
[.NET-i testimisjuhised](../../../tests/dotnet/README.md) selgitavad, kuidas seda
lähtekoodist kompileerida. Jäta `--protocol-era modern` CLI vana
vaikeseadistuse vältimiseks.

### Saadaolevad tööriistad

Server pakub järgmisi tööriistu:

- **add_numbers(a, b)**: Liidab kaks arvu
- **multiply_numbers(a, b)**: Korrutab kaks arvu
- **get_greeting(name)**: Loob isikupärastatud tervituse
- **get_server_info()**: Hangib serveri teabe

C# meetodeid kutsutakse nimedega `AddNumbers`, `MultiplyNumbers`, ja nii edasi; MCP C# SDK avaldab need kujul snake_casesnake_case-vormingus, seega kasuta tööriistade kutsumisel neid nimesid.

### Testimine Claude Desktopiga

Selle serveri kasutamiseks Claude Desktopiga lisa see konfiguratsioon oma `claude_desktop_config.json`:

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

Kompileeri esmalt projekt ja kasuta kompileeritud DLL-i absoluutset teed, sest Claude
Desktop ei käivita serverit sellest kataloogist. Nii ei satu ka kompileerimise väljund
stdio-protokolli voogu.

## Projekti struktuur

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Transpordiviisi valik

See konsoolirakendus kasutab `Host.CreateApplicationBuilder()` ja `WithStdioServerTransport()`. Võrguteenuse jaoks kasuta eraldi näidet [Streamable HTTP](../../../06-http-streaming/solution/dotnet/README.md), mis kasutab ASP.NET Core'i ja `app.MapMcp()`.

**Märkus pärandlahenduse kohta:** HTTP+SSE on aegunud. Streamable HTTP on endiselt toetatud; see pole sama transpordiviis kui aegunud HTTP+SSE-lahendus.

## Arendusfunktsioonid

- **Sõltuvussüstimine**: Täielik DI tugi teenustele ja logimisele
- **Struktureeritud logimine**: Korralik logimine stderr-i, kasutades `ILogger<T>`
- **Tööriistaatribuudid**: Selge tööriista definitsioon, kasutades `[McpServerTool]` atribuute
- **Asünkroonne tugi**: Kõik tööriistad toetavad asünkroonseid toiminguid
- **Vigade käsitlemine**: Sujuv vigade käsitlemine ja logimine

## Arendusnõuanded

- Kasuta `ILogger` logimiseks (ära kunagi kirjuta otse stdout-i)
- Enne testimist kompileeri käsuga `dotnet build` järk
- Visuaalseks silumiseks testi Inspectoriga
- Kogu logimine suunatakse stderr-i: `Program.cs` seadistab `LogToStandardErrorThreshold = LogLevel.Trace` konsoolilogija puhul, mille vaikimisi sihtkoht on stdout
- Server käsitleb korrektse sulgemise signaale

See lahendus demonstreerib stdio-transporti .NET-i ja praeguse MCP
spetsifikatsiooni abil.

## Tõrkeotsing

Kui Inspector ei suuda serverit käivitada, kontrolli, kas `dotnet build` on lõpule jõudnud ja
kompileeritud DLL asub eespool näidatud teel.

## Kontrolli oma arusaamist

Miks peaks serveri logid suunama stderr-i? Stdout kannab MCP-sõnumid kliendile.

## Kokkuvõte

Server käsitleb tööriistakutseid stdio kaudu, avamata HTTP-porti.

## Edasi

Jätka teemaga [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->