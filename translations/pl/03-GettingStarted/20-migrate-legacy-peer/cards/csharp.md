# C# karta migracji

> Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj tej karty, aby zaktualizować uczestnika C# MCP z rewizji 2025-11-25 do
2026-07-28 za pomocą oficjalnego C# SDK 2.4.1. Obejmuje poprawkę z wersji 2.4.0 do 2.4.1
patch, bezstanowy HTTP, klientów rozpoczynających od wykrywania, przestarzałe API oraz miejsce, w którym znajduje się rozszerzenie
Tasks.

## Wybór biblioteki

- **Oficjalny SDK.** Użyj C# SDK 2.4.1 z .NET SDK 10.0.404 (środowisko uruchomieniowe 10.0.15),
  z docelowym `net10.0`. C# ma poziom Tier 1 na
  [liście SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hostowanie, wstrzykiwanie zależności i stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: serwery Streamable HTTP
    (`WithHttpTransport` i `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 jest dostępne w obu pakietach.
- **Jeden pakiet, obie rewizje.** W przeciwieństwie do Javy nie ma osobnego „nowoczesnego”
  pakietu. Wersję wybiera się za pomocą `ProtocolVersion` po stronie serwera, a
  opcji klienta.

## Od 2.4.0 do 2.4.1

[Wersja 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
została wydana 2026-12-04. To poprawka serializacji, a nie zmiana protokołu. Widok
[porównania](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
nie obejmuje kodu wykrywania ani negocjacji klienta. Trzy zmiany:

- **Zawartość z adnotacjami
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  W wersji 2.4.0 zawartość z `annotations` oraz odnośniki do zasobów z `icons`
  nie dawały się serializować. Klient otrzymywał `-32603` „Wystąpił błąd”. Wersja 2.4.1
  naprawia ten problem.
- **Właściwości o wartości null
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Domyślne opcje serializatora zapisują teraz `null` właściwości zdefiniowane przez użytkownika,
  w `structuredContent` oraz w argumentach narzędzi wysyłanych przez klientów. Typy
  protokołu nadal pomijają elementy null. Serwer Tasks zawsze zapisuje teraz `ttlMs`
  (`null` oznacza brak limitu), a klient Tasks w wersji 2.4.0 nie potrafi odczytać
  `"ttlMs": null`. Najpierw zaktualizuj klientów Tasks albo ustaw skończony limit w magazynie
  `DefaultTimeToLive`.
- **Dane multimedialne w Sampling
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Dane obrazów i dźwięku w Sampling nie są już dwukrotnie kodowane w base64.

Żadna z tych zmian nie wpływa na wywołania wykonywane przez przykłady z lekcji. Każdy# przykład w C
zbudowany przy użyciu `0 Warning(s)` i `0 Error(s)` przeszedł swój zestaw testów w obu
wersjach. Testy kontraktowe w
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) potwierdzają te dwie
poprawki. W wersji 2.4.0 kończą się niepowodzeniem z właściwego powodu:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Serwer: bezstanowy HTTP jest domyślny

`HttpServerTransportOptions.SessionMode` domyślnie używa
`HttpServerSessionMode.Stateless` od 2026-07-28 (SEP-2567). `Stateless` to
wygodna właściwość dla `SessionMode`: `Stateless = true` wybiera
`HttpServerSessionMode.Stateless`. Przykłady z lekcji ustawiają ją jawnie, aby
zamiar był widoczny:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | żądania z 2026-07-28 | `initialize` klientów |
| --- | --- | --- |
| `Stateless` (domyślnie) | Obsługiwane osobno dla każdego żądania. Bez `Mcp-Session-Id`; GET, DELETE i `/sse` są wyłączone. | Bez sesji; każde żądanie jest niezależne. |
| `Stateful` | Odrzucane z `-32022`, więc klient z dwiema ścieżkami przechodzi na starszą wersję. | Uzyskaj sesję. |
| `StatefulForInitializeClients` | Obsługiwane dla każdego żądania w tym samym punkcie końcowym. | Uzyskaj sesję. Użyj tego rozwiązania, aby stopniowo migrować klientów. |

Tryb bezstanowy nie może wysyłać żądań z serwera do klienta. Zamiast tego użyj żądań wielokrotnego
obiegu (`input_required`) ; zobacz
[lekcję 18](../../18-multi-round-trip/README.md). Opcje, które mają
sens tylko w przypadku sesji, takie jak `IdleTimeout`, `MaxIdleSessionCount`, oraz
`EventStreamStore`, są przestarzałe w trybie `MCP9006`.

`McpServerOptions.ProtocolVersion` określa, co serwer akceptuje:

- `null`: wszystkie pięć rewizji. `initialize` klienci otrzymują wersję, o którą proszą
  , albo `2025-11-25`. Klienci korzystający z wykrywania otrzymują `2026-07-28`.
- `"2026-07-28"`: serwer odrzuca `initialize`.
- Wcześniejsza wartość: serwer odrzuca metadane żądań dla wersji 2026-07-28.

## Klient: najpierw wykrywanie, potem rozwiązanie zapasowe

`McpClientOptions.ProtocolVersion` steruje negocjacją:

- **`null` (domyślna).** Klient preferuje wersję 2026-07-28 i wysyła próbne żądanie za pomocą
  `server/discover`. Jeśli próba zwróci błąd lub przekroczy limit czasu, klient przechodzi do
  `initialize` uzgadniania połączenia i obniża wersję do jednej z obsługiwanych przez serwer.
- **`"2026-07-28"`.** To jednocześnie żądana i minimalna wersja.
  Klient nigdy nie przechodzi na starszą wersję; zamiast tego zgłasza `McpException` . Każde
  żądanie zawiera `io.modelcontextprotocol/protocolVersion` w `_meta`.
- **Wcześniejsza wersja, na przykład `"2025-11-25"`.** Klient pomija próbne żądanie
  i używa `initialize`.

Próba czeka `DiscoverProbeTimeout`, domyślnie 5 sekund. Uruchamiany z opóźnieniem proces potomny
stdio, na przykład `dotnet` wczytujący bibliotekę DLL na zajętym agencie kompilacji, może nie zdążyć
na czas. Przypięty klient zgłasza wtedy błąd „Serwer nie obsługuje żądanej
wersji protokołu '2026-07-28'”, a klient bez przypiętej wersji po cichu przechodzi na
`initialize`. Zwiększ limit czasu dla peerów uruchamianych z opóźnieniem:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Stało się to podczas walidacji wersji 2.4.1. Przy jednoczesnym uruchomieniu kilku zestawów testów,
testy klienta SDK stdio z lekcji 17 i 18 zakończyły się tym błędem. Uruchom
je osobno, a oba zestawy przeszły dwa razy.

## Przestarzałe interfejsy API generują ostrzeżenia podczas kompilacji

Roots, sampling i logging korzystają z tego samego komunikatu diagnostycznego `MCP9005`. Każdy komunikat brzmi
„Funkcja *funkcja* jest przestarzała od wersji specyfikacji 2026-07-28
i może zostać usunięta w przyszłej wersji. Więcej informacji znajdziesz w SEP-2577”.
Dotyczy to następujących elementów:

- Roots: `McpClientHandlers.RootsHandler` i `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, oba `McpServer.SampleAsync`
  przeciążenia, `McpServer.AsSamplingChatClient`, a także
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Każde ostrzeżenie potraktuj jako zadanie migracyjne. Zamiast wyciszać ostrzeżenie, przenieś żądania z serwera do klienta na
żądania wieloetapowe. Jeśli musisz
zachować wywołanie dla starszych wersji, wycisz ostrzeżenie `MCP9005` wyłącznie dla tego wywołania. Inne
przestarzałe interfejsy API, na które warto zwrócić uwagę: `MCP9004` (starszy mechanizm SSE), `MCP9006` (wyłącznie sesyjne
opcje HTTP), a także `MCP9007` (`AuthorizationRedirectDelegate`; użyj
`AuthorizationCallbackHandler`). Zobacz
[listę komunikatów diagnostycznych](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Przykłady w języku C# w tym repozytorium kompilują się bez ostrzeżeń, więc żaden z nich nie
wywołuje tych interfejsów API.

## Tasks to osobny pakiet

Rozszerzenie Tasks jest dostarczane jako
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Jego pakiet zależy dokładnie od wersji `ModelContextProtocol [2.4.1]`, dlatego zaktualizuj oba
jednocześnie. Nie jest oznaczone jako eksperymentalne.

- Serwer: `WithTasks(store)` reklamuje `io.modelcontextprotocol/tasks` i
  udostępnia `tasks/get`, `tasks/update`, a także `tasks/cancel`.
- Klient: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, a także
  `CallToolWithPollingAsync`.

Dwie kwestie, które musisz rozwiązać samodzielnie:

- `InMemoryMcpTaskStore` nie wiąże zadania z jego wywołującym.
- Program `tasks/cancel` obsługi potwierdza żądanie nawet wtedy, gdy magazyn
  odmawia jego przyjęcia. Aby odmówić anulowania, magazyn musi zgłosić wyjątek.

Przykład [C# Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
pokazuje włączenie obsługi na żądanie, odpytywanie, anulowanie oraz magazyn wiążący każde zadanie z jego wywołującym.

## Uruchom go

Użyj .NET SDK 10.0.404 i Python 3.13.17. Testy Pythona korzystają wyłącznie ze
standardowej biblioteki. Każdy blok uruchamiaj z katalogu głównego repozytorium.

Bezstanowy rdzeń
([lekcja 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Wiele etapów
([lekcja 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Testy dymne modułu 03 i testy zgodności SDK: skompiluj siedem projektów wymienionych
w [przewodniku po testach .NET](../../tests/dotnet/README.md), a następnie uruchom:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

W wersji 2.4.1 oczekuj następujących wyników:

- **Kompiluje:** `0 Warning(s)` i `0 Error(s)` dla każdego projektu.
- **Test protokołu z lekcji 17:** `Ran 5 tests` i `OK`.
- **test transkrypcji z lekcji 17:** `Ran 1 test` i `OK`. Test odtwarza wszystkie
  dziewięć kroków wspólnej transkrypcji komunikacji, od
  `first-request-without-discovery` do `missing-envelope`.
- **Test protokołu z lekcji 18:** `Ran 5 tests` i `OK`.
- **Testy dymne:** trzy `PASS contract` wiersze (przypięcie protokołu, wartości nullable
  ustrukturyzowane dane wyjściowe i adnotowaną zawartość), a następnie
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** pięć `PASS` kontroli, a następnie
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Kontrole te obejmują wykrywanie, obwiednię żądania i błędy wersji,
wskazówki dotyczące pamięci podręcznej, uchwyty powiązane z wywołującym, żądania wieloetapowe oraz rozszerzenie
. Nie obejmują `subscriptions/listen` ani autoryzacji.

## Uruchom test ze starszymi wersjami

Test [C# samodzielnej weryfikacji migracji](../solution/csharp/README.md) uruchamia zamrożonych
klientów Python w [`solution/python`](../solution/python/README.md) z SDK w wersji
2.4.1. Zapisuje komunikację i potwierdza, która wersja została uruchomiona. Potrzebujesz Pythona
w wersji 3.10 lub nowszej w swoim `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Oczekuj siedmiu `PASS` kontroli, a następnie
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Uruchomienie potwierdza opisane wyżej zachowanie klienta i pokazuje szczegóły, których nie omawia w inny sposób ta
karta:

- **Każdy błąd JSON-RPC podczas sondowania powoduje powrót do trybu awaryjnego,,** w tym `-32601`,
  `-32602`, `-32000`, a także błąd uprawnień `-32010`. W przypadku stdio
  klient bez przypiętej wersji wysyła `initialize` po `-32010`. Otoczka laboratorium
  `ConnectAsync` zatrzymuje to `initialize` zanim trafi do komunikacji.
- **Błędy HTTP 401 i 403 nie powodują powrotu do trybu awaryjnego.** Pojawiają się jako
  `HttpRequestException`, a wysyłany jest tylko `server/discover` . Puste
  HTTP 400 powoduje powrót do trybu awaryjnego.
- **Po przekroczeniu limitu czasu sondowania klient wysyła `notifications/cancelled`,** a następnie `initialize`.
- **Klient z przypiętą wersją nadal sonduje,,** a potem zgłasza wyjątek `McpException` przed
  `initialize`. Po `-32010`, komunikat nadal mówi, że serwer „wygląda na to, że wymaga uzgadniania przez initialize”, dlatego sprawdź ślad, by poznać rzeczywistą przyczynę.
  rzeczywistą przyczynę.
- **Pusty wynik `{}` discover powoduje zgłoszenie wyjątku `JsonException`** zamiast przejścia
  do trybu awaryjnego.
- **Klient nie weryfikuje `structuredContent` względem `outputSchema`.**
  Zweryfikuj to samodzielnie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->