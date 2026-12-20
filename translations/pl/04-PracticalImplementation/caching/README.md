# Buforowanie katalogu bez udostępniania danych tenantów

Ta lekcja jest zgodna ze specyfikacją [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Średnio zaawansowany. **Szacowany czas:** 45–60 minut, bez uwzględnienia konfiguracji
i pobierania. Użyj CPythona `3.13.17` oraz oficjalnego `mcp` SDK `2.3.0`.

Przed rozpoczęciem ukończ [lekcję o stronicowaniu](../pagination/README.md).
Wykorzystuje ona ten sam pomysł na katalog i te same polecenia.

Dowiedz się, jak serwer informuje klientów, jak długo wynik pozostaje aktualny i kto może
użyć go ponownie. Następnie zobacz, jak klient SDK obsługuje kolejne odczyty z pamięci podręcznej. Uruchamialne
serwer [oraz](../../../../04-PracticalImplementation/caching/server.py) klient [korzystają z oficjalnego SDK.](../../../../04-PracticalImplementation/caching/client.py) Port
w TypeScript [uruchamia te same scenariusze za pomocą](typescript/README.md) SDK TypeScript.
Cele nauki

## Cele nauki

- Ustaw `ttlMs` oraz `cacheScope` dla wyniku albo uzupełnij je wskazówką obowiązującą w całym serwerze.
- Przewiduj, które wywołania klienta docierają do serwera, a które są obsługiwane z pamięci podręcznej,
  i potwierdź to, zliczając żądania.
- Wybieraj `cache_mode` wartości dla pojedynczego wywołania: `use`, `refresh`, lub `bypass`.
- Chroń prywatne wyniki, utrzymując je w jednym kontekście autoryzacji, gdy magazyn pamięci podręcznej jest
  współdzielony.
- Unieważniaj aktualny wpis po otrzymaniu powiadomienia o zmianie i nigdy nie buforuj
  ponowienia (MRTR) wymagającego wielu rund podróży.
- Mierz stabilność prefiksu promptu niezależnie od współczynnika trafień w pamięci podręcznej katalogu.

## Dlaczego buforować?

Klient często wielokrotnie prosi o tę samą listę lub zasób: przed każdą
turą modelu, po ponownym połączeniu albo gdy użytkownik otwiera panel. Jeśli odpowiedź
się nie zmieniła, każde żądanie marnuje czas i zasoby serwera. Specyfikacja
[buforowania](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) umożliwia serwerowi dołączenie do kompletnego wyniku dwóch wskazówek:

| Pole | Znaczenie | Przykład w tej lekcji |
| --- | --- | --- |
| `ttlMs` | Przez ile milisekund klient może uznawać wynik za aktualny. `0` oznacza, że wynik natychmiast traci aktualność. | Lista katalogu: `60000`. Bieżący status: `0`. |
| `cacheScope` | `"public"` jeśli wynik nie zawiera danych specyficznych dla użytkownika, `"private"` jeśli je zawiera. | Elementy katalogu: `public`. Profil: `private`. |

Serwery **muszą** dołączać te wskazówki do kompletnych wyników z
`server/discover`, czterech metod listowania i `resources/read`. Wyniku
`input_required` z
[wymianą wymagającą wielu rund podróży](../../03-GettingStarted/18-multi-round-trip/README.md)
nie można buforować.

### TTL nie jest interwałem odpytywania

Traktuj `ttlMs` jak datę przydatności, a nie budzik. Klient sprawdza
aktualność, gdy potrzebuje danych, i pobiera je ponownie tylko wtedy, gdy kopia jest nieaktualna.
Specyfikacja mówi, że klienci **NIE POWINNI** traktować TTL jako interwału odpytywania
wyzwalającego automatyczne pobieranie w tle. Implementacje, które zdecydują się
odpytywać **MUSZĄ** stosować losowe odchylenia i strategię wycofywania.

Test dla stanu zimnego, ciepłego i wygasłego sprawdza to zachowanie: gdy wpis wygaśnie,
liczba żądań nie zmienia się, dopóki kod ponownie nie odczyta wpisu.

## Uruchom kompletny przykład

W tym katalogu użyj Pythona `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Klient uruchamia serwer jako podproces, odczytuje niektóre zasoby więcej niż
raz i wyświetla otrzymane dane. Każda odpowiedź serwera zawiera liczbę, która
zwiększa się przy każdym odczycie docierającym do serwera. Powtórzona liczba oznacza, że
klient obsłużył ten odczyt z pamięci podręcznej:

```json
{
  "supported_versions": ["2026-07-28"],
  "catalog": {"ttl_ms": 60000, "cache_scope": "public"},
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ]
}
```

Rzeczywiste dane wyjściowe są rozłożone na większą liczbę wierszy. Odczytaj je tak:

- Drugi odczyt elementu trafia w pamięć podręczną, więc powtarza odpowiedź 1.
- Bieżący status ma `ttlMs: 0`, więc oba odczyty docierają do serwera.
- Trzeci odczyt profilu używa `cache_mode="refresh"`. Pobiera odpowiedź 5
  i zapisuje ją, więc czwarty odczyt ponownie wykorzystuje odpowiedź 5.

Jeśli PowerShell blokuje aktywację, uruchom `.\.venv\Scripts\python.exe` zamiast
dla każdego polecenia. `python` dla każdego polecenia.

## Poznaj działanie serwera

[server.py](../../../../04-PracticalImplementation/caching/server.py) korzysta z niskopoziomowego SDK `Server` i ustawia wskazówki na dwa
sposoby:

- **Wskazówka obowiązująca w całym serwerze.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  uzupełnia oba pola na każdej `resources/list` stronie. Specyfikacja wymaga, aby
  każda strona jednej listy używała tej samej wartości `cacheScope`, a wskazówka obowiązująca w całym serwerze
  zapewnia zachowanie tego warunku.
- **Wartości dla poszczególnych wyników.** Procedura `resources/read` obsługi zwraca `ttl_ms` i
  `cache_scope` dla każdego `ReadResourceResult`, ponieważ każdy URI wymaga
  innych wartości. Pole ustawione przez procedurę obsługi zawsze ma pierwszeństwo przed wskazówką
  obowiązującą w całym serwerze.

| Zasób | `ttlMs` | `cacheScope` | Uzasadnienie |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Taki sam dla wszystkich, rzadko się zmienia. |
| `account://profile` | `30000` | `private` | Zawartość zależy od tego, kto wysyła żądanie. |
| `status://live` | `0` | `private` | Zmienia się przy każdym odczycie. |
| `report://export` | `30000` | `private` | Najpierw żąda formatu za pomocą wymiany wymagającej wielu rund podróży. Klient nigdy go nie buforuje, niezależnie od ustawionych wskazówek. |

