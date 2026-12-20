# Serwer MCP z transportem stdio

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Początkujący. **Szacowany czas:** 45–90 minut, bez konfiguracji.
**Wymagania wstępne:** [Twój pierwszy serwer](../01-first-server/README.md).

**Ścieżka nauki:** [Poprzednia: VS Code](../04-vscode/README.md) |
[Następna: Streamable HTTP](../06-http-streaming/README.md).

Używaj **stdio** wtedy, gdy klient uruchamia lokalny proces serwera. Używaj
**Streamable HTTP** w przypadku serwera hostowanego osobno, z uwierzytelnianiem
i zabezpieczeniami HTTP. Żaden z tych transportów nie jest zawsze bezpieczniejszy
ani szybszy; wybierz go odpowiednio do granic wdrożenia.

Transport stdio przesyła komunikaty MCP przez standardowe wejście i wyjście
procesu potomnego. Przestarzały transport HTTP+SSE jest wycofywany; nie oznacza to jednak
wycofania odpowiedzi SSE w ramach aktualnego Streamable HTTP.

## Omówienie

Ta lekcja wyjaśnia, jak tworzyć i używać serwerów MCP z transportem stdio.

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Tworzyć serwer MCP z transportem stdio.
- Debugować serwer MCP za pomocą Inspector.
- Używać serwera MCP w Visual Studio Code.
- Wybierać stdio dla lokalnego procesu zarządzanego przez klienta, a HTTP dla serwera hostowanego.


## Transport stdio — jak działa

Transport stdio jest jednym z dwóch standardowych transportów w specyfikacji MCP
`2026-07-28`. Oto jak działa:

- **Prosta komunikacja**: Serwer odczytuje komunikaty JSON-RPC ze standardowego wejścia (`stdin`) i wysyła komunikaty na standardowe wyjście (`stdout`).
- **Model oparty na procesach**: Klient uruchamia serwer MCP jako podproces.
- **Format komunikatów**: Komunikaty to pojedyncze żądania, powiadomienia lub odpowiedzi JSON-RPC, rozdzielane znakami nowej linii.
- **Rejestrowanie**: Serwer MOŻE zapisywać ciągi UTF-8 na standardowym strumieniu błędów (`stderr`) w celach rejestrowania.

### Kluczowe wymagania:
- Komunikaty MUSZĄ być rozdzielone znakami nowej linii i NIE MOGĄ zawierać osadzonych znaków nowej linii
- Serwer NIE MOŻE zapisywać do `stdout` niczego, co nie jest prawidłowym komunikatem MCP
- Klient NIE MOŻE zapisywać do `stdin` serwera niczego, co nie jest prawidłowym komunikatem MCP

### TypeScript

