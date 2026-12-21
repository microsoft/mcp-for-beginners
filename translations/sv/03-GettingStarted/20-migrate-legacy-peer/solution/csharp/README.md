# Migrera en November-peer med C# SDK

> Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kör samma frysta gamla och nya MCP-peers som
[Python-lösningen](../python/README.md) med det officiella C# SDK:t,
`ModelContextProtocol` 2.4.1, och bevisa från trafiken vilken revision som kördes. Läs
lektionens [översikt](../../README.md) och [C# kortet](../../cards/csharp.md)
först.

Självtestet besvarar samma frågor för C# som Python-testerna besvarar
för Python:

- Når klienten 2026-07-28 utan någon `initialize` handshake?
- Faller den tillbaka till 2025-11-25 endast när du tillåter det?
- Misslyckas en tyst nedgradering tydligt?
- Hålls ”unsupported” och ”failed” åtskilda?

## Förkunskaper

- **..NET SDK 10.0.404.** Projektet riktar sig mot `net10.0`.
- **Python 3.10 eller senare** på din `PATH` med `python`. CI använder 3.13.17. Peers använder endast Pythons standardbibliotek, så det finns inget att installera
  med pip. Om du vill använda en annan interpreter anger du
  miljövariabeln, `PYTHON` till exempel
  Det enda NuGet-paketet är `$env:PYTHON = "py"`.

2.4.1. Efter `ModelContextProtocol` självtestet behöver du inget nätverk: varje peer körs på din dator och HTTP- `dotnet restore`,
peeren lyssnar på
Vad finns i den här mappen `127.0.0.1`.

## Fil

| Roll | Konsolapp. Behandlar varningar som fel. |
| --- | --- |
| `MigrationLab.csproj` | Startpunkt. Kör självtestet. |
| `Program.cs` | skriver också en JSON Lines-spårning för varje scenario. `--trace-dir <folder>` De sju kontrollerna. Skriver ut |
| `SelfTest.cs` | eller `PASS` för varje kontroll och avslutas med kod 1 om någon kontroll misslyckas. `FAIL` Labbets regler ovanpå SDK:t: |
| `LabPolicy.cs` | , spårningsskyddet, `ProveRevision`och en liten `RequireModern` kontroll. `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`Inspelarna och peer-startarna. `outputSchema` Peerarna kopieras inte. Självtestet startar de frysta peerarna i |
| `Wire.cs` | med |

, så varje språk kommunicerar med
[`../python`](../python/README.md) samma byteföljd: `python`Peer
Används som

| Den moderna peeren: en strikt server för 2026-07-28. Med | fungerar det. Utan den misslyckas anropet med |
| --- | --- |
| `auth_error_peer.py` | avvisar även undersökningen. `WEATHER_TOKEN=let-me-in`, `get_forecast` En fryst server för 2025-11-25. `-32010`. `--guard-discover` avgör hur den svarar |
| `legacy_peer.py` | En död peer som aldrig svarar `--discover-error` eller skriver icke-JSON `server/discover`. |
| `broken_peer.py` | En fryst Streamable HTTP-server för 2025-11-25 som svarar (`--mode silent`) med 400, 401 eller 403. (`--mode garbage`). |
| `http_peer.py` | Kör `server/discover` Från kodarkivets rot: |

## Förväntad utdata. Den första raden visar den fullständiga sökvägen på din dator, och

tiderna varierar:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Körningen tar ungefär 10 sekunder, mestadels för att starta Python-processer. Varje väntetid
är begränsad: tysta peers får en probe-timeout på 0,5 sekunder, döda peers misslyckas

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

inom 6 sekunder och varje scenario har en tidsgräns på 30 sekunder.
Om du vill behålla spårningarna av trafiken anger du en mapp:
Varje fil innehåller ett JSON-objekt per meddelande, med

eller

```powershell
dotnet run --no-build -- --trace-dir traces
```

, HTTP-statusen för HTTP-scenarier, `seq`, `dir`
(`client->server` och JSON-RPC `server->client`). C-
spårningarna checkas inte in, eftersom varje körning `message`kontrollerar samma fakta. Ta bort mappen när du är klar.# Så registreras trafiken
SDK:t loggar inte trafiken åt dig, så labbet registrerar den nedanför klienten:

## stdio

omsluter

- **. Den.** `RecordingClientTransport` registrerar varje `StdioClientTransport`som klienten skickar och varje meddelande som SDK:t
  läser tillbaka. `JsonRpcMessage` HTTP
  , en
- **på.** `RecordingHandler`som `DelegatingHandler` använder registrerar varje begärandekropp och svarens `HttpClient` status och kropp.
  `HttpClientTransport` avgör sedan vilken era det gäller enbart utifrån dessa meddelanden. En lyckad
  bevisar att det är den äldre versionen. En lyckad

`ProveRevision` , följd endast av
`initialize` begäranden som innehåller `server/discover`i
bevisar att det är den moderna versionen. Allt annat är obevisat. `io.modelcontextprotocol/protocolVersion` Den moderna spårningen, förkortad. Ingen `_meta`,
skickas, och varje begäran

innehåller versionen: `initialize` Spårningen av återgången mot
Vad varje kontroll bevisar

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Regler i `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## fetstil

citerar specifikationen. Rader märkta **praxis** är labbets tekniska val, inte krav i specifikationen. *Kontroll* Vad den bevisar
Regel

| 1. Modern peer, ingen | Med | kvar, förhandlar klienten om 2026-07-28 med |
| --- | --- | --- |
| . Trafiken är exakt `initialize` | . Varje begäran innehåller versionen i `ProtocolVersion` stämmer med `null`, och `auth_error_peer.py`godkänns. `server/discover`, `tools/list`, `tools/call`En klient som stöder båda erorna `_meta`. `structuredContent` BÖR `outputSchema`skicka en probe med `RequireModern` före alla andra begäranden | stdio **2. Gammal peer ger återgång** , och `server/discover` på proben leder båda till att ([fortfarande fungerar,](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| anger att det är den äldre versionen och | `-32601`, `-32602`kastar `-32000` . Ett tomt `initialize`. `NegotiatedProtocolVersion` discover-resultat kastar `2025-11-25`, `get_forecast` och skickar ingen `ProveRevision` Återgången `RequireModern` FÅR INTE `SilentDowngradeException`baseras på en enda specifik felkod `{}` stdio `JsonException` 3. Låst klient vägrar nedgraderingen `initialize`. | Med **kastar klienten** ”stöder inte den begärda protokollversionen '2026-07-28'” ([efter proben och före](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| . Trafiken innehåller endast | , och beviset är obekräftat. `ProtocolVersion = "2026-07-28"`En klient som endast stöder den moderna versionen `McpException` (BÖR) skicka en probe först så att den misslyckas deterministiskt och ”visar användaren ett konkret fel att agera på” `initialize`versionshantering `server/discover`4. Tysta och döda peers har tidsgränser | En peer som ignorerar proben får **efter proben på 0,5 sekunder** , sedan ([och avslutas på 2025-11-25. När klienten är låst misslyckas samma peer med](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| . En död peer, som är tyst eller skriver skräp, misslyckas | inom 6 sekunder och dess spårning förblir obekräftad. `notifications/cancelled` Äldre servrar svarar med ”implementationsdefinierade fel `DiscoverProbeTimeout`vanligen `initialize`eller `McpException`eller inte alls” `TimeoutException` stdio | . Gränsen på 6 sekunder är (praxis `-32601` 5. Autentisering väljer aldrig en era `-32602`) Via HTTP kastas ([vid 401 och 403 på proben, och endast](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))skickas. Ett tomt 400-svar ger återgång till 2025-11-25, och en låst klient vägrar det. Via stdio svarar SDK:t på en *probe genom att skicka*. |
| blockerar det innan det | når trafiken, men låter ändå en `HttpRequestException`peer göra återgång. `server/discover` En klient som stöder båda erorna `-32010` KAN `initialize`. `LabPolicy.ConnectAsync` försöka med en modern begäran först och, vid `initialize` bör den `-32601` BÖR | granska kroppen **Streamable HTTP** . 401 och 403 kommer från `400 Bad Request` auktorisering **, inte versionshantering. Att vägra återgång efter** är ([praxis](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))labbets medvetna avsteg från specifikationens ordalydelse. [6. Ej stödd är inte samma sak som misslyckad](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)Mot den gamla peeren är `-32010` ej stödd eftersom *är*: , och ingen |
| skickas. | är ej stödd eftersom `resources` inte innehåller den, och ingen `ServerCapabilities.Resources` skickas. Ett `null`anrop utan token misslyckas med `resources/list` , och klienten stannar på 2026-07-28 utan någon `get_alerts` Praxis `tools/list` Ej stödd betyder att välja en annan väg. Misslyckad betyder att undersöka saken. `tools/call` 7. Negativt testfall för utdataschemat `get_forecast` Med `-32010`returnerar båda peerarna `initialize`. | *och ingen.* returnerar resultatet utan fel i båda erorna. |
| kontrollerar det mot | och rapporterar `--bad-output`Servrar `"temperature_c": "warm"` MÅSTE `conditions`. `CallToolAsync` returnera strukturerade resultat som följer utdataschemat, och klienter `TryToolAsync` BÖR `outputSchema` validera dem `failed`. | tools **Varje kontroll misslyckas av rätt anledning. När behörighetskontrollen i** och schemakontrollen inaktiverades misslyckades kontrollerna 5 och 7 **och körningen avslutades med kod 1:** Vad SDK 2.4.1 gör ([Det här beteendet framgår av körningarna ovan och av](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

i v2.4.1
`RefusePermissionDowngrade` Självtestet kontrollerar varje punkt, så om en ändring i SDK:t påverkar beteendet misslyckas
körningen.

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Alla JSON-RPC-fel på proben leder till återgång

utom
[`McpClientImpl.cs` och](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
L380-L392
Det inkluderar

- **. SDK:t behandlar inte ett behörighetsfel som specialfall,,** vilket är anledningen till att labbet omsluter `-32020`, `-32021`,
  HTTP 400 och 404 leder till återgång. Andra statuskoder gör det inte `-32022`
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Ett 401- eller 403-fel visas som `-32010`, så via HTTP vägrar SDK:t
  redan att tolka ett behörighetsfel som en era. `ConnectAsync`.
- **En probe-timeout leder till återgång**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  Klienten skickar också `HttpRequestException`för proben.
  En låst klient skickar ändå en probe
- **och kastar sedan**
  ([före](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  L437-L449 `notifications/cancelled` Meddelandet säger att servern ”verkar kräva initialize-handshaken”,
- **även när proben avvisades med,** . Läs spårningen för att hitta den `McpException` verkliga orsaken.
  `initialize`
  ([Ett tomt discover-resultat är inte en signal om återgång](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  kastar
  eftersom obligatoriska `-32010`medlemmar saknas. I
  lektionens stdio-tabell behandlas ”ett resultat som inte är en
- **” som.** `{}` äldre version, och Python-labbet gör återgång. C-
  `JsonException` klienten misslyckas tydligt i stället. `DiscoverResult` Det moderna spåret
  visar `DiscoverResult`testresultatet
  för varje körning.# klart.
- **Klienten validerar inte `structuredContent`.** `CallToolAsync`
  returnerar innehåll som bryter mot `outputSchema` utan ett fel. Validera det
  själv, eftersom `TryToolAsync` gör.
- **stdio-läsaren slänger rader som inte är JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  En motpart som skriver skräp ser likadan ut som en tyst motpart, och inspelaren
  kan inte se de raderna eftersom den sitter ovanför parsern.

`SchemaCheck` i `LabPolicy.cs` täcker bara nyckelorden som labbets scheman använder:
`type`, `enum`, `required`, `properties`, `items`, och `false` schemat.
I produktion bör du använda en fullständig JSON Schema 2020-12-validator.

## OBEKRÄFTAT

De här fallen testas inte, så den här README-filen gör inga påståenden om dem utöver
vad SDK-källkoden säger:

- **`-32022` med en gemensam version eller utan någon gemensam version.** De frysta
  motparterna stöder bara en modern version, så de kan inte utlösa SDK:ns
  försöksväg
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` och `-32021` på proben.** Ingen fryst motpart skickar dem. Källkoden
  kastar om båda felen utan reservlösning
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, omdirigeringar och HTTP-timeouter.** `http_peer.py` besvarar endast
  med 400, 401 och 403.
- **Linux och macOS.** Självtestet klarades bara på Windows. CI kör det på
  `ubuntu-24.04`, något som ännu inte har observerats för det här projektet.
- **Kallstarter.** De svarande motparterna får en 10-sekunders
  `DiscoverProbeTimeout`, vilket [C# #-kortet](../../cards/csharp.md) föreslår.
  Självtestet har inte mätts på en belastad byggagent.
- **OAuth och `subscriptions/listen`.** Labbet täcker ingetdera.

Gå tillbaka till [lektionsöversikten](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->