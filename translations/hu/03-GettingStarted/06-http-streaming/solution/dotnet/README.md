# .NET Streamable HTTP-kiszolgáló

Ez a lecke a következőket célozza: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) a hivatalos C# SDK 2.4.1-gyel.

Futtasson egy helyi számológépkiszolgálót Streamable HTTP-n keresztül.

## Amit megtanulhat

Fedezze fel egy HTTP-kiszolgáló összeadási eszközét, és hívja meg azt.

## Előfeltételek

Használja a következőt: [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (10.0.15-ös futtatókörnyezetet) és a következőt: [Node.js 26.14.0 LTS](https://nodejs.org/) (az Inspector 2.18.0-hoz).
Az alábbi parancsokat ebből a könyvtárból futtassa.
Tekintse át a következőt: [Streamable HTTP-lecke](../../README.md).

Az SDK állapot nélküli kéréseket szolgál ki a következőkkel: `server/discover`, kérésenkénti verzió- és képesség-metaadatokkal, valamint `resultType` mezőkkel. A jelenlegi HTTP-kliensek a következőket küldik: `Mcp-Method` és eszközhívások esetén a következőt: `Mcp-Name`; nincs inicializálási kézfogás vagy protokoll-munkamenet.

## -1- A függőségek telepítése

```bash
dotnet restore
```

## -2- A példa futtatása

```bash
dotnet run
```

A kiszolgáló alapértelmezés szerint a következő címhez kötődik: `127.0.0.1:3001` és MCP-t szolgál ki Streamable
HTTP-n a következő címen: `/mcp`. Az alapértelmezett Host-engedélyezési lista csak a visszacsatolási neveket és
címeket engedélyezi. Az olyan kéréseket, amelyekből hiányzik egy `Origin` fejléc, elfogadja; a megadott értéknek
`Origin` pontosan meg kell egyeznie a kérés sémájával és hitelesítési adataival. Ez a helyi
bemutató nem használ hitelesítést. Távoli elérhetővé tétele előtt adjon hozzá HTTPS-t és jogosultság-ellenőrzést, továbbá állítsa be a
`AllowedHosts` telepítési állomásnevét.

## -3- A példa tesztelése

A lenti parancs futtatása előtt nyisson egy külön terminált (és ellenőrizze, hogy a kiszolgáló továbbra is fut).

Miközben a kiszolgáló az egyik terminálban fut, nyisson meg egy másik terminált, és futtassa a következő parancsot:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Ezzel el kell indulnia egy vizuális felülettel rendelkező webszervernek, amellyel tesztelheti a példát.

> Válassza ki a **Streamable HTTP** átviteli típust, és állítsa be az URL-t erre: `http://127.0.0.1:3001/mcp`.

Miután a kiszolgáló csatlakozott: 

- próbálja meg lekérni az eszközök listáját, és futtassa a következőt: `add_numbers`, 2 és 4 argumentummal; az eredménynek 6-ot kell mutatnia.

> [!NOTE]
> A C# metódus meghívása `AddNumbers`; az MCP C# SDK ezt a következőként teszi közzé: snake_case a `add_numbers`.

### Tesztelés CLI-módban

Közvetlenül CLI-módban is elindíthatja a következő parancs futtatásával:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

A listának tartalmaznia kell a következőt: `add_numbers` egész szám bemenetekkel: `a` és `b`. A teljes
válaszok a következőket is tartalmazzák: `resultType`, `ttlMs`, valamint `cacheScope`.

Eszköz meghívásához írja be:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Az eszköz eredményének tartalmaznia kell a következőt: `3`.

> [!TIP]
> További információ a következőről: [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automatizált protokollteszt

Egy teljes adattárklónból kiindulva kövesse [a .NET-tesztekre vonatkozó utasításokat](../../../tests/dotnet/README.md). A tesztcsomag ellenőrzi a felderítést, a listázást, `add_numbers`, a nem támogatott verziókra vonatkozó hibákat, a HTTP-metaadatfejléceket, a protokoll-munkamenetek hiányát, valamint a nem megbízható eredetek, a listán nem szereplő állomások és az önálló GET-folyamok elutasítását.

Ha az npm-regiszterében nem található meg a rögzített Inspector-kiadás, a hivatkozott
tesztelési utasítások ismertetik, hogyan építheti fel forrásból. Hagyja meg a következőt:
`--protocol-era modern` hogy elkerülje a CLI örökölt alapértelmezett értékét.

## Hibaelhárítás

Ha az Inspector nem tud csatlakozni, ellenőrizze, hogy a kiszolgáló a 3001-es porton fut-e, és
hogy a fent látható végponttal a Streamable HTTP lehetőséget választotta-e.

## Ellenőrizze, hogy megértette-e

Hitelesíti ez a visszacsatolási bemutató a hívókat? Nem. Adjon hozzá megfelelő jogosultság-ellenőrzést
és telepítési védelmi intézkedéseket, mielőtt távolról elérhetővé tenné.

## Összefoglalás

A helyi kiszolgáló számológép-eszközhívásokat kezel Streamable HTTP-n keresztül.

## Mi következik?

Folytassa ezzel: [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->