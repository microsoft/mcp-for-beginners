# Jaribu sampuli za .NET kwenye kompyuta yako

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Linatumia C# SDK 2.4.1.

## Utajifunza

Tumia rejeleo hili la hiari la kiwango cha kati pamoja na
[Upimaji na utatuzi wa hitilafu](../../08-testing/README.md).
Ni sehemu ya makadirio ya dakika 45–90 ya somo hilo, bila kujumuisha usanidi.
Utaunda sampuli, utaendesha ukaguzi mmoja wa ndani kwenye seva tano, na kutofautisha
matokeo ya zana na jaribio la modeli ya moja kwa moja.

## Mahitaji ya awali

Kamilisha [seva ya kwanza ya .NET](../../01-first-server/solution/dotnet/README.md).
Kwa mapitio ya wateja, zana na usafirishaji, angalia
[Dhana za msingi](../../../01-CoreConcepts/README.md).
Tumia nakala kamili ya hazina, PowerShell 7, na
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15). Runtime pekee haiwezi kuunda sampuli.

Ikiwa SDK haipo kwenye `PATH`, weka `DOTNET_HOST_PATH` kwa `dotnet`
faili lake linaloweza kutekelezwa na `DOTNET_ROOT` kwa saraka yake ya usakinishaji.

## Jinsi ukaguzi unavyofanya kazi

Jaribio la *haraka* hukagua shughuli chache muhimu kuanzia mwanzo hadi mwisho. Jaribio hili huanzisha
assemblies za Debug zilizokusanywa (DLL), hugundua vipengele vya kila seva, na
huviita zana zake. Kiigaji cha ndani hujibu ombi la modeli; hakuna
vitambulisho vya wingu vinavyohitajika.

## Jenga na uendeshe

### Hatua ya 1: Jenga sampuli

Kutoka kwenye mzizi wa hazina, endesha kizuizi hiki cha PowerShell:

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

### Hatua ya 2: Endesha jaribio la haraka

Katika terminal ileile, endesha:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Mistari miwili ya mwisho ya uendeshaji uliofanikiwa ni:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Ikiwa PowerShell haiwezi kupata SDK, endesha `& $dotnet --list-sdks` na utafute
`10.0.404`. Ikiwa DLL haipo, endesha tena hatua ya 1 kutoka kwenye mzizi wa hazina:
programu ya runner hutafuta `bin/Debug/net10.0`, si build ya Release.

## Jambo linalokaguliwa na majaribio

Mteja huomba `2026-07-28` bila kurudi kwenye toleo la zamani.
Hutumia `server/discover` kujua kila seva inachoauni, `tools/list`
kuorodhesha zana zake, na `tools/call` kuziita zote. Majaribio pia hukagua
aina za matokeo, maelezo ya akiba, mpangilio unaoweza kurudiwa na hitilafu ya
toleo lisiloungwa mkono (`-32022`). Maombi ya HTTP yana taarifa zao za uelekezaji;
hayahitaji mazungumzo ya awali ya uanzishaji ya mfumo wa zamani au kichwa cha kipindi.

Majaribio ya kitengo cha hesabu hukagua kikokotoo moja kwa moja, ikijumuisha nambari kuu
na kugawa kwa sifuri. Mteja wa msingi lazima uchapishe `Result: Sum 4`. Kwa
mteja wa modeli, kiigaji huomba kuita `add`; bila idhini ya mtumiaji
mteja hukataa mwito kabla ya kuutuma kwa seva ya MCP.

Runner pia hukusanya `02-client/client_example_csharp.cs`
katika mradi wa muda na kuutekeleza dhidi ya seva halisi ya stdio.

Ukaguzi tatu za mkataba hubainisha tabia ya SDK ambayo sasisho la toleo linaweza kubadilisha.
Kila moja huendesha seva na mteja ndani ya mchakato na kusoma JSON iliyo kwenye waya:

