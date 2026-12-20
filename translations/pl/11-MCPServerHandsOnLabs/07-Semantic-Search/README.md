# Integracja wyszukiwania semantycznego

Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj CPython **3.13.17**, **mcp 2.3.0**, oraz opcjonalnego Inspectora **2.18.0**.
Adaptery [dostawcy i repozytorium](../../../../11-MCPServerHandsOnLabs/solution/retail.py) oraz
[polecenie ingestii](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) stanowią działające źródło kodu dla tego etapu.
Zarezerwuj 45–90 minut, nie licząc konfiguracji i aprowizacji usług w chmurze. Ukończ
[tworzenie narzędzi](../06-Tools/README.md). Ingestia na żywo i wyszukiwanie wymagają
bazy danych z laboratorium 04 oraz opcjonalnej konfiguracji dostawcy z laboratorium 03;
testy adaptera nie wymagają żadnej z tych usług.

## Cele nauki

- Zintegruj osadzania Azure OpenAI w Microsoft Foundry.
- Użyj podobieństwa cosinusowego pgvector.
- Zbuduj wyszukiwanie produktów w języku naturalnym.
- Połącz sygnały wyszukiwania pełnotekstowego i wektorowego.
- Mierz i optymalizuj zapytania wektorowe.
- Generuj rekomendacje na podstawie podobieństwa produktów.

## Zachowaj zgodność ingestii i pobierania danych

Osadzenie to reprezentacja liczbowa, a nie identyfikator dokumentu ani
uprawnienie. Porównuj wektory tylko wtedy, gdy zostały wygenerowane przy zgodnych ustawieniach
modelu/wdrożenia i wymiarach. Ten przykład żąda 1536 wymiarów
i zapisuje je w `vector(1536)`. Wybierz wdrożenie obsługujące to żądanie;
nie zakładaj zgodności na podstawie wybranej przez użytkownika nazwy wdrożenia.

