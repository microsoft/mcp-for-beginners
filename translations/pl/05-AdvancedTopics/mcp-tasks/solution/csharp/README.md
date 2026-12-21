# Zadania w C# (.NET)

Ta lekcja jest przeznaczona dla [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ten wariant korzysta z oficjalnego
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
pakietu zamiast ręcznie tworzyć rozszerzenie. Najpierw przeczytaj
[omówienie lekcji](../../README.md) najpierw. Rozwiązanie w [Pythonie](../python/README.md)
to kompletne laboratorium. Ten przykład jest krótszy. Pokazuje jawne włączanie obsługi, uchwyt zadania, odpytywanie, anulowanie oraz sposób powiązania każdego zadania z wywołującym, który je
utworzył. Każdy z nich ma
własną instancję serwera, ale obie współdzielą jeden magazyn zadań — jak dwaj zalogowani użytkownicy jednego wdrożenia. Ostatni test uruchamia ten program jako serwer stdio w procesie potomnym.

## Wymagania wstępne

| Narzędzie lub pakiet | Wersja |
| --- | --- |
| zestaw SDK .NET | 10.0.404 (cel `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks to rozszerzenie, dlatego jest dostarczane we własnym pakiecie. Podstawowy
`ModelContextProtocol` pakiet go nie zawiera.

## Pliki

| Plik | Działanie |
| --- | --- |
| `TasksReport.csproj` | Projekt i przypięte wersje pakietów. |
| `ReportTools.cs` | powolne `generate_report` narzędzie. Nie wie nic o zadaniach. |
| `OwnedTaskStore.cs` | opakowanie `IMcpTaskStore` które wiąże każde zadanie z wywołującym, który je utworzył. |
| `Program.cs` | Serwer stdio. `AddReportServer` rejestruje narzędzie i wywołuje `WithTasks(store)`. |
| `SelfTest.cs` | Pięć testów akceptacyjnych z użyciem rzeczywistego zestawu SDK, uruchamianych przez `--self-test`. |

## Uruchom autotest

W tym katalogu:

```powershell
dotnet run -- --self-test
```

Kod wyjścia wynosi `0` tylko wtedy, gdy wszystkie testy zakończą się powodzeniem. Oczekuj takich danych wyjściowych. Identyfikatory zadań
różnią się przy każdym uruchomieniu.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Pierwsze cztery testy łączą dwóch wywołujących, Alicję i Boba, za pomocą strumieni
w pamięci. Każdy wywołujący otrzymuje własną instancję serwera, ale obaj współdzielą jeden magazyn zadań
— jak dwaj zalogowani użytkownicy jednego wdrożenia. Ostatni test uruchamia ten
program jako serwer stdio w procesie potomnym.

Każdy klient przypina wersję `McpClientOptions.ProtocolVersion` do `2026-07-28`, więc serwer obsługujący tylko starszą wersję nie przejdzie testu. Nie
przechodzi on na starszą wersję.
Wersja nie jest obniżana.

## Uruchom serwer

Bez `--self-test`program działa jako serwer MCP stdio. Skieruj na niego hosta MCP:
na niego:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Dzienniki są zapisywane na stderr, ponieważ stdout przenosi komunikaty JSON-RPC.

## Jak to działa

Serwer włącza obsługę raz:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` ogłasza `io.modelcontextprotocol/tasks` rozszerzenie i
obsługuje `tasks/get`, `tasks/update`, a także `tasks/cancel`. Domyślnie każde narzędzie
może działać jako zadanie. Wywołanie staje się zadaniem tylko wtedy, gdy żądanie jawnie włącza tę opcję:

- `CallToolAsync` nie włącza tej opcji, więc wynik jest zwracany bezpośrednio wraz z
  `resultType: "complete"`.
- `CallToolAsTaskAsync` dodaje rozszerzenie do żądania. Serwer zwraca
  obiekt `CreateTaskResult` z `resultType: "task"`, identyfikatorem zadania i interwałem odpytywania, a następnie uruchamia narzędzie w tle.
  interwał odpytywania, a następnie uruchamia narzędzie w tle.
- `GetTaskAsync(taskId)` zwraca `working` aż zadanie osiągnie stan
  `completed`, `failed`lub `cancelled`. Odczekaj `PollIntervalMs` między wywołaniami.
- `CancelTaskAsync(taskId)` jedynie wyraża żądanie zatrzymania zadania. Nadal
  odpytuj serwer, aby sprawdzić końcowy stan. Zadanie, które już się zakończyło, zachowuje swój
  stan.

## Powiąż zadania z wywołującym

`InMemoryMcpTaskStore` nie śledzi, kto utworzył zadanie. Sam w sobie każdy
klient, który pozna identyfikator zadania, może je odczytać lub anulować. `OwnedTaskStore`
opakowuje współdzielony magazyn osobno dla każdego wywołującego:

- `CreateTaskAsync` zapisuje wywołującego jako właściciela.
- `GetTaskAsync` zwraca `null` w przypadku zadania innego wywołującego. Zestaw SDK następnie
  odpowiada `-32602 Unknown task`, tym samym błędem co dla nieistniejącego identyfikatora, dzięki czemu
  nikt nie może odgadywać identyfikatorów zadań innych wywołujących.
- `SetCancelledAsync` oraz `ResolveInputRequestsAsync` zgłaszają ten sam błąd
  w przypadku zadania innego wywołującego.

Odmowa anulowania musi **zgłosić wyjątek**. W zestawie SDK 2.4.1 procedura `tasks/cancel` obsługi
ignoruje `bool` który `SetCancelledAsync` zwraca. Następnie anuluje
uruchomione zadanie, jeśli działa ono w tej samej instancji serwera, a zawsze
potwierdza żądanie. Test `different caller denied` nie przechodzi, jeśli magazyn ignoruje
wywołującego lub zwraca `false` zamiast zgłosić wyjątek.

## Ograniczenia

- **Magazyn w pamięci.** Zadania nie przetrwają ponownego uruchomienia. Rozwiązanie w
  [Pythonie](../python/README.md) pokazuje trwały magazyn SQLite, który
  wznawia zadanie w nowym procesie.
- **Tożsamość wywołującego jest stałym ciągiem znaków.** stdio ma jednego lokalnego użytkownika, więc
  serwer używa `local:stdio`. W przypadku HTTP ustal wywołującego na podstawie
  uwierzytelnionej tożsamości. To powiązanie HTTP jest **NIEZWERYFIKOWANE**: ten przykład
  ani go nie implementuje, ani nie testuje.
- **Aktualizuj oba pakiety jednocześnie.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 zależy dokładnie od `ModelContextProtocol` 2.4.1 (`[2.4.1]`), dlatego przypnij
  oba pakiety do tej samej wersji. Przed aktualizacją przeczytaj
  [informacje o wydaniu](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  .
- **Najpierw zaktualizuj klientów.** Od wersji 2.4.1 wyniki Tasks zawsze zawierają
  `ttlMs`, a nieograniczony czas życia jest przesyłany jako `"ttlMs": null`. Klienci Tasks
  w wersji 2.4.0 nie potrafią odczytać tej wartości `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Ten serwer ustawia `DefaultTimeToLive` na 15 minut, więc przesyła liczbę.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->