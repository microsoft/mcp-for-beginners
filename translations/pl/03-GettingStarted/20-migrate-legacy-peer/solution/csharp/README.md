# Migruj listopadowego peera za pomocą C# SDK

> Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uruchom te same zamrożone stare i nowe peery MCP co w
[rozwiązaniu w Pythonie](../python/README.md) z oficjalnym C# SDK,
`ModelContextProtocol` 2.4.1 i sprawdź na podstawie ruchu sieciowego, która wersja została uruchomiona. Najpierw przeczytaj
omówienie [lekcji](../../README.md) i [kartę# C](../../cards/csharp.md)
najpierw.

Test własny odpowiada na te same pytania dla C# co testy Pythona
dla Pythona:

- Czy klient dociera do 2026-07-28 bez `initialize` uzgadniania?
- Czy przełącza się na 2025-11-25 tylko wtedy, gdy na to pozwolisz?
- Czy ciche obniżenie wersji kończy się głośnym błędem?
- Czy „nieobsługiwane” i „niepowodzenie” są rozróżniane?

## Wymagania wstępne

- **.NET SDK 10.0.404.** Projekt jest przeznaczony dla `net10.0`.
- **Pythona 3.10 lub nowszego** w swoim `PATH` jako `python`. CI używa wersji 3.13.17. Peery korzystają wyłącznie ze standardowej biblioteki Pythona, więc nie trzeba niczego instalować
  za pomocą pip. Aby użyć innego interpretera, ustaw zmienną
  środowiskową `PYTHON` na przykład
  tak `$env:PYTHON = "py"`.

Jedyny pakiet NuGet to `ModelContextProtocol` 2.4.1. Po `dotnet restore`,
uruchomieniu test własny nie potrzebuje sieci: każdy peer działa na twoim komputerze, a peer HTTP nasłuchuje na
porcie `127.0.0.1`.

## Co znajduje się w tym folderze

| Plik | Rola |
| --- | --- |
| `MigrationLab.csproj` | Aplikacja konsolowa. Traktuje ostrzeżenia jako błędy. |
| `Program.cs` | Punkt wejścia. Uruchamia test własny. `--trace-dir <folder>` zapisuje też jeden ślad JSON Lines dla każdego scenariusza. |
| `SelfTest.cs` | Siedem testów. Każdy wyświetla `PASS` lub `FAIL` i kończy działanie kodem 1, jeśli którykolwiek test się nie powiedzie. |
| `LabPolicy.cs` | Zasady laboratorium narzucone na SDK: `ProveRevision`, strażnik śladu, `RequireModern` oraz niewielki `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`i `outputSchema` weryfikator. |
| `Wire.cs` | Rejestratory i programy uruchamiające peery. |

Peery nie są kopiowane. Test własny uruchamia zamrożone peery z
[`../python`](../python/README.md) w `python`, dzięki czemu każdy język komunikuje się z
tymi samymi bajtami:

| Peer | Używany jako |
| --- | --- |
| `auth_error_peer.py` | Nowoczesny peer: ścisły serwer 2026-07-28. Z `WEATHER_TOKEN=let-me-in`, `get_forecast` działa. Bez niego wywołanie kończy się błędem `-32010`. `--guard-discover` również odmawia obsługi próby. |
| `legacy_peer.py` | Zamrożony serwer 2025-11-25. `--discover-error` decyduje, jak odpowiedzieć `server/discover`. |
| `broken_peer.py` | Martwy peer, który nigdy nie odpowiada (`--mode silent`) ani nie zapisuje danych innych niż JSON (`--mode garbage`). |
| `http_peer.py` | Zamrożony serwer Streamable HTTP 2025-11-25, który odpowiada `server/discover` kodem 400, 401 lub 403. |

## Uruchamianie

W katalogu głównym repozytorium:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Oczekiwany wynik. Pierwszy wiersz pokazuje pełną ścieżkę na twoim komputerze, a
czasy mogą się różnić:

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

Uruchomienie trwa około 10 sekund, głównie z powodu uruchamiania procesów Pythona. Każde oczekiwanie
ma limit: dla cichych peerów limit czasu próby wynosi 0,5 sekundy, martwe peery kończą działanie
w ciągu 6 sekund, a każdy scenariusz ma limit 30 sekund.

Aby zachować ślady ruchu sieciowego, podaj folder:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Każdy plik zawiera po jednym obiekcie JSON na wiadomość, wraz z `seq`, `dir`
(`client->server` lub `server->client`), statusem HTTP w scenariuszach HTTP,
oraz JSON-RPC `message`. Ślady C# nie są zatwierdzane, ponieważ każde uruchomienie
sprawdza te same fakty. Po zakończeniu usuń folder.

## Jak rejestrowany jest ruch sieciowy

SDK samo nie rejestruje ruchu sieciowego, więc laboratorium zapisuje go poniżej klienta:

- **stdio.** `RecordingClientTransport` opakowuje `StdioClientTransport`. Rejestruje
  każdą `JsonRpcMessage` wiadomość wysyłaną przez klienta oraz każdą wiadomość, którą SDK
  odczytuje.
- **HTTP.** `RecordingHandler`, który `DelegatingHandler` korzysta z `HttpClient` , rejestruje treść każdego żądania oraz
  `HttpClientTransport` status i treść odpowiedzi.
  Następnie na podstawie samych tych wiadomości określa wersję protokołu. Udane

`ProveRevision` potwierdza użycie starszej wersji. Udane
`initialize` , po którym następują wyłącznie `server/discover`żądania zawierające
w `io.modelcontextprotocol/protocolVersion` potwierdza użycie nowej wersji. Każdy inny przypadek pozostaje niepotwierdzony. `_meta`,
Skrócony ślad nowej wersji. Nie jest wysyłane

, a każde żądanie `initialize` zawiera wersję:
Ślad przełączenia wstecz dla

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Co potwierdza każdy test `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Zasady z

pogrubieniem **cytują specyfikację. Wiersze oznaczone jako** praktyka *to decyzje inżynieryjne* tego
laboratorium, a nie wymagania specyfikacji.

| Test | Co potwierdza | Zasada |
| --- | --- | --- |
| 1. Nowoczesny peer, bez `initialize` | Po pozostawieniu `ProtocolVersion` włączonego `null`, klient uzgadnia wersję 2026-07-28 za pomocą `auth_error_peer.py`. Ruch sieciowy zawiera dokładnie `server/discover`, `tools/list`, `tools/call`. Każde żądanie przekazuje wersję w `_meta`. `structuredContent` zgadza się z `outputSchema`, a `RequireModern` przechodzi. | Klient obsługujący obie wersje **SHOULD** wysłać próbę z `server/discover` przed każdym innym żądaniem ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Stary peer powoduje przełączenie wstecz | `-32601`, `-32602`, a `-32000` w odpowiedzi na próbę prowadzą do `initialize`. `NegotiatedProtocolVersion` nadal działa, `2025-11-25`, `get_forecast` wskazuje starszą wersję, a `ProveRevision` zgłasza `RequireModern` . Pusty wynik `SilentDowngradeException`powoduje zgłoszenie błędu przez discover, `{}` i nie wysyła żadnego `JsonException` Przełączenie wstecz `initialize`. | MUST NOT **zależeć od jednego konkretnego kodu błędu** stdio ([3. Przypięty klient odrzuca obniżenie wersji](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| Przy ustawieniu | klient zgłasza błąd `ProtocolVersion = "2026-07-28"`„does not support the requested protocol version '2026-07-28'” `McpException` (po próbie, a przed) . Ruch sieciowy zawiera tylko `initialize`, a potwierdzenie pozostaje nieuzyskane. `server/discover`Klient obsługujący wyłącznie nową wersję | SHOULD **najpierw wysłać próbę, aby deterministycznie zakończyć działanie błędem i „wyświetlić użytkownikowi konkretny komunikat o błędzie”** wersjonowanie ([4. Ciche i martwe peery mają ograniczony czas działania](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| Peer ignorujący próbę kończy działanie z | po upływie limitu czasu `notifications/cancelled` 0,5 sekundy, a następnie `DiscoverProbeTimeout`i kończy działanie na wersji 2025-11-25. Przy przypiętej wersji ten sam peer kończy działanie z `initialize`. Martwy peer — milczący lub wysyłający błędne dane — kończy działanie z `McpException`w ciągu 6 sekund, a jego ślad pozostaje niepotwierdzony. `TimeoutException` Starsze serwery odpowiadają „błędami zdefiniowanymi przez implementację, | zwykle (albo `-32601` albo nie odpowiadają wcale” `-32602`) stdio ([. Limit 6 sekund to](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))praktyka *5. Uwierzytelnianie nigdy nie wybiera wersji*. |
| W HTTP odpowiedź 401 lub 403 na próbę powoduje zgłoszenie błędu przez | , a wysyłane jest tylko `HttpRequestException`. Pusta odpowiedź 400 powoduje przełączenie wstecz na 2025-11-25, a przypięty klient ją odrzuca. W stdio SDK odpowiada na `server/discover` próbę, wysyłając `-32010` blokuje je `initialize`. `LabPolicy.ConnectAsync` przed dotarciem do sieci, a mimo to pozwala peerowi `initialize` na przełączenie wstecz. `-32601` Klient obsługujący obie wersje | MAY **najpierw spróbować nowego żądania, a w razie** powinien `400 Bad Request` SHOULD **sprawdzić treść odpowiedzi** Streamable HTTP ([. Odpowiedzi 401 i 403 wynikają z](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))autoryzacji [, a nie z wersjonowania. Odmowa przełączenia wstecz po](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)jest `-32010` praktyką *celowym odstępstwem laboratorium od dosłownego brzmienia specyfikacji.*: 6. Nieobsługiwane to nie to samo co nieudane |
| Wobec starego peera | jest nieobsługiwane, ponieważ `resources` to `ServerCapabilities.Resources` , a żadne `null`nie jest wysyłane. `resources/list` jest nieobsługiwane, ponieważ `get_alerts` go nie zawiera, a żadne `tools/list` nie jest wysyłane. Wywołanie `tools/call` bez tokenu kończy się błędem `get_forecast` , a klient pozostaje przy wersji 2026-07-28 bez `-32010`Praktyka `initialize`. | *Nieobsługiwane oznacza, że należy wybrać inną ścieżkę. Niepowodzenie oznacza, że trzeba zbadać problem..* 7. Negatywny przypadek schematu danych wyjściowych |
| Przy ustawieniu | oba peery zwracają `--bad-output`i żadne `"temperature_c": "warm"` nie zwraca tego wyniku bez błędu w obu wersjach. `conditions`. `CallToolAsync` sprawdza go względem `TryToolAsync` i zgłasza `outputSchema` Serwery `failed`. | MUST **zwracać ustrukturyzowane wyniki zgodne ze schematem danych wyjściowych, a klienci** SHOULD **je weryfikować** tools ([Każdy test kończy się z właściwego powodu. Po wyłączeniu sprawdzania uprawnień w](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

oraz sprawdzania schematu testy 5 i 7
`RefusePermissionDowngrade` zakończyły się niepowodzeniem, a uruchomienie zakończyło się kodem 1:
Co robi SDK 2.4.1

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Te zachowania wynikają z powyższych uruchomień oraz z

w wersji v2.4.1
[`McpClientImpl.cs` Test własny sprawdza każde z nich, więc zmiana w SDK, która wpłynie na te zachowania, powoduje niepowodzenie](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
uruchomienia.
Każdy błąd JSON-RPC podczas próby powoduje przełączenie wstecz

- **z wyjątkiem,** i `-32020`, `-32021`,
  L380-L392 `-32022`
  ([Dotyczy to również](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  . SDK nie traktuje błędu uprawnień w szczególny sposób, `-32010`dlatego laboratorium opakowuje
  Odpowiedzi HTTP 400 i 404 powodują przełączenie wstecz. Pozostałe statusy nie `ConnectAsync`.
- **L393-L408**
  ([Odpowiedź 401 lub 403 jest zgłaszana jako](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  , więc w HTTP SDK `HttpRequestException`już odmawia traktowania błędu uprawnień jako sygnału wersji.
  Limit czasu próby powoduje przełączenie wstecz
- **L409-L414**
  ([Klient wysyła również](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  dla próby. `notifications/cancelled` Przypięty klient nadal wysyła próbę,
- **a następnie zgłasza błąd,** przed `McpException` L437-L449
  `initialize`
  ([Komunikat mówi, że serwer „wygląda na to, że wymaga uzgadniania inicjalizacji”,](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  nawet jeśli próba została odrzucona z
  . Sprawdź ślad, aby znaleźć `-32010`prawdziwą przyczynę.
  Pusty wynik discover nie jest sygnałem do przełączenia wstecz
- **powoduje błąd.** `{}` z powodu brakujących wymaganych
  `JsonException` elementów. Tabela stdio w `DiscoverResult` lekcji traktuje „wynik, który nie jest
  ” jako `DiscoverResult`starszą wersję, a laboratorium Pythona przełącza się wstecz. Klient C
  zamiast tego kończy działanie z błędem.# Klient C zamiast tego kończy działanie z błędem.
- **Klient nie waliduje `structuredContent`.** `CallToolAsync`
  zwraca treść, która nie spełnia wymagań `outputSchema` bez zgłaszania błędu. Zweryfikuj ją
  samodzielnie, tak jak `TryToolAsync` robi to.
- **Czytnik stdio odrzuca wiersze, które nie są JSON-em**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Węzeł, który wysyła niepoprawne dane, wygląda tak samo jak milczący, a rejestrator
  nie widzi tych wierszy, ponieważ działa nad parserem.

`SchemaCheck` w `LabPolicy.cs` obejmuje wyłącznie słowa kluczowe używane w schematach laboratorium:
`type`, `enum`, `required`, `properties`, `items`, a także `false` schemat.
W środowisku produkcyjnym użyj pełnego walidatora JSON Schema 2020-12.

## NIEZWERYFIKOWANE

Te przypadki nie są testowane, więc ten plik README nie zawiera żadnych twierdzeń na ich temat poza
tym, co wynika z kodu źródłowego SDK:

- **`-32022` ze wspólną wersją albo bez wspólnej wersji.** Zamrożone
  węzły obsługują tylko jedną nowoczesną wersję, więc nie mogą uruchomić w SDK
  ścieżki ponawiania prób
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` ani `-32021` podczas sondowania.** Żaden zamrożony węzeł ich nie wysyła. Kod źródłowy
  ponownie zgłasza oba wyjątki bez mechanizmu awaryjnego
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **Błędy HTTP 404, 405 i 5xx, przekierowania oraz przekroczenia limitu czasu HTTP.** `http_peer.py` wyłącznie
  odpowiada kodami 400, 401 i 403.
- **Linux i macOS.** Test własny przeszedł tylko w systemie Windows. CI uruchamia go w systemie
  `ubuntu-24.04`, czego dotąd nie zaobserwowano w tym projekcie.
- **Zimne uruchomienia.** Odpowiadające węzły mają 10-sekundowy
  `DiscoverProbeTimeout`, jak [C# karta](../../cards/csharp.md) sugeruje.
  Test własny nie był mierzony na obciążonym agencie kompilacji.
- **OAuth i `subscriptions/listen`.** Laboratorium nie obejmuje żadnego z tych zagadnień.

Wróć do [przeglądu lekcji](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->