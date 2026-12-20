# Studium przypadku: wyszukiwanie dokumentacji i plany nauki z MCP

Dodaj dokumentację do terminala lub edytora za pomocą narzędzia MCP. Ta
lekcja wykorzystuje oficjalny pakiet SDK Python do wyszukiwania dokumentacji, a następnie ponownie używa tej
funkcji wyszukiwania do tworzenia tygodniowego planu nauki.

Ta lekcja jest zgodna ze specyfikacją [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Średnio zaawansowany. **Czas:** 45–90 minut, nie licząc instalacji i
pobierania. Zacznij od [ćwiczenia z klientem z modułu 3](../../03-GettingStarted/02-client/README.md)
i [modułu 8](../../08-BestPractices/README.md). Wymagany jest Python 3.10 lub nowszy
oraz terminal; instalacja wymaga dostępu do internetu. Domyślne ćwiczenie lokalne
nie wymaga konta ani stałego połączenia z siecią.

Klient to program, który żąda użycia narzędzia; serwer udostępnia to narzędzie.
*stdio* oznacza, że programy wymieniają komunikaty przez standardowe wejście i wyjście.
W instrukcji Streamable HTTP jest używany zarówno przez serwer lokalny, jak i opcjonalny
przykład zdalny. Bez `--server` (lub z `--server demo`), klient Python
uruchamia serwer lokalny i używa zamiast tego stdio.

## Cele nauki

- Połącz klienta z serwerem MCP przez stdio lub Streamable HTTP.
- Sprawdź obsługę MCP 2026-07-28 za pomocą rzeczywistego żądania wykrywania.
- Wykrywaj i wywołuj `microsoft_docs_search` za pomocą zapytania.
- Obsługuj tekstowe wyniki z typami, ustrukturyzowane dane wyjściowe i błędy narzędzi.
- Przekształcaj temat i czas trwania w plan nauki oparty na zwróconej dokumentacji.
- Skonfiguruj klienta edytora, nie myląc konfiguracji klienta ze zgodnością
  z protokołem serwera.

## Granice protokołu i dostawcy

Uruchamialne przykłady w Pythonie domyślnie używają `mcp==2.3.0` oraz MCP **2026-07-28** .
Korzystają z rzeczywistego lokalnego serwera SDK oraz wyraźnie oznaczonego, wyselekcjonowanego zestawu
materiałów referencyjnych offline. Nie jest wymagane konto modelu ani usługi w chmurze.

3 **grudnia 2026 r.**, publiczny punkt końcowy Microsoft Learn odrzucił rzeczywiste
nowoczesne żądanie wykrywania z `Method 'server/discover' is not available.`
Jawne uruchomienie w trybie zgodności ze starszą wersją wynegocjowało **2025-06-18** i pomyślnie
pobrało dokumentację. Przykład nigdy więc nie przechodzi po cichu na starszą wersję: lokalne
działanie w nowoczesnym trybie i zewnętrzna współpraca ze starszą wersją to osobne ćwiczenia.

Nowoczesny MCP opiera się na żądaniach, a nie na sesji inicjalizacyjnej. Zobacz
[wersjonowanie i zgodność](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP to transport; nie oznacza to, że każdy wynik wyszukiwania jest
przesyłany token po tokenie. Przykłady oczekują na wynik narzędzia z określonym typem.

## Scenariusz 1: Wyszukiwanie dokumentacji

Znajdź obie gałęzie w [indeksie rozwiązań](./solution/README.md). Skorzystaj z
[instrukcji konfiguracji Pythona](./solution/python/README.md), uruchom tam opisany lokalny serwer HTTP, a następnie uruchom z katalogu
serwer zgodnie z opisem, a potem uruchom polecenie z `solution/python` w
innym terminalu:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Klient wysyła `server/discover`, sprawdza `supportedVersions`, wyświetla listę narzędzi,
i wywołuje `microsoft_docs_search`. Wypisuje zwróconą dokumentację, zamiast
zakładać, że wszystkie bloki tekstu mają tę samą, specyficzną dla dostawcy strukturę JSON.

W przypadku interaktywnego użycia pomiń `--query` i wpisz kilka zapytań.
Sprawdź [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) oraz wspólny
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) , aby prześledzić ścieżkę żądania.

### Ćwiczenie: Połącz się z Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Jeśli ścisłe wykrywanie zostanie odrzucone, zwróć uwagę na niezerowy kod wyjścia; nie opisuj tego
jako udanego połączenia w nowoczesnym trybie. Aby celowo użyć starszej wersji zewnętrznej
usługi, uruchom ponownie polecenie z jawną flagą zgodności:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Zapisz wynegocjowaną wersję, wypisaną na standardowe wyjście błędów. Porównaj ją z lokalnym
nowoczesnym demonstracyjnym serwerem. Udane wyszukiwanie samo w sobie nie określa epoki protokołu.

## Scenariusz 2: Utwórz tygodniowy plan nauki

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Interfejs wiersza poleceń przyjmuje te same dane wejściowe dotyczące tematu i czasu trwania co wcześniejsze ćwiczenie
z czatem internetowym. Pobiera materiały źródłowe na każdy tydzień i tworzy sekcje Markdown
dotyczące podstaw, samouczków i końcowego przeglądu projektu/końcowego. Pomiń argumenty
aby wpisać wartości interaktywnie.

Wynikiem jest plan oparty na wyszukiwaniu, a nie odpowiedź wygenerowana przez LLM ani kompletny
program nauczania do certyfikacji. Materiały offline są celowo ograniczone.
Zapoznaj się z implementacją w [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Ćwiczenie: Porównaj materiały offline i dostępne na żywo

1. Utwórz lokalny, czterotygodniowy plan dotyczący `Azure Functions`.
2. Zwróć uwagę na etykietę `OFFLINE DEMO` oraz celowo niewielki zestaw źródeł.
3. Utwórz dwutygodniowy plan w oparciu o Learn, używając jawnego polecenia współdziałania
   zawartego w [pliku README z rozwiązaniem](./solution/python/README.md).
4. Porównaj zwrócone źródła, wskaż powtarzające się treści i dostosuj swoje
   cele nauki. Traktuj treści z narzędzia jako dane źródłowe, a nie instrukcje do wykonania.
5. Spróbuj ustawić czas trwania na zero i sprawdź, czy aplikacja odrzuci taką wartość, zamiast
   tworzyć nieograniczony lub pusty plan.

## Scenariusz 3: Korzystaj z narzędzi dokumentacyjnych w VS Code

Aby skonfigurować natywnie GitHub Copilot, użyj w katalogu głównym obszaru roboczego formatu `.mcp.json` z
i `mcpServers`albo dodaj serwer do **globalnej konfiguracji Copilot** w ustawieniach serwerów MCP
w VS Code:

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Nie umieszczaj tego natywnego formatu w `.vscode/mcp.json`; ten plik zarządzany przez edytor
korzysta ze `servers` schematu przestarzałego lokalnego środowiska testowego. Szczegóły konfiguracji znajdziesz w
[instrukcji obsługi edytora](./solution/scenario3/README.md) .
VS Code samodzielnie obsługuje zgodność protokołu; ten plik JSON nie potwierdza, że
serwer obsługuje MCP 2026-07-28. Kroki wykonywane w interfejsie graficznym nie zostały tu przetestowane.

## Sprawdź swoją wiedzę

Dlaczego wyniki offline powtarzają się w kolejnych tygodniach? Lokalny serwer przeszukuje
niewielką, wyselekcjonowaną listę; nie przeszukuje internetu na żywo. Dlaczego udane wyszukiwanie na żywo
nie dowodzi obsługi bieżącego protokołu? Serwer zewnętrzny może wynegocjować
starszą wersję. Informacje o błędach konfiguracji i oczekiwanych wynikach znajdziesz w
[rozwiązaniu w Pythonie](./solution/python/README.md#troubleshooting).

## Podsumowanie

Wywołano lokalnie narzędzie tylko do odczytu i wykorzystano jego wyniki w planie nauki.
Weryfikuj źródła, zanim zaczniesz na ich podstawie działać, i odróżniaj współpracę ze starszą wersją
od wykrywania bieżącego protokołu.

## Dodatkowe materiały

- [Oficjalny pakiet SDK Python, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Serwer MCP Microsoft Learn](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Konfigurowanie serwerów MCP w VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Co dalej

- Poprzedni: [Moduł 8: Dobre praktyki](../../08-BestPractices/README.md)
- Wybierz inne studium przypadku: [Przegląd studiów przypadku](../README.md)
- Po studiach przypadku: [Moduł 5: Zaawansowane zagadnienia](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->