Przykład [w TypeScript](#typescript-stdio-server-example) wykorzystuje nowoczesny
punkt wejścia obsługujący żądania zamiast połączenia uzgadniającego ze starszej wersji.

### Python

Laboratorium [w Pythonie](#step-1-create-a-basic-stdio-server) tworzy `MCPServer`
(o nazwie `FastMCP` w SDK 1.x), rejestruje narzędzia za pomocą dekoratorów i uruchamia transport
stdio za pomocą `server.run(transport="stdio")`.

### .NET

Ten fragment konfiguruje transport; kompletny przykład poniżej również
definiuje klasę `Tools` .

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

// The console logger writes to stdout by default; stdout carries the JSON-RPC
// messages, so send all log output to stderr instead
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

var app = builder.Build();
await app.RunAsync();
```

W przeciwieństwie do serwerów korzystających z przestarzałego transportu HTTP+SSE, serwery stdio:

- Nie wymagają konfiguracji serwera WWW ani punktów końcowych HTTP
- Są uruchamiane przez klienta jako podprocesy
- Komunikują się za pośrednictwem strumieni stdin/i stdout
- Są prostsze we wdrażaniu i debugowaniu

## Ćwiczenie: tworzenie serwera stdio

Aby utworzyć nasz serwer, musimy pamiętać o dwóch kwestiach:

- Klient uruchamia serwer jako podproces i komunikuje się z nim przez stdin/i stdout, więc nie są potrzebne serwer WWW ani punkty końcowe HTTP.
- stdout jest zarezerwowany dla komunikatów JSON-RPC, dlatego wszystkie logi muszą trafiać do stderr.

## Laboratorium: tworzenie prostego serwera MCP stdio

W tym laboratorium utworzysz lokalny serwer stdio z narzędziami, które może wywoływać klient MCP.

### Wymagania wstępne

- Python 3.10 lub nowszy
- SDK MCP dla Pythona: `pip install "mcp[cli]>=2.3.0,<3"`
- Podstawowa znajomość programowania asynchronicznego

## Najważniejsze różnice w porównaniu z przestarzałym podejściem SSE

Przestarzałe podejście oznacza tutaj starszy transport HTTP+SSE, a nie
format odpowiedzi SSE używany przez Streamable HTTP.

**Transport stdio (Aktualny standard):**

- Prosty model podprocesów — klient uruchamia serwer jako proces potomny
- Komunikacja przez stdin/i stdout z użyciem komunikatów JSON-RPC
- Nie wymaga konfiguracji serwera HTTP
- Lokalny proces serwera nie nasłuchuje połączeń sieciowych
- Łatwiejsze debugowanie i programowanie

**Transport HTTP+SSE** (przestarzały od wersji
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Wymaga serwera HTTP z punktami końcowymi SSE
- Bardziej złożona konfiguracja z infrastrukturą serwera WWW
- Dodatkowe kwestie bezpieczeństwa dotyczące punktów końcowych HTTP
- Zastąpiony obecnie przez Streamable HTTP w zastosowaniach internetowych

### Tworzenie serwera z transportem stdio

Aby utworzyć serwer stdio, musimy:

1. **Zaimportować wymagane biblioteki** — Potrzebujemy komponentów serwera MCP i transportu stdio
2. **Utworzyć instancję serwera** — Zdefiniować serwer wraz z jego możliwościami
3. **Zdefiniować narzędzia** — Dodać funkcje, które chcemy udostępnić
4. **Skonfigurować transport** — Skonfigurować komunikację stdio
5. **Uruchomić serwer** — Uruchomić serwer i obsługiwać komunikaty

Zbudujmy go krok po kroku:

### Krok 1: Utworzenie podstawowego serwera stdio

```python
import logging

from mcp.server import MCPServer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the server
server = MCPServer("example-stdio-server")

@server.tool()
def get_greeting(name: str) -> str:
    """Generate a personalized greeting"""
    return f"Hello, {name}! Welcome to MCP stdio server."

if __name__ == "__main__":
    # Run the server over the stdio transport
    server.run(transport="stdio")
```

### Krok 2: Dodawanie kolejnych narzędzi

Dodaj te funkcje do `server.py` przed blokiem `if __name__ == "__main__"`
. W przeciwnym razie serwer uruchomi się, zanim zostaną zarejestrowane.

```python
@server.tool()
def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers"""
    return a + b

@server.tool()
def calculate_product(a: int, b: int) -> int:
    """Calculate the product of two numbers"""
    return a * b

@server.tool()
def get_server_info() -> dict:
    """Get information about this MCP server"""
    return {
        "server_name": "example-stdio-server",
        "version": "1.0.0",
        "transport": "stdio",
        "capabilities": ["tools"]
    }
```

### Krok 3: Uruchamianie serwera

Zapisz kod jako `server.py` i uruchom go z wiersza poleceń:

```bash
python server.py
```

Serwer uruchomi się i będzie oczekiwał danych wejściowych ze stdin. Komunikuje się za pomocą komunikatów JSON-RPC przesyłanych przez transport stdio.

### Krok 4: Testowanie za pomocą Inspector

Możesz przetestować serwer za pomocą MCP Inspector:

1. Uruchom Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Wybierz **nowoczesną** epokę protokołu i połącz się z serwerem
3. Przetestuj utworzone narzędzia

## Debugowanie serwera stdio

### Korzystanie z MCP Inspector

MCP Inspector to przydatne narzędzie do debugowania i testowania serwerów MCP. Oto jak użyć go z serwerem stdio:

1. **Uruchom Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Wybierz nowoczesny tryb protokołu i połącz się**, a następnie przetestuj serwer:
   - Sprawdź możliwości serwera
   - Przetestuj narzędzia z różnymi parametrami
   - Monitoruj komunikaty JSON-RPC
   - Debuguj problemy z połączeniem

Jeśli rejestr npm nie udostępnia Inspector 2.18.0, zobacz
[alternatywę: kompilacja ze źródeł CLI](../13-mcp-inspector/README.md#installation).

### Korzystanie z VS Code

Inspector uruchamia własny proces serwera. Osobne uruchomienie debugowania w VS Code
uruchamia inny proces, więc jego punkty przerwania nie będą obserwować serwera
Inspector. Korzystaj z logów stderr albo podłącz debugger do procesu uruchomionego przez
klienta.

### Typowe wskazówki dotyczące debugowania

- Używaj `stderr` do rejestrowania — nigdy nie zapisuj do `stdout` , ponieważ ten strumień jest zarezerwowany dla komunikatów MCP
- Upewnij się, że wszystkie komunikaty JSON-RPC są rozdzielone znakami nowej linii
- Najpierw przetestuj proste narzędzia, a dopiero potem dodawaj bardziej złożone funkcje
- Użyj Inspector, aby sprawdzić formaty komunikatów

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Łączenie serwera stdio z Claude Desktop

Po utworzeniu serwera MCP stdio możesz połączyć go z Claude Desktop
jako osobnym hostem, jeśli jego klient MCP obsługuje wersję protokołu serwera.
W przypadku VS Code z Copilot postępuj zgodnie z instrukcjami z lekcji
[VS Code](../04-vscode/README.md) zamiast tego.

### Konfiguracja

1. **Dodaj wpis serwera MCP** do pliku `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) lub `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Utwórz plik, jeśli nie istnieje, i zachowaj istniejące wpisy.
   Zastąp przykładową ścieżkę bezwzględną ścieżką do serwera:

   ```json
   {
     "mcpServers": {
       "example-stdio-server": {
         "command": "python",
         "args": ["path/to/your/server.py"]
       }
     }
   }
   ```

   Ustaw `command` na plik wykonywalny Pythona w środowisku, w którym
   zainstalowano zależności serwera. W ścieżkach Windows poprzedź ukośniki odwrotne znakami ucieczki
   tak jak w `\\` JSON.

2. **Uruchom ponownie Claude**: Zamknij i ponownie otwórz Claude, aby wczytać nową konfigurację serwera.

3. **Przetestuj połączenie**: Rozpocznij rozmowę z Claude i spróbuj użyć narzędzi serwera:
   - „Czy możesz mnie przywitać za pomocą narzędzia powitania?”
   - „Oblicz sumę 15 i 27”
   - „Jakie są informacje o serwerze?”

### Przykład serwera stdio w TypeScript

Dodane do repozytorium rozwiązanie [w TypeScript](solution/typescript/README.md) implementuje te cztery narzędzia. Jego kompletny punkt wejścia wygląda tak:

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### Przykład serwera stdio w .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);

builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

var app = builder.Build();
await app.RunAsync();

[McpServerToolType]
public class Tools
{
    [McpServerTool, Description("Get a personalized greeting")]
    public string GetGreeting(string name)
    {
        return $"Hello, {name}! Welcome to MCP stdio server.";
    }

    [McpServerTool, Description("Calculate the sum of two numbers")]
    public int CalculateSum(int a, int b)
    {
        return a + b;
    }
}
```

## Podsumowanie

W tej zaktualizowanej lekcji nauczysz się:

- Tworzyć lokalne serwery MCP z użyciem aktualnego **transportu stdio**
- Odróżniać przestarzały transport HTTP+SSE od stdio i Streamable HTTP
- Tworzyć narzędzia, które mogą wywoływać klienci MCP
- Debugować serwer za pomocą MCP Inspector
- Integrować serwer stdio z VS Code i Claude

Stdio pozwala uniknąć otwierania odbiornika HTTP dla lokalnego procesu potomnego. Nie
zastępuje autoryzacji, bezpiecznego projektowania narzędzi ani nowoczesnego transportu HTTP w przypadku
wdrożeń zdalnych.


## Ćwiczenie: testowanie serwera stdio

Po utworzeniu serwera stdio przetestujmy go, aby upewnić się, że działa poprawnie.

### Wymagania wstępne

1. Upewnij się, że masz dostęp do Node.js i npm, aby użyć Inspector 2.18.0.
2. Zapisz kod serwera jako `server.py`.

### Testowanie za pomocą Inspector

1. **Uruchom Inspector wraz ze swoim serwerem**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Otwórz interfejs internetowy**, wybierz nowoczesny tryb protokołu i nawiąż połączenie.

3. **Przetestuj narzędzia**: 
   - Wypróbuj narzędzie `get_greeting` z różnymi nazwami
   - Przetestuj narzędzie `calculate_sum` z różnymi liczbami
   - Wywołaj narzędzie `get_server_info` aby wyświetlić metadane serwera

4. **Monitoruj komunikację**: Inspector wyświetla komunikaty JSON-RPC wymieniane między klientem a serwerem.

### Czego należy się spodziewać

Po prawidłowym uruchomieniu serwera powinny być widoczne:
- Możliwości serwera wymienione w Inspector
- Narzędzia dostępne do testowania
- Pomyślna wymiana komunikatów JSON-RPC
- Odpowiedzi narzędzi wyświetlane w interfejsie

### Typowe problemy i rozwiązania

**Serwer się nie uruchamia:**
- Sprawdź, czy wszystkie zależności są zainstalowane: `pip install "mcp[cli]>=2.3.0,<3"`
- Sprawdź składnię i wcięcia w Pythonie
- Poszukaj komunikatów o błędach w konsoli

**Narzędzia się nie pojawiają:**
- Upewnij się, że użyto dekoratorów `@server.tool()` decorators
- Sprawdź, czy funkcje narzędzi są zdefiniowane przed `main()`
- Sprawdź, czy serwer jest prawidłowo skonfigurowany

**Problemy z połączeniem:**
- Upewnij się, że serwer prawidłowo korzysta z transportu stdio
- Sprawdź, czy inne procesy nie zakłócają działania
- Sprawdź składnię polecenia Inspector

## Zadanie

Dodaj lokalne narzędzie do serwera i przetestuj je z kilkoma danymi wejściowymi. Jeśli
zdecydujesz się wywołać zewnętrzne API, nie wysyłaj poufnych danych i traktuj jego
odpowiedzi jako niezaufane.
## Rozwiązanie

[Rozwiązanie](./solution/README.md) Oto przykładowe rozwiązanie z działającym kodem.

## Najważniejsze wnioski

Najważniejsze wnioski z tego rozdziału są następujące:

- Transport stdio jest zalecanym mechanizmem dla lokalnych serwerów MCP.
- Transport stdio umożliwia płynną komunikację między serwerami MCP a klientami za pomocą standardowych strumieni wejścia i wyjścia.
- Możesz używać zarówno Inspector, jak i Visual Studio Code do bezpośredniej obsługi serwerów stdio, co ułatwia debugowanie i integrację.

## Sprawdź swoją wiedzę

Gdzie serwer stdio powinien zapisywać logi diagnostyczne? Używaj stderr; stdout przesyła
komunikaty MCP do klienta.

## Przykłady 

- [Kalkulator w Javie](../samples/java/calculator/README.md)
- [Kalkulator w .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulator w JavaScript](../samples/javascript/README.md)
- [Kalkulator w TypeScript](../samples/typescript/README.md)
- [Kalkulator w Pythonie](../../../../03-GettingStarted/samples/python) 

## Co dalej

Teraz, gdy wiesz już, jak tworzyć serwery MCP z transportem stdio, możesz zgłębić bardziej zaawansowane tematy:

- **Dalej**: [Strumieniowanie HTTP z MCP (Streamable HTTP)](../06-http-streaming/README.md) — Poznaj drugi obsługiwany mechanizm transportu dla serwerów zdalnych
- **Zaawansowane**: [Najlepsze praktyki dotyczące bezpieczeństwa MCP](../../02-Security/README.md) — Zadbaj o bezpieczeństwo serwerów MCP
- **Wdrożenie produkcyjne**: [Strategie wdrażania](../09-deployment/README.md) — Wdrażaj serwery do użytku produkcyjnego

## Dodatkowe zasoby

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [Specyfikacja MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) — Aktualna specyfikacja
- [Dokumentacja SDK MCP](https://github.com/modelcontextprotocol) — Dokumentacja SDK dla wszystkich języków
- [Przykłady społeczności](../../06-CommunityContributions/README.md) — Więcej przykładów serwerów od społeczności

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->