- **Kizuizi cha itifaki.** Mteja aliye na `McpClientOptions.ProtocolVersion` iliyowekwa kuwa
  `2026-07-28` hutuma toleo hilo katika kila ombi kwenye `_meta`. Inapokabiliwa na seva
  inayounga mkono tu `2025-11-25`, hushindwa badala ya kurudi kwenye
  `initialize`.
- **Matokeo yenye muundo yanayoweza kuwa null.** Sifa ya `null` ambayo schema ya matokeo ya zana inahitaji
  huandikwa kama `null`, na matokeo ya scalar `null` hukubaliwa
  . Schema isiyoruhusu `null` hukataa matokeo hayo.
- **Maudhui yenye maelezo.** Maudhui ya `annotations` (hadhira na kipaumbele) na
  kiungo cha rasilimali `icons` hurudi kama yalivyokuwa. Jukumu lisilojulikana la hadhira hukataliwa.

Ukaguzi wa thamani nullable na maudhui yaliyowekewa maelezo hushindwa kwenye C# SDK 2.4.0, ambayo iliondoa
wanachama wanaohitajika `null` na kurejesha `-32603` kwa maudhui yaliyowekewa maelezo. Toleo
2.4.1 lilirekebisha yote mawili.

Seva hizi hutangaza zana, si rasilimali au vidokezo. Seti ya majaribio haikagui
miito ya moja kwa moja ya wingu, Docker, uchapishaji, vihariri vya mwingiliano au uchapishaji asilia wa
kabla ya muda wa utekelezaji (kujenga faili inayoweza kutekelezwa ya kujitegemea).
Hakuna vitambulisho wala huduma za kulipia zinazohitajika.

## Ukaguzi wa Inspector CLI

Ili kukagua matokeo mahususi mwenyewe, tumia Node.js 26.14.0 LTS na
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Hatua hii ya hiari ni tofauti na majaribio ya SDK.

Pitisha `--protocol-era modern` ili kujaribu itifaki ya somo hili. Zindua
DLL iliyokusanywa badala ya `dotnet run` ili matokeo ya build yasionekane
kwenye muunganisho. Ikiwa rejista yako haina toleo mahususi la Inspector,
tumia toleo la chanzo linalolingana badala ya toleo la zamani.

Fuata [mwongozo wa kujenga Inspector kutoka kwenye chanzo](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
hadi ukaguzi wa toleo. Katika kipindi hicho cha PowerShell, `$inspector` ina
njia kamili ya faili ya CLI iliyojengwa. Rudi kwenye mzizi wa hazina hii,
kisha orodhesha zana za seva ya kwanza na uziite `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

Orodha ina `add`; mwito hurejesha maandishi `Sum 6`. Kwa HTTP, anzisha sampuli ya
HTTP kwanza na ubadilishe hoja za faili inayoweza kutekelezwa na DLL kwa
`http://127.0.0.1:3001/mcp --transport http`. Tumia jina la zana `add_numbers`;
maandishi ya matokeo yake ni `6`. Matokeo ya JSON ya CLI hufungasha data ya zana ndani ya `result`.
Amri hizi hazikagui kiolesura cha mwingiliano cha Inspector.

## Uchanganuzi wa vitegemezi asilia

Ili kukagua miradi na vifurushi inavyotegemea, tumia kipindi kilekile cha
PowerShell kama hatua ya 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Soma matokeo ya kichanganuzi pamoja na msimbo wake wa kutoka. Amri iliyofanikiwa bado inaweza
kuripoti vifurushi vilivyo hatarini; chanzo cha taarifa za udhaifu kisichopatikana si
uchanganuzi safi.

## Hakiki uelewa wako

Kwa nini mwito wa modeli iliyoigizwa hauendeshi zana? Jaribio linaendeshwa bila
idhini ya mtumiaji, kwa hiyo mteja hukataa mwito uliopendekezwa.

## Muhtasari na hatua inayofuata

Ukaguzi wa ndani huunganisha mteja halisi na sampuli bila kuita modeli ya moja kwa moja
Rudi kwenye [Upimaji na utatuzi wa hitilafu](../../08-testing/README.md) ili
uchague ukaguzi wa seva yako mwenyewe.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->