`resources/list` zwraca te sześć zasobów po trzy naraz, więc druga
strona ma kursor `catalog-v1:3`. Tekst profilu i raportu podaje
wywołującego, który `build_server(caller=...)` otrzymuje wynik. Ten argument zastępuje
tożsamość ustalaną przez oprogramowanie pośredniczące uwierzytelniające; domyślnie jest to „
zalogowany użytkownik”.

Wybieraj `public` tylko wtedy, gdy wynik nie zawiera niczego specyficznego dla wywołującego.
Współdzielona brama lub serwer proxy może udostępnić wynik publiczny dowolnemu użytkownikowi, nawet jeśli
pierwotne żądanie było uwierzytelnione.

## Poznaj działanie klienta

SDK `Client` domyślnie buforuje. `Client(server, mode="2026-07-28")` Używa
prywatnego magazynu w pamięci dla tego klienta i respektuje wskazówki serwera. Utrzymuj
niezmienny kontekst autoryzacji przez cały czas życia klienta, nawet bez
współdzielonego magazynu. Przekaż `cache=None` aby wyłączyć buforowanie.

Klient buforuje tylko:

- Pierwszą **stronę** z `tools/list`, `prompts/list`, `resources/list`oraz
  `resources/templates/list`. Strony kontynuacji z kursorem zawsze docierają
  do serwera. Pusty ciąg znaków jako kursor nadal liczy się jako kursor, a nie jako pierwsza
  strona.
- `resources/read` wyniki, indeksowane według URI.

Wywołanie, któremu przekazano `meta` zawsze dociera do serwera, a następnie zastępuje
buforowany wpis.

### Nigdy nie buforuj ponowienia MRTR

Wymiana [wymagająca wielu rund podróży](../../03-GettingStarted/18-multi-round-trip/README.md)
odpowiada na żądanie za pomocą `resultType: "input_required"`, a następnie klient ponawia żądanie
z `inputResponses` i `requestState`. Specyfikacja mówi, że wyniki pośrednie
z `resultType: "input_required"` nie podlegają buforowaniu i nie zawierają wskazówek
dotyczących buforowania. Mówi również, że wyniki uzyskane przez ponowienie żądania za pomocą
mechanizmu żądań wymagających wielu rund podróży — czyli żądań zawierających
`inputResponses` lub `requestState`—**NIE MOGĄ** być buforowane, ponieważ zależą od
danych wejściowych, których nie ma w kluczu pamięci podręcznej.

