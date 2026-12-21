# Laboratoria dotyczące baz danych MCP i wyszukiwania

Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ta opcjonalna, zaawansowana ścieżka następuje po module 10 i wykorzystuje wcześniejsze koncepcje MCP
w scenariuszu handlu detalicznego. Zbuduj serwer analityczny dla handlu detalicznego z dostępem tylko do odczytu, używający PostgreSQL,
zabezpieczeń na poziomie wierszy (RLS), oraz wyszukiwania produktów z użyciem Azure OpenAI w Microsoft
Foundry. Użyj **CPython 3.13.17**, **mcp 2.3.0**, oraz, opcjonalnie,
**MCP Inspector 2.18.0**.
Te [przypięte zależności](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) oraz
[działające rozwiązanie](./solution/README.md) są częścią tego programu nauczania.
Generowanie wspomagane wyszukiwaniem (RAG) wykorzystuje wyszukane dane, aby ugruntować odpowiedź modelu.
Żądanie wymagające wielu rund komunikacji (MRTR) umożliwia serwerowi poproszenie klienta o
brakujące dane wejściowe przed zakończeniem operacji.

## Wybierz kolejne laboratorium

Te 13 laboratoriów korzysta z jednej wspólnej aplikacji; nie są to osobne serwery. Zaplanuj
45–90 minut na laboratorium, nie licząc konfiguracji, pobierania plików i aprowizacji usług w chmurze.
Wczesne laboratoria objaśniają projekt, a późniejsze bazują na konfiguracji i pracy z bazą danych
z wcześniejszych etapów. Ćwiczenia dotyczące chmury i hosta są opcjonalne i wymagają dodatkowych usług.
Ten przykład edukacyjny nie stanowi certyfikacji produkcyjnej.

| Lekcja | Zakres | Źródło lub ćwiczenie |
| --- | --- | --- |
| [00 Wprowadzenie](./00-Introduction/README.md) | Korzyści MCP, wymagania handlu detalicznego, architektura, wzorce dla przedsiębiorstw, technologie | Uzasadnienie biznesowe i granice zaufania |
| [01 Architektura](./01-Architecture/README.md) | Warstwy, obsługa wielu dzierżawców, pule połączeń, cykl życia zasobów, błędy i kompromisy | `server.py`, `retail.py`, `schema.sql` |
| [02 Bezpieczeństwo](./02-Security/README.md) | RLS, tożsamość Azure, autoryzacja, audyt, testowanie i reagowanie na zagrożenia | Weryfikacja podmiotu, kontekst lokalny dla transakcji, aktualny projekt autoryzacji HTTP |
| [03 Konfiguracja](./03-Setup/README.md) | Narzędzia, aprowizacja Azure, kontenery, łączność, rozwiązywanie problemów, przepływ pracy | Najpierw konfiguracja offline; opcjonalne usługi kontrolowane przez operatora |
| [04 Baza danych](./04-Database/README.md) | Schemat handlu detalicznego, pgvector, RLS, dane syntetyczne, wydajność, kopie zapasowe i odzyskiwanie | `schema.sql`, `seed.sql`, weryfikacja rzeczywistej bazy danych |
| [05 Serwer](./05-MCP-Server/README.md) | Serwer SDK, pule połączeń, introspekcja, wykonywanie zapytań, kontekst, kondycja, testowanie lokalne | Oficjalne `MCPServer`, wykrywanie, łączenie stdio |
| [06 Narzędzia](./06-Tools/README.md) | Walidacja, bezpieczne zapytania, introspekcja, analityka, błędy, optymalizacja | Pięć kierowanych narzędzi i wybór sklepu MRTR |
| [07 Wyszukiwanie](./07-Semantic-Search/README.md) | Osadzenia, pgvector, wyszukiwanie semantyczne/i hybrydowe, optymalizacja, rekomendacje | Adapter dostawcy, pozyskiwanie danych, ranking i narzędzia rekomendacyjne |
| [08 Testowanie](./08-Testing/README.md) | Testy jednostkowe/i integracyjne, debugowanie, realistyczne obciążenie, monitorowanie, CI | Testy protokołu SDK offline/oraz opcjonalny test RLS na żywo |
| [09 VS Code](./09-VS-Code/README.md) | Ustawienia hosta, czat, debugowanie, prompty, obszar roboczy i wiele serwerów | Aktualna konfiguracja stdio i jawne argumenty żądania |
| [10 Wdrażanie](./10-Deployment/README.md) | Kontener wieloetapowy, Container Apps, sieć, wysoka dostępność PostgreSQL, CI/i CD, skalowanie, monitorowanie | Kontener stdio i ćwiczenie wdrażania zdalnego za bramką; fakultatywne [laboratorium z dwiema replikami](./10-Deployment/two-replicas/README.md) |
| [11 Monitorowanie](./11-Monitoring/README.md) | Application Insights, dzienniki, metryki, alerty, pulpity nawigacyjne, podręczniki operacyjne | Lokalna telemetria i opcjonalne ćwiczenia z obserwowalności w chmurze |
| [12 Najlepsze praktyki](./12-Best-Practices/README.md) | Wydajność, wzmacnianie zabezpieczeń, skalowanie, operacje, koszty, społeczność | Mierzalny projekt końcowy i kryteria akceptacji produkcyjnej |

