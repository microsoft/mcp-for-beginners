# Lokalno preizkusite vzorce .NET

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Uporablja uradni C# SDK 2.4.1.

## Kaj se boste naučili

To neobvezno gradivo za srednje zahtevne uporabite skupaj z lekcijo
[Preizkušanje in odpravljanje napak](../../08-testing/README.md).
To je del ocene trajanja te lekcije, ki znaša 45–90 minut, brez časa za nastavitev.
Zgradili boste vzorce, izvedli eno lokalno preverjanje na petih strežnikih in razlikovali
rezultat orodja od preizkusa delujočega modela.

## Predpogoji

Opravite lekcijo [Prvi strežnik .NET](../../01-first-server/solution/dotnet/README.md).
Za osvežitev znanja o odjemalcih, orodjih in prenosih glejte
[Osnovni koncepti](../../../01-CoreConcepts/README.md).
Uporabite popoln klon repozitorija, PowerShell 7 in
[SDK za .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(okolje izvajanja 10.0.15). Samo okolje izvajanja ne more zgraditi vzorcev.

Če SDK ni v `PATH`, nastavite `DOTNET_HOST_PATH` na njegovo `dotnet`
izvršno datoteko in `DOTNET_ROOT` na njegov namestitveni imenik.

## Kako deluje preverjanje

Preizkus *osnovnega delovanja* preveri nekaj ključnih operacij od začetka do konca. Ta zažene
prevedene zbirke Debug (datoteke DLL), odkrije funkcije vsakega strežnika in
pokliče njegova orodja. Na zahtevo modela odgovori lokalni nadomestni program; poverilnice za oblak
niso potrebne.

## Zgradite in zaženite

### 1. korak: Zgradite vzorce

V korenski mapi repozitorija zaženite ta blok PowerShell:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### 2. korak: Zaženite preizkus osnovnega delovanja

V istem terminalu zaženite:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Zadnji dve vrstici uspešnega izvajanja sta:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Če PowerShell ne najde SDK-ja, zaženite `& $dotnet --list-sdks` in poiščite
`10.0.404`. Če manjka datoteka DLL, ponovite 1. korak iz korenske mape repozitorija:
zaganjalnik išče `bin/Debug/net10.0`, ne pa gradnje Release.

## Kaj preverjajo testi

Odjemalec zahteva `2026-07-28` brez prehoda na starejšo različico.
Uporabi `server/discover` za ugotavljanje, kaj podpira posamezen strežnik, `tools/list`
za izpis njegovih orodij in `tools/call` za priklic vsakega od njih. Testi preverijo tudi
vrste rezultatov, podatke predpomnilnika, ponovljiv vrstni red in nepodprto
napako različice (`-32022`). Zahteve HTTP vsebujejo lastne podatke za usmerjanje;
ne potrebujejo starega rokovanja za inicializacijo ali glave seje.

Enotski testi aritmetike neposredno preverijo kalkulator, vključno s praštevili
in deljenjem z nič. Osnovni odjemalec mora izpisati `Result: Sum 4`. Pri
odjemalcu modela nadomestni program zahteva klic `add`; brez interaktivne odobritve
odjemalec zavrne klic, še preden ga pošlje strežniku MCP.

Zaganjalnik prevede tudi dejanski `02-client/client_example_csharp.cs`
v začasnem projektu in ga izvede z dejanskim strežnikom stdio.

Tri preverjanja pogodbe natančno določajo vedenje SDK-ja, ki bi se lahko spremenilo ob nadgradnji različice.
Vsako zažene strežnik in odjemalca v istem procesu ter prebere JSON, poslan po povezavi:

- **Zagotovljena različica protokola.** Odjemalec z nastavitvijo `McpClientOptions.ProtocolVersion` na
  `2026-07-28` to različico pošlje v vsaki zahtevi v polju `_meta`. Če strežnik
  podpira samo `2025-11-25`, zahteva ne uspe, namesto da bi prešla na
  `initialize`.
- **Strukturiran izhod z vrednostmi null.** Član `null` v izhodu orodja, ki ga zahteva
  shema, je zapisan kot `null`, skalarni `null` rezultat pa je
  sprejet. Shema, ki ne dovoljuje `null` ga zavrne.
- **Vsebina z opombami.** Vsebina `annotations` (občinstvo in prednostna raven) ter
  povezava do vira `icons` se ohranijo v povratni pretvorbi. Neznana vloga občinstva je zavrnjena.

Preverjanji za vrednosti null in vsebino z opombami ne uspeta z# SDK-jem 2.4.0, ki je izpustil
obvezne `null` člane in za vsebino z opombami vrnil `-32603` . Različica
2.4.1 je odpravila obe težavi.

Ti strežniki oglašujejo orodja, ne pa virov ali pozivov. Zbirka ne
preverja klicev v delujoče storitve v oblaku, Dockerja, uvajanja, interaktivnih urejevalnikov ali
izdajanja z vnaprejšnjo izpeljavo kode (izdelave samostojne izvršne datoteke).
Poverilnice ali plačljive storitve niso potrebne.

## Preverjanja Inspector CLI

Če želite sami pregledati posamezen rezultat, uporabite Node.js 26.14.0 LTS in
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Ta neobvezni korak ni povezan s testi SDK-ja.

Podajte `--protocol-era modern` za preizkus protokola te lekcije. Zaženite
prevedeno datoteko DLL namesto `dotnet run` tako se izhod gradnje ne bo prikazal
v povezavi. Če vaš register ne vsebuje določene različice Inspectorja, uporabite ustrezno izdajo izvorne kode namesto starejše različice.
Če vaš register ne vsebuje določene različice Inspectorja, uporabite ustrezno izdajo izvorne kode namesto starejše različice.

Upoštevajte [navodila za gradnjo Inspectorja iz izvorne kode](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
do preverjanja različice. V tej seji PowerShell `$inspector` vsebuje
absolutno pot do zgrajene datoteke CLI. Vrnite se v korensko mapo tega repozitorija,
nato izpišite orodja prvega strežnika in pokličite `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

Izpis vsebuje `add`; klic vrne besedilo `Sum 6`. Za HTTP najprej zaženite
vzorec HTTP ter zamenjajte argumente za izvršno datoteko in DLL z
`http://127.0.0.1:3001/mcp --transport http`. Uporabite ime orodja `add_numbers`;
njegovo besedilo rezultata je `6`. Izhod CLI v obliki JSON ovije podatke orodja v `result`.
Ti ukazi ne preverjajo interaktivnega uporabniškega vmesnika Inspectorja.

## Pregled izvornih odvisnosti

Če želite preveriti projekte in pakete, od katerih so odvisni, uporabite isto
sejo PowerShell kot v 1. koraku:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Poleg izhodne kode preberite tudi izpis pregledovalnika. Tudi uspešen ukaz lahko
še vedno poroča o ranljivih paketih; nedosegljiv vir varnostnih opozoril ne pomeni, da je pregled
brez ugotovitev.

## Preverite svoje razumevanje

Zakaj klic modela z nadomestnim programom ne zažene orodja? Test se izvede brez
interaktivne odobritve, zato odjemalec predlagani klic zavrne.

## Povzetek in naslednji korak

Lokalna preverjanja povežejo pravi odjemalec z vzorci, ne da bi poklicala delujoči
model. Vrnite se na lekcijo [Preizkušanje in odpravljanje napak](../../08-testing/README.md) in
izberite preverjanje za svoj strežnik.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->