`report://export` pokazuje dlaczego. Jego końcowy wynik zawiera `ttlMs: 30000` i
`cacheScope: "private"`, ale tekst zależy od wybranego przez użytkownika formatu.
Gdyby klient buforował go wyłącznie pod URI, kolejny odczyt ponownie wykorzystałby
poprzednią odpowiedź bez ponownego wysyłania żądania.

Klient SDK Pythona przestrzega tej reguły za Ciebie. Nigdy nie buforuje wyniku
uzyskanego przez `input_required`, a wywołanie zainicjowane za pomocą
`input_responses` lub `request_state` zawsze dociera do serwera bez
odczytywania ani zapisywania w pamięci podręcznej. Każda runda liczy się jako rzeczywiste żądanie: dwa
odczyty `report://export` docierają do serwera cztery razy.

### Wybierz tryb pamięci podręcznej

Każde wywołanie podlegające buforowaniu przyjmuje parametr `cache_mode`:

| `cache_mode` | Odczytuje pamięć podręczną? | Zapisuje w pamięci podręcznej? | Kiedy używać |
| --- | --- | --- | --- |
| `"use"` (domyślny) | Tak | Tak | Zwykłe odczyty. |
| `"refresh"` | Nie | Tak | Wiesz, że dane się zmieniły, na przykład po własnym zapisie. |
| `"bypass"` | Nie | Nie | Potrzebujesz jednorazowej, aktualnej odpowiedzi bez naruszania pamięci podręcznej. |

### Gdy wpisy są usuwane

TTL to nie jedyny powód utraty aktualności wpisu. Klient usuwa również:

- Pierwszą stronę listy, gdy kursor kontynuacji zwraca `-32602`
  (`Invalid Params`). Specyfikacja mówi, że jeśli kursor stanie się
  nieprawidłowy, klient **POWINIEN** odrzucić wszystkie buforowane strony i pobrać dane ponownie
  od początku.
- Listę lub zasób po otrzymaniu pasującego zdarzenia zmiany w
  `subscriptions/listen` strumieniu. Lekcja o
  [subskrypcjach](../../03-GettingStarted/19-subscriptions/README.md)
  przedstawia sam strumień.

### Unieważniaj wpis po otrzymaniu powiadomienia o zmianie

Specyfikacja mówi, że jeśli otrzymano istotne powiadomienie, gdy buforowana odpowiedź
jest nadal aktualna, powiadomienie **unieważnia** buforowaną
odpowiedź, którą należy od tej chwili uznawać za nieaktualną. W `2026-07-28`, powiadomienia o zmianach
przychodzą strumieniem, więc otrzymujesz je `subscriptions/listen` tylko wtedy, gdy blok
jest otwarty. `client.listen(...)` W SDK Pythona takie unieważnianie odbywa się

automatycznie **.**. Nie musisz pisać kodu
usuwającego wpisy. Gdy strumień nasłuchiwania jest otwarty, klient usuwa pasujące
wpisy przed przekazaniem zdarzenia do pętli:

| Zdarzenie | Wpisy usuwane przez SDK |
| --- | --- |
| Zmiana listy narzędzi | Buforowana `tools/list` pierwsza strona. |
| Zmiana listy promptów | Buforowana `prompts/list` pierwsza strona. |
| Zmiana listy zasobów | Buforowana `resources/list` i `resources/templates/list` pierwsza strona. Zmiana listy nie usuwa `resources/read` wpisów. |
| Zaktualizowano zasób | Buforowany `resources/read` wpis tylko dla tego URI. |

Zatem pierwszy odczyt po zdarzeniu dociera do serwera dokładnie raz, a
kolejny jest już obsługiwany z pamięci podręcznej. Jeśli dowiesz się o zmianie w inny sposób,
na przykład za pomocą webhooka, przy następnym odczycie samodzielnie przekaż `cache_mode="refresh"` .

`build_server(bus=...)` wiąże procedurę `subscriptions/listen` obsługi z magistralą zdarzeń
w pamięci, dzięki czemu testy mogą opublikować zmianę, gdy wpis jest
nadal aktualny.