## Zacznij tutaj

**Poprzednia ścieżka:** [moduł 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Jeśli masz już równoważne doświadczenie w uruchamianiu serwera i klienta MCP,
przejdź do tego opcjonalnego etapu. Przydatna będzie znajomość Pythona, terminala, podstaw
SQL i zmiennych środowiskowych.
Przeczytaj [wprowadzenie](./00-Introduction/README.md), a następnie wykonuj laboratoria po kolei
w kolejności. Zacznij od [testów offline](./solution/README.md#run-without-external-services)
przed aprowizacją czegokolwiek. Wymagane są Python i pobranie zależności;
testy offline nie wymagają Azure, PostgreSQL, Docker ani VS Code.

Aplikacja udostępnia nazwane, sparametryzowane operacje tylko do odczytu, zamiast nieograniczonego
SQL tworzonego przez model. Lekcja dotycząca bezpiecznego wykonywania zapytań obejmuje również introspekcję i
analitykę, nie sugerując, że filtrowanie słów kluczowych SQL stanowi granicę bezpieczeństwa.
Wybór sklepu jest jawny przy każdym wywołaniu; brak wyboru oznacza
żądanie wymagające wielu rund komunikacji (MRTR), a nie stan połączenia.

## Wybierz odpowiednie testy

Testy offline sprawdzają **rzeczywisty oficjalny SDK**, wykrywanie, stdio JSON-RPC,
wymagane `resultType`, odrzucanie nieobsługiwanych wersji, wszystkie pięć narzędzi, MRTR, walidację
argumentów, dzienniki operatora kierowane na stderr oraz wstrzyknięte granice/dostawcy bazy danych.
Nie **potwierdzają** one działania RLS w PostgreSQL, jakości rankingu pgvector, tożsamości Azure,
dostępności wdrożenia Foundry, współdziałania z VS Code, kompilacji kontenerów
ani infrastruktury Azure.

Test bazy danych na żywo uruchamia się tylko wtedy, gdy `TEST_DATABASE_URL` wskazuje już
aprowizowaną, wypełnioną danymi testowymi bazę danych laboratoryjnych, którą można usunąć. Bez tego ustawienia pytest
pomija test na żywo; użyj rzeczywistej bazy danych, aby sprawdzić RLS. Domyślne polecenie testowe
nie wdraża zasobów w chmurze, nie uruchamia Dockera ani nie generuje opłat za chmurę.

## Oficjalne materiały

- [Dziennik zmian wersji](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Autoryzacja](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Najlepsze praktyki bezpieczeństwa](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Społeczność MCP](https://modelcontextprotocol.io/community/communication)

Po projekcie końcowym przejdź do [modułu 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->