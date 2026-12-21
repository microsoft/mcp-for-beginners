# Ćwiczenie ze starym peerem w Javie

> Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

To jest javańska wersja ćwiczenia z lekcji dotyczącego starego i/nowoczesnego peera. Łączysz
oficjalny
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
z tymi samymi zamrożonymi peerami, których używa [rozwiązanie w Pythonie](../python/README.md) ,
a następnie na podstawie komunikacji przewodowej ustalasz, która wersja protokołu została użyta. Omówiono tylko podstawowe funkcje
— w Javie nie ma ćwiczeń dotyczących rozszerzeń.

Java SDK 2.2.0 nie przełącza się automatycznie na wersję zapasową. Jego nowoczesny klient
(`io.modelcontextprotocol.modern.client`) obsługuje wyłącznie wersję 2026-07-28 i nigdy nie
wysyła `initialize`. Jego klient starszej wersji (`io.modelcontextprotocol.client`)
obsługuje wersje z 2025 roku i zawsze rozpoczyna od `initialize`. Żaden z nich nie
przełącza się na drugi. Dlatego w tym rozwiązaniu obniżenie wersji jest jawnym,
opcjonalnym wyborem, a testy pokazują, że klient wymagający wersji 2026-07-28
kończy działanie z czytelnym błędem przy starym peerze, zamiast po cichu działać w wersji 2025-11-25.

Najpierw przeczytaj [lekcję](../../README.md) i
[kartę migracji Javy](../../cards/java.md) . Wyjaśniają zasady sprawdzane przez ten
zestaw testów.

## Wymagania wstępne

- Temurin JDK 25 (sprawdzone z wersją 25.0.5.1+2) oraz Maven 3.9.x (sprawdzono z
  3.9.11).
- Pythonem 3.10 lub nowszym w systemie `PATH` jako `python`. Peery korzystają wyłącznie ze
  standardowej biblioteki Pythona, więc nie trzeba niczego instalować na ich potrzeby. Jeśli twój
  interpreter ma inną nazwę, ustaw zmienną `PYTHON` środowiskową, na
  przykład `$env:PYTHON = "python3"`.

