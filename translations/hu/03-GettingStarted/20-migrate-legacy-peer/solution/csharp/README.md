# Migrálj egy novemberi peert a C# SDK-val

> Ez a lecke a következőre készült: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Futtasd ugyanazokat a befagyasztott régi és új MCP-peereket, mint a
[Python-megoldás](../python/README.md) a hivatalos C# SDK-val,
`ModelContextProtocol` 2.4.1-es verzióval, és a vezetéken keresztül bizonyítsd, hogy melyik revízió futott. Előbb olvasd el
a [lecke áttekintését](../../README.md) és a [C# kártyát](../../cards/csharp.md)
.

Az önellenőrzés ugyanazokra a kérdésekre ad választ C-ben,# amelyekre a Python-tesztek
Python esetében:

- Eléri-e a kliens a 2026-07-28-as verziót `initialize` kézfogás nélkül?
- Visszavált-e a 2025-11-25-ös verzióra, de csak ha ezt engedélyezed?
- Hangosan jelzi-e a hibát a csendes visszaminősítés?
- Külön kezeli-e a „nem támogatott” és a „sikertelen” esetet?

## Előfeltételek

- **..NET SDK 10.0.404.** A projekt célplatformja `net10.0`.
- **Python 3.10 vagy újabb** a `PATH` környezeti változóban `python`néven. A CI a 3.13.17-es verziót használja. A
  peerek csak a Python standard könyvtárát használják, ezért semmit sem kell telepíteni
  a pip segítségével. Másik interpreter használatához állítsd be a `PYTHON` környezeti változót,
  például így: `$env:PYTHON = "py"`.

Az egyetlen NuGet-csomag a `ModelContextProtocol` 2.4.1-es verzió. Ezt követően `dotnet restore`,
az önellenőrzéshez nincs szükség hálózatra: minden peer a gépeden fut, a HTTP
peer pedig a következő címen figyel: `127.0.0.1`.

## Mi található ebben a mappában?

| Fájl | Szerep |
| --- | --- |
| `MigrationLab.csproj` | Konzolalkalmazás. A figyelmeztetéseket hibaként kezeli. |
| `Program.cs` | Belépési pont. Futtatja az önellenőrzést. `--trace-dir <folder>` forgatókönyvenként egy JSON Lines nyomkövetést is ír. |
| `SelfTest.cs` | A hét ellenőrzés. Mindegyikhez kiírja a `PASS` vagy `FAIL` értéket, és 1-es kóddal lép ki, ha valamelyik ellenőrzés sikertelen. |
| `LabPolicy.cs` | A labor szabályai az SDK-n felül: `ProveRevision`, a `RequireModern` nyomkövetés-ellenőrző, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`és egy kis `outputSchema` ellenőrző. |
| `Wire.cs` | A rögzítők és a peer-indítók. |

A peerek nincsenek átmásolva. Az önellenőrzés a befagyasztott peereket a következő helyről indítja:
[`../python`](../python/README.md) a `python`segítségével, így minden nyelv
ugyanazokat a bájtokat használja:

| Peer | Felhasználás |
| --- | --- |
| `auth_error_peer.py` | A modern peer: szigorú, 2026-07-28-as szerver. A következővel `WEATHER_TOKEN=let-me-in`, `get_forecast` működik. Enélkül a hívás hibát jelez: `-32010`. `--guard-discover` a próbát is visszautasítja. |
| `legacy_peer.py` | Befagyasztott, 2025-11-25-ös szerver. `--discover-error` választja ki, hogyan válaszoljon `server/discover`. |
| `broken_peer.py` | Egy halott peer, amely sosem válaszol (`--mode silent`) vagy nem JSON-t ír (`--mode garbage`). |
| `http_peer.py` | Befagyasztott, 2025-11-25-ös Streamable HTTP-szerver, amely `server/discover` 400-as, 401-es vagy 403-as kóddal válaszol. |

## Futtatás

A tároló gyökeréből:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Várt kimenet. Az első sor a gépeden lévő teljes elérési utat mutatja, az
idők pedig változhatnak:

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

A futtatás körülbelül 10 másodpercet vesz igénybe, főként a Python-folyamatok indítása miatt. Minden várakozás
korlátozott idejű: a csendes peerek próbája 0,5 másodperc után időtúllépéssel végződik, a halott peerek
6 másodpercen belül hibáznak, és minden forgatókönyv határideje 30 másodperc.

A vezetéken zajló kommunikáció nyomkövetésének megőrzéséhez adj meg egy mappát:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Minden fájl üzenetenként egy JSON-objektumot tartalmaz, a következőkkel: `seq`, `dir`
(`client->server` vagy `server->client`), HTTP-forgatókönyvek esetén a HTTP-állapotkód,
és a JSON-RPC `message`. A C# nyomkövetéseket nem véglegesítjük, mert minden futtatás
ugyanazokat a tényeket ellenőrzi. Ha végeztél, töröld a mappát.

## A vezetéken zajló kommunikáció rögzítése

Az SDK nem naplózza helyetted a vezetéken zajló kommunikációt, ezért a labor a kliens alá rétegezve rögzíti:

- **A stdio.** `RecordingClientTransport` becsomagolja a `StdioClientTransport`részt. Ez
  rögzít minden `JsonRpcMessage` üzenetet, amelyet a kliens küld, és minden üzenetet, amelyet az SDK
  visszaolvas.
- **A HTTP.** `RecordingHandler`egy `DelegatingHandler` kéréseket használó `HttpClient` esetén
  `HttpClientTransport` rögzíti az egyes kérések törzsét és a válasz
  állapotkódját és törzsét.

`ProveRevision` ezután kizárólag ezekből az üzenetekből állapítja meg a korszakot. A sikeres
`initialize` a régi protokollt bizonyítja. A sikeres `server/discover`, amelyet kizárólag
tartalmazó `io.modelcontextprotocol/protocolVersion` kérések követnek `_meta`,
a modern protokollt bizonyítja. Minden más eset nem bizonyított.

A modern nyomkövetés rövidítve. Nem küld ki `initialize` értéket, és minden kérés
tartalmazza a verziót:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

A visszaállási nyomkövetés a következővel szemben: `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Mit bizonyítanak az egyes ellenőrzések?

A(z) **félkövér** idézetek a specifikációt tartalmazzák. A(z) *gyakorlat* jelölésű sorok a
labor mérnöki döntései, nem a specifikáció követelményei.

| Ellenőrzés | Mit bizonyít? | Szabály |
| --- | --- | --- |
| 1. Modern peer, nincs `initialize` | Ha a `ProtocolVersion` megmarad `null`, a kliens a 2026-07-28-as verziót egyezteti a következővel: `auth_error_peer.py`. A vezetéken pontosan `server/discover`, `tools/list`, `tools/call`jelenik meg. Minden kérés tartalmazza a verziót a(z) `_meta`. `structuredContent` megfelel a `outputSchema`követelményének, és a `RequireModern` sikeres. | Az a kliens, amely mindkét korszakot támogatja, **AJÁNLOTT** a következővel próbálkozzon: `server/discover` mielőtt bármilyen más kérést küldene ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. A régi peerre visszaáll | `-32601`, `-32602`, illetve a próbára adott `-32000` válasz egyaránt azt eredményezi, hogy a `initialize`. `NegotiatedProtocolVersion` továbbra is működik, `2025-11-25`, `get_forecast` régi protokollt jelez, és `ProveRevision` kivételt dob `RequireModern` . Az üres `SilentDowngradeException`felderítési eredmény kivételt dob, `{}` és nem küld `JsonException` értéket. `initialize`. | A visszaállás **NEM** függhet egyetlen konkrét hibakódtól ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. A rögzített verziójú kliens elutasítja a visszaminősítést | Ha a `ProtocolVersion = "2026-07-28"`van beállítva, a kliens kivételt dob: `McpException` („nem támogatja a kért '2026-07-28' protokollverziót”) a próba után, de még a(z) `initialize`előtt. A vezetéken csak `server/discover`szerepel, a bizonyíték pedig nem bizonyított. | Egy kizárólag modern protokollt támogató kliensnek **AJÁNLOTT** előbb próbát küldenie, hogy kiszámíthatóan hibázzon, és „használható hibaüzenetet jelenítsen meg a felhasználónak” ([verziókezelés](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. A csendes és halott peerek várakozási ideje korlátozott | Ha egy peer figyelmen kívül hagyja a próbát, a következő történik: `notifications/cancelled` a 0,5 másodperces `DiscoverProbeTimeout`után, majd `initialize`és végül a 2025-11-25-ös verziót használja. Rögzített verzióval ugyanez a peer a következő hibát adja: `McpException`. A halott peer – akár csendben marad, akár értelmetlen adatot ír – a következő hibával `TimeoutException` 6 másodpercen belül leáll, a nyomkövetése pedig bizonyítatlan marad. | A régi szerverek „implementációfüggő hibákkal válaszolnak, (általában `-32601` hibával, `-32602`) vagy egyáltalán nem válaszolnak” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). A 6 másodperces korlát *gyakorlat*. |
| 5. A hitelesítés sosem választ korszakot | HTTP-n keresztül a próbára adott 401-es és 403-as válasz kivételt dob: `HttpRequestException`és csak a(z) `server/discover` kerül kiküldésre. Az üres 400-as válasz visszavált a 2025-11-25-ös verzióra, a rögzített verziójú kliens pedig elutasítja. Stdio-n keresztül az SDK egy `-32010` próbára a(z) `initialize`. `LabPolicy.ConnectAsync` küldi, amely `initialize` még azelőtt blokkolja a kérést, hogy az elérné a vezetéket, és továbbra is lehetővé teszi, hogy egy `-32601` peerre visszaálljon. | Egy mindkét korszakot támogató kliens **MEGTEHETI, hogy** először modern kérést próbál küldeni, és ha az `400 Bad Request` akkor **AJÁNLOTT** megvizsgálnia a törzset ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). A 401-es és 403-as válasz [engedélyezési](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)hibából ered, `-32010` nem pedig verziókezelésből. Az, hogy a kliens nem áll vissza *esetén,*: a labor tudatos eltérése a specifikáció szó szerinti előírásaitól. |
| 6. A nem támogatott nem azonos a sikertelennel | A régi peerrel szemben a(z) `resources` nem támogatott, mert a(z) `ServerCapabilities.Resources` értékű, és nem kerül kiküldésre `null`. A(z) `resources/list` nem támogatott, mert a(z) `get_alerts` nem tartalmazza, és nem kerül kiküldésre `tools/list` . Egy `tools/call` token nélküli hívás a következő hibával sikertelen: `get_forecast` , és a kliens a 2026-07-28-as verzión marad, további `-32010`nélkül `initialize`. | *Gyakorlat.* A nem támogatott azt jelenti, hogy másik utat kell választani. A sikertelen azt jelenti, hogy ki kell vizsgálni. |
| 7. Kimeneti sémát sértő negatív eset | Ha a `--bad-output`mindkét peer a következőt adja vissza: `"temperature_c": "warm"` és nem küld `conditions`. `CallToolAsync` mindkét korszakban hiba nélkül ezt az eredményt adja vissza. `TryToolAsync` ezt a(z) `outputSchema` alapján ellenőrzi, és `failed`. | jelent. **KÖTELEZŐ** a szervereknek olyan strukturált eredményt visszaadniuk, amely megfelel a kimeneti sémának, az ügyfeleknek pedig **AJÁNLOTT** ellenőrizniük az eredményt ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Minden ellenőrzés a megfelelő okból hibázik. Amikor a(z)
`RefusePermissionDowngrade` engedélyezési ellenőrzést és a sémaellenőrzést letiltottuk, az 5. és a 7. ellenőrzés
sikertelen lett, és a futás 1-es kilépési kóddal zárult:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Mit csinál a 2.4.1-es SDK?

Ezek a viselkedések a fenti futtatásokból és a következőből derülnek ki:
[`McpClientImpl.cs` a v2.4.1-es verzióban](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
Az önellenőrzés mindegyiket ellenőrzi, ezért ha az SDK változása módosítja őket, a
futtatás sikertelen lesz.

- **A próbára adott bármilyen JSON-RPC-hiba visszaállást vált ki,,** kivéve `-32020`, `-32021`,
  és `-32022`
  ([L380–L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Ez magában foglalja a(z) `-32010`értéket is. Az SDK nem kezeli különleges esetként az engedélyezési hibát,
  ezért a labor körbeveszi a(z) `ConnectAsync`.
- **értéket. A HTTP 400-as és 404-es válasz visszaállást vált ki. Más állapotkódok nem.**
  ([L393–L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  A 401-es vagy 403-as válasz felszínre hozza a `HttpRequestException`hibát, ezért HTTP-n keresztül az SDK
  már eleve nem tekinti a jogosultsági hibát korszakválasztónak.
- **A próba időtúllépése visszaállást vált ki**
  ([L409–L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  A kliens a próbához ezt is elküldi: `notifications/cancelled` .
- **A rögzített verziójú kliens ettől még küld próbát,,** majd kivételt dob `McpException` mielőtt
  `initialize`
  ([L437–L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Az üzenet szerint a szerver „feltehetően initialize kézfogást igényel”,
  akkor is, ha a próbát ezzel utasították vissza: `-32010`. A valódi okot a
  nyomkövetésből derítheted ki.
- **Az üres felderítési eredmény nem jelzi a visszaállást.** `{}` kivételt dob,
  `JsonException` mert hiányoznak a kötelező `DiscoverResult` tagok. A
  lecke stdio-táblázata a „nem `DiscoverResult`eredményként” kezeli
  a legacy értéket, a Python-labor pedig visszaáll. A C# kliens ehelyett hangosan hibázik.
- **Az ügyfél nem ellenőrzi `structuredContent`.** `CallToolAsync`
  olyan tartalmat ad vissza, amely megsérti a `outputSchema` hiba nélkül. Ellenőrizd
  saját magad, ahogy `TryToolAsync` teszi.
- **A stdio-olvasó eldobja a nem JSON-formátumú sorokat**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Egy szemét adatot író partner ugyanúgy néz ki, mint egy néma partner, a rögzítő pedig
  nem látja ezeket a sorokat, mert a feldolgozó fölött helyezkedik el.

`SchemaCheck` esetében a `LabPolicy.cs` csak a labor sémái által használt kulcsszavakat fedi le:
`type`, `enum`, `required`, `properties`, `items`, valamint a `false` séma. Éles
környezetben használj teljes JSON Schema 2020-12-validátort.

## NEM ELLENŐRZÖTT

Ezeket az eseteket nem tesztelték, ezért ez a README azokon túl nem állít semmit, mint
amit az SDK forráskódja mond:

- **`-32022` közös verzióval vagy közös verzió nélkül.** A rögzített
  partnerek csak egy modern verziót támogatnak, ezért nem tudják aktiválni az SDK
  újrapróbálkozási útvonalát
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` és `-32021` a próbán.** Egyik rögzített partner sem küldi el ezeket. A
  forrás mindkettőt újradobja tartalékmegoldás nélkül
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, átirányítások és HTTP-időtúllépések.** `http_peer.py` csak
  400, 401 és 403 válaszokat ad.
- **Linux és macOS.** Az önteszt csak Windowson ment át. A CI ezen fut:
  `ubuntu-24.04`, amit ennél a projektnél még nem figyeltek meg.
- **Hidegindítások.** A válaszoló partnerek 10 másodperces
  `DiscoverProbeTimeout`, ahogy a [C# kártya](../../cards/csharp.md) javasolja.
  Az öntesztet még nem mérték leterhelt buildügynökön.
- **OAuth és `subscriptions/listen`.** A labor egyiket sem fedi le.

Vissza a [lecke áttekintéséhez](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->