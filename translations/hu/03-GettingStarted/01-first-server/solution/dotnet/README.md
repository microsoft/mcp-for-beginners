# .NET első kiszolgáló

A lecke a [MCP 2026-07-28-as specifikációt](https://modelcontextprotocol.io/specification/2026-07-28) használja a hivatalos C# SDK 2.4.1-et.

Futtasson egy helyi .NET-kiszolgálót, amely egy összeadási eszközt tesz elérhetővé.

## Amit megtanul

A kiszolgáló indítása stdio-n keresztül és az eszköz vizsgálata.

## Előfeltételek

Használja a [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) ((10.0.15-ös futtatókörnyezetet)). Az Inspector 2.18.0 használatához telepítse a [Node.js 26.14.0 LTS-t](https://nodejs.org/).
Az alábbi parancsokat ebből a könyvtárból futtassa.
Tekintse át az [első kiszolgálóról szóló leckét](../../README.md).

Az SDK kezeli a `server/discover`, a kérésenkénti verzió- és képesség-metaadatokat, valamint a `resultType` mezőket. Az automatizált teszt rögzíti a protokoll verzióját, így az nem válthat észrevétlenül egy régebbi kézfogásra.

## -1- Függőségek telepítése

```bash
dotnet restore
```

## -2- A példa futtatása

```bash
dotnet run
```

A kiszolgáló az stdio átvitelt használja: a stdin bemeneten várja az ügyfelet, a naplóüzeneteit pedig a stderr kimenetre írja. Leállításához nyomja meg a `Ctrl+C` billentyűt.

## -3- A példa tesztelése

Az Inspector elindítja a kiszolgáló saját példányát, ezért nem kell futva hagynia a 2. lépésben elindított példányt. Futtassa a következő parancsot:

Először fordítsa le, majd indítsa el a lefordított kiszolgálót, hogy a csomagok visszaállítása vagy a fordítási kimenet ne zavarja a protokollt:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Ekkor egy vizuális felületet biztosító webkiszolgálónak kell elindulnia, amellyel tesztelheti a példát.

Miután a kiszolgáló csatlakozott, próbálja meg listázni az eszközöket, majd futtassa a következőt: `add`, a 2-es és 4-es argumentummal; az eredményben ezt kell látnia: `Sum 6` az eredményben.

### Tesztelés CLI módban

Közvetlenül CLI módban is elindíthatja a következő parancs futtatásával:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

A listának tartalmaznia kell a következőt: `add` és az egész típusú argumentumait: `a` és `b`. A teljes
válaszok protokollmezőket is tartalmaznak, például `resultType`, `ttlMs`és
`cacheScope`. A kiszolgáló naplói a stderr kimeneten is megjelenhetnek.

> [!NOTE]
> A C# metódus neve `Add`, de az MCP C# SDK az eszközneveket snake_caseformában teszi közzé, ezért az eszköz neve `add`.

Eszköz meghívásához írja be:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Az eszköz eredményének tartalmaznia kell a következőt: `Sum 3`.

> [!TIP]
> További információ az [MCP Inspectorról](https://github.com/modelcontextprotocol/inspector).

### Automatizált protokollteszt

Egy teljes adattárklónból kiindulva kövesse a [.NET-tesztelési útmutatót](../../../tests/dotnet/README.md). Ezek lefordítják ezt a kiszolgálót, és ellenőrzik a felderítést, az eszközök felsorolását, `add`valamint egy nem támogatott protokollverzió elutasítását.

Ha az npm-regisztráció nem tartalmazza a rögzített Inspector-kiadást, a hivatkozott
tesztelési útmutató leírja, hogyan fordíthatja le forrásból. Tartsa meg a
`--protocol-era modern` beállítást, hogy elkerülje a CLI örökölt alapértelmezett értékét.

## Hibaelhárítás

Ha az Inspector nem tudja elindítani a kiszolgálót, ellenőrizze, hogy a `dotnet build` befejeződött-e, és hogy
a lefordított DLL létezik-e a fent megadott elérési úton.

## Ellenőrizze, mennyit értett meg

Miért kell az Inspector indítása előtt lefordítani? A lefordított kiszolgáló indításával elkerülhető, hogy a
fordítási kimenet a stdio protokoll adatfolyamába kerüljön.

## Összefoglalás

Az Inspector elindítja a kiszolgálót, és stdio-n keresztül meghívja az összeadási eszközét.

## Mi következik?

Folytassa ezzel: [az első ügyfél](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->