W projekcie przypięto wersję `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 do logów oraz JUnit 6.1.3.

## Uruchamianie testów

W tym folderze wykonaj:

```powershell
mvn -B -ntp verify
```

Oczekuj `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` i
`BUILD SUCCESS` w około 20 sekund. Każdy test uruchamia własny proces peera
i zatrzymuje go po zakończeniu testu. Aby uruchomić jedną klasę, dodaj
`-Dtest=SilentDowngradeTest`.

Uruchomienie celowo wyświetla też kilka wierszy logów SDK. To oczekiwane komunikaty:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: stary peer odpowiedział na próbę `{}`.
- `Ignoring a malformed message from the server` oraz
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  wadliwy peer, widziany kolejno przez transport nowoczesny i starszej wersji.
- `Tool call result validation failed`: klient starszej wersji odrzuca
  `--bad-output`.
- `MCP server process failed with code 1`: w systemie Windows ten kod wyjścia oznacza
  zatrzymanie peera przez klienta starszej wersji.

## Jak działa zestaw testów

Zestaw nie zawiera serwera MCP. Testy uruchamiają peery Pythona
z `../python` przy użyciu `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | Opis |
| --- | --- |
| `auth_error_peer.py` | Ścisły serwer stdio obsługujący wersję 2026-07-28. `get_forecast` wymaga `WEATHER_TOKEN=let-me-in`, w przeciwnym razie zwraca `-32010`. Odpowiada `initialize` za pomocą `-32022`. Token oznacza, że jest to nowoczesny peer. |
| `legacy_peer.py` | Zamrożony serwer stdio obsługujący wersję 2025-11-25. `--discover-error` wybiera sposób odpowiedzi `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, albo milczy. |
| `broken_peer.py` | Nieaktywny peer, który milczy albo wysyła wadliwe dane. |
| `http_peer.py` | Zamrożony serwer Streamable HTTP obsługujący wersję 2025-11-25, który odpowiada `server/discover` kodem 400, 401 lub 403. |
<!-- markdownlint-enable MD013 -->

Klasy w `src/main/java/com/microsoft/mcp/sample/migration` wykonują pracę
w ramach laboratorium:

- `Negotiator` określa politykę połączenia. Wysyła próbę przy użyciu `server/discover`
  nowoczesnego klienta i na podstawie odpowiedzi ustala epokę. Przechodzi
  na klienta starszej wersji tylko wtedy, gdy `Options.allowLegacy()` ma wartość true.
  `Options.strict()` nigdy nie przechodzi na wersję zapasową.
- `RecordingTransport` oraz `RecordingLegacyTransport` opakowują własne
  transporty SDK i rejestrują każdą wiadomość JSON-RPC w jednym `WireTrace`.
- `RevisionProof.prove()` ustala wyłącznie na podstawie śladu, która wersja została użyta.
  `requireModern()` zgłasza wyjątek `SilentDowngrade` chyba że ślad pokazuje
  pomyślne `server/discover` i każde późniejsze żądanie zawierało `2026-07-28`
  w `_meta`. Użyj tego jako zabezpieczenia w CI.
- `Exercise.tryTool()` i `tryResources()` zwracają `Outcome`:
  `unsupported` gdy peer nie ogłasza możliwości ani nie wyświetla narzędzia
  (nic nie zostaje wysłane), `failed` gdy żądanie zostało wysłane i zakończyło się błędem, albo `ok`.
- `NegotiationException` ma po jednej podklasie dla każdego wyniku polityki:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, oraz `SilentDowngrade`. Testy sprawdzają typ wyjątku, a nie tylko
  to, że coś zakończyło się błędem.

### Jak rejestrowana jest komunikacja przewodowa

Oba klienty SDK przyjmują transport, który tworzysz i im przekazujesz. Nowoczesny
`McpClientTransport` ma jedną metodę, `exchange()`, więc `RecordingTransport`
rejestruje każde żądanie, zanim przekaże je do właściwego transportu, a
rejestruje każdą otrzymaną wiadomość. `RecordingLegacyTransport` robi to
samo w przypadku klienta starszej wersji i jego metod `sendMessage()` oraz `connect()` .

Każda wiadomość wysyłana przez klienta przechodzi przez opakowanie, więc lista wysłanych
metod jest kompletna. Gdy test sprawdza, że klient wysłał dokładnie
`server/discover`, `tools/list`, oraz `tools/call`, dowodzi to, że nie wysłano
`initialize` . Peer nie musi współpracować.

## Co wykazuje każdy test

Nazwy testów są wyświetlane jako `Class.method`. Każda klasa odpowiada klasie Pythona
w [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) , której nazwa kończy się na
`Tests` zamiast `Test`. Na przykład `StdioCompatibilityTest` odpowiada
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Test | Co wykazuje | Zasada |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Wobec nowoczesnego peera ścisły klient negocjuje `2026-07-28`. Klient wysyła dokładnie `server/discover`, `tools/list`, `tools/call`, a więc nie wysyła `initialize`. `structuredContent` pasuje do `outputSchema`, a `requireModern()` przechodzi. | Klient obsługujący obie epoki "**POWINIEN** wysłać próbę za pomocą `server/discover` przed wysłaniem jakiegokolwiek innego żądania” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Stub `-32022` wyświetlający `2026-07-28` powoduje ponowienie próby przez SDK `server/discover` jeden raz. Wynik to nowoczesna wersja, bez przejścia na starszą, nawet gdy jest ono dozwolone. Wykorzystuje transport zastępczy. | „Klient **POWINIEN** wybrać wspieraną przez obie strony wersję z `supported` listy i ponowić żądanie” ([wersjonowanie](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Stub `-32022` wyświetlający tylko `2099-01-01` zgłasza wyjątek `NoMutualVersion`, nawet gdy przejście na starszą wersję jest dozwolone. Wykorzystuje stub. | Wersjonowanie: „albo wyświetlić użytkownikowi błąd, jeśli nie istnieje zgodna wersja”; stdio: „Nie **przechodzić** na `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` i `-32021` zgłosić wyjątek `ModernPeer`. Wykorzystuje stub. | „rozpoznany nowoczesny błąd JSON-RPC ... wskazuje nowoczesny serwer” ([wersjonowanie](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, a `{}` wszystkie przechodzą na `initialize` w `2025-11-25` gdy przejście na starszą wersję jest dozwolone. Ślad jest `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, a `requireModern()` odrzuca go jako `legacy`. | „Przejście na wersję zapasową **NIE MOŻE** zależeć od jednego konkretnego kodu błędu” (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Brak odpowiedzi w ciągu 1-sekundowego limitu próby powoduje przejście na starszą wersję, gdy jest ono dozwolone. Ścisły klient zgłasza wyjątek `DowngradeRefused` („brak odpowiedzi na wykrywanie serwera/w ciągu 1 s”) zamiast tego. | „nie odpowiada w rozsądnym limicie czasu: serwer jest starszej wersji” (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Milczący lub wadliwy peer powoduje zgłoszenie wyjątku `PeerUnavailable` w ciągu 7 sekund, nawet po przejściu na wersję zapasową. Ślad pozostaje `unproven`. | Dobra praktyka: ograniczaj czas oczekiwania |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Ścisły klient wobec `legacy_peer` (`-32601` oraz `-32000`) zgłasza wyjątek `DowngradeRefused` z komunikatem „wykrywanie serwera/zakończyło się niepowodzeniem: -32601 (Nie znaleziono metody). Peer może być serwerem 2025-11-25, ale ten klient wymaga wersji 2026-07-28 i nie przejdzie na starszą wersję w celu zainicjowania połączenia”. Wysłano tylko `server/discover` . | Nowoczesny klient wobec starszego serwera: „W przypadku stdio klienci **POWINNI** najpierw wysłać `server/discover` , aby uzyskać deterministyczny błąd; klient następnie wyświetla użytkownikowi możliwy do podjęcia błąd” ([wersjonowanie](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Podstawowy nowoczesny klient, bez próby, wysyła `tools/call` do `legacy_peer`. Peer obsługuje to zgodnie z zasadami wersji 2025, a SDK zwraca prognozę bez błędu. Tylko `requireModern()` zauważa: „ślad pokazuje stan niepotwierdzony: uzyskano odpowiedzi na żądania, ale nie powiodło się uzgadnianie ani wykrywanie” | „wysyłanie prób jest nadal **ZALECANE**: niektóre starsze serwery ... obsługiwałyby metodę niejednoznaczną pod względem epoki (taką jak `tools/call`) zgodnie ze starszą semantyką” (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Klient SDK starszej wersji wysyła `initialize` oraz `notifications/initialized` i otrzymuje `2025-11-25`. Wynik z 2025 roku można uzyskać tylko przez wybranie tego pakietu. `requireModern()` nadal odrzuca ślad jako `legacy`. | Dobra praktyka: spraw, by obniżenie wersji było jawnym wyborem |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Ślad, w którym zarówno `server/discover` jak i `initialize` zakończyły się powodzeniem, dowodzi `conflict`, a `requireModern()` go odrzuca. | Dobra praktyka: zabezpieczenie oparte na śladzie w laboratorium |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` podczas próby (`--guard-discover`) powoduje zgłoszenie wyjątku `PermissionDenied`, nawet gdy przejście na starszą wersję jest dozwolone. | Celowe odejście laboratorium od dosłownego brzmienia specyfikacji; zobacz [Ustal, kiedy przechodzić na starszą wersję](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Bez tokenu epoka pozostaje nowoczesna, a `get_forecast` jest `failed` z komunikatem „błąd JSON-RPC -32010: odmowa dostępu: ustaw WEATHER_TOKEN". `requireModern()` nadal przechodzi. | Dobra praktyka: popraw dane uwierzytelniające, nigdy nie obniżaj wersji |
| `PermissionTest.http401And403NeverTriggerDowngrade` | Błędy HTTP 401 i 403 podczas próby powodują zgłoszenie wyjątku `PermissionDenied`, a wysłano tylko `server/discover` . SDK `McpHttpStatusException` zachowuje `WWW-Authenticate` wyzwanie (`resource_metadata=` lub `insufficient_scope`). | Dobra praktyka: błędy 401 i 403 wynikają z [autoryzacji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), a nie z wersjonowania |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Pusty 400 powoduje, że ścisły klient zgłasza wyjątek `DowngradeRefused`. Gdy dopuszczona jest obsługa starszego protokołu, starszy klient HTTP przechodzi pod ten sam URL, a `get_forecast` działa bez żadnych danych uwierzytelniających. Dlatego przełączenie awaryjne jest domyślnie wyłączone. | „W przypadku `400 Bad Request`, klient **POWINIEN** sprawdzić treść odpowiedzi przed przejściem na obsługę starszego protokołu”; „Jeśli treść jest pusta lub nie zawiera rozpoznanego błędu nowoczesnego JSON-RPC, należy przejść na `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Prawidłowy `structuredContent` jest `ok` w obu epokach. | „Serwery **MUSZĄ** dostarczać ustrukturyzowane wyniki zgodne z tym schematem” ([narzędzi](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Przy `--bad-output`, nowoczesny klient zwraca nieprawidłową treść bez weryfikacji, więc `Exercise` weryfikuje ją i zgłasza `failed` („Nieprawidłowa ustrukturyzowana treść: ...”). Starszy klient odrzuca ją samodzielnie („Weryfikacja wyniku wywołania narzędzia nie powiodła się”). Nieprawidłowa treść jest przesyłana, więc narzędzie zostało uruchomione. | „Klienci **POWINNI** weryfikować ustrukturyzowane wyniki zgodnie z tym schematem” (narzędzi) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | W obu epokach, `resources` i `get_alerts` narzędzie są `unsupported`. Po połączeniu wysyłane jest tylko żądanie `tools/list`; nie jest wysyłane ani `resources/list` ani `tools/call` . | W praktyce: brak obsługi i niepowodzenie wymagają różnych poprawek; zobacz [Brak obsługi to nie niepowodzenie](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Strażnik śladu w Javie zgadza się z pythonowym dla transkryptów w `../python/traces`: `before` jest `legacy` na `2025-11-25`, `after` przechodzi `requireModern()` bez `initialize`, a `fallback` jest `legacy` po `-32601` odpowiedzi sondy. | W praktyce: sprawdź każdy język względem jednego transkryptu |
<!-- markdownlint-enable MD013 -->

## Zaobserwowane działanie SDK

Wyniki pochodzą z testów przeprowadzonych 2026-12-05 przy użyciu Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 i Python 3.13.14 w systemie Windows.

- **Brak automatycznego przełączenia awaryjnego.** Nowoczesny klient nigdy nie wysyła `initialize`, a
  nie można zmienić jego listy wersji: metoda `protocolVersions()` konstruktora
  ma widoczność pakietową (`McpClient.java` L165), a lista domyślnie zawiera
  `[2026-07-28]` (L91). Starszy klient zawsze wysyła `initialize`. Aby
  obsługiwać obie epoki, kod wybiera klienta, podobnie jak robi to `Negotiator` .
- **Brak automatycznej sondy.** Nowoczesny klient wywołuje `server/discover` tylko wtedy, gdy
  wywołasz `discover()`. Bez tego wywołanie do starego odpowiednika może zakończyć się
  po cichu, jak pokazuje `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` .
- **Brak `resultType` jest traktowany jako `complete`.** W odpowiedzi z 2025 r. nie ma
  `resultType`, a nowoczesny klient ją akceptuje. Tę samą lukę opisuje
  [plik README Java lekcji 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  .
- **Odpowiedź `{}` jest dekodowana jako `DiscoverResult`.** SDK uzupełnia wartości domyślne
  i zapisuje ostrzeżenie w dzienniku. `Negotiator` sprawdza surową odpowiedź pod kątem
  `supportedVersions`, więc `{}` jest traktowany jako starsza wersja.
- **Nowoczesny klient nie sprawdza `outputSchema`.** `Exercise` weryfikuje
  `structuredContent` za pomocą własnego `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Starszy klient sprawdza `outputSchema`** po włączeniu
  `enableCallToolSchemaCaching(true)`. Następnie zgłasza wyjątek
  `IllegalArgumentException` („Weryfikacja wyniku wywołania narzędzia nie powiodła się”). Gdy
  włączone jest buforowanie, klient wysyła również `tools/list` wewnątrz `initialize()`, dlatego
  ślad przełączenia awaryjnego kończy się na `tools/list`.
- **`-32022` jest ponawiane jednokrotnie** z pierwszą wersją klienta, która
  znajduje się na liście `supported` błędu. W przeciwnym razie klient zgłasza wyjątek
  `McpException`. `-32021` pojawia się jako `McpMissingClientCapabilityException`,
  podklasa `McpException`.
- **Błędy HTTP zachowują szczegóły.** `McpHttpStatusException` ma
  `statusCode()`, `headers()`, a `body()`, dzięki czemu można odczytać
  `WWW-Authenticate` wyzwanie i rozpocząć proces uwierzytelniania.
- **Nowoczesny transport stdio pomija wiersze, które nie są JSON-RPC**, więc
  peer wysyłający śmieci wygląda jak milczący: sonda kończy się na
  `McpTimeoutException`.
- **Przełączenie awaryjne stdio uruchamia ponownie proces peera.** Oba klienty nie współdzielą
  transportu, więc starszy klient uruchamia nowy proces. W przypadku HTTP
  ponownie używa URL-a.

## Oczekiwane braki obsługi

Są to funkcje, których nie oferuje Java SDK 2.2.0. Testy traktują je jako
oczekiwane, a nie jako błędy:

- **Automatyczny tryb obsługi obu epok.** Element `mode="auto"` z Pythona oraz
  `versionNegotiation: { mode: 'auto' }` z TypeScriptu nie mają odpowiednika w Javie; dowody znajdują się w
  Zaobserwowanym działaniu SDK [Zaobserwowane działanie SDK](#observed-sdk-behavior). Zatem
  element `test_sdk_auto_mode_downgrades_on_a_bare_401` z Pythona nie ma odpowiednika w Javie
  : nie ma automatycznego trybu przełączenia na starszą wersję.
- **Wybór wersji protokołu w nowoczesnym kliencie.**
- **Weryfikacja schematu wyjściowego w nowoczesnym kliencie.** `Exercise` wykonuje tę czynność.
- **Odrzucanie braku pola `resultType`.** Zdekodowany wynik nie wskazuje
  , czy pola brakowało, więc strażnik śladu jest jedyną kontrolą.
- **Rozszerzenia, w tym Tasks.** Zobacz
  [kartę](../../cards/java.md#tier-and-extensions).

## Oficjalne SDK, nie LangChain4j

Ten zestaw używa `io.modelcontextprotocol.sdk:mcp`, oficjalnego Java SDK wymienionego na
liście [SDK](https://modelcontextprotocol.io/docs/sdk). LangChain4j nie jest
oficjalnym MCP SDK, a przykład LangChain4j nie dowodzi zgodności z 2026-07-28
. Spring AI 2.1.0 opiera się na oficjalnym SDK, ale nadal używa starszego
protokołu, chyba że ustawisz `protocol: MODERN`; zobacz
[kartę](../../cards/java.md#choose-the-library).

## NIEZWERYFIKOWANE

- **Przykładowy CI.** Katalog jest zarejestrowany w `.github/samples.json`, a
  `python .github/scripts/samples_ci.py --run` lokalnie przeszło (19 testów).
  Nie zostało jeszcze uruchomione w GitHub Actions. Zadanie Maven wymaga Pythona na
  runnerze, aby uruchomić peery.
- **macOS i Linux.** Testy uruchomiono tylko w systemie Windows. Peery i limity czasu nie
  zależą od systemu operacyjnego, ale wiersze dziennika mogą się różnić.
- **Spring AI `protocol: MODERN`.** Zestaw używa SDK bezpośrednio.
- **`-32022`, `-32020`, a `-32021` z rzeczywistego peera.** Żaden zamrożony peer nie wysyła
  ich, dlatego te testy używają transportu-stuba.
- **Błędy HTTP 5xx, 405, 3xx i przekroczenia limitu czasu HTTP.** `Negotiator` traktuje je jako
  awarię (`PeerUnavailable`), ale żaden zamrożony peer ich nie wysyła, więc żaden test
  ich nie obejmuje.
- **Nieprawidłowy wiersz w śladzie.** Nowoczesny transport stdio go pomija
  zanim `RecordingTransport` go zobaczy, więc ślad nie może tego pokazać.
- **`modern_peer.py`.** Wymaga SDK Pythona. Ten zestaw używa
  biblioteki standardowej `auth_error_peer.py` z tokenem jako nowoczesnym peerem, więc
  nie trzeba niczego instalować dla Pythona.
- **Pozostałe kontrole Pythona.** `RegistrationTests` sprawdza rejestrację serwera Pythona
  `x-mcp-header` , a
  `test_fresh_captures_match_the_committed_traces` ponownie rejestruje transkrypty
  za pomocą Python SDK. Ten zestaw działa wyłącznie jako klient i nie obejmuje żadnej z tych funkcji.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->