# Bezpieczne ponawianie wywołań narzędzi MCP: wzorzec niezawodności z sidecarem

Brak odpowiedzi nie oznacza, że nie wykonano działania. Narzędzie do obsługi zgłoszeń
może utworzyć zgłoszenie `T-0001` i utracić połączenie, zanim klient zobaczy
wynik. Jeśli klient ponowi wywołanie na ślepo, może utworzyć `T-0002`.

W tej lekcji dowiesz się, jak rozpoznać taki niepewny wynik, zachować jeden stabilny
identyfikator zamierzonego działania i sprawdzić system zgłoszeń przed kolejną próbą.
Dołączone ćwiczenie w Pythonie działa lokalnie, korzystając ze standardowej biblioteki
i SQLite.

> Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Średniozaawansowany. **Czas:** 60–120 minut, bez czasu na konfigurację i pobieranie.
Ta opcjonalna ścieżka realizuje najpierw [najlepsze praktyki tworzenia MCP](../README.md);
i wymaga znajomości czytania kodu w Pythonie,
uruchamiania poleceń oraz rozpoznawania narzędzi MCP i obiektów JSON. Nie jest potrzebne konto w chmurze
ani klucz API modelu.

## Cele nauki

Po tej lekcji będziesz umieć:

- Wyjaśnić, dlaczego utrata odpowiedzi nie dowodzi, że zapis się nie powiódł.
- Odróżnić klucz operacji od identyfikatora żądania, zadania lub zgłoszenia.
- Użyć dostarczonych testów do porównania ponowienia na ślepo z ponowieniem zabezpieczonym.
- Zdecydować, kiedy uzgodnić wynik, a kiedy przerwać zamiast ponawiać próbę.
- Odróżnić odzyskiwanie na poziomie protokołu dla zadań, subskrypcji i postępu od
  odzyskiwania realizowanego przez własny sidecar.

## Dlaczego przekroczenie limitu czasu oznacza „nieznany wynik”

Załóżmy, że klient wywołuje `create_support_ticket` z kluczem operacji
`op-login-ticket-0001`. Klucz operacji to stabilny identyfikator pojedynczego
zamierzonego działania, używany ponownie, jeśli trzeba ponowić próbę:

```mermaid
sequenceDiagram
    participant Client
    participant Tool as MCP tool
    participant Store as Operation store
    participant Tickets as Ticket system

    Client->>Tool: Create (op-login-ticket-0001)
    Tool->>Store: Claim key
    Store-->>Tool: Claimed
    Tool->>Tickets: Create ticket
    Tickets-->>Tool: Committed T-0001
    Tool--xClient: Reply lost
    Client->>Tool: Retry same key
    Tool->>Store: Read claim
    Tool->>Tickets: Find by key
    Tickets-->>Tool: Found T-0001
    Tool->>Store: Save verified result
    Tool-->>Client: Return T-0001
```

Po zatwierdzeniu zgłoszenia, ale przed nadejściem wyniku, połączenie zostaje przerwane.
Klient wie tylko, że brakuje odpowiedzi. Nie wie, czy brakuje
zgłoszenia. Ponowne użycie klucza operacji pozwala narzędziu znaleźć i zwrócić
`T-0001` wynik zamiast tworzyć `T-0002`.

## Co robi sidecar niezawodności

Sidecar niezawodności to kod aplikacji, który przechowuje stan odzyskiwania wokół
narzędzia. Może to być biblioteka, oprogramowanie pośredniczące, usługa korzystająca z bazy danych albo po prostu
część implementacji narzędzia. Nie musi to być osobny proces
i nie jest to funkcja protokołu MCP.

Sidecar ma cztery zadania:

1. zapisać zamierzone działanie przed wywołaniem systemu zewnętrznego;
2. pozwolić tylko jednemu procesowi roboczemu przejąć to działanie;
3. zapamiętać wystarczająco dużo stanu, by odzyskać działanie po awarii; oraz
4. sprawdzić system zewnętrzny, gdy wynik jest niepewny.

W MCP `2026-07-28`MCP nie ma sesji na poziomie
protokołu, więc klucz operacji jest zwykłym argumentem narzędzia,
wspieranym przez trwały stan aplikacji. Ten sam wzorzec działa również
we wcześniejszych wersjach MCP.

## Cztery identyfikatory rozwiązujące różne problemy

Te identyfikatory są ze sobą powiązane, ale nie można ich stosować zamiennie:

| Identyfikator | Co identyfikuje | Czy przetrwa ponowienie? |
| --- | --- | --- |
| Identyfikator JSON-RPC | Jedno żądanie i odpowiedź | Nie; użyj nowego identyfikatora żądania |
| Identyfikator zadania MCP | Jedno długo działające zadanie | Tak; zachowaj go do odpytywania |
| Klucz operacji | Jedno zamierzone działanie | Tak; użyj go ponownie dla tego działania |
| Identyfikator zgłoszenia | Zapisany wynik | Tak; zwróć go po weryfikacji |

Powiadomienia o postępie i kontekst śledzenia pomagają obserwować żądanie.
Anulowanie prosi o zatrzymanie pracy. Żadne z tych rozwiązań nie zapobiega utworzeniu duplikatu zgłoszenia.

## Zbuduj zabezpieczenie

Utwórz klucz operacji przed pierwszym wywołaniem narzędzia i zapisz go razem z
przepływem pracy. Każda próba utworzenia tego samego zgłoszenia używa tego samego klucza:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Dla innego zamierzonego zgłoszenia użyj nowego klucza. W środowisku produkcyjnym generuj nieprzejrzystą,
niemożliwą do odgadnięcia wartość zamiast umieszczać dane klienta w kluczu.

Oto proponowana definicja narzędzia MCP dla adaptera korzystającego z pomocnika.
Poniższe ćwiczenie wywołuje zwykłe metody Pythona: nie rejestruje tej
definicji, nie weryfikuje tych schematów ani nie udostępnia punktu końcowego MCP.

```json
{
  "name": "create_support_ticket",
  "title": "Create support ticket",
  "description": "Creates or recovers one support ticket for an operation key.",
  "inputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "operation_key": {
        "type": "string",
        "minLength": 16,
        "maxLength": 128,
        "description": "Stable key reused for the same intended action."
      },
      "title": {
        "type": "string",
        "minLength": 1,
        "maxLength": 200
      }
    },
    "required": ["operation_key", "title"],
    "additionalProperties": false
  },
  "outputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "ticket_id": {
        "type": "string"
      },
      "operation_key": {
        "type": "string"
      },
      "status": {
        "type": "string",
        "const": "verified"
      }
    },
    "required": ["ticket_id", "operation_key", "status"],
    "additionalProperties": false
  }
}
```

Tożsamość uwierzytelnionego wywołującego pochodzi z kontekstu serwera, a nie z
danych wejściowych narzędzia dostarczonych przez model. Zakres każdej zapisanej operacji ogranicz do:

- tego wywołującego, dzierżawcy lub konta usługi;
- nazwy i wersji narzędzia; oraz
- skrótu znormalizowanych danych wejściowych określających działanie zewnętrzne.

Skrót danych wejściowych odpowiada na proste pytanie: „Czy ta ponowna próba dotyczy tego samego
zgłoszenia?”. Jeśli klucz jest już przypisany do innego tytułu, odrzuć wywołanie.
Zwrócenie wcześniejszego wyniku dla zmienionych danych wejściowych ukryłoby błąd kontraktu.

Zapisz przejęcie operacji za pomocą jednej atomowej operacji na bazie danych. „Atomowa” oznacza, że dwa procesy robocze
nie mogą jednocześnie zobaczyć pustego rekordu i oba przejąć operacji. Blokada lokalna dla procesu
nie wystarczy, gdy ponowną próbę może odebrać inna instancja serwera.

Przepływ pracy tworzy klucz, gdy działanie ma stan `planned`. Przykład zapisuje następnie
następujące stany:

- `claimed`: jeden proces roboczy zarezerwował operację;
- `completed`: system zgłoszeń zwrócił wynik; oraz
- `verified`: odczyt z systemu zgłoszeń potwierdza wynik.

Awaria może pozostawić zapisany stan jako `claimed` nawet po tym, jak zgłoszenie zostało
utworzone. Każde niekońcowe przejęcie traktuj jako niepewne, dopóki dowody zewnętrzne
nie rozstrzygną sprawy. Nie zakładaj, że `claimed` oznacza „nic się nie stało”.

## Odzyskaj stan przed ponowieniem próby

Gdy wywołanie narzędzia się nie powiedzie, przed wysłaniem kolejnego zapisu do systemu zewnętrznego ustal, co wiadomo:
:

```mermaid
flowchart TD
    A[Tool call failed] --> B{Before the external call?}
    B -- Yes --> C[Fix the cause; retry only when appropriate]
    B -- No or unsure --> D[Check the ticket system]
    D --> E{What was found?}
    E -- One match --> F[Verify and return it]
    E -- Proven absent --> G{Is another attempt safe?}
    G -- Yes --> H[Retry with the same key]
    G -- No --> I[Stop for review]
    E -- Unknown/conflict --> I
```

Błąd walidacji przed wywołaniem API systemu zgłoszeń oznacza znaną porażkę.
Nie ponawiaj próby z tymi samymi nieprawidłowymi danymi wejściowymi: najpierw je popraw. Jeśli korekta zmienia
zamierzone zgłoszenie, utwórz nowy klucz dla tego nowego działania.

Jeśli żądanie mogło dotrzeć do systemu zgłoszeń, najpierw uzgodnij stan.
Uzgadnianie polega na porównaniu zapisanego przejęcia z autorytatywnym rekordem
zgłoszenia. Zwróć istniejące zgłoszenie, jeśli znaleziono dokładnie jeden pasujący rekord.
Ponów próbę tylko wtedy, gdy brak zgłoszenia jest pewny, a kontrakt systemu podrzędnego
gwarantuje bezpieczeństwo kolejnej próby.

„Nie znaleziono” nie zawsze jest rozstrzygające. W przypadku dostawcy z wyszukiwaniem o eventual consistency
może być konieczne ograniczone czasowo oczekiwanie i ponowne sprawdzenie. Jeśli systemu nie da się
przeszukać, zwraca sprzeczne wyniki lub nie można bezpiecznie deduplikować kolejnej
próby, przerwij i zgłoś `outcome unknown`. Takie przerwanie bywa nazywane
„bezpiecznym zamknięciem”: przepływ pracy odmawia zgadywania.

## Dowody, zadania i anulowanie

Odpowiedź narzędzia informuje, co zgłosiło narzędzie. Zapisany punkt kontrolny informuje, co
zarejestrował przepływ pracy. Najmocniejszy dowód pochodzi z systemu, który jest właścicielem
wyniku: w tym przykładzie jest nim odczyt z systemu zgłoszeń, który znajduje dokładnie jedno
pasujące zgłoszenie.

Dopasuj dowody do ryzyka. Identyfikator wiadomości dostawcy może wystarczyć w przypadku
powiadomienia niskiego ryzyka. Płatności, wdrożenia i działania destrukcyjne mogą
wymagać dowodów w postaci statusu dostawcy, księgi lub ręcznej weryfikacji.

Rozszerzenie MCP Tasks uzupełnia ten wzorzec w przypadku długo trwających operacji. Identyfikator zadania
pozwala klientowi wznowić odpytywanie po rozłączeniu, ale nie identyfikuje
ani nie deduplikuje samego zgłoszenia. Gdy używane jest Tasks, identyfikatory łączą się
następująco:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Anulowanie jest kooperacyjne, a nie równoznaczne z wycofaniem. Zgłoszenie może zostać utworzone
nawet po potwierdzeniu anulowania, dlatego niepewny wynik nadal wymaga
uzgodnienia.

## Odzyskiwanie po różnych sposobach oczekiwania

Sidecar odpowiada na jedno pytanie: czy mój zapis został wykonany? MCP 2026-07-28 oferuje
klientowi trzy inne sposoby oczekiwania na pracę, a każdy z nich zawodzi inaczej. Żaden
nie odpowie za ciebie na to pytanie:

| Wzorzec | Mechanizm MCP | Używany strumień | Kto rozpoczyna | Co dzieje się w razie awarii | Co klient robi dalej | Ćwiczenie |
| --- | --- | --- | --- | --- | --- | --- |
| **Zapytaj ponownie później** | Rozszerzenie Tasks, `io.modelcontextprotocol/tasks`: rozszerzenie Beta, które trzeba jawnie włączyć; nie jest częścią podstawowego protokołu. Wywołanie zwraca identyfikator zadania do odpytywania za pomocą `tasks/get`. | Żaden strumień nie jest utrzymywany otwarty. Każde odpytywanie to osobne żądanie. | Klient deklaruje rozszerzenie. Serwer decyduje dla każdego żądania, czy zwrócić zadanie. | Żądanie `tasks/cancel` jest potwierdzane, gdy zadanie nadal jest w trakcie `working`. | Zachowaj identyfikator zadania obok klucza operacji. Po anulowaniu uzgodnij stan przed ponownym zapisem. | [Ćwiczenie z Tasks](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Powiadom mnie o zmianie katalogu** | Podstawowy `subscriptions/listen`. | Długotrwały strumień odpowiedzi żądania nasłuchiwania. | Klient, określając typy powiadomień, których chce otrzymywać. | Strumień kończy się bez wyniku. Zmiana dokonana podczas przerwy nie zostaje odtworzona. | Nasłuchuj ponownie z nowym identyfikatorem żądania, a następnie ponownie odczytaj zależny rekord. | [Ćwiczenie z subskrypcjami](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Powiedz mi, jak przebiega to żądanie** | Podstawowy `notifications/progress` dla żądania `progressToken`. | Strumień odpowiedzi tego żądania. | Klient, wysyłając `progressToken`. Serwer decyduje, czy raportować. | Odpowiedź zostaje utracona po wykonaniu zapisu. | Wyślij nowe żądanie z nowym identyfikatorem żądania i **tym samym** kluczem operacji. | [Ćwiczenie z subskrypcjami](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Nie mieszaj tych dwóch warstw:

- **Mechanizmy protokołu** określają, którego żądania, strumienia lub uchwytu użyć dalej.
  Nie można wznowić utraconej odpowiedzi: „Przerwany strumień odpowiedzi powoduje utratę trwającego
  żądania; klienci **MUSZĄ** wysłać je ponownie jako nowe żądanie z nowym identyfikatorem
  żądania” ([dziennik zmian](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Aby nadal otrzymywać zmiany po przerwaniu strumienia nasłuchiwania, otwórz nowy strumień,
  a identyfikator zadania pozwala ponownie odpytać o jego stan.
- **Odzyskiwanie po stronie lokalnego sidecara** to praktyka inżynierska: klucz operacji,
  atomowe przejęcie, uzgadnianie z systemem źródłowym i przerwanie, gdy
  wynik jest nieznany. Tylko ta warstwa zapobiega utworzeniu przez ponowienie
  `T-0002`duplikatu.

Poniższe ślady pochodzą z rzeczywistych uruchomień ćwiczeń w pamięciowych transportach, więc
nie przedstawiają rzeczywistego przerwania połączenia sieciowego. Lekcja o
[strumieniowaniu w czasie rzeczywistym](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
pokazuje każdy z nich w całości wraz z poleceniami, które je przechwytują i weryfikują.
Każdy fragment zawiera jeden wiersz na wiadomość, z `->` dla kierunku klient–serwer, `<-`
dla kierunku serwer–klient, `XX` dla odpowiedzi odrzuconej przez przekaźnik testowy oraz `#` dla tego, co
zobaczyła aplikacja klienta. Fragmenty pomijają `jsonrpc`metadane żądania i
niektóre pola wyniku; ta lekcja wymienia wszystkie pominięte elementy.

### Potwierdzenie anulowania nie oznacza wycofania

Z pliku [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
gdzie `<taskId>` zastępuje losowy identyfikator:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Co pokazuje:** serwer potwierdził anulowanie, a kolejne odpytywanie nadal
pokazało `working`. Specyfikacja
[Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
mówi, że status "**MOŻE** nadal mieć wartość `working` (lub inny status niekońcowy)
po potwierdzeniu, a także **MOŻE** ostatecznie osiągnąć status końcowy inny niż
`cancelled` jeśli praca zakończyła się, zanim anulowanie mogło zadziałać”. Jeśli
ta praca oznaczałaby zapis zgłoszenia, nadal trzeba by uzgodnić stan.

### Pominięta zmiana nie zostaje odtworzona

Z pliku [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
po przerwaniu połączenia `A`strumienia nasłuchiwania `listen-1` :

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Co pokazuje:** nowy strumień ma nowy identyfikator i nowe potwierdzenie, ale
zapis wykonany, gdy żaden strumień nie był otwarty, pojawia się tylko podczas odczytu.
Traktuj powiadomienie jako wskazówkę do odczytania systemu źródłowego, a nie jako
dziennik zmian.

### Utracona odpowiedź wymaga tego samego klucza operacji

Z pliku [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
gdzie przekaźnik testowy odrzuca odpowiedź na oznaczone kluczem `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Co pokazuje:** to `T-0001` historia przedstawiona za pomocą rzeczywistych komunikatów MCP. Zapis
został wykonany przed utratą odpowiedzi. Ponowienie to nowe żądanie o (identyfikatorze 4) z tym samym
kluczem operacji, więc serwer zwraca pierwotny wynik zamiast dodawać
drugie zadanie. `-32001` to własny kod błędu limitu czasu SDK Pythona, a nie błąd specyfikacji.

## Przeprowadź ćwiczenie z wstrzykiwaniem awarii

Przykład korzysta z dwóch plików SQLite: jeden reprezentuje magazyn operacji, a
drugi zewnętrzny system zgłoszeń. Nie ma transakcji obejmującej
oba pliki. Awaria jest wstrzykiwana po zatwierdzeniu zgłoszenia, ale przed
zapisaniem zakończenia przez sidecar.

Bezpośrednia metoda Pythona przyjmuje `caller_id` jako zastępstwo uwierzytelnionego
kontekstu serwera. Nie dodawaj `caller_id` do schematu danych wejściowych MCP kontrolowanych przez model
.

Przed uruchomieniem testów przewidź wynik:

| Ścieżka | Wynik po ponowieniu | Liczba zgłoszeń |
| --- | --- | --- |
| Ponowienie na ślepo | Tworzy `T-0002` po utracie odpowiedzi dla `T-0001` | 2 |
| Ponawianie z zabezpieczeniem | Wyszukuje i zwraca `T-0001` | 1 |

Zainstaluj Python 3.13 wraz ze standardowym `sqlite3` modułem. W katalogu głównym repozytorium
uruchom:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

W systemie Windows te same polecenia działają w PowerShellu; w razie potrzeby zastąp
`python` przez `py -3.13`. Polecenie kończy się `Ran 6 tests` i `OK`.
Tworzy tymczasowe pliki SQLite i usuwa je po testach.

Jeśli Python nie zostanie znaleziony, zainstaluj Python 3.13 i ponownie otwórz terminal. Jeśli polecenie
zwróci komunikat `No module named 'sqlite3'`, użyj instalacji Pythona, która
zawiera SQLite. Jeśli nie znaleziono testów, sprawdź, czy bieżący katalog to
`08-BestPractices/reliability-sidecars/python` i ponownie uruchom polecenie.

Sześć testów pokazuje, że:

1. ślepe ponowienie tworzy duplikat;
2. utrata odpowiedzi i ponowne uruchomienie odzyskują jeden bilet na podstawie trwałej rezerwacji;
3. zweryfikowane ponowienie wykorzystuje zapisany wynik;
4. zmienione dane wejściowe lub sprzeczne dowody zewnętrzne są odrzucane;
5. istniejąca rezerwacja bez dowodów zewnętrznych powoduje bezpieczne zatrzymanie; oraz
6. współbieżne rezerwacje przyznają własność jednemu podmiotowi, nie cofając zweryfikowanego wyniku.

Otwórz przykład:

- [Implementacja w Pythonie](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Testy deterministyczne](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Prześledź `test_guarded_retry_reconciles_after_response_loss` w pliku testowym:
wskaż, w którym miejscu pierwsze wywołanie traci odpowiedź, gdzie ponownie uruchomiony sidecar
ponownie wykorzystuje klucz oraz asercje dotyczące liczby biletów i stanu końcowego. Porównaj
to z `test_naive_retry_repeats_a_committed_effect`. Następnie wyjaśnij, dlaczego nowy
klucz dla tej samej operacji zniweczyłby zabezpieczenie.

Sprawdź swoje wyjaśnienie: pierwsze wywołanie pozostawia trwały `claimed` zapis
po utworzeniu biletu. Ponownie uruchomiony sidecar znajduje bilet przy użyciu
tego samego klucza, zwraca `T-0001`i zapisuje `verified`; liczba biletów pozostaje równa
jeden. Nowy klucz identyfikuje inną operację i nie może odzyskać tej rezerwacji.

Teraz prześledź `test_existing_claim_without_evidence_does_not_repeat_effect` i
`test_same_key_with_different_input_is_rejected`. W każdym przypadku zanotuj
zapisany stan lub zmienione dane wejściowe, zgłoszony wyjątek oraz to, czy tworzony jest drugi
bilet. Porównaj swoje notatki z asercjami: niepewna rezerwacja powoduje wyjątek
o treści `OperationInProgress`, zmienione dane wejściowe powodują wyjątek `OperationKeyConflict`,
i w żadnym z tych przypadków nie należy tworzyć kolejnego biletu. Test konfliktu sprawdza również, czy niezgodne dowody zewnętrzne powodują wyjątek
o treści `ReconciliationConflict`.

Na koniec naszkicuj, jak własna operacja zapisu mogłaby wyszukać w systemie docelowym
zapis na podstawie klucza operacji. Jeśli system docelowy nie może ustalić, czy
zatwierdził operację, opisz, w jaki sposób przekażesz niepewny wynik
operatorowi, zamiast zgadywać.

Przykład celowo pomija dzierżawy nieaktualnych rezerwacji. Polityka przejmowania
w środowisku produkcyjnym wymaga ograniczonej czasowo dzierżawy, atomowego przekazania własności i kolejnego sprawdzenia zewnętrznego
przed wykonaniem operacji.

## Opcjonalna implementacja społecznościowa

Agent Enhancer Utilities to jedna ze społecznościowych implementacji tego
wzorca na poziomie aplikacji. Jego planer wybiera sposób odzyskiwania, a punkt kontrolny zapisuje stany rezerwacji i niepewnego wyniku. Narzędzie domenowe lub serwer MCP
nadal wykonuje i weryfikuje rzeczywistą operację. Ta usługa nie jest częścią
specyfikacji MCP i nie jest wymagana w tej lekcji.
specyfikacji MCP i nie jest wymagana w tej lekcji.

| Pojęcie z lekcji | Element Agent Enhancer | Ważne ograniczenie |
| --- | --- | --- |
| Plan odzyskiwania | `workflow-guard-planner` | Nie wywołuje narzędzia domenowego |
| Rezerwacja i odzyskiwanie | `workflow-checkpoint` | `external_proof` pozostaje `false` |
| Dokładne ponowne odtworzenie działania sidecara | `lab.invoke_tool` | Używa osobnego klucza idempotencji |
| Weryfikacja rzeczywistej operacji | Wyszukiwanie w systemie docelowym/odczyt zwrotny | Odpowiada za to domenowy serwer MCP |

W przypadku dokładnego ponowienia jednego wywołania sidecara `lab.invoke_tool` przyjmuje zewnętrzny
`idempotency_key`. Ten klucz identyfikuje wywołanie sidecara; nie jest
biznesowym `operation_key` używanym dla biletu.

Oznaczony tagami publiczny kontrakt i opcjonalny przykład działający przez sieć są dostępne
tutaj:

- [Kontrakt niezawodności sidecara v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Przykład planera i pozorowanej domeny](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Te linki ilustrują wzorzec aplikacyjny. Nie oznaczają, że
hostowana usługa jest zgodna z MCP `2026-07-28`, a stan punktu kontrolnego nigdy nie jest uznawany
za zewnętrzny dowód utworzenia biletu.

## Lista kontrolna środowiska produkcyjnego

- [ ] Utwórz i zapisz klucz operacji przed pierwszą próbą wykonania operacji zewnętrznej.
- [ ] Powiąż klucz z wywołującym, wersją narzędzia i skrótem znormalizowanych danych wejściowych.
- [ ] Odrzucaj zmienione dane wejściowe dla istniejącego klucza.
- [ ] Przydzielaj własność jednemu podmiotowi za pomocą atomowej operacji na współdzielonym magazynie danych.
- [ ] Przekazuj klucz dostawcy niższego poziomu, jeśli obsługuje idempotencję.
- [ ] Rozstrzygaj niepewne wyniki przed kolejnym zapisem.
- [ ] Przechowuj zweryfikowane wyniki i dowody przez cały okres ponawiania.
- [ ] Zatrzymaj operację i skieruj ją do weryfikacji, jeśli nie można bezpiecznie ustalić wyniku zewnętrznego.

## Podsumowanie i dalsze kroki

Limit czasu sprawia, że wynik operacji zapisu pozostaje nieznany. Zachowaj ten sam klucz operacji,
zweryfikuj zapis w systemie docelowym i zatrzymaj się, jeśli brakuje dowodów lub są one
sprzeczne. Lokalny przykład demonstruje odzyskiwanie na poziomie aplikacji, a nie punkt końcowy MCP
ani kompletną implementację produkcyjną.

Poprzednia: [Najlepsze praktyki tworzenia MCP](../README.md).
Następna: [Studia przypadków](../../09-CaseStudy/README.md).

## Materiały źródłowe

- [Specyfikacja MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [Wskazówki dotyczące narzędzi `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [Rozszerzenie MCP Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Subskrypcje `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [Anulowanie `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [Dziennik zmian `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Specyfikacja JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->