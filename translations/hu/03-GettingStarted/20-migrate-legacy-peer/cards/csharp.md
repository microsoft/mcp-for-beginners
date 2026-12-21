# C# migrációs kártya

> Ez a lecke a következőre vonatkozik: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ezzel a kártyával egy C# MCP-partnert a 2025-11-25-ös verzióról
a# 2026-07-28-as verzióra állíthatsz át a hivatalos C
SDK 2.4.1-gyel. Bemutatja a 2.4.0-ról 2.4.1-re történő
javítóverzió-frissítést, az állapot nélküli HTTP-t, a felderítést előnyben részesítő klienseket, az elavult API-kat és azt, hol található a

## Tasks bővítmény

- **Hivatalos SDK.** A C# SDK 2.4.1-et használd, .NET SDK 10.0.404-gyel (és 10.0.15-ös futtatókörnyezettel),
  a következő célzásával: `net10.0`. A C# az 1. szintű támogatási kategóriába tartozik az
  [SDK-listán](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hosztolás, függőséginjektálás és stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP-kiszolgálók
    (`WithHttpTransport` és `MapMcp`).
  - `ModelContextProtocol.Core` a 2.4.1 mindkét csomagon keresztül érkezik.
- **Egy csomag, mindkét verzió.** A Javával ellentétben itt nincs külön „modern”
  csomag. A verziót a következővel választhatod ki: `ProtocolVersion` a kiszolgálón és
  a kliens beállításaiban.

## A 2.4.0-ról 2.4.1-re

[A 2.4.1-es verzió](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
2026-12-04-én jelent meg. Ez szerializálási javítás, nem protokollmódosítás. Az
[összehasonlító nézet](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
nem érinti a kliens felderítési vagy egyeztetési kódját. A három változás:

- **Annotált tartalom
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  A 2.4.0-ban a következőt tartalmazó tartalmak `annotations` és a következőt tartalmazó erőforráshivatkozások `icons`
  szerializálása sikertelen volt. A kliens ezt kapta: `-32603` „Hiba történt.” A 2.4.1
  kijavítja ezt.
- **Null értékű tulajdonságok
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Az alapértelmezett szerializáló beállításai mostantól kiírják `null` a felhasználó által meghatározott tulajdonságokat,
  a következőben: `structuredContent` és a kliensek által küldött eszközargumentumokban. A protokoll
  típusokból továbbra is kimaradnak a null értékű tagok. A Tasks-kiszolgáló mostantól mindig kiírja a következőt: `ttlMs`
  (`null` korlátlan értéket jelent), a 2.4.0-s Tasks-kliens pedig nem tudja beolvasni a következőt:
  `"ttlMs": null`. Előbb frissítsd a Tasks-klienseket, vagy adj meg a tárolóhoz véges értéket:
  `DefaultTimeToLive`.
- **Mintavételezési médiatartalom
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  A mintavételezés során kapott kép- és hangadatok kódolása többé nem történik meg kétszer base64 formátumban.

E változások egyike sem érinti a lecke példáiban szereplő hívásokat. Minden C# példa
a következővel készült: `0 Warning(s)` és `0 Error(s)` és mindkét verzión sikeresen lefuttatta a tesztcsomagját:
A
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) szakaszban található szerződésellenőrzések
igazolják a két javítást. A 2.4.0-n ezek a megfelelő okból hibáznak:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Kiszolgáló: az állapot nélküli HTTP az alapértelmezett

`HttpServerTransportOptions.SessionMode` alapértelmezés szerint erre áll be:
`HttpServerSessionMode.Stateless` 2026-07-28-tól (SEP-2567). `Stateless` egy
kényelmi tulajdonsága a következő fölött: `SessionMode`: `Stateless = true` ezt választja ki:
`HttpServerSessionMode.Stateless`. A lecke példái explicit módon állítják be, hogy
a szándék egyértelmű legyen:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28-as kérések | `initialize` kliensek |
| --- | --- | --- |
| `Stateless` (alapértelmezés) | Kérésenként szolgálja ki. Nincs `Mcp-Session-Id`; a GET, a DELETE és a `/sse` ki van kapcsolva. | Nincs munkamenet; minden kérés önálló. |
| `Stateful` | Elutasítja a következővel: `-32022`, ezért a két útvonalat támogató kliens visszavált. | Munkamenet létrehozása. |
| `StatefulForInitializeClients` | Kérésenként szolgálja ki ugyanazon a végponton. | Munkamenet létrehozása. Ezzel fokozatosan állíthatod át a klienseket. |

Az állapot nélküli mód nem tud kiszolgálóról kliensre irányuló kéréseket küldeni. Ehelyett használj többfordulós
kéréseket (`input_required`) ; lásd a
[18. leckét](../../18-multi-round-trip/README.md). A kizárólag munkamenetekkel használható beállítások, például
a `IdleTimeout`, `MaxIdleSessionCount`és a
`EventStreamStore`az `MCP9006`.

`McpServerOptions.ProtocolVersion` hatálya alatt elavultak. Azt, hogy mit fogad el a kiszolgáló, a következő határozza meg:

- `null`: mind az öt verzió. `initialize` a kliensek az általuk kért verziót kapják meg
  vagy `2025-11-25`. A felderítést végző kliensek a következőt kapják: `2026-07-28`.
- `"2026-07-28"`: a kiszolgáló elutasítja a `initialize`.
- korábbi értéket: a kiszolgáló elutasítja a 2026-07-28-as kérésenkénti metaadatokat.

## Kliens: először felderítés, aztán tartalékmegoldás

`McpClientOptions.ProtocolVersion` az egyeztetést vezérli:

- **`null` (alapértelmezett).** A kliens előnyben részesíti a 2026-07-28-as verziót, és a következővel végzi a próbát:
  `server/discover`. Ha a próba hibát jelez vagy időtúllépés történik, visszaáll a
  `initialize` kézfogásra, és egy, a kiszolgáló által támogatott verzióra vált.
- **`"2026-07-28"`.** Ez egyszerre a kért és a minimális verzió.
  A kliens soha nem vált vissza; helyette kivételt dob: `McpException` . Minden
  kérés tartalmazza a következőt: `io.modelcontextprotocol/protocolVersion` a következőben: `_meta`.
- **Egy korábbi verzió, például a `"2025-11-25"`.** esetén a kliens kihagyja a próbát,
  és ezt használja: `initialize`.

A próba ennyi ideig vár: `DiscoverProbeTimeout`, alapértelmezés szerint 5 másodpercig. Egy hidegindítással induló
stdio-gyermekfolyamat, például `dotnet` egy DLL betöltése egy leterhelt buildügynökön, könnyen túllépheti ezt az időt.
Ekkor a rögzített verziót használó kliens ezt dobja: „A kiszolgáló nem támogatja a kért
„2026-07-28” protokollverziót”, a verziót nem rögzítő kliens pedig csendben visszavált a
`initialize`verzióra. Növeld az időtúllépést a hidegindítású partnereknél:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Ez a 2.4.1 ellenőrzésekor történt. Több tesztcsomag egyidejű futtatásakor
a 17. és 18. leckében szereplő stdio SDK-kliens tesztjei ezzel a hibával buktak el. Futtassuk
őket külön-külön: mindkét tesztcsomag kétszer is sikeresen lefutott.

## Az elavult API-k fordításkor figyelmeztetést adnak

A Roots, a sampling és a logging ugyanazt a diagnosztikai `MCP9005`formátumot használja. Minden üzenet így szól:
„A *funkció* funkció a 2026-07-28-as specifikációs verziótól elavultnak számít,
és egy későbbi verzióban eltávolítható. További információért lásd a SEP-2577-et.”
Az érintett tagok:

- Roots: `McpClientHandlers.RootsHandler` és `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, mindkét `McpServer.SampleAsync`
  túlterhelés, `McpServer.AsSamplingChatClient`valamint
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Minden figyelmeztetést tekints átállási feladatnak. A figyelmeztetés elnyomása helyett térj át a
kiszolgálóról kliensre irányuló kéréseknél a többfordulós kérések használatára. Ha mindenképpen
meg kell tartanod egy hívást a régebbi partnerek miatt, csak közvetlenül a hívás körül alkalmazd a `MCP9005` beállítást. További
keresendő elavult API-k: `MCP9004` (régi SSE), `MCP9006` (csak munkamenetekkel használható
HTTP-beállítások)és `MCP9007` (`AuthorizationRedirectDelegate`; használd helyettük a következőt:
`AuthorizationCallbackHandler`). Lásd a
[diagnosztikák listáját](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
A C# adattárban található minták figyelmeztetések nélkül fordulnak le, így egyik sem
hívja ezeket az API-kat.

## A Tasks külön csomag

A Tasks bővítmény a következőként jelenik meg:
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
A csomag függősége pontosan `ModelContextProtocol [2.4.1]`, ezért mindkettőt együtt
frissítsd. Nincs kísérletinek jelölve.

- Kiszolgáló: `WithTasks(store)` hirdeti a `io.modelcontextprotocol/tasks` verziót, és
  kiszolgálja a `tasks/get`, `tasks/update`kéréseket, valamint a `tasks/cancel`.
- Kliens: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`és a
  `CallToolWithPollingAsync`.

Két hiányosságot neked kell orvosolnod:

- `InMemoryMcpTaskStore` nem rendeli a feladatot annak kezdeményezőjéhez.
- A `tasks/cancel` kezelő akkor is visszaigazolja a kérést, ha a tároló
  elutasítja azt. A megszakítás elutasításához a tárolónak kivételt kell dobnia.

A [C-beli# Tasks-példa](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
bemutatja az engedélyezést, a lekérdezést, a megszakítást és egy olyan tárolót, amely minden feladatot a kezdeményezőjéhez köt.

## Futtatás

Használj .NET SDK 10.0.404-et és Python 3.13.17-et. A Python-tesztek csak a
standard könyvtárat használják. Minden kódblokk a tároló gyökeréből indul.

Állapot nélküli alaprész
([17. lecke](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Többfordulós
([18. lecke](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

A 03-as modul füsttesztjei és SDK-szerződésellenőrzései: fordítsd le a felsorolt hét projektet
a [.NET-tesztelési útmutatóban](../../tests/dotnet/README.md), majd futtasd a következőt:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

A következő eredményeket várd a 2.4.1-en:

- **A következő sikeresen lefordul::** `0 Warning(s)` és `0 Error(s)` minden projektnél.
- **A 17. lecke protokolltesztje:** `Ran 5 tests` és `OK`.
- **A 17. lecke átirattesztje:** `Ran 1 test` és `OK`. A teszt lejátssza a megosztott átviteli átirat mind a
  kilenc lépését, a következőtől kezdve:
  `first-request-without-discovery` eddig: `missing-envelope`.
- **A 18. lecke protokolltesztje:** `Ran 5 tests` és `OK`.
- **Füsttesztek:** három `PASS contract` sor (protokollrögzítés, null értékű
  strukturált kimenet és annotált tartalom), majd
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** öt `PASS` ellenőrzés, majd
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Ezek az ellenőrzések lefedik a felderítést, a kérésenkénti burkot és a verzióhibákat,
a gyorsítótárra vonatkozó jelzéseket, a kezdeményezőhöz kötött fogantyúkat, a többfordulós kéréseket és a Tasks
bővítményt. Nem fedik le a `subscriptions/listen` vagy a hitelesítést.

## A régi partnerrel végzett próbafuttatás

A [C-beli# migrációs önteszt](../solution/csharp/README.md) a rögzített
Python-partnereket futtatja a következőben: [`solution/python`](../solution/python/README.md) SDK-val
2.4.1. Rögzíti a vezetéken áthaladó adatokat, és bizonyítja, melyik verzió futott. Pythonra
3.10-es vagy újabb verzióra van szükséged a `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

A következő eredményeket várd: hét `PASS` ellenőrzés, majd
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

A futtatás megerősíti a fent leírt kliensviselkedést, és olyan részleteket is bemutat, amelyeket ez a
kártya másutt nem tárgyal:

- **A próba során előforduló minden JSON-RPC-hiba visszaesést eredményez,,** beleértve a `-32601`,
  `-32602`, `-32000`és az engedélyezési hibát is `-32010`. Stdio esetén a
  verziót nem rögzítő kliens ezt küldi: `initialize` a következő után: `-32010`. A labor
  `ConnectAsync` burka megállítja ezt `initialize` mielőtt az adat a vezetékre kerülne.
- **A HTTP 401-es és 403-as válasz nem eredményez visszaesést.** Ezek hibaként jelennek meg:
  `HttpRequestException`, és csak a `server/discover` kerül kiküldésre. Az üres
  HTTP 400 visszaesést eredményez.
- **Időtúllépés a próba során: a kliens ezt küldi: `notifications/cancelled`,** majd `initialize`.
- **A rögzített verziót használó kliens ennek ellenére próbát tesz,,** aztán ezt dobja: `McpException` a
  `initialize`előtt. Egy `-32010`után az üzenet továbbra is azt írja, hogy a kiszolgálónak „feltehetően szüksége van az inicializálási
  kézfogásra”, ezért a valódi okért nézd meg a nyomkövetést.
- **Az üres `{}` felderítési eredmény kivételt dob `JsonException`** ahelyett, hogy visszaállna:
  .
- **A kliens nem ellenőrzi a `structuredContent` értékkel való egyezést. `outputSchema`.**
  Ezt neked kell ellenőrizned.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->