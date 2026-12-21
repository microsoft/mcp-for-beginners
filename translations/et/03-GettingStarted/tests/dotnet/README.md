# Testi .NET-i näiteid kohalikus keskkonnas

See õppetund käsitleb [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Selles kasutatakse ametlikku C# SDK 2.4.1.

## Mida õpid

Kasuta seda valikulist vahepealse taseme juhendmaterjali koos
[Testimine ja silumine](../../08-testing/README.md).
See kuulub selle õppetunni 45–90 minuti hinnangu sisse, seadistusaega arvestamata.
Koostad näited, käivitad viie serveri peal ühe kohaliku kontrolli ning eristad
tööriista tulemust aktiivse mudeli testist.

## Eeldused

Läbi [.NET-i esimene server](../../01-first-server/solution/dotnet/README.md).
Kliendi, tööriistade ja transpordikihtide meeldetuletuseks vaata
[Põhimõisted](../../../01-CoreConcepts/README.md).
Kasuta täielikku hoidla klooni, PowerShell 7 ja
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(käituskeskkond 10.0.15). Ainult käituskeskkonnast ei piisa näidete koostamiseks.

Kui SDK pole `PATH`määra `DOTNET_HOST_PATH` selle `dotnet`
käivitatava faili ja `DOTNET_ROOT` selle installikataloogi väärtuseks.

## Kuidas kontroll töötab

Üks *suitsutest* kontrollib mõnda olulist toimingut algusest lõpuni. See käivitab
kompileeritud Debug-koostud (DLL-id), tuvastab iga serveri võimalused ja
kutsub selle tööriistu. Kohalik asendus vastab mudelipäringule; pilve
mandaate pole vaja.

## Koosta ja käivita

### 1. samm: näidete koostamine

Käivita hoidla juurkaustas see PowerShelli plokk:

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

### 2. samm: käivita suitsutest

Käivita samas terminalis:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Eduka käivituse kaks viimast rida on järgmised:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Kui PowerShell ei leia SDK-d, käivita `& $dotnet --list-sdks` ja otsi
`10.0.404`. Kui DLL puudub, korda 1. sammu hoidla juurkaustas:
käivitaja otsib `bin/Debug/net10.0`, mitte Release-järku.

## Mida testid katavad

Klient taotleb `2026-07-28` ilma vanemale versioonile tagasi langemata.
See kasutab `server/discover` et teada saada, mida iga server toetab, `tools/list`
et loetleda selle tööriistad ja `tools/call` käivitada igaüht. Testid kontrollivad ka
tulemuse tüüpe, vahemälu teavet, korratavat järjestust ja toetamata
versiooni viga (`-32022`). HTTP-päringud sisaldavad enda marsruutimisinfot;
need ei vaja pärand-initsialiseerimise käepigistust ega seansipäist.

Aritmeetika ühiktestid kontrollivad kalkulaatorit otse, sealhulgas algarve
ja nulliga jagamist. Põhiklient peab väljastama `Result: Sum 4`.
Mudelikliendi puhul küsib asendus tööriista käivitamist `add`; ilma interaktiivse kinnituseta
lükkab klient kutse tagasi enne selle MCP-serverile saatmist.

Käivitaja kompileerib ka tegeliku `02-client/client_example_csharp.cs`
ajutises projektis ja käivitab selle päris stdio-serveri vastu.

Kolm lepingu kontrolli fikseerivad SDK käitumise, mida versiooniuuendus võib muuta.
Igaüks käivitab protsessisisese serveri ja kliendi ning loeb juhtmel olevat JSON-i:

- **Protokolli fikseerimine.** Klient, mille `McpClientOptions.ProtocolVersion` väärtuseks on määratud
  `2026-07-28` saadab selle versiooni iga päringu `_meta`väljal. Serveri vastu,
  mis toetab ainult `2025-11-25`nurjub see, selle asemel et minna tagasi versioonile
  `initialize`.
- **Nullväärtusega struktureeritud väljund.** Väljundi `null` liige, mida tööriista väljundi
  skeem nõuab, kirjutatakse kujul `null`, ja skalaarne `null` tulemus
  aktsepteeritakse. Skeem, mis ei luba väärtust `null` , lükkab selle tagasi.
- **Märkustega sisu.** Sisu `annotations` (sihtrühm ja prioriteet) ning
  ressursilingi `icons` edasi-tagasi teisendamine. Tundmatu sihtrühma roll lükatakse tagasi.

Nullväärtusega ja märkustega sisu kontrollid nurjuvad C# SDK 2.4.0-s, mis jättis välja
nõutud `null` liikmed ja tagastas `-32603` märkustega sisu korral. Versioon
2.4.1 parandas mõlemad probleemid.

Need serverid reklaamivad tööriistu, mitte ressursse ega viipasid. Testikomplekt ei
kontrolli aktiivseid pilvekutseid, Dockerit, juurutamist, interaktiivseid redaktoreid ega natiivset
AOT-avaldamist (eraldiseisva käivitatava faili koostamist).
Mandaate ega tasulisi teenuseid pole vaja.

## Inspector CLI kontrollid

Üksiktulemuse ise kontrollimiseks kasuta Node.js 26.14.0 LTS-i ja
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
See valikuline samm on SDK testidest eraldi.

Edasta `--protocol-era modern` selle õppetunni protokolli testimiseks. Käivita
kompileeritud DLL, mitte `dotnet run` , et koosteväljund ühenduses ei ilmuks.
Kui sinu registris pole kinnitatud Inspector
versiooni, kasuta vanema versiooni asemel sellele vastavat lähtekoodiväljalaset.

Järgi [Inspectori lähtekoodist koostamise juhendit](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
kuni versioonikontrollini. Selles PowerShelli seansis `$inspector` sisaldab
koostatud CLI-faili absoluutset teed. Naase selle hoidla juurkausta,
seejärel loetle esimese serveri tööriistad ja kutsu `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

Loend sisaldab `add`; kutse tagastab teksti `Sum 6`. HTTP puhul käivita
esmalt HTTP-näidis ja asenda käivitatava faili ning DLL-i argumendid väärtusega
`http://127.0.0.1:3001/mcp --transport http`. Kasuta tööriista nime `add_numbers`;
selle tulemi tekst on `6`. CLI JSON-väljund ümbritseb tööriista andmeid `result`.
Need käsud ei kontrolli interaktiivset Inspectori kasutajaliidest.

## Natiivsete sõltuvuste skannimine

Projektide ja nende sõltuvuspakettide kontrollimiseks kasuta sama
PowerShelli seanssi nagu 1. sammus:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Loe skanneri väljundit koos selle väljumiskoodiga. Edukas käsk võib
siiski teatada haavatavatest pakettidest; kättesaamatu turvanõuannete allikas ei tähenda
puhast skannimist.

## Kontrolli oma arusaamist

Miks ei käivita simuleeritud mudelikutse tööriista? Test käivitatakse ilma
interaktiivse kinnituseta, seega lükkab klient kavandatud kutse tagasi.

## Kokkuvõte ja järgmine samm

Kohalikud kontrollid ühendavad päris kliendi näidetega ilma aktiivset
mudelit kutsumata. Naase lehele [Testimine ja silumine](../../08-testing/README.md) et
valida oma serveri jaoks sobiv kontroll.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->