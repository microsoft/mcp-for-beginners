# Konfiguracja środowiska

Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj CPython **3.13.17**, **mcp 2.3.0**, oraz opcjonalnego Inspectora **2.18.0**.
Konfiguracja [rozwiązania](../solution/README.md) jest wiążącym przewodnikiem po uruchomieniu.
Przeznacz na laboratorium 45–90 minut, nie licząc pobierania plików i udostępniania zasobów w chmurze.
Najpierw przeczytaj [kwestie bezpieczeństwa](../02-Security/README.md) i przygotuj Pythona, Git oraz
edytor. Baza danych i Azure są opcjonalne w ćwiczeniu offline.

## Cele nauki

- Zainstaluj i skonfiguruj narzędzia programistyczne.
- Udostępnij zasoby Azure wymagane w opcjonalnych ćwiczeniach z dostawcą.
- Skonfiguruj PostgreSQL i opcjonalne kontenery.
- Sprawdź łączność przed użyciem MCP.
- Rozwiązuj problemy z konfiguracją i zależnościami.
- Poznaj strukturę plików i przepływ pracy programistycznej.

## Zacznij offline

Zainstaluj obsługiwaną wersję CPythona ze strony
[Pobieranie Pythona](https://www.python.org/downloads/release/python-31317/).
Użyj Git i edytora. W katalogu głównym repozytorium uruchom w PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Sprawdź, czy interpreter zgłasza wersję `3.13.17`. Zestaw testów offline korzysta z zależności
zewnętrznych zainstalowanych wyłącznie na potrzeby testów oraz z rzeczywistego pakietu MCP SDK. Nie wymaga/ani
danych uwierzytelniających do chmury. Jeśli nie skonfigurowano
`TEST_DATABASE_URL`, test RLS działający na żywo zostanie pominięty — nie oznacza to, że test RLS zakończył się powodzeniem.

W systemach macOS i/Linux użyj tych samych poleceń, zastępując `.venv/bin/python` zamiast
ścieżki do pliku wykonywalnego Windows i składni zmiennej katalogu/właściwej dla używanej powłoki.
Nie wyłączaj weryfikacji certyfikatu, aby naprawić problem z pobieraniem pakietu.

## Skonfiguruj rzeczywistą bazę danych

Użyj **przeznaczonej do tego, tymczasowej** bazy danych PostgreSQL z zainstalowanym pgvector.
Dostępność PostgreSQL i pgvector w określonych wersjach zależy od dostawcy i
sposobu instalacji. Skorzystaj z
[laboratorium baz danych](../04-Database/README.md) aby utworzyć schemat, wypełnić go danymi i
utworzyć ograniczone konto logowania. Zabezpieczenia warstwy transportowej ((TLS)) chronią ruch sieciowy
między aplikacją a usługą bazy danych.

Skopiuj `.env.example` do `.env` jako punktu odniesienia przy tworzeniu własnej konfiguracji. Python
nie wczytuje automatycznie tego pliku. Przekaż wartości za pośrednictwem powłoki lub
mechanizmu obsługi sekretów/używanego na platformie hostującej. `.env` jest ignorowany przez Git i wykluczony z
kontekstu kompilacji kontenera. Zmienna środowiskowa to nazwana wartość przekazywana
procesowi; nazwa źródła danych ((DSN)) to ciąg połączenia wskazujący
bazę danych i konto logowania.

Ustaw `DATABASE_URL` na DSN ograniczonego konta używanego w czasie działania aplikacji, a
`ALLOWED_STORES=seattle` skonfiguruj w zaufanej konfiguracji procesu. Nie umieszczaj haseł
w historii poleceń ani w śledzonym pliku. W VS Code użyj konfiguracji opartej na monitach
opisanej w [laboratorium 09](../09-VS-Code/README.md).

## Dodaj Microsoft Foundry tylko wtedy, gdy jest potrzebne

Narzędzia do sprawdzania kondycji/schematu/sprzedaży nie wymagają wdrożenia modelu embeddingowego. Wyszukiwanie i
indeksowanie już tak. Postępując zgodnie z zatwierdzonymi przez organizację procedurami udostępniania zasobów:

1. Wybierz odpowiednią subskrypcję Azure, region, grupę zasobów i budżet.
1. Udostępnij zasób Azure OpenAI w Microsoft Foundry i wdróż
   model embeddingowy obsługujący wymagane w przykładzie 1536 wymiarów.
1. Przyznaj tożsamości/używanej do indeksowania minimalne wymagane uprawnienia, na przykład
   `Cognitive Services OpenAI User`, ograniczone do tego zasobu.
1. Ustaw `AZURE_OPENAI_ENDPOINT` na punkt końcowy zasobu, a
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` na **nazwę wdrożenia**.
1. Zaloguj się lokalnie przy użyciu zatwierdzonej tożsamości Azure CLI albo użyj tożsamości zarządzanej w zatwierdzonym środowisku Azure.
   w zatwierdzonym środowisku Azure.

Punkt końcowy zasobu nie jest adresem URL projektu Foundry. Nie zgaduj nazwy
wdrożenia modelu, jego dostępności, limitów tokenów ani kosztów na podstawie przykładu.
Postępuj zgodnie z [aktualnym przewodnikiem dotyczącym embeddings](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Udostępnianie zasobów w chmurze i płatne wywołania to ćwiczenia opcjonalne, które nie wchodzą w zakres
domyślnego polecenia testowego.

## Opcjonalny przepływ pracy z kontenerami

Użyj [dostarczonego pliku Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) jako lokalnego ćwiczenia z pakowaniem dla stdio. Przeczytaj
ograniczenia dotyczące wdrażania [zanim uruchomisz kontener. Instalowanie Dockera, włączanie wirtualizacji ani wdrażanie](../10-Deployment/README.md)
infrastruktury chmurowej nie są konieczne na ścieżce offline.
Nie są konieczne na ścieżce offline.

## Rozwiązuj problemy warstwa po warstwie

| Objaw | Co sprawdzić |
| --- | --- |
| Błąd importu SDK | Sprawdź wybrany interpreter oraz `mcp==2.3.0` w tym środowisku. |
| Brak zmiennej środowiskowej | Ustaw zaufane wartości `DATABASE_URL` i `ALLOWED_STORES`; nie dodawaj nadmiernie liberalnych wartości domyślnych. |
| Brak dostępu do bazy danych | Osobno sprawdź hasło, TLS, trasę sieciową, członkostwo w rolach, schemat i instalację pgvector. |
| Pusty raport | Sprawdź syntetyczne dane początkowe, daty i autoryzowany sklep. Nie wyłączaj RLS. |
| Błąd 401 dostawcy/403 | Sprawdź osobno odbiorców tokenu dostawcy oraz rolę tożsamości przypisaną do zasobu. |
| Błąd 404 dostawcy | Sprawdź punkt końcowy zasobu i rzeczywistą nazwę wdrożenia. |
| Błąd wymiarów wektorów | Dopasuj schemat, wektory indeksowania i zapytania oraz konfigurację wdrożenia. Po zmianie modelu ponownie zaindeksuj dane. |
| Host używa starego protokołu | Zaktualizuj hosta albo użyj oficjalnego klienta; nie zmieniaj ponownie tego przykładu, aby korzystał z uzgadniania połączenia. |

## Ćwiczenie

Uruchom ścieżkę offline w nowym środowisku wirtualnym. Zapisz informacje o interpreterze,
wersję SDK, wynik polecenia i jawnie pominięte testy. Następnie zdecyduj, czy
udostępnić usługi zewnętrzne; ich wyniki zapisuj oddzielnie od wyników testów offline.

Sprawdź wynik: pytest powinien zakończyć działanie bez błędów. Jeśli nie skonfigurowano
`TEST_DATABASE_URL`, test działający na żywo z bazą danych zostanie pominięty; pominięcie nie dowodzi
że izolacja PostgreSQL działa.

## Czego się nauczysz

Przydatna konfiguracja zaczyna się od powtarzalnego testu lokalnego, a nie od wdrożenia w chmurze.
[Poprzednia sekcja: bezpieczeństwo](../02-Security/README.md) |
[Następna sekcja: projektowanie bazy danych](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->