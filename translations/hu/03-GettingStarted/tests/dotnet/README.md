# A .NET-példák helyi tesztelése

Ez a lecke a [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
A hivatalos C## SDK 2.4.1-et használja.

## Amit megtanulsz

Használd ezt a választható, középhaladó útmutatót a
[Tesztelés és hibakeresés](../../08-testing/README.md).
Ez az útmutató része az adott lecke 45–90 perces becslésének; az előkészítés nincs beleszámítva.
Lefordítod a példákat, lefuttatsz egy helyi ellenőrzést öt kiszolgálón, és megkülönböztetsz egy
eszközeredményt egy élő modellen végzett teszt eredményétől.

## Előfeltételek

Végezd el a [.NET-es első kiszolgáló](../../01-first-server/solution/dotnet/README.md).
Az ügyfelek, az eszközök és az átviteli módok átismétléséhez lásd a
[Alapfogalmak](../../../01-CoreConcepts/README.md).
Használj teljes klónt a tárolóból, PowerShell 7-et és a
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(futtatókörnyezetet (10.0.15)). Csak a futtatókörnyezettel nem lehet lefordítani a példákat.

Ha az SDK nincs a `PATH`értékek között, állítsd be a `DOTNET_HOST_PATH` értékét a hozzá tartozó `dotnet`
futtatható fájljára, a `DOTNET_ROOT` értékét pedig a telepítési könyvtárára.

## Hogyan működik az ellenőrzés

A *füstteszt* néhány alapvető műveletet ellenőriz a teljes folyamaton keresztül. Ez elindítja
a lefordított Debug-összeállításokat (DLL-eket), felderíti az egyes kiszolgálók funkcióit, és
meghívja az eszközeiket. A modellkérésre egy helyi helyettesítő válaszol; felhőbeli
hitelesítő adatokra nincs szükség.

## Fordítás és futtatás

### 1. lépés: A példák lefordítása

A tároló gyökérkönyvtárából futtasd ezt a PowerShell-blokkot:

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

### 2. lépés: A füstteszt futtatása

Ugyanabban a terminálban futtasd:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Sikeres futtatás esetén az utolsó két sor a következő:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Ha a PowerShell nem talál SDK-t, futtasd a `& $dotnet --list-sdks` parancsot, és keresd a
`10.0.404`értéket. Ha hiányzik egy DLL, ismételd meg az 1. lépést a tároló gyökérkönyvtárából:
a futtató a `bin/Debug/net10.0`fájlt keresi, nem a Release-összeállítást.

## Mit fednek le a tesztek

Az ügyfél a `2026-07-28` verziót kéri, és nem tér vissza egy régebbi verzióra.
A `server/discover` használatával lekérdezi, hogy az egyes kiszolgálók mit támogatnak, `tools/list`
felsorolja az eszközöket, és `tools/call` meghívja mindegyiket. A tesztek emellett ellenőrzik az
eredménytípusokat, a gyorsítótár adatait, a megismételhető sorrendet és a nem támogatott
verzióhibát (`-32022`). A HTTP-kérések saját útválasztási információkat tartalmaznak;
nincs szükségük örökölt inicializálási kézfogásra vagy munkamenet-fejlécre.

Az aritmetikai egységtesztek közvetlenül ellenőrzik a számológépet, beleértve a prímszámokat
és a nullával való osztást. Az alapvető ügyfélnek ki kell írnia a `Result: Sum 4`értéket. A
modellügyfél esetén a helyettesítő az `add`meghívását kéri; interaktív jóváhagyás nélkül
az ügyfél elutasítja a hívást, mielőtt elküldené az MCP-kiszolgálónak.

A futtató egy ideiglenes projektben a tényleges `02-client/client_example_csharp.cs`
kódot is lefordítja, majd a valódi stdio-kiszolgálóval futtatja.

Három szerződésellenőrzés rögzít olyan SDK-viselkedést, amelyet egy verzióváltás megváltoztathat.
Mindegyik egy folyamaton belüli kiszolgálót és ügyfelet futtat, és kiolvassa a vezetéken továbbított JSON-t:

- **Protokoll rögzítése.** Egy olyan ügyfél, amelynél a `McpClientOptions.ProtocolVersion` értéke
  `2026-07-28` , ezt a verziót küldi minden kérés `_meta`mezőjében. Egy olyan kiszolgálóval szemben,
  amely csak ezt támogatja: `2025-11-25`, az ügyfél hibát jelez ahelyett, hogy visszatérne a
  `initialize`.
- **értékre..** Nullázható strukturált kimenet `null` A séma által kötelezően előírt kimeneti
  tag értéke `null`lesz, a skaláris `null` eredményt pedig
  elfogadja. Az olyan séma, amely nem engedélyezi a `null` értéket, elutasítja azt.
- **Annotált tartalom.** A tartalom `annotations` (közönsége és prioritása, valamint a) erőforrás-hivatkozása
  oda-vissza megőrzi az értékeket. Az ismeretlen közönségszerepkört elutasítja. `icons` Az annotált tartalom oda-vissza megőrződik. Az ismeretlen közönségszerepkört elutasítja.

A nullázhatóságot és az annotációkat ellenőrző tesztek hibát jeleznek a C## SDK 2.4.0 verziójában, amely elhagyta a
kötelező `null` tagokat, és annotált tartalom esetén `-32603` értéket adott vissza. A
2.4.1-es verzió mindkét problémát kijavította.

Ezek a kiszolgálók eszközöket hirdetnek meg, erőforrásokat vagy promptokat nem. A tesztcsomag nem
ellenőrzi az élő felhőhívásokat, a Dockert, a telepítést, az interaktív szerkesztőket vagy a natív
előzetes fordítású (önálló futtatható fájl készítését).
Nem szükségesek hitelesítő adatok vagy díjköteles szolgáltatások.

## Az Inspector CLI ellenőrzései

Ha egy eredményt magad szeretnél megvizsgálni, használd a Node.js 26.14.0 LTS-t és az
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Ez a választható lépés különáll az SDK-tesztektől.

Add meg a `--protocol-era modern` értéket a lecke protokolljának teszteléséhez. Indíts egy
lefordított DLL-t a `dotnet run` helyett, hogy a fordítás kimenete ne jelenjen meg
a kapcsolaton. Ha a regiszteredben nem érhető el a rögzített Inspector-verzió, használj hozzá illő forráskiadást egy régebbi verzió helyett.
verziót.

Kövesd az [Inspector forrásból történő fordítási útmutatóját](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
a verzióellenőrzésig. Abban a PowerShell-munkamenetben a `$inspector` tárolja
a lefordított CLI-fájl abszolút elérési útját. Térj vissza ennek a tárolónak a gyökérkönyvtárába,
majd sorold fel az első kiszolgáló eszközeit, és hívd meg a `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

A felsorolás tartalmazza a `add`értéket; a hívás szöveget ad vissza `Sum 6`. HTTP esetén először indítsd el a
HTTP-példát, majd cseréld le a futtatható fájlt és a DLL argumentumait erre:
`http://127.0.0.1:3001/mcp --transport http`. Használd az eszköz nevét: `add_numbers`;
az eredmény szövege `6`. A CLI JSON-kimenete az eszköz adatait a `result`.
parancsok nem ellenőrzik az interaktív Inspector felületét.

## Natív függőségek vizsgálata

A projektek és a függőségi csomagjaik ellenőrzéséhez használd ugyanazt a
PowerShell-munkamenetet, mint az 1. lépésben:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Olvasd el a vizsgáló kimenetét és a kilépési kódját is. A sikeres parancs is
jelezhet sebezhető csomagokat; ha egy tanácsadási forrás nem érhető el, az nem jelent
tiszta vizsgálatot.

## Ellenőrizd, hogy érted-e

Miért nem futtatja az eszközt a modellhívást helyettesítő teszt? A teszt interaktív jóváhagyás nélkül fut,
ezért az ügyfél elutasítja a javasolt hívást.

## Összefoglalás és következő lépés

A helyi ellenőrzések élő modell meghívása nélkül kapcsolnak össze egy valódi ügyfelet a példákkal. Térj vissza ide:
Térj vissza a [Tesztelés és hibakeresés](../../08-testing/README.md) részhez, hogy
kiválaszd a saját kiszolgálódhoz illő ellenőrzést.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->