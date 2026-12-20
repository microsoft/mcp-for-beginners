# Testowanie starego peera w TypeScript

> Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

To wersja ćwiczenia z lekcji dotyczącego starego peera i/nowoczesnego peera, napisana w TypeScript.
Łączysz oficjalnego klienta TypeScript z tymi samymi zamrożonymi peerami, których używa
[rozwiązanie w Pythonie](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) , a następnie na podstawie komunikacji potwierdzasz, która wersja protokołu
została użyta. Testy pokazują, kiedy SDK 2.4.0 przechodzi na 2025-11-25, kiedy
odmawia połączenia i jak sprawić, by ciche obniżenie wersji powodowało błąd.

Najpierw przeczytaj [lekcję](../../README.md) i
[kartę migracji TypeScript](../../cards/typescript.md) . Wyjaśniają one
reguły sprawdzane przez ten zestaw testów.

## Wymagania

- Node.js 26.14.0.
- Python 3.10 lub nowszy dostępny w `PATH` jako `python`. Peery korzystają wyłącznie ze standardowej biblioteki
  Pythona, więc nie trzeba niczego dla nich instalować. Jeśli twój
  interpreter nazywa się `python3`, ustaw `PYTHON=python3` przed uruchomieniem
  testów.

Klient jest `@modelcontextprotocol/client` przypięty do wersji 2.4.0. TypeScript jest
przypięty do wersji 6.0.3, a `@types/node` do 26.0.0. Nadpisanie `cross-spawn` przypina
do wersji 7.1.1 z commita wydania upstream `f408280b07671b1c24d22c7282259016da80403a`,
, zgodnie z tą samą konwencją repozytorium, której używa [bezstanowe rozwiązanie podstawowe](../../../17-stateless-core/solution/typescript/README.md)
. npm sprawdza integralność archiwum zapisaną w pliku blokady.

## Uruchamianie testów

W tym folderze:

```powershell
npm ci
npm run build
npm test
```

Oczekuj `tests 30`, `pass 30` oraz `fail 0` w czasie krótszym niż 15 sekund. Każdy test
uruchamia własny proces peera i zatrzymuje go po zakończeniu testu.

## Jak działa zestaw testów

Testy nie zawierają serwera MCP. Uruchamiają peery Pythona z
`../python` za pomocą `python <peer>.py`:

| Peer | Opis |
| --- | --- |
| `auth_error_peer.py` | Ścisły serwer stdio zgodny z wersją 2026-07-28. `get_forecast` wymaga `WEATHER_TOKEN=let-me-in`, w przeciwnym razie zwraca `-32010`. Odpowiada `initialize` za pomocą `-32022`. |
| `legacy_peer.py` | Zamrożony serwer stdio zgodny z wersją 2025-11-25. `--discover-error` wybiera sposób odpowiedzi `server/discover`. |
| `broken_peer.py` | Martwy peer, który milczy lub wysyła nieprawidłowe dane. |
| `http_peer.py` | Zamrożony serwer Streamable HTTP zgodny z wersją 2025-11-25, który odpowiada `server/discover` kodem 400, 401 lub 403. |

Pomocnicze funkcje z `src` wykonują pracę potrzebną w tym laboratorium:

- `trace.ts` rejestruje każdą wiadomość JSON-RPC, zarówno przez stdio, (`recordTransport`) jak
  i HTTP (`recordingFetch`). `proveRevision()` ustala wyłącznie na podstawie śladu
  która wersja protokołu została użyta. `requireModern()` zgłasza wyjątek `SilentDowngradeError` jeśli
  ślad nie pokazuje pomyślnego `server/discover` i każdego późniejszego żądania
  zawierającego `2026-07-28` w `_meta`. Użyj tego jako zabezpieczenia w CI.