## Bezpieczne współdzielenie magazynu pamięci podręcznej

Brama lub serwer obsługujący wielu użytkowników, który współdzieli magazyn, musi rozdzielać **konteksty
autoryzacji,**, a nie tylko użytkowników. Ten sam podmiot może mieć różne zakresy uprawnień,
tenants, dane uwierzytelniające lub efektywne uprawnienia. Specyfikacja mówi, że prywatne
pamięci podręczne **nie mogą** być współdzielone między kontekstami autoryzacji, w tym między
różnymi tokenami dostępu.

Pomocnicza funkcja `AuthorizationContext` w pliku [client.py](../../../../04-PracticalImplementation/caching/client.py) tworzy partycję
na podstawie wystawcy, podmiotu, tenanta, odbiorcy, efektywnych zakresów uprawnień, tożsamości
danych uwierzytelniających i wersji zasad autoryzacji. Sortuje zakresy przed zahaszowaniem
pól, więc ich kolejność nie zmienia partycji.

Ten przykładowy kod konfiguracyjny do uruchomienia korzysta z **danych testowych,**, a nie z rzeczywistego
uwierzytelniania. W aplikacji wypełniaj wszystkie pola z zaufanego oprogramowania
pośredniczącego uwierzytelniającego i autoryzującego, po zweryfikowaniu przez nie danych uwierzytelniających
i ustaleniu efektywnych uprawnień:

```python
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from client import AuthorizationContext

context = AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://contoso.example/mcp",
    scopes=frozenset({"profile:read"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)
store = InMemoryResponseCacheStore()
cache = CacheConfig(
    store=store,
    partition=context.cache_partition(),
    target_id="https://contoso.example/mcp",
)
```

- `partition` jest wymagane w przypadku niestandardowego magazynu. Nigdy nie używaj wyłącznie
  identyfikatora podmiotu ani nie ufaj wartości `clientInfo`, argumentowi narzędzia lub niezweryfikowanym deklaracjom tokenu przy
  wyborze partycji. Haszowanie pól nie weryfikuje danych uwierzytelniających ani nie nadaje uprawnień.
- `credential_id` to nieprzejrzysty identyfikator przypisany przez zaufane oprogramowanie pośredniczące do
  jednych zweryfikowanych danych uwierzytelniających. Zmieniaj go przy rotacji tokenu, nawet jeśli podmiot
  i zakresy uprawnień się nie zmieniły. Nie umieszczaj tokenów bearer w kluczach pamięci podręcznej ani logach.
- `policy_revision` zmienia się, gdy zmieniają się efektywne uprawnienia, na przykład przy
  odebraniu uprawnień bez wydania nowego tokenu. W tym przykładzie użyto zasad opartych na zakresach;
  uwzględnij dodatkowe role lub deklaracje, od których zależą Twoje zasady, albo
  wyłącz ponowne wykorzystanie pamięci podręcznej, jeśli nie potrafisz wiarygodnie rozpoznać równoważnych kontekstów.
- Utwórz nowy obiekt `Client` z nową partycją, gdy zmieni się **którekolwiek** z tych
  pól kontekstu, w tym zakresy uprawnień ograniczone dla tego samego podmiotu.
  Nie używaj ponownie starego klienta po zmianie autoryzacji.
- `target_id` identyfikuje serwer. Jest wymagane w przypadku niestandardowego magazynu, gdy
  serwer nie jest adresem URL, na przykład podprocesem stdio.

Uwierzytelniaj i autoryzuj użytkowników przed wyszukiwaniem prywatnych danych w pamięci podręcznej. TTL
nie przedłuża ważności poświadczenia i `cacheScope` nie zastępuje
kontroli dostępu do poszczególnych zasobów. Teksty profilu i wartości kontekstu w tym laboratorium to
dane testowe; laboratorium nie implementuje walidatora tokenów ani usługi uprawnień.

> [!WARNING]
> `share_public=True` udostępnia wpisy oznaczone przez serwer jako `"public"` wszystkim
> partycjom, które również ją włączyły. Włączaj tę opcję tylko na serwerach, którym ufasz, że będą poprawnie
> oznaczać swoje wyniki. Błędnie oznaczony prywatny wynik może wyciec
> między użytkownikami. Prywatne wpisy nigdy nie są współdzielone, niezależnie od tego ustawienia.

## Zliczaj żądania docierające do serwera

