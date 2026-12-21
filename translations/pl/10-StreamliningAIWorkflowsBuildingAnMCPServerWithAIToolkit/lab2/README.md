# Laboratorium 2: Podłącz agenta przeglądarkowego do nowoczesnych narzędzi MCP

Zbuduj agenta automatyzującego przeglądarkę, który wykrywa narzędzia i nawiguje po stronie za pomocą
Playwright, a opcjonalnie przekazuje wyniki narzędzi do modelu Microsoft Foundry.
Ta lekcja jest zgodna ze specyfikacją [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Poziom:** Średnio zaawansowany. **Czas:** 45–90 minut, bez uwzględnienia konfiguracji, pobierania plików
i aprowizacji zasobów w chmurze.

## Cele nauki

- Rozróżniaj hosta agenta, klienta MCP, serwer i API dostawcy modelu.
- Wykrywaj możliwości serwera bez używania przestarzałego uzgadniania inicjalizacyjnego.
- Nawiguj po stronie i pobieraj widoczną treść za pomocą rzeczywistej przeglądarki bez interfejsu graficznego.
- Konwertuj typowane schematy i wyniki narzędzi MCP na komunikaty dostawcy modelu.
- Ograniczaj uprawnienia, koszty i pętle wywołań narzędzi.

## Wymagania wstępne

Ukończ [Laboratorium 1](../lab1/README.md), a następnie zainstaluj CPython **3.13.17**.
W przykładzie przypięto wersję MCP SDK **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
oraz opcjonalnie debugpy **1.8.22**. Polecenia instalacji, oba transporty i testy
znajdziesz w [działającym przykładzie](code/README.md).

## Jak działa narzędzie przeglądarkowe

Serwer [przeglądarki](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) korzysta z Python SDK i opakowuje
API Chromium z Playwright. Playwright steruje przeglądarką z poziomu Pythona. Jedyne narzędzie
serwera, `inspect_lesson_page`, wczytuje dołączoną stronę
za pomocą przechwytywania żądań Playwright; wszystkie pozostałe żądania przeglądarki są
przerywane. Nie jest potrzebne konto, pobieranie treści ze stron, przesyłanie plików ani modyfikowanie rzeczywistych witryn.
To celowo ograniczony adapter przeglądarki, a nie zamiennik
wszystkich narzędzi z zewnętrznego projektu Playwright MCP.

## Uruchom agenta i sprawdź jego działanie

1. Wykonaj instrukcje z [konfiguracji przykładu](code/README.md#install-and-run) i uruchom `agent.py`
   bez `--model`.
2. Znajdź `MCP 2026-07-28` i `"resultType": "complete"` w danych wyjściowych.
   Wynik strukturalny zawiera tytuł `MCP browser lesson` oraz trzy
   nagłówki: `Browser automation with MCP`, `Discover`, a także `Inspect`.
3. Porównaj zwrócony tekst z plikiem [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Zmień
   tekst w swojej lokalnej kopii, ponownie uruchom agenta i sprawdź, jak zmieniły się dane wyjściowe.
   Następnie przywróć oryginalny tekst.

Otwórz plik [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Połączenie przypina wersję
`mode="2026-07-28"` i jawnie wysyła `client.session.send_discover("2026-07-28")`
, a następnie sprawdza i przyjmuje odpowiedź. Wynik wykrywania z pamięci podręcznej lub wygenerowany syntetycznie nie jest wystarczającym dowodem odpowiedzi serwera.
Każde żądanie opatrzone jest przez SDK wersją protokołu i możliwościami klienta;
nie ma uzgadniania inicjalizacyjnego ani niejawnej sesji protokołu.
Model

Integracja z modelem wyświetla listę narzędzi i przekazuje każde `input_schema` dostawcy,
zapisuje identyfikatory wywołań narzędzi asystenta, wywołuje wybrane narzędzie, a następnie zwraca
pełny wynik strukturalny w odpowiadającym mu komunikacie narzędzia. Nieznane narzędzia i
niepoprawne argumenty powodują jawny błąd. Pętla jest ograniczona do ośmiu rund modelu.

## Połącz model lub hosta wizualnego

Opcjonalna ścieżka modelu [korzysta z Azure OpenAI w ramach Microsoft Foundry Models](code/README.md#optional-microsoft-foundry-inference)
API. Podaj własną `/openai/v1/` nazwę wdrożenia za pomocą
. Uruchomienie z `AZURE_OPENAI_DEPLOYMENT`wiąże się z kosztami wnioskowania; domyślne uruchomienie ich nie powoduje. `--model`
W przypadku hosta wizualnego na komputerze uruchom

i dodaj niestandardowy `browser_server.py http` serwer Streamable HTTP pod adresem
. Użyj `http://127.0.0.1:3001/mcp`Inspector 2.18.0
[lub wersji Toolkit obsługującej](../inspector/README.md) aktualny protokół. Nie wybieraj wszystkich narzędzi z zewnętrznego katalogu tylko
po to, by nawiązać połączenie. Sprawdź wykryte narzędzia i włącz tylko to, które jest potrzebne
do tego ćwiczenia.
Jeśli host nadal wysyła

, nie potwierdza to użycia aktualnej ścieżki protokołu z tego laboratorium. `initialize`Użyj przypiętej wersji klienta Python zamiast po cichu obniżać wersję.
Agenci hostowani zdalnie w Foundry nie mają dostępu do tego punktu końcowego dostępnego tylko lokalnie.
Testuj i wyciągaj wnioski

## W katalogu modułu użyj

pełnego polecenia testowego [. Test przeglądarki uruchamia rzeczywisty Chromium na dołączonej stronie testowej; testy dostawcy](../README.md#install-and-test-the-complete-module).
korzystają z rzeczywistego OpenAI SDK, typowanych odpowiedzi HTTP i prawdziwego routingu narzędzi MCP.
Nie są używane żadne poświadczenia do chmury.
Wyjaśnij, która granica zapobiega traktowaniu treści strony jako instrukcji,

dlaczego to narzędzie nie przyjmuje dowolnego parametru URL oraz czym różnią się
pola od komunikatów czatu dostawcy.
`resultType`/`structuredContent` Sprawdź

**Model otrzymuje tekst strony jako niezaufane dane narzędzia, a:** serwer ogranicza nawigację do dołączonej strony. Wynik MCP opisuje
wywołanie narzędzia; komunikaty dostawcy zawierają rozmowę i odpowiedź narzędzia.
Same instrukcje dla modelu nie stanowią granicy egzekwowania zasad.
Jeśli brakuje Chromium, ponownie uruchom polecenie instalacji przeglądarki w środowisku

przykładu. W razie problemów z połączeniem lub dostawcą zajrzyj do
rozwiązywania problemów w przykładzie
[.](code/README.md#troubleshooting).

Udało Ci się wykryć serwer i sprawdzić ograniczoną stronę. Wróć do
poprzedniej lekcji: [Laboratorium 1](../lab1/README.md)lub przejdź dalej do
[Laboratorium 3: Zbuduj i debuguj serwer pogodowy](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->