- `peers.ts` uruchamia peery. `InPlaceStdioClientTransport` jest pustą
  podklasą `StdioClientTransport`. SDK 2.4.0 uruchamia próbę stdio w krótkotrwałym procesie siostrzanym tylko dla klasy bazowej, dlatego podklasa utrzymuje
  próbę w procesie sesji, gdzie ślad może ją zarejestrować.
  —
- `outcomes.ts` zgłasza `unsupported` gdy peer nie ogłasza
  możliwości ani nie wyświetla narzędzia na liście, nie wysyłając żądania. Zgłasza
  `failed` gdy żądanie zostało wysłane i zakończyło się błędem.
- `policy.ts` zawiera regułę uprawnień obowiązującą w laboratorium, opisaną w
  [Zaobserwowane działanie SDK](#observed-sdk-behavior).

## Co potwierdza każdy test

Nazwy testów zapisano jako `suite > test`.

| Test | Co potwierdza | Zasada |
| --- | --- | --- |
| peer 2026-07-28 w trybie automatycznym > wykrywa 2026-07-28, nigdy nie wysyła initialize i otrzymuje poprawną względem schematu ustrukturyzowaną zawartość | `mode: 'auto'` zapewnia `getProtocolEra() === 'modern'` oraz `2026-07-28`. Ślad jest `server/discover`, `tools/list`, `tools/call`, każde żądanie zawiera `2026-07-28` w `_meta`, a `requireModern()` kończy się powodzeniem. | stdio: klient obsługujący obie wersje "**POWINIEN** sondować za pomocą `server/discover` przed wysłaniem jakiegokolwiek innego żądania” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| peer 2026-07-28 w trybie automatycznym > sonduje za pomocą procesu siostrzanego z użyciem bazowego StdioClientTransport, dlatego ślad sesji nie może potwierdzić wersji protokołu | W przypadku bazowego `StdioClientTransport`, ślad sesji zaczyna się od `tools/list`, więc `proveRevision()` mówi, że `unproven` i `requireModern()` zgłasza wyjątek, mimo że `getProtocolEra()` mówi, że `modern`. | Ćwiczenie: potwierdź wersję protokołu na podstawie zarejestrowanej komunikacji |
| peer 2025-11-25 w trybie automatycznym > przechodzi na initialize, gdy serwer/odkrywania zwraca method-not-found, invalid-params, błąd zależny od implementacji lub pusty wynik (4 testy) | `-32601`, `-32602`, `-32000` oraz pusty wynik powodują przejście na `initialize` przy `2025-11-25`. Wywołanie nadal działa, a `requireModern()` zgłasza wyjątek. | stdio: „Mechanizm powrotu **NIE MOŻE** zależeć od jednego konkretnego kodu błędu” |
| peer 2025-11-25 w trybie automatycznym > pokazuje initialize, ale nie sondę, gdy bazowy StdioClientTransport sonduje w procesie siostrzanym | Przy sondzie w procesie siostrzanym ślad sesji pokazuje `initialize` i `notifications/initialized` , ale nie `server/discover`. | Ćwiczenie, jak wyżej |
| ciche obniżenie wersji powoduje błąd > tryb przypięty odmawia połączenia z peerem 2025-11-25 przed initialize | `{ pin: '2026-07-28' }` odrzuca połączenie z kodem `SdkError` błędu `EraNegotiationFailed`. Wysłano tylko `server/discover` . | [Wersjonowanie](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): nowoczesny klient wobec starego serwera: „W przypadku stdio klienci **POWINNI** najpierw wysłać `server/discover` , aby błąd wystąpił w sposób deterministyczny” |
| ciche obniżenie wersji powoduje błąd > tryb przypięty z sondą w procesie siostrzanym nigdy nie uruchamia własnego procesu sesji | Przy sondzie w procesie siostrzanym tryb przypięty kończy się błędem, zanim proces sesji cokolwiek wyśle. | Wersjonowanie, jak wyżej |
| ciche obniżenie wersji powoduje błąd > tryb domyślny używa 2025-11-25 bez sondy, a kontrola śladu to wychwytuje | Tryb domyślny (`'legacy'`) wysyła `initialize` najpierw, łączy się w wersji `2025-11-25`, a wywołanie działa. Zauważa to tylko `requireModern()` . | Ćwiczenie: kontrola śladu w laboratorium |
| ciche obniżenie wersji powoduje błąd > tryb domyślny kończy się głośnym błędem w przypadku peera obsługującego wyłącznie 2026-07-28 | Ścisły peer odrzuca `initialize` kodem `UnsupportedProtocolVersionError` (`-32022`) oraz `supported: ['2026-07-28']`, dlatego `connect()` odrzuca połączenie. | [Wersjonowanie](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): stary klient wobec nowoczesnego serwera kończy się błędem, a kod błędu zależy od implementacji. Serwer obsługujący wyłącznie nowoczesne wersje "**POWINIEN** wymienić obsługiwane wersje protokołu w każdym zwracanym błędzie dotyczącym żądania `initialize` ” |
| peer, który nigdy nie odpowiada na sondę > jest traktowany jako stary w przypadku stdio po upływie 500 ms limitu czasu sondy w trybie automatycznym | Brak odpowiedzi w ciągu `probe.timeoutMs` powoduje przejście na `initialize`. | stdio: „nie odpowiada w rozsądnym czasie: serwer jest stary” |
| peer, który nigdy nie odpowiada na sondę > powoduje błąd w trybie przypiętym zamiast przejścia na starszą wersję | To samo milczenie powoduje odrzucenie z kodem `EraNegotiationFailed` w trybie przypiętym. | Wersjonowanie, jak wyżej: deterministyczny błąd |
| peer, który nigdy nie odpowiada na sondę > powoduje błąd w określonym limicie czasu, gdy peer nie działa (lub milczy albo wysyła nieprawidłowe dane) | Martwy peer zostaje odrzucony z kodem `SdkError` błędu `RequestTimeout` przed upływem limitów czasu sondy i żądania. Ślad pozostaje `unproven`. | Ćwiczenie: ogranicz czas każdego oczekiwania |
| uwierzytelnianie nigdy nie wybiera wersji protokołu przez Streamable HTTP > odpowiedź 401 na sondę powoduje odrzucenie połączenia() i nigdy nie wysyła initialize | Odpowiedź 401 powoduje odrzucenie z kodem `SdkHttpError` błędu `ClientHttpAuthentication`, status 401. Jedyną wymianą HTTP jest sonda. | Ćwiczenie: odpowiedzi 401 i 403 wynikają z [autoryzacji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), a nie z wersjonowania |
| uwierzytelnianie nigdy nie wybiera wersji protokołu przez Streamable HTTP > odpowiedź 403 z insufficient_scope powoduje InsufficientScopeError i nigdy nie wysyła initialize | Odpowiedź 403 z `WWW-Authenticate: Bearer error="insufficient_scope"` powoduje odrzucenie z `InsufficientScopeError`, który nie jest błędem `SdkError`. Nie wysłano `initialize`. | Tak samo jak wyżej |
| uwierzytelnianie nigdy nie wybiera wersji protokołu przez Streamable HTTP > odpowiedź 403 bez dodatkowych informacji na sondę powoduje odrzucenie przez ClientHttpForbidden | Odpowiedź 403 bez tego nagłówka powoduje odrzucenie z kodem `SdkHttpError` błędu `ClientHttpForbidden`. W teście odpowiedzi na sondę udziela lokalny `fetch` zamiennik. | Tak samo jak wyżej |
| awaria nie jest dowodem wersji protokołu w przypadku Streamable HTTP > odpowiedź 500 na sondę powoduje odrzucenie przez EraNegotiationFailed | Odpowiedź 500 powoduje odrzucenie z kodem `SdkHttpError` błędu `EraNegotiationFailed`, status 500. Używa zamiennika. | Ćwiczenie: awaria nie jest dowodem wersji protokołu |
| awaria nie jest dowodem wersji protokołu w przypadku Streamable HTTP > brak odpowiedzi przed upływem limitu czasu sondy powoduje odrzucenie przez RequestTimeout | Zawieszona sonda powoduje odrzucenie z kodem `SdkError` błędu `RequestTimeout` przez HTTP. Nie następuje przejście na starszą wersję. Używa zamiennika. | Tak samo jak wyżej |
| pusta odpowiedź 400 na sondę > powoduje przejście na 2025-11-25 w trybie automatycznym | Pusta odpowiedź 400 powoduje przejście na `initialize`, a następnie `tools/list` i `tools/call` działają. | Streamable HTTP: w przypadku 400 klient "**POWINIEN** sprawdzić treść odpowiedzi”; pusta treść oznacza „przejście na `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| pusta odpowiedź 400 na sondę > powoduje błąd w trybie przypiętym zamiast przejścia na starszą wersję | Ta sama odpowiedź 400 powoduje odrzucenie z kodem `EraNegotiationFailed` w trybie przypiętym. | Tak samo jak wyżej |
| brak obsługi nie oznacza niepowodzenia > zgłasza brak możliwości i brak narzędzia jako nieobsługiwane, nie wysyłając żądań | `resources` oraz `get_alerts` są `unsupported`. Nie wysłano ani `resources/list` ani `tools/call` . | Ćwiczenie: brak obsługi i niepowodzenie wymagają różnych rozwiązań |
| błąd uprawnień oznacza niepowodzenie, nigdy przejście na starszą wersję > wywołanie tools/kończy się niepowodzeniem, a sesja pozostaje przy 2026-07-28 | `-32010` w `tools/call` jest `failed`, wersja protokołu pozostaje `modern`, a `initialize` nie zostaje wysłane. Z tokenem wywołanie kończy się `ok`. | Ćwiczenie: napraw poświadczenia, nigdy nie przechodź na starszą wersję |
| błąd uprawnień oznacza niepowodzenie, nigdy przejście na starszą wersję > tryb automatyczny SDK 2.4.0 odczytuje odmowę sondy stdio jako oznakę starego serwera i wysyła initialize | Przy `--guard-discover`, sonda otrzymuje `-32010`, a `'auto'` mimo to wysyła `initialize` . Zapisuje zachowanie SDK. | stdio, dosłownie: „każdy inny błąd ... oznacza, że serwer jest stary” |
| błąd uprawnień oznacza niepowodzenie, nigdy przejście na starszą wersję > zabezpieczenie laboratorium zatrzymuje odmowę sondy stdio przed initialize | `refusePermissionFallback()` odrzuca `connect()` z kodem `PermissionDeniedError` zanim `initialize` zostanie wysłane. | Ćwiczenie: celowe odstępstwo laboratorium od dosłownej reguły |
| błąd uprawnień oznacza niepowodzenie, nigdy przejście na starszą wersję > tryb przypięty również zatrzymuje odmowę sondy stdio przed initialize | Tryb przypięty odrzuca połączenie z `EraNegotiationFailed`, a wysłano tylko `server/discover` . | Wersjonowanie, jak wyżej: deterministyczny błąd |
| ustrukturyzowana treść niezgodna ze schematem wyjściowym > zostaje odrzucona przez klienta i zgłoszona jako niepowodzenie (nowoczesna, starsza) | W przypadku `--bad-output`, `callTool()` zgłasza wyjątek `ProtocolError` `-32602` "Structured content does not match the tool's output schema", w obu epokach. Wadliwa treść jest przesyłana, więc narzędzie zostało uruchomione. | [Narzędzia](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): „Serwery **MUSZĄ** dostarczać ustrukturyzowane wyniki zgodne z tym schematem” oraz „Klienci **POWINNI** weryfikować ustrukturyzowane wyniki pod kątem zgodności z tym schematem” |
| ustrukturyzowana treść niezgodna ze schematem wyjściowym > nie jest sprawdzana przez SDK 2.4.0, gdy callTool() wykonuje się przed listTools() | Bez wcześniejszego `listTools()`, `callTool()` zwraca wadliwą treść bez błędu. Dokumentuje zachowanie SDK. | Tak jak wyżej |

## Zaobserwowane zachowanie SDK

Poniższe obserwacje pochodzą z testów przeprowadzonych 2026-12-05 przy użyciu SDK 2.4.0, Node.js 26.14.0
oraz Python 3.13.14 w systemie Windows.

- **Sonda stdio działa w osobnym, równorzędnym procesie.** Podstawowa
  `StdioClientTransport` uruchamia sondy w drugim, krótkotrwałym procesie, więc ślad
  Twojej sesji nigdy nie pokazuje `server/discover`. Użyj podklasy, takiej jak
  `InPlaceStdioClientTransport`, jeśli potrzebujesz sondy w tym samym śladzie.
- **Uwierzytelnianie HTTP nigdy nie wybiera epoki.** Odpowiedź 401 powoduje
  `SdkHttpError(ClientHttpAuthentication)` a goła odpowiedź 403 powoduje
  `SdkHttpError(ClientHttpForbidden)`Odpowiedź 403 z
  `error="insufficient_scope"` powoduje `InsufficientScopeError` zamiast tego: ścieżka
  podniesienia zakresu uprawnień w transporcie zgłasza ten wyjątek, jeśli nie skonfigurowano dostawcy
  OAuth, a błąd dociera do `connect()` bez zmian. Obsłuż oba przypadki, jeśli
  obsługujesz 403. Python SDK 2.3.0 ponawia próbę przy gołej odpowiedzi 401; TypeScript SDK
  2.4.0 tego nie robi.
- **Błąd uprawnień podczas sondy stdio wybiera epokę.** `'auto'`
  traktuje `-32010` jak każdy inny nierozpoznany błąd i wysyła `initialize`.
  To jest zgodne z literalnym brzmieniem reguły stdio, ale ukrywa rzeczywisty problem.
  Użyj trybu pin albo zabezpieczenia takiego jak `refusePermissionFallback()`.
- **Walidacja wyników wymaga rozgrzanej pamięci podręcznej.** `callTool()` sprawdza
  `structuredContent` względem `outputSchema` zbuforowanego przez wcześniejsze
  `listTools()`, w obu epokach. Bez tego wywołania walidacja nie jest przeprowadzana. Dlatego
  najpierw `tryTool()` pobiera listę narzędzi.
- **Nieaktywny proces partnerski stdio prowadzi do `initialize`.** Brak odpowiedzi sondy stdio
  oznacza starszą wersję, więc `'auto'` wysyła `initialize` a następnie, po upływie limitu czasu, zgłasza
  `RequestTimeout`. Przekaż `{ timeout }` do `connect()` , aby ograniczyć czas oczekiwania.

## Nieobjęte testami

**NIEZWERYFIKOWANE:**

- **Linux i macOS.** Testy uruchomiono tylko w systemie Windows. Przykładowe CI uruchamia je w systemie
  Linux, ale żadne uruchomienie CI jeszcze ich nie wykonało.
- **Ponowna `-32022` próba naprawcza.** Testy Pythona sprawdzają, czy klient
  ponawia próbę raz, używając wspólnej wersji, po `-32022`. Ten port tego nie robi, ponieważ
  wymagałoby to klienta, który najpierw oferuje nieznaną wersję. Opcja SDK
  `supportedProtocolVersions` może na to pozwalać, ale tego nie sprawdzono.
- **`-32020` oraz `-32021` podczas sondy.** Żaden zamrożony proces partnerski ich nie wysyła, więc
  nie przetestowano sposobu, w jaki SDK je obsługuje.
- **Publiczny `npm ci`.** Plik blokady zawiera adres wewnętrznego proxy npm, którego używają
  pozostałe zatwierdzone pliki blokady. `npm ci` z publicznego rejestru nie został
  uruchomiony.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->