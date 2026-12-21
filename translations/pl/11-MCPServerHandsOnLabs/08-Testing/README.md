# Testowanie i debugowanie

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj CPythona **3.13.17**, **mcp 2.3.0**, oraz opcjonalnego Inspectora **2.18.0**.
Katalog [testów](../../../../11-MCPServerHandsOnLabs/solution/tests) zawiera wykonywalny kod źródłowy, a nie pseudokod.
Zarezerwuj 45–90 minut, nie licząc konfiguracji. Ukończ
[tworzenie narzędzi](../06-Tools/README.md) i
[konfigurację offline](../solution/README.md#run-without-external-services).
Testy z użyciem działającej bazy danych i dostawcy wymagają opcjonalnych usług z laboratoriów 04
i 07; możesz jednak ukończyć ścieżkę offline bez nich.

## Cele nauki

- Zaimplementuj zestawy testów jednostkowych i integracyjnych.
- Wybierz odpowiednie granice testów narzędzia/i bazy danych.
- Debuguj błędy protokołu, aplikacji, bazy danych i dostawcy.
- Sprawdź wydajność przy realistycznym obciążeniu.
- Monitoruj wyniki za pomocą użytecznej telemetrii.
- Zautomatyzuj deterministyczne kontrole w CI.

## Uruchom zestaw testów offline

Wykonaj polecenie `solution`, po zainstalowaniu `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Plik testowy | Potwierdza | Nie potwierdza |
| --- | --- | --- |
| `test_protocol.py` | Rzeczywisty oficjalny klient/routingu serwera, wszystkich narzędzi, deterministycznej kolejności listy, MRTR, walidacji, odmowy dostępu do magazynów, błędów zależności | Egzekwowania zasad bazy danych |
| `test_stdio.py` | Rzeczywisty transport podprocesu JSON-RPC, wykrywania, `resultType`, błędu wersji, błędu brakującego zasobu, MRTR, logowania do stderr bez powiadomień logowania protokołu | Autoryzacji HTTP ani współdziałania z hostem |
| `test_database.py` | Ustawień lokalnych dla transakcji, wiązania parametrów, wycofania/kontraktu wydania | Egzekwowania RLS przez PostgreSQL |
| `test_embeddings.py` | Rzeczywisty klient HTTP z wstrzykniętym transportem, wdrożenia/treści/kontraktu odbiorców, błędów dostawcy | Rzeczywistego żądania Foundry |
| `test_documents.py` | Bieżących instrukcji docelowych, Pythona/składni SQL, kształtów JSON, fragmentów źródła, lokalnych odnośników | Chmurowego/zachowania środowiska uruchomieniowego konfiguracji |
| `test_live_database.py` | Rzeczywistego RLS z ograniczoną rolą i ponownego użycia puli, jeśli zostały skonfigurowane | Wysokiej dostępności chmury ani skali produkcyjnej |

Atrapy testowe implementują interfejsy zewnętrznego repozytorium/i dostawcy. Aplikacja
nie zawiera trybu atrap ani flagi omijającej zabezpieczenia. Test przewodowy uruchamia testowy
korzeń kompozycji z tą samą rejestracją narzędzi i rzeczywistym SDK.

## Sprawdź zachowanie przy wielu rundach komunikacji

Ręczny test MRTR sprawdza pośredni wynik `InputRequiredResult`, potwierdza
kształt schematu/i ponawia próbę z `ElicitResult`. Sprawdza również odpowiedź
odmawiającą dostępu do magazynu oraz wyniki anulowania/. Test JSON-RPC
obserwuje ten sam przebieg przez rzeczywisty potok stdio.

Klient testowy korzysta z bieżącego trybu i jawnie wysyła `server/discover`,
weryfikuje i przyjmuje odpowiedź oraz sprawdza wybraną wersję protokołu.
Test regresyjny uruchamia punkt wejścia przykładowego klienta przez routing rzeczywistego SDK
i wymaga żądania wykrywania mimo syntetycznej pamięci podręcznej wykrywania w trybie stałym.
Nie inicjuje starszej sesji ani nie wnioskuje o obsłudze protokołu wyłącznie na podstawie
samej wersji pakietu.
`input_required` jest wynikiem pośrednim, a nie pomyślnie ukończonym raportem.

## Zweryfikuj osobno rzeczywiste PostgreSQL

Przygotuj i wypełnij danymi dedykowaną bazę danych zgodnie z opisem w
[laboratorium 04](../04-Database/README.md). Ustaw `TEST_DATABASE_URL` na ograniczone
konto logowania środowiska uruchomieniowego, a następnie wykonaj:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Test nigdy nie tworzy ani nie usuwa bazy danych. Nie uznaje konta superużytkownika ani
`BYPASSRLS` danych uwierzytelniających za prawidłowy dowód. Korzysta z puli z jednym połączeniem, aby
sprawdzić ponowne użycie kontekstu, weryfikuje znane sumy dla Seattle i/Redmond, sprawdza odmowę bez kontekstu
, wymusza wycofanie transakcji i próbuje wykonać zabroniony zapis.

Bez tego DSN pytest pomija test na żywo. Pozostała część zestawu testów nie
potwierdza, że PostgreSQL egzekwował RLS. Użyj tymczasowej bazy danych z przygotowanymi danymi, a nie
produkcyjnych danych uwierzytelniających.

## Debuguj, uwzględniając granice

Zacznij od `test_protocol.py` w przypadku logiki biznesowej, a następnie użyj `test_stdio.py` do
serializacji/i oprawiania komunikatów. W przypadku błędów na żywo sprawdź łączność z bazą danych za pomocą
ograniczonego konta logowania przed uruchomieniem hosta MCP. Niezależnie zweryfikuj konfigurację dostawcy
za pomocą zatwierdzonych narzędzi i zanonimizowanych logów.

Użyj punktów przerwania w `operation`, transakcji repozytorium i adapterze
dostawcy. Rejestruj nazwę narzędzia, wynik i czas trwania, a nie wartości wejściowe ani tokeny dostępu.
Logi stderr powinny być widoczne dla operatora; nigdy nie dodawaj diagnostycznych `print` wywołań do
stdout serwera stdio.

Serwer zapisuje logi za pomocą modułu Pythona `logging` do stderr. Logowanie protokołu MCP
jest przestarzałe w wersji 2026-07-28, dlatego przykład nie wywołuje pomocniczej funkcji SDK do wysyłania powiadomień o logach. Test przewodowy sprawdza, czy żądanie zawierające
klucz
metadanych nadal nie powoduje `io.modelcontextprotocol/logLevel` wywołania, czy wiersz logu operatora pojawia się na stderr oraz
`notifications/message`czy stdout zawiera wyłącznie JSON-RPC. Test nie wywołuje usuniętej metody
trwałego poziomu logowania. Uruchom zestaw testów z ostrzeżeniami traktowanymi jako błędy, aby potwierdzić, że aplikacja nie używa
żadnej przestarzałej funkcji pomocniczej SDK:
Uruchom zestaw testów w ten sposób:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Projektuj miarodajne testy obciążeniowe

Opóźnienie to czas obsługi żądania. Opóźnienie p95 to wartość, poniżej której mieści się 95% zaobserwowanych opóźnień żądań. Zadanie ciągłej integracji
automatycznie uruchamia kontrole przy każdej zmianie. (CI)
Zadanie

Użyj danych syntetycznych i oddzielnych tożsamości obciążeniowych. Zwiększaj współbieżność etapami,
zachowując stały korpus zapytań/i trafności. Mierz opóźnienia p50,/p95,/p99, odsetek przekroczeń limitu czasu,
czas oczekiwania na połączenie z pulą, użycie CPU bazy danych,/wejście//wyjście, ograniczanie żądań przez dostawcę i poprawność między magazynami. Uwzględnij anulowanie, błędy dostawcy 429
i 5xx, zimne pamięci podręczne oraz jedno wolne/zapytanie podczas aktywności innego magazynu.
Stanowiące odniesienie zapytanie.

Podaj rozmiar zbioru danych, limity puli, konfigurację indeksów, sprzęt/i warstwę usługi,
mieszankę żądań oraz zaobserwowany czas trwania. Szybka pętla narzędzia z atrapami to test
mikrobenchmarkowy routingu, a nie wynik dotyczący przepustowości produkcyjnej ani izolacji między dzierżawcami.

## Wymagania CI

CI powinno korzystać z CPythona 3.13.17, zainstalować `solution/requirements-test.txt`i uruchomić
`python -m pytest -q` polecenie `solution`. Zakończenie z niezerowym kodem wyjścia powinno oznaczać niepowodzenie zadania.
Domyślne kontrole nie wymagają aktywnych danych uwierzytelniających. Ogranicz dane uwierzytelniające do integracji do opcjonalnego, chronionego zadania; nie udostępniaj ich niezaufanemu kodowi.
Budowanie kontenerów, wdrażanie w chmurze i interakcje z interfejsem użytkownika to osobne kontrole,

a nie założenia wynikające z pomyślnego testu jednostkowego.
Przećwicz

## Wprowadź nieprawidłowy magazyn do żądania przeznaczonego wyłącznie do testów oraz niepoprawną odpowiedź dostawcy

do atrapowego transportu. Potwierdź, że każdy przypadek kończy się niepowodzeniem na oczekiwanej granicy.
Następnie cofnij zmiany i uruchom testy ponownie. Zapisz, jakie dowody byłyby potrzebne,
aby sprawdzić każdą zależność zewnętrzną w rzeczywistym środowisku.
Sprawdź swoją wiedzę: pomyślne przejście

potwierdza `test_database.py` atrapowy kontrakt transakcji, a nie faktyczne egzekwowanie RLS. Skonfigurowany test
bazy danych na żywo jest potrzebny, by sprawdzić samą zasadę.
Czego się nauczysz

## Testy potwierdzają właściwości wyłącznie na granicach, które obejmują.

Poprzednia: wyszukiwanie semantyczne
[Następna: integracja z VS Code](../07-Semantic-Search/README.md) |
[Dalej: integracja z VS Code](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->