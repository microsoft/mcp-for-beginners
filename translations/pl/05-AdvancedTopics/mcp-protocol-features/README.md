# Funkcje protokołu w bezstanowej aplikacji MCP

Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
We wszystkich wykonywalnych przykładach w Pythonie użyto **3.13.17** oraz oficjalnego `mcp` SDK
**2.3.0**. Zainstaluj [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) dla
`pytest` **9.2.0** i przypiętego zestawu zależności.

**Etap 5 · Zaawansowany · Szacowany czas: 60–120 minut**, bez konfiguracji, pobierania
i udostępniania zasobów w chmurze. Ukończ [Moduł 09](../../09-CaseStudy/README.md),
a następnie przygotuj [lokalne środowisko testowe](../README.md#run-and-validate).
Czas życia (TTL) określa, jak długo można ponownie używać wyniku z pamięci podręcznej.
JSON-RPC to format komunikatów używany w żądaniach, odpowiedziach i błędach.
Zdarzenia wysyłane przez serwer (SSE) przesyłają zdarzenia serwera przez HTTP.

## Cele nauki

- Odkrywaj możliwości serwera bez uzgadniania inicjalizacji.
- Korzystaj z narzędzi, zasobów, szablonów zasobów i promptów.
- Zgłaszaj postęp w ramach żądania i sprzątaj po anulowanych operacjach.
- Wykonaj żądanie wymagające wielu obiegów (MRTR).
- Rozróżniaj błędy protokołu od niepowodzeń wykonania narzędzia.
- Stosuj aktualne wskazówki dotyczące pamięci podręcznej, reguły logowania i granice rozszerzeń.

## Uruchamianie rzeczywistych przykładów

Zawartość `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Pliki [serwera](../../../../05-AdvancedTopics/samples/advanced_server.py) i
[klienta](../../../../05-AdvancedTopics/samples/advanced_client.py) stanowią wykonywalne źródło tej
lekcji. Klient uruchamia rzeczywisty podproces stdio za pomocą `sys.executable`,
używa `Client(..., mode="2026-07-28")`, a także wywołuje odkrywanie, wyświetlanie narzędzi,
odczyt zasobu, pobieranie promptu i narzędzie wywołujące użytkownika. Nie wywołuje
`initialize()` ani nie udostępnia Roots, Sampling ani Logging.

Klient wyświetla `Protocol: 2026-07-28 complete`, listę narzędzi, zasób
oraz wyniki działania narzędzi brief i observation. Polecenie testowe wyświetla
podsumowanie/powodzeń i niepowodzeń. Jeśli `mcp` import się nie powiedzie, aktywuj środowisko zgodnie z instrukcjami z
konfiguracji [modułu](../README.md#run-and-validate) i ponownie uruchom polecenia.

## Odkrywanie i metadane żądań

`server/discover` udostępnia obsługiwane wersje, możliwości i tożsamość
serwera. Każde żądanie zawiera niezależnie swoją wersję oraz możliwości
klienta w `_meta`; zaleca się identyfikację klienta. SDK
ustawia te pola. Odkrywanie nie tworzy uwierzytelnionej sesji ani nie przyznaje
uprawnień. Nie traktuj metadanych tożsamości klienta jako dowodu tożsamości wywołującego.

Klient jawnie wywołuje `client.session.send_discover("2026-07-28")`,
weryfikuje zwrócone `DiscoverResult`, a następnie przyjmuje je. W SDK 2.3.0 wymuszenie
nowoczesnego trybu może wstępnie wypełnić syntetyczne dane odkrywania; samo wywołanie
`session.discover()` później nie dowodzi, że odbyło się sondowanie przewodowe.
Przyjęcie rzeczywistego wyniku aktualizuje lokalne metadane bez tworzenia
sesji protokołu.

Pomyślne zwykłe wyniki zawierają `resultType: "complete"`. Odkrywanie,
listy, odczyty zasobów i listy szablonów zasobów zawierają również `ttlMs`
oraz `cacheScope`. TTL równy zero oznacza brak ponownego użycia w ramach okresu świeżości. Prywatne dane z pamięci podręcznej
muszą pozostać ograniczone do uprawnionego użytkownika, nawet jeśli URI zasobu jest takie samo.
Zwracaj deterministyczną kolejność narzędzi; nie musi być alfabetyczna.

## MRTR

Narzędzie `prepare_brief` wymaga wyboru niesensytywnej grupy odbiorców:

1. Klient wywołuje narzędzie z tematem.
2. Serwer sprawdza możliwości klienta w zakresie elicitation i zwraca
   `InputRequiredResult` z żądaniem `elicitation/create` oraz schematem obiektu.
3. Klient zbiera informację o odbiorcach i ponawia wywołanie tego samego narzędzia, przekazując
   `inputResponses`, z nowym identyfikatorem żądania JSON-RPC.
4. Serwer odczytuje `ctx.input_responses`, weryfikuje odpowiedź i zwraca
   ukończony brief.

Wysokopoziomowy `Client` obsługuje ponawianie wywołań za pomocą wywołania zwrotnego. Test również
używa `client.session.call_tool(..., allow_input_required=True)` do sprawdzenia
wyniku pośredniego i jawnego przekazania odpowiedzi. Starszy mechanizm pomocniczy
`ctx.elicit()` SDK 2.3.0 do kanału zwrotnego celowo **nie** jest używany przez nowoczesny
serwer. Przed zweryfikowaniem odpowiedzi nie są wykonywane żadne operacje powodujące skutki uboczne.

Nieprzezroczysty `requestState`— jeśli występuje — musi być zwrócony bez zmian. Chroń
stan serwera wpływający na dostęp lub logikę biznesową, wiążąc go z integralnością, tożsamością podmiotu,
parametrami żądania i terminem wygaśnięcia. Jednorazowe operacje wymagają również ochrony
przed ponownym odtworzeniem po stronie serwera. Ten przykład z odczytem odbiorców nie wymaga stanu kontynuacji
i nie traktuje elicitation jako uwierzytelnienia ani zatwierdzenia operacji.

## Postęp i anulowanie

`stream_observations` przetwarza ograniczoną partię danych syntetycznych. Każdy ukończony
rekord generuje `ctx.report_progress(...)`; wynik jest zwracany dopiero po
ukończeniu całej partii. Klient przekazuje wywołanie zwrotne postępu, aby otrzymywać te
powiadomienia przypisane do żądania.

Korzystaj z operacji await uwzględniających anulowanie, ograniczaj partie, ustalaj terminy `finally`
i sprzątaj po zakończeniu. Nie przechwytuj `BaseException` ani nie tłum anulowania. Anulowanie
żądania MCP nie cofa zapisu w systemie dalszego przetwarzania. Przed ponowieniem nieudanego
żądania zdecyduj, czy aplikacja potrzebuje klucza idempotencji.

Długotrwałe powiadomienia o zmianach należą do `subscriptions/listen`, strumienia POST odpowiedzi, na który wyrażono zgodę,
a nie do samodzielnego żądania GET ani kanału SSE obejmującego całą sesję.
Postęp pojedynczej operacji pozostaje w strumieniu odpowiedzi tej operacji.

## Zasoby, prompty i błędy

Serwer udostępnia `lesson://catalog`, szablon
`lesson://documents/{document}`oraz `review_evidence`. Parametr dokumentu
jest ograniczony do dozwolonych wartości, a nie interpretowany jako ścieżka systemu plików. Prompt
tworzy sugerowane dane wejściowe dla modelu; nie jest wykonywalną polityką autoryzacji.

| Błąd | Aktualna obsługa |
| --- | --- |
| Nieobsługiwana wersja | JSON-RPC `-32022`, wraz z obsługiwanymi wersjami |
| Niezgodność routingu HTTP/nagłówka | JSON-RPC `-32020` |
| Brak wymaganej możliwości | JSON-RPC `-32021` |
| Brak zasobu lub nieprawidłowe parametry | JSON-RPC `-32602` |
| Nieznana metoda | JSON-RPC `-32601` |
| Błąd walidacji narzędzia/błąd dostawcy | Wynik narzędzia z `isError: true` |

W przypadku Streamable HTTP część odpowiedzi przekazuje kod stanu:

- Nieobsługiwana metoda, na przykład usunięta `ping`, zwraca HTTP `404` z
  `-32601`. To różni się od samego `404` z punktu końcowego, który w ogóle nie obsługuje
  MCP.
- Zaakceptowane żądanie POST z powiadomieniem zwraca `202 Accepted` bez treści. Wersja core z lipca
  nie definiuje żadnego powiadomienia klienta, które klient HTTP musi wysyłać; aby anulować
  żądanie HTTP, zamknij jego odpowiedź.
- Gdy wywołanie emituje postęp przed zakończeniem, serwer zatwierdza
  `text/event-stream` odpowiedź. Serwery POWINNY wysyłać `X-Accel-Buffering: no` aby
  serwery proxy nie buforowały danych, a okresowe komentarze SSE utrzymują połączenie. Wywołanie, które
  niczego nie emituje, zwraca zwykły JSON.

`test_http_request_contract_and_boundary` oraz
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
w [testach/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) sprawdzają poszczególne przypadki.

Zgłaszaj oczekiwane niepowodzenia narzędzi za pomocą `ToolError` SDK; nie zwracaj ciągu znaków pozornie oznaczającego sukces, zaczynającego się od „Error”. Nie ujawniaj
adresów URL dostawców zawierających klucze, tokeny ani surowych danych wyjątków.
Adresów URL dostawców zawierających klucze, tokeny ani surowych danych wyjątków.

## Logowanie i rozszerzenia

Zapisuj logi operacyjne na stderr w przypadku stdio, nigdy na stdout. W środowiskach produkcyjnych preferuj
OpenTelemetry. Protocol Logging jest przestarzałe; jeśli
jest nadal używane, ustaw `io.modelcontextprotocol/logLevel` dla **każdego** żądającego tego
wywołania i nie wysyłaj komunikatu protokołu dla wywołań, które tego nie wymagają. `logging/setLevel`
oraz `ping` zostały usunięte.

Długotrwałe Tasks przeniesiono poza rdzeń protokołu do
[rozszerzenia Tasks](https://modelcontextprotocol.io/extensions/tasks).
Obsługę rozszerzeń uzgadniaj jawnie. Nie kopiuj dawnych eksperymentalnych
`tasks/result` ani `tasks/list` przykładów do aktualnej implementacji. Ten
ograniczony przykład rdzenia nie udostępnia Tasks.

## Ćwiczenie

Sprawdź w teście surowy wynik MRTR. Odrzuć elicitation i potwierdź,
że brief nie został zwrócony. Dodaj test anulowania operacji dostawcy, nad którą
masz kontrolę, obejmujący także zwalnianie jej zasobów, zamiast zakładać, że anulowanie
cofa działanie zewnętrzne.

## Sprawdzenie i podsumowanie

Czy wynik `input_required` upoważnia do wykonania operacji powodującej skutki uboczne? Nie. Prosi o
dodatkowe dane; autoryzacja i wymagane zatwierdzenie pozostają odrębnymi kwestiami.
Odkrywanie opisuje możliwości, a każde aktualne żądanie zawiera własne
metadane zamiast polegać na sesji protokołu.

## Materiały źródłowe

- [Dziennik zmian wersji](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Kod źródłowy Python SDK w wersji v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Co dalej

**Poprzedni temat:** [niestandardowy transport](../mcp-transport/README.md) ·
**Następny temat:** [adwersarialne rozumowanie wieloagentowe](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->