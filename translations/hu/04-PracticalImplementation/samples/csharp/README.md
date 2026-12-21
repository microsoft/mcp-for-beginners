# C# számológép HTTP-n keresztül

Ez a lecke a [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) alapján a hivatalos C# SDK 2.4.1-es verzióját használja.

Használd a [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(futtatókörnyezet 10.0.15) és a teljes adattár klónját. Az SDK eszközök és
könyvtárak szoftverek készítéséhez. Az automatizált teszt egy segédet oszt meg a
Module 03-mal, ezért nem elegendő csak ezt a könyvtárat átmásolni.

Ez az egyik lehetőség a [gyakorlati megvalósítási leckében](../../README.md),
amelynek becsült időtartama 60–120 perc, a beállítást és a letöltéseket nem számítva. Először végezd el az
[első szerver](../../../03-GettingStarted/01-first-server/README.md) leckét
és tanuld meg, hogyan futtass egy .NET-projektet.
A számológépet HTTP-n keresztül fogod futtatni, meghívod az eszközeit, és azonosítod a
távoli hozzáféréshez szükséges további vezérlőelemeket.

A szabványos be-/kimeneten keresztül elindított szervertől eltérően (`stdio`), ez a példa
helyben, HTTP-n figyel. A hálózati átviteli mód önmagában nem teszi a szervert
biztonságossá a távoli közzétételhez.

A `src/Calculator` projekt újra felhasználja a korábbi minta aritmetikai eszközeit
és hozzáadja `next_five_prime_numbers`. A(z) `ModelContextProtocol.AspNetCore`
a HTTP-kérések kezelésére szolgál. A prímszám-ellenőrző segédfüggvénye privát, nem pedig
eszközként elérhető. A prímszám-eszköz legfeljebb 1 000 000-es kezdőértékeket fogad el;
a nagyobb értékek eszközhibát eredményeznek. Negatív bemenetek esetén a keresés 2-ről indul.
Minden kérés legfeljebb 1000 jelöltet ellenőriz, és támogatja a megszakítást, így
a szélsőséges bemenetek sem okozhatnak korlátlan keresést.

Az [Aspire](https://aspire.dev/get-started/what-is-aspire/) projektek
összehangolják a helyi szerver működését, és irányítópultot biztosítanak. Az Aspire nem szükséges
a számológép közvetlen futtatásához.

A felderítés lehetővé teszi az ügyfél számára, hogy megismerje, mit támogat a szerver. Az SDK kezeli
a felderítést és a független kéréseket: minden kérés protokolladatokat és
a szükséges HTTP `Mcp-Method`/`Mcp-Name` fejléceket. A fejléc olyan információ,
amely egy HTTP-kéréshez kapcsolódik. A jelenlegi protokoll nem hoz létre
kapcsolatszintű munkamenetet.

## Fejlesszen és teszteljen Azure nélkül

A tároló gyökérkönyvtárából:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

A tesztek az aritmetikát ellenőrzik, és hivatalos SDK-klienst használnak loopback HTTP-n keresztül,
amely a gépeden marad. Felismerik a szervert, felsorolják és meghívják az összes
eszközt, valamint ellenőrzik a hibákat és a HTTP-fejléceket. A gyorsítótár mezőit is ellenőrzik, amelyek
azt írják le, hogy egy kliens újra felhasználhat-e egy eredményt. A szerver nem tesz elérhetővé
erőforrásokat vagy promptokat.

A tesztcsomag elindítja `Calculator` közvetlenül, majd elindítja az Aspire AppHostot, és
megismétli az ellenőrzéseket a hozzárendelt HTTP-címen keresztül.

Ha hordozható SDK-t használ, állítsa be `DOTNET_HOST_PATH` a futtatható fájljára, `DOTNET_ROOT` a telepítési könyvtárára, és illessze ezt a könyvtárat az aktuális folyamat környezeti változójának elejére: `PATH`. Az Aspire gyermekfolyamatai a következőt hívják meg `dotnet`; `DOTNET_ROOT` önmagában nem választja ki az SDK futtatható fájlját. Ne módosítsa a gépszintű `PATH`.

Várt összefoglaló:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Az Aspire használata nélkül, csak a számológép futtatásához ebből a könyvtárból futtasd a következő parancsot:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Az alapértelmezett cím: `http://127.0.0.1:5058/mcp`. A kiszolgáló csak
beállított helyi Host-neveket és címeket fogad el. Egy `Origin` fejléc azonosítja annak az oldalnak a
sémáját, állomásnevét és portját, amely böngészőkérést indított. Egy kérés
ből hiányozhat az `Origin`; ha megadja, annak egyeznie kell a kérés sémájával és
címével. Ez egy hitelesítés nélküli helyi bemutató. Távoli telepítés előtt adjon hozzá
jogosultságkezelést és
megfelelő eredetkezelési szabályzatot. Állítsa be `AllowedHosts` a telepítéshez használt gazdagépnévre
ne pedig ezt használja: `*`.

Hagyd nyitva a terminált tesztelés közben, és a szerver leállításához nyomd meg a Ctrl+C billentyűkombinációt. Ha
a port foglalt, állítsd le a másik folyamatot, vagy állíts be egy másik
loopback portot, majd ugyanazt a portot használd a kliensben. Ha a build azt jelzi, hogy
SDK-hiba történt, ellenőrizd `dotnet --list-sdks` a szükséges SDK meglétét.

## Indítsd el a szervert helyileg

1. Egy terminálban lépj a `04-PracticalImplementation/samples/csharp` könyvtárba.
1. A kiszolgáló indításához futtasd a következő parancsot:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   A `http` profilhoz nincs szükség HTTPS-tanúsítványra. Ha inkább az alapértelmezett `https` profilt szeretnéd használni, először bízz meg a .NET fejlesztői tanúsítványban ezzel: `dotnet dev-certs https --trust`.

1. Nyisd meg az Aspire-irányítópultot a terminálban kiírt bejelentkezési hivatkozással.
   Az **Erőforrások** listában jegyezd fel ennek a végpont-URL-jét: `calc-mcp`. A port
   eltérhet az önálló kiszolgáló portjától.

   ![Képernyőkép az Aspire-irányítópultról, amelyen a futó kalkulátor és a végpontja látható.](../../../../../translated_images/hu/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Teszteld a Streamable HTTP-t az MCP Inspectorral

Használja [Node.js 26.14.0](https://nodejs.org/) és a
[forrásból összeállított Inspector CLI](../../README.md#inspector-cli-setup). Miközben a
különálló kalkulátor fut, nyisson meg egy második PowerShell-terminált, állítsa be
`INSPECTOR_CLI` az adott beállításnál leírtak szerint, és futtassa:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Az eszközlista öt eszközt tartalmaz; az elsődleges hívás a következőt adja vissza `[11,13,17,19,23]`.
Használd a tényleges irányítópult-végpontot, és fűzd hozzá `/mcp` ha az Aspire-t teszteled
helyette. Ha a kapcsolat nem jön létre, ellenőrizd, hogy fut-e a szerver, és hogy a
port megfelelő-e.

## Tesztelés a GitHub Copilot Chat használatával a VS Code-ban

Ha az önálló kiszolgáló fut, válassza ki a Copilot-harness-t a VS Code-ban.
Futtassa **Chat: Open Customizations**, válassza ki **MCP Servers**, majd **Add Server**.
Válasszon HTTP-kiszolgálót, és írja be `http://127.0.0.1:5058/mcp`. Válassza a
workspace-root `.mcp.json` célhelyet, ha felajánlja a rendszer, vagy **Global** >
**Copilot Global** a személyes konfigurációjához.

Másik lehetőségként adja hozzá ezt a bejegyzést a `mcpServers` objektumhoz a munkaterület gyökérkönyvtárában
`.mcp.json` vagy a Copilot felhasználói konfigurációjához. Őrizze meg a meglévő bejegyzéseket;
lásd a [konfigurációs referenciát](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
a fájlok helyével és a beállítással kapcsolatban:

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

A régebbi `.vscode/mcp.json` a szerkesztő által kezelt `servers` formátumot a
helyi kompatibilitás érdekében; a továbbításra alkalmas definíciók továbbíthatók a Copilotnak, de
a Copilot harness nem olvassa be közvetlenül ezt a fájlt.

A csevegésben kérd ezt: „Mondj 3 prímszámot 6780 után”, és hagyd jóvá az eszközhívást, ha
a rendszer erre kér. Ellenőrizd a visszakapott értékeket: az eszköz öt prímszámot ad vissza, ezért az
asszisztensnek kell kiválasztania az első hármat. Ha az eszköz nem érhető el, ellenőrizd,
hogy fut-e a szerver, és nézd meg a szerver állapotát az **MCP-kiszolgálók**.
Önmagában egy konfiguráció hozzáadása nem igazolja, hogy működik az eszközhívás.
Azt is kérheted, hogy mondjon hét prímszámot 111 után, vagy megkérdezheted, hogyan lehet 24 nyalókát
egyenlően elosztani három gyerek között, és megnézheted, mely eszközöket használja az asszisztens.

## Fontolja meg az Azure-ba történő telepítést

A helyi tesztek nem telepítenek az Azure-ba, és nem végeznek élő felhőhívásokat. A telepítés
költségekkel járhat. Állítsa be az engedélyezést, mielőtt ezt a demót nyilvánosan
elérhetővé teszi, és külön ellenőrizze a felhő működését.

A mellékelt `azure.yaml` egy Azure Container Apps-telepítést ír le, de
a helyi minta nem biztosít távoli hitelesítést vagy engedélyezést.
Ne tegye közzé változtatás nélkül, és ne használja sajátjaként a példában szereplő telepítési URL-t. Kövesse
a [távoli telepítési ellenőrzőlistát](../../README.md#secure-a-remote-deployment),
állítsa be és ellenőrizze a hozzáférés-vezérlést, és gondoskodjon az erőforrások törléséről a
kiépítés előtt.

## Mi következik?

**Ellenőrzés:** Engedélyezi-e egy HTTP-cím, hogy a hívó használja ezeket az eszközöket? Nem.
A HTTP továbbítja a kéréseket; egy távolról elérhető szervernek emellett arra is szüksége van, hogy
hitelesítse a hívókat, és engedélyezze a műveleteiket.

A HTTP-kiszolgáló helyileg teszi elérhetővé a számtani eszközöket; önmagában a HTTP nem biztosítja a védelmüket
a távoli felhasználók számára. Térjen vissza a [lecke feladatához](../../README.md#exercise)
vagy folytassa a [bevált gyakorlatokkal](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->