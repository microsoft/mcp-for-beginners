# Zaawansowane użycie serwera

Ta lekcja jest zgodna ze specyfikacją [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Zaawansowany; opcjonalny. **Szacowany czas:** 60–120 minut, bez uwzględnienia
konfiguracji. **Wymagania wstępne:** Utwórz i przetestuj serwer w
[głównej ścieżce nauki](../README.md#your-learning-path).

**Opcjonalna ścieżka:** Ze [ścieżki nauki](../README.md#your-learning-path);
następnie wróć do niej lub poznaj
[wywoływanie elicitation MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Czego się nauczysz

Porównaj rejestrację wysokiego poziomu z obsługą niskiego poziomu i sprawdzaj
argumenty narzędzi za pomocą Pydantic lub Zod.

Poniższe fragmenty kodu ilustrują poszczególne elementy implementacji.
Pełną konfigurację i gotowe do uruchomienia przykłady znajdziesz w przewodniku dla
[Pythona lub TypeScriptu](./code/README.md).

W SDK MCP udostępniane są dwa różne typy serwerów: zwykły serwer i serwer niskiego poziomu. Zazwyczaj do dodawania funkcji używa się zwykłego serwera. W niektórych przypadkach warto jednak skorzystać z serwera niskiego poziomu, na przykład gdy potrzebujesz:

- Lepszej architektury. Możliwe jest stworzenie przejrzystej architektury zarówno ze zwykłym serwerem, jak i serwerem niskiego poziomu, ale można argumentować, że z serwerem niskiego poziomu jest to nieco łatwiejsze.
- Kontroli nad protokołem. Serwer niskiego poziomu bezpośrednio udostępnia typowane procedury obsługi żądań
  Do wywołań modeli zarządzanych przez klienta używaj
  [klientów LLM bezpośrednio u dostawcy](../03-llm-client/README.md), a nie przestarzałego
  Sampling. W przypadku niewrażliwych danych wejściowych od użytkownika użyj
  [wywoływania elicitation MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Zwykły serwer a serwer niskiego poziomu

Tak wygląda tworzenie serwera MCP przy użyciu zwykłego serwera

**Python**

```python
from mcp.server import MCPServer

mcp = MCPServer("Demo")

# Add an addition tool

@mcp.tool()

def add(a: int, b: int) -> int:

    """Add two numbers"""

    return a + b
```

**TypeScript**

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { z } from "zod";
const server = new McpServer({ name: "demo-server", version: "1.0.0" });
server.registerTool("add", { inputSchema: z.object({ a: z.number(), b: z.number() }) }, async ({ a, b }) => ({ content: [{ type: "text", text: String(a + b) }] }));
```

Chodzi o to, że jawnie dodajesz każde narzędzie, zasób lub prompt, które mają być dostępne na serwerze. Nie ma w tym nic złego.  

### Podejście z serwerem niskiego poziomu

W podejściu niskiego poziomu obsługujesz bezpośrednio metody protokołu. W przypadku
narzędzi w tym przykładzie zdefiniuj dwie procedury obsługi:

- Wyświetlanie wszystkich narzędzi. Jedna funkcja odpowiadałaby za wszystkie żądania wyświetlenia narzędzi.
- Obsługa wywołań wszystkich narzędzi. Tutaj również tylko jedna funkcja obsługuje wywołania narzędzi

Brzmi jak potencjalnie mniej pracy, prawda? Zamiast rejestrować narzędzie, muszę tylko zadbać o to, by było uwzględnione na liście wszystkich narzędzi oraz wywoływane po otrzymaniu żądania wywołania narzędzia. 

Zobaczmy, jak teraz wygląda kod:

**Python:** W SDK 2.x (`mcp>=2.3.0,<3`), przekazuj asynchroniczne procedury obsługi do
`Server` konstruktora. Każda z nich otrzymuje kontekst żądania i typowane parametry
oraz zwraca pełny obiekt wyniku. Ćwiczenie przedstawia
[procedurę obsługi listowania](#-3--handle-tool-listing).

Procedura obsługi listowania w [TypeScript](#-3--handle-tool-listing) znajduje się w tym samym
ćwiczeniu.

Te procedury obsługi zwracają definicje narzędzi. Każde narzędzie ma nazwę i schemat
danych wejściowych; ćwiczenie w Pythonie zawiera również opis. Definicje można
umieścić w osobnym folderze, na przykład:

```text
app
--| tools
----| add
----| substract
--| resources
----| products
----| schemas
--| prompts
----| product-description
```

Świetnie, naszą architekturę można uporządkować w przejrzysty sposób.

A co z wywoływaniem narzędzi — czy działa to podobnie, czyli jedna procedura obsługi wywołuje dowolne narzędzie? Tak, dokładnie. Oto kod:

**Python:** Zobacz [procedurę obsługi wywołania](#-4--handle-calling-a-tool) w ćwiczeniu.
Wybiera narzędzie o podanej nazwie, sprawdza jego argumenty i zwraca wynik narzędzia.

Przykład w [TypeScript](#-3--handle-tool-listing) zawiera obie procedury obsługi:
wyszukuje narzędzie o podanej nazwie, sprawdza argumenty i wywołuje funkcję zwrotną.

## Ulepszanie podejścia za pomocą walidacji

Procedury obsługi narzędzi muszą również sprawdzać otrzymywane argumenty. W tym przykładzie Python korzysta z
Pydantic, a TypeScript z Zod. Chodzi o to, aby:

- Przenieść logikę tworzenia funkcji (narzędzia, zasobu lub promptu) do dedykowanego folderu.
- Dodać sposób walidowania przychodzącego żądania, na przykład takiego, które wywołuje narzędzie.

### Tworzenie funkcji

Funkcje mają różne wymagane pola. Ćwiczenie dotyczące [narzędzia](#-2--creating-a-tool)
definiuje `add` narzędzie i jego schemat danych wejściowych. Procedura obsługi w Pythonie sprawdza jego
argumenty za pomocą Pydantic; błąd walidacji jest zgłaszany klientowi przez
procedurę obsługi wywołania.

**TypeScript**

```typescript
// tools/tool.ts
import { z } from 'zod';
import type { CallToolResult } from "@modelcontextprotocol/server";
import { MathInputSchema } from "./schema.js";

export interface Tool {
    name: string;
    inputSchema: z.core.JSONSchema.JSONSchema;
    rawSchema: typeof MathInputSchema;
    callback: (args: z.infer<typeof MathInputSchema>) => Promise<CallToolResult>;
}
```

Procedura obsługi wywołania w [TypeScript](#-3--handle-tool-listing) analizuje przychodzące
argumenty za pomocą schematu Zod narzędzia, zanim wywoła jego funkcję zwrotną. Dzięki temu
walidacja i logika narzędzia są oddzielone od procedur obsługi żądań serwera.

## Ćwiczenie: tworzenie serwera niskiego poziomu

W tym ćwiczeniu wykonamy następujące zadania:

1. Utworzymy serwer niskiego poziomu obsługujący wyświetlanie i wywoływanie narzędzi.
1. Zaimplementujemy architekturę, którą będzie można rozwijać.
1. Dodamy walidację, aby poprawnie sprawdzać wywołania narzędzi.

### -1- Tworzenie architektury

Najpierw musimy zająć się architekturą, która ułatwi skalowanie wraz z dodawaniem kolejnych funkcji. Oto jak wygląda:

**Python**

```text
server.py
--| tools
----| __init__.py
----| add.py
----| schema.py
client.py
```

**TypeScript**

```text
server.ts
--| tools
----| add.ts
----| schema.ts
client.ts
```

Mamy już architekturę, która ułatwia dodawanie nowych narzędzi do folderu tools. Możesz podobnie dodać podkatalogi na zasoby i prompty.

### -2- Tworzenie narzędzia

Zobaczmy teraz, jak tworzy się narzędzie. Najpierw należy utworzyć je w jego *tool* podkatalogu, na przykład tak:

**Python**

```python
from .schema import AddInputModel

async def add_handler(args) -> float:
    """Handler function for the add tool."""
    input_model = AddInputModel.model_validate(args)
    return float(input_model.a) + float(input_model.b)

add = {
    "name": "add",
    "description": "Adds two numbers",
    "input_schema": AddInputModel,
    "handler": add_handler
}
```

Słownik `add` zawiera nazwę, opis, schemat danych wejściowych i procedurę obsługi.

Jest też plik *schema.py* służący do definiowania schematu danych wejściowych używanego przez nasze narzędzie:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Musimy również uzupełnić plik *__init__.py* aby katalog tools był traktowany jako moduł. Ponadto musimy udostępnić znajdujące się w nim moduły, na przykład tak:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Możemy rozbudowywać ten plik w miarę dodawania kolejnych narzędzi.

**TypeScript**

```typescript
import { Tool } from "./tool.js";
import { MathInputSchema } from "./schema.js";
import { z } from "zod";

export default {
    name: "add",
    rawSchema: MathInputSchema,
    inputSchema: z.toJSONSchema(MathInputSchema, { target: "draft-7" }),
    callback: async ({ a, b }) => {
        return {
            content: [{ type: "text", text: String(a + b) }]
        };
    }
} as Tool;
```

Tutaj tworzymy słownik zawierający następujące właściwości:

- name — nazwa narzędzia.
- rawSchema — schemat Zod używany do walidacji przychodzących żądań wywołania tego narzędzia.
- inputSchema — schemat JSON udostępniany klientom podczas wyświetlania listy narzędzi.
- callback — funkcja służąca do wywoływania narzędzia.

Plik `schema.ts` definiuje schemat danych wejściowych:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Plik `index.ts` gromadzi narzędzia dla serwera:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Świetnie, przejdźmy teraz do obsługi wyświetlania naszych narzędzi.

### -3- Obsługa listowania narzędzi

Aby obsłużyć wyświetlanie listy narzędzi, musimy skonfigurować procedurę obsługi żądania. Oto co należy dodać do pliku serwera:

**Python**

```python
import sys
import mcp.types as types
from mcp.server import ServerRequestContext
from tools import tools

def convert_to_json(model_cls: type) -> dict:
    return model_cls.model_json_schema()

async def handle_list_tools(
    ctx: ServerRequestContext, params: types.PaginatedRequestParams | None
) -> types.ListToolsResult:
    """List available tools."""
    vm_tools = []
    for tool in tools.values():
        # stdio servers must keep stdout for MCP messages, so log to stderr
        print(f"Registered tool: {tool['name']}", file=sys.stderr)
        vm_tools.append(
            types.Tool(
                name=tool["name"],
                description=tool["description"],
                input_schema=convert_to_json(tool["input_schema"]),
            )
        )
    return types.ListToolsResult(tools=vm_tools)
```

Implementujemy tutaj funkcję `handle_list_tools` i później przekazujemy ją do serwera jako `on_list_tools=handle_list_tools`. Funkcja ta powinna utworzyć listę narzędzi. Zwróć uwagę, że każde narzędzie musi mieć nazwę, opis i schemat danych wejściowych (`input_schema` w Pythonie, `inputSchema` w przesyłanym komunikacie). `convert_to_json` zamienia model Pydantic na schemat JSON; jego implementację znajdziesz w pliku [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) .   

**TypeScript**

Użyj `setRequestHandler` z ciągiem metody `"tools/list"` aby zainstalować procedurę obsługi listowania:

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { tools } from "./tools/index.js";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" }, { capabilities: { tools: {} } });
  server.server.setRequestHandler("tools/list", async () => ({
    tools: tools.map(tool => ({
      name: tool.name, inputSchema: {
        ...tool.inputSchema,
        type: "object" as const,
        properties: z.record(z.string(), z.json()).parse(tool.inputSchema.properties),
      },
    })),
  }));
  server.server.setRequestHandler("tools/call", async request => {
    const tool = tools.find(tool => tool.name === request.params.name);
    if (!tool) {
      return { isError: true, content: [{ type: "text", text: `Tool ${request.params.name} not found.` }] };
    }
    const parsed = tool.rawSchema.safeParse(request.params.arguments);
    if (!parsed.success) {
      return { isError: true, content: [{ type: "text", text: `Invalid arguments: ${parsed.error.message}` }] };
    }
    const input = parsed.data;
    const result = await tool.callback(input);
      return {
        content: [{
          type: "text",
          text: `Tool ${tool.name} called with arguments: ${JSON.stringify(input)}, result: ${JSON.stringify(result)}`,
        }],
      };
  });
  return server;
}

export async function start(): Promise<void> {
  serveStdio(createServer, { legacy: "reject", onerror: console.error });
  console.error("Starting modern MCP server...");
}
```

Świetnie, mamy już obsługę listowania narzędzi. Zobaczmy teraz, jak można je wywoływać.

### -4- Obsługa wywołania narzędzia

Aby wywołać narzędzie, musimy skonfigurować kolejną procedurę obsługi żądań — tym razem do obsługi żądania wskazującego, którą funkcję wywołać i z jakimi argumentami.

**Python**

Zaimplementujmy funkcję taką jak `handle_call_tool` i przekażmy ją do serwera jako `on_call_tool=handle_call_tool`. Wewnątrz tej funkcji musimy odczytać nazwę narzędzia i jego argumenty oraz sprawdzić, czy są one poprawne dla danego narzędzia. Możemy zwalidować argumenty w tej funkcji albo później, w samym narzędziu.

```python
async def handle_call_tool(
    ctx: ServerRequestContext, params: types.CallToolRequestParams
) -> types.CallToolResult:
    name = params.name
    arguments = params.arguments or {}

    # tools is a dictionary with tool names as keys
    if name not in tools:
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Unknown tool: {name}")],
            is_error=True,
        )

    tool = tools[name]

    try:
        result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)
    except ValueError as e:
        # Report tool failures as a result with is_error set, so the client
        # (and the LLM behind it) sees the message instead of a protocol error
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Error calling tool {name}: {e}")],
            is_error=True,
        )

    return types.CallToolResult(
        content=[types.TextContent(type="text", text=str(result))]
    )

server = Server("example-server", on_list_tools=handle_list_tools, on_call_tool=handle_call_tool)
```

Oto jak to działa:

- Nazwa narzędzia i jego argumenty pochodzą z parametrów żądania, `params.name` a `params.arguments`.

- Narzędzie jest wywoływane za pomocą `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Walidacja argumentów odbywa się we właściwości `handler` , która wskazuje funkcję; w razie niepowodzenia zostanie zgłoszony wyjątek. 

I to wszystko — teraz dobrze rozumiemy, jak wyświetlać i wywoływać narzędzia za pomocą serwera niskiego poziomu.

Zobacz [pełny przykład](./code/README.md) tutaj

## Zadanie

Dodaj narzędzie do katalogu tools i jego indeksu. W przypadku zasobów lub promptów
dodaj również odpowiednie procedury obsługi i rejestracje.

Jako punkt wyjścia wykorzystaj [kompletne przykłady](./code/README.md) .

## Podsumowanie

W tym rozdziale zobaczyliśmy, jak działa podejście z serwerem niskiego poziomu i jak może pomóc w tworzeniu przejrzystej architektury, którą można dalej rozwijać. Omówiliśmy również walidację i pokazaliśmy, jak korzystać z bibliotek walidacyjnych do tworzenia schematów sprawdzających dane wejściowe.

## Sprawdź swoją wiedzę

Dlaczego należy walidować argumenty w procedurze obsługi niskiego poziomu? Wywołujący może przesłać nieprawidłowe dane wejściowe;
procedura obsługi musi je odrzucić, zamiast zakładać, że są zgodne z reklamowanym schematem.

## Co dalej

Wróć do [ścieżki nauki](../README.md#your-learning-path) lub poznaj
[wywoływanie elicitation MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->