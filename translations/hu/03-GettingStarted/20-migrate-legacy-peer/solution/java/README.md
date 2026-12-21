# Régi peer tesztelése Java nyelven

> Ez a lecke a következőre épül: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ez a Java-változata a lecke régi peerrel és/modern peerrel végzett gyakorlatának. Te
csatlakoztatod a hivatalos
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
verziót ugyanazokhoz a rögzített peerekhez, amelyeket a [Python-megoldás](../python/README.md) használ,
majd a protokollüzenetekből bizonyítod, hogy melyik protokollverzió futott. Csak az alapvető funkciókat fedi le
; Java-bővítési gyakorlatok nincsenek.

A Java SDK 2.2.0 nem vált át automatikusan. A modern kliense
(`io.modelcontextprotocol.modern.client`) csak a 2026-07-28-as verziót
küldi `initialize`el. A régi kliense (`io.modelcontextprotocol.client`)
a 2025-ös verziókat használja, és mindig ezzel kezdi: `initialize`. Egyik sem
vált át a másikra. Ezért ez a megoldás kifejezetten engedélyezendővé teszi a visszaminősítést, a tesztek pedig megmutatják, hogy az a kliens, amely a 2026-07-28-as verziót követeli meg,
egyértelmű hibával leáll a régi peer esetén, ahelyett hogy észrevétlenül a 2025-11-25-ös verziót használná.
egyértelmű hibával leáll a régi peer esetén, ahelyett hogy észrevétlenül a 2025-11-25-ös verziót használná.

Először olvasd el a [leckét](../../README.md) és a
[Java-migrációs útmutatót](../../cards/java.md) . Ezek ismertetik azokat a szabályokat, amelyeket ez a
tesztcsomag ellenőriz.

## Előfeltételek

- Temurin JDK 25 (ellenőrizve: 25.0.5.1+2) és Maven 3.9.x (ellenőrizve:
  3.9.11).
- Python 3.10 vagy újabb verzió a `PATH` a következőként `python`verzióval. A peerek csak a
  Python standard könyvtárát használják, ezért nem kell semmit telepítened hozzájuk. Ha az
  interpreterednek más a neve, állítsd be a `PYTHON` környezeti változót, például
  így: `$env:PYTHON = "python3"`.

