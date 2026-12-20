# Strežnik MCP stdio – rešitev .NET

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) z uradnim C## SDK 2.4.1.

## Pregled

Ta rešitev komunicira prek standardnega vhoda in izhoda, namesto da bi odprla poslušalnik HTTP. SDK izvaja odkrivanje, metapodatke o različici in zmogljivostih za vsako zahtevo ter `resultType` polja.

## Kaj se boste naučili

Zagnati strežnik stdio in pregledati njegova štiri orodja.

## Predpogoji

- [SDK za .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (izvajalno okolje 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) za Inspector 2.18.0
- Osnovno poznavanje vbrizgavanja odvisnosti v .NET
- Oglejte si [lekcijo o stdio](../../README.md).

## Navodila za nastavitev

Te ukaze zaženite iz tega imenika.

### 1. korak: obnovite odvisnosti

```bash
dotnet restore
```

### 2. korak: zgradite projekt

```bash
dotnet build
```

## Zagon strežnika

Strežnik stdio deluje drugače kot stari strežnik, ki je temeljil na HTTP. Namesto da bi zagnal spletni strežnik, komunicira prek stdin/stdout:

```bash
dotnet run
```

**Pomembno**: Videti bo, kot da je strežnik zastal – to je normalno! Čaka na sporočila JSON-RPC iz stdin.
Strežnik zapisuje posredovana imena in številke v stderr. Uporabljajte neobčutljive
primere in pred deljenjem preglejte dnevnike.

## Testiranje strežnika

Za avtomatizirana preverjanja upoštevajte [navodila za testiranje .NET](../../../tests/dotnet/README.md) iz popolne kopije repozitorija. Ta določajo različico protokola `2026-07-28` ter preverjajo odkrivanje in vsa štiri orodja.

### 1. način: uporaba MCP Inspectorja (Priporočeno)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

To bo:
1. zagnalo vaš strežnik kot podproces
2. odprlo spletni vmesnik za testiranje
3. omogočilo interaktivno testiranje vseh orodij strežnika

### 2. način: neposredno testiranje v ukazni vrstici

Izpišite seznam orodij, ne da bi odprli interaktivni uporabniški vmesnik:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Če vaš register npm ne vsebuje določene izdaje Inspectorja,
[navodila za testiranje .NET](../../../tests/dotnet/README.md) pojasnjujejo, kako ga
zgraditi iz izvorne kode. Ohranite `--protocol-era modern` da se izognete staremu
privzetemu vedenju CLI-ja.

### Razpoložljiva orodja

Strežnik ponuja naslednja orodja:

- **add_numbers(a, b)**: Sešteje dve števili
- **multiply_numbers(a, b)**: Pomnoži dve števili
- **get_greeting(name)**: Ustvari osebno prilagojen pozdrav
- **get_server_info()**: Pridobi podatke o strežniku

Metode C## se imenujejo `AddNumbers`, `MultiplyNumbers`, in tako naprej; MCP C## SDK jih objavi v obliki snake_casesnake_case, zato ta imena uporabite pri klicanju orodij.

### Testiranje s Claude Desktop

Če želite ta strežnik uporabljati s Claude Desktop, dodajte to konfiguracijo v `claude_desktop_config.json`:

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

Najprej zgradite projekt in uporabite absolutno pot do prevedene datoteke DLL, saj Claude
Desktop strežnika ne zažene iz te mape. S tem tudi preprečite, da bi se izpis gradnje
pomešal v tok protokola stdio.

## Struktura projekta

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Izbira prenosa

Ta konzolna aplikacija uporablja `Host.CreateApplicationBuilder()` in `WithStdioServerTransport()`. Za omrežno storitev uporabite ločen primer [Streamable HTTP](../../../06-http-streaming/solution/dotnet/README.md), ki uporablja ASP.NET Core in `app.MapMcp()`.

**Opomba o zastarelem:** HTTP+SSE je zastarel. Streamable HTTP je še vedno podprt; ne gre za isti prenos kot pri zastarelem pristopu HTTP+SSE.

## Razvojne funkcije

- **Vbrizgavanje odvisnosti**: Polna podpora za DI za storitve in beleženje
- **Strukturirano beleženje**: Ustrezno beleženje v stderr z uporabo `ILogger<T>`
- **Atributi orodij**: Čista definicija orodja z uporabo `[McpServerTool]` atributov
- **Podpora za asinhrono izvajanje**: Vsa orodja podpirajo asinhrone operacije
- **Obravnava napak**: Ustrezna obravnava napak in beleženje

## Nasveti za razvoj

- Uporabljajte `ILogger` za beleženje (nikoli ne zapisujte neposredno v stdout)
- Zgradite z ukazom `dotnet build` pred testiranjem
- Za vizualno razhroščevanje testirajte z Inspectorjem
- Vsi dnevniki se zapisujejo v stderr: `Program.cs` nastavi `LogToStandardErrorThreshold = LogLevel.Trace` za zapisovalnik konzole, katerega privzeti cilj je stdout
- Strežnik pravilno obdela signale za zaustavitev

Ta rešitev prikazuje prenos stdio z uporabo .NET in aktualne specifikacije MCP
.

## Odpravljanje težav

Če Inspector ne more zagnati strežnika, preverite, ali se je `dotnet build` končalo in ali
prevedena datoteka DLL obstaja na zgoraj navedeni poti.

## Preverite svoje razumevanje

Zakaj je treba dnevnike strežnika zapisovati v stderr? Stdout prenaša sporočila MCP do odjemalca.

## Povzetek

Strežnik obravnava klice orodij prek stdio, ne da bi odprl vrata HTTP.

## Kaj sledi

Nadaljujte s primerom [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->