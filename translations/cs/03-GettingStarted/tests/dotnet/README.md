# Testování ukázek .NET lokálně

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Používá oficiální C# SDK 2.4.1.

## Co se naučíte

Tuto volitelnou referenční příručku pro pokročilejší uživatele použijte spolu s lekcí
[Testování a ladění](../../08-testing/README.md).
Je součástí odhadované délky této lekce 45–90 minut, bez započítání přípravy.
Sestavíte ukázky, spustíte jednu místní kontrolu na pěti serverech a rozlišíte
výsledek nástroje od testu se spuštěným modelem.

## Požadavky

Dokončete lekci [První server v .NET](../../01-first-server/solution/dotnet/README.md).
Přehled klientů, nástrojů a přenosů najdete v části
[Základní koncepty](../../../01-CoreConcepts/README.md).
Použijte úplnou kopii úložiště, PowerShell 7 a
[sadu .NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15). Samotný runtime ukázky sestavit nedokáže.

Pokud sada SDK není v `PATH`, nastavte `DOTNET_HOST_PATH` na její `dotnet`
spustitelný soubor a `DOTNET_ROOT` na její instalační adresář.

## Jak kontrola funguje

Test *funkčnosti* ověří několik základních operací od začátku do konce. Tenhle test spustí
zkompilované sestavení Debug (soubory DLL), zjistí funkce každého serveru a
zavolá jeho nástroje. Na požadavek modelu odpovídá místní náhrada; nejsou potřeba
cloudové přihlašovací údaje.

## Sestavení a spuštění

### Krok 1: Sestavte ukázky

V kořenovém adresáři úložiště spusťte tento blok PowerShellu:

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

### Krok 2: Spusťte test funkčnosti

Ve stejném terminálu spusťte:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Poslední dva řádky úspěšného spuštění jsou:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Pokud PowerShell nemůže najít sadu SDK, spusťte `& $dotnet --list-sdks` a vyhledejte
`10.0.404`. Pokud chybí soubor DLL, zopakujte krok 1 z kořenového adresáře úložiště:
spouštěcí program hledá `bin/Debug/net10.0`, nikoli sestavení Release.

## Co testy pokrývají

Klient požaduje `2026-07-28` bez návratu ke starší verzi.
Používá `server/discover` ke zjištění toho, co jednotlivé servery podporují, `tools/list`
k výpisu jejich nástrojů a `tools/call` k vyvolání každého z nich. Testy také kontrolují
typy výsledků, informace o mezipaměti, opakovatelné řazení a chybu nepodporované
verze (`-32022`). Požadavky HTTP obsahují informace o směrování;
nepotřebují starší inicializační handshake ani hlavičku relace.

Jednotkové testy aritmetiky přímo ověřují kalkulačku, včetně prvočísel
a dělení nulou. Základní klient musí vypsat `Result: Sum 4`. V případě
klienta modelu náhradní model požádá o zavolání `add`; bez interaktivního schválení
klient volání odmítne ještě před jeho odesláním na server MCP.

Spouštěcí program také zkompiluje skutečný `02-client/client_example_csharp.cs`
v dočasném projektu a spustí ho vůči skutečnému serveru stdio.

Tři kontroly kontraktu zafixují chování sady SDK, které by aktualizace verze mohla změnit.
Každá spustí server a klienta v rámci jednoho procesu a přečte JSON přenášený po síti:

- **Zafixovaná verze protokolu.** Klient s `McpClientOptions.ProtocolVersion` nastaveným na
  `2026-07-28` odešle tuto verzi v každém požadavku v poli `_meta`. Pokud server
  podporuje pouze `2025-11-25`, klient skončí chybou, místo aby přešel na verzi
  `initialize`.
- **Strukturovaný výstup s hodnotami null.** Povinný `null` člen výstupního
  schématu nástroje se zapíše jako `null`a skalární `null` výsledek je
  přijat. Schéma, které nepovoluje `null` , jej odmítne.
- **Anotovaný obsah.** Obsah s `annotations` (publikem a prioritou) a
  odkazem na prostředek `icons` se zachová při převodu tam a zpět. Neznámá role publika je odmítnuta.

Kontroly hodnot null a anotací selhávají v sadě SDK C# SDK 2.4.0, která zahazovala
povinné `null` členy a pro anotovaný obsah vracela `-32603` . Verze
2.4.1 opravila obojí.

Tyto servery nabízejí nástroje, nikoli prostředky nebo výzvy. Sada testů
neověřuje živá volání cloudu, Docker, nasazení, interaktivní editory ani
publikování s předběžnou kompilací (vytvoření samostatného spustitelného souboru).
Nejsou potřeba žádné přihlašovací údaje ani zpoplatněné služby.

## Kontroly pomocí Inspector CLI

Pokud chcete sami zkontrolovat jednotlivý výsledek, použijte Node.js 26.14.0 LTS a
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Tento volitelný krok je oddělený od testů sady SDK.

Předejte `--protocol-era modern` k otestování protokolu této lekce. Spusťte
zkompilovaný soubor DLL místo `dotnet run` , aby se výstup sestavení neobjevil
v připojení. Pokud vaše úložiště balíčků neobsahuje připnutou verzi Inspectoru,
použijte odpovídající zdrojovou verzi, nikoli starší verzi.

Postupujte podle [návodu na sestavení ze zdrojového kódu Inspectoru](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
až po kontrolu verze. V dané relaci PowerShellu obsahuje `$inspector` absolutní cestu
k sestavenému souboru CLI. Vraťte se do kořenového adresáře tohoto úložiště,
pak vypište nástroje prvního serveru a zavolejte `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

Výpis obsahuje `add`; volání vrátí text `Sum 6`. V případě HTTP nejprve spusťte
ukázkový server HTTP a nahraďte argumenty spustitelného souboru a DLL za
`http://127.0.0.1:3001/mcp --transport http`. Použijte název nástroje `add_numbers`;
jeho výsledný text je `6`. Výstup JSON z CLI obaluje data nástroje do `result`.
Tyto příkazy nekontrolují interaktivní uživatelské rozhraní Inspectoru.

## Kontrola nativních závislostí

Pro kontrolu projektů a balíčků, na kterých závisí, použijte stejnou
relaci PowerShellu jako v kroku 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Prohlédněte si výstup skeneru i jeho návratový kód. I úspěšný příkaz může
stále hlásit zranitelné balíčky; nedostupný zdroj bezpečnostních upozornění neznamená
čistý výsledek kontroly.

## Ověřte své znalosti

Proč se při napodobení volání modelu nástroj nespustí? Test probíhá bez
interaktivního schválení, takže klient navržené volání odmítne.

## Shrnutí a další krok

Místní kontroly propojují skutečného klienta s ukázkami, aniž by volaly živý
model. Vraťte se k části [Testování a ladění](../../08-testing/README.md) a
vyberte kontrolu pro svůj vlastní server.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->