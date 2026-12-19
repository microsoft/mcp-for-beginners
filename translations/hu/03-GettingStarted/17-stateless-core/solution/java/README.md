# Állapot nélküli mag Java-val

> Ez a lecke a következőt célozza meg: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ismerje meg a felderítést, a kérésenkénti metaadatokat, az explicit handle-öket és a replikák közötti
hitelesítést a hivatalos MCP Java SDK-val. Olvassa el a
[leckét és a csak helyi használatra vonatkozó identitásfigyelmeztetést](../../README.md) mielőtt HTTP
módot futtatna.

Ez a port csak az SDK modern API-ját használja, `io.modelcontextprotocol.modern`. Nem
használja az örökölt `io.modelcontextprotocol.server` és
`io.modelcontextprotocol.client` csomagokat, illetve a Springet. Úgy működik, mint a Python-,
TypeScript- és C-# megoldások, és ugyanazokon a nyelvfüggetlen teszteken megy át.

## Előfeltételek és beállítás

Használja az Eclipse Temurin JDK 25.0.5.1+2-t, az Apache Maven 3.9.x-et és a Python 3.13.17-et
a standard könyvtárra épülő tesztfuttatókhoz. Ebben a könyvtárban:

```powershell
mvn -B -ntp clean verify
```

Ez a következővel fordít: `--release 25`, lefuttat három JUnit-tesztet, és két
futtatható JAR-fájlt készít: `target\server.jar` és `target\client.jar`. A fordítás során a rendszer hibaként kezeli a
figyelmeztetéseket.

A rögzített verziók:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` valamint a Jackson 3 JSON-
  leképező).
- `tomcat-embed-core` 11.0.29, az SDK-t futtató szervletkonténer.
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, amely az STDERR-re naplóz, így a STDIO tiszta marad.
- JUnit 6.1.3.

Maga az SDK a következőt hozza magával: `reactor-core` 3.9.0-RC1, amely az a verzió, amelyet
`mcp-core` a 2.2.0 deklarál. Ez a minta nem írja felül.

A forrásfájlok itt találhatók: `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` tartalmazza a két eszközt és a közös kosártárolót:
  a hívóhoz kötött, szerver által kiadott handle-ök, 300 másodperces lejárat és
  100 kosáros korlát.
- `StatelessServer.java` egyetlen SDK-t futtat `McpServer` STDIO-n, vagy `--http`
  két Tomcat-replikát futtat egy átjáró mögött.
- `LocalBoundary.java` egy szervletfilter Origin-, Host- és
  oktatási tokenre vonatkozó ellenőrzésekkel. A hívót a transzport
  kontextusán keresztül adja át az SDK-nak.
- `Gateway.java` egy körkörös HTTP-átjáró, amely egy `X-Replica` fejlécet ad
  minden válaszhoz.
- `StatelessClient.java` az SDK-klienst valósítja meg: felderítés, nem támogatott verzióra vonatkozó
  próba, gyorsítótárra vonatkozó jelzések és egy másik replikán is használható handle.

## Futtatás

```powershell
java -jar target\client.jar
```

A kliens elindítja a következőt: `target\server.jar` STDIO-n, és kiírja:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

A kliens rögzíti a revíziót, és valódi felderítést hajt végre, örökölt
tartalékmegoldás nélkül.

HTTP-hez hagyja futni ezt a szervert:

```powershell
java -jar target\server.jar --http
```

A következőt írja ki: `{"url":"http://127.0.0.1:8017/mcp"}`. Használja a `--port 0` beállítást egy
szabad port kiválasztásához. Egy másik terminálban:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

A várt eredmény: `Created on A; continued on B` (vagy `B` majd `A`) és
`Documents: guide`. A szervert a Ctrl+C billentyűkombinációval állítsa le.

## Ellenőrzés

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

A várt eredmény:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Protokollteszt:** öt sikeres teszt.
- **Átiratteszt:** egy sikeres teszt, amely lejátsza a
  közös vezetékes átirat mind a kilenc lépését.
- **Inspector:** két felsorolt eszköz, ebben a sorrendben: `create_basket` majd
  `add_document`.

A tesztek maguk indítják el és állítják le a szervereiket. Az API eredetére és a bizonyítékok
korlátaira vonatkozó részletek a [leckében találhatók](../../README.md#inspector-and-source-provenance).

## Mit tud és mit nem tud itt a Java SDK

Az SDK kezeli a protokoll alapvető részeit. A minta a következőkre támaszkodik:

- `server/discover` és a kérésenkénti `_meta` borítékra. A
  `_meta` nélküli kérés Invalid Params hibát eredményez (`-32602`). Nem támogatott verzió esetén
  `-32022`a támogatott verziók felsorolásával `data.supported`.
- Gyorsítótárra vonatkozó jelzések. `ToolsFeature.ofSync` alapértelmezés szerint `tools/list` értéke `ttlMs=0` és
  `cacheScope=private`. A tároló az eszközöket rögzített sorrendben adja vissza.
- Annak ellenőrzése, hogy a `Mcp-Method` és `Mcp-Name` fejlécek megegyeznek-e a törzs tartalmával; eltérés esetén
  `-32020` hiba jelzése.
- Az eszközargumentumok és a strukturált eredmények ellenőrzése az egyes eszközök bemeneti
  és kimeneti sémái alapján.
- Host fejléc ellenőrzése a következőn keresztül: `DefaultServerTransportSecurityValidator`.
- HTTP-n nincs munkamenet-fejléc. Minden kérést külön kezel a rendszer, így az
  átjáró bármelyik replikához irányíthatja.

A minta néhány dolgot maga valósít meg, más részek pedig nincsenek implementálva:

- **Origin-ellenőrzés.** A lecke csak a következőket fogadja el: `http` Originokat a
  `localhost` vagy a `127.0.0.1`esetén; az üres és nem loopback Originok 403-as választ kapnak.
- **Hívóazonosság.** A bearer token és a hívó közötti hozzárendelés mintakód, és
  csak a két dokumentált, helyi oktatási tokent fogadja el. Az SDK biztosítja azt a
  `contextExtractor` hookot, amely átadja a hívót az eszközöknek. STDIO-n nincsenek
  fejlécek, ezért a hívó `local-process`.
- **Nem támogatott verzióra vonatkozó próba.** Az SDK-kliens mindig a saját protokollverzióját küldi.
  A kliens kézzel állítja össze a `1900-01-01` kérés borítékát, és
  az SDK transzportjának `exchange` metódusán keresztül küldi el.
- **Replikák és átjáró.** Mindkét replika ugyanabban a JVM-ben fut, és közösen használja a kosár
  tárolóját, valamint a több oda-vissza utat igénylő kérésállapotot védő kulcsot. Különálló
  folyamatokból álló rendszerhez adatbázisra és beállított közös kulcsra lenne szükség. Az
  átjáró mintakód, nem része az SDK-nak.
- **Nincs kipróbálva.** Több oda-vissza utat igénylő kérések (`input_required`),
  `subscriptions/listen`és az erőforrások támogatottak az SDK-ban, de a lecke nem használja őket,
  ezért a tesztek sem ellenőrzik ezeket.
- **Nem támogatott.** A Tasks bővítményt a Java SDK 2.2.0 nem támogatja
  ([szerver](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [kliens](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Ez a minta nem állítja, hogy támogatná a bővítményt.
- **API-stabilitás.** A modern API a 3.0-s verzióig változhat a kisebb kiadásokban.
- **Ideiglenes könyvtárak.** A Tomcat üres ideiglenes könyvtárakat hoz létre a következő alatt:
  `%TEMP%\mcp-for-beginners-17-java`. Futtatás után törölheti őket.

## Migrációs eltérések

Ezek a változtatások egy, a 2025-11-25-ös revízióhoz készült Java-szerverhez képest.
Források: a
[Java SDK 2.2.0 kiadási megjegyzései](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
és a [specifikáció változásnaplója](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
A 2.x sorozaton belüli API-változásokról lásd a
[MIGRATION-2.0.md fájlt](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Az API kiválasztása.** A 2025-11-25-ös korszakból származó szerver az örökölt
  `io.modelcontextprotocol.server.McpServer`API-t használja. Ez a szerver a
  `io.modelcontextprotocol.modern.server.McpServer`API-t használja. A protokollt a
  csomag kiválasztásával választja ki; semmi sem vált át automatikusan.
- **Kézfogás.** A `initialize` és `notifications/initialized` közötti egyeztetés
  megszűnt. A modern szerver elutasítja a `initialize` kérést, nem támogatott verzióra vonatkozó
  hibával. A kliensek meghívják a `server/discover`metódust, vagy közvetlenül küldenek egy kérést.
- **Képességek és verzió.** Ezekről korábban kapcsolatonként egyszer történt egyeztetés. Most
  minden kérés magában hordozza ezeket a következőben: `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, illetve
  `clientInfo`).
