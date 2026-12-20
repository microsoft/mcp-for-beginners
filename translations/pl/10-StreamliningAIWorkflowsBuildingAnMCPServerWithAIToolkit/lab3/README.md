# Laboratorium 3: Tworzenie i debugowanie serwera pogodowego

Opublikuj typowane narzędzie, zasób i prompt pogodowy za pomocą MCP SDK **2.3.0**,
a następnie sprawdź ich działanie przez stdio i Streamable HTTP.
Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Poziom:** Średnio zaawansowany. **Czas:** 45–90 minut, bez uwzględnienia konfiguracji i pobierania
oraz aprowizacji chmury.

## Cele nauki

- Deklarowanie ograniczeń wejściowych i ustrukturyzowanych wyników narzędzi.
- Rozróżnianie błędów wykonania narzędzi od błędów protokołu JSON-RPC.
- Udostępnianie zasobu i promptu obok narzędzia.
- Debugowanie serwera korzystającego z bieżącego protokołu bez starszego uzgadniania połączenia.
- Łączenie się ze zgodnym hostem desktopowym bez zakładania, że wygenerowane pliki Toolkit już istnieją.

## Wymagania wstępne

Ukończ [Laboratorium 2](../lab2/README.md). Użyj CPython **3.13.17**, opcjonalnie
debugpy **1.8.22**, i opcjonalnego Inspector **2.18.0** z Node.js **26.14.0 LTS**.
Wszystkie polecenia instalacji i/uruchamiania znajdują się w pliku [README przykładu pogodowego](code/weather_mcp/README.md).

## Przyjrzyj się serwerowi

Narzędzie MCP **narzędzie** wykonuje operację, zasób **zasób** dostarcza dane identyfikowane przez
URI, a **prompt** jest wielokrotnie używanym szablonem wiadomości. Schemat opisuje
pola i ograniczenia, które klient może sprawdzić przed wywołaniem narzędzia.

Otwórz [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` jest wysokopoziomową klasą serwera w SDK 2.x; zastępuje nazwę
`FastMCP` z wersji 1.x. Funkcja `get_weather` przyjmuje niepustą lokalizację o ograniczonej długości i zwraca
model Pydantic. SDK generuje zarówno schematy wejściowe `Weather` model. SDK generuje zarówno schematy wejściowe
jak i wyjściowe oraz tworzy `structuredContent`.

Narzędzie zwraca deterministyczne dane demonstracyjne, a nie losową prognozę.
Jego `source` pole wskazuje, że wynik nie przedstawia aktualnej pogody. Pusta lub zawierająca wyłącznie białe znaki
lokalizacja powoduje błąd; błąd nie jest zwracany jako pomyślny wynik w postaci ciągu znaków.

Ten `weather://guide` zasób opisuje to ograniczenie. Prompt prosi model o jego ujawnienie. Wyświetl i wywołaj wszystkie trzy typy możliwości `weather_report`
za pomocą Inspector; nie myl szablonu promptu z instrukcją automatycznego uruchomienia
narzędzia automatycznie.
narzędzia automatycznie.

## Uruchamianie i łączenie

Postępuj zgodnie z [konfiguracją przykładu](code/weather_mcp/README.md#install-and-run).
Punkt wejścia obsługuje `stdio`, `http`, a `streamable-http` alias.
HTTP nasłuchuje pod adresem `http://127.0.0.1:3001/mcp`, z jawnym sprawdzaniem nagłówka Host/i Origin,
odpowiedziami JSON i żądaniami bezstanowymi.

W programie Toolkit Agent Builder obsługującym bieżący protokół dodaj ten punkt końcowy jako niestandardowy serwer
MCP przez Streamable HTTP i wybierz dostępne wdrożenie modelu. Zapytaj:
`What does the Seattle weather fixture say, and is it a live forecast?`
Sprawdź, czy odpowiedź ujawnia, że dane są syntetyczne.

Jeśli nie masz zatwierdzonego wdrożenia, pomiń Agent Builder i użyj
Inspector lub poniższych testów automatycznych. Przykład nie zawiera
automatycznego profilu uruchamiania Agent Builder.

## Debugowanie i weryfikacja

Użyj [konfiguracji źródła Inspector i poleceń CLI](../inspector/README.md).
Odkryj serwer, wyświetl narzędzia/i zasoby/oraz prompty, wywołaj `get_weather`, odczytaj
`weather://guide`, a także pobierz `weather_report` z argumentem lokalizacji.
Sprawdź ustrukturyzowaną zawartość narzędzia i dostępne wskazówki dotyczące pamięci podręcznej. CLI Inspector może
pominąć otoczkę przesyłanego komunikatu `resultType: "complete"`.
W przypadku Seattle oczekuj `temperature_c` 21, `condition` `Sunny`, a także `source`
wskazującego, że wynik jest danymi demonstracyjnymi. Te same wartości nie stanowią
prognozy dla żadnego miasta.

Instrukcje [dotyczące debugowania przykładu](code/weather_mcp/README.md#debug-and-test)
uruchamiają debugpy wyłącznie na interfejsie loopback. Ustaw punkt przerwania w `get_weather`, dołącz
VS Code i wywołaj go z klienta. Samo uruchomienie procesu debuggera nie jest
dowodem na to, że połączył się z nim host graficzny.

W środowisku walidacyjnym w katalogu głównym modułu uruchom:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Są to rzeczywiste trasy SDK, a nie wywołania samej funkcji Pythona. Testy obejmują
bieżące metadane i nagłówki routingu, zasoby/prompty, nieprawidłowe dane wejściowe,
błąd braku zasobu `-32602`oraz niezależne żądania HTTP bez
inicjalizacji ani identyfikatora sesji.

## Sprawdź i rozwiąż problemy

Po co udostępniać zarówno narzędzie, jak i zasób? Narzędzie zwraca ustrukturyzowaną
obserwację dla lokalizacji; zasób wyjaśnia, jak ją interpretować. Z kolei
prompt jest szablonem i sam nie wywołuje narzędzia. Pusta lokalizacja to
błąd, a nie prognoza.

Jeśli port HTTP jest zajęty lub Inspector nie może nawiązać połączenia, zatrzymaj inny proces nasłuchujący
i sprawdź adres URL oraz transport w
[sekcji rozwiązywania problemów z przykładem](code/weather_mcp/README.md#troubleshooting).

Poznałeś wszystkie trzy typy możliwości i ich ograniczenia. Wróć do
[poprzedniej lekcji: Laboratorium 2](../lab2/README.md), lub przejdź dalej do
[Laboratorium 4: Automatyzacja przepływu pracy programistycznej](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->