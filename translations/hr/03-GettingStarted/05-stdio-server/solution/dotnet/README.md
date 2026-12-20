# MCP stdio poslužitelj – .NET rješenje

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s službenim C# SDK-om 2.4.1.

## Pregled

Ovo rješenje komunicira putem standardnog ulaza i izlaza umjesto da otvara HTTP poslužitelj. SDK implementira otkrivanje, metapodatke o verziji i mogućnostima za svaki zahtjev te `resultType` polja.

## Što ćete naučiti

Pokrenuti stdio poslužitelj i pregledati njegova četiri alata.

## Preduvjeti

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (okruženje za izvođenje 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) za Inspector 2.18.0
- Osnovno poznavanje ubrizgavanja ovisnosti u .NET-u
- Pregledajte [lekciju o stdio-u](../../README.md).

## Upute za postavljanje

Pokrenite ove naredbe iz ovog direktorija.

### 1. korak: Vratite ovisnosti

```bash
dotnet restore
```

### 2. korak: Izgradite projekt

```bash
dotnet build
```

## Pokretanje poslužitelja

Stdio poslužitelj pokreće se drukčije od starog poslužitelja temeljenog na HTTP-u. Umjesto pokretanja web-poslužitelja, komunicira putem standardnog ulaza/i standardnog izlaza:

```bash
dotnet run
```

**Važno**: Činit će se da je poslužitelj zapeo – to je normalno! Čeka JSON-RPC poruke sa standardnog ulaza.
Poslužitelj zapisuje dostavljena imena i brojeve na standardni izlaz za pogreške. Upotrebljavajte nesenzitivne
primjere i pregledajte zapisnike prije dijeljenja.

## Testiranje poslužitelja

Za automatizirane provjere slijedite [upute za testiranje .NET-a](../../../tests/dotnet/README.md) iz potpunog klona repozitorija. One fiksiraju verziju protokola `2026-07-28` i provjeravaju otkrivanje te sva četiri alata.

### 1. način: Upotreba MCP Inspectora (Preporučeno)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Ovo će:
1. Pokrenuti vaš poslužitelj kao podproces
2. Otvoriti web-sučelje za testiranje
3. Omogućiti interaktivno testiranje svih alata poslužitelja

### 2. način: Izravno testiranje iz naredbenog retka

Popis alata možete prikazati bez otvaranja interaktivnog sučelja:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Ako vaš npm registar ne sadrži fiksno izdanje Inspectora,
[upute za testiranje .NET-a](../../../tests/dotnet/README.md) objašnjavaju kako ga
izgraditi iz izvornog koda. Zadržite `--protocol-era modern` kako biste izbjegli naslijeđenu
zadanu postavku.

### Dostupni alati

Poslužitelj nudi sljedeće alate:

- **add_numbers(a, b)**: Zbrojiti dva broja
- **multiply_numbers(a, b)**: Pomnožiti dva broja
- **get_greeting(name)**: Generirati personalizirani pozdrav
- **get_server_info()**: Dohvatiti informacije o poslužitelju

Metode C# nazivaju se `AddNumbers`, `MultiplyNumbers`i tako dalje; MCP C# SDK ih objavljuje u snake_casesnake_case obliku, stoga upotrebljavajte ta imena pri pozivanju alata.

### Testiranje s aplikacijom Claude Desktop

Da biste ovaj poslužitelj upotrebljavali s aplikacijom Claude Desktop, dodajte ovu konfiguraciju u svoju `claude_desktop_config.json`:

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

Najprije izgradite projekt i upotrijebite apsolutnu putanju do prevedene DLL datoteke jer Claude
Desktop ne pokreće poslužitelj iz ove mape. Time se izlaz izgradnje također drži
izvan toka stdio protokola.

## Struktura projekta

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Odabir transporta

Ova konzolna aplikacija upotrebljava `Host.CreateApplicationBuilder()` i `WithStdioServerTransport()`. Za mrežnu uslugu upotrijebite zaseban primjer [Streamable HTTP](../../../06-http-streaming/solution/dotnet/README.md), koji upotrebljava ASP.NET Core i `app.MapMcp()`.

**Napomena o zastarjelim tehnologijama:** HTTP+SSE je zastario. Streamable HTTP i dalje je podržan; to nije isti transport kao zastarjeli pristup HTTP+SSE.

## Značajke za razvoj

- **Ubrizgavanje ovisnosti**: Potpuna podrška za DI za usluge i zapisivanje
- **Strukturirano zapisivanje**: Ispravno zapisivanje na standardni izlaz za pogreške pomoću `ILogger<T>`
- **Atributi alata**: Čista definicija alata pomoću `[McpServerTool]` atributa
- **Asinkrona podrška**: Svi alati podržavaju asinkrone operacije
- **Obrada pogrešaka**: Pouzdana obrada pogrešaka i zapisivanje

## Savjeti za razvoj

- Upotrebljavajte `ILogger` za zapisivanje (nikad nemojte izravno pisati na standardni izlaz)
- Izgradite projekt pomoću `dotnet build` prije testiranja
- Testirajte pomoću Inspectora radi vizualnog otklanjanja pogrešaka
- Svi se zapisi šalju na standardni izlaz za pogreške: `Program.cs` postavlja `LogToStandardErrorThreshold = LogLevel.Trace` za zapisivač konzole, čije je zadano odredište standardni izlaz
- Poslužitelj podržava signale za uredno gašenje

Ovo rješenje prikazuje stdio transport pomoću .NET-a i aktualne specifikacije MCP-a
specifikacije.

## Otklanjanje poteškoća

Ako Inspector ne može pokrenuti poslužitelj, provjerite je li `dotnet build` dovršeno i
postoji li prevedena DLL datoteka na prethodno prikazanoj putanji.

## Provjerite svoje razumijevanje

Zašto bi se zapisnici poslužitelja trebali slati na standardni izlaz za pogreške? Standardni izlaz prenosi MCP poruke klijentu.

## Sažetak

Poslužitelj obrađuje pozive alata putem stdio-a bez otvaranja HTTP priključka.

## Što slijedi

Nastavite s primjerom [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->