- **Munkamenetek.** Nincs `Mcp-Session-Id` fejléc és nincs munkamenetenkénti állapot.
  A szerver nem küld munkamenet-fejlécet. Az állapotot a hívóhoz kötött, szerver által kiadott handle-ök tárolják.
  a hívóhoz kötve.
- **HTTP-fejlécek.** A kliensek a következőket küldik: `Mcp-Method` és `Mcp-Name`, a szerver pedig
  ellenőrzi, hogy ezek egyeznek-e a törzzsel.
- **Katalógusok.** A szerveren regisztrált specifikációkat a következők váltják fel:
  az Ön által megvalósított tárolók, például `McpSyncToolRepository`, gyorsítótárazási
  jelzésekkel.
- **Szervertől klienshez intézett kérések.** A mintavételezést, az engedélykérést, a gyökereket és a pinget
  az eredmények váltják fel. A gyökerek, a mintavételezés és a naplózás `input_required` elavultnak minősül.
  elavult.

Az örökölt, állapot nélküli beállítás (`McpStatelessSyncServer` a
`HttpServletStatelessServerTransport`) beállítással nem a 2026-07-28-as protokollt használja. Továbbra is
a 2025-11-25-ös és korábbi revíziókat használja. A 2.2.0-s kiadási megjegyzések szerint a modern
csomag célja, hogy „megkülönböztesse ezt a »modern, állapot nélküli« protokollt az
»örökölt, állapot nélküli« implementációtól”. Ha a Spring AI 2.1.0-t használja, válassza ki kifejezetten a
`MODERN` módot; az örökölt alapértelmezés nem teszi a szervert megfelelővé a következőhöz:
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->