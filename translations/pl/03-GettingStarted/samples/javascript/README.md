# Przykład kalkulatora w JavaScript

Ta lekcja jest zgodna ze [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ten kalkulator korzysta z modularnego SDK 2.4.0 i nowoczesnego trybu stdio uruchamianego osobno dla każdego żądania. Komunikaty startowe
są wysyłane na stderr; stdout jest zarezerwowane dla komunikatów MCP JSON-RPC. Użyj
Node.js 26.14.0 LTS.

Ten opcjonalny przykład stanowi uzupełnienie [twojego pierwszego serwera](../../01-first-server/README.md).
Udostępnia narzędzia arytmetyczne lokalnemu klientowi MCP bez usługi AI ani klucza API.

## Czego się nauczysz

Uruchamiać i testować lokalny kalkulator, który udostępnia narzędzia arytmetyczne przez stdio.

## Wymagania wstępne

Zapoznaj się z powyższą lekcją o pierwszym serwerze i użyj Node.js 26.14.0 LTS.
Stdio oznacza standardowe wejście i wyjście; serwer odbiera żądania od
lokalnego klienta za pośrednictwem tych strumieni.

Oto implementacja kalkulatora w [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

```javascript
// index.js - Sample MCP Calculator Server implementation in JavaScript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
const server = new McpServer({
  name: "Calculator MCP Server",
  version: "1.0.0"
});

// Define calculator tools for each operation
server.registerTool(
  "add",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

server.registerTool(
  "subtract",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a - b) }]
  })
);

server.registerTool(
  "multiply",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a * b) }]
  })
);

server.registerTool(
  "divide",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => {
    if (b === 0) {
      return {
        content: [{ type: "text", text: "Error: Cannot divide by zero" }],
        isError: true
      };
    }
    return {
      content: [{ type: "text", text: String(a / b) }]
    };
  }
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("Calculator MCP Server started");
```

## Instalacja

W `03-GettingStarted/samples/javascript`, uruchom:

```bash
npm install
```

## Uruchamianie

```bash
npm start
```

Serwer oczekuje na komunikaty MCP na standardowym wejściu; nie jest serwerem WWW.
Naciśnij Ctrl+C, aby go zatrzymać. Zgodny host MCP musi uruchomić go jako podproces.

## Testowanie

Uruchom lokalny test dymny stdio, który uruchamia serwer, wyświetla listę wszystkich narzędzi kalkulatora i wywołuje je, a także sprawdza dzielenie przez zero:
The test checks discovery, the four arithmetic operations, and a division-by-zero

```bash
npm test
```

Test sprawdza wykrywanie narzędzi, cztery operacje arytmetyczne oraz błąd dzielenia przez zero
Jeśli brakuje zależności, wykonaj krok instalacji w tym katalogu;
jeśli serwer nie chce się uruchomić, sprawdź, czy wybrano Node.js 26.14.0.

## Sprawdź swoją wiedzę

Dlaczego `npm start` nie otwiera strony internetowej? Ten serwer oczekuje na komunikaty MCP
przesyłane przez klienta za pośrednictwem stdio.

## Podsumowanie

Kalkulator udostępnia narzędzia arytmetyczne lokalnemu klientowi stdio.

## Co dalej

Przejdź do lekcji o [pierwszym kliencie](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->