# Java-migrációs kártya

> Ez a lecke a következőre készült: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ezzel a kártyával egy Java MCP-partnert a 2025-11-25-ös verzióról
a 2026-07-28-as verzióra állíthatsz át. Csak az alapfunkciók paritását fedi le, bővítési feladatokat nem tartalmaz.

## Válaszd ki a könyvtárat

- **Hivatalos SDK.** Használd az MCP Java SDK 2.2.0-t (`io.modelcontextprotocol.sdk:mcp`).
  A 2026-07-28-as API a következőben található: `io.modelcontextprotocol.modern.server` (belépési
  pont `McpServer`) és `io.modelcontextprotocol.modern.client` (belépési pont
  `McpClient`). A régi `io.modelcontextprotocol.server` és
  `io.modelcontextprotocol.client` csomagok változatlanok, és továbbra is a
  régebbi verziókat használják. A protokollt a csomag kiválasztásával választod ki. Lásd a
  [2.2.0-s kiadási megjegyzéseket](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  és a
  [modern szerver útmutatót](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Válaszd ki kifejezetten a modern protokollt. A
  beállítás nélkül a szerver vagy a kapcsolat a régi protokollt használja:
  - Szerver: `spring.ai.mcp.server.protocol=MODERN`. Lásd:
    [MCP 2026-07-28 („Modern”) szerverek](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Kliens: állítsd be `protocol: MODERN` minden egyes
    `spring.ai.mcp.client.streamable-http.connections.<name>` belépésnél. Lásd:
    [MCP 2026-07-28 („Modern”) kapcsolatok](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** nem a hivatalos MCP SDK. Az
  [SDK-k listája](https://modelcontextprotocol.io/docs/sdk) megnevezi a
  `modelcontextprotocol/java-sdk` Java-hoz valót. Egy LangChain4j-példa nem bizonyítja a
  2026-07-28-as megfelelőséget.

## A régi, állapot nélküli nem ugyanaz, mint a júliusi állapot nélküli

Az SDK régi, állapot nélküli szervere (`McpStatelessSyncServer` a következővel:
`HttpServletStatelessServerTransport`) a 2025-11-25-ös és korábbi verziókat használja
. Ha munkamenetek nélkül futtatod, attól még nem válik 2026-07-28-as szerverré.
A 2.2.0-s kiadási megjegyzések szerint az új protokoll külön csomagba került, „hogy
megkülönböztessük ezt a »modern, állapot nélküli« protokollt a »régi, állapot nélküli«
megvalósítástól”.

## Mi változik

- Nincs `initialize` kézfogás. A modern szerver nem támogatott verzióra vonatkozó hibával utasítja el a kérést. A kliensek meghívják a `initialize`
  metódust, vagy küldenek egy `server/discover`kérést közvetlenül.
  kérést közvetlenül.
- Minden kérés tartalmazza a protokollverziót, a kliens képességeit és a kliens
  adatait a `_meta`mezőben. A hiányzó burkoló Invalid Params hibát eredményez (`-32602`)hibaüzenetet, a
  nem támogatott verzió pedig `-32022`.
- Nincs `Mcp-Session-Id` fejléc. Az állapot a szerver által kiadott,
  hívóhoz kötött fogantyúkban tárolódik.
- A HTTP-kliensek elküldik a `Mcp-Method` és a `Mcp-Name`értéket, a szerver pedig ezeket ellenőrzi
  a törzshöz képest (`-32020` eltérés esetén.).
- A szerver által kezdeményezett kéréseket több oda-vissza fordulós kérések váltják fel: a
  szerver eredményt ad vissza a következővel: `resultType: "input_required"`. A gyökerek, a
  mintavételezés és a naplózás
  [elavult](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Lásd a
  [változásnaplót](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Szintek és bővítmények

A Java a 2. szintre sorolt SDK a [SDK-k listáján](https://modelcontextprotocol.io/docs/sdk).
Az [SDK-k szintjeit ismertető oldal](https://modelcontextprotocol.io/community/sdk-tiers) szerint
a 2. szintű SDK-kat „aktívan karbantartják, és dolgoznak a specifikáció teljes körű
támogatásán”. Egyik szint sem garantálja a bővítmények támogatását: ugyanaz az oldal azt írja, hogy
az olyan protokollbővítmények, mint a Tasks, „egyik szintnél sem kötelezők”. A Java SDK
2.2.0 a Tasks funkciót „Még nem támogatott” jelöléssel tünteti fel a
[szerver](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
esetén, a kliensnél pedig a „Bővítmények, beleértve a Tasks funkciót” kifejezést sorolja fel
[kliens](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Ne állítsd e kártya alapján, hogy a Java támogatja a bővítményeket.

## Futtasd a paritásellenőrzést

A
[állapot nélküli alaptananyag Java-portja](../../17-stateless-core/solution/java/README.md) ugyanazokat a nyelvfüggetlen teszteket futtatja, mint a Python-, TypeScript- és C-
megoldások.# megoldások.
Használd a Temurin JDK 25.0.5.1+2-t, a Maven 3.9.x-et és a Python 3.13.17-et. Innen:
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Elvárt eredmény:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Protokollteszt:** `Ran 5 tests` és `OK`.
- **átirat tesztje:** `Ran 1 test` és `OK`. A teszt újrajátssza a közös vezetékes átirat mind a kilenc lépését
  a közös vezetékes átiratból.

Ezek az ellenőrzések lefedik a felderítést, a kérésenkénti burkolót és a verzióhibákat,
a rögzített eszközsorrenddel alkalmazott gyorsítótár-jelzéseket, valamint a hívóhoz kötött fogantyút két
replika között. Nem fedik le a több oda-vissza fordulós kéréseket,
`subscriptions/listen`az erőforrásokat vagy bármely bővítményt.

## Futtasd a régi partnerrel végzett gyakorlatot

A [Java-gyakorlat a régi partnerrel](../solution/java/README.md) az SDK 2.2.0 modern és régi klienseit
ugyanazokhoz a rögzített Python-partnerekhez csatlakoztatja, mint a Python
megoldás, és ellenőrzi a vezetéken zajló kommunikációt. Használd ugyanazt a JDK-t és a Mavent, valamint a Python 3.10-es vagy
újabb verzióját, például `python`a következő parancsot. Innen:
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Elvárt eredmény `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. A tesztek
az SDK 2.2.0-ról a következőket figyelték meg:

- **Nincs automatikus visszaállás.** A modern kliens soha nem küldi el a
  `initialize`értéket, a régi kliens pedig mindig elküldi. A csomag kiválasztása
  egyúttal a korszak kiválasztása is, ezért a megoldás csak akkor áll vissza, ha ezt külön kéred.
- **A modern kliens nem végez önállóan próbát.** Először hívd meg a `discover()` metódust.
  Enélkül egy `tools/call` 2025-11-25-ös partnerhez intézett kérés hiba nélkül sikerül,
  mert a kliens a hiányzó `resultType` értéket teljesnek tekinti. Ezt csak egy nyomkövetési
  ellenőrzés képes észlelni.
- **A modern kliens nem ellenőrzi a `structuredContent`** értéket a
  `outputSchema`mezővel szemben. A megoldás az SDK
  `JsonSchemaValidator`mezőjével végez ellenőrzést. A régi kliens csak akkor ellenőriz, ha meghívod a
  `enableCallToolSchemaCaching(true)`.
- **A HTTP 401 és 403 válaszok `McpHttpStatusException`** ként érkeznek meg az állapottal,
  fejlécekkel és törzzsel, így a `WWW-Authenticate` kihívás megmarad. A
  megoldás soha nem küldi el a `initialize` válaszok után.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->