# MCP stdio serveris – .NET sprendimas

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) su oficialiu C# SDK 2.4.1.

## Apžvalga

Šis sprendimas komunikuoja per standartinę įvestį ir išvestį, o ne atidaro HTTP klausyklę. SDK įgyvendina aptikimą, kiekvienos užklausos versijos ir galimybių metaduomenis bei `resultType` laukus.

## Ko išmoksite

Paleisti stdio serverį ir peržiūrėti keturis jo įrankius.

## Būtinosios sąlygos

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (vykdymo aplinka 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) skirta Inspector 2.18.0
- Pagrindinis .NET priklausomybių įterpimo supratimas
- Peržiūrėkite [stdio pamoką](../../README.md).

## Sąrankos instrukcijos

Vykdykite šias komandas iš šio katalogo.

### 1 veiksmas: atkurkite priklausomybes

```bash
dotnet restore
```

### 2 veiksmas: sukurkite projektą

```bash
dotnet build
```

## Serverio paleidimas

stdio serveris veikia kitaip nei senasis HTTP pagrindu veikiantis serveris. Užuot paleidęs žiniatinklio serverį, jis komunikuoja per stdin/stdout:

```bash
dotnet run
```

**Svarbu**: Atrodys, kad serveris pakibo – tai normalu! Jis laukia JSON-RPC pranešimų iš stdin.
Serveris pateiktus vardus ir skaičius registruoja stderr. Naudokite nejautrius
pavyzdžius ir prieš bendrindami peržiūrėkite žurnalus.

## Serverio testavimas

Automatizuotoms patikroms vadovaukitės [.NET testavimo instrukcijomis](../../../tests/dotnet/README.md) iš viso saugyklos klono. Jose nustatoma protokolo versija `2026-07-28` ir tikrinamas aptikimas bei visi keturi įrankiai.

### 1 metodas: MCP Inspector naudojimas (Rekomenduojama)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Taip bus:
1. paleistas jūsų serveris kaip antrinis procesas
2. atidaryta žiniatinklio sąsaja testavimui
3. sudaryta galimybė interaktyviai išbandyti visus serverio įrankius

### 2 metodas: tiesioginis testavimas komandinėje eilutėje

Išvardykite įrankius neatidarydami interaktyviosios sąsajos:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Jei jūsų npm registre nėra nurodytos Inspector laidos,
[.NET testavimo instrukcijose](../../../tests/dotnet/README.md) paaiškinta, kaip
sukurti jį iš pradinio kodo. Palikite `--protocol-era modern` kad išvengtumėte senosios CLI
numatytosios reikšmės.

### Prieinami įrankiai

Serveris teikia šiuos įrankius:

- **add_numbers(a, b)**: Sudėti du skaičius
- **multiply_numbers(a, b)**: Padauginti du skaičius
- **get_greeting(name)**: Sugeneruoti asmeninį pasisveikinimą
- **get_server_info()**: Gauti informaciją apie serverį

C# metodai vadinami `AddNumbers`, `MultiplyNumbers`, ir taip toliau; MCP C# SDK juos skelbia formatu snake_case, todėl kviesdami įrankius naudokite šiuos pavadinimus.

### Testavimas naudojant Claude Desktop

Norėdami naudoti šį serverį su Claude Desktop, įtraukite šią konfigūraciją į `claude_desktop_config.json`:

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

Pirmiausia sukurkite projektą ir nurodykite absoliutų kompiliuoto DLL kelią, nes Claude
Desktop nepaleidžia serverio iš šio katalogo. Taip pat užtikrinama, kad kūrimo išvestis
nepatektų į stdio protokolo srautą.

## Projekto struktūra

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Transporto pasirinkimas

Ši konsolės programa naudoja `Host.CreateApplicationBuilder()` ir `WithStdioServerTransport()`. Tinklo paslaugai naudokite atskirą pavyzdį [„Streamable HTTP“](../../../06-http-streaming/solution/dotnet/README.md), kuriame naudojamas ASP.NET Core ir `app.MapMcp()`.

**Pastaba apie pasenusį sprendimą:** HTTP+SSE nebepalaikomas. „Streamable HTTP“ tebėra palaikomas; tai nėra tas pats transportas kaip nebepalaikomas HTTP+SSE būdas.

## Kūrimo funkcijos

- **Priklausomybių įterpimas**: Visapusiškas DI palaikymas paslaugoms ir registravimui
- **Struktūrizuotas registravimas**: Tinkamas registravimas į stderr naudojant `ILogger<T>`
- **Įrankių atributai**: Aiškus įrankių apibrėžimas naudojant `[McpServerTool]` atributus
- **Asinchroninis palaikymas**: Visi įrankiai palaiko asinchronines operacijas
- **Klaidų tvarkymas**: Tinkamas klaidų tvarkymas ir registravimas

## Kūrimo patarimai

- Naudokite `ILogger` registravimui (niekada nerašykite tiesiogiai į stdout)
- Prieš testuodami sukurkite projektą naudodami `dotnet build` prieš testavimą
- Vizualiniam derinimui testuokite naudodami Inspector
- Visi žurnalai rašomi į stderr: `Program.cs` nustato `LogToStandardErrorThreshold = LogLevel.Trace` konsolės registratoriaus reikšmę, kurios numatytoji paskirties vieta yra stdout
- Serveris tinkamai apdoroja uždarymo signalus

Šiame sprendime demonstruojamas stdio transportas naudojant .NET ir dabartinę MCP
specifikaciją.

## Trikčių šalinimas

Jei Inspector negali paleisti serverio, patikrinkite, ar `dotnet build` baigtas ir
sukompiliuotas DLL yra anksčiau nurodytame kelyje.

## Pasitikrinkite, ką išmokote

Kodėl serverio žurnalai turi būti rašomi į stderr? Stdout perduoda MCP pranešimus klientui.

## Santrauka

Serveris apdoroja įrankių iškvietimus per stdio neatidarydamas HTTP prievado.

## Kas toliau

Tęskite mokydamiesi apie [„Streamable HTTP“](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->