# Przykład kalkulatora w TypeScript

Ta lekcja jest przeznaczona dla [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Czego się nauczysz

Uruchomisz i przetestujesz lokalny kalkulator udostępniający narzędzia arytmetyczne przez stdio.

## Wymagania wstępne

Ten kalkulator korzysta z modularnego SDK 2.4.0 i nowoczesnego stdio dla każdego żądania. Komunikaty podczas uruchamiania
są wysyłane na stderr; stdout jest zarezerwowane dla komunikatów MCP JSON-RPC. Użyj
Node.js 26.14.0 LTS.

Ten opcjonalny przykład towarzyszy lekcji [Twój pierwszy serwer](../../01-first-server/README.md).
Udostępnia narzędzia arytmetyczne lokalnemu klientowi MCP bez usługi AI ani klucza API.
Stdio oznacza standardowe wejście i wyjście; serwer odbiera żądania od
lokalnego klienta za pośrednictwem tych strumieni.

Oto implementacja kalkulatora w [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

```typescript
// src/index.ts - Sample MCP Calculator Server implementation in TypeScript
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

Z `03-GettingStarted/samples/typescript`, uruchom:

```bash
npm install
```

## Uruchomienie

```bash
npm start
```

Serwer oczekuje komunikatów MCP na standardowym wejściu; nie jest serwerem WWW.
Naciśnij Ctrl+C, aby go zatrzymać. Zgodny host MCP musi uruchomić go jako podproces.

## Kompilacja i testowanie

Skompiluj projekt bez uruchamiania serwera działającego bez przerwy:

```bash
npm run build
```

Uruchom lokalny test kontrolny stdio, który kompiluje przykład, wyświetla listę i wywołuje każde
narzędzie kalkulatora oraz sprawdza dzielenie przez zero:

```bash
npm test
```

Test sprawdza wykrywanie, cztery operacje arytmetyczne oraz błąd dzielenia przez zero.
Jeśli brakuje zależności, wykonaj w tym katalogu krok instalacji;
jeśli kompilacja się nie powiedzie, sprawdź, czy wybrano Node.js 26.14.0.

## Sprawdź swoją wiedzę

Dlaczego `npm start` nie otwiera strony internetowej? Ten serwer oczekuje komunikatów MCP
przesyłanych przez stdio przez klienta.

## Podsumowanie

Ten opcjonalny kalkulator udostępnia narzędzia arytmetyczne lokalnemu klientowi stdio.

## Co dalej

Przejdź do lekcji [Twój pierwszy klient](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->