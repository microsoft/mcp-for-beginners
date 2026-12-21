# Rozszerzenie Tasks: zwracanie zadania, a nie obietnicy

Ta lekcja jest zgodna z [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Niektóre wywołania narzędzi trwają dłużej, niż klient powinien czekać. Dzięki rozszerzeniu Tasks
serwer może odpowiedzieć `tools/call` uchwytem zadania zamiast
wyniku. Klient zapisuje ten uchwyt, rozłącza się i pyta ponownie później.
Może zapytać ponownie nawet po ponownym uruchomieniu.

Wyobraź sobie zadanie jak kwitek z przechowalni. Oddajesz płaszcz i dostajesz
kwitek zamiast czekać przy ladzie. Możesz wyjść, wrócić, mając tylko
kwitek, i zapytać, czy płaszcz jest gotowy. Kwitek nie dowodzi jednak, że
płaszcz należy do ciebie, więc pracownik nadal sprawdza, kim jesteś.

> [!IMPORTANT]
> Tasks to oficjalne **rozszerzenie**, niebędące częścią podstawowego protokołu. Przegląd
> [rozszerzeń](https://modelcontextprotocol.io/extensions/overview)
> określa je jako **Beta**, w drodze do Core (stan na 2026-12-04; strona
> nie podaje daty osiągnięcia tego etapu). Klienci i serwery używają go dopiero po
> wynegocjowaniu. Python SDK 2.3.0 nie ma wbudowanej obsługi Tasks.
> Obsługuje jedynie starsze, eksperymentalne typy z 2025-11-25. To laboratorium
> samodzielnie implementuje kontrakt przewodowy rozszerzenia, korzystając z mechanizmów rozszerzeń SDK:
> po stronie serwera: `Extension` oraz `MethodBinding` po stronie serwera, a także `ClientExtension`
> i `ResultClaim` po stronie klienta.

## Cele nauki

- Włącz obsługę `io.modelcontextprotocol/tasks` dla każdego żądania i pokaż, że
  serwer nigdy nie używa Tasks dla klienta, który nie wyraził na to zgody.
- Obsłuż oba kształty wyniku z jednego narzędzia: natychmiastowy `CallToolResult` wynik
  oraz `CreateTaskResult` zadanie z `resultType: "task"`.
- Zapisz uchwyt zadania, uruchom ponownie klienta i serwer, a następnie odpytuj ten sam
  uchwyt do zakończenia, korzystając z `tasks/get`.
- Przestrzegaj sugerowanego przez serwer `pollIntervalMs`, a jeśli serwer go nie zasugeruje, stosuj wykładnicze opóźnienie
  z losowym odchyleniem.
- Odpowiedz na żądanie danych wejściowych zgłoszone w trakcie zadania za pomocą `tasks/update`.
- Odczytuj wyniki i błędy końcowe, a `tasks/cancel` traktuj jako żądanie,
  a nie gwarancję.
- Odmów dostępu do uchwytu zadania innemu wywołującemu.
- Stosuj ogólne zasady negocjowania rozszerzeń z SEP-2133 do dowolnego
  rozszerzenia, a nie tylko Tasks.

## Wymagania wstępne

Ukończ lekcje dotyczące [żądań bezstanowych](../../03-GettingStarted/17-stateless-core/README.md),
[żądań wymagających wielu rund komunikacji](../../03-GettingStarted/18-multi-round-trip/README.md),
oraz [zaawansowanych funkcji protokołu](../mcp-protocol-features/README.md). Lekcja dotycząca
żądań wymagających wielu rund komunikacji wyjaśnia `inputRequests` oraz `inputResponses`, z których korzysta
Tasks.

| Język | Środowisko wykonawcze | Przypięta wersja SDK | Instrukcje |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Rozwiązanie w Pythonie](solution/python/README.md) |

Nie są wymagane zasoby chmurowe ani dane uwierzytelniające modelu. Demonstracja korzysta z transportu
stdio. Testy uruchamiają też serwer przez Streamable HTTP, w pamięci,
z udziałem dwóch przykładowych klientów. Zarezerwuj około 60–75 minut.

## Kiedy warto używać zadań

Kilka funkcji MCP dotyczy sytuacji „to potrwa dłużej”. Odpowiadają na różne
pytania.

| Mechanizm | Pytanie, na które odpowiada | Jak długo trwa |
| --- | --- | --- |
| Powiadomienia o postępie | „Jak przebiega to żądanie?” | Tylko dopóki strumień odpowiedzi żądania jest otwarty. Zobacz [zaawansowane funkcje protokołu](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Subskrypcje | „Powiadom mnie, gdy katalog się zmieni”. | Tylko dopóki `subscriptions/listen` strumień jest otwarty. Zobacz [subskrypcje](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | „Zapytam ponownie później”. | Serwer przechowuje stan zadania, więc przetrwa ono rozłączenie aż do wygaśnięcia TTL. |
| Klucz idempotencji lub klucz operacji | „Czy to zostało już wykonane?” | Tak długo, jak przechowuje go aplikacja. To decyzja projektowa aplikacji, a nie funkcja MCP. |

Klucz idempotencji zapobiega ponownemu wykonaniu efektu ubocznego przy ponowieniu wywołania. Identyfikator
zadania zwrócony przez narzędzie w postaci tekstu to po prostu treść zwykłego wyniku. W obu
przypadkach ogólny klient MCP nie może odpytać o rezultat, a serwer nigdy nie
zwraca `resultType: "task"`. W przypadku Tasks sam protokół definiuje
uchwyt, metodę odpytywania, wymianę danych wejściowych i stany końcowe, dzięki czemu
każdy klient obsługujący rozszerzenie może śledzić zadanie.

## Negocjowanie rozszerzenia

Do wszystkich rozszerzeń stosują się te same reguły. Strona dotycząca
[wersjonowania](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
mówi:

- Identyfikatory rozszerzeń **MUSZĄ** przestrzegać reguł nazewnictwa `_meta` kluczy, w tym mieć
  obowiązkowy prefiks. Identyfikator taki jak `tasks` samodzielnie jest nieprawidłowy.
- Jeśli jedna ze stron obsługuje rozszerzenie, a druga nie, strona obsługująca
  MUSI **albo** wrócić do zachowania podstawowego protokołu, albo odrzucić
  żądanie odpowiednim błędem.
- Rozszerzenia **POWINNY** opisywać oczekiwane zachowanie awaryjne.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) dodaje, że
prefiksem dostawcy **POWINNA** być odwrócona nazwa domeny, na przykład
`io.modelcontextprotocol` lub `com.example`. Oficjalne rozszerzenia używają prefiksu
`io.modelcontextprotocol` .

W wersji 2026-07-28 nie ma uzgadniania, więc negocjowanie odbywa się przy każdym żądaniu.
Klient deklaruje rozszerzenie w polu `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Serwer ogłasza ten sam identyfikator w `capabilities.extensions` swoim
wyniku `server/discover` . Wartość `{}` oznacza „obsługiwane, bez ustawień”.

To laboratorium opisuje zachowanie awaryjne w następujący sposób:

| Klient nie deklaruje Tasks i wywołuje... | Serwer... | Dlaczego |
| --- | --- | --- |
| `generate_report` | Uruchamia raport synchronicznie i zwraca zwykły, kompletny wynik. | Powrót do zachowania podstawowego protokołu działa, więc serwer obsługuje sytuację awaryjnie. |
| `generate_report` z `require_approval: true` | Zwraca błąd `-32021` z `data.requiredCapabilities.extensions`. | Zatwierdzenie wymagane w trakcie zadania wymaga zadania, więc serwer musi odrzucić żądanie. |
| `tasks/get`, `tasks/update`lub `tasks/cancel` | zwraca błąd `-32021`. | Specyfikacja Tasks wymaga tego w przypadku klientów, które nie zadeklarowały rozszerzenia. |

SDK wymusza również regułę prefiksu. Zdefiniowanie `Extension` podklasy
z identyfikatorem bez prefiksu powoduje zgłoszenie błędu `TypeError` natychmiast po odczytaniu przez Pythona
klasy.

## Jak działa zadanie

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

Zadanie zawsze znajduje się w jednym z pięciu stanów.

| Stan | Końcowy | Co `tasks/get` zawiera |
| --- | --- | --- |
| `working` | Nie | `pollIntervalMs` gdy serwer go zasugeruje |
| `input_required` | Nie | `inputRequests`, zawierając każde oczekujące żądanie |
| `completed` | Tak | `result`, wynik pierwotnego żądania, nawet jeśli zawiera `isError: true` |
| `failed` | Tak | `error`, błąd JSON-RPC, który zakończył zadanie |
| `cancelled` | Tak | Nic dodatkowego |

## Uruchom laboratorium

Skonfiguruj [rozwiązanie w Pythonie](solution/python/README.md), a następnie uruchom to polecenie z
`solution/python`:

```powershell
python -W error client.py
```

Klient uruchamia trzy oddzielne procesy serwera przez stdio. Wszystkie trzy korzystają z
tego samego pliku SQLite. Zobaczysz wynik podobny do tego:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| Wynik | Co pokazuje |
| --- | --- |
| `protocolVersion` | Klient i serwer używały wersji 2026-07-28. |
| `withoutExtension` | Bez wyrażenia zgody na obsługę rozszerzenia to samo narzędzie zwróciło zwykły wynik. Nie utworzono zadania. |
| `approvalWithoutExtension` | Wywołanie, którego nie można zakończyć bez zadania, zostało odrzucone za pomocą `-32021`. |
| `handle` | Po wyrażeniu zgody serwer zwrócił uchwyt zadania. Klient zapisał go i rozłączył się. |
| `input requested` | Nowy klient, komunikujący się z nowym procesem serwera, odpytał zapisany uchwyt i wykrył, że zadanie wymagało zatwierdzenia. |
| `resumed` | Po zatwierdzeniu zadanie zakończyło się, zwracając ten sam tekst raportu. |

### Odczytaj ślad komunikacji

Przebieg przez Streamable HTTP zapisano w
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Pokazuje on osiem wymian: `server/discover`, `tools/call` zwracające
zadanie, cztery `tasks/get` odpytywania, `tasks/update`i końcowe `tasks/get`.
Każde żądanie zawiera `io.modelcontextprotocol/protocolVersion: 2026-07-28`
w `_meta`. Identyfikatory zadań zastąpiono przez `<taskId>`. Oto odpytywanie, które wykrywa
zadanie oczekujące na dane wejściowe:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

W tym fragmencie pominięto kilka pól, takich jak `createdAt`, `ttlMs`,
pole `requestedSchema`obecne w żądaniu elicitation oraz pole `_meta`serwera. Zwróć uwagę, że
`tasks/get` wynik używa `resultType: "complete"`. Tylko `CreateTaskResult`
z `tools/call` używa `"task"`.

Aby sprawdzić ślad zapisany w repozytorium, uruchom `python -W error wire_trace.py --check`
z `solution/python`.

## Poznaj zasady

Zasady te pochodzą ze
[specyfikacji Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
, chyba że tabela wskazuje inaczej. Słowa kluczowe są dokładnie takie jak w specyfikacji.

| Zasada | Słowo kluczowe | Gdzie widać to w laboratorium | Źródło |
| --- | --- | --- | --- |
| Serwer zwraca `CreateTaskResult` klientowi, który nie uwzględnił rozszerzenia w tym żądaniu | **NIE MOŻE** | `intercept_tool_call` Najpierw sprawdza zadeklarowane w żądaniu rozszerzenia. | [Negocjowanie możliwości][spec-negotiation] |
| Serwer zwraca `CreateTaskResult` według własnego uznania, dla każdego żądania | **MOŻE** | `word_count` zawsze odpowiada natychmiast. `generate_report` zwraca zadanie. | [Negocjowanie możliwości][spec-negotiation] |
| Klient deklarujący rozszerzenie jest przygotowany na obsługę zarówno `CallToolResult` jak i `CreateTaskResult` | **MUSI** | `TasksClientExtension` deklaruje `resultType: "task"`. | [Negocjowanie możliwości][spec-negotiation] |
| Serwer, który nie może obsłużyć klienta bez deklaracji bez użycia zadania, zwraca `-32021` i podaje nazwę rozszerzenia | **MUSI** | `require_approval` bez zgody na rozszerzenie | [Negocjowanie możliwości][spec-negotiation] |
| `resultType` występuje `"task"` w `CreateTaskResult` i nigdy w żadnym innym wyniku | **MUSI**, **NIE MOŻE** | Uchwyty używają `"task"`. `tasks/*` wyniki używają `"complete"`. | [Wyniki polimorficzne][spec-polymorphic] |
| Serwer zwraca `CreateTaskResult` dopiero po trwałym utworzeniu zadania | **NIE MOŻE** | Wstawienie do SQLite zostaje zatwierdzone przed zwróceniem uchwytu. | [Tworzenie zadań][spec-creation] |
| Klienci przestrzegają wartości `pollIntervalMs`, która może się zmienić w trakcie zadania | **POWINNI**, **MOŻE** | `TaskClient.wait` używa najnowszego interwału: 250 ms podczas pracy, 1000 ms w oczekiwaniu na dane wejściowe. | [Odpytywanie zadań][spec-polling] |
| Klienci zapisują identyfikatory zadań, aby można było wznowić odpytywanie po ponownym uruchomieniu | **POWINNI** | `save_handle` i `load_handle` | [Odpytywanie zadań][spec-polling] |
| Dla `input_required`, `inputRequests` zawiera każde oczekujące żądanie | **MUSI** | `tasks/get` zwraca `approval-1` aż do uzyskania odpowiedzi. | [Odpytywanie zadań][spec-polling] |
| Klienci traktują każdy wpis `inputRequests` jak równoważne samodzielne żądanie | **MUSZĄ** | Domyślna polityka odpowiedzi `decline_all`odmawia obsługi wszystkiego, czego nie sprawdziła osoba. | [Żądania aktualizacji zadań][spec-update] |
| Każdy klucz `inputRequests` jest unikatowy przez cały okres istnienia zadania | **MUSI** | `approval-1` jest wysyłany raz. Klient odpowiada na każdy klucz jeden raz. | [Żądania aktualizacji zadań][spec-update] |
| Serwer potwierdza `tasks/update` pustym wynikiem i ignoruje klucze, które nie są nierozstrzygnięte | **MUST**, **SHOULD** | Nieznane i powtórzone klucze są potwierdzane, ale nie wywołują żadnego efektu. | [Żądania aktualizacji zadania][spec-update] |
| Anulowanie odbywa się za pomocą `tasks/cancel`, nigdy `notifications/cancelled` | **MUST NOT** | `TaskClient.cancel` | [Anulowanie zadania][spec-cancel] |
| Po potwierdzeniu anulowania status może pozostać `working` i może zakończyć się stanem innym niż `cancelled` | **MAY** | Działające zadanie zatrzymuje się przy następnym kroku. Zakończone zadanie pozostaje `completed`. | [Anulowanie zadania][spec-cancel] |
| `failed` nigdy nie jest używane w przypadku wyniku narzędzia z `isError: true`. Nieudane zadanie zawiera `error`, a także powinno zawierać `statusMessage` | **MUST NOT**, **MUST**, **SHOULD** | Odrzucona zgoda ma status `completed` z `isError`. Błąd renderera ma status `failed` z `-32603`. | [Błędy wykonania zadania][spec-exec-errors] |
| W przypadku Streamable HTTP klient ustawia `Mcp-Name` na `params.taskId` dla `tasks/get`, `tasks/update`, a `tasks/cancel` | **MUST** | Modele żądań ustawiają `name_param = "taskId"`, więc SDK uzupełnia nagłówek. | [Nagłówki routingu][spec-routing] |
| Nieprawidłowe lub nieznane `taskId` zwraca `-32602` | **MUST** w przypadku `tasks/get`, **SHOULD** w przypadku aktualizacji i anulowania | Wszystkie trzy metody zwracają `-32602` "Failed to retrieve task: Task not found". | [Błędy protokołu][spec-protocol-errors] |
| Klient, który nie zadeklarował rozszerzenia, a wysyła `tasks/get`, `tasks/update`lub `tasks/cancel` otrzymuje `-32021` | **MUST** | `_load` wywołania SDK `require_client_extension`. | [Błędy protokołu][spec-protocol-errors] |
| Identyfikatory zadań mają wystarczającą entropię, by osoba trzecia nie mogła ich odgadnąć | **MUST** | `secrets.token_urlsafe(32)` | [Zagadnienia bezpieczeństwa][spec-security] |
| Serwer uwierzytelnia i autoryzuje każde żądanie dotyczące zadania | **MUST** | Każde zadanie jest przechowywane wraz z informacją o właścicielu i wczytywane wyłącznie dla tego właściciela. | [Zagadnienia bezpieczeństwa][spec-security] |
| Po upływie TTL serwer może oznaczyć zadanie jako `failed` i usunąć je | **MAY** | Laboratorium usuwa wygasłe zadanie i zwraca `-32602` "Task has expired". | [Odpytywanie o zadanie][spec-polling] |
| W przypadku HTTP serwer odrzuca `Mcp-Name` nagłówek, który nie pasuje do treści żądania, zwracając HTTP 400, i `-32020` | **MUST** (podstawowa) | `check_routing_header` | [Walidacja serwera Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Ćwiczenia w tym laboratorium

Te wybory nie są wymaganiami specyfikacji. To praktyki inżynierskie, które
sprawiają, że laboratorium jest bezpieczniejsze lub łatwiejsze do wykonania.

- **Ten sam błąd dla zadania innego wywołującego.** Specyfikacja wymaga
  sprawdzenia autoryzacji przy każdym żądaniu dotyczącym zadania, ale nie określa błędu dla
  niewłaściwego wywołującego. Laboratorium zwraca ten sam błąd `-32602` "Task not found" co w przypadku
  brakującego zadania, aby wywołujący nie mógł dowiedzieć się, czy zadanie innej osoby
  istnieje.
- **Wykładnicze opóźnienie z losowym odchyleniem.** Gdy serwer sugeruje interwał, klient
  czeka przez ten czas plus losowe odchylenie wynoszące do 10%, co rozkłada obciążenie między wielu
  klientów. Bez sugestii opóźnienie zwiększa się od 1 sekundy do maksymalnie 30
  sekund.
- **`Mcp-Name` walidację dla `tasks/*`.** Tabela nagłówków podstawowego protokołu wymienia
  `Mcp-Name` wyłącznie dla `tools/call`, `resources/read`, oraz `prompts/get`, a
  SDK sprawdza tylko te metody. Ponieważ specyfikacja Tasks wymaga od klientów
  wysyłania `Mcp-Name` w celu routingu, laboratorium stosuje regułę walidacji serwera z podstawowego protokołu
  również do `tasks/*` , dzięki czemu router i serwer nigdy nie różnią się co do tego,
  którego zadania dotyczy żądanie.
- **Leniwy proces roboczy.** Symulowany raport przesuwa się o jeden krok za każdym razem, gdy
  zadanie jest wczytywane, na podstawie zegara. Dzięki temu testy są deterministyczne.
  Rzeczywisty serwer wykonuje pracę w tle lub w kolejce.
- **Przechowywanie w SQLite.** SQLite wystarcza, by wykazać, że zadanie przetrwa
  restart. Wdrożenie obejmujące kilka instancji serwera wymaga współdzielonego magazynu
  lub routingu według `Mcp-Name` do instancji, w której przechowywane jest zadanie.
- **Lokalny podmiot w przypadku stdio.** Stdio nie obsługuje uwierzytelniania, więc każde
  zadanie stdio należy do lokalnego użytkownika. W przypadku HTTP zadania należą do
  uwierzytelnionego wywołującego.
- **Stałe tokeny demonstracyjne.** Testy HTTP akceptują `alice-token` i
  `bob-token`. Rzeczywisty serwer weryfikuje tokeny wystawione przez
  serwer autoryzacji.

> [!WARNING]
> Identyfikator zadania nie jest dowodem, że wywołujący może zobaczyć to zadanie. Specyfikacja
> pozwala serwerowi traktować identyfikatory zadań jako tokeny okaziciela dla przechowywanego stanu, ale
> nadal wymaga sprawdzenia uwierzytelnienia i autoryzacji przy każdym żądaniu
> dotyczącym zadania. Powiąż każde zadanie z wywołującym, który je utworzył.

## Poznaj serwer

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) definiuje jedną klasę rozszerzenia.
`intercept_tool_call` jest uruchamiane przed standardową obsługą narzędzi przez SDK, dzięki czemu może
wybrać postać wyniku:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` rejestruje `tasks/get`, `tasks/update`, a `tasks/cancel` jako
`MethodBinding` obiekty, które SDK udostępnia wyłącznie w wersji protokołu
2026-07-28. Każda metoda zadania wczytuje zadanie w ten sam sposób, w następującej kolejności:

1. Sprawdź, czy `Mcp-Name` jest zgodne z `params.taskId` w przypadku HTTP.
2. Sprawdź, czy to żądanie zadeklarowało rozszerzenie.
3. Wczytaj zadanie wyłącznie dla wywołującego, który jest jego właścicielem.
4. Usuń zadanie i zwróć błąd, jeśli upłynął jego TTL.
5. Przesuń symulowaną pracę do bieżącego czasu.

`tasks/cancel` rejestruje jedynie zamiar. Działające zadanie zatrzymuje się przy następnej
granicy kroku. Zadanie oczekujące na dane wejściowe nie ma pracy w toku, więc zostaje
anulowane natychmiast. Zadanie, które już się zakończyło, zachowuje swój stan końcowy.

Laboratorium nie implementuje `tasks/result` ani `tasks/list`. Należą one do
starszego eksperymentalnego API zadań i nie występują w tym rozszerzeniu.

## Poznaj klienta

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) oferuje dwa sposoby korzystania z zadania.

- **Przezroczysty.** `TasksClientExtension` deklaruje rozszerzenie i żąda
  wyników za pomocą `resultType: "task"`. `Client.call_tool` a następnie odpytuje zadanie
  za Ciebie i zwraca końcowy `CallToolResult`, dzięki czemu Twój kod wygląda tak samo
  jak wywołanie, które nie korzystało z zadania.
- **Jawny.** `session.call_tool(..., allow_claimed=True)` zwraca surowy
  uchwyt. Zapisz go, a później przekaż do `TaskClient.wait`, które odpytuje, odpowiada
  raz na każde żądanie danych wejściowych i zwraca stan końcowy.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` przekształca zadanie końcowe w to, co `tools/call` zwróciłoby
. Zgłasza `MCPError` dla `failed` i `TaskCancelledError` dla
`cancelled`.

> [!NOTE]
> Wersja demonstracyjna automatycznie zatwierdza żądanie danych wejściowych, aby mogła działać bez
> Twojego udziału. W rzeczywistym hoście pokaż żądanie elicitation użytkownikowi, tak jak w przypadku
> bezpośredniego `elicitation/create` żądania. Zadanie nie jest kanałem o wyższym poziomie zaufania.

## Zweryfikuj działanie

W katalogu [`solution/python`](solution/python/README.md), uruchom 21 testów w
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Większość testów sprawdza również przypadek negatywny, dzięki czemu w razie
błędu zachowania testy nie przechodzą z właściwego powodu.

| Test | Co potwierdza |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Bez opt-in wywołanie zwraca kompletny wynik, a magazyn zadań pozostaje pusty. To samo wywołanie z opt-in tworzy jedno zadanie. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, a `tasks/cancel` wykonane przez klienta, który nie zadeklarował rozszerzenia, zwracają `-32021` i wskazują rozszerzenie. Odrzucone anulowanie nie wywołuje żadnego efektu. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Wywołanie, którego nie można wykonać bez zadania, zostaje odrzucone i nie tworzy się żadne zadanie. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` reklamuje rozszerzenie w wersji 2026-07-28. Identyfikator bez prefiksu jest odrzucany. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Klient z włączoną opcją opt-in otrzymuje natychmiastowy wynik z `word_count` i zadanie z `generate_report`. Nieprawidłowe argumenty zwracają błąd narzędzia, a nie zadanie. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` zwraca końcowy wynik zadania. |
| `test_task_survives_client_and_server_restart` | Nowy serwer i nowy klient korzystający z tego samego pliku SQLite wznawiają zapisany uchwyt i doprowadzają zadanie do końca. Zapisany uchwyt nie zawiera informacji o właścicielu. Pusty magazyn zwraca "Task not found". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Przy wyłączonym losowym odchyleniu i fałszywym zegarze klient czeka dokładnie przez sugerowane interwały (250 ms, a następnie 1000 ms podczas oczekiwania na dane wejściowe). Każde żądanie `tasks/*` zawiera identyfikator zadania w `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Praktyka: losowe odchylenie jedynie wydłuża czas i nie przekracza 10%. Bez sugestii opóźnienie podwaja się aż do 30 sekund. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Nieprawidłowy lub brakujący nagłówek `Mcp-Name` zwraca HTTP 400 i `-32020`. Prawidłowy nagłówek zwraca zadanie. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` odpowiada na `approval-1`, po czym zadanie wznawia działanie i kończy się. Nieznane i powtórzone klucze są ignorowane. |
| `test_declined_input_completes_with_tool_error_not_failed` | Odrzucona zgoda kończy się statusem `completed` z `isError: true`, a nie `failed`. |
| `test_completed_task_carries_the_tool_result` | Zakończone zadanie zawiera wynik narzędzia. Działające zadanie nie ma jeszcze wyniku. |
| `test_failed_task_carries_the_json_rpc_error` | Nieudane zadanie zawiera `-32603` i komunikat o statusie. `final_result` zgłasza ten błąd. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Po potwierdzeniu anulowania zadanie nadal ma status `working`. Zostaje anulowane `cancelled` dopiero przy następnym kroku. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Anulowanie zakończonego zadania pozostawia je w stanie `completed`. Zadanie oczekujące na dane wejściowe zostaje anulowane natychmiast. |
| `test_different_principal_is_denied_the_handle` | Inny wywołujący, dysponujący prawidłowym identyfikatorem zadania, otrzymuje "Task not found" ze wszystkich trzech metod zadania. Zadanie właściciela nadal się kończy. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Nieznane i wygasłe identyfikatory zadań zwracają `-32602`, a wygasłe zadanie jest usuwane. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Zapisany ślad pokazuje, że w każdym żądaniu wysłano 2026-07-28. Wykrywana jest niezgodna wersja lub brak `Mcp-Name` . |
| `test_fresh_capture_matches_the_committed_trace` | Nowy zapisany ślad jest zgodny z zapisanym śladem referencyjnym. |
| `test_documented_client_resumes_in_new_processes` | `client.py` uruchamia się w rzeczywistych podprocesach, wyświetla pokazany wcześniej raport i usuwa swój katalog stanu. |

## Rozwiązywanie problemów

| Objaw | Przyczyna i rozwiązanie |
| --- | --- |
| `-32021` "Client did not declare required extension" | Żądanie nie zadeklarowało `io.modelcontextprotocol/tasks`. Przekaż `extensions=[TasksClientExtension()]` do `Client`. Deklarację dodaje się do każdego żądania osobno, więc każde żądanie dotyczące zadania musi ją zawierać. |
| `-32602` "Failed to retrieve task: Task not found" | Identyfikator jest nieprawidłowy, zadanie należy do innego wywołującego albo serwer został uruchomiony z innym `--db` plikiem. |
| `-32602` "Failed to retrieve task: Task has expired" | Upłynął 15-minutowy TTL zadania. Rozpocznij nowe zadanie. |
| HTTP 400 z `-32020` | `Mcp-Name` niezgodnym z `params.taskId`. Wysyłaj modele żądań dotyczących zadań z `client.py`, które automatycznie ustawiają nagłówek. |
| `UnexpectedClaimedResult` | Wywołano `session.call_tool` dla wyniku zadania bez `allow_claimed=True`. Użyj `Client.call_tool`, albo przekaż `allow_claimed=True` i samodzielnie obsłuż uchwyt. |
| `test_fresh_capture_matches_the_committed_trace` kończy się niepowodzeniem po aktualizacji SDK | Wygeneruj go ponownie za pomocą `python -W error wire_trace.py` i przejrzyj różnice. |

## Co to zastępuje

Specyfikacja z 2025-11-25 zawierała eksperymentalne
[narzędzie Tasks](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
w protokole podstawowym. Używało `task` jako parametru żądania oraz blokującej
`tasks/result` metody, a także `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) przeniosło
zadania do tego rozszerzenia i zmieniło projekt:

- Serwer decyduje dla każdego żądania, czy zwrócić zadanie. Klient jedynie
  deklaruje, że potrafi je obsłużyć.
- `tasks/get` zwraca wynik końcowy bezpośrednio, więc nie ma `tasks/result`.
- Nie ma `tasks/list`, więc jeden wywołujący nie może odkryć zadań należących do innego
  wywołującego.
- Dane wejściowe przekazywane w trakcie zadania używają `inputRequests` oraz `tasks/update`, tych samych struktur
  co żądania wymagające wielu rund komunikacji.

To rozszerzenie nie jest zgodne na poziomie protokołu z wersją eksperymentalną. Nie
kopiuj starszych `tasks/result` ani `tasks/list` przykładów do aktualnej
implementacji. Serwer w tym laboratorium odpowiada na obie metody komunikatem `-32601` Metoda
nie znaleziona.

To laboratorium jest praktycznym uzupełnieniem akapitu o Tasks w
[zaawansowanych funkcjach protokołu](../mcp-protocol-features/README.md#logging-and-extensions),
który celowo nie reklamuje Tasks. Informacje o innych rozszerzeniach Beta znajdziesz w sekcji
[Rozszerzenia Beta](../mcp-beta-extensions/README.md).

## Ograniczenia

Te elementy nie były testowane. Traktuj je jako **NIEZWERYFIKOWANE**.

- Inne języki. Opisano tu tylko rozwiązanie w Pythonie.
- Prawdziwe OAuth, TLS i nasłuchujące połączeń sieciowych. Testy HTTP używają transportu
  ASGI działającego w pamięci i stałych tokenów demonstracyjnych.
- `notifications/tasks` za pomocą `subscriptions/listen`. Serwer **MOŻE** wysyłać
  w ten sposób aktualizacje stanu zadania, ale w tym laboratorium używane jest wyłącznie odpytywanie.
- Ograniczanie po stronie serwera liczby żądań klientów odpytujących częściej niż
  `pollIntervalMs`.
- Routing według `Mcp-Name` w kilku instancjach serwera.
- Odpowiedzi `-32601` dla `tasks/result` i `tasks/list` sprawdzono
  za pomocą ręcznie wysłanego żądania, a nie testu.

## Pochodzenie źródeł

- [Omówienie rozszerzenia Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  oraz [omówienie rozszerzeń](https://modelcontextprotocol.io/extensions/overview),
  które określa etap Beta. Etapy zdefiniowano w
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Specyfikacja i schemat Tasks, przypięte do `modelcontextprotocol/ext-tasks`
  commita `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  oraz
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: rozszerzenie Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  i [SEP-2133: rozszerzenia](https://modelcontextprotocol.io/seps/2133-extensions).
- Strony Core z 2026-07-28:
  [negocjowanie rozszerzeń](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [kody błędów](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  oraz [walidacja serwera Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (zainstalowanego pakietu wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` obsługa),
  `mcp/server/request_state.py` (`authenticated_principal`)oraz
  `mcp_types/_types.py` (typy zadań dostępne wyłącznie w wersji 2025-11-25).

Wróć do [ścieżki nauki modułu](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->