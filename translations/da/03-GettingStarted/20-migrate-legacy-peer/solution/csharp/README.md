# Migrér en November-peer med C# SDK

> Denne lektion tager udgangspunkt i [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kør de samme fastfrosne gamle og nye MCP-peers som i
[Python-løsningen](../python/README.md) med den officielle C# SDK,
`ModelContextProtocol` 2.4.1, og bevis ud fra wire-trafikken, hvilken revision der blev kørt. Læs
først [lektionens oversigt](../../README.md) og [C# kortet](../../cards/csharp.md)
.

Selvtesten besvarer de samme spørgsmål for C# som Python-testene besvarer
for Python:

- Når klienten frem til 2026-07-28 uden et `initialize` håndtryk?
- Falder den kun tilbage til 2025-11-25, når du tillader det?
- Slår en tavs nedgradering fejl på en tydelig måde?
- Holdes "ikke understøttet" og "mislykket" adskilt?

## Forudsætninger

- **..NET SDK 10.0.404.** Projektet er målrettet `net10.0`.
- **Python 3.10 eller nyere** på din `PATH` som `python`. CI bruger 3.13.17. Peers bruger kun Pythons standardbibliotek, så der er ikke noget at installere
  med pip. Hvis du vil bruge en anden fortolker, skal du angive
  miljøvariablen, `PYTHON` for eksempel
  Den eneste NuGet-pakke er `$env:PYTHON = "py"`.

2.4.1. Efter `ModelContextProtocol` kørslen kræver selvtesten ingen netværksforbindelse: hver peer kører på din maskine, og HTTP `dotnet restore`,
peeren lytter på
Indholdet af denne mappe `127.0.0.1`.

## Fil

| Rolle | Konsolapp. Behandler advarsler som fejl. |
| --- | --- |
| `MigrationLab.csproj` | Indgangspunkt. Kører selvtesten. |
| `Program.cs` | skriver også ét JSON Lines-spor for hvert scenarie. `--trace-dir <folder>` De syv kontroller. Udskriver |
| `SelfTest.cs` | eller `PASS` for hver enkelt og afsluttes med kode 1, hvis en kontrol fejler. `FAIL` Laboratoriets regler oven på SDK'et: |
| `LabPolicy.cs` | , sporingsvagten, `ProveRevision`og en lille `RequireModern` kontrollør. `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`Optagerne og peer-starterne. `outputSchema` Peerne kopieres ikke. Selvtesten starter de fastfrosne peers i |
| `Wire.cs` | med |

, så alle sprog taler med
[`../python`](../python/README.md) de samme bytes: `python`Peer
Bruges som

| Den moderne peer: en streng 2026-07-28-server. Med | virker det. Uden den fejler kaldet med |
| --- | --- |
| `auth_error_peer.py` | afviser også proben. `WEATHER_TOKEN=let-me-in`, `get_forecast` En fastfrosset 2025-11-25-server. `-32010`. `--guard-discover` vælger, hvordan den svarer |
| `legacy_peer.py` | En død peer, der aldrig svarer `--discover-error` eller skriver ikke-JSON `server/discover`. |
| `broken_peer.py` | En fastfrosset 2025-11-25 Streamable HTTP-server, der svarer (`--mode silent`) med 400, 401 eller 403. (`--mode garbage`). |
| `http_peer.py` | Kør `server/discover` Fra rodmappen i repositoryet: |

## Forventet output. Den første linje viser den fulde sti på din maskine, og

tiderne varierer:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Kørslen tager cirka 10 sekunder, hovedsageligt på grund af opstart af Python-processer. Alle ventetider
har en grænse: tavse peers får en probetimeout på 0,5 sekunder, døde peers fejler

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

inden for 6 sekunder, og hvert scenarie har en frist på 30 sekunder.
Du kan gemme wire-sporene ved at angive en mappe:
Hver fil indeholder ét JSON-objekt pr. meddelelse, med

eller

```powershell
dotnet run --no-build -- --trace-dir traces
```

, HTTP-statussen for HTTP-scenarier, `seq`, `dir`
(`client->server` og JSON-RPC `server->client`). C
sporene indgår ikke i repositoryet, fordi hver kørsel `message`kontrollerer de samme forhold. Slet mappen, når du er færdig.# Sådan registreres wire-trafikken
SDK'et logger ikke wire-trafikken for dig, så laboratoriet registrerer den under klienten:

## stdio

indpakker

- **. Den.** `RecordingClientTransport` registrerer hver `StdioClientTransport`meddelelse, klienten sender, og hver meddelelse, som SDK'et
  læser tilbage. `JsonRpcMessage` HTTP
  , en
- **på den.** `RecordingHandler`bruger, registrerer hver anmodnings body og svarenes `DelegatingHandler` status og body. `HttpClient` afgør derefter alene ud fra disse meddelelser, hvilken æra der blev brugt. En vellykket
  `HttpClientTransport` beviser, at det er legacy. En vellykket
  , efterfulgt udelukkende af

`ProveRevision` anmodninger, der indeholder
`initialize` i `server/discover`beviser, at det er moderne. Alt andet er ikke bevist.
Det moderne spor, forkortet. Ingen `io.modelcontextprotocol/protocolVersion` sendes, og hver anmodning `_meta`,
indeholder versionen:

Fallback-sporet mod `initialize` Hvad hver kontrol beviser
Regler i

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

fed `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## citerer specifikationen. Rækker markeret

praksis **er laboratoriets** tekniske valg, ikke krav fra specifikationen. *Kontrol* Hvad den beviser
Regel

| 1. Moderne peer uden | Med | udeladt forhandler klienten 2026-07-28 med |
| --- | --- | --- |
| . Wire-trafikken er præcis `initialize` | . Hver anmodning indeholder versionen i `ProtocolVersion` matcher `null`, og `auth_error_peer.py`består. `server/discover`, `tools/list`, `tools/call`En klient, der understøtter begge æraer `_meta`. `structuredContent` BØR `outputSchema`sende en probe med `RequireModern` før enhver anden anmodning | stdio **2. Gammel peer udløser fallback** , og `server/discover` på proben fører hver især til ([virker stadig,](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| angiver legacy og | `-32601`, `-32602`kaster `-32000` . Et tomt `initialize`. `NegotiatedProtocolVersion` discover-resultat kaster `2025-11-25`, `get_forecast` og sender ingen `ProveRevision` Fallbacken `RequireModern` MÅ IKKE `SilentDowngradeException`være knyttet til én bestemt fejlkode `{}` stdio `JsonException` 3. Fastlåst klient afviser nedgraderingen `initialize`. | Med **kaster klienten** "understøtter ikke den ønskede protokolversion '2026-07-28'" ([efter proben og før](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| . Wire-trafikken indeholder kun | , og beviset er ikke fastslået. `ProtocolVersion = "2026-07-28"`En klient, der kun understøtter moderne protokol `McpException` (BØR) sende en probe først, så den fejler deterministisk og "viser brugeren en handlingsanvisende fejl" `initialize`versionering `server/discover`4. Tavse og døde peers har tidsgrænser | En peer, der ignorerer proben, får **efter den 0,5 sekunder lange** , derefter ([, og ender på 2025-11-25. Når klienten er fastlåst, fejler den samme peer med](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| . En død peer, der er tavs eller skriver skrald, fejler med | inden for 6 sekunder, og dens spor forbliver uden bevis. `notifications/cancelled` Legacy-servere svarer med "implementationsdefinerede fejl `DiscoverProbeTimeout`typisk `initialize`eller `McpException`eller slet ikke" `TimeoutException` stdio | . Grænsen på 6 sekunder er (praksis `-32601` 5. Godkendelse vælger aldrig en æra `-32602`) Over HTTP kaster 401 og 403 på proben ([, og kun](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))sendes. En tom 400 udløser fallback til 2025-11-25, og en fastlåst klient afviser den. Over stdio besvarer SDK'et en *probe ved at sende*. |
| blokerer det, før det | når wire-trafikken, og lader stadig en `HttpRequestException`peer falde tilbage. `server/discover` En klient, der understøtter begge æraer `-32010` MÅ `initialize`. `LabPolicy.ConnectAsync` først prøve en moderne anmodning og ved `initialize` den `-32601` BØR | undersøge body'en **Streamable HTTP** . 401 og 403 skyldes `400 Bad Request` godkendelse **, ikke versionering. At nægte fallback efter** er ([praksis](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))en bevidst afvigelse fra specifikationens ordlyd i laboratoriet. [6. Ikke understøttet er ikke det samme som mislykket](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)Mod den gamle peer er `-32010` ikke understøttet, fordi *er*: , og ingen |
| sendes. | er ikke understøttet, fordi `resources` ikke indeholder den, og ingen `ServerCapabilities.Resources` sendes. Et `null`kald uden tokenet fejler med `resources/list` , og klienten forbliver på 2026-07-28 uden `get_alerts` Praksis `tools/list` Ikke understøttet betyder, at man skal vælge en anden vej. Mislykket betyder, at man skal undersøge sagen. `tools/call` 7. Negativ test af outputskemaet `get_forecast` Med `-32010`returnerer begge peers `initialize`. | *og ingen.* returnerer dette resultat uden fejl i begge æraer. |
| kontrollerer det mod | og rapporterer `--bad-output`Servere `"temperature_c": "warm"` SKAL `conditions`. `CallToolAsync` returnere strukturerede resultater, der overholder outputskemaet, og klienter `TryToolAsync` BØR `outputSchema` validere dem `failed`. | tools **Hver kontrol fejler af den rette årsag. Da tilladelseskontrollen i** og skemakontrollen blev deaktiveret, **fejlede kontrol 5 og 7, og kørslen afsluttedes med kode 1:** Hvad SDK 2.4.1 gør ([Disse adfærdsmønstre stammer fra kørslerne ovenfor og fra](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

i v2.4.1
`RefusePermissionDowngrade` Selvtesten kontrollerer hver enkelt, så en SDK-ændring, der ændrer dem, får
kørslen til at fejle.

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Enhver JSON-RPC-fejl på proben udløser fallback

undtagen
[`McpClientImpl.cs` og](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
L380-L392
Det omfatter

- **. SDK'et behandler ikke en tilladelsesfejl særligt,,** og derfor indpakker laboratoriet `-32020`, `-32021`,
  HTTP 400 og 404 udløser fallback. Andre statuskoder gør ikke `-32022`
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  En 401 eller 403 vises som `-32010`, så SDK'et over HTTP
  afviser allerede at fortolke en tilladelsesfejl som en æra. `ConnectAsync`.
- **En probetimeout udløser fallback**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  Klienten sender også `HttpRequestException`for proben.
  En fastlåst klient sender stadig en probe
- **og kaster derefter**
  ([før](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  L437-L449 `notifications/cancelled` Meddelelsen siger, at serveren "ser ud til at kræve initialize-håndtrykket",
- **selv når proben blev afvist med,** . Læs sporet for at finde den `McpException` egentlige årsag.
  `initialize`
  ([Et tomt discover-resultat er ikke et signal om fallback](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  kaster
  fordi de påkrævede `-32010`medlemmer mangler. Læringens
  stdio-tabel behandler "et resultat, der ikke er et
- **" som.** `{}` legacy, og Python-laboratoriet falder tilbage. C
  `JsonException` klienten fejler derimod tydeligt. `DiscoverResult` ?
  ? `DiscoverResult`?
  ?# ?
- **Klienten validerer ikke `structuredContent`.** `CallToolAsync`
  returnerer indhold, der bryder `outputSchema` uden at give en fejl. Validér det
  selv, sådan som `TryToolAsync` gør.
- **stdio-læseren ignorerer linjer, der ikke er JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  En modpart, der skriver vrøvl, ser ud på samme måde som en, der er tavs, og optageren
  kan ikke se de linjer, fordi den sidder over parseren.

`SchemaCheck` i `LabPolicy.cs` dækker kun de nøgleord, som laboratoriets skemaer bruger:
`type`, `enum`, `required`, `properties`, `items`, og det `false` skema.
I produktion skal du bruge en fuld JSON Schema 2020-12-validator.

## IKKE VERIFICERET

Disse tilfælde afprøves ikke, så denne README fremsætter ingen påstande om dem ud over
det, SDK'ets kildekode siger:

- **`-32022` med en fælles version eller uden en fælles version.** De fastfrosne
  modparter understøtter kun én moderne version, så de kan ikke udløse SDK'ets
  genforsøgsforløb
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` og `-32021` på proben.** Ingen fastfrosset modpart sender dem. Kildekoden
  kaster begge videre uden et fallback
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, omdirigeringer og HTTP-timeouts.** `http_peer.py` kun
  besvarer 400, 401 og 403.
- **Linux og macOS.** Selvtesten bestod kun på Windows. CI kører den på
  `ubuntu-24.04`, hvilket endnu ikke er observeret for dette projekt.
- **Kolde starter.** De svarende modparter får en grænse på 10 sekunder
  `DiscoverProbeTimeout`som [C# kortet](../../cards/csharp.md) foreslår.
  Selvtesten er ikke blevet målt på en belastet build-agent.
- **OAuth og `subscriptions/listen`.** Laboratoriet dækker ingen af delene.

Gå tilbage til [lektionsoversigten](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->