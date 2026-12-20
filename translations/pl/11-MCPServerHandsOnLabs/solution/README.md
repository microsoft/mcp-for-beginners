# Rozwiązanie do baz danych i wyszukiwania dla handlu detalicznego

Ta lekcja jest zgodna ze specyfikacją [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj **CPython 3.13.17**, **mcp 2.3.0**, oraz opcjonalnie **Inspector 2.18.0**.
Jest to wspólna, gotowa do uruchomienia aplikacja dla
[wszystkich 13 laboratoriów modułu 11](../README.md). Zacznij od
[wprowadzenia](../00-Introduction/README.md), a następnie skorzystaj z tego przewodnika, aby przeprowadzić konfigurację.
Każde laboratorium zajmuje 45–90 minut, nie licząc konfiguracji, pobierania plików i przygotowania środowiska.

## Co zbudujesz

Aplikacja udostępnia tylko do odczytu narzędzia do sprawdzania stanu, schematu, podsumowania sprzedaży oraz wyszukiwania semantycznego/hybrydowego
oraz narzędzia rekomendacji. Serwer korzysta z oficjalnego `MCPServer` routera.
Klienci jawnie wykrywają narzędzia za pomocą `mode="2026-07-28"`. Brak wyboru sklepu
powoduje użycie żądania wieloetapowego (MRTR): serwer prosi o dane wejściowe, a klient
ponawia żądanie z odpowiedzią. Testy sprawdzają wyniki zakończone i wymagające danych wejściowych
na rzeczywistym połączeniu stdio.

W środowisku produkcyjnym używane są PostgreSQL/pgvector i Azure OpenAI w Microsoft Foundry.
Testy zastępują wyłącznie te zewnętrzne zależności przez wstrzykiwanie zależności konstruktora.
W środowisku produkcyjnym nie ma przełącznika trybu mock, zapasowego fałszywego wektora ani narzędzia do wykonywania dowolnego SQL
czy niezabezpieczonego odbiornika HTTP.

## Uruchamianie bez usług zewnętrznych

W katalogu głównym repozytorium, w PowerShellu:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Sprawdź, czy Python zgłasza wersję `3.13.17`. W systemie macOS/i Linux zastąp polecenie
`.venv/bin/python` i użyj odpowiedniej składni powłoki.

Wymagania testowe obejmują wymagania środowiska uruchomieniowego. Wszystkie bezpośrednie zależności środowiska uruchomieniowego
mają przypięte wersje w pliku [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Wymagania testowe
instalują też parser PostgreSQL do sprawdzania składni SQL. Nie jest wymagane logowanie do chmury,
baza danych, demon Dockera, płatna usługa ani host z interfejsem graficznym.

Brak `TEST_DATABASE_URL` powoduje wyświetlenie jednego jawnego pominięcia testu wymagającego działającej bazy danych. Pomyślne
uruchomienie offline nie kończy się niepowodzeniem żadnego testu; pominięcie nie weryfikuje RLS.
Atrapy używane offline to wyłącznie kod testowy w plikach `tests/fakes.py` i
`tests/stdio_server.py`; nie uruchamiaj ich jako serwera produkcyjnego.

## Konfiguracja rzeczywistej aplikacji

Zapoznaj się z plikiem [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). W razie potrzeby skopiuj go lokalnie, ale pamiętaj, że
Python nie wczytuje go `.env` automatycznie. Przekaż wartości za pomocą powłoki
lub hosta. Nigdy nie zatwierdzaj do repozytorium wypełnionych ciągów połączenia ani tokenów.

| Ustawienie | Znaczenie |
| --- | --- |
| `DATABASE_URL` | Ograniczony, chroniony hasłem asynchroniczny DSN PostgreSQL dla asyncpg; nie jest to konto/superużytkownika używane do konfigurowania bazy |
| `ALLOWED_STORES` | Rozdzielone przecinkami identyfikatory sklepów wybrane przez zaufanego lokalnego operatora, na przykład `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Opcjonalne do momentu rozpoczęcia wyszukiwania/danych: punkt końcowy zasobu HTTPS bez ścieżki projektu |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Nazwa rzeczywistego, zgodnego wdrożenia modelu embeddingów |
| `EMBEDDING_DIMENSIONS` | `1536`, zgodna ze schematem i adapterem |
| `INGEST_DATABASE_URL` | DSN do wczytywania danych, przeznaczony wyłącznie dla operatora; nigdy nie jest przekazywany hostowi MCP |
| `TEST_DATABASE_URL` | Opcjonalna baza danych z przykładowymi danymi, przeznaczona do usunięcia, używająca ograniczonego konta środowiska uruchomieniowego |

To jest granica zaufania **lokalnego połączenia stdio**. Nie przyjmuj `ALLOWED_STORES` od
wywołujących narzędzia, metadanych klienta ani niezaufanych nagłówków HTTP. W przypadku zdalnej obsługi/wielu użytkowników
przed udostępnieniem odbiornika przygotuj [dodatkowy projekt autoryzacji](../02-Security/README.md)
.

## Przygotowanie PostgreSQL

Użyj nowej, dedykowanej bazy danych przeznaczonej do usunięcia, z dostępnym pgvector i odpowiednią konfiguracją
hasła,/TLS i/sieci. Jako operator konfigurujący bazę zastosuj
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) jeden raz, a następnie [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Wykonaj instrukcje z [laboratorium dotyczącym bazy danych](../04-Database/README.md) w części o roli i/ustawianiu hasła.

Schemat tworzy rolę z uprawnieniami wyłącznie do odczytu `mcp_reader` i wymusza RLS na wszystkich tabelach
dzierżawców. Przydziel aplikacji osobne konto niebędące właścicielem, dziedziczące tę rolę. Nigdy nie
nadawaj mu uprawnień superużytkownika, `BYPASSRLS`uprawnień do zapisu ani możliwości dowolnego tworzenia schematów.
Podczas uruchamiania odrzucane są oczywiste role omijające zabezpieczenia; uprawnienia bazy danych i/własność nadal wymagają
weryfikacji przez operatora oraz sprawdzenia na działającej bazie.

Dane przykładowe są syntetyczne, a znane sumy to: przychód ze sprzedaży kurtek przeciwdeszczowych w Seattle wynosi
`"160.00"` dla dwóch sztuk; przychód ze sprzedaży rękawic ogrodowych w Redmond wynosi `"36.00"` dla trzech sztuk.
Skrypt wprowadzający dane nie tworzy fikcyjnych embeddingów.

## Uruchamianie z rzeczywistymi zależnościami

Po podaniu `DATABASE_URL` i `ALLOWED_STORES=seattle` uruchom:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Wpisz pełny DSN środowiska uruchomieniowego w zamaskowanym monicie, na przykład
`postgresql://zava_app:<password>@<host>:5432/zava_lab` używając rzeczywistego
hasła i hosta. Zakoduj znaki zastrzeżone w haśle procentowo
zgodnie z wymaganiami URI połączenia PostgreSQL. Nie wklejaj danych uwierzytelniających do śledzonego przez system kontroli wersji
pliku ani zgłoszenia.
Ta zmienna środowiskowa będzie dostępna dla tego procesu i jego
procesów potomnych; użyj zaufanego terminala i po zakończeniu wyczyść ją za pomocą
`Remove-Item Env:DATABASE_URL`.

Klient używa interpretera Pythona z tego środowiska, aby uruchomić `server.py`, jawnie
wykrywa dostępne narzędzia i pobiera raport sprzedaży z Seattle. Polecenie hosta uruchamiające
sam serwer to `python server.py` z użyciem tego środowiska wirtualnego.
Oczekuje on na dane wejściowe MCP przez stdio; nie jest to adres URL przeglądarki.

Konfiguracja Foundry jest wymagana tylko do wyszukiwania i wczytywania danych. Skorzystaj z
[laboratorium dotyczącego wyszukiwania](../07-Semantic-Search/README.md) , aby przyznać dostęp osobnej tożsamości dostawcy
, wygenerować rzeczywiste wektory za pomocą `python ingest.py`i porównać wyniki
wyszukiwania semantycznego,/hybrydowego i/rekomendacji. Zmiana modelu wymaga ponownego
wczytania danych, zamiast mieszania przestrzeni wektorowych.

## Weryfikacja izolacji w rzeczywistym PostgreSQL

Ustaw `TEST_DATABASE_URL` na ograniczone konto środowiska uruchomieniowego dla wcześniej wypełnionej danymi
dedykowanej bazy danych. Następnie uruchom z katalogu `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Najpierw ustaw `DATABASE_URL` za pomocą opisanego wyżej zamaskowanego monitu. Test działający na prawdziwej bazie wymaga
uprawnień dostępu do obu sklepów z przykładowymi danymi, dlatego użyj ograniczonego konta bazy danych
z laboratorium 04, a nie konta do konfiguracji bazy. Po zakończeniu ćwiczeń na działającej bazie wyczyść obie zmienne środowiskowe.
Gdy zakończysz ćwiczenia na działającej bazie.

Test nie konfiguruje bazy/ani jej nie usuwa, nie tworzy ról czy nie wdraża żadnych elementów.
Sprawdza rzeczywiste odrzucenie RLS bez kontekstu, dostęp do obu sklepów przez ponownie użyte połączenie,
operacje współbieżne, czyszczenie po wycofaniu transakcji oraz odrzucanie zapisów. Bez DSN
pytest pomija te testy; atrapy nie potwierdzają rzeczywistego działania RLS.

## Czego się nauczysz

Jedna spójna aplikacja może uczyć routingu protokołu, bezpiecznego dostępu do bazy danych, wyszukiwania
i granic operacyjnych bez powielania niekompletnych fragmentów kodu.
Wróć do [mapy lekcji](../README.md) lub rozpocznij od
[wprowadzenia](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->