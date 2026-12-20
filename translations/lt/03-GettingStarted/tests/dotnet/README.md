# Išbandykite .NET pavyzdžius lokaliai

Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Joje naudojamas oficialus C# SDK 2.4.1.

## Ką išmoksite

Naudokite šį pasirenkamą tarpinio lygio vadovą kartu su
[Testavimas ir derinimas](../../08-testing/README.md).
Tai įskaičiuota į šios pamokos 45–90 minučių trukmės įvertį, neįskaitant parengimo.
Sukursite pavyzdžius, atliksite vieną vietinį patikrinimą penkiuose serveriuose ir atskirsite
įrankio rezultatą nuo tiesioginio modelio testo rezultato.

## Būtinosios sąlygos

Užbaikite [.NET pirmąjį serverį](../../01-first-server/solution/dotnet/README.md).
Jei norite pasikartoti klientų, įrankių ir transportų temą, žr.
[Pagrindinės sąvokos](../../../01-CoreConcepts/README.md).
Naudokite visą saugyklos kloną, PowerShell 7 ir
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15). Vien vykdymo aplinkos nepakanka pavyzdžiams kurti.

Jei SDK nėra `PATH`nustatykite `DOTNET_HOST_PATH` į jo `dotnet`
vykdomąjį failą ir `DOTNET_ROOT` į jo diegimo katalogą.

## Kaip veikia patikrinimas

A *greitasis testas* patikrina kelias esmines operacijas nuo pradžios iki galo. Šis testas paleidžia
sukompiliuotus Debug rinkinius (DLL failus), aptinka kiekvieno serverio funkcijas ir
iškviečia jo įrankius. Vietinis pakaitalas atsako į modelio užklausą; debesijos
kredencialų nereikia.

## Sukurkite ir paleiskite

### 1 veiksmas: sukurkite pavyzdžius

Saugyklos šakniniame kataloge paleiskite šį PowerShell bloką:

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

### 2 veiksmas: paleiskite greitąjį testą

Tame pačiame terminale paleiskite:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Sėkmingo paleidimo paskutinės dvi eilutės:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Jei PowerShell neranda SDK, paleiskite `& $dotnet --list-sdks` ir ieškokite
`10.0.404`. Jei trūksta DLL, pakartokite 1 veiksmą iš saugyklos šakninio katalogo:
vykdyklė ieško `bin/Debug/net10.0`, o ne Release sąrankos.

## Ką apima testai

Klientas užklausia `2026-07-28` ir negrįžta prie senesnės versijos.
Jis naudoja `server/discover` sužinoti, ką palaiko kiekvienas serveris, `tools/list`
išvardyti jo įrankius ir `tools/call` iškviesti kiekvieną iš jų. Testai taip pat tikrina
rezultatų tipus, talpyklos informaciją, pakartojamą rikiavimo tvarką ir nepalaikomos
versijos klaidą (`-32022`). HTTP užklausose yra jų pačių maršrutizavimo informacija;
joms nereikia pasenusio inicijavimo paspaudimo ar seanso antraštės.

Aritmetikos vienetų testai tikrina skaičiuotuvą tiesiogiai, įskaitant pirminius skaičius
ir dalybą iš nulio. Bazinis klientas turi išvesti `Result: Sum 4`. Naudojant
modelio klientą, pakaitalas prašo iškviesti `add`; nesant interaktyvaus patvirtinimo,
klientas atmeta iškvietimą dar prieš jį siunčiant MCP serveriui.

Vykdyklė taip pat sukompiliuoja tikrąjį `02-client/client_example_csharp.cs`
laikiname projekte ir vykdo jį su tikruoju stdio serveriu.

Trys sutarties patikros fiksuoja SDK veikseną, kurią gali pakeisti versijos naujinimas.
Kiekviena paleidžia procese veikiantį serverį ir klientą ir nuskaito JSON duomenis perdavimo kanale:

- **Protokolo versijos fiksavimas.** Klientas, kurio `McpClientOptions.ProtocolVersion` nustatyta į
  `2026-07-28` siunčia tą versiją į kiekvienos užklausos lauką `_meta`. Su serveriu,
  palaikančiu tik `2025-11-25`, jis sugenda, užuot grįžęs prie
  `initialize`.
- **Nulinėmis reikšmėmis leidžiama struktūrizuota išvestis.** Vienas `null` narys, kurio reikalauja įrankio išvesties
  schema, įrašomas kaip `null`, o skaliarinis `null` rezultatas yra
  priimamas. Schema, neleidžianti `null` , jį atmeta.
- **Anotuotas turinys.** Turinys `annotations` (auditorija ir prioritetas) ir
  ištekliaus nuoroda `icons` išsaugomi ir atkuriami. Nežinomas auditorijos vaidmuo atmetamas.

Nulinių reikšmių ir anotavimo patikros neveikia su C# SDK 2.4.0, kurioje buvo pašalinti
privalomi `null` nariai ir anotuotam turiniui grąžinta `-32603` reikšmė. Versija
2.4.1 ištaisė abu dalykus.

Šie serveriai pateikia įrankius, o ne išteklius ar raginimus. Testų rinkinys netikrina
tiesioginių debesijos iškvietimų, Docker, diegimo, interaktyvių redaktorių ar
vietinio AOT publikavimo ((savarankiško vykdomojo failo kūrimo)).
Nereikia jokių kredencialų ar mokamų paslaugų.

## Inspector CLI patikros

Norėdami patys patikrinti atskiro rezultato duomenis, naudokite Node.js 26.14.0 LTS ir
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Šis pasirenkamas veiksmas atliekamas atskirai nuo SDK testų.

Perduokite `--protocol-era modern` šios pamokos protokolui išbandyti. Paleiskite
sukompiliuotą DLL, o ne `dotnet run` , kad sąrankos išvestis nepatektų
į ryšį. Jei jūsų registre nėra nurodytos Inspector versijos,
naudokite atitinkamą šaltinio kodo leidimą, o ne senesnę versiją.

Vadovaukitės [Inspector šaltinio kodo kūrimo vadovu](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
iki versijos patikros. Toje PowerShell sesijoje `$inspector` nurodo
sukompiliuoto CLI failo absoliutųjį kelią. Grįžkite į šios saugyklos šakninį katalogą,
tada išvardykite pirmojo serverio įrankius ir iškvieskite `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

Sąraše yra `add`; iškvietimas grąžina tekstą `Sum 6`. HTTP atveju pirmiausia paleiskite
HTTP pavyzdį ir pakeiskite vykdomojo failo bei DLL argumentus į
`http://127.0.0.1:3001/mcp --transport http`. Naudokite įrankio pavadinimą `add_numbers`;
jo rezultato tekstas yra `6`. CLI JSON išvestis apgaubia įrankio duomenis į `result`.
Šios komandos netikrina interaktyvios Inspector sąsajos.

## Savųjų priklausomybių nuskaitymas

Norėdami patikrinti projektus ir paketus, nuo kurių jie priklauso, naudokite tą pačią
PowerShell sesiją kaip ir 1 veiksme:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Perskaitykite skaitytuvo išvestį ir jo išėjimo kodą. Net sėkminga komanda gali
pranešti apie pažeidžiamus paketus; neprieinamas rekomendacijų šaltinis nereiškia
švaraus nuskaitymo.

## Pasitikrinkite, ar supratote

Kodėl imitacinis modelio iškvietimas nepaleidžia įrankio? Testas vykdomas be
interaktyvaus patvirtinimo, todėl klientas atmeta siūlomą iškvietimą.

## Santrauka ir kitas žingsnis

Atliekant vietines patikras, tikras klientas prijungiamas prie pavyzdžių, bet nekviečiamas tiesioginis
modelis. Grįžkite į [Testavimas ir derinimas](../../08-testing/README.md) ir
pasirinkite savo serveriui tinkamą patikrą.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->