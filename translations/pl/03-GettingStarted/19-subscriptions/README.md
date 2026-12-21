# Subskrypcje i zdarzenia zmian

Ta lekcja jest zgodna ze specyfikacją [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dowiedz się, jak nasłuchiwać zmian zamiast je odpytywać. Klient otwiera
`subscriptions/listen` strumień, określa, jakie zmiany go interesują, i ponownie pobiera
dane tylko wtedy, gdy serwer zgłosi zmianę. Dowiesz się też, co zrobić, gdy
strumień się kończy, ponieważ pominięte zdarzenia nigdy nie są odtwarzane.

Pomyśl o subskrypcji jak o powiadomieniu o dostawie. Nie sprawdzasz bez przerwy
progu. Czekasz na wiadomość, a potem idziesz odebrać paczkę. Jeśli telefon był
wyłączony, po ponownym włączeniu raz sprawdzasz próg.

## Cele nauki

- Otwórz `subscriptions/listen` strumień z filtrem powiadomień.
- Sprawdź potwierdzony filtr i identyfikator subskrypcji.
- Pobierz zasób ponownie, gdy nadejdzie `ResourceUpdated` zdarzenie, i dowiedz się, dlaczego
  SDK najpierw usuwa kopię z pamięci podręcznej.
- Rozróżnij prawidłowe zamknięcie od zerwania strumienia.
- Zacznij ponownie nasłuchiwać i pobierz dane ponownie po zakończeniu dowolnego strumienia.
- Odróżnij strumień nasłuchujący od osobnego wywołania zgłaszającego postęp,
  korzystając z zarejestrowanego śladu komunikacji.
- Ponów zapis, którego odpowiedź zaginęła, bez zastosowania go dwukrotnie, używając
  klucza operacji na poziomie aplikacji.

## Wymagania wstępne

Ukończ [lekcję o kliencie](../02-client/README.md) oraz
[żądania bezstanowe](../17-stateless-core/README.md). Laboratorium
[buforowania](../../04-PracticalImplementation/caching/README.md) wyjaśnia
`ttlMs` i `cache_mode`z których korzysta ta lekcja.

| Język | Środowisko wykonawcze | Przypięta wersja SDK | Instrukcje |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Rozwiązanie w Pythonie](solution/python/README.md) |

Nie są potrzebne zasoby w chmurze ani dane uwierzytelniające modelu. Laboratorium korzysta wyłącznie z transportu
stdio. Wersje w TypeScript i C# nie zostały tu zaimplementowane; ich
brak nie świadczy o ograniczeniach SDK.