A projekt rögzíti a következő verziókat: `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 a naplózáshoz, valamint JUnit 6.1.3.

## A tesztek futtatása

Ebből a mappából futtasd:

```powershell
mvn -B -ntp verify
```

Körülbelül 20 másodperc alatt erre számíts: `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` és
`BUILD SUCCESS` Minden teszt elindítja a saját peerfolyamatát
és leállítja a teszt végén. Egyetlen osztály futtatásához add hozzá a következőt:
`-Dtest=SilentDowngradeTest`.

A futtatás szándékosan néhány SDK-naplósort is kiír. Ezek várhatóak:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: egy régi peer a próbára a következővel válaszolt: `{}`.
- `Ignoring a malformed message from the server` és
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  a hibás peer, ahogyan azt előbb a modern, majd a régi transzport észlelte.
- `Tool call result validation failed`: a régi kliens elutasította a következőt:
  `--bad-output`.
- `MCP server process failed with code 1`: Windowson ez a kilépési kód jelenik meg
  amikor a régi kliens leállít egy peert.

## A tesztcsomag működése

A tesztcsomag nem tartalmaz MCP-szervert. A tesztek elindítják a Python-peereket
a következőből: `../python` a következővel: `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | Leírás |
| --- | --- |
| `auth_error_peer.py` | Szigorú, 2026-07-28-as stdio-szerver. `get_forecast` A következőre van szüksége: `WEATHER_TOKEN=let-me-in`, különben ezt adja vissza: `-32010`. A következővel válaszol: `initialize` a következővel: `-32022`. A tokennel ez a modern peer. |
| `legacy_peer.py` | Rögzített, 2025-11-25-ös stdio-szerver. `--discover-error` Azt választja ki, hogyan válaszoljon `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, vagy hogy hallgasson. |
| `broken_peer.py` | Néma peer, amely hallgat, vagy hibás adatot ír ki. |
| `http_peer.py` | Rögzített, 2025-11-25-ös Streamable HTTP-szerver, amely a következővel válaszol: `server/discover` 400, 401 vagy 403. |
<!-- markdownlint-enable MD013 -->

A következő osztályok `src/main/java/com/microsoft/mcp/sample/migration` végzik a
tesztelés munkáját:

- `Negotiator` határozza meg a kapcsolati szabályzatot. A modern klienssel próbát végez a `server/discover`
  segítségével, és a válasz alapján állapítja meg a verziót. Csak akkor tér
  át a régi kliensre, ha a `Options.allowLegacy()` értéke true.
  `Options.strict()` soha nem tér át.
- `RecordingTransport` és `RecordingLegacyTransport` az SDK saját
  transzportjait burkolják, és minden JSON-RPC-üzenetet egyetlen `WireTrace`.
- `RevisionProof.prove()` A kizárólag a nyomkövetésből állapítja meg, melyik verzió futott.
  `requireModern()` hibát dob, `SilentDowngrade` hacsak a nyomkövetés nem mutat
  sikeres `server/discover` és minden későbbi kérés nem tartalmazta a `2026-07-28`
  következő értéket: `_meta`. Használd CI-ellenőrzésként.
- `Exercise.tryTool()` és `tryResources()` értékkel térnek vissza, `Outcome`:
  `unsupported` ha a peer nem hirdet meg egy képességet vagy eszközt
  (nem küld ki semmit), `failed` ha egy elküldött kérés hibával végződött, vagy `ok`.
- `NegotiationException` a szabályzat minden kimeneteléhez külön alosztályt tartalmaz:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, valamint `SilentDowngrade`. A tesztek a típust ellenőrzik, nem csupán
  azt, hogy történt-e valamilyen hiba.

### A protokollüzenetek rögzítése

Mindkét SDK-klienshez olyan transzportot adhatsz meg, amelyet te hozol létre. A modern kliens
`McpClientTransport` egyetlen metódussal rendelkezik: `exchange()`, ezért a `RecordingTransport`
rögzíti az egyes kéréseket, mielőtt továbbítaná őket a tényleges transzportnak, és
rögzíti a visszaérkező üzeneteket. `RecordingLegacyTransport` ugyanezt
teszi a régi kliens `sendMessage()` és `connect()` metódusaival.

A kliens által küldött minden üzenet áthalad a burkolón, ezért az elküldött
metódusok listája teljes. Amikor a teszt azt ellenőrzi, hogy a kliens pontosan a következőket küldte el:
`server/discover`, `tools/list`, illetve `tools/call`, az bizonyítja, hogy egyetlen
`initialize` sem lett kiküldve. A peernek nem kell együttműködnie.

## Mit bizonyítanak az egyes tesztek

A tesztnevek így jelennek meg: `Class.method`. Minden osztály a megfelelő Python-osztályt tükrözi
a [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) mappában; a nevük végén a következő áll:
`Tests` a következő helyett: `Test`. Például a `StdioCompatibilityTest` a következőt tükrözi:
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Teszt | Mit bizonyít | Szabály |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | A modern peerrel szemben egy szigorú kliens a következő verziót egyezteti: `2026-07-28`. A kliens pontosan a következőket küldi el: `server/discover`, `tools/list`, `tools/call`, tehát semmilyen `initialize`. `structuredContent` nem felel meg a `outputSchema`feltételnek, és a `requireModern()` sikeres. | Egy mindkét korszakot támogató kliensnek "**KELLENE** ezzel a próbával kezdenie: `server/discover` mielőtt bármilyen más kérést küldene ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Egy `-32022` értéket felsoroló `2026-07-28` arra készteti az SDK-t, hogy egyszer újrapróbálkozzon. Az eredmény modern, visszaváltás nélkül, még akkor is, ha a régi verzió engedélyezett. Csonkított transzportot használ. `server/discover` „A kliens | KELLENE **hogy** a listából egy mindkét fél által támogatott verziót válasszon, és újrapróbálkozzon a kéréssel” `supported` verziókezelés ([Egy](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | amely csak a következőt sorolja fel: `-32022` hibát dob, akkor is, ha a régi verzió engedélyezett. Csonkított transzportot használ. `2099-01-01` verziókezelés: „vagy jelezzen hibát a felhasználónak, ha nincs kompatibilis verzió”; stdio: „Ne `NoMutualVersion`térjen | vissza a következőre: **és** dobjon hibát `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` . Csonkított transzportot használ. `-32021` „egy felismert modern JSON-RPC-hiba ... modern szervert azonosít” `ModernPeer`verziókezelés | , és ([minden régi verzióra vált vissza,](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`amikor `{}` engedélyezett. A nyomkövetés `initialize` , és `2025-11-25` hibásként utasítja el, mert `server/discover`, `initialize`, `notifications/initialized`, `tools/list`„A visszaváltás `requireModern()` NEM `legacy`. | függhet egyetlen konkrét hibakódtól” **stdio** Ha az 1 másodperces próbaidőn belül nem érkezik válasz, a visszaváltás engedélyezésekor a kliens átvált. A szigorú kliens a következővel áll le: („1 másodpercen belül nem érkezett válasz a szerver) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | felderítésére” `DowngradeRefused` (helyette./„észszerű időn belül nem válaszol: a szerver régi verziójú”) stdio | A néma vagy hibás adatot küldő peer miatt a kliens (hibát dob) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | 7 másodpercen belül, visszaváltás után is. A nyomkövetés végig `PeerUnavailable` megmarad. `unproven`. | Gyakorlat: minden várakozást korlátozz |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Egy szigorú kliens a következővel szemben: `legacy_peer` (`-32601` és `-32000`) hibát dob `DowngradeRefused` a „server/discover failed with -32601 (Method not found)hibaüzenettel. A peer lehet 2025-11-25-ös szerver, de ez a kliens a 2026-07-28-as verziót követeli meg, és nem vált vissza az initialize használatára.” Csak a következő `server/discover` lett elküldve. | Modern kliens régi szerverrel: „Stdio esetén az ügyfeleknek **KELLENE** először a következőt küldeniük, `server/discover` hogy a hiba determinisztikusan jelentkezzen; a kliens ezután a felhasználónak is érthető, megoldást kínáló hibát jelenít meg” ([verziókezelés](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Egy önálló modern kliens próba nélkül a következőt küldi: `tools/call` a következőnek: `legacy_peer`. A peer 2025-ös szabályok szerint dolgozza fel, az SDK pedig hiba nélkül visszaadja az előrejelzést. Csak a `requireModern()` jelzi: „a nyomkövetés szerint nem bizonyított: a kérésekre érkezett válasz, de sem a kézfogás, sem a felderítés nem járt sikerrel.” | „a próbavégzés továbbra is **AJÁNLOTT**: egyes régi szerverek ... egy korszak szempontjából nem egyértelmű metódust is feldolgoznának (például a `tools/call`) metódust régi szemantikával” (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Az SDK régi kliense a következőket küldi: `initialize` és `notifications/initialized` és a következőt kapja: `2025-11-25`. Csak ennek a csomagnak a kiválasztásával használhatod a 2025-ös verziót. `requireModern()` a nyomkövetést továbbra is a következőként utasítja el: `legacy`. | Gyakorlat: tedd egyértelművé a visszaminősítést |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Egy olyan nyomkövetés, amelyben a következők is `server/discover` és `initialize` sikeresek, azt bizonyítja, hogy `conflict`, és a `requireModern()` elutasítja azt. | Gyakorlat: a tesztkörnyezet nyomkövetés-ellenőrzője |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` a próbánál (`--guard-discover`) hibát dob, `PermissionDenied`akkor is, ha a régi verzió engedélyezett. | A tesztkörnyezet tudatos eltérése a specifikáció szövegétől; lásd: [Döntsd el, mikor válts vissza](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | A token nélkül a korszak modern marad, és a `get_forecast` következő értéke: `failed` „JSON-RPC-hiba -32010: Hozzáférés megtagadva: állítsd be a következőt: WEATHER_TOKEN". `requireModern()` továbbra is sikeres. | Gyakorlat: javítsd a hitelesítő adatokat, ne válts vissza |
| `PermissionTest.http401And403NeverTriggerDowngrade` | A próbára érkező HTTP 401 és 403 hibák miatt a kliens hibát dob `PermissionDenied`, és csak a `server/discover` lett elküldve. Az SDK `McpHttpStatusException` megőrzi a `WWW-Authenticate` kihívást (`resource_metadata=` vagy `insufficient_scope`). | Gyakorlat: a 401 és 403 a következőből ered: [hitelesítés](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nem verziókezelés |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Egy üres 400-as válasz kivételt vált ki a szigorú kliensből `DowngradeRefused`. Ha engedélyezett a legacy mód, a legacy HTTP-kliens ugyanazon az URL-en próbálkozik újra, és `get_forecast` hitelesítő adatok nélkül is működik. Ezért kell külön engedélyezni a visszaállást. | „A(z) `400 Bad Request`, a kliensnek **KELLENE** ellenőriznie a válasz törzsét, mielőtt visszaállásra vált”; „Ha a törzs üres, vagy nem egy felismert modern JSON-RPC-hiba, váltson vissza a következőre: `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Az érvényes `structuredContent` érvényes `ok` mindkét korszakban. | „A szervereknek **KELL** az ennek a sémának megfelelő, strukturált eredményeket biztosítaniuk” ([eszközök](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | A(z `--bad-output`esetén a modern kliens ellenőrzés nélkül adja vissza a hibás tartalmat, ezért `Exercise` érvényesíti azt, és jelzi a következőt: `failed` („Érvénytelen strukturált tartalom: ...”). A legacy kliens maga utasítja el azt („Az eszközhívás eredményének érvényesítése sikertelen”). A hibás tartalom a vezetéken is megjelenik, tehát az eszköz futott. | „Az ügyfeleknek **KELLENE** a strukturált eredményeket ennek a sémának megfelelően érvényesíteniük” (eszközök) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | Mindkét korszakban a(z) `resources` és az `get_alerts` eszköz `unsupported`kapcsolódás után. Az egyetlen elküldött kérés a következő: `tools/list`sem a(z) `resources/list` sem a(z) `tools/call` nem kerül elküldésre. | Gyakorlati tanulság: a nem támogatott és a sikertelen eset más-más javítást igényel; lásd: [A nem támogatott nem ugyanaz, mint a sikertelen](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | A Java nyomkövetési ellenőrzője a(z) fájlokban szereplő átiratokon megegyezik a Python-változattal: `../python/traces`: `before` értéke `legacy` értéke `2025-11-25`, `after` sikeresen lefut `requireModern()` nélkül `initialize`és a(z) `fallback` értéke `legacy` egy próbaválasz után. `-32601` Gyakorlati tanulság: minden nyelvet ugyanazzal az átirattal ellenőrizzünk | Megfigyelt SDK-viselkedés: minden nyelvet ugyanazzal az átirattal ellenőrizzünk |
<!-- markdownlint-enable MD013 -->

## Megfigyelt SDK-viselkedés

Ezek a 2026-12-05-i tesztfuttatásokból származnak. A használt Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 és Python 3.13.14 volt Windows rendszeren.

- **Nincs automatikus visszaállás.** A modern kliens soha nem küldi el a következőt: `initialize`, és
  a verziólistáját sem módosíthatod: a(z) `protocolVersions()` builder metódus
  csomagszintű hozzáférésű (`McpClient.java` L165), a lista alapértelmezett értéke pedig
  `[2026-07-28]` (L91). A legacy kliens mindig elküldi a következőt: `initialize`. Ahhoz, hogy
  mindkét korszakot támogassa, a kódod választja ki a klienst, ahogy azt a(z) `Negotiator` is teszi.
- **Nincs automatikus próba.** A modern kliens csak akkor hívja meg a(z) `server/discover` metódust, ha te meghívod a(z)
  metódust `discover()`. Enélkül egy régi partnerhez intézett hívás észrevétlenül sikeres lehet
  amint azt a(z) `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` is mutatja.
- **Egy hiányzó `resultType` értéke `complete`.** A 2025-ös válaszból hiányzik a(z)
  `resultType`, a modern kliens mégis elfogadja. A(z)
  [18. lecke Java README-fájlja](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  ugyanerről a hiányosságról ír.
- **Egy `{}` válasz dekódolásakor az eredmény `DiscoverResult`.** Az SDK alapértelmezett értékeket tölt ki
  és figyelmeztetést naplóz. `Negotiator` a nyers választ ellenőrzi a következőre:
  `supportedVersions`, ezért a(z) `{}` legacynek számít.
- **A modern kliens nem ellenőrzi a(z) `outputSchema`.** `Exercise` az SDK saját
  `structuredContent` függvényével érvényesíti `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **A legacy kliens ellenőrzi a(z) `outputSchema`** ha bekapcsolod a következőt:
  `enableCallToolSchemaCaching(true)`. Ezután ezt dobja:
  `IllegalArgumentException` („Az eszközhívás eredményének érvényesítése sikertelen”). Ha a gyorsítótárazás be van kapcsolva, a(z)
  értéket is elküldi `tools/list` a(z) `initialize()`részeként, ezért
  a visszaállást mutató nyomkövetés ezzel végződik: `tools/list`.
- **`-32022` egyszer újra megpróbálkozik** az ügyfél verziói közül az elsővel, amely
  listája tartalmazza a hibát. Egyébként az ügyfél ezt dobja: `supported` hiba listája tartalmazza. Egyébként az ügyfél ezt dobja:
  `McpException`. `-32021` érkezik meg, mint `McpMissingClientCapabilityException`,
  a(z) alosztálya `McpException`.
- **A HTTP-hibák megőrzik a részleteiket.** `McpHttpStatusException` tartalmazza a következőt:
  `statusCode()`, `headers()`, és `body()`, így elolvashatod a(z)
  `WWW-Authenticate` kihívást, és elindíthatod a hitelesítési folyamatot.
- **A modern stdio-átvitel eldobja azokat a sorokat, amelyek nem JSON-RPC-formátumúak**, így egy
  hibás adatokat küldő partner ugyanolyannak tűnik, mint egy néma: a próba ezzel végződik:
  `McpTimeoutException`.
- **A stdio-visszaállás újraindítja a partnert.** A két kliens nem osztozik egy
  átvitelen, ezért a legacy kliens új folyamatot indít. HTTP esetén
  újra felhasználja az URL-t.

## Várhatóan nem támogatott

Ezeket a Java SDK 2.2.0 nem kínálja. A tesztek ezeket
várhatónak, nem pedig hibának tekintik:

- **Automatikus, mindkét korszakot támogató mód.** A Python `mode="auto"` és a TypeScript
  `versionNegotiation: { mode: 'auto' }` változatának nincs Java-megfelelője; a(z)
  bizonyíték itt található: [Megfigyelt SDK-viselkedés](#observed-sdk-behavior). Tehát a(z)
  Python `test_sdk_auto_mode_downgrades_on_a_bare_401` változatának nincs Java
  megfelelője: nincs automatikus mód, amely visszaállna.
- **Protokollverzió kiválasztása a modern kliensen.**
- **Kimeneti séma érvényesítése a modern kliensen.** `Exercise` végzi ezt el.
- **Hiányzó `resultType`.** elutasítása
  A dekódolt eredményből nem derül ki, hogy a mező hiányzott-e, ezért csak a nyomkövetési ellenőrző tudja ezt ellenőrizni.
- **Bővítmények, köztük a Tasks.** Lásd a(z)
  [kártyát](../../cards/java.md#tier-and-extensions).

## A hivatalos SDK, nem a LangChain4j

Ez a tesztcsomag a következőt használja: `io.modelcontextprotocol.sdk:mcp`, a hivatalos Java SDK-t a(z)
SDK-k listájában [található](https://modelcontextprotocol.io/docs/sdk). A LangChain4j nem
a hivatalos MCP SDK, és egy LangChain4j-példa nem bizonyítja a 2026-07-28-i megfelelőséget.
A Spring AI 2.1.0 a hivatalos SDK-ra épül, de a(z)
beállítása nélkül a legacy protokollt használja; lásd a(z) `protocol: MODERN`beállítást; lásd a(z)
[kártyát](../../cards/java.md#choose-the-library).

## NEM ELLENŐRZÖTT

- **Példa-CI.** A mappa regisztrálva van a(z) `.github/samples.json`helyen, és
  `python .github/scripts/samples_ci.py --run` helyben sikeresen lefutott (19 teszten).
  A GitHub Actions még nem futtatta le. A Maven-feladatnak Pythonra van szüksége a
  futtatón, hogy elindítsa a partnereket.
- **macOS és Linux.** Csak Windows rendszeren futtattuk. A partnerek és az időkorlátok nem
  függenek az operációs rendszertől, de a naplóbejegyzések eltérhetnek.
- **Spring AI `protocol: MODERN`.** A tesztcsomag közvetlenül az SDK-t használja.
- **`-32022`, `-32020`, valamint `-32021` valódi partnertől származóan.** Egyetlen rögzített partner sem küldi el
  ezeket, ezért ezek a tesztek helyettesítő átvitelt használnak.
- **HTTP 5xx, 405, 3xx és HTTP-időtúllépések.** `Negotiator` ezeket egy
  üzemzavar (`PeerUnavailable`)esetén kezelik, de egyetlen rögzített partner sem küldi el őket, ezért egyetlen teszt sem
  fedi le ezeket.
- **A nyomkövetésben szereplő hibás sor.** A modern stdio-átvitel eldobja azt
  mielőtt a(z) `RecordingTransport` észlelné, így a nyomkövetés nem tudja megjeleníteni.
- **`modern_peer.py`.** Ehhez a Python SDK szükséges. Ez a tesztcsomag a(z)
  standard könyvtárat `auth_error_peer.py` használja modern partnerként, a tokent alkalmazva, ezért
  nem kell semmit telepítened a Pythonhoz.
- **A Python egyéb ellenőrzései.** `RegistrationTests` ellenőrzi egy Python-szerver
  `x-mcp-header` regisztrációját, és
  `test_fresh_captures_match_the_committed_traces` újra rögzíti az átiratokat
  a Python SDK-val. Ez a tesztcsomag csak kliensoldali, és egyiket sem tartalmazza.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->