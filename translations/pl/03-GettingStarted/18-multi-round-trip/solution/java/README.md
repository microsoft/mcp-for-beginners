# Klient elicitation w trybie URL w Javie

> Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

To port w Javie `url_client.py`, klienta z lekcji
[laboratorium trybu URL](../../README.md#run-the-url-mode-lab). Korzysta wyłącznie z nowoczesnego
API (`io.modelcontextprotocol.modern`) oficjalnego
[SDK Java MCP 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
i komunikuje się z serwerem Python `url_server.py`. W tym laboratorium nie ma serwera Java.

Klient wyświetla nazwę serwera, pełny URL i host docelowy, a następnie
prosi o zgodę, zanim cokolwiek otworzy. Nigdy nie wysyła żądania pod sam URL, a
wynik poznaje wyłącznie, ponawiając pierwotne `tools/call`.

## Wymagania wstępne

- Temurin JDK 25 (sprawdzono z wersją 25.0.5.1+2) i Maven 3.9.x.
- Środowisko [rozwiązania w Pythonie](../python/README.md) które uruchamia
  `url_server.py` oraz sprawdzenie zgodności.

## Budowanie i testowanie

W `solution/java`:

```powershell
mvn -B -ntp verify
```

Oczekuj `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` i
`BUILD SUCCESS`. Kompilacja zapisuje `target/url-client.jar`.

## Uruchamianie

Przez STDIO klient uruchamia `../python/url_server.py` z `python` z
twojego `PATH`. Aktywuj środowisko Python, a następnie w `solution/java`:

```powershell
java -jar target/url-client.jar
```

Dodaj `--python <path>` aby użyć innego interpretera, `--no-browser` aby wyświetlić
URL zamiast otwierać przeglądarkę lub `--city` aby zmienić miasto.

Wpisz `open`. Otworzy się domyślna przeglądarka. Zaloguj się jako `local-process`,
wpisz wymyślony klucz, na przykład `demo-key-12345`, i wybierz **Połącz**. Wróć do
terminala i naciśnij Enter.

W przypadku HTTP uruchom serwer w `solution/python` z aktywnym środowiskiem:

```powershell
python -W error url_server.py --http
```

Następnie, w innym terminalu w `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Klient wysyła `Bearer local-alice`, więc zaloguj się na stronie jako `local-alice`.
To uruchomienie użyło `--no-browser`, a Enter naciśnięto raz, zanim zakończył się etap
. Port i identyfikator linku różnią się przy każdym uruchomieniu:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

Uruchom ponownie serwer, uruchom klienta ponownie i wpisz `decline` aby zobaczyć wyraźny
brak powodzenia:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Weryfikacja zgodności z klientem Python

Przy aktywnym środowisku Python, w `solution/java`, po kompilacji:

```powershell
python -W error parity_check.py
```

Oczekuj `Ran 6 tests` i `OK`. Każdy scenariusz uruchamia nowy `url_server.py`,
, ponieważ serwer pamięta połączony klucz. Skrypt wpisuje
odpowiedzi i działa jak przeglądarka: ładuje stronę, a następnie wysyła formularz z
własnym `Origin`. Nie otwiera się prawdziwa przeglądarka. Testy potwierdzają:

- `test_http_open_connect_and_retry`: po zamaskowaniu portów i identyfikatorów linków transkrypcje Java i Python są identyczne. Obie pokazują zgodę, wczesne
  ponowienie
  krok przeglądarki, a następnie `complete:`.
- `test_http_decline`: identyczne transkrypcje kończące się na `error: decline:`.
- `test_http_unrecognized_answer_cancels`: identyczne transkrypcje;
  nierozpoznana odpowiedź anuluje operację i nigdy nie otwiera przeglądarki.
- `test_stdio_open_connect_and_retry`: identyczne transkrypcje przez STDIO, z
  tym `local-process` logowaniem.
- `test_unknown_result_type_is_invalid_not_complete`: proxy zmienia
  końcowy `resultType` na `mystery`, a klient Java kończy działanie błędem zamiast
  wyświetlić wynik.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: proxy usuwa
  końcowy `resultType`, a klient Java akceptuje wynik jako kompletny.
  Zobacz [Co Java SDK robi, a czego nie robi w tym przypadku](#what-the-java-sdk-does-and-doesnt-do-here).

Testy JUnit w `UrlClientTest` obejmują inspekcję URL, escapowanie znaków sterujących
i znaków podobnych, zgodę oraz nieotwieranie linku dwa razy.

## Kroki ćwiczenia i dowody

Oto sześć kroków ćwiczenia zgodności Java z lekcji.

1. **Ogłaszaj `elicitation.url` przy każdym żądaniu.** Klient rejestruje wyłącznie
   obsługę URL za pomocą `ToolSpec.urlElicitation`, a SDK tworzy możliwości klienta dla każdego
   żądania na podstawie zarejestrowanych handlerów. `url_server.py`
   odrzuca żądanie bez `elicitation.url` z `-32021` przed utworzeniem
   linku, więc potwierdzają to zarówno pierwsze wywołanie, jak i wczesna ponowna próba.
2. **Pokaż serwer, pełny URL i host, a następnie poproś.** Zobacz
   `UrlModeUser.consent`; transkrypcje są zgodne z transkrypcją klienta Python.
3. **Otwieraj dopiero po `open`.** Tylko `open` wywołuje `java.awt.Desktop.browse` (lub
   wyświetla URL za pomocą `--no-browser`). Klient nie ma żadnej ścieżki kodu, która wysyłałaby
   żądanie pod URL. `onlyOpenStartsTheBrowser` sprawdza regułę zgody.
4. **Ponów pierwotne wywołanie.** Każde `callOnce()` wysyła nowe żądanie JSON-RPC
   z nowym ID. Ponowienie zachowuje te same argumenty, dokładnie ten sam `requestState`,
   i `inputResponses.connect`. Serwer akceptuje zapieczętowany stan, który
   wiąże z wywołującym i argumentami, i kończy operację.
5. **Odrzuć nieznany `resultType`.** SDK to robi, jak
   `test_unknown_result_type_is_invalid_not_complete` pokazuje. Brak
   `resultType` to znana luka, opisana dalej.
6. **Wypisz te same wiersze co klient Python.** Cztery testy transkrypcji
   porównują pełne wyjście, w tym wiersze `complete:` oraz `error: decline:` .

## Co Java SDK robi, a czego nie robi w tym przypadku

- **Obsługuje:** `ToolSpec.callOnce()` zwraca albo `CallToolResult` albo
  `InputRequiredResult`, więc klient sam wykonuje kolejne rundy i wypisuje każdy
  `input_required` wiersz, tak jak klient Python. `call()` wykonałoby kolejne rundy
  za Ciebie za pośrednictwem zarejestrowanego handlera; zobacz
  [Samodzielne wykonywanie kolejnych rund](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Obsługuje:** Każde żądanie deklaruje tylko te tryby elicitation, dla których ma
  handler. Ten klient deklaruje tylko tryb URL. Klient Python deklaruje jednocześnie tryby formularza
  i URL, ponieważ jego SDK reklamuje oba tryby dla jednego callbacka.
- **Nie obsługuje:** Odrzucania braku `resultType`. Od 2026-07-28 wynik
  zawiera `resultType`, a klient traktuje brak tej wartości jako `complete` wyłącznie
  w przypadku serwerów korzystających ze starszych wersji. Java SDK 2.2.0 dekoduje brak wartości jako
  `complete` dla każdego serwera, a zdekodowane rekordy nie informują, czy wartość
  była nieobecna, więc ten klient nie może dodać takiego sprawdzenia. `url_client.py` odrzuca taki wynik.
- **Różnica zamierzona:** Koniec danych wejściowych w terminalu jest traktowany jako `cancel`.
  Klient Python kończy działanie z `EOFError`.
- **Różnica zamierzona:** Klient analizuje adresy URL za pomocą `java.net.URI`, które jest
  bardziej restrykcyjne niż Pythonowe `urlsplit`. Anuluje URL, którego `URI` nie da się przeanalizować.
  Odczytuje host z surowej części authority, więc hosty spoza ASCII również wywołują ostrzeżenie o
  Punycode.
- **NIEZWERYFIKOWANE:** Otwieranie prawdziwej przeglądarki za pomocą `Desktop.browse`. Zautomatyzowane
  testy korzystają z `--no-browser`, więc żadna przeglądarka się nie uruchamia.
- **Poza zakresem:** Serwer Java obsługujący tryb URL, tryb formularza, Tasks i inne
  rozszerzenia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->