Adapter dostawcy aplikacji używa punktu końcowego zasobu oraz
`/openai/v1/embeddings`. Wartość `model` żądania to rzeczywista nazwa wdrożenia.
Pobiera osobny token dostępu Entra dla dostawcy i nie przekazuje dalej
tokena MCP. Zobacz [oficjalny przewodnik po osadzaniach](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Nie ma awaryjnego użycia losowych wektorów ani zmyślonych rankingów. Błędy HTTP są
widoczne; wektory o nieprawidłowym formacie, niebędące liczbami skończonymi, zerowe lub o niewłaściwej długości są odrzucane.
Test z wstrzykniętym dostawcą weryfikuje wysyłane żądanie i strukturę odpowiedzi,
ale sprawdzenie rzeczywistego wdrożenia i tożsamości wymaga wywołania na żywo z
odpowiednimi poświadczeniami.

## Generowanie wektorów produktów

Ukończ konfigurację [bazy danych](../04-Database/README.md) i
[dostawcy](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Przed wysłaniem opisów do zewnętrznego dostawcy sprawdź ich treść. Dołączone
rekordy są syntetyczne; rzeczywisty katalog/i dane klientów mogą podlegać dodatkowym
wymaganiom dotyczącym lokalizacji danych i poufności.

Przekaż `INGEST_DATABASE_URL` wyłącznie procesowi ingestii operatora, używając
osobnego, ograniczonego loginu dziedziczącego uprawnienia `mcp_ingest` z laboratorium 04. Może on odczytywać
opisy produktów i wstawiać lub aktualizować osadzenia zgodnie z zasadami ograniczonymi do sklepu, ale nie może
modyfikować danych sprzedażowych ani klientów. Jest to odrębne od loginu używanego w czasie działania. Ingestia
nie otrzymuje dowolnego tekstu od wywołującego MCP i nie jest udostępniona jako narzędzie.

W katalogu `solution`, uruchom:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Podaj również `DATABASE_URL` oraz `ALLOWED_STORES` zgodnie z opisem w
[konfiguracji rozwiązania](../solution/README.md#run-against-real-dependencies), a także
ustawienia dostawcy z laboratorium 03. Program ingestii nie wyświetla komunikatu o powodzeniu:
normalne zakończenie oznacza, że program wykonał zadanie; w razie błędu zostanie on wypisany. Po zakończeniu usuń
DSN ingestii z terminala za pomocą `Remove-Item Env:INGEST_DATABASE_URL`.

Ingestia ogranicza każdą transakcję do jednego sklepu, wywołuje rzeczywistego dostawcę poza
transakcją, a następnie przekazuje zwrócony wektor jako wartość SQL. Nie
utrzymuje otwartej transakcji bazy danych podczas oczekiwania na zewnętrzne żądanie wygenerowania osadzenia.
Ponowne uruchomienie aktualizuje istniejące `(store_id, product_id)` osadzenia.

W tym niewielkim laboratorium używa się jednego skonfigurowanego wdrożenia i nie stosuje pamięci podręcznej osadzeń. W przypadku migracji
modelu odtwórz korpus wektorów w tabeli i indeksie z wersjonowaniem/oraz
przełącz zapytania atomowo; nie łącz starych/i nowych wektorów. Klucz pamięci podręcznej w środowisku produkcyjnym
musi uwzględniać dzierżawcę/klasyfikację danych, wersję modelu, wymiary oraz
znormalizowany tekst, a także mieć ograniczony rozmiar, czas wygaśnięcia i unieważnianie.

## Porównanie wyszukiwania semantycznego i hybrydowego

Wywołaj `search_products` za pośrednictwem zgodnego hosta, na przykład opcjonalnej konfiguracji
[VS Code](../09-VS-Code/README.md), używając:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

To obiekt argumentów narzędzia. Narzędzie sprawdza uprawnienia **przed**
wywołaniem dostawcy, więc odrzucone sklepy nie zużywają zasobów dostawcy ani
nie powodują odczytów z bazy danych. Podany `client.py` pokazuje `sales_summary` wyłącznie;
nie wykonuje tego wyszukiwania. Jeśli nie masz zgodnego hosta, użyj testów dostawcy
i protokołu w trybie offline; nie sprawdzają one wyszukiwania na żywo.

Tryb semantyczny szereguje wyniki według `1 - cosine_distance`. Tryb hybrydowy łączy ten wynik
z rankingiem pełnotekstowym PostgreSQL, używając jawnych wag przykładowych: 0,7 i 0,3.
Te wyniki nie są skalibrowanymi prawdopodobieństwami trafności, a wagi nie są
najlepszymi wartościami popartymi dowodami. Deterministyczne rozstrzyganie remisów według identyfikatora produktu stabilizuje
ranking dla równych wyników.

Stałe zapytanie hybrydowe stawia na przejrzystość i dokładną ewaluację małego zbioru danych.
Nie zakłada ono wydajnego pobierania kandydatów za pomocą HNSW. W przypadku większych zbiorów danych porównaj
zbiory kandydatów filtrowane według dzierżawcy, fuzję rang wzajemnych i dokładne wartości bazowe
przed zmianą sposobu pobierania danych. Fuzja rang wzajemnych łączy rankingi
na podstawie pozycji każdego elementu na listach; czułość określa, ile trafnych
wyników znajduje wyszukiwanie. Oceniaj czułość po zastosowaniu filtrowania RLS.

## Polecanie powiązanych produktów

`recommend_products(store_id, product_id, limit)` odczytuje wektor produktu początkowego
w kontekście tego samego sklepu, wyszukuje podobne produkty i wyklucza produkt początkowy.
Identyfikator produktu z innego sklepu nie omija RLS ani kontroli sklepu
przeprowadzanej przez aplikację. Brakujące osadzenia powodują jawne błędy.

Wyniki wyszukiwania zawierają identyfikatory produktów źródłowych, nazwy, opisy i podobieństwo. Host
może wykorzystać te informacje jako kontekst generowania wspomaganego pobieraniem danych, wraz z cytowaniami
i rozdzieleniem instrukcji od/danych. Ten przykład nie zakłada wdrożenia modelu czatu ani po cichu nie wysyła wyników wyszukiwania do drugiego dostawcy.
—

## Sprawdź działanie

Przygotuj niewielki zbiór trafności: tekst zapytania, autoryzowany sklep, oczekiwane produkty
i celowo nietrafne pozycje. Porównaj czułość wyszukiwania semantycznego i hybrydowego przy
stałym limicie, opóźnieniu i koszcie dostawcy. Uwzględnij puste wyniki i sklep bez
wektorów. Nigdy nie przedstawiaj pomiarów na podstawie odpowiedzi testowego dostawcy jako rzeczywistych.

Najpierw uruchom testy adaptera dostawcy z `solution` :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Testy powinny zakończyć się bez błędów; korzystają z wstrzykniętego dostawcy.
Po ingestii na żywo sprawdź liczbę wektorów/i wymiary w każdym sklepie, a następnie wykonaj wyszukiwanie
przy użyciu roli środowiska uruchomieniowego. Zapisz rzeczywisty/model/i wersję wdrożenia oraz daty wraz z
wynikami pomiarów.

Sprawdź swoją wiedzę: jeśli osadzanie przez dostawcę się nie powiedzie, wyszukiwanie zwraca
błąd zamiast zmyślonych wyników. Rzeczywiste porównanie trafności wymaga
prawdziwych wektorów wygenerowanych przy zgodnych ustawieniach modelu i wymiarów.

## Czego się nauczono

Przydatne pobieranie danych wymaga zgodnych wektorów, izolacji dzierżawców i zmierzonej
trafności. [Poprzednia: tworzenie narzędzi](../06-Tools/README.md) |
[Następna: testowanie i debugowanie](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->