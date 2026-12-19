# Een peer uit november migreren met de C# SDK

> Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik dezelfde vastgezette oude en nieuwe MCP-peers als de
[Python-oplossing](../python/README.md) met de officiële C# SDK,
`ModelContextProtocol` 2.4.1, en bewijs aan de hand van het netwerkverkeer welke revisie is uitgevoerd. Lees eerst
het [lesoverzicht](../../README.md) en de [C# kaart](../../cards/csharp.md)
.

De zelftest beantwoordt voor C dezelfde vragen# als de Python-tests
voor Python:

- Bereikt de client 2026-07-28 zonder `initialize` handshake?
- Valt hij alleen terug op 2025-11-25 als je dat toestaat?
- Faalt een stille downgrade met een duidelijke fout?
- Worden 'niet ondersteund' en 'mislukt' uit elkaar gehouden?

## Vereisten

- **.NET SDK 10.0.404.** Het project is gericht op `net10.0`.
- **Python 3.10 of later** op je `PATH` als `python`. CI gebruikt 3.13.17. De peers gebruiken alleen de standaardbibliotheek van Python, dus je hoeft niets te installeren
  met pip. Stel de
  omgevingsvariabele in om een andere interpreter te gebruiken, `PYTHON` bijvoorbeeld
  . `$env:PYTHON = "py"`.

Het enige NuGet-pakket is `ModelContextProtocol` 2.4.1. Daarna `dotnet restore`,
heeft de zelftest geen netwerk nodig: elke peer draait op je machine en de HTTP
peer luistert op `127.0.0.1`.

## Wat staat er in deze map

| Bestand | Rol |
| --- | --- |
| `MigrationLab.csproj` | Console-app. Behandelt waarschuwingen als fouten. |
| `Program.cs` | Startpunt. Voert de zelftest uit. `--trace-dir <folder>` schrijft ook één JSON Lines-trace per scenario weg. |
| `SelfTest.cs` | De zeven controles. Drukt `PASS` of `FAIL` af voor elk ervan en eindigt met code 1 als een controle mislukt. |
| `LabPolicy.cs` | De regels van het lab boven op de SDK: `ProveRevision`, de `RequireModern` tracebewaker, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`en een kleine `outputSchema` controleur. |
| `Wire.cs` | De recorders en de peerstarters. |

De peers worden niet gekopieerd. De zelftest start de vastgezette peers in
[`../python`](../python/README.md) met `python`, zodat elke taal met
dezelfde bytes communiceert:

| Peer | Gebruikt als |
| --- | --- |
| `auth_error_peer.py` | De moderne peer: een strikte server voor 2026-07-28. Met `WEATHER_TOKEN=let-me-in`, `get_forecast` werkt het. Zonder dat mislukt de aanroep met `-32010`. `--guard-discover` weigert de probe ook. |
| `legacy_peer.py` | Een vastgezette server voor 2025-11-25. `--discover-error` bepaalt hoe deze antwoordt `server/discover`. |
| `broken_peer.py` | Een onbereikbare peer die nooit antwoordt (`--mode silent`) of niet-JSON schrijft (`--mode garbage`). |
| `http_peer.py` | Een vastgezette Streamable HTTP-server voor 2025-11-25 die antwoordt `server/discover` met 400, 401 of 403. |

## Uitvoeren

Vanaf de hoofdmap van de repository:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Verwachte uitvoer. De eerste regel toont het volledige pad op je machine en de
tijden variëren:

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

De uitvoering duurt ongeveer 10 seconden, vooral door het starten van Python-processen. Elke wachttijd
is begrensd: probes naar stille peers hebben een time-out van 0,5 seconde, onbereikbare peers mislukken
binnen 6 seconden en elk scenario heeft een deadline van 30 seconden.

Geef een map op om de netwerktraces te bewaren:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Elk bestand bevat één JSON-object per bericht, met `seq`, `dir`
(`client->server` of `server->client`), de HTTP-status voor HTTP-scenario's,
en de JSON-RPC `message`. De C# traces worden niet vastgelegd in de repository, omdat elke uitvoering
dezelfde feiten controleert. Verwijder de map wanneer je klaar bent.

## Hoe het netwerkverkeer wordt vastgelegd

De SDK registreert het netwerkverkeer niet voor je, dus legt het lab dit onder de client vast:

- **stdio.** `RecordingClientTransport` wikkelt `StdioClientTransport`in. Het
  registreert elk `JsonRpcMessage` bericht dat de client verzendt en elk bericht dat de SDK
  terugleest.
- **HTTP.** `RecordingHandler`, een `DelegatingHandler` op de `HttpClient` die het
  `HttpClientTransport` gebruikt, registreert elke aanvraagbody en de antwoord
  status en -body.

`ProveRevision` bepaalt vervolgens alleen op basis van die berichten uit welk tijdperk het komt. Een geslaagde
`initialize` bewijst dat het legacy is. Een geslaagde `server/discover`, gevolgd door uitsluitend
aanvragen met `io.modelcontextprotocol/protocolVersion` erin `_meta`,
bewijst dat het modern is. Al het andere is niet bewezen.

De moderne trace, ingekort. Er wordt geen `initialize` verzonden en elke aanvraag
bevat de versie:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

De fallbacktrace tegen `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Wat elke controle bewijst

Regels in **vet** citeren de specificatie. Rijen met de aanduiding *praktijk* zijn keuzes van
de technische aanpak van dit lab, geen vereisten uit de specificatie.

| Controle | Wat dit bewijst | Regel |
| --- | --- | --- |
| 1. Moderne peer, geen `initialize` | Met `ProtocolVersion` ingeschakeld `null`onderhandelt de client 2026-07-28 met `auth_error_peer.py`. Op de draad staat precies `server/discover`, `tools/list`, `tools/call`. Elke aanvraag bevat de versie in `_meta`. `structuredContent` komt overeen met de `outputSchema`, en `RequireModern` slaagt. | Een client die beide tijdperken ondersteunt **MOET** proberen met `server/discover` vóór elke andere aanvraag ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Oude peer valt terug | `-32601`, `-32602`, en `-32000` op de probe leiden elk tot `initialize`. `NegotiatedProtocolVersion` is `2025-11-25`, `get_forecast` werkt nog steeds, `ProveRevision` geeft aan dat het legacy is en `RequireModern` werpt `SilentDowngradeException`Een leeg `{}` discover-resultaat leidt tot een fout `JsonException` en verzendt geen `initialize`. | De fallback **MAG NIET** afhangen van één specifieke foutcode ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. Een vastgezette client weigert de downgrade | Met `ProtocolVersion = "2026-07-28"`ingeschakeld werpt de client `McpException` ("ondersteunt de aangevraagde protocolversie '2026-07-28' niet") na de probe en vóór `initialize`. Op de draad staat alleen `server/discover`, en het bewijs is niet overtuigend. | Een client die alleen de moderne versie ondersteunt **MOET** eerst een probe uitvoeren, zodat deze deterministisch faalt en "een bruikbare fout aan de gebruiker toont" ([versiebeheer](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. Stille en onbereikbare peers hebben een begrensde duur | Een peer die de probe negeert, krijgt `notifications/cancelled` na de `DiscoverProbeTimeout`time-out van 0,5 seconde, waarna `initialize`en eindigt op 2025-11-25. Bij een vastgezette versie mislukt dezelfde peer met `McpException`. Een onbereikbare peer, die stil blijft of ongeldige gegevens schrijft, mislukt met `TimeoutException` binnen 6 seconden en de trace blijft niet overtuigend. | Legacyservers geven "implementatiegedefinieerde fouten (meestal `-32601` of `-32602`) of helemaal geen antwoord" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). De limiet van 6 seconden is *praktijk*. |
| 5. Authenticatie bepaalt nooit het tijdperk | Via HTTP leiden 401 en 403 op de probe tot een fout, `HttpRequestException`en alleen `server/discover` wordt verzonden. Een lege 400 leidt tot een fallback naar 2025-11-25 en een vastgezette client weigert dit. Via stdio beantwoordt de SDK een `-32010` probe door `initialize`. `LabPolicy.ConnectAsync` te blokkeren voordat deze `initialize` de draad bereikt, en staat nog steeds toe dat een `-32601` peer terugvalt. | Een client die beide tijdperken ondersteunt **MAG** eerst een moderne aanvraag proberen en bij `400 Bad Request` daarna **MOET** de body inspecteren ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). 401 en 403 komen van [autorisatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), niet van versiebeheer. Weigeren om terug te vallen na `-32010` is *praktijk*: de bewuste afwijking van dit lab van de letterlijke tekst van de specificatie. |
| 6. Niet ondersteund is niet hetzelfde als mislukt | Tegen de oude peer is `resources` niet ondersteund omdat `ServerCapabilities.Resources` is, `null`en er wordt geen `resources/list` verzonden. `get_alerts` is niet ondersteund omdat `tools/list` het niet bevat, en er wordt geen `tools/call` verzonden. Een `get_forecast` aanroep zonder de token mislukt met `-32010`, en de client blijft op 2026-07-28 zonder `initialize`. | *Praktijk.* Niet ondersteund betekent: kies een andere route. Mislukt betekent: onderzoek het. |
| 7. Negatief geval voor het uitvoerschema | Met `--bad-output`geven beide peers als antwoord `"temperature_c": "warm"` en geen `conditions`. `CallToolAsync` geeft dat resultaat in beide tijdperken zonder fout terug. `TryToolAsync` controleert het aan de hand van het `outputSchema` en meldt `failed`. | Servers **MOETEN** gestructureerde resultaten teruggeven die aan het uitvoerschema voldoen, en clients **MOETEN** deze valideren ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Elke controle mislukt om de juiste reden. Toen de permissiecontrole in
`RefusePermissionDowngrade` en de schemacontrole waren uitgeschakeld, mislukten controles 5 en 7
en eindigde de uitvoering met code 1:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Wat SDK 2.4.1 doet

Deze gedragingen blijken uit de bovenstaande uitvoeringen en uit
[`McpClientImpl.cs` in v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
De zelftest controleert ze allemaal, dus een SDK-wijziging die ze verandert, laat de
uitvoering mislukken.

- **Elke JSON-RPC-fout op de probe leidt tot een fallback,** behalve `-32020`, `-32021`,
  en `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Daaronder valt ook `-32010`. De SDK behandelt een permissiefout niet als een speciaal geval,
  daarom wikkelt het lab `ConnectAsync`.
- **HTTP 400 en 404 leiden tot een fallback. Andere statussen niet**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  wordt getoond als `HttpRequestException`, dus de SDK weigert via HTTP
  al om een permissiefout als een tijdperk te beschouwen.
- **Een time-out van de probe leidt tot een fallback**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  De client verzendt ook `notifications/cancelled` voor de probe.
- **Een vastgezette client voert nog steeds een probe uit,** en werpt vervolgens `McpException` vóór
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  De melding zegt dat de server "lijkt te vereisen dat de initialize-handshake wordt uitgevoerd",
  zelfs wanneer de probe werd geweigerd met `-32010`. Bekijk de trace om de
  werkelijke oorzaak te vinden.
- **Een leeg discover-resultaat is geen signaal om terug te vallen.** `{}` werpt een fout
  `JsonException` omdat verplichte `DiscoverResult` leden ontbreken. De
  stdio-tabel van de les beschouwt "een resultaat dat geen `DiscoverResult`is" als
  legacy, en het Python-lab valt terug. De C# client faalt daarentegen duidelijk.
- **De client valideert `structuredContent`.** `CallToolAsync`
  retourneert inhoud die het `outputSchema` schendt zonder foutmelding. Valideer die
  zelf, zoals `TryToolAsync` doet.
- **De stdio-lezer laat regels vallen die geen JSON zijn**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Een peer die onzin schrijft, ziet er hetzelfde uit als een stille peer, en de recorder
  kan die regels niet zien omdat deze boven de parser zit.

`SchemaCheck` in `LabPolicy.cs` omvat alleen de trefwoorden die de schema's van het lab gebruiken:
`type`, `enum`, `required`, `properties`, `items`, en het `false` schema.
Gebruik in productie een volledige JSON Schema 2020-12-validator.

## ONGEVERIFIEERD

Deze gevallen worden niet getest, dus deze README doet daarover geen uitspraken, behalve op basis van
wat de SDK-broncode vermeldt:

- **`-32022` met een gemeenschappelijke versie of zonder gemeenschappelijke versie.** De vastgezette
  peers ondersteunen slechts één moderne versie, dus ze kunnen het
  retry-pad van de SDK niet activeren
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` en `-32021` op de probe.** Geen enkele vastgezette peer stuurt deze. De
  broncode geeft beide fouten opnieuw door zonder terugvaloptie
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, omleidingen en HTTP-time-outs.** `http_peer.py` alleen
  geeft antwoorden voor 400, 401 en 403.
- **Linux en macOS.** De zelftest is alleen op Windows geslaagd. CI voert deze uit op
  `ubuntu-24.04`, wat voor dit project nog niet is waargenomen.
- **Koude starts.** De antwoordende peers krijgen een time-out van 10 seconden
  `DiscoverProbeTimeout`, zoals de [C# kaart](../../cards/csharp.md) aangeeft.
  De zelftest is nog niet gemeten op een zwaar belaste buildagent.
- **OAuth en `subscriptions/listen`.** Het lab behandelt geen van beide.

Keer terug naar het [lesoverzicht](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->