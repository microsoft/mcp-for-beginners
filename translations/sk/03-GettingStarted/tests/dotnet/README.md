# Lokálne testovanie ukážok .NET

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Používa oficiálny C# SDK 2.4.1.

## Čo sa naučíte

Tento voliteľný referenčný materiál pre mierne pokročilých použite spolu s
[Testovaním a ladením](../../08-testing/README.md).
Je súčasťou odhadu 45–90 minút pre túto lekciu, bez času na prípravu.
Zostavíte ukážky, spustíte jednu lokálnu kontrolu naprieč piatimi servermi a rozlíšite
výsledok nástroja od testu živého modelu.

## Predpoklady

Dokončite lekciu [Prvý server .NET](../../01-first-server/solution/dotnet/README.md).
Ak si chcete zopakovať informácie o klientoch, nástrojoch a prenosoch, pozrite si
[Základné koncepty](../../../01-CoreConcepts/README.md).
Použite úplnú kópiu repozitára, PowerShell 7 a
[súpravu .NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15). Samotný runtime nedokáže zostaviť ukážky.

Ak SDK nie je v `PATH`nastavte `DOTNET_HOST_PATH` na jeho `dotnet`
spustiteľný súbor a `DOTNET_ROOT` na jeho inštalačný adresár.

## Ako kontrola funguje

A *základný test* overí niekoľko základných operácií od začiatku až do konca. Tento test spustí
skompilované zostavy Debug (súbory DLL), zistí funkcie každého servera a
zavolá jeho nástroje. Lokálna náhrada odpovedá na požiadavku modelu; nie sú potrebné
cloudové prihlasovacie údaje.

## Zostavenie a spustenie

### Krok 1: Zostavte ukážky

V koreňovom adresári repozitára spustite tento blok PowerShellu:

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

### Krok 2: Spustite základný test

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

Ak PowerShell nedokáže nájsť SDK, spustite `& $dotnet --list-sdks` a vyhľadajte
`10.0.404`. Ak chýba súbor DLL, zopakujte krok 1 z koreňového adresára repozitára:
spúšťač hľadá `bin/Debug/net10.0`, nie zostavu Release.

## Čo testy pokrývajú

Klient požaduje `2026-07-28` bez prechodu na staršiu verziu.
Používa `server/discover` na zistenie toho, čo jednotlivé servery podporujú, `tools/list`
na vypísanie ich nástrojov a `tools/call` na zavolanie každého z nich. Testy kontrolujú aj
typy výsledkov, informácie o vyrovnávacej pamäti, opakovateľné poradie a chybu
nepodporovanej verzie (`-32022`). Požiadavky HTTP obsahujú vlastné smerovacie informácie;
nepotrebujú staršie inicializačné nadviazanie spojenia ani hlavičku relácie.

Jednotkové testy aritmetiky kontrolujú kalkulačku priamo vrátane prvočísel
a delenia nulou. Základný klient musí vypísať `Result: Sum 4`. V prípade
klienta modelu náhradný server požiada o zavolanie `add`; bez interaktívneho schválenia
klient volanie odmietne ešte pred jeho odoslaním serveru MCP.

Spúšťač tiež skompiluje skutočnú `02-client/client_example_csharp.cs`
v dočasnom projekte a spustí ju oproti skutočnému serveru stdio.

Tri kontroly kontraktu presne určujú správanie SDK, ktoré by sa pri zmene verzie mohlo zmeniť.
Každá spustí server a klienta v rámci jedného procesu a prečíta JSON prenášaný po linke:

- **Zafixovanie protokolu.** Klient s `McpClientOptions.ProtocolVersion` nastavenou hodnotou
  `2026-07-28` odosiela túto verziu v každej požiadavke v poli `_meta`. V prípade servera,
  ktorý podporuje iba `2025-11-25`, zlyhá namiesto toho, aby prešiel na
  `initialize`.
- **Nullable štruktúrovaný výstup.** Člen `null` požadovaný výstupnou
  schémou nástroja sa zapíše ako `null`a skalárny `null` výsledok je
  prijatý. Schéma, ktorá to nepovoľuje, `null` ho odmietne.
- **Anotovaný obsah.** Obsah `annotations` (publikum a priorita) aj
  odkaz na zdroj `icons` sa prenesú späť bez zmeny. Neznáma rola publika sa odmietne.

Kontroly hodnoty nullable a anotovaného obsahu zlyhávajú v C# SDK 2.4.0, v ktorom sa stratili
povinné `null` členy a vracalo sa `-32603` pri anotovanom obsahu. Verzia
2.4.1 opravila oboje.

Tieto servery oznamujú dostupnosť nástrojov, nie zdrojov ani výziev. Testovacia sada nekontroluje
živé volania do cloudu, Docker, nasadzovanie, interaktívne editory ani natívne
publikovanie s predstihovou kompiláciou (zostavenie samostatného spustiteľného súboru).
Nie sú potrebné prihlasovacie údaje ani platené služby.

## Kontroly cez Inspector CLI

Ak si chcete sami prezrieť jednotlivý výsledok, použite Node.js 26.14.0 LTS a
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Tento voliteľný krok je oddelený od testov SDK.

Odovzdajte `--protocol-era modern` na otestovanie protokolu tejto lekcie. Spustite
skompilovaný súbor DLL namiesto `dotnet run` aby sa výstup zostavovania nezobrazoval
v pripojení. Ak váš register neobsahuje pripnutú verziu Inspector
použite zodpovedajúce vydanie zdrojového kódu namiesto staršej verzie.

Postupujte podľa [návodu na zostavenie Inspector zo zdrojového kódu](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
až po kontrolu verzie. V tejto relácii PowerShellu `$inspector` obsahuje
absolútnu cestu k zostavenému súboru CLI. Vráťte sa do koreňového adresára tohto repozitára,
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

Výpis obsahuje `add`; volanie vráti text `Sum 6`. V prípade HTTP najprv spustite ukážkový
server HTTP a nahraďte argumenty spustiteľného súboru a DLL hodnotou
`http://127.0.0.1:3001/mcp --transport http`. Použite názov nástroja `add_numbers`;
text jeho výsledku je `6`. Výstup JSON nástroja CLI obaľuje údaje nástroja do `result`.
Tieto príkazy nekontrolujú interaktívne používateľské rozhranie Inspector.

## Kontrola natívnych závislostí

Ak chcete skontrolovať projekty a balíky, od ktorých závisia, použite tú istú
reláciu PowerShellu ako v kroku 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Prečítajte si výstup skenera aj jeho návratový kód. Úspešný príkaz môže
stále uvádzať zraniteľné balíky; nedostupný zdroj bezpečnostných upozornení neznamená
čistý výsledok kontroly.

## Overte si, čo ste sa naučili

Prečo simulované volanie modelu nespustí nástroj? Test sa vykonáva bez
interaktívneho schválenia, preto klient navrhované volanie odmietne.

## Zhrnutie a ďalší krok

Lokálne kontroly prepájajú skutočného klienta s ukážkami bez volania živého
modelu. Vráťte sa k [Testovaniu a ladeniu](../../08-testing/README.md) a
vyberte kontrolu pre vlastný server.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->