# Migrer en November-peer med C# SDK

> Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kjør de samme fastlåste gamle og nye MCP-peerne som
[Python-løsningen](../python/README.md) med den offisielle C# SDK-en,
`ModelContextProtocol` 2.4.1, og bevis ut fra trafikken hvilken versjon som kjørte. Les
leksjonsoversikten [leksjonsoversikten](../../README.md) og [C# kortet](../../cards/csharp.md)
først.

Selvtesten besvarer de samme spørsmålene for C# som Python-testene besvarer
for Python:

- Kan klienten nå 2026-07-28 uten et `initialize` håndtrykk?
- Faller den tilbake til 2025-11-25 bare når du tillater det?
- Feiler en stille nedgradering tydelig?
- Holdes «unsupported» og «failed» fra hverandre?

## Forutsetninger

- **..NET SDK 10.0.404.** Prosjektet er rettet mot `net10.0`.
- **Python 3.10 eller nyere** på din `PATH` som `python`. CI bruker 3.13.17. Peer-ne bruker bare Pythons standardbibliotek, så det er ingenting å installere
  med pip. Hvis du vil bruke en annen tolk, angir du
  miljøvariabelen, `PYTHON` for eksempel
  Det eneste NuGet-pakken er `$env:PYTHON = "py"`.

2.4.1. Etter `ModelContextProtocol` selvtesten trenger ikke nettverk: hver peer kjører på maskinen din, og HTTP `dotnet restore`,
peer-en lytter på
Hva som finnes i denne mappen `127.0.0.1`.

## Fil

| Rolle | Konsollapp. Behandler advarsler som feil. |
| --- | --- |
| `MigrationLab.csproj` | Inngangspunkt. Kjører selvtesten. |
| `Program.cs` | skriver også én JSON Lines-sporing per scenario. `--trace-dir <folder>` De sju kontrollene. Skriver ut |
| `SelfTest.cs` | eller `PASS` for hver av dem og avslutter med kode 1 hvis en kontroll feiler. `FAIL` Reglene for laboratoriet oppå SDK-en: |
| `LabPolicy.cs` | , sporingsvakten, `ProveRevision`og en liten `RequireModern` kontrollør. `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`Opptakerne og peer-oppstarterne. `outputSchema` Peer-ne kopieres ikke. Selvtesten starter de fastlåste peer-ne i |
| `Wire.cs` | med |

, slik at alle språk snakker med
[`../python`](../python/README.md) de samme bytene: `python`Peer
Brukes som

| Den moderne peer-en: en streng 2026-07-28-server. Med | fungerer det. Uten dette feiler kallet med |
| --- | --- |
| `auth_error_peer.py` | avviser også proben. `WEATHER_TOKEN=let-me-in`, `get_forecast` En fastlåst 2025-11-25-server. `-32010`. `--guard-discover` velger hvordan den svarer |
| `legacy_peer.py` | En død peer som aldri svarer `--discover-error` eller skriver ugyldig JSON `server/discover`. |
| `broken_peer.py` | En fastlåst 2025-11-25 Streamable HTTP-server som svarer (`--mode silent`) med 400, 401 eller 403. (`--mode garbage`). |
| `http_peer.py` | Kjør `server/discover` Fra rotmappen til depotet: |

## Forventet utdata. Den første linjen viser den fullstendige banen på maskinen din, og

tidene varierer:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Kjøringen tar omtrent 10 sekunder, hovedsakelig fordi Python-prosessene startes. Alle ventetider
har en øvre grense: stille peer-er får en probetidsavbrudd på 0,5 sekunder, døde peer-er feiler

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

innen 6 sekunder, og hvert scenario har en frist på 30 sekunder.
Du kan beholde sporene fra nettverkstrafikken ved å sende inn en mappe:
Hver fil inneholder ett JSON-objekt per melding, med

eller

```powershell
dotnet run --no-build -- --trace-dir traces
```

, HTTP-statusen for HTTP-scenarioer, `seq`, `dir`
(`client->server` og JSON-RPC `server->client`). C
sporene legges ikke inn i depotet, fordi hver kjøring `message`kontrollerer de samme faktaene. Slett mappen når du er ferdig.# Slik registreres trafikken
SDK-en logger ikke trafikken for deg, så laboratoriet registrerer den under klienten:

## stdio

omslutter

- **. Den.** `RecordingClientTransport` registrerer hver `StdioClientTransport`som klienten sender, og hver melding SDK-en
  leser tilbake. `JsonRpcMessage` HTTP
  , en
- **på.** `RecordingHandler`som `DelegatingHandler` bruker, registrerer hver forespørselskropp og svar `HttpClient` status og kropp.
  `HttpClientTransport` avgjør deretter perioden ut fra meldingene alene. En vellykket
  beviser at den eldre versjonen brukes. En vellykket

`ProveRevision` , fulgt bare av
`initialize` forespørsler som inneholder `server/discover`i
beviser at den moderne versjonen brukes. Alt annet er ikke bevist. `io.modelcontextprotocol/protocolVersion` Det moderne sporet, forkortet. Ingen `_meta`,
sendes ut, og hver forespørsel

inneholder versjonen: `initialize` Tilbakefallssporet mot
Hva hver kontroll beviser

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

## fet skrift

siterer spesifikasjonen. Rader merket **praksis** er laboratoriets *tekniske valg, ikke krav i spesifikasjonen.* Kontroll
Hva den beviser

| Regel | 1. Moderne peer, uten | Med |
| --- | --- | --- |
| igjen `initialize` | , forhandler klienten fram 2026-07-28 med `ProtocolVersion` . Trafikken er nøyaktig `null`. Hver forespørsel inneholder versjonen i `auth_error_peer.py`samsvarer med `server/discover`, `tools/list`, `tools/call`, og `_meta`. `structuredContent` består. `outputSchema`En klient som støtter begge periodene `RequireModern` BØR | sende en probe med **før andre forespørsler** stdio `server/discover` 2. Gammel peer fører til tilbakefall ([, og](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| på proben fører begge til | `-32601`, `-32602`fungerer fortsatt, `-32000` rapporterer den eldre versjonen, og `initialize`. `NegotiatedProtocolVersion` utløser `2025-11-25`, `get_forecast` . Et tomt `ProveRevision` oppdagelsesresultat utløser `RequireModern` og sender ingen `SilentDowngradeException`Tilbakefallet `{}` MÅ IKKE `JsonException` avhenge av én bestemt feilkode `initialize`. | stdio **3. Klient låst til én versjon avviser nedgraderingen** Med ([, utløser klienten](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| «støtter ikke den forespurte protokollversjonen '2026-07-28'» | etter proben og før `ProtocolVersion = "2026-07-28"`. Trafikken inneholder bare `McpException` (, og dette beviser ikke hva som skjedde.) En klient som bare støtter moderne versjoner `initialize`BØR `server/discover`sende en probe først, slik at den feiler deterministisk og «viser brukeren en nyttig feilmelding» | versjonering **4. Stille og døde peer-er har tidsgrenser** En peer som ignorerer proben, får ([etter tidsavbruddet på 0,5 sekunder](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| , deretter | , og ender på 2025-11-25. Hvis klienten er låst til én versjon, feiler samme peer med `notifications/cancelled` . En død peer, som enten er stille eller skriver søppel, feiler med `DiscoverProbeTimeout`innen 6 sekunder, og sporet beviser fortsatt ikke hva som skjedde. `initialize`Eldre servere svarer med «implementasjonsdefinerte feil `McpException`vanligvis `TimeoutException` eller | eller ikke i det hele tatt» (stdio `-32601` . Grensen på 6 sekunder er `-32602`) praksis ([5. Autentisering velger aldri en versjon](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))Over HTTP utløser 401 og 403 på proben *, og bare*. |
| sendes ut. En tom 400 fører til tilbakefall til 2025-11-25, og en klient låst til én versjon avviser dette. Over stdio besvarer SDK-en en | probe ved å sende `HttpRequestException`blokkerer dette før det `server/discover` når trafikken, og lar fortsatt en `-32010` peer falle tilbake. `initialize`. `LabPolicy.ConnectAsync` En klient som støtter begge versjonene `initialize` KAN `-32601` prøve en moderne forespørsel først, og ved | bør den **undersøke innholdet** Streamable HTTP `400 Bad Request` . 401 og 403 skyldes **autorisering** , ikke versjonering. Å nekte tilbakefall etter ([er](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))praksis [laboratoriets bevisste avvik fra spesifikasjonens ordlyd.](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)6. «Unsupported» er ikke «failed» `-32010` Mot den gamle peer-en er *unsupported fordi*: er |
| , og ingen | sendes ut. `resources` er unsupported fordi `ServerCapabilities.Resources` ikke inkluderer den, og ingen `null`sendes ut. Et `resources/list` kall uten tokenet feiler med `get_alerts` , og klienten forblir på 2026-07-28 uten `tools/list` Praksis `tools/call` Unsupported betyr at du velger en annen framgangsmåte. Failed betyr at du undersøker saken. `get_forecast` 7. Negativt tilfelle for utdataschema `-32010`Med `initialize`. | *, returnerer begge peer-ene.* og ingen |
| returnerer dette resultatet uten feil i begge versjonene. | kontrollerer det mot `--bad-output`og rapporterer `"temperature_c": "warm"` Servere `conditions`. `CallToolAsync` MÅ `TryToolAsync` returnere strukturerte resultater som samsvarer med utdataschemaet, og klienter `outputSchema` BØR `failed`. | validere dem **tools** Hver kontroll feiler av riktig grunn. Da tillatelseskontrollen i **og schemakontrollen ble deaktivert,** feilet kontroll 5 og 7, og kjøringen avsluttet med kode 1: ([Hva SDK 2.4.1 gjør](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Disse virkemåtene følger av kjøringene ovenfor og av
`RefusePermissionDowngrade` i v2.4.1
Selvtesten kontrollerer hver av dem, så en endring i SDK-en som endrer virkemåten, får

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## kjøringen til å feile.

Enhver JSON-RPC-feil på proben fører til tilbakefall
[`McpClientImpl.cs` unntatt](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
og
L380-L392

- **Dette omfatter,** . SDK-en behandler ikke en tillatelsesfeil som noe spesielt, `-32020`, `-32021`,
  og derfor omslutter laboratoriet `-32022`
  ([HTTP 400 og 404 fører til tilbakefall. Andre statuser gjør ikke det](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  L393-L408 `-32010`En 401 eller 403 kommer fram som
  , så over HTTP nekter SDK-en `ConnectAsync`.
- **allerede å tolke en tillatelsesfeil som en versjon.**
  ([Tidsavbrudd for en probe fører til tilbakefall](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  L409-L414 `HttpRequestException`Klienten sender også
  for proben.
- **En klient låst til én versjon sender fortsatt en probe**
  ([og utløser deretter](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  før `notifications/cancelled` L437-L449
- **Meldingen sier at serveren «ser ut til å kreve initialiseringshåndtrykket»,,** selv når proben ble avvist med `McpException` . Les sporet for å finne
  `initialize`
  ([den egentlige årsaken.](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Et tomt oppdagelsesresultat er ikke et signal om tilbakefall
  utløser `-32010`fordi påkrevde
  medlemmer mangler. Laboratoriets
- **stdio-tabell behandler «et resultat som ikke er en.** `{}` » som
  `JsonException` eldre versjon, og Python-laboratoriet faller tilbake. C `DiscoverResult` klienten feiler derimot tydelig.
  fra `DiscoverResult`failed
  resultat# klient
- **Klienten validerer ikke `structuredContent`.** `CallToolAsync`
  returnerer innhold som bryter med `outputSchema` uten en feil. Valider det
  selv, slik `TryToolAsync` gjør.
- **Stdio-leseren forkaster linjer som ikke er JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  En motpart som sender søppel, ser ut som en taus motpart, og opptakeren
  kan ikke se disse linjene fordi den sitter over parseren.

`SchemaCheck` i `LabPolicy.cs` dekker bare nøkkelordene som laboratoriets skjemaer bruker:
`type`, `enum`, `required`, `properties`, `items`, og `false` skjemaet. I
produksjon bør du bruke en fullstendig JSON Schema 2020-12-validator.

## UVERIFISERT

Disse tilfellene testes ikke, så denne README-filen hevder ingenting om dem utover
det SDK-kildekoden sier:

- **`-32022` med en felles versjon eller uten en felles versjon.** De forhåndsinnstilte
  motpartene støtter bare én moderne versjon, så de kan ikke utløse SDK-ets
  nytt forsøk-bane
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` og `-32021` på sonderingen.** Ingen forhåndsinnstilt motpart sender dem. Kildekoden
  kaster begge feilene videre uten reservealternativ
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, viderekoblinger og HTTP-tidsavbrudd.** `http_peer.py` bare
  svarer med 400, 401 og 403.
- **Linux og macOS.** Selvtesten besto bare på Windows. CI kjører den på
  `ubuntu-24.04`, noe som foreløpig ikke er observert for dette prosjektet.
- **Kalde oppstarter.** Motpartene som svarer, får en tidsgrense på 10 sekunder
  `DiscoverProbeTimeout`, slik [C# kortet](../../cards/csharp.md) foreslår.
  Selvtesten er ikke målt på en belastet byggagent.
- **OAuth og `subscriptions/listen`.** Laboratoriet dekker ingen av delene.

Gå tilbake til [leksjonsoversikten](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->