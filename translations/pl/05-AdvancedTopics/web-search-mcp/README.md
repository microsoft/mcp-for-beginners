# Zbuduj serwer MCP do wyszukiwania w sieci

Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Użyj Pythona **3.13.17** i `mcp` **2.3.0**. Znajdź `httpx`, `pydantic`,
oraz `python-dotenv` wersje w [przypiętych wymaganiach modułu](../../../../05-AdvancedTopics/requirements.txt).

**Etap 5 · Zaawansowany · Szacowany czas: 60–120 minut**, bez konfiguracji, pobierania
i udostępniania zasobów w chmurze. Ukończ [Moduł 09](../../09-CaseStudy/README.md).
Ćwiczenie na żywo wymaga również konta SerpAPI i klucza; jeśli ich nie masz, użyj przygotowanych
poniżej testów.
Typ MIME określa format treści pobieranej przez przyszłe narzędzie.

## Cele nauki

- Zintegruj zewnętrzne API, nie ujawniając jego poświadczeń modelowi.
- Udostępnij narzędzia do wyszukiwania w sieci, wiadomości, produktów i dowodów z odpowiedzi.
- Zwracaj uporządkowane wyniki z adresami URL źródeł i dostępnymi znacznikami czasu.
- Zgłaszaj błędy dostawcy jako błędy narzędzia, w tym ograniczenia liczby żądań.
- Uruchamiaj zautomatyzowane i interaktywne klienty oficjalnego SDK.

## Architektura

Ten [klient](../../../../05-AdvancedTopics/web-search-mcp/client.py) uruchamia [serwer](../../../../05-AdvancedTopics/web-search-mcp/server.py) za pośrednictwem stdio.
`Client(..., mode="2026-07-28")` korzysta z nowoczesnego wykrywania i metadanych dla każdego żądania
zamiast uzgadniania podczas inicjalizacji. `SearchProvider` utrzymuje pulowane
połączenie HTTP i odczytuje dane SerpAPI z jednego, stałego punktu końcowego HTTPS.

| Narzędzie | Dane wejściowe | Dane źródłowe |
| --- | --- | --- |
| `general_search` | `query`, opcjonalne `num_results` | Wyniki organiczne |
| `news_search` | `query`, opcjonalne `num_results` | Wiadomości i daty |
| `product_search` | `query`, opcjonalne `num_results` | Ceny i oceny |
| `qna` | `question` | Dowody z odpowiedzi lub fragmenty wyników organicznych |

Narzędzia akceptują zapytania o długości do 500 znaków i od 1 do 10 wyników. Puste lub zawierające wyłącznie białe znaki
zapytania są odrzucane. Puste wyniki udanego wyszukiwania różnią się od błędu dostawcy.
Wyniki nie są dowodem: weryfikuj twierdzenia i zachowuj cytowania, przekazując je
modelowi.

## Konfiguracja i uruchamianie

W katalogu `05-AdvancedTopics`utwórz środowisko wirtualne i zainstaluj zależności:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Uzyskaj klucz SerpAPI na własnym koncie. Utwórz nieuwzględniany w systemie kontroli wersji plik
`05-AdvancedTopics/web-search-mcp/.env` z tym wpisem, zastępując
wartość zastępczą swoim kluczem:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Serwer wczytuje ten plik podczas uruchamiania. Nie zatwierdzaj go w systemie kontroli wersji, nie umieszczaj klucza
w notatniku ani nie przekazuj go jako argumentu narzędzia. Żądania na żywo mogą zużywać limit
dostawcy lub wiązać się z opłatami.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

Klient uruchamia własny podproces; nie uruchamiaj drugiego serwera w osobnym terminalu.
Aby skonfigurować innego hosta MCP, użyj pliku wykonywalnego Pythona ze swojego środowiska oraz
bezwzględnej ścieżki do `server.py` jako polecenia stdio. Brak poświadczeń
powoduje jawny błąd podczas uruchamiania. Samo zaimportowanie fabryki serwera na potrzeby testów
nie wymaga klucza.

