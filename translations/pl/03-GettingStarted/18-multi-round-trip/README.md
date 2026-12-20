# Wielokrotna wymiana z udziałem użytkownika

Ta lekcja dotyczy [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Poproś użytkownika o wybór stylu notatki, nie utrzymując pierwotnego żądania narzędzia
otwartym. Serwer zwraca `input_required`; klient uzyskuje decyzję i
ponawia żądanie z nowym identyfikatorem żądania. Narzędzie jedynie wyświetla podgląd tekstu: nie wywołuje
modelu, nie zapisuje pliku ani nie wykonuje żadnego działania w świecie rzeczywistym.

## Cele nauki

- Informuj o obsłudze elicitation formularzy w możliwościach klienta w każdym żądaniu.
- Rozpoznawaj `input_required`, `inputRequests`, a także chronione `requestState`.
- Odsyłaj niezmieniony stan za pomocą `inputResponses` i nowego identyfikatora JSON-RPC.
- Obsługuj akceptację, odmowę, anulowanie, nieprawidłowe odpowiedzi i wygasły stan.
- Powiąż kontynuację z wywołującym i argumentami, nie twierdząc, że zapobiega
  ponownemu odtworzeniu ani nie traktując danych użytkownika jako autoryzacji.
- Odrzucaj `resultType` którego klient nie rozpoznaje, zamiast traktować je
  jako zakończone.
- Zbieraj sekret za pomocą elicitation w trybie URL: pokaż dokładny adres docelowy, poproś
  o zgodę, nigdy nie pobieraj danych z wyprzedzeniem i ponów pierwotne żądanie, aby uzyskać wynik.

## Wymagania wstępne

Ukończ [lekcję klienta](../02-client/README.md) oraz
[żądania bezstanowe](../17-stateless-core/README.md). Wybierz implementację:

| Język | Środowisko uruchomieniowe | Przypięta wersja SDK | Instrukcje |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Rozwiązanie w Pythonie](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Pakiety modułowe 2.4.0; adapter Node 2.1.2 | [Rozwiązanie w TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` oraz integracja ASP.NET Core 2.4.1 | [Rozwiązanie w języku C# —](solution/dotnet/README.md) |

Nie są wymagane żadne zasoby w chmurze ani dane uwierzytelniające modelu. Są to wersje docelowe w repozytorium,
a nie najwcześniejsze wersje z obsługą; zobacz
[tabelę minimalnych obsługiwanych wersji](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java ma tylko klienta działającego w trybie URL; zobacz
[Ćwiczenie wyrównujące funkcjonalność (Java)](#parity-exercise-java). Rust nie jest tu zaimplementowany;
jego brak nie świadczy o ograniczeniach funkcji SDK.

## Uruchom i obserwuj wymianę

Postępuj zgodnie z plikiem README dla danego języka. Domyślnie klient uruchamia rzeczywisty serwer STDIO.
W przypadku HTTP uruchom serwer za pomocą `--http`, a następnie przekaż
`--url http://127.0.0.1:8018/mcp` klientowi.

| Etap | Rzeczywiste działanie |
| --- | --- |
| Przed wprowadzeniem danych | Klient wywołuje `preview_note` z `topic: "MCP"` metadanymi możliwości elicitation formularzy. |
| Wymagane wprowadzenie danych | Serwer kończy to żądanie, zwracając `resultType: "input_required"`, czyli `style` żądanie wprowadzenia danych, którego metoda to `elicitation/create`, oraz chroniony stan kontynuacji. |
| Decyzja użytkownika | Klient pyta o `brief`, `detailed`, `decline`, lub `cancel`. Nierozpoznane dane wejściowe nie oznaczają zgody. Serwer nie wysyła żądania do klienta. |
| Ponowienie | Klient wywołuje to samo narzędzie z tymi samymi argumentami, nowym identyfikatorem JSON-RPC, dokładnym `requestState`i `inputResponses.style`. Wszystkie wymagane metadane są wysyłane ponownie. |
| Zakończenie | Serwer weryfikuje stan i odpowiedź, a następnie zwraca `resultType: "complete"`. Akceptacja `brief` powoduje `brief note about MCP`; odmowa/lub anulowanie powoduje zwrócenie błędu bez notatki. |

W Pythonie i TypeScript oba wywołania są jawnie pokazane. Implementacja w C# korzysta z programu obsługi elicitation SDK
i automatycznego ponowienia; testy przewodowe weryfikują nowy identyfikator,
niezmieniony stan, argumenty i odpowiedź na wprowadzone dane, zamiast zakładać ich poprawność.

Żądanie wprowadzenia danych w formularzu bez tej możliwości zwraca `-32021`. Python i C#
jawnie sprawdzają ją przy każdym wywołaniu narzędzia. Pomocnicza funkcja elicitation w TypeScript sprawdza
przy zwracaniu żądania wprowadzenia danych, również przy ponownym pytaniu po braku odpowiedzi.
Nie wymaga elicitation, aby zwrócić podgląd, który jest już kompletny. Wszyscy trzej
klienci SDK nadal deklarują obsługę formularzy w ponawianych żądaniach.

### Sprawdź `resultType` zanim podejmiesz działanie

Protokół [podstawowy](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
określa trzy zasady dotyczące wyników:

- Wynik **MUSI** zawierać `resultType`. Serwer działający w wersji protokołu 2026-07-28,
  który pomija ten element, zwraca nieprawidłowy wynik.
- Wartość `resultType` nierozpoznana przez klienta **MUSI** zostać uznana za
  nieprawidłową. Obsługiwany zestaw obejmuje podstawowe wartości, `complete` oraz
  `input_required`, a także wartości z rozszerzeń deklarowanych w
  możliwościach. Ten klient niczego takiego nie deklaruje.
- Klienci **MUSZĄ** traktować brak `resultType` jako `complete` tylko w celu zachowania
  zgodności wstecznej z serwerami działającymi w starszych wersjach protokołu, które
  nie wysyłają tego pola.

SDK Python odrzuca wynik narzędzia bez `resultType` w połączeniu działającym w wersji 2026-07-28,
ale akceptuje nieznany ciąg, taki jak `"mystery"`. Klienci
w Pythonie usuwają tę lukę za pomocą prostego `known()` sprawdzenia, które zgłasza błąd
zamiast wyświetlać wynik. `test_result_type.py` potwierdza oba przypadki w odniesieniu do
rzeczywistego serwera.

## Chroń stan kontynuacji

> [!WARNING]
> Tryb HTTP wykorzystuje publiczne tożsamości demonstracyjne `Bearer local-alice` oraz
> `Bearer local-bob`. Nie są one produkcyjnym uwierzytelnianiem: inny lokalny
> użytkownik może podszyć się pod dowolną z nich. Nasłuchujące serwery wiążą się z adresem loopback, ograniczają nagłówek Host
> i odrzucają nagłówki Origin przeglądarki. Nie udostępniaj ich ani nie tuneluj.

Serwer ustala tożsamość na tej lokalnej granicy, nigdy na podstawie `clientInfo`
ani argumentu narzędzia. W STDIO granicę wyznacza proces, a `local-process`.
wdrożenia produkcyjne wymagają niezależnie weryfikowanych danych uwierzytelniających i autoryzacji dla każdego wywołania.
—

| Implementacja | Ochrona stanu |
| --- | --- |
| Python | `RequestStateSecurity` z losowym kluczem lokalnym dla procesu, terminem ważności, powiązaniem żądania SDK i funkcją zwrotną wiążącą wywołującego. |
| TypeScript | `createRequestStateCodec` z losowym kluczem i terminem ważności; podpisane powiązanie metody/z wywołującym oraz chronione wartości tool/i topic, sprawdzane przy ponowieniu. Token jest podpisany, **a nie zaszyfrowany**. |
| C# | Ochrona danych ASP.NET Core z kluczami efemerycznymi i ograniczeniem czasowym; chronione dane wywołującego, metody, narzędzia i topic są sprawdzane przy ponowieniu. Klucze nie są zapisywane w profilu użytkownika. |

Stan wygasa po dziesięciu minutach. Testy ustawiają `SAMPLE_STATE_TTL_SECONDS=1` na
aby sprawdzić wygaśnięcie bez długiego oczekiwania. Wszystkie implementacje tracą klucze po
ponownym uruchomieniu. Rzeczywiste wdrożenie wieloinstancyjne wymaga bezpiecznie współdzielonych kluczy i
spójnej granicy tożsamości.

Tokeny powinny być nieprzejrzyste dla klientów; nie umieszczaj w nich sekretów. Integralność i
wygaśnięcie nie sprawiają, że token jest jednorazowy. Test celowo ponawia prawidłową
kontynuację i otrzymuje ten sam nieszkodliwy podgląd. Narzędzie modyfikujące dane
wymagałoby trwałej idempotencji powiązanej z wywołującym albo transakcyjnego zużycia nonce.
Walidacja danych wejściowych i zgoda użytkownika nie zastępują autoryzacji.

## Zweryfikuj działanie

Każdy język uruchamia te same pięć testów na rzeczywistym serwerze SDK. Obejmują one
oba transporty, rzeczywistych klientów SDK, deklarowane możliwości, akceptację/odmowę/
anulowanie, nieprawidłowe style, brak odpowiedzi, manipulacje, zmiany wywołującego/i topic,
wygaśnięcie oraz bezpieczne ponowienie. Przekazujący rejestrator HTTP sprawdza
nowy identyfikator ponowionego żądania klienta SDK i dokładne odesłanie stanu. Testy przekazują deterministyczne odpowiedzi wyłącznie
klientowi uruchomionemu przez test; zwykły klient czeka na wybór użytkownika.

Użyj Inspector 2.18.0 w trybie nowoczesnym, aby wykryć każdy serwer i wyświetlić listę `preview_note`.
Zarejestrowane sprawdzenie Inspector 2.17.0 obejmowało **wykrywanie narzędzi,**, a nie interaktywne zakończenie MRTR;
do pełnej wymiany danych wejściowych użyj klienta SDK lub testów.

Testy HTTP rozpoczynają się dopiero po otrzymaniu przez serwer rzeczywistego `server/discover`
żądania. Wspólny `readiness.py` mechanizm pomocniczy ponawia próbę z narastającym opóźnieniem przez maksymalnie 20
sekund, a następnie kończy się niepowodzeniem, podając ostatni błąd, dzięki czemu wolniejszy komputer nie powoduje
fałszywego niepowodzenia. Serwery zaczynają nasłuchiwać, zanim wyświetlą swój adres URL.

## Pytaj w przeglądarce, nie ujawniając danych uwierzytelniających

Formularz przypomina głośną odpowiedź na pytanie recepcjonisty: recepcjonista
słyszy odpowiedź i przekazuje ją dalej. Tryb URL przypomina sytuację, w której recepcjonista wskazuje
prywatną kabinę należącą do banku. Wpisujesz PIN w kabinie, a recepcjonista go
nie słyszy. Po powrocie recepcjonista ponownie pyta bank, a bank informuje, czy
zakończyłeś.

W tym laboratorium recepcjonistą jest klient MCP, kabiną — mała strona hostowana przez
serwer pod adresem `127.0.0.1`, a ponowne pytanie to ponowienie pierwotnego wywołania
narzędzia. To `demo_forecast` narzędzie potrzebuje fikcyjnego klucza API, zanim zwróci
fikcyjną prognozę pogody. Klucz nigdy nie trafia do klienta, jego dzienników ani modelu.
Ta część jest zaimplementowana wyłącznie w Pythonie.

### Wybierz tryb formularza lub URL

| | Tryb formularza (`preview_note`) | Tryb URL (`demo_forecast`) |
| --- | --- | --- |
| Serwer wysyła | `mode: "form"`, `message`, oraz `requestedSchema` | `mode: "url"`, `message`, oraz `url`; bez pól |
| Użytkownik odpowiada | W interfejsie klienta | Na stronie serwera, w przeglądarce |
| Klient zwraca | `accept` z `content`, `decline`, lub `cancel` | `accept` (wyłącznie zgodę), `decline`, lub `cancel`; bez treści |
| Kto widzi odpowiedź | Klient, a następnie serwer | Tylko serwer |
| Zastosowanie | Niewrażliwe wybory, na przykład styl notatki | Hasła, klucze API, tokeny dostępu, dane płatnicze |
| Zgoda klienta | `elicitation.form` (pusty `elicitation` obiekt również oznacza tryb formularza) | `elicitation.url` |

> [!IMPORTANT]
> Serwery **NIE MOGĄ** używać trybu formularza do żądania haseł, kluczy API, tokenów
> dostępu ani danych płatniczych i **MUSZĄ** używać w tym celu trybu URL
> ([Elicitation: model interakcji z użytkownikiem](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Nigdy nie dodawaj pola hasła do formularza, nawet w demonstracji.

### Prześledź wymianę

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **Zadeklaruj obsługę.** Klient deklaruje
   `{"elicitation": {"form": {}, "url": {}}}` w każdym żądaniu
   `_meta["io.modelcontextprotocol/clientCapabilities"]`. Serwery **NIE MOGĄ**
   wysyłać trybu, którego klient nie obsługuje
   ([możliwości](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Bez `url`, serwer zwraca błąd `-32021` z
   `data.requiredCapabilities` i nie tworzy odnośnika. Nie ma możliwości zastąpienia go formularzem,
   ponieważ sekretów nie można zbierać w trybie formularza. SDK Python deklaruje oba tryby
   zawsze, gdy przekażesz dowolne `elicitation_callback`, więc `url_client.py` anuluje
   żądania formularza, których nie wyświetla.
2. **Powiąż bez ujawniania danych.** Odnośnik kończy się losowym identyfikatorem o długości 32 znaków. Nie zawiera
   nazwy użytkownika, miasta ani klucza. Serwer przechowuje właściciela i termin ważności we własnej
   pamięci, a ten sam identyfikator umieszcza w `requestState`, które `MCPServer` zabezpiecza, aby
   klient nie mógł go odczytać ani zmienić.
3. **Poproś o zgodę.** Klient pokazuje, który serwer wysyła żądanie, podaje powód,
   pełny URL i wyróżnioną nazwę hosta, a także ostrzeżenia o Punycode, tekście
   poprzedzającym `@`, a także o stronach innych niż HTTPS. Tylko `open` otwiera przeglądarkę; każda inna
   odpowiedź oznacza anulowanie. Klient nigdy nie pobiera adresu URL ani jego metadanych.
4. **Dokończ poza pasmem.** Strona przyjmuje klucz tylko od tej samej osoby,
   która rozpoczęła żądanie, wyłącznie z własnego źródła i tylko raz.
5. **Ponów żądanie, aby uzyskać wynik.** `accept` oznacza „wyrażam zgodę”, a nie „zakończyłem”.
   Klient ponawia pierwotne `tools/call` z nowym identyfikatorem JSON-RPC,
   tymi samymi argumentami, dokładnym `requestState`i `inputResponses.connect`.
   Serwer sprawdza własny magazyn. Jeśli strona nie jest gotowa, serwer
   zwraca kolejne `input_required` z tym samym odnośnikiem, a klient nie
   prosi ponownie o zgodę
   ([Żądania w trybie URL](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Wersja 2026-07-28 usunęła `notifications/elicitation/complete` i pole
`elicitationId` . Klient poznaje wynik, ponawiając pierwotne
żądanie, a serwery, które muszą korelować ponowienia, umieszczają własny identyfikator w
`requestState` ([pozycji 11 dziennika zmian](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Nie czekaj na powiadomienie o zakończeniu.

### Uruchom laboratorium trybu URL

W `solution/python`, ze środowiskiem z
[Rozwiązanie w Pythonie](solution/python/README.md) aktywnym:

```powershell
python -W error url_client.py
```

Wpisz `open`. Domyślna przeglądarka otworzy stronę. Zaloguj się jako `local-process`,
wpisz zmyślony klucz, np. `demo-key-12345` (8–64 liter, cyfr, łączników lub
podkreśleń), i wybierz **Połącz**. Wróć do terminala i naciśnij Enter.
Port i identyfikator łącza różnią się przy każdym uruchomieniu:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

Jeśli naciśniesz Enter przed zakończeniem, zobaczysz drugi
`input_required` wiersz i `The server says the browser step isn't finished yet.`
Uruchom ponownie i wpisz `decline` , aby zobaczyć wyraźny wynik niepowodzenia:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Użyj `--no-browser` , aby wyświetlić URL zamiast otwierać przeglądarkę. W przypadku HTTP
uruchom `python -W error url_server.py --http` w jednym terminalu, a
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` w drugim.
Klient wysyła `Bearer local-alice`, więc zaloguj się na stronie jako `local-alice`.
Te logowania demonstracyjne są publiczne; prawdziwa strona używa własnego logowania, np.
sesji OpenID Connect.

### Jak laboratorium spełnia zasady bezpieczeństwa

Wszystkie zasady pochodzą ze strony
[elicitation (prośby o dane)](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
o ile nie zaznaczono inaczej.

| Zasada | Siła | W tym laboratorium |
| --- | --- | --- |
| Pokaż, który serwer prosi o informacje | Klient **MUSI** | Monit podaje nazwę serwera i jego transport. |
| Zapewnij wyraźne opcje odmowy i anulowania | Klient **MUSI** | `decline` i `cancel` w monicie; `cancel` podczas oczekiwania. |
| Nie pobieraj z wyprzedzeniem URL ani jego metadanych | Klient **NIE MOŻE** | Klient nigdy nie łączy się ze stroną; testy zliczają każde żądanie do strony. |
| Nie otwieraj URL bez wyraźnej zgody | Klient **NIE MOŻE** | Tylko `open` otwiera przeglądarkę. |
| Pokaż pełny URL przed uzyskaniem zgody | Klient **MUSI** | `Full URL:` wiersz, z kodowaniem znaków spoza ASCII. |
| Wyróżnij domenę; ostrzegaj o Punycode | Klient **POWINIEN** | `Destination: >>> host <<<` i ostrzeżenia. |
| Otwórz URL tak, aby klient i model nie widziały treści ani danych wejściowych | Klient **MUSI** | Otwiera go przeglądarka systemowa; klient nigdy nie odczytuje strony. |
| Żadne dane użytkownika końcowego ani dostęp uwierzytelniony z wyprzedzeniem w URL | Serwer **NIE MOŻE** | Łącze zawiera tylko losowy identyfikator; strona nadal wymaga zalogowania. |
| Użytkownik, który kończy ten krok, jest tym samym użytkownikiem, który go rozpoczął | Serwer **MUSI** | Logowanie na stronie musi odpowiadać użytkownikowi wywołującemu, który utworzył łącze. |
| Powiąż elicitation z tożsamością klienta i użytkownika | Serwer **MUSI** | Łącze i zapieczętowany `requestState` są powiązane z użytkownikiem wywołującym. |
| Dane uwierzytelniające nie przechodzą przez klienta; serwer nie wysyła ich do klienta | **MUSI** ([sekcja dotycząca przepływów OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Wynik narzędzia informuje tylko, że klucz pozostał na serwerze. |
| Obsłuż odmowę i anulowanie | Serwer **MUSI** | Serwer odrzuca łącze i zwraca wynik błędu. |
| Używaj HTTPS poza środowiskiem programistycznym | Serwer **POWINIEN** | HTTP przez loopback jest przeznaczony wyłącznie do tego laboratorium. |

Te rozwiązania są ćwiczeniowe, a nie wymagane przez protokół: każde łącze działa raz i
wygasa wraz ze stanem żądania po dziesięciu minutach, a strona sprawdza `Host`
oraz `Origin` i wysyła `no-store` oraz restrykcyjną politykę Content Security Policy.
Tryb URL łączy się z usługą innej firmy; nie służy do logowania do serwera MCP.
Serwery **NIE MOGĄ** polegać na trybie URL przy autoryzowaniu użytkowników.

### Weryfikacja trybu URL

W `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Oczekuj `Ran 27 tests` oraz `OK`. Testy odpowiadają w imieniu użytkownika za pomocą wstrzykniętych
wywołań zwrotnych i działają jak przeglądarka, używając lokalnego klienta HTTP, więc żadna prawdziwa przeglądarka
nie zostaje otwarta.

| Co zostało potwierdzone | Testy w `test_url_mode.py` o ile nie zaznaczono inaczej |
| --- | --- |
| Lokalna zgoda | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Dokładny cel i zgoda | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Brak pobierania z wyprzedzeniem | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Nieprzejrzysta korelacja | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Sekret pozostaje poza klientem | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Ponowna próba w celu uzyskania wyniku; brak `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Formularz a URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Odmowa to wyraźny wynik niepowodzenia | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Ten sam użytkownik rozpoczyna i kończy | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Nieznany `resultType` jest nieprawidłowy | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Ćwiczenie z zapewniania zgodności (Java)

Przenieś klienta trybu URL do nowoczesnego API Java SDK
(`io.modelcontextprotocol.modern`). Przykładowe rozwiązanie znajduje się w
[kliencie trybu URL w Javie](solution/java/README.md). To tylko klient; komunikuje się
z Pythonem `url_server.py`.

1. Ogłaszaj `elicitation.url` w możliwościach klienta w każdym żądaniu.
2. Gdy narzędzie zwraca `input_required` z żądaniem trybu URL, wyświetl
   nazwę serwera, pełny URL i host, a następnie odczytaj `open`, `decline`, lub
   `cancel`.
3. Otwórz URL dopiero po `open`, przez `java.awt.Desktop.browse` lub przez
   wyświetlenie go. Nie wysyłaj z klienta żadnego żądania HTTP pod ten adres.
4. Ponów pierwotne `tools/call` z nowym identyfikatorem żądania, tymi samymi
   argumentami, dokładnym `requestState`, i `inputResponses.connect`.
5. Odrzuć każde `resultType` inne niż `complete` lub `input_required`.
6. Wskaż `url_server.py --http` i sprawdź, czy wyświetla te same wiersze
   `complete:` i `error: decline:` co klient w Pythonie.

Przykładowe rozwiązanie zawiera 4 testy JUnit, a `parity_check.py` uruchamia 6 scenariuszy
porównujących wiersz po wierszu transkrypcje Javy i Pythona. Pozostaje jedna luka:
Java SDK 2.2.0 akceptuje wynik bez `resultType` jako `complete`, nawet z serwera
2026-07-28, co odnotowuje test zgodności. Otwieranie prawdziwej przeglądarki jest
**NIEZWERYFIKOWANE**; zautomatyzowane testy używają `--no-browser`.

## Co to zastępuje

Elicitation korzysta z aktualnego wzorca
[MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Nie zmienia przestarzałych ładunków Sampling ani Roots w zalecane API.
Do generowania modeli używaj istniejących
[klientów bezpośrednio korzystających z dostawcy](../03-llm-client/README.md) lub
[wywołaj model bezpośrednio (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Do przekazywania kontekstu używaj [argumentów dokumentów z listy dozwolonych](../17-stateless-core/README.md).
Zobacz [gdzie przeniesiono lekcję 3.14](../14-sampling/README.md) oraz
[przestarzały rejestr](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Pochodzenie źródeł

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  oraz `src/mcp/server/mcpserver/tools/base.py`;
  [przewodnik MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  i `packages/server/src/server/requestStateCodec.ts`
  ([źródło](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  i `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([źródło](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- Tryb URL korzysta z zainstalowanych `mcp==2.3.0` typów `ElicitRequestURLParams` i
  `InputRequiredResult` (`mcp_types/_types.py`). Możliwości klienta pochodzą
  z `ClientSession` (`mcp/client/session.py`), który deklaruje jednocześnie tryby formularza i URL, gdy ustawiono
  . `elicitation_callback` Specyfikacja:
- elicitation [żądania wieloetapowe](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [SEP-2322 (zasady)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` oraz](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  dziennik zmian [Zarejestrowane przebiegi i ograniczenia opisano w](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

raporcie migracji [Wróć do](../../working/mcp-2026-07-28-migration.md).
ścieżki nauki modułu [.](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->