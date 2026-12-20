# Testowanie i debugowanie

Ta lekcja jest zgodna z [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Średnio zaawansowany. **Szacowany czas:** 45–90 minut, bez konfiguracji.
**Wymagania wstępne:** [Inspector](../13-mcp-inspector/README.md) i etapem
bezpieczeństwa opisanym w [ścieżce nauki](../README.md#your-learning-path).

**Ścieżka:**
[Poprzednia: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Następna: Wdrażanie](../09-deployment/README.md).

Zanim zaczniesz testować swój serwer MCP, warto poznać dostępne narzędzia i sprawdzone metody debugowania. Skuteczne testowanie pozwala upewnić się, że serwer działa zgodnie z oczekiwaniami, oraz szybko identyfikować i rozwiązywać problemy. W poniższej sekcji przedstawiono zalecane sposoby weryfikowania implementacji MCP.

## Omówienie

Ta lekcja omawia wybór odpowiedniego podejścia do testowania i najskuteczniejszego narzędzia testowego.

Przypięta [bramka zgodności projektu upstream](../../.github/conformance/README.md) obejmuje teraz
obie role: 37 wymaganych scenariuszy serwera i 32 wymagane scenariusze klienta Python SDK
z kontrolami negatywnymi i zachowanymi dowodami z komunikacji przewodowej. Test
serwera uwzględniający bazę znanych błędów nadal zgłasza te błędy; nie jest to czysty
wynik zgodności. Bramka klienta nie ma bazy błędów, a opisany w dokumentacji
wyjątek dotyczący starszego mocka nie stanowi dowodu komunikacji przewodowej z lipca.

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Opisać różne podejścia do testowania.
- Skutecznie testować kod za pomocą różnych narzędzi.


## Testowanie serwerów MCP

MCP udostępnia narzędzia ułatwiające testowanie i debugowanie serwerów:

- **MCP Inspector**: Narzędzie wiersza poleceń, które może działać zarówno jako narzędzie CLI, jak i narzędzie graficzne.
- **Testowanie ręczne**: Do wysyłania żądań internetowych możesz użyć narzędzia takiego jak curl, ale sprawdzi się każde narzędzie obsługujące HTTP.
- **Testy jednostkowe**: Możesz użyć preferowanego frameworka testowego do testowania funkcji zarówno serwera, jak i klienta.

### Korzystanie z MCP Inspector

Inspector jest oparty na Node.js. Polecenie `npx` może pobrać pakiet
jeśli nie jest on jeszcze dostępny lokalnie; npm może buforować pobrany pakiet.

Narzędzie [MCP Inspector](https://github.com/modelcontextprotocol/inspector) pomaga:

- **Odkrywać możliwości serwera**: Automatycznie wykrywać dostępne zasoby, narzędzia i monity
- **Testować wykonywanie narzędzi**: Wypróbowywać różne parametry i obserwować odpowiedzi w czasie rzeczywistym
- **Wyświetlać metadane serwera**: Sprawdzać informacje o serwerze, schematy i konfiguracje

Utwórz [serwer TypeScript z pierwszej lekcji](../01-first-server/solution/typescript/README.md)
i uruchom następujące polecenie w jego katalogu:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Polecenie uruchamia Inspector i wybrany serwer lokalny. Otwórz
wyświetlony link do interfejsu internetowego, wybierz nowoczesną epokę protokołu i
połącz się, aby sprawdzić narzędzia, zasoby i monity serwera.

Poniższy obraz przedstawia Inspector 0.10.2 przed połączeniem z serwerem lokalnym;
obecny interfejs może wyglądać inaczej.

![Starszy Inspector z odłączonym serwerem Node korzystającym ze standardowego wejścia/wyjścia.](../../../../translated_images/pl/connect.141db0b2bd05f096.webp)

Możesz też uruchomić to narzędzie w trybie CLI. W takim przypadku dodaj `--cli` atrybut. Oto przykład uruchomienia narzędzia w trybie „CLI”, które wyświetla listę wszystkich narzędzi serwera:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Jeśli rejestr npm nie może znaleźć Inspector 2.18.0, skorzystaj z
[instrukcji budowania ze źródeł](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
jako alternatywy działającej wyłącznie w CLI.

### Testowanie ręczne

Oprócz testowania możliwości serwera za pomocą Inspector możesz zastosować podobne podejście i uruchomić klienta obsługującego HTTP, na przykład curl.

Nowoczesne żądania HTTP są niezależne. Nie ma uzgadniania inicjalizacyjnego ani
identyfikatora sesji protokołu. Uruchom [podstawowy uwierzytelniony serwer TypeScript](../11-simple-auth/code/basic/typescript/README.md)
na `http://127.0.0.1:8000/mcp`, ustawiając `MCP_TOKEN` na lokalnie wygenerowany
sekret w obu powłokach. Poniższy przykład Bash korzysta z curl; w PowerShell
użyj `curl.exe` i odpowiedniej składni zmiennych środowiskowych.

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

Pomyślne wyniki komunikacji przewodowej zawierają `resultType: "complete"`. Odkrywanie i listy
zawierają również metadane pamięci podręcznej, takie jak `ttlMs` i `cacheScope`. Wygodne metody Inspector i SDK
mogą normalizować te pola i je usuwać: podczas weryfikowania kontraktu komunikacji przewodowej
sprawdzaj surowe odpowiedzi. Nieobsługiwane wersje zwracają błąd
`-32022`. Brak poświadczeń powoduje zwrócenie HTTP 401; odrzucone nagłówki Host i Origin
powodują zwrócenie 403. Przykład nie udostępnia samodzielnego strumienia GET.

Użyj [automatycznego zestawu testów protokołu JS/TS](../tests/javascript/README.md) do
powtarzalnego sprawdzania tych kontraktów bez poświadczeń chmurowych.

### Testy jednostkowe

Utwórz testy jednostkowe dla narzędzi i zasobów, aby upewnić się, że działają zgodnie z oczekiwaniami. Oto przykładowy kod testowy.
Zainstaluj [wspólne wymagania testowe dla Pythona](../tests/python/README.md),
zapisz ten przykład jako `test_example.py`, a następnie uruchom go w tym samym środowisku:

```sh
python -m pytest -q test_example.py
```

Pomyślne uruchomienie zgłasza jeden test.

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

Powyższy kod wykonuje następujące czynności:

- Korzysta z frameworka pytest, który pozwala tworzyć testy jako funkcje i używać instrukcji assert.
- Tworzy serwer MCP z `add` narzędziem.
- Używa instrukcji `assert` do sprawdzania, czy spełnione są określone warunki.

Więcej przykładów znajdziesz w [testach metod listowania w Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Korzystając z powyższego pliku, możesz przetestować własny serwer, aby upewnić się, że jego możliwości są tworzone zgodnie z oczekiwaniami.

Wszystkie główne SDK mają podobne sekcje poświęcone testowaniu, więc możesz dostosować podejście do wybranego środowiska uruchomieniowego.

### Trzy narzędzia, trzy pytania

Pozytywny wynik jednego narzędzia nie odpowiada na pytanie zadawane przez inne narzędzie:

| Dowód | Na jakie pytanie odpowiada | Czego nie dowodzi |
| --- | --- | --- |
| Pomyślne wywołanie w Inspector 2.18.0 | Czy ten klient może połączyć się z tym serwerem i jednorazowo uzyskać wynik? | Która wersja protokołu została użyta ani jak serwer obsługuje nieprawidłowe dane wejściowe |
| Przywrócenie pakietów | Czy przypięta wersja SDK została zainstalowana? | Że kod korzysta z nowoczesnego API lub negocjuje `2026-07-28` |
| Zaliczony scenariusz testu zgodności upstream | Czy serwer spełnia jedno wskazane wymaganie specyfikacji? | Że narzędzia działają poprawnie ani że zaliczone zostaną nieuruchomione scenariusze |

To repozytorium uruchamia w CI przypiętą bramkę testów zgodności upstream. Przewodnik po
[bramce testów zgodności](../../.github/conformance/README.md) podaje dokładną
wersję pakietu, commit i scenariusze oraz zawiera celowo wadliwy
serwer, który ma spowodować niepowodzenie zadania. Wykorzystaj to jako wzór dla własnego CI: przypnij
zestaw testów, zapisuj uruchomione scenariusze i zachowaj jeden negatywny przypadek testowy.

## Sprawdź swoją wiedzę

Po co testować nieprawidłowy argument narzędzia? Pozwala to sprawdzić, czy nieprawidłowe dane wejściowe powodują błąd,
zamiast być uznawane za pomyślny wynik.

## Podsumowanie

Używaj Inspector do interaktywnego eksplorowania, surowego HTTP do sprawdzania szczegółów komunikacji przewodowej, a
testów automatycznych do powtarzalnych kontroli.

## Przykłady 

- [Kalkulator w Javie](../samples/java/calculator/README.md)
- [Kalkulator w .NET](../samples/csharp/README.md)
- [Kalkulator w JavaScript](../samples/javascript/README.md)
- [Kalkulator w TypeScript](../samples/typescript/README.md)
- [Kalkulator w Pythonie](../samples/python/README.md)

## Dodatkowe materiały

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Co dalej

- Dalej: [Wdrażanie](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->