Zautomatyzowany klient wyświetla wybrany protokół, nazwy narzędzi i
uporządkowany wynik każdego wyszukiwania. W trybie interaktywnym wpisz nazwę narzędzia z listy,
a następnie zapytanie; pozostaw nazwę narzędzia pustą, aby zakończyć. Jeśli podczas uruchamiania pojawi się komunikat o braku klucza, umieść
w `SERPAPI_KEY` nieuwzględnianym w systemie kontroli wersji pliku
`05-AdvancedTopics/web-search-mcp/.env` przed uruchomieniem klienta;
obecny klient nie przekazuje tej zmiennej z terminala.
Wyniki dostawcy są różne, a jego błąd jest zgłaszany zamiast
zastępowania go przykładowymi wynikami.

## Obecne funkcje protokołu

Oprócz czterech narzędzi serwer udostępnia `search://readme` zasób
i `research_plan` prompt. SDK udostępnia schematy, `resultType`wskazówki dotyczące pamięci podręcznej oraz
inne elementy. URI zasobów opisują treść; nie upoważniają do dostępu.
Odpowiedzi list/wykrywania pozostają niezmienne w obrębie danego procesu.

Serwer nie używa przestarzałych funkcji Roots, Sampling ani Logging. Standardowe
logi Pythona trafiają na stderr, pozostawiając stdout dla ramek MCP. Serwer nie wysyła
`logging/setLevel` ani nie ustanawia sesji MCP.

## Obsługa błędów i bezpieczeństwo

Przekroczenia limitu czasu u dostawcy, błędy HTTP, nieprawidłowy JSON i błędy na poziomie dostawcy
powodują zgłoszenie `ToolError`błędu. Klient sprawdza `is_error` i kończy działanie z niepowodzeniem w przypadku
błędu narzędzia, zamiast wyświetlać błąd jako poprawną odpowiedź. Odpowiedź 429
jest widoczna; ten przykład celowo nie ponawia płatnych żądań.
Dodaj ograniczone ponawianie z opóźnieniem, uwzględniające specyfikę dostawcy, dopiero po ustaleniu, jak stosują się limity i
idempotencja.

SerpAPI wymaga klucza w ciągu zapytania wysyłanego na zewnątrz. Dlatego aplikacja
nigdy nie zapisuje w logach pełnego adresu URL, surowego wyjątku HTTP ani treści błędu dostawcy.
Skonfiguruj logi dostępu infrastruktury zgodnie z tą samą zasadą redakcji. Do wywołującego trafiają tylko
bezpieczne informacje o statusie.

Zwracane fragmenty tekstu, tytuły i adresy URL to niezaufane dane. Nie wykonuj zawartych w nich
instrukcji, nie pobieraj dowolnych adresów URL ani nie uruchamiaj tekstu z wyników wyszukiwania.
Zabezpiecz każde przyszłe narzędzie pobierające przed przekierowaniami, adresami prywatnymi,
punktami końcowymi metadanych i zatruwaniem DNS.

## Testowanie bez SerpAPI

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Testy używają oficjalnego SDK w połączeniu z rzeczywistą instancją serwera i mockowanym
transportem HTTP dostawcy. Sprawdzają wszystkie cztery narzędzia, zasób, prompt,
walidację, błędy dostawcy i redakcję. Nie ma tu produkcyjnego
mechanizmu zastępczego z mockiem. Testy z mockiem nie sprawdzają żądań na żywo do SerpAPI, które
wymagają poświadczeń.

## Przećwicz

Dodaj filtr aktualności obsługiwany przez dostawcę i przetestuj wychodzące
parametry za pomocą mockowanego transportu. Porównaj dwa źródła, zachowaj ich
adresy URL i daty oraz wyjaśnij różnicę między czasem wyszukiwania a datą publikacji.
Nie wyciągaj wniosków o aktualności na podstawie pozycji wyniku.

## Sprawdź i podsumuj

Czy pozycja wyniku wyszukiwania dowodzi, że zawarte w nim informacje są aktualne? Nie.
Sprawdź niezależnie źródło i datę publikacji. Nie umieszczaj klucza dostawcy
w argumentach narzędzia i traktuj zwracane fragmenty tekstu jako niezaufane dane.

## Co dalej

**Poprzedni temat:** [bezpieczeństwo](../mcp-security/README.md) ·
**Następny temat:** [strumieniowanie w czasie rzeczywistym](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->