## Jak działa subskrypcja

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: subscriptions/listen (id: listen-1, resourceSubscriptions: [board://tasks])
    S-->>C: notifications/subscriptions/acknowledged (subscriptionId: listen-1)
    C->>S: tools/call add_task
    S-->>C: notifications/resources/updated (subscriptionId: listen-1)
    S-->>C: tools/call result
    C->>S: resources/read board://tasks
    S-->>C: fresh board
    Note over S: Server shuts down or drains
    S-->>C: subscriptions/listen result (resultType: complete)
```

Klient wybiera interesujące go zdarzenia za pomocą tych pól filtra. Wszystkie są
opcjonalne; pominięcie pola oznacza, że nie otrzymasz danego zdarzenia.

| Pole filtra | Zdarzenie otrzymywane przez klienta |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` dla podanych identyfikatorów URI |

Specyfikacja [subskrypcji](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
określa następujące zasady:

- Serwer **nie może** wysyłać typu powiadomienia, o który klient nie poprosił.
- Serwer **musi** najpierw wysłać `notifications/subscriptions/acknowledged` potwierdzenie.
  Jego filtr jest podzbiorem filtrów, które serwer zgodził się obsłużyć. Klient **powinien**
  porównać go z tym, o co poprosił.
- Każda wiadomość w strumieniu zawiera
  `io.modelcontextprotocol/subscriptionId` pole `_meta`. Jego wartością jest identyfikator JSON-RPC
  żądania. W przypadku stdio klienci `subscriptions/listen` wykorzystują go do powiązania powiadomień z subskrypcją.
  **muszą** używać go do powiązania powiadomień z subskrypcją.
- Klient **może** utrzymywać kilka subskrypcji jednocześnie.
- Serwer, który sam kończy subskrypcję, **powinien** odpowiedzieć na pierwotne
  `subscriptions/listen` żądanie wynikiem `complete` . To prawidłowe
  zamknięcie.
- W przypadku stdio po ponownym połączeniu klient **musi** wysłać żądanie
  `subscriptions/listen` ponownie. Serwer nie przechowuje stanu subskrypcji.

## Uruchom laboratorium

Postępuj zgodnie z instrukcjami w pliku [README rozwiązania w Pythonie](solution/python/README.md). Klient
uruchamia serwer jako podproces, a następnie:

1. Odczytuje pustą planszę.
2. Nasłuchuje aktualizacji `board://tasks`.
3. Dodaje zadanie, czeka na zdarzenie i ponownie odczytuje planszę.
4. Wykonuje `import_tasks` z wywołaniem zwrotnym postępu, podczas gdy strumień nasłuchujący pozostaje
   otwarty. Postęp jest zgłaszany w ramach wywołania; jedno zdarzenie zmiany trafia do
   strumienia nasłuchującego.
5. Wywołuje `drain_subscriptions`, co powoduje prawidłowe zamknięcie przez serwer każdego
   otwartego strumienia, tak jak mogłoby to nastąpić podczas wdrożenia.
6. Dodaje kolejne zadanie, gdy nikt nie nasłuchuje.
7. Ponownie rozpoczyna nasłuchiwanie, a następnie dwukrotnie odczytuje planszę: raz z pamięci podręcznej, a raz
   z użyciem `cache_mode="refresh"`.

Oczekiwane dane wyjściowe ze zredukowanymi odstępami. Wartość `revision` planszy to liczba jej zadań
:

```json
{
  "initial_board": {"revision": 0, "tasks": []},
  "first_listen": {
    "subscription_id": "listen-1",
    "honored": {"resourceSubscriptions": ["board://tasks"]}
  },
  "event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_event": {"revision": 1, "tasks": ["Draft the lesson"]},
  "import_progress": [[1.0, 2.0], [2.0, 2.0]],
  "import_event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_import": 3,
  "events_after_close": [],
  "first_stream_end": "graceful",
  "second_listen": {"subscription_id": "listen-2"},
  "cached_board_revision": 3,
  "refetched_board": {
    "revision": 4,
    "tasks": ["Draft the lesson", "Edit", "Publish", "Review the lesson"]
  }
}
```

| Dane wyjściowe | Co to pokazuje |
| --- | --- |
| `honored` | Serwer zaakceptował cały filtr. Porównaj go z wysłanym żądaniem. |
| `board_after_event` | Wartość `ttlMs` planszy wynosi 60 sekund, a mimo to odczyt zwrócił aktualne dane. SDK usunęło planszę z pamięci podręcznej, zanim przekazało ci zdarzenie. |
| `import_progress` | `[done, total]` pary pochodzące z `notifications/progress`. Dotyczą `import_tasks` wywołania, a nie subskrypcji. |
| `import_event` | Partia wygenerowała jedno zdarzenie zmiany w strumieniu nasłuchującym. |
| `first_stream_end` | Pętla zakończyła się bez błędu, więc serwer celowo zamknął strumień. |
| `cached_board_revision` | Czwarte zadanie dodano, gdy nikt nie nasłuchiwał. Nie nadeszło żadne zdarzenie, więc pamięć podręczna nadal zawiera wersję 3. |
| `refetched_board` | Ponowne pobranie po wznowieniu nasłuchiwania zwraca pominiętą zmianę. |

## Odróżnij strumień nasłuchujący od strumienia wywołania

Subskrypcja i wywołanie zgłaszające postęp to osobne żądania, a każde
ma własne wiadomości. Nie myl ich:

| Chcesz wiedzieć | Wyślij żądanie z | Wiadomości zawierają |
| --- | --- | --- |
| „Powiadom mnie, gdy zmieni się plansza” | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, równy identyfikatorowi żądania nasłuchującego |
| „Powiedz mi, jak przebiega to żądanie” | Dowolne żądanie z `_meta.progressToken` | `params.progressToken`, równy tokenowi wysłanemu w tym żądaniu |

Zarejestruj rzeczywisty ruch, aby to zobaczyć. `--record` uruchamia serwer za pośrednictwem
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), pośrednika stdio, który
zapisuje jeden obiekt JSON na wiadomość:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Ten fragment zarejestrowanego przebiegu pokazuje przeplatanie się obu strumieni w ramach jednego
połączenia stdio; zapis skrócono do jednego wiersza na wiadomość:

```text
client  id=listen-1  subscriptions/listen                      resourceSubscriptions=[board://tasks]
server               notifications/subscriptions/acknowledged  subscriptionId=listen-1
client  id=3         tools/call add_task
server               notifications/resources/updated           subscriptionId=listen-1
server  id=3         result
client  id=6         tools/call import_tasks                   progressToken=6
server               notifications/progress (1 of 2)           progressToken=6
server               notifications/progress (2 of 2)           progressToken=6
server               notifications/resources/updated           subscriptionId=listen-1
server  id=6         result
```

Weryfikator odrzuca ślad, jeśli żądanie inne niż `server/discover` nie zawiera
wersji protokołu `2026-07-28`, jeśli potwierdzenie nie zawiera identyfikatora subskrypcji, jeśli
aktualizacja nie jest powiązana z żądaniem nasłuchującym, jeśli wywołanie zgłaszające postęp
ponownie używa identyfikatora nasłuchującego, jeśli postęp zawiera identyfikator subskrypcji lub jeśli
wywołanie nigdy nie zwraca wyniku. Ostatni wiersz pełnego śladu często zawiera błąd
dotyczący otwartego żądania `listen-2` , `-32000 Connection closed`: klient zamknął
połączenie, nie kończąc wcześniej nasłuchiwania.

Rejestrator działa z dowolnym językiem. Umieść go przed poleceniem serwera
uruchamianym przez klienta:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Ponów zapis bez duplikowania go po utracie odpowiedzi

Transporty z wersji 2026-07-28 nie wznawiają połączenia po utracie odpowiedzi. Gdy odpowiedź nie
nadchodzi, klient może tylko ponownie wysłać żądanie, a ponowienie jest **nowym
żądaniem z nowym identyfikatorem JSON-RPC**. Protokół nie potrafi ustalić, czy
pierwsza próba została już wykonana. W przypadku odczytu to nieszkodliwe. W przypadku zapisu może
zastosować zmianę dwukrotnie.

`add_task` akceptuje opcjonalny `operation_key` klucz o długości od 8 do 128 znaków. Klient
tworzy jeden klucz dla każdej planowanej zmiany i wysyła ten sam klucz przy
każdej próbie ponowienia tej zmiany. Serwer zapisuje wynik dla każdego klucza. Powtórne żądanie
zwraca `Already applied: <original message>` i nie wykonuje ponownie zapisu ani nie
publikuje ponownie.

Testy symulują utratę odpowiedzi: przekaźnik rejestrujący odrzuca pierwszą
`add_task` odpowiedź, więc po sekundzie klient przekracza limit czasu z
`MCPError(-32001, "Request 'tools/call' timed out")`, a SDK wysyła
`notifications/cancelled`. Zapis został już wykonany. Następnie klient ponawia żądanie:

| Ponowienie | Stan planszy po operacji | Aktualizacje przesłane przez sieć | Odpowiedź na ponowienie |
| --- | --- | --- | --- |
| Z kluczem `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Bez klucza | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> SDK języka Python scala identyczne, nieodczytane jeszcze zdarzenia, więc strumień
> nasłuchujący zwrócił jedno zdarzenie w **obu** przebiegach, mimo że serwer wysłał dwa
> zdarzenia bez klucza. Traktuj zdarzenie jako wskazówkę, by ponownie pobrać dane, a nie jako dziennik zmian.
> Licz zmiany na podstawie danych lub komunikacji sieciowej, nigdy na podstawie zwróconych zdarzeń.

To praktyki inżynierskie, a nie reguły protokołu:

- Ponawiaj żądania po przekroczeniu limitu czasu i zerwaniu połączenia, używając tego samego klucza. Nie
  ponawiaj po cichu błędów uwierzytelniania ani autoryzacji. Wynik narzędzia zawierający
  `isError: true` oznacza, że wywołanie zostało wykonane; nie ponawiaj go bez zastanowienia.
- Anulowanie to żądanie, a nie gwarancja. Serwer może zakończyć zapis, zanim otrzyma
  informację o anulowaniu. `notifications/cancelled`.
- Ta plansza ma jednego użytkownika, więc jej klucze dotyczą całej planszy. W rzeczywistej usłudze zakres kluczy
  jest ograniczony do wywołującego i narzędzia, klucze wygasają po określonym czasie przechowywania, a
  każdy klucz jest zapisywany w tej samej transakcji co zapis.

## Obsłuż każdy sposób zakończenia strumienia

Zdarzenia nigdy nie są odtwarzane, więc każde zakończenie wymaga takiego samego odzyskiwania: ponownie rozpocznij nasłuchiwanie,
a następnie ponownie pobierz wszystkie potrzebne dane, pomijając kopię z pamięci podręcznej. Różnica
polega tylko na tym, jak dowiadujesz się, że strumień się zakończył.

| Sposób zakończenia | Działanie SDK języka Python | Twoje działanie |
| --- | --- | --- |
| Prawidłowe zamknięcie: serwer wysyła `complete` wynik | Pętla `async for` kończy się normalnie | Gdy będziesz gotowy, ponownie rozpocznij nasłuchiwanie, a następnie pobierz dane ponownie |
| Zerwanie strumienia: połączenie zostaje przerwane bez wyniku | Pętla zgłasza `SubscriptionLost` | W razie potrzeby połącz się ponownie, ponownie rozpocznij nasłuchiwanie, a następnie pobierz dane |
| Twój kod opuszcza blok `async with` with | SDK anuluje `subscriptions/listen` żądanie | Nic, chyba że nadal potrzebujesz zdarzeń |
| Ponad 1024 nieodczytane zdarzenia | SDK kończy strumień jako utracony i zgłasza `SubscriptionLost` | Odczytuj zdarzenia na bieżąco; ponownie rozpocznij nasłuchiwanie i pobierz dane |

Nie wywołuj wielokrotnie `listen()` na kliencie bez połączenia. Test
[zerwanego połączenia](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) pokazuje
sekwencję odzyskiwania:

1. Wykryj `SubscriptionLost` zamknięcie wyjścia transportu serwera bez końcowego
   wyniku `subscriptions/listen` .
2. Opuść konteksty starej subskrypcji i klienta, aby ich zadania zostały posprzątane.
3. Otwórz **nowy transport i klienta**. Wspólna pamięć podręczna odpowiedzi może nadal zawierać
   wyglądającą na aktualną, lecz nieaktualną planszę; ponowne połączenie nie sprawia, że dane stają się aktualne.
4. Wyślij ponownie `subscriptions/listen` i sprawdź nowe potwierdzenie oraz filtr.
5. Odczytaj planszę z użyciem `cache_mode="refresh"` aby uwzględnić pominięte zmiany.
6. Obsługuj kolejne zdarzenia w zwykły sposób. SDK usuwa pasujący wpis z pamięci podręcznej, zanim
   przekaże ci każde zdarzenie, więc te odczyty nie wymagają `refresh`.

Test przechowuje planszę w pamięci podczas wymiany połączenia. Zamyka
transport SDK oparty na strumieniu pamięci, aby wygenerować EOF, zamiast wstrzykiwać
`SubscriptionLost` ten błąd lub wywoływać narzędzie prawidłowego zamknięcia dla pierwszego strumienia.
Następnie wprowadza zmianę podczas rozłączenia, potwierdza, że pominięte zdarzenie nie jest
odtwarzane, i odbiera nową aktualizację po odzyskaniu połączenia. To deterministyczny test
utraty transportu, a nie test awarii TCP ani ponownego uruchomienia podprocesu.

Pętla odzyskiwania w środowisku produkcyjnym powinna zgłaszać rozłączenie, stosować ograniczone
opóźnienie ponowień z losowym rozrzutem i uwzględniać anulowanie. Nie ponawiaj po cichu błędów uwierzytelniania
ani autoryzacji. Przed ponownym użyciem wspólnej pamięci podręcznej ponownie zweryfikuj kontekst autoryzacji;
nadal obowiązuje [podział pamięci podręcznej](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
również po ponownym połączeniu.

> [!TIP]
> Ponownie pobierz dane *po* potwierdzeniu nowego strumienia, a nie przed nim. W przeciwnym razie zmiana wprowadzona
> między ponownym pobraniem a potwierdzeniem zostałaby pominięta.

## Poznaj serwer

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) korzysta z niskopoziomowego `Server` interfejsu, dzięki czemu może
zachować odwołanie do procedury obsługi nasłuchiwania:

- `InMemorySubscriptionBus` przenosi zdarzenia wewnątrz jednego procesu. `add_task`
  publikuje `ResourceUpdated(uri="board://tasks")` w nim zdarzenia po zmianie
  planszy.
- `ListenHandler(bus)` obsługuje `subscriptions/listen`. Wysyła
  potwierdzenie, filtruje zdarzenia osobno dla każdego strumienia i oznacza każdą ramkę
  identyfikatorem subskrypcji. `drain_subscriptions` wywołuje swoją `close()` metodę, która
  rozpoczyna prawidłowe zamykanie wszystkich strumieni i nie czeka na ich zakończenie.
- Wynik tablicy ma `ttlMs: 60000`. Dostarczone zdarzenia aktualizacji usuwają kopię klienta
  przed upływem czasu wygaśnięcia, ale pominięte zdarzenia tego nie zrobią. Odśwież dane po ponownym nasłuchiwaniu.

`MCPServer` tworzy za Ciebie magistralę i procedurę obsługi. Publikuj z narzędzia za pomocą
`await ctx.notify_resource_updated(uri)` lub
`await ctx.notify_tools_changed()`. Przekaż `subscriptions=False` aby
`subscriptions/listen` wyłączyć.

Tablica i magistrala są przechowywane w pamięci: ponowne uruchomienie przykładowego podprocesu powoduje utratę
zadań. Jeśli chcesz odzyskać stan po ponownym uruchomieniu
serwera, użyj trwałego magazynu danych aplikacji; samo ponowne połączenie nie zapewnia trwałości danych.

Magistrala przechowywana w pamięci dociera tylko do klientów połączonych z tym samym procesem. Jeśli
uruchamiasz kilka replik za modułem równoważenia obciążenia, przekaż `MCPServer` lub
`ListenHandler` magistralę `SubscriptionBus` opartą na współdzielonej usłudze publikowania i subskrypcji
dzięki której każda replika otrzymuje każde zdarzenie.

## Weryfikacja działania

W katalogu [`solution/python`](solution/python/README.md), uruchom 14 testów w
`test_subscriptions.py`. Korzystają one z rzeczywistych klientów SDK i weryfikują, że:

- Potwierdzenie zawiera identyfikator subskrypcji i żądany filtr.
- Zdarzenie aktualizacji usuwa z pamięci podręcznej tablicę, więc następny odczyt dociera do serwera.
- Bez subskrypcji tablica w pamięci podręcznej pozostaje nieaktualna aż do wygaśnięcia jej TTL
  lub odświeżenia.
- Zdarzenie dociera tylko do strumieni, których filtr jest z nim zgodny.
- Łagodne zamknięcie kończy pętlę bez błędu; drugie nasłuchiwanie otrzymuje nowy
  identyfikator, a ponowne pobranie zwraca pominiętą zmianę.
- EOF transportu powoduje wyjątek `SubscriptionLost`. Nowy klient i transport
  ponownie rozpoczynają nasłuchiwanie z nowym identyfikatorem, odświeżają nadal buforowaną tablicę, nie otrzymują odtworzonych pominiętych zdarzeń
  i normalnie odbierają kolejne aktualizacje.
- Postęp z `import_tasks` zawiera token postępu wywołania i nie zawiera
  identyfikatora subskrypcji, a zdarzenie zmiany dociera przez strumień nasłuchiwania.
- Ponowienie po utracie odpowiedzi używa nowego identyfikatora JSON-RPC. Gdy podano klucz operacji,
  tablica zawiera jedno zadanie, a w komunikacji przesyłana jest jedna aktualizacja. Bez klucza
  tablica zawiera dwa zadania, a w komunikacji przesyłane są dwie aktualizacje.
- Weryfikator śladu odrzuca niepowiązaną aktualizację oraz postęp zawierający
  identyfikator subskrypcji, a także żądanie deklarujące `2025-11-25`.
- `add_task` odrzuca pusty tytuł i klucz operacji krótszy niż osiem
  znaków; `import_tasks` odrzuca pustą partię.
- Udokumentowany klient wyświetla wynik pokazany wcześniej, a zarejestrowany przez niego
  ślad stdio przechodzi weryfikację.

## Co to zastępuje

`subscriptions/listen` zastępuje `resources/subscribe`,
`resources/unsubscribe`oraz samodzielny strumień zdarzeń HTTP GET. W przypadku HTTP
każde żądanie nasłuchiwania otrzymuje własny strumień odpowiedzi, a klient anuluje je,
zamykając go. W przypadku połączenia, które uzgodniło wcześniejszą wersję protokołu,
SDK Pythona zgłasza wyjątek `ListenNotSupportedError` i odsyła do starszego interfejsu
`subscribe_resource()` Zobacz
[dziennik zmian z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
oraz [opis zmian z 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Pochodzenie źródeł

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`oraz
  `src/mcp/server/mcpserver/context.py`.
- Środowisko testowe utraty połączenia transportowego korzysta ze specyfikacji
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Wróć do [ścieżki edukacyjnej modułu](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->