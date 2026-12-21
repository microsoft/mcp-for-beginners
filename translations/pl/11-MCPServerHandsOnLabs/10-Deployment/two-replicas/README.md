# Uruchom to samo wywołanie na dwóch rzeczywistych replikach

> Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ten moduł fakultatywny rozszerza [lab 10, strategie wdrażania](../README.md). Zaczynasz od
dwóch serwerów MCP działających jako osobne procesy systemu operacyjnego, przed którymi umieszczasz proxy
round-robin
i dajesz im jeden współdzielony magazyn. Następnie celowo awariujesz jeden z nich i sprawdzasz, czy wywołujący tego nie zauważy.

Wyobraź sobie szatnię z dwoma szatniarzami i jednym wieszakiem. Numer z biletu
jest na wieszaku, a nie w pamięci szatniarza, więc każdy z nich może odebrać twój
płaszcz. S z atniarz nadal sprawdza, czy bilet należy do ciebie. Jeśli jeden z nich
wyjdzie na przerwę, drugi będzie nadal pracować, korzystając z tego samego wieszaka.

Na część lokalną przeznacz 45–60 minut. Część dotycząca Azure jest opcjonalna.

## Czego się nauczysz

- Dlaczego serwer zgodny z wersją 2026-07-28 nie potrzebuje przyklejania sesji i co je zastępuje.
- Jak uchwyt wydany przez serwer pozostaje powiązany z wywołującym, który go utworzył, na
  każdej replice.
- Jak bezpiecznie ponowić próbę, gdy replika ulegnie awarii po zatwierdzeniu: nowe żądanie JSON-RPC
  `id`, ten sam klucz operacji aplikacji i brak powielonych efektów ubocznych.
- Jak nagłówek W3C `traceparent` w `_meta` umożliwia łączenie śladów z różnych
  replik.
- Jak mierzyć opóźnienia przy zimnym i ciepłym starcie, liczbę wywołań na replikę i operacje na magazynie, a następnie przeliczyć te wartości na
  szacunkowy koszt *kosztów*.
- Dlaczego długi `subscriptions/listen` strumień i limity czasu działania środowiska bezserwerowego są ze sobą sprzeczne.
  różnych kierunkach.

## Wymagania wstępne

- Ukończ [bezstanowe żądania i jawne uchwyty](../../../03-GettingStarted/17-stateless-core/README.md).
  W tym laboratorium repliki działające w jednym procesie zostaną przeniesione do rzeczywistych procesów.
- Przeczytaj [subskrypcje i zdarzenia zmian](../../../03-GettingStarted/19-subscriptions/README.md)
  aby później zapoznać się z tabelą porównawczą w tym laboratorium.
- CPython 3.13.17 (docelowa wersja kursu) i `mcp==2.3.0`. Zarejestrowane przebiegi
  poniżej wykonano w systemie Windows z CPython 3.13.14.
- W części lokalnej nie są potrzebne Docker, konto w chmurze, API modelu ani dane uwierzytelniające.

## Jak współdziałają elementy środowiska testowego

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| Plik | Rola |
| --- | --- |
| `server.py` | Jedna replika. Bezstanowy Streamable HTTP `MCPServer` z odpowiedziami JSON. Narzędzia `create_basket`, `add_item`, oraz `view_basket`. Mapuje token bearer na podmiot, dodaje `x-replica` i `x-replica-pid` nagłówki odpowiedzi oraz udostępnia `/healthz`. |
| `balancer.py` | Niewielkie proxy odwrotne działające w trybie round-robin. Nigdy nie przypisuje wywołującego do jednej repliki. Jeśli nie może nawiązać połączenia, próbuje połączyć się z następną repliką. Jeśli replika ulegnie awarii po wysłaniu żądania, zwraca `502` z `x-upstream-error: after-send`, ponieważ nie może wiedzieć, czy narzędzie zatwierdziło operację. |
| `fleet.py` | Uruchamia obie repliki i moduł równoważący na efemerycznych portach loopback, czeka na `/healthz` z określonym limitem czasu, a następnie kończy lub ponownie uruchamia replikę. |
| `client.py` | Uruchamia scenariusz, zapisuje, która replika obsłużyła każde żądanie, bezpiecznie ponawia próby i wyświetla pomiary. |
| `cost_estimate.py` | Przelicza zmierzone wartości na oznaczony szacunkowy koszt. |
| `test_two_replicas.py` | Siedem testów potwierdzających niezmienniki. |
| `Dockerfile`, `../infra/` | Opcjonalne wdrożenie w Azure Container Apps. Autorzy kursu go nie uruchamiali. |

Moduł równoważący jest osobnym procesem, a nie mechanizmem round-robin po stronie klienta. Pętla
po stronie klienta mogłaby samodzielnie wybierać repliki, ale wtedy klient wiedziałby
o replikach, czyli dokładnie o tym, co prawdziwy moduł równoważący obciążenie ukrywa. W przypadku proxy
klient widzi jeden adres URL, tak jak w Azure.

## Uruchomienie

W katalogu głównym repozytorium:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

W systemie macOS lub Linux użyj `python3` jeśli `python` nie ma w ścieżce PATH.

### Oczekiwane dane wyjściowe

Identyfikatory procesów, porty, identyfikatory śladów i czasy będą inne przy każdym uruchomieniu. Kolejność replik
może zaczynać się od `B`. Oto wynik z zarejestrowanego przebiegu:

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

Każdy `[A#9:502 -> B#10:200]` ślad zawiera replikę, identyfikator JSON-RPC `id`oraz
kod stanu HTTP dla każdej próby. Kod wyjścia procesu w systemie Windows po jego zakończeniu to
`1`. Kod wyjścia `70` pochodzi z testowego mechanizmu, który awariuje replikę po tym, jak
zatwierdzi operację.

## Dlaczego nie potrzeba przyklejania sesji

Specyfikacja definiuje MCP jako protokół bezstanowy. W przypadku
[bezstanowości](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
serwery **NIE POWINNY** wymagać, aby klient ponownie używał tego samego połączenia lub
procesu, a stan obejmujący wiele żądań **MUSI** być wskazywany jawnym
identyfikatorem przekazywanym przez klienta w każdym żądaniu. Transport
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
usunął sesje na poziomie protokołu, więc nie ma `Mcp-Session-Id` do którego można kierować żądania.

Pozostają więc dwa zadania dla twojego kodu:

1. **Przechowuj stan poza procesem.** Obie repliki otwierają ten sam plik SQLite.
   Każde wywołanie narzędzia otwiera własną krótką transakcję, a zapisy używają
   `BEGIN IMMEDIATE`, więc procesy nigdy nie przeplatają częściowo wykonanych zapisów.
2. **Autoryzuj każde użycie uchwytu.** `create_basket` zwraca
   nieprzewidywalny `basket_id`, a magazyn zapisuje podmiot, do którego on należy
   . `view_basket` i `add_item` odszukaj koszyk *oraz* jego właściciela. bob
   otrzymuje taką samą `Basket unavailable` odpowiedź w przypadku cudzego koszyka jak w przypadku
   nieistniejącego koszyka, dzięki czemu błąd nie potwierdza, że uchwyt
   jest prawidłowy.

Ponieważ oba zadania są realizowane w kodzie i danych, ustawienie Azure Container Apps dotyczące
[przyklejania sesji](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
pozostaje domyślne, `none`.

## Zrestartuj replikę, zachowując stan

`fleet.kill("A")` kończy proces repliki A. Próba połączenia modułu równoważącego
nie udaje się, więc wysyła on żądanie do B, która odczytuje koszyk z magazynu.
`fleet.restart("A")` uruchamia nowy proces z nowym identyfikatorem procesu i nowym
portem, a moduł równoważący otrzymuje informację o nowym adresie. Zrestartowana replika A obsługuje następnie
koszyk, którego utworzenia nie widziała. Na tym polega skalowanie poziome: żadna replika
nie jest właścicielem żadnych danych.

## Ponów próbę bez powielania efektu ubocznego

Niebezpieczna awaria ma miejsce, gdy replika zatwierdzi operację, a następnie ulegnie awarii, zanim
odeśle odpowiedź. Testowy mechanizm robi dokładnie to w przypadku wywołania `cheese` :

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

Dwie zasady sprawiają, że ponowienie próby jest bezpieczne:

- **Nowy identyfikator JSON-RPC `id` dla każdej próby.** Identyfikator `id` jedynie łączy odpowiedź
  z żądaniem. Specyfikacja wymaga, aby różnił się od każdego żądania, na które
  nadawca wciąż czeka, ale nie mówi nic o tym, czy operacja
  już się odbyła. SDK przydziela nowy `id` przy każdej próbie, więc nie
  używaj `id` do wykrywania duplikatów.
- **Ten sam klucz operacji dla tej samej intencji.** `add_item` i
  `create_basket` wymagają `operation_key`. Magazyn zapisuje każdy klucz dla danego podmiotu wraz z odciskiem palca argumentów i wynikiem, w tej samej
  transakcji co zmiana. Powtórzenie z tymi samymi argumentami zwraca
  zapisany wynik z
  . Powtórzenie z `replayed: true`innymi *argumentami zostaje* odrzucone z
  . `Operation key already used for a different request`.

`client.py` ponawia tylko wywołania narzędzi tylko do odczytu lub wywołania zawierające klucz operacji.
Klucze i koszyki wygasają, dzięki czemu magazyn ma ograniczony rozmiar.

## Koreluj ślady między replikami

Specyfikacja rezerwuje `traceparent`, `tracestate`oraz `baggage` klucze
w [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
na potrzeby W3C Trace Context. `client.py` wysyła jeden identyfikator śladu dla całej `cheese`
operacji i nowy identyfikator zakresu dla każdej próby:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Moduł równoważący zapisuje przekazany identyfikator śladu, a każda replika zapisuje wiersz dziennika JSON
`tool_call` z `trace_id`, `parent_span_id`, `jsonrpc_id`oraz
`operation_key`. W oczekiwanych danych wyjściowych replika A zapisała zatwierdzoną
próbę, a replika B zapisała jej odtworzenie; obie są przypisane do śladu
`ba68082fee58d280957fa593d06a6a0d`. Wyszukaj ten identyfikator, a znajdziesz oba zakresy.
Nieprawidłowy `traceparent` jest ignorowany, a replika rozpoczyna nowy ślad.

W tym laboratorium zapisywane są wiersze dziennika zamiast eksportowanych zakresów OpenTelemetry, więc
możesz je odczytać bez kolektora. Nazwy pól odpowiadają tym, które
wysłałby eksporter.

## Mierz opóźnienia, wywołania i operacje na magazynie

Tabela opóźnień zawiera jeden wiersz dla każdego procesu *repliki*, dlatego po ponownym uruchomieniu replika
otrzymuje nowy wiersz:

- **Czas uruchamiania w ms**: od utworzenia procesu do momentu, gdy jest gotowy do pracy `/healthz`.
- **Zimny start w ms**: pierwsze żądanie MCP obsłużone przez ten proces.
- **Ciepły start, p50 w ms**: mediana pozostałych.
- **Żądania** i **operacje na magazynie**: zliczane przez klienta, przez każdą
  trasę repliki `/stats` oraz przez wiersze dziennika. Testy sprawdzają, czy te
  trzy wartości są zgodne.

To pomiary z loopbacka na jednym komputerze. Pokazują, na co upływa czas,
na przykład na uruchomienie interpretera, ale nie odzwierciedlają opóźnień w chmurze. Testy sprawdzają
niezmienniki, a nie progi czasowe: obie repliki obsłużyły żądania, a stan przetrwał.

## Oszacuj koszt na podstawie pomiarów

`cost_estimate.py` to **szacunek**, oznaczony jako praktyka inżynierska. To
nie jest rachunek, cennik ani wymaganie protokołu:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Kurs nie zawiera cenników, ponieważ ceny się zmieniają i zależą od regionu oraz
waluty. Skopiuj `prices.example.json` do `prices.json`, uzupełnij ceny jednostkowe na podstawie podlinkowanych stron z cennikami Azure i uruchom:
Szacunek wykorzystuje rozmiary vCPU i pamięci odpowiadające

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

. `infra/main.bicep`Nie
odejmuje miesięcznego bezpłatnego limitu, ponieważ jest on współdzielony przez każdą
aplikację w ramach subskrypcji. Liniowe skalowanie zawyża koszt mocy obliczeniowej w przypadku obciążonej aplikacji i
zaniża go, gdy `minReplicas` utrzymuje bezczynne repliki, dlatego przy wdrożeniu porównaj szacunek
z rzeczywistymi wartościami.

## Długotrwałe strumienie a limity środowiska uruchomieniowego

Krótkie wywołania narzędzi działają w niemal każdym środowisku. Strumień `subscriptions/listen` jest
inny: to jedno żądanie, którego odpowiedź pozostaje otwarta.

| Pytanie | `subscriptions/listen` (protokół) | Azure Container Apps | Azure Functions, wyzwalacz HTTP |
| --- | --- | --- | --- |
| Jak długo może trwać jedno żądanie? | Brak limitu protokołu. Strumień pozostaje otwarty, dopóki klient go nie anuluje, serwer go nie zakończy albo transport nie zostanie zamknięty. | Limit czasu żądania [ingress wynosi 240 sekund](https://learn.microsoft.com/azure/container-apps/ingress-overview). W przypadku ingressu Premium, działającego w rozliczanym, dedykowanym profilu obciążenia, dostępny jest limit czasu bezczynnego żądania wynoszący [od 4 do 30 minut](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (domyślnie 4). | Funkcja wyzwalana żądaniem HTTP musi odpowiedzieć w ciągu [230 sekund](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) w każdym planie. Po tym czasie wywołujący otrzymuje `502` , podczas gdy funkcja nadal działa. |
| Oddzielny limit czasu wykonania | Brak. | Brak limitu dla pojedynczego żądania poza limitem ingressu. Repliki działają do momentu skalowania w dół. | Limit czasu funkcji: w planie Consumption domyślnie 5 minut, maksymalnie 10. W planach Flex Consumption, Premium i Dedicated domyślnie 30 minut. |
| Co się dzieje, gdy strumień niespodziewanie się kończy? | Transport [zostaje zamknięty bez wyniku zakończenia](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Klient może ponownie się połączyć, musi ponownie wysłać `subscriptions/listen` i powinien pobrać bieżący stan, ponieważ pominięte powiadomienia nie są odtwarzane. | Te same zasady protokołu. Skalowanie w dół lub nowa wersja mogą również zakończyć otwarte strumienie. | Te same zasady protokołu, ale taka sytuacja występuje znacznie częściej. |
| Przydatność w tym laboratorium | Nie jest używany. Narzędzia w tym laboratorium wykonują krótkie wywołania. | Dobry wybór w przypadku krótkich wywołań. Długie strumienie wymagają klienta, który ponownie się łączy i ponownie pobiera dane. | Krótkie wywołania pasują. Długotrwały strumień nasłuchujący nie mieści się w limicie HTTP. |

Limity środowiska są faktami dotyczącymi platformy. To, czy akceptować częste ponowne połączenia, jest
praktyką inżynierską, a nie wymaganiem protokołu. Nie sprawdzono, czy limit 240 sekund w
Container Apps przerywa strumień, który nadal wysyła zdarzenia.
Przetestuj to we własnym wdrożeniu, zanim zaczniesz na tym polegać.

## Opcjonalnie: oszczędne wdrożenie w Azure Container Apps

> [!IMPORTANT]
> **WDROŻENIE NIEZWERYFIKOWANE.** Autorzy kursu skompilowali i sprawdzili składnię
> `infra/main.bicep` za pomocą Bicep CLI 0.49.2, ale nie zbudowali obrazu ani nie uruchomili
> wdrożyć. Kroki tworzą płatne zasoby: podstawowy
> rejestr kontenerów, konto magazynu, obszar roboczy Log Analytics i
> aplikację kontenerową. Budżet wysyła alerty, ale nie zatrzymuje wydatków, a dane o kosztach
> mogą być opóźnione o 8–24 godziny. Po zakończeniu usuń wszystkie zasoby.

`infra/main.bicep` pozwala utrzymać niewielkie wdrożenie:

- `minReplicas: 0` domyślnie, więc aplikacja [skaluje się do zera](https://learn.microsoft.com/azure/container-apps/scale-app)
  i nie generuje opłat za użycie, gdy jest bezczynna.
- `maxReplicas: 2`, czyli maksimum dozwolone przez szablon.
- Powinowactwo sesji `none`, tryb pojedynczej rewizji oraz 0,25 vCPU i 0,5 GiB na
  replikę.
- Dzienny limit pozyskiwania danych przez Log Analytics i 30-dniowy okres przechowywania.
- Miesięczny budżet z alertami przy 50% i 90% rzeczywistych kosztów oraz przy 100%
  prognozowanych kosztów.
- Obraz pobierany przy użyciu tożsamości zarządzanej, a losowe tokeny bearer przekazywane jako
  sekret. Serwer odmawia uruchomienia poza adresem loopback z publicznymi tokenami
  fixture.

> [!WARNING]
> Szablon montuje plik SQLite z udziału Azure Files. Dzięki temu
> ćwiczenie obejmuje tylko jeden zmienny element, ale SQLite w sieciowym systemie plików jest
> bezpieczny tylko przy niewielkiej współbieżności, zgodnie z
> [wskazówkami SQLite](https://www.sqlite.org/useovernet.html). W przypadku rzeczywistego
> ruchu umieść ten sam kontrakt magazynu danych w zarządzanej bazie danych.

Wdróż rozwiązanie za pomocą PowerShell 7 i interfejsu wiersza poleceń platformy Azure. `az acr build` kompiluje obraz na platformie
Azure, więc nie potrzebujesz Dockera:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Skrypt wyświetla adres URL MCP i ustawia `TWO_REPLICAS_TOKEN` oraz
`TWO_REPLICAS_BOB_TOKEN` w sesji PowerShell bez ich wyświetlania.

Aby zmierzyć działanie dwóch ciepłych replik, podnieś wartość minimalną tylko na czas pomiaru:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Aby zmierzyć zimny start, poczekaj, aż aplikacja skaluje się do zera. Skalowanie w dół
następuje po okresie bezczynności, więc sprawdź za pomocą
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Następnie ponownie uruchom klienta. Pierwsze żądanie obejmuje uruchomienie repliki.

Nazwy replik pochodzą ze zmiennej środowiskowej `CONTAINER_APP_REPLICA_NAME` .
Operacje magazynu danych i korelacja śladów pochodzą z
[dzienników konsoli w Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

Zmierz rzeczywiste koszty w portalu Azure: otwórz **Zarządzanie kosztami** > **Koszty
— analiza**, ustaw zakres na grupę zasobów, grupuj według **licznika**, i użyj
ziarnistości dziennej. Porównaj to z danymi wyjściowymi `cost_estimate.py` i skoryguj
swoje założenia. Poczekaj dzień, aż pojawią się dane.

Usuń wszystkie zasoby:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Drugie polecenie wyświetla `false` po zakończeniu usuwania.

## Weryfikacja

Uruchom testy z poziomu `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Oczekiwany wynik: `7 passed`. Każdy test uruchamia własną parę replik, więc
zestaw testów trwa minutę lub dwie. Dodaj `-s` aby wyświetlić tabelę opóźnień.

| Kryterium | Test |
| --- | --- |
| Wywołania naprzemiennie trafiają do dwóch procesów, a uchwyt z jednej repliki działa na drugiej bez nagłówka sesji | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Inny podmiot jest odrzucany na obu replikach, a żądanie bez tokenu otrzymuje `401` | `test_other_principal_is_denied_on_either_replica` |
| Zakończ działanie repliki, która utworzyła uchwyt, kontynuuj pracę na drugiej, uruchom ją ponownie i odczytaj ten sam stan na obu; bob nadal jest odrzucany | `test_recycling_a_replica_preserves_authorized_state` |
| Awaria po zatwierdzeniu jest ponawiana z nowym żądaniem JSON-RPC `id` i tym samym kluczem operacji, bez zduplikowanego elementu; ponowne użycie klucza z innymi argumentami jest odrzucane | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Jeden identyfikator śladu łączy moduł równoważący obciążenie i obie repliki; nieprawidłowe `traceparent` rozpoczyna nowy ślad | `test_traceparent_correlates_spans_across_replicas` |
| Mierzone są opóźnienia przy zimnym i ciepłym starcie, liczba żądań na replikę oraz operacje magazynu danych; są one zliczane na trzy sposoby i uwzględniane w oznaczonym szacunku | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Replika powiązana z adresem spoza loopback odrzuca publiczne tokeny fixture | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Sprawdź swoją wiedzę:

- Dlaczego moduł równoważący obciążenie może przełączyć się na inną instancję w przypadku błędu połączenia, ale nie po tym, jak
  wysłał żądanie?
- Co poszłoby nie tak, gdyby ponowiona próba używała tego samego klucza operacji, ale zmieniła
  element?
- Które wartości w tabeli zmieniłyby się na platformie Azure, a które pozostałyby
  takie same?

## Pochodzenie źródeł

Specyfikacja (2026-07-28):

- [Bezstanowość](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  i [`_meta` kontekst śladu](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Transport Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Subskrypcje i anulowanie](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

SDK Python `mcp==2.3.0`
([wersja](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, oraz `streamable_http_app()` z
  `stateless_http=True` i `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` przekazuje `_meta`klienta, w tym
  `traceparent`: `src/mcp/server/mcpserver/context.py` oraz
  `src/mcp/server/context.py`.
- Nowe żądanie JSON-RPC `id` dla każdego żądania: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Błąd `502` z modułu równoważącego obciążenie jest zgłaszany jako `MCPError` z kodem `-32603`:
  `src/mcp/client/streamable_http.py`.

Platforma Azure, w witrynie Microsoft Learn:

- [Omówienie ruchu przychodzącego](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [powinowactwo sesji](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  oraz [ustawienia ruchu przychodzącego środowiska](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Reguły skalowania i limity replik](https://learn.microsoft.com/azure/container-apps/scale-app),
  [sondy kondycji](https://learn.microsoft.com/azure/container-apps/health-probes),
  oraz [punkty montowania usługi Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Rozliczenia i bezpłatny limit](https://learn.microsoft.com/azure/container-apps/billing)
  oraz [wbudowane zmienne środowiskowe](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Limity czasu Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  oraz [limity wyzwalacza HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Tworzenie budżetów](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  oraz [dzienny limit Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Ceny: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), oraz
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Autorzy kursu skompilowali i sprawdzili za pomocą lintera `infra/main.bicep` (Bicep CLI 0.49.2,
bez ostrzeżeń) oraz przeanalizowali `infra/deploy.ps1` bez błędów. Nie zweryfikowano:
wdrożenia szablonu, kompilacji obrazu, uruchomienia skryptu wdrożeniowego,
blokowania SQLite w Azure Files, usuwania budżetu, zapytań KQL, rzeczywistych kosztów
ani tego, jak Container Apps lub Functions obsługują długi `subscriptions/listen`
strumień.

## Co dalej

Wróć do [laboratorium 10 — strategie wdrażania](../README.md)lub przeczytaj
[skalowanie bezstanowej aplikacji MCP](../../../05-AdvancedTopics/mcp-scaling/README.md)
i poznaj wzorce produkcyjne.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->