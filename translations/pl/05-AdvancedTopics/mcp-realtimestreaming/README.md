# Przetwarzanie danych w czasie rzeczywistym przez MCP

> Ta lekcja jest przeznaczona dla [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Przykłady do uruchomienia używają Pythona **3.13.17** oraz `mcp` **2.3.0** z
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etap 5 · Zaawansowany · Szacowany czas: 60–120 minut**, bez konfiguracji, pobierania
i udostępniania zasobów w chmurze. Ukończ [Moduł 09](../../09-CaseStudy/README.md)
i przygotuj [lokalne środowisko testowe](../README.md#run-and-validate).
Broker to usługa, która odbiera zdarzenia i rozsyła je między aplikacjami.
Subskrypcja Pulsar określa, w jaki sposób konsumenci współdzielą wiadomości i potwierdzają ich odbiór.
Zdarzenia wysyłane przez serwer (SSE) to sposób, w jaki serwer wysyła zdarzenia przez HTTP.

## Cele nauki

- Rozróżniać strumieniowanie danych brokera od strumieniowania odpowiedzi MCP.
- Przetwarzać ograniczoną partię zdarzeń z postępem przypisanym do żądania.
- Stosować zasady kontroli przepływu, anulowania, kolejności i odtwarzania.
- Wybierać między uchwytem zadania, subskrypcją a postępem żądania oraz
  radzić sobie z awarią każdego z nich.
- Projektować integrację Kafka//Pulsar za interoperacyjnym punktem końcowym MCP.

## Uruchom przykład

Zacznij od `stream_observations` w pliku
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Przetwarza od 1 do 10
syntetycznych obserwacji, zgłasza postęp po każdej z nich i zwraca końcowy
ustrukturyzowany wynik. Wartości syntetyczne są jawnymi danymi testowymi, a nie
rozwiązaniem awaryjnym w środowisku produkcyjnym na wypadek awarii brokera.

Z poziomu `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Test wywołuje oficjalny SDK, sprawdza kolejność obserwacji i trzy
aktualizacje postępu oraz weryfikuje końcowy `resultType: "complete"`.
W wynikach klienta poszukaj wyniku zawierającego trzy obserwacje z
wartościami sekwencji `0`, `1`oraz `2`. Jeśli import Pythona się nie powiedzie, aktywuj
środowisko z konfiguracji [modułu](../README.md#run-and-validate).
Adapter [kolejki](../../../../05-AdvancedTopics/samples/queue_transport.py) demonstruje ograniczone
jednowiadomościowe kolejki i deterministyczne zamykanie transportu.

## Trzy różne strumienie

| Strumień | Przeznaczenie | Czas życia |
| --- | --- | --- |
| Temat brokera | Trwałe zdarzenia i punkty kontrolne | Niezależny od MCP |
| Odpowiedź narzędzia/postęp | Raportowanie pracy jednej operacji | To żądanie |
| `subscriptions/listen` | Powiadomienia o zmianach wymagające subskrypcji | Jeden strumień POST |

Nie wysyłaj dowolnych danych telemetrycznych jako powiadomień MCP o zmianach zasobów ani nie
utrzymuj żądania narzędzia otwartego w nieskończoność jako ogólnej subskrypcji brokera. Udostępniaj ograniczone
zapytania, migawki lub uchwyty kursora tworzone przez serwer, odpowiednie dla
aplikacji. Uchwyty muszą wygasać, można je unieważniać, a każde użycie musi być autoryzowane.

MCP nie ma inicjalizacji obejmującej całe połączenie ani sesji protokołu. Uszkodzony
strumień odpowiedzi powoduje utratę żądania będącego w toku; bieżący Streamable HTTP nie
wznawia strumienia za pomocą identyfikatorów zdarzeń SSE ani `Last-Event-ID`. Kursor aplikacji może
umożliwiać celowe odtwarzanie, ale nie zapewnia wznawiania transportu.

## Zapytaj ponownie później, powiedz mi, gdy coś się zmieni, albo powiedz, jak idzie

Gdy klient nie może po prostu poczekać na odpowiedź, zadaje jedno z trzech
pytań. MCP 2026-07-28 odpowiada na każde z nich innym mechanizmem, a każdy
z nich działa inaczej w razie awarii. Wybieraj na podstawie zadanego pytania, a nie słowa
„strumieniowanie”:

| Wzorzec | Mechanizm MCP | Używany strumień | Kto go rozpoczyna | Co dzieje się w razie awarii | Co klient robi dalej | Laboratorium |
| --- | --- | --- | --- | --- | --- | --- |
| **Zapytaj ponownie później** | Rozszerzenie Tasks, `io.modelcontextprotocol/tasks`. Jest to rozszerzenie Beta, które trzeba jawnie włączyć, a nie część podstawowego protokołu. Wywołanie zwraca uchwyt zadania; następnie używa się `tasks/get`, `tasks/update`, a także `tasks/cancel`. | Żaden nie jest utrzymywany otwarty. Każde sprawdzenie to krótkie żądanie z własną odpowiedzią. | Klient deklaruje rozszerzenie. Serwer decyduje dla każdego żądania, czy zwrócić uchwyt. | Wywołanie innego klienta `tasks/get` otrzymuje `-32602`. `tasks/cancel` jest potwierdzane, gdy zadanie nadal jest `working`. | Zachowaj identyfikator zadania w trwałym magazynie i odpytuj `pollIntervalMs` aż zadanie osiągnie stan końcowy. | [Laboratorium Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Powiedz mi, gdy katalog się zmieni** | Podstawowy protokół `subscriptions/listen`, z filtrami, takimi jak `toolsListChanged` lub `resourceSubscriptions`, potwierdzeniem i powiadomieniami oznaczonymi identyfikatorem subskrypcji. | Własny, długotrwały strumień odpowiedzi żądania nasłuchującego. | Klient, określając typy powiadomień, których chce otrzymywać. | Strumień kończy się bez `subscriptions/listen` wyniku. Zmiana wprowadzona podczas przerwy nie zostaje odtworzona. | Rozpocznij nasłuchiwanie ponownie z nowym identyfikatorem żądania, poczekaj na nowe potwierdzenie, a następnie ponownie odczytaj potrzebne dane. | [Laboratorium subskrypcji](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Powiedz mi, jak przebiega to żądanie** | Podstawowy protokół `notifications/progress`, powiązany z `progressToken` wysłanym przez żądanie w `_meta`. | Strumień odpowiedzi tego jednego żądania. | Klient, wysyłając `progressToken`. Serwer decyduje, czy raportować postęp. | Odpowiedź zostaje utracona po osiągnięciu postępu 2 z 2. Nic nie wznawia strumienia ani nie dostarcza odpowiedzi ponownie. | Odczytaj ponownie, aby poznać wynik, albo wyślij nowe żądanie z nowym identyfikatorem żądania. W przypadku zapisu wyślij klucz operacji. | [Laboratorium subskrypcji, strumień wywołań](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Można używać ich razem. Laboratorium subskrypcji utrzymuje otwarty strumień nasłuchiwania
podczas wywoływania narzędzia zgłaszającego postęp, a klient rozróżnia te dwa elementy
za pomocą `subscriptionId` i `progressToken`.

### Rejestrowanie i sprawdzanie śladów

Każdy ślad awarii poniżej pochodzi z rzeczywistego uruchomienia kodu serwera używanego w laboratoriach,
a nie z ręcznie napisanego przykładu. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) uruchamia
każdy scenariusz w oddzielnym procesie Pythona, rejestruje każdą wiadomość i wprowadza
jedną awarię. Wykonaj polecenie `05-AdvancedTopics/mcp-realtimestreaming/traces`, aby uruchomić:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` ponownie uruchamia oba laboratoria i porównuje świeży zapis z zapisanymi
danymi testowymi. Wyświetla `Checked 3 fixtures: a fresh capture of each lab matches.`
Uruchom skrypt bez `--check` , aby po zmianie laboratorium ponownie zapisać dane testowe.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) odczytuje wyłącznie zapisane dane testowe, więc
nie wymaga sieci. Kończy działanie komunikatami `Ran 19 tests` oraz `OK`, a każdy test jest
nazwany zgodnie z twierdzeniem, które sprawdza, na przykład
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Każdy fragment skrócono do jednego wiersza na wiadomość:

- `->` oznacza kierunek klient-serwer, `<-` oznacza kierunek serwer-klient, a `XX` to wiadomość serwera
  odrzucona przez przekaźnik testowy.
- `#` wiersze pokazują, co zobaczyła aplikacja klienta lub jaki krok wykonało laboratorium.
- We fragmentach pominięto `jsonrpc`, przypisaną do żądania `_meta` (wersję protokołu,
  informacje i możliwości klienta), wskazówki pamięci podręcznej, TTL, znaczniki czasu zadań,
  `isError: false`, zawartość `type`i `uri` oraz `mimeType` w wynikach odczytu. Pominięto też wymiany
  i `server/discover` . Zachowano `tools/list`
  oraz identyfikator subskrypcji. Dane testowe `progressToken` zawierają wszystkie wiadomości, a
  sprawdza każdy wiersz fragmentu w odniesieniu do nich. `test_readme_excerpts_come_from_the_fixtures`
  i

### Ślad awarii: zapytaj ponownie później

Źródło: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
zapisane z [laboratorium Tasks w Pythonie](../mcp-tasks/solution/python/README.md)
przez Streamable HTTP w pamięci. Każda para `->` i `<-` składa się z jednego żądania POST i jego
odpowiedzi HTTP. Alice i Bob to oddzielni klienci z własnymi tokenami bearer,
więc każde z nich zaczyna od identyfikatora żądania 1, a `server/discover`. `<taskId>`
zastępuje losowy identyfikator zadania; plik z danymi testowymi nigdy nie zapisuje nagłówka `Authorization`
.

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**Co pokazuje:** uchwyt zadania nie jest poświadczeniem, a potwierdzenie anulowania
nie oznacza końca pracy. Żądanie Boba zostaje odrzucone, a zadanie Alice pozostaje w stanie
aż późniejsze sprawdzenie wykaże `working` W odpowiedzi `cancelled`.

typu `tasks/get` , `resultType: "complete"` opisuje samą odpowiedź,
natomiast `status` opisuje zadanie. Te reguły pochodzą ze specyfikacji
[Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Anulowanie zadania](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  „W przypadku powodzenia serwer **MUSI** potwierdzić żądanie pustym
  wynikiem”. Obserwowalny stan zadania "**MOŻE** pozostać `working` (lub przyjąć inny
  stan nieterminalny) po potwierdzeniu”. „Anulowanie jest
  **kooperatywne**: . Żądanie sygnalizuje zamiar, a serwer decyduje, czy
  i kiedy go uwzględnić”.
- [Uwagi dotyczące bezpieczeństwa](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  „Serwery **MUSZĄ** przeprowadzać uwierzytelnianie i kontrolę autoryzacji przy każdym żądaniu
  związanym z zadaniem, aby upewnić się, że klient ma uprawnienia do dostępu do
  zadania”.
- [Odpytywanie o zadanie](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  „Klienci **POWINNI** zapisywać identyfikatory zadań w trwałym magazynie, aby odpytywanie można było
  wznowić po awarii lub ponownym uruchomieniu”.

W przypadku nieprawidłowego lub nieistniejącego `taskId`, sekcja specyfikacji dotycząca
[błędów protokołu](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
mówi: „Serwery **MUSZĄ** zwracać ten błąd dla `tasks/get`”, czyli `-32602`.
Specyfikacja nie określa błędu dla zadania innego klienta. Zwrócenie tego samego
`-32602` to praktyka
[stosowana w laboratorium](../mcp-tasks/README.md#practice-in-this-lab), dzięki której klient nie może
ustalić, czy istnieje zadanie innego użytkownika. Specyfikacja pozwala też klientowi przerwać
odpytywanie po wywołaniu `tasks/cancel`. Jeśli wynik jest dla ciebie ważny, kontynuuj
odpytywanie: praca może nadal zakończyć się jako `completed`.

### Ślad awarii: powiedz mi, gdy katalog się zmieni

Źródło:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
zapisane z [laboratorium subskrypcji](../../03-GettingStarted/19-subscriptions/README.md)
przez strumienie w pamięci oficjalnego SDK, które przenoszą te same wiadomości co
stdio. `A`, `writer`, a `B` to trzy połączenia klientów z jednym serwerem i
jedną tablicą. Identyfikatory żądań pochodzą z SDK i niczego nie zamaskowano.

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Co pokazuje:** nowy strumień nasłuchiwania otrzymuje nowy identyfikator i nowe
potwierdzenie, ale nie otrzymuje pominiętej zmiany. Klient dowiaduje się o niej
`Missed during disconnect` wyłącznie przez ponowny odczyt tablicy, której wersja zmieniła się z
0 na 1.

Te reguły pochodzą ze strony
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Potwierdzenie](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  „Serwer **MUSI** wysłać `notifications/subscriptions/acknowledged` jako
  pierwszą wiadomość zawierającą identyfikator subskrypcji w `_meta` w ramach
  `io.modelcontextprotocol/subscriptionId`".
- [Prawidłowe zamknięcie](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  transport, który zamyka się bez wyniku końcowego, „wskazuje na
  nieoczekiwane rozłączenie, które klient **MOŻE** potraktować jako sygnał do
  ponownego połączenia”. W przypadku stdio „klient **MUSI** ponownie wysłać `subscriptions/listen` , aby
  odtworzyć subskrypcje — serwer nie zachowuje ich stanu
  między ponownymi połączeniami”.

Na nowym strumieniu pominięta zmiana nie zostaje dostarczona ponownie, dlatego ponowny odczyt po
nowym potwierdzeniu pozwala klientowi nadrobić zaległości. Laboratorium subskrybuje aktualizacje jednego
zasobu. Filtry `toolsListChanged`, `promptsListChanged`, a
`resourcesListChanged` filtry używają tego samego strumienia nasłuchiwania, potwierdzenia i mechanizmu
odzyskiwania, ale ten ślad ich nie sprawdza.

### Ślad awarii: powiedz mi, jak przebiega to żądanie

Źródło: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
zapisane z laboratorium subskrypcji dla `import_tasks` oraz `add_task` narzędzi przez
te same strumienie w pamięci. Połączenie `C` ma już otwarty strumień nasłuchiwania
`listen-1` . Przekaźnik odrzuca dwie odpowiedzi: `import_tasks` wynik po
obu powiadomieniach o postępie oraz odpowiedź na żądanie z kluczem `add_task`. Jednosekundowy limit czasu SDK
zgłasza następnie `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Co pokazuje:** postęp osiągnął 2 z 2, ale odpowiedź nigdy nie dotarła, więc
postęp informował klienta, że prace trwają, a nie o tym, jak się zakończyły. Klient
poznaje wynik importu, odczytując go, i ponawia zapis jako nowe żądanie
(ID 4, nie 3) z tym samym kluczem operacji, którego serwer nie stosuje
dwukrotnie.

Te zasady pochodzą ze specyfikacji:

- [Dziennik zmian, istotna zmiana 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Powiadomienia ograniczone do żądania, takie jak `notifications/progress` oraz
  `notifications/message` nadal są przesyłane strumieniem odpowiedzi
  żądania, którego dotyczą, a nie `subscriptions/listen` strumieniem”.
- [Dziennik zmian, istotna zmiana 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Przerwany strumień odpowiedzi powoduje utratę żądania będącego w toku; klienci **MUST**
  muszą wysłać je ponownie jako nowe żądanie z nowym identyfikatorem żądania”.
- [Postęp](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  „Powiadomienia o postępie **MUST** muszą ustać po zakończeniu”.
- [Anulowanie](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  w stdio: „Klient **MUST** wysłać `notifications/cancelled`
  powiadomienie odwołujące się do identyfikatora żądania”. W przypadku Streamable HTTP „zamknięcie strumienia odpowiedzi
  SSE jest sygnałem anulowania”.

W tych strumieniach działających w pamięci, podobnie jak w stdio, aktualizacja nasłuchiwania i powiadomienia o postępie
dzielą jeden kanał; `subscriptionId` i `progressToken` należy je rozdzielić. W przypadku
Streamable HTTP powiadomienia o postępie byłyby przesyłane `tools/call` własnym strumieniem SSE żądania POST
odpowiedzi. `-32001` to kod limitu czasu zestawu Python SDK, a nie błąd specyfikacji:
w dzienniku zmian pozostawiono `-32000` do `-32019` zdefiniowania przez implementację. Argument
`operation_key` jest praktyką inżynierską laboratorium, a nie funkcją protokołu
zobacz [dodatki zwiększające niezawodność](../../08-BestPractices/reliability-sidecars/README.md).

## Podłącz Kafka lub Pulsar za narzędziem

Pozostaw standardowy serwer MCP jako publiczny interfejs i użyj wewnętrznie brokera. W przypadku Kafka zdefiniuj autoryzację
tematu/partycji
własność grupy konsumentów, zatwierdzanie offsetów i obsługę duplikatów. W przypadku Pulsar zdefiniuj
typ subskrypcji, potwierdzenia, negatywne potwierdzenia oraz
zasady ponownego dostarczania. Nie używaj podanego przez model tematu ani subskrypcji, aby ominąć
listę dozwolonych.

Ogranicz rozmiar kolejek wewnętrznych i stosuj kontrolę przepływu zamiast nieograniczonego zużycia pamięci.
Przekazuj limity czasu i anulowanie, a podczas sprzątania cyklu życia zamykaj konsumentów.
Oddziel potwierdzenie odbioru od pomyślnego przetworzenia.
Zapisuj bezpieczny punkt kontrolny dopiero po spełnieniu niezmiennika aplikacji.
Ani MCP, ani broker nie gwarantują automatycznie dokładnie jednokrotnego wykonania efektu ubocznego.

W przypadku IoT korzystaj z czasu zdarzenia i uwzględniaj opóźnione odczyty. W przypadku decyzji finansowych lub operacyjnych
nie utożsamiaj niskiego opóźnienia z poprawnością; określ zasady dotyczące nieaktualnych danych i
zdarzeń poza kolejnością. W analityce oddziel obciążenia związane z odtwarzaniem/i uzupełnianiem danych od
żądań interaktywnych oraz chroń wspólne limity.

## Sprawdzenie i dowody dotyczące ograniczeń

Zastąp producenta syntetycznych obserwacji kontrolowanym przez siebie brokerem, zachowując
ograniczony interfejs narzędzia. Przetestuj duplikaty i zdarzenia poza kolejnością, awarię konsumenta,
wygasły kursor, anulowanie i zapełnioną kolejkę wewnętrzną. Zmierz
zarówno całkowity wiek zdarzeń, jak i opóźnienie żądań.

Lokalny przykład pokazuje granicę MCP; nie potwierdza działania
Kafka/ani łączności z Pulsar, trwałego odtwarzania, wdrożenia w chmurze, przepustowości ani
kompletnej platformy przetwarzania zdarzeń. Przetestuj te elementy z udostępnionymi brokerami.

Ślady awarii wykorzystują transporty działające w pamięci i fikcyjny zegar. Nie pokazują
rzeczywistego przerwania połączenia sieciowego, przerwania strumienia odpowiedzi Streamable HTTP w trakcie
przesyłania postępu ani laboratorium C# Tasks.

## Sprawdź i podsumuj

Czy strumień postępu z pojedynczego wywołania narzędzia jest trwałą subskrypcją brokera?
Nie. Jest powiązany z tym żądaniem; trwałe odtwarzanie i punkty kontrolne to odrębne
kwestie dotyczące aplikacji i brokera. Lokalny przykład przetwarza ograniczoną
syntetyczną partię, a nie zdarzenia na żywo.

Serwer potwierdził `tasks/cancel`. Czy prace zostały zakończone? Nie
koniecznie. Anulowanie jest kooperacyjne, więc nadal sprawdzaj stan, jeśli wynik
ma znaczenie. A jeśli strumień nasłuchiwania zostanie przerwany, uruchom nasłuchiwanie ponownie i ponownie odczytaj dane: nowy
strumień nie odtworzy tego, co zostało pominięte.

## Co dalej

**Poprzednia:** [wyszukiwanie w sieci](../web-search-mcp/README.md) ·
**Następna:** [wyszukiwanie w sieci w czasie rzeczywistym](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->