Test pamięci podręcznej, który sprawdza tylko stan klienta, może przejść, mimo że klient nadal
wywołuje serwer albo udostępnia dane jednego użytkownika innemu. Serwer w tym laboratorium
zapisuje każde żądanie odebrane przez swoje procedury obsługi jako `(method, cursor or
URI)` pary w `Counters.requests`. Port TypeScript zachowuje ten sam zapis
w `RequestLog`. Każdy test sprawdza ten zapis i używa zegara testowego
zamiast czekać na wygaśnięcie TTL.

| Scenariusz | Żądania docierające do serwera | Test w Pythonie | Test w TypeScript |
| --- | --- | --- | --- |
| Odczyt bez wpisu w pamięci podręcznej | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Ponowny odczyt przed upływem TTL | 0 dodatkowych | Ten sam test | Ten sam test |
| Odczyt po wygaśnięciu | 1 dodatkowe przy następnym odczycie. Samo wygaśnięcie nie wysyła żądania. | Ten sam test | Ten sam test |
| Różne kursory | 1 dla pierwszej strony, a następnie 1 dla każdego wywołania kontynuacji, nawet z powtórzonym kursorem | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Pusty kursor `""` | 1, wysłane jako kursor. Nie jest zwracana pierwsza strona z pamięci podręcznej. | Ten sam test w Pythonie oraz [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Zmiana użytkownika przy współdzielonym magazynie | 1 na kontekst autoryzacji dla prywatnego profilu, czyli 2 dla dwóch użytkowników. Żaden z nich nie zobaczy wpisu drugiego. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Lista zasobów zmieniona, gdy lista jest jeszcze aktualna | 1 dodatkowe, jednorazowo. Późniejsze odczyty znów trafiają do pamięci podręcznej, a odczytane wpisy pozostają w niej. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Zasób zaktualizowany | 1 dodatkowe tylko dla tego URI | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| Wymiana MRTR lub ponowienie zainicjowane seedem | Za każdym razem, w każdej rundzie: 2 na ukończony odczyt, 1 na ponowienie zainicjowane seedem | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

Port [TypeScript](typescript/README.md) ma kilka różnic, które można
zauważyć w liczbach. Jego klient przechodzi przez każdą stronę przy wywołaniu bez kursora
`listResources()` i buforuje połączoną listę, więc odczyt listy bez wpisu w pamięci podręcznej wysyła tutaj dwa
żądania. Nie usuwa z pamięci podręcznej stron po `-32602`, więc laboratorium odświeża
je samodzielnie. Jego `readResource()` również buforuje wynik uzyskany za pomocą
`input_required`, dlatego laboratorium TypeScript przeprowadza rundy MRTR poza pamięcią podręczną.

### Mierz osobno stabilność prefiksu promptu

Trafienie w pamięć podręczną katalogu oszczędza żądanie MCP. Pamięć podręczna promptu dostawcy modelu
pozwala zaoszczędzić coś innego: ponownie wykorzystuje wcześniejsze przetwarzanie tylko wtedy, gdy początek promptu jest
identyczny bajt po bajcie jak poprzednio. To dwie różne wartości, więc
mierz je osobno.

[client.py](../../../../04-PracticalImplementation/caching/client.py) renderuje katalog na potrzeby promptu modelu za pomocą
`catalog_prompt_prefix()`. Zachowuje kolejność serwera i pomija
wszystko, co zmienia się przy każdym pobraniu. W pięciu turach modelu (odczyt bez wpisu w pamięci podręcznej, ponowny odczyt, odczyt po wygaśnięciu,
po zmianie listy, a następnie ponowny odczyt),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
zapisuje obie wartości:

| Pomiar | Wynik z pięciu tur | Dlaczego |
| --- | --- | --- |
| Współczynnik trafień w pamięć podręczną katalogu | 2 z 5 odczytów pierwszej strony | Wygaśnięcie i zmiana listy wymuszają ponowne pobranie. |
| Stabilny prefiks promptu | 1 unikatowy prefiks | Zawartość katalogu się nie zmieniła, więc ponowne pobranie renderuje te same bajty. |
| Prefiks z sygnaturą czasu pobrania | 5 unikatowych prefiksów | Jedna zmienna wartość uniemożliwia ponowne użycie pamięci podręcznej promptu, nawet przy trafieniu w pamięć podręczną katalogu. |

Niski współczynnik trafień w pamięć podręczną katalogu nie musi oznaczać utraty możliwości ponownego użycia pamięci podręcznej promptu, a
wysoki współczynnik tego nie gwarantuje. Ćwiczenie: renderuj tekst przeznaczony dla modelu wyłącznie na podstawie
zawartości katalogu, w stabilnej kolejności, i nie umieszczaj sygnatur czasu ani identyfikatorów żądań
w prefiksie promptu. Buforowanie promptów należy do dostawcy modelu,
a nie do MCP; to laboratorium nie wywołuje modelu ani nie mierzy pamięci podręcznej dostawcy.

### Sprawdź, czy test izolacji może zakończyć się niepowodzeniem

Ćwiczenie: po napisaniu testu izolacji zepsuj chroniony przez niego kod i
sprawdź, czy test kończy się niepowodzeniem z oczekiwanego powodu. W pliku
[client.py](../../../../04-PracticalImplementation/caching/client.py)zmień `cache_partition()` tak, aby zwracało ten sam ciąg dla
każdego kontekstu, a następnie uruchom:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob otrzymuje teraz profil Alice z pamięci podręcznej, a test kończy się niepowodzeniem. Wynik
zawiera:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Cofnij zmianę i ponownie uruchom test, zanim przejdziesz dalej. Test, który nadal
przechodzi przy stałej partycji, nie dowodzi, że użytkownicy są od siebie odizolowani.

## Weryfikowanie działania

Testy [buforowania](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) uruchamiają rzeczywistych klientów SDK
wobec tego serwera. Używają zegara testowego zamiast czekać. Weryfikują, że:
obowiązują następujące zasady:

- Wskazówka dotycząca listy jest respektowana dokładnie do chwili, gdy upłynie `ttlMs` , po czym lista jest pobierana ponownie.
- Strony kontynuacji zawsze docierają do serwera, a nieaktualny kursor usuwa z pamięci podręcznej
  pierwszą stronę.
- `ttlMs: 0`, `refresh`oraz `bypass` działają zgodnie z opisem w powyższej tabeli.
- We współdzielonym magazynie drugi użytkownik pobiera prywatne wyniki ponownie. Gdy na obu klientach włączono
  `share_public` , wyniki publiczne są ponownie wykorzystywane, ale
  prywatne nie.
- Ten sam podmiot ponownie wykorzystuje prywatny wpis tylko przy tym samym kontekście autoryzacji. Ograniczenie zakresu uprawnień, rotacja poświadczenia, zmiana wersji polityki
  lub inny dzierżawca każdorazowo wymusza świeży odczyt, nawet przy włączonym
  . `share_public=True`.
- Odczyty bez wpisu w pamięci podręcznej, ponowne i po wygaśnięciu, różne kursory, zmiana użytkownika, zmiana listy, aktualizacja zasobu i rundy MRTR wysyłają dokładnie tyle żądań, ile podano w
  tabeli liczby żądań
  [Stabilność prefiksu promptu jest mierzona osobno, niezależnie od współczynnika trafień w pamięć podręczną katalogu:](#count-the-requests-that-reach-the-server).
- jeden prefiks w pięciu turach, z czego tylko dwie trafiają w pamięć podręczną.
  Udokumentowany klient wypisuje wynik pokazany wcześniej.
- Testy

stronicowania [sprawdzają, że](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) pusty kursor i pominięty kursor są obsługiwane osobno.
Uruchom z tego katalogu zestaw testów w Pythonie:

Aby uruchomić te same scenariusze w TypeScript, skorzystaj z

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

portu TypeScript
[Dalsza nauka](typescript/README.md).

## Sprawdź

**Serwer zwraca:** dla `ttlMs: 300000` . Czy klient powinien wywoływać `tools/list`co pięć minut? Nie. TTL określa, jak długo
kopia pozostaje aktualna. Pobierz listę ponownie, gdy będzie potrzebna, jeśli `tools/list` kopia jest nieaktualna.
Następnie dowiedz się, jak zdarzenia zmian zastępują odpytywanie, w lekcji o
subskrypcjach

, albo
[wróć do](../../03-GettingStarted/19-subscriptions/README.md)praktycznej implementacji
Pochodzenie źródeł [, a także](../README.md).

## oraz

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`dla `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` portu TypeScript `@modelcontextprotocol/server@2.4.0`
  Specyfikacja buforowania [oraz](typescript/README.md).
- [dziennik zmian z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  Specyfikacja stronicowania [identyfikuje serwer. Jest wymagane w przypadku niestandardowego magazynu, gdy](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [serwer nie jest adresem URL, na przykład podprocesem stdio.](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->