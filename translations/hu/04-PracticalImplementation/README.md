# Gyakorlati megvalósítás

[![MCP-alkalmazások összeállítása, tesztelése és telepítése](../../../translated_images/hu/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Használd az alábbi verziózott forrást, ha a videó régebbi SDK-szintaxist mutat.

Ez a fejezet az MCP koncepcióit működő eszközökké, erőforrásokká, promptokká és
kliensekké alakítja. Kezdj egy helyi példával, próbáld ki a protokoll viselkedését, majd
vedd számításba a távoli telepítéshez szükséges további vezérlőket.

Ez a lecke az alábbi célverzióra készült: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Középhaladó. **Becsült gyakorlási idő:** 60–120 perc,
a beállítás, a letöltések és a felhőerőforrások létrehozásának ideje nélkül.

## Mielőtt elkezded

Először végezd el a [tesztelési](../03-GettingStarted/08-testing/README.md) és
[telepítési](../03-GettingStarted/09-deployment/README.md) leckéket.
Tudnod kell helyi szervert futtatni, klienssel eszközt meghívni, valamint
elmagyarázni, miért igényel a távoli hozzáférés hitelesítést és jogosultságkezelést. Válassz
egy olyan nyelvet, amelyet olvasni tudsz; nem kell minden futtatókörnyezetet telepítened.

Az **SDK** (szoftverfejlesztői készlet) könyvtárak olyan gyűjteménye, amelyek szoftverek készítésére szolgálnak.
A **stdio** (szabványos bemenet/kimenet) lehetővé teszi, hogy a kliens üzeneteket váltson
az általa elindított folyamattal. A **gyorsítótár** eredményt tárol az esetleges újrafelhasználáshoz;
a gyorsítótár metaadatai tájékoztatják a klienst arról, hogy újrafelhasználhatja-e az adatot, és mennyi ideig. Az
**átjáró** a kliens és a szerver között helyezkedik el, és ellenőrizheti vagy irányíthatja a hálózati
kéréseket.

## Tanulási célok

A lecke végére képes leszel a következőkre:

- MCP-funkciók megvalósítása hivatalos SDK-val.
- A kliens és szerver közötti tényleges interakciók hibakeresése és tesztelése.
- Újrafelhasználható eszközök, erőforrások és promptok készítése.
- Több eszközt összekapcsoló munkafolyamat megtervezése.
- A lapozás, a hibakezelés és a távoli telepítés határainak elmagyarázása.

## Gyakorlat: válassz egy mintát

1. Válassz ki egy sort, majd kövesd a hozzá tartozó beállítási és tesztelési útmutatót. A Python jó
   kiindulópont, ha együtt szeretnéd megvizsgálni a szervert és a klienst.
2. Keress meg egy regisztrált eszközt, és kövesd végig a bemeneti adatait a klienshíváson
   és az eredményen keresztül. Ezután keress egy erőforrást vagy promptot, ha a minta tartalmaz ilyet.
3. Futtass hibás bemenetet ellenőrző tesztet a minta tesztjei között. Állapítsd meg, hogy a
   hiba validációs hiba, eszközhiba vagy kapcsolati probléma-e.
4. Ezután térj vissza az alábbi feladathoz és tudásellenőrző kérdéshez.

A minták README-fájljai PowerShell-parancsokat használnak; a megadott
könyvtárakból futtasd őket. A beállítás és a függőségek nyelvenként eltérnek.

| Minta | SDK-cél | Futtatókörnyezet célja | Fókusz |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET SDK `10.0.404` | HTTP-szerver és helyi Aspire-vezénylés |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Spring-integráció és szolgáltatói határok |
| [JavaScript](samples/javascript/README.md) | Moduláris szerver/kliens `2.4.0` | Node.js `26.14.0` | Befejezőeszköz, erőforrássablon, események |
| [TypeScript](samples/typescript/README.md) | Moduláris szerver/kliens `2.4.0` | Node.js `26.14.0` | Típusos megfelelő és megosztott protokolltesztek |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Eszközök, erőforrások, promptok, teljes kliens |
| [Lapozás](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Korlátozott katalógusoldalak és validált kurzorok |
| [Gyorsítótárazás](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` és `cacheScope` tippek, gyorsítótár-módok, megosztott tárolók |

Ezek ellenőrzési célok, nem jelentik annak ígéretét, hogy minden külső gazdagép vagy
szolgáltatás támogatja ezt a verziót. Az SDK-kiadások és a protokollverziók
különböző verziószámok. Kövesd az egyes minták saját beállítási és bizonyítékalapú útmutatóját.

A Node- és Python-befejezőeszközök ezt használják: `demo-model` és szimulált válaszokat.
Nem hívnak meg szolgáltatót, és nem bizonyítják a valódi modell minőségét, késleltetését vagy token-
felhasználását. A tesztek, ahol alkalmazható, behelyettesítik a szolgáltatói határokat; az éles felhőhívások
külön ellenőrzést igényelnek.

Hivatalos hivatkozások:

- [SDK-áttekintés](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Aktuális specifikáció](https://modelcontextprotocol.io/specification/2026-07-28/)

## A szerver alapvető elemeinek megvalósítása

**Az erőforrások** URI-kon keresztül tesznek elérhetővé kontextust. Felsorolhatod az erőforrásokat vagy erőforrássablonokat,
majd beolvashatsz egy konkrét URI-t. A Python-példa ezt teszi elérhetővé: `models://` és egy
`greeting://{name}` sablont. Az erőforrásokhoz való hozzáféréshez továbbra is jogosultságkezelés szükséges, ha
az adatok nem nyilvánosak.

**A promptok** újrafelhasználható üzeneteket biztosítanak, amelyeket az alkalmazás bemutathat egy
modellnek. A Python- `review_code` prompt a megadott kódot egy kódellenőrzési
kérésbe illeszti; magát a kódot nem futtatja le, és az ellenőrzést sem végzi el.

**Az eszközök** hívható műveleteket tesznek elérhetővé bemeneti sémákkal. A modell javasolhat egy
hívást, de a végrehajtást, a felhasználói jóváhagyást és a hozzáférést a gazdagép vezérli. Validáld
az argumentumokat, engedélyezd a kért műveletet, és hiba esetén adj vissza látható hibaüzenetet.
A séma validálása önmagában nem jogosít fel egy művelet végrehajtására.

A régebbi példák másolása helyett olvasd el a hivatkozott forráskódot; kerüld a régi `.tool(...)`, inicializálási,
vagy szerverről kliensre irányuló visszahívási kódrészleteket. A Node-példák moduláris SDK-
regisztrációt és a modern `serveStdio` belépési pontot használnak. A Python-kliens rögzíti a
verziót, és kifejezetten elküldi a felderítési kérést, így elkerüli az SDK mesterséges,
rögzített felderítési gyorsítótárát.

## A protokoll működésének tesztelése

A modern protokoll nem használja a következőket: `initialize`,
`notifications/initialized`vagy `Mcp-Session-Id`. Minden kérés tartalmazza a saját
verzióját és a kliens metaadatait. A szerverek megvalósítják a `server/discover`funkciót, visszaadják a
szerver metaadatait, és elutasítják a nem támogatott verziókat.

A tesztek valódi klienseket és szervereket indítanak el. Némelyik folyamatok között,
stdio használatával cserél üzeneteket; mások HTTP-kéréseket küldenek egy visszacsatolási címre, amely
a saját gépeden marad. Egyes tesztek az eredeti üzeneteket is megvizsgálják,
beleértve az eredménytípust és a gyorsítótár metaadatait, nem csupán az Inspector
formázott megjelenítését.

A megosztott Node-tesztkészlet telepíti mindkét nyelvi változatot, lefordítja a TypeScriptet,
majd JavaScriptből futtatja a teszteket. A Python-tesztkészlet emellett elindítja a lapozási
és gyorsítótárazási programokat is. A pontos parancsokat a hozzájuk tartozó README-fájlban találod.

stdio-szervereknél ne írj naplókat a stdoutra. Újrapróbálás előtt derítsd ki a hiba okát;
alkalmazásszintű műveletkulcs és egyeztetés nélkül egy írás megismétlése
újra végrehajthatja a mellékhatást. A műveletkulcs olyan azonosító, amelyet az alkalmazás
az ugyanazon írás ismételt kéréseinek felismerésére használ; a szervernek ellenőriznie és rögzítenie kell
ahhoz, hogy ez a védelem működjön. Az egyeztetés annak ellenőrzését jelenti, hogy az
írás már végrehajtódott-e, mielőtt eldöntenéd, mi legyen a következő lépés. Nagyobb
listák esetén kövesd a [lapozási gyakorlatot](pagination/README.md).

## Az Inspector CLI beállítása

Az Inspector egy opcionális eszköz, amellyel kéréseket küldhetsz egy MCP-szervernek; a
minták tesztjeihez nincs rá szükség. Kövesd a [forrásból történő összeállításra vonatkozó útmutatót](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
az Inspector lefordításához `2.18.0`, majd állítsd be a CLI elérési útját a PowerShellben:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Térj vissza a kiválasztott minta könyvtárába, és futtasd az ott dokumentált CLI-parancsokat.
Mindig add meg ezt: `--protocol-era modern`: az alkalmi parancsok különben alapértelmezés szerint a
régi verziót használják. `--connect-timeout 15000` ezredmásodpercben mérendő. Több
`--tool-arg` argumentumhoz használj egy variadikus `key=value` kapcsolót.

Ez a CLI-t építi fel, nem az interaktív webalkalmazást. Csak
nem érzékeny mintaadatokat használj, és privát adatok használata előtt ellenőrizd a függőségeket.

## Távoli telepítés biztonságossá tétele

A helyi stdio-példák megbízható folyamatindításra épülnek. Ha egyet hálózati
figyelő mögé helyezel, attól még nem kap automatikusan hitelesítést vagy jogosultságkezelést.
Streamable HTTP esetén minden kéréshez egyező `Mcp-Method` és – ha
szükséges – `Mcp-Name` fejlécek tartoznak. Az átjárónak meg kell őriznie a törzset és a szükséges
metaadatokat, validálnia kell vagy továbbítania kell a megfelelő hitelesítési kihívást, és
nem szabad újra bevezetnie az eltávolított munkamenet-azonosítós vagy régi `/sse` folyamatot.

Az Azure API Management egy példa az átjáróra. Szabályzatokat alkalmazhat és
korlátozhatja a kérések gyakoriságát, de a szervernek továbbra is ellenőriznie kell, hogy a tokent neki
állították-e ki, és hogy a hívó végrehajthatja-e a kért műveletet. Ne adj tovább
változtatás nélkül egy másik erőforrásnak szánt tokent egy háttérszolgáltatásnak.
Távolítsd el a hitelesítő adatokat és az érzékeny kérésadatokat a naplókból.

A helyi minta sikeres futtatása után végezd el ezt a telepítési gyakorlatot:

1. Válaszd ki a HTTP-mintát, és dokumentáld a tényleges portot, végpontot és futtatókörnyezetet.
2. Az aktuális forráskódot csomagold be, ne egy régi, külső sablont, amelyről csak feltételezed, hogy
   kompatibilis a protokollal. A titkokat a platform titokkezelőjében tárold.
3. Állíts be HTTPS-t és jogosultságkezelést, mielőtt nyilvánosan elérhetővé teszed. Ellenőrizd, hogy
   a tokent ehhez a szerverhez szánták-e, és csak a hívónak szükséges engedélyeket
   adja-e meg.
4. Állítsd be az átjáró kérés-/fejléc-kezelését és a kérések méretének korlátozását,
   a végrehajtási időt és a gyakorisági korlátokat.
5. Ellenőrizd egy valódi SDK-klienssel a felderítést és egy engedélyezett műveletet az
   átjárón keresztül. Ellenőrizd azt is, hogy a token hiánya, a hibás közönség, az elégtelen
   engedélyek és az egymásnak ellentmondó metódusnév-/fejlécek hibát okoznak-e.
6. Próbáld ki a takarítást, a hitelesítő adatok cseréjét és a megfigyelhetőséget úgy, hogy nem naplózol
   tokeneket vagy nyers, privát tartalmat.

A helyi példák nem állítanak be távoli telepítést, identitásszolgáltatót
vagy átjárószabályzatot. A szolgáltatás nyilvánossá tétele előtt ezeket külön ellenőrizd.
Az erőforrások létrehozása költségekkel járhat; teszt-előfizetést használj, és töröld az
erőforrásokat.

Tekintsd át az [engedélyezési specifikációt](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
és a [biztonsági leckéket](../02-Security/README.md) a telepítés előtt.

## Gyakorlat

Tervezz munkafolyamatot a saját szakterületed egyik problémájához:

1. Azonosíts három vagy négy hasznos műveletet és a hozzájuk szükséges engedélyeket.
2. Rajzold le, hogyan lép kapcsolatba egymással a gazdagép, a modellszolgáltató, az MCP-kliens és a szerver.
3. Valósíts meg egy műveletet egy futtatható minta tényleges SDK-mintáját követve.
4. Adj hozzá egy promptot, amely leírja a használat módját anélkül, hogy további jogosultságokat adna.
5. Teszteld a sikeres végrehajtást, a hibás bemenetet, az elutasítást és az ismételt kérést.
6. Döntsd el, mely állapotokhoz kell explicit azonosító, lejárat vagy műveletkulcs.

## Ellenőrizd a tudásodat

1. Mi a különbség az eszköz, az erőforrás és a prompt között?
2. Miért nem jogosít fel önmagában a séma validálása egy eszközhívásra?
3. Mit kell tennie a kliensnek a lapozási kurzorral?

**Ellenőrzés:** Az eszköz műveletet hajt végre, az erőforrás kontextust biztosít, a
prompt pedig újrafelhasználható üzeneteket ad. A jogosultságkezelés külön dönti el, hogy
a hívó végrehajthatja-e a műveletet. Add vissza változatlanul a kurzort, amíg
a szerver nem jelez vissza több következő kurzort.

## Összefoglalás és következő lépések

Végigkövettél egy helyi MCP-műveletet, és átgondoltad, mi változik hálózati
határon. Folytasd a [lapozással](pagination/README.md) és a
[gyorsítótárazással](caching/README.md) kapcsolatos célzott, opcionális gyakorlatokkal, majd alkalmazd a tanultakat
a
[bevált gyakorlatok](../08-BestPractices/README.md) és az
[esettanulmányok](../09-CaseStudy/README.md)segítségével. Haladóbb, opcionális témákat a következő helyen találsz:
[haladó témák](../05-AdvancedTopics/README.md).

**Előző lecke:** [MCP-szerverek telepítése](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->