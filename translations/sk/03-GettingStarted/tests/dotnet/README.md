# Lokálne testovanie ukážok .NET

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Používa oficiálny C# SDK 2.4.1.

## Čo sa naučíte

Tento voliteľný materiál pre pokročilých použite spolu s lekciou
[Testovanie a ladenie](../../08-testing/README.md).
Je súčasťou odhadu 45 až 90 minút na túto lekciu, bez času potrebného na nastavenie.
Zostavíte ukážky, spustíte jednu lokálnu kontrolu na piatich serveroch a rozlíšite
výsledok nástroja od testu so živým modelom.

## Predpoklady

Dokončite lekciu [Prvý server .NET](../../01-first-server/solution/dotnet/README.md).
Ak si chcete zopakovať informácie o klientoch, nástrojoch a prenosoch, pozrite si
[Základné koncepty](../../../01-CoreConcepts/README.md).
Použite úplný klon úložiska, PowerShell 7 a
[súpravu .NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15). Samotný runtime nedokáže zostaviť ukážky.

Ak súprava SDK nie je v `PATH`, nastavte `DOTNET_HOST_PATH` na jej `dotnet`
spustiteľný súbor a `DOTNET_ROOT` na jej inštalačný adresár.

## Ako kontrola funguje

Takzvaný *dymový test* kontroluje niekoľko základných operácií od začiatku do konca. Tento spustí
skompilované zostavy Debug (súbory DLL), zistí funkcie jednotlivých serverov a
zavolá ich nástroje. Na požiadavku modelu odpovie lokálny náhradný server; cloudové
prihlasovacie údaje nie sú potrebné.

## Zostavenie a spustenie

### Krok 1: Zostavte ukážky

V koreňovom adresári úložiska spustite tento blok PowerShellu:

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

### Krok 2: Spustite dymový test

V tom istom termináli spustite:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Posledné dva riadky úspešného spustenia sú:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Ak PowerShell nedokáže nájsť súpravu SDK, spustite `& $dotnet --list-sdks` a vyhľadajte
`10.0.404`. Ak chýba súbor DLL, zopakujte krok 1 z koreňového adresára úložiska:
spúšťač hľadá `bin/Debug/net10.0`, nie zostavenie Release.

## Čo testy pokrývajú

Klient požaduje `2026-07-28` bez prechodu na staršiu verziu.
Používa `server/discover` na zistenie toho, čo podporuje každý server, `tools/list`
na vypísanie jeho nástrojov a `tools/call` na zavolanie každého z nich. Testy tiež kontrolujú
typy výsledkov, informácie o vyrovnávacej pamäti, opakovateľné poradie a chybu nepodporovanej
verzie (`-32022`). Požiadavky HTTP obsahujú vlastné informácie o smerovaní;
nepotrebujú starý inicializačný handshake ani hlavičku relácie.

Unit testy aritmetiky priamo kontrolujú kalkulačku vrátane prvočísel
a delenia nulou. Základný klient musí vypísať `Result: Sum 4`. Klient
modelu požiada náhradný server o zavolanie `add`; bez interaktívneho schválenia
klient odmietne volanie skôr, než ho odošle serveru MCP.

Spúšťač tiež skompiluje skutočný `02-client/client_example_csharp.cs`
v dočasnom projekte a spustí ho so skutočným serverom stdio.

Tri kontroly kontraktu presne určujú správanie SDK, ktoré by zmena verzie mohla zmeniť.
Každá spustí server a klienta v rámci jedného procesu a prečíta JSON prenášaný po spojení:

- **Pevne stanovená verzia protokolu.** Klient s `McpClientOptions.ProtocolVersion` nastavenou na
  `2026-07-28` odosiela túto verziu v každej požiadavke v poli `_meta`Pri komunikácii so serverom
  ktorý podporuje iba `2025-11-25`zlyhá namiesto prechodu späť na
  `initialize`.
- **Štruktúrovaný výstup s možnými hodnotami null.** Člen `null` ktorý podľa výstupnej schémy nástroja
  je povinný, sa zapíše ako `null`, zatiaľ čo skalárny `null` výsledok je
  akceptovaný. Schéma, ktorá nepovoľuje `null` ho odmietne.
- **Anotovaný obsah.** Obsah `annotations` (publikum a prioritu) a
  odkaz na zdroj `icons` sa pri obojsmernom prenose zachovajú. Neznáma rola publika sa odmietne.

Kontroly hodnôt null a anotovaného obsahu zlyhávajú v C# SDK 2.4.0, ktoré vynechávalo
povinné `null` členy a vracalo `-32603` pri anotovanom obsahu. Verzia
2.4.1 opravila oba problémy.

Tieto servery oznamujú dostupnosť nástrojov, nie zdrojov ani promptov. Súprava netestuje
živé volania do cloudu, Docker, nasadenie, interaktívne editory ani natívne
publikovanie s predbežnou kompiláciou (vytvorenie samostatného spustiteľného súboru).
Nie sú potrebné žiadne prihlasovacie údaje ani spoplatnené služby.

## Kontroly pomocou Inspector CLI

Ak si chcete sami prezrieť jednotlivý výsledok, použite Node.js 26.14.0 LTS a
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Tento voliteľný krok je nezávislý od testov SDK.

Odovzdajte `--protocol-era modern` na otestovanie protokolu tejto lekcie. Spustite
skompilovaný súbor DLL, nie `dotnet run` , aby sa výstup zostavenia nezobrazoval
v spojení. Ak vo vašom registri nie je pripnutá verzia Inspectoru,
použite zodpovedajúce vydanie zdrojového kódu, nie staršiu verziu.

Postupujte podľa návodu [na zostavenie zdrojového kódu Inspectoru](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
až po kontrolu verzie. V danej relácii PowerShellu `$inspector` obsahuje
absolútnu cestu k zostavenému súboru CLI. Vráťte sa do koreňového adresára tohto úložiska,
potom vypíšte nástroje prvého servera a zavolajte `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

Výpis obsahuje `add`; volanie vráti text `Sum 6`. V prípade HTTP najprv spustite ukážku
HTTP a nahraďte argumenty spustiteľného súboru a DLL hodnotou
`http://127.0.0.1:3001/mcp --transport http`. Použite názov nástroja `add_numbers`;
jeho výsledný text je `6`. Výstup JSON z CLI obaľuje údaje nástroja do `result`.
Tieto príkazy nekontrolujú interaktívne používateľské rozhranie Inspectoru.

## Kontrola natívnych závislostí

Ak chcete skontrolovať projekty a balíky, od ktorých závisia, použite tú istú
reláciu PowerShellu ako v kroku 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Prečítajte si výstup skenera aj jeho návratový kód. Aj úspešný príkaz môže
stále hlásiť zraniteľné balíky; nedostupný zdroj bezpečnostných upozornení neznamená
čistý výsledok kontroly.

## Overte si, čo ste sa naučili

Prečo maketové volanie modelu nespustí nástroj? Test prebieha bez
interaktívneho schválenia, preto klient navrhované volanie odmietne.

## Zhrnutie a ďalší krok

Lokálne kontroly prepájajú skutočného klienta s ukážkami bez volania živého
modelu. Vráťte sa k lekcii [Testovanie a ladenie](../../08-testing/README.md) a
vyberte kontrolu pre svoj vlastný server.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->