# Migracija novembrskega strežnika s C# SDK

> Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Isti zamrznjeni stari in novi strežnik MCP poganjajte kot v
[rešitvi za Python](../python/README.md) z uradnim C# SDK-jem,
`ModelContextProtocol` 2.4.1, in na podlagi prometa dokažite, katera različica je bila uporabljena. Najprej preberite
pregled [lekcije](../../README.md) in [kartico# C](../../cards/csharp.md)
najprej.

Samopreizkus odgovarja na ista vprašanja za C# kot testi za Python
za Python:

- Ali odjemalec doseže 2026-07-28 brez `initialize` rokovanja?
- Ali preklopi nazaj na 2025-11-25 samo, če to dovolite?
- Ali tiha vrnitev na starejšo različico jasno odpove?
- Ali sta »ni podprto« in »ni uspelo« ločena pojma?

## Predpogoji

- **.NET SDK 10.0.404.** Projekt uporablja `net10.0`.
- **Python 3.10 ali novejši** v vašem `PATH` kot `python`. CI uporablja različico 3.13.17. Strežniki uporabljajo samo standardno knjižnico Python, zato ni treba ničesar namestiti
  s pip. Če želite uporabiti drug tolmač, nastavite
  spremenljivko okolja, `PYTHON` na primer
  Edini paket NuGet je `$env:PYTHON = "py"`.

2.4.1. Po `ModelContextProtocol` tem `dotnet restore`,
samopreizkus ne potrebuje omrežne povezave: vsak strežnik se zažene v vašem računalniku, strežnik HTTP pa posluša na
naslovu `127.0.0.1`.

## Kaj je v tej mapi

| Datoteka | Vloga |
| --- | --- |
| `MigrationLab.csproj` | Konzolna aplikacija. Opozorila obravnava kot napake. |
| `Program.cs` | Vstopna točka. Zažene samopreizkus. `--trace-dir <folder>` zapiše tudi po eno sled JSON Lines za vsak scenarij. |
| `SelfTest.cs` | Sedem preverjanj. Za vsako izpiše `PASS` ali `FAIL` in ob neuspehu katerega koli preverjanja konča z izhodno kodo 1. |
| `LabPolicy.cs` | Pravila laboratorija, ki dopolnjujejo SDK: `ProveRevision`, varovalo sledi, `RequireModern` in majhen `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`preverjevalnik. `outputSchema` Snemalniki in zaganjalniki strežnikov. |
| `Wire.cs` | Strežniki niso kopirani. Samopreizkus zažene zamrznjene strežnike v |

z
[`../python`](../python/README.md) , zato vsak jezik komunicira z `python`istimi bajti:
Strežnik

| Uporaba | Sodoben strežnik: strog strežnik različice 2026-07-28. Z |
| --- | --- |
| `auth_error_peer.py` | deluje. Brez tega klic odpove z `WEATHER_TOKEN=let-me-in`, `get_forecast` zavrne tudi sondo. `-32010`. `--guard-discover` Zamrznjen strežnik različice 2025-11-25. |
| `legacy_peer.py` | izbere način odgovora `--discover-error` Mrtev strežnik, ki nikoli ne odgovori `server/discover`. |
| `broken_peer.py` | ali ne zapiše veljavnega JSON-a (`--mode silent`) Zamrznjen strežnik Streamable HTTP različice 2025-11-25, ki odgovarja (`--mode garbage`). |
| `http_peer.py` | s statusno kodo 400, 401 ali 403. `server/discover` Zagon |

## Iz korenske mape skladišča:

Pričakovani izhod. Prva vrstica prikazuje celotno pot v vašem računalniku, časi pa

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

se razlikujejo:
Zagon traja približno 10 sekund, večinoma zaradi zagona procesov Python. Vsako čakanje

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

je časovno omejeno: tihe sonde imajo 0,5-sekundno časovno omejitev, mrtvi strežniki odpovejo
v 6 sekundah, vsak scenarij pa ima 30-sekundni rok.
Če želite obdržati sledi prometa, podajte mapo:

Vsaka datoteka vsebuje po en objekt JSON na sporočilo, z

```powershell
dotnet run --no-build -- --trace-dir traces
```

ali `seq`, `dir`
(`client->server` , statusno kodo HTTP za scenarije HTTP, `server->client`)in JSON-RPC
. Sledi C `message`niso vključene v skladišče, ker vsak zagon# preveri ista dejstva. Ko končate, mapo izbrišite.
Kako se beleži promet

## SDK ne beleži prometa, zato ga laboratorij zajame pod odjemalcem:

stdio

- **ovije.** `RecordingClientTransport` . Beleži `StdioClientTransport`vsako
  sporočilo, ki ga pošlje odjemalec, in vsako sporočilo, ki ga SDK `JsonRpcMessage` prebere.
  HTTP
- **, a.** `RecordingHandler`na `DelegatingHandler` uporablja, beleži vsako telo zahteve ter status in telo `HttpClient` odgovora.
  `HttpClientTransport` nato določi obdobje samo na podlagi teh sporočil. Uspešen
  dokazuje združljivost s starejšo različico. Uspešen

`ProveRevision` , ki mu sledijo samo
`initialize` zahteve, ki vsebujejo `server/discover`v
dokazuje sodobno različico. Vse drugo ostane nedokazano. `io.modelcontextprotocol/protocolVersion` Sodobna sled, skrajšana. Noben `_meta`,
se ne pošlje, vsaka zahteva pa

vsebuje različico: `initialize` Sled preklopa nazaj na starejšo različico
Rezervni preklop

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Kaj dokazuje posamezno preverjanje `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Pravila v

krepkem tisku **so navedena kot citati specifikacije. Vrstice z oznako** praksa *predstavljajo inženirske odločitve tega* laboratorija, ne zahtev specifikacije.
Preverjanje

| Kaj dokazuje | Pravilo | 1. Sodoben strežnik, brez |
| --- | --- | --- |
| Ko je `initialize` | nastavljen na `ProtocolVersion` , odjemalec se pogaja za 2026-07-28 z uporabo `null`. Promet je natančno `auth_error_peer.py`. Vsaka zahteva vsebuje različico v `server/discover`, `tools/list`, `tools/call`se ujema z `_meta`. `structuredContent` , in `outputSchema`uspešno prestane preverjanje. `RequireModern` Odjemalec, ki podpira obe obdobji | BI MORAL **pred katero koli drugo zahtevo poslati sondo z** stdio `server/discover` 2. Stari strežnik sproži preklop nazaj ([, in](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| na sondi oba vodita do | `-32601`, `-32602`še vedno deluje, `-32000` označi različico kot staro, in `initialize`. `NegotiatedProtocolVersion` sproži izjemo `2025-11-25`, `get_forecast` . Prazen rezultat `ProveRevision` discover sproži izjemo `RequireModern` in ne pošlje nobenega `SilentDowngradeException`Preklopa nazaj `{}` NE SMEMO `JsonException` vezati na eno določeno kodo napake `initialize`. | stdio **3. Odjemalec z določeno različico zavrne prehod na starejšo različico** Ko je ([nastavljen, odjemalec po sondi in pred](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| sproži izjemo z besedilom | »ne podpira zahtevane različice protokola '2026-07-28'« `ProtocolVersion = "2026-07-28"`. Promet vsebuje samo `McpException` (, dokaz pa ostane nedokazan.) Odjemalec, ki podpira samo sodobno različico, `initialize`BI MORAL `server/discover`najprej poslati sondo, da odpove na predvidljiv način in »uporabniku prikaže uporabno sporočilo o napaki« | različic **4. Tihe in nedelujoče povezave so časovno omejene** Strežnik, ki prezre sondo, po 0,5-sekundnem ([časovnem limitu prejme](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| , nato | , in konča na 2025-11-25. Če je določena različica, isti strežnik odpove z `notifications/cancelled` . Nedelujoč strežnik — tih ali tak, ki pošilja neveljavne podatke — odpove `DiscoverProbeTimeout`v 6 sekundah, njegova sled pa ostane nedokazana. `initialize`Stari strežniki odgovarjajo z »napakami, določenimi z implementacijo, `McpException`običajno `TimeoutException` ali pa | sploh ne odgovorijo« (stdio `-32601` . Časovna omejitev 6 sekund je `-32602`) praksa ([5. Preverjanje pristnosti ne izbere obdobja](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))Prek HTTP sonda s statusom 401 ali 403 sproži *, pošlje pa se samo*. |
| . Prazen odgovor 400 sproži preklop nazaj na 2025-11-25, odjemalec z določeno različico pa ga zavrne. Prek stdio SDK na | sondo odgovori tako, da pošlje `HttpRequestException`prepreči, da bi ta `server/discover` prišel do prometa, hkrati pa še vedno omogoči preklop nazaj pri `-32010` strežniku. `initialize`. `LabPolicy.ConnectAsync` Dvoobdobni odjemalec `initialize` LAHKO `-32601` najprej poskusi sodobno zahtevo in ob | tej **BI MORAL** pregledati telo `400 Bad Request` Streamable HTTP **. Statusni kodi 401 in 403 izvirata iz** preverjanja pristnosti ([, ne iz različice. Zavrnitev preklopa nazaj po](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))je [praksa](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)namerni odmik laboratorija od dobesednega besedila specifikacije. `-32010` 6. »Ni podprto« ni isto kot »ni uspelo« *Pri starem strežniku je*: nepodprto, ker je |
| , zato se ne pošlje noben | . Je nepodprto, ker `resources` ga ne vsebuje, zato se ne pošlje noben `ServerCapabilities.Resources` . Klic `null`brez žetona odpove z `resources/list` , odjemalec pa ostane na 2026-07-28 brez `get_alerts` 7. Negativni primer izhodne sheme `tools/list` Ko je `tools/call` nastavljen, oba strežnika vrneta `get_forecast` in noben `-32010`v obeh obdobjih vrne ta rezultat brez napake. `initialize`. | *ga preveri glede na.* in sporoči |
| Strežniki | MORAJO `--bad-output`vrniti strukturirane rezultate, ki ustrezajo izhodni shemi, odjemalci pa `"temperature_c": "warm"` BI MORALI `conditions`. `CallToolAsync` jih preveriti `TryToolAsync` orodij `outputSchema` Vsako preverjanje odpove iz pravega razloga. Ko sta bila onemogočena preverjanje dovoljenj v `failed`. | in preverjanje sheme, sta preverjanji 5 in 7 **odpovedali, izvajanje pa se je končalo z izhodno kodo 1:** Kaj počne SDK 2.4.1 **To vedenje izhaja iz zgornjih zagonov in iz** v različici v2.4.1 ([Samopreizkus potrdi vsako od teh lastnosti, zato sprememba SDK-ja, ki jih spremeni, povzroči neuspeh](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

zagona.
`RefusePermissionDowngrade` Ob vsaki napaki JSON-RPC na sondi se izvede preklop nazaj
razen pri

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## in

L380-L392
[`McpClientImpl.cs` To vključuje](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
. SDK napake dovoljenj ne obravnava posebej,
zato laboratorij ovije

- **HTTP 400 in 404 sprožita preklop nazaj. Druge statusne kode ga ne,** sprožijo `-32020`, `-32021`,
  L393-L408 `-32022`
  ([Napaka 401 ali 403 se prikaže kot](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  , zato SDK prek HTTP `-32010`že zdaj zavrne, da bi napako dovoljenj obravnaval kot izbiro obdobja.
  Časovna omejitev sonde sproži preklop nazaj `ConnectAsync`.
- **L409-L414**
  ([Odjemalec za sondo pošlje tudi](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  . `HttpRequestException`Odjemalec z določeno različico še vedno pošlje sondo
  in nato sproži izjemo
- **pred**
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Sporočilo pravi, da strežnik »očitno zahteva rokovanje initialize«, `notifications/cancelled` tudi kadar je bila sonda zavrnjena z
- **. V sledi poiščite,** dejanski vzrok. `McpException` Prazen rezultat discover ni znak za preklop nazaj
  `initialize`
  ([sproži izjemo](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  , ker manjkajo obvezni
  člani. Tabela stdio v `-32010`lekciji obravnava »rezultat, ki ni
  « kot
- **staro različico, Pythonov laboratorij pa izvede preklop nazaj. Odjemalec C.** `{}` namesto tega jasno odpove.
  `JsonException` MORA `DiscoverResult` vsebovati
  ki je skladen z izhodno shemo, odjemalci pa `DiscoverResult`BI MORALI
  jih preveriti# orodij
- **Odjemalec ne preverja `structuredContent`.** `CallToolAsync`
  vrne vsebino, ki pokvari `outputSchema` brez napake. Preverite jo
  sami, kot to počne `TryToolAsync` .
- **Bralnik stdio zavrže vrstice, ki niso JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Vrstnik, ki pošilja nesmiselne podatke, je videti enako kot tihi vrstnik, snemalnik pa
  teh vrstic ne vidi, ker deluje nad razčlenjevalnikom.

`SchemaCheck` v `LabPolicy.cs` pokriva samo ključne besede, ki jih uporabljajo sheme laboratorija:
`type`, `enum`, `required`, `properties`, `items`, in shemo `false` . V
produkcijskem okolju uporabite poln validator JSON Schema 2020-12.

## NEPREVERJENO

Ti primeri niso preizkušeni, zato ta README o njih ne trdi ničesar razen
tega, kar navaja izvorna koda SDK-ja:

- **`-32022` z vzajemno podprto različico ali brez skupne različice.** Zamrznjeni
  vrstniki podpirajo samo eno sodobno različico, zato ne morejo sprožiti poti za ponovni
  poskus SDK-ja
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` in `-32021` pri sondi.** Noben zamrznjeni vrstnik jih ne pošlje. Izvorna koda
  v obeh primerih znova sproži izjemo brez nadomestne možnosti
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, preusmeritve in časovne omejitve HTTP.** `http_peer.py` samo
  odgovarja s statusi 400, 401 in 403.
- **Linux in macOS.** Samopreizkus je bil uspešen samo v sistemu Windows. CI ga izvaja v sistemu
  `ubuntu-24.04`, kar pri tem projektu še ni bilo opaženo.
- **Hladni zagoni.** Vrstniki, ki odgovorijo, imajo 10-sekundni
  `DiscoverProbeTimeout`, kot nakazuje [C# kartica](../../cards/csharp.md) namiguje.
  Samopreizkus še ni bil izmerjen na obremenjenem gradbenem agentu.
- **OAuth in `subscriptions/listen`.** Laboratorij ne obravnava ne enega ne drugega.

Vrnite se na [pregled lekcije](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->