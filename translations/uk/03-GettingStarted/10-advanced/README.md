# Розширене використання сервера

Цей урок орієнтований на [специфікацію MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Рівень:** Просунутий; необов’язковий. **Орієнтовний час:** 60–120 хвилин, не враховуючи
налаштування. **Попередня умова:** Створіть і протестуйте сервер у
[основному навчальному маршруті](../README.md#your-learning-path).

**Необов’язковий маршрут:** Почніть із [навчального маршруту](../README.md#your-learning-path);
а потім поверніться до нього або перейдіть до
[запиту MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Чого ви навчитеся

Порівнювати високорівневу реєстрацію з низькорівневими обробниками та перевіряти
аргументи інструментів за допомогою Pydantic або Zod.

Наведені нижче фрагменти коду ілюструють окремі частини реалізації.
Щоб ознайомитися з повним налаштуванням і прикладами, які можна запустити, виберіть
[посібник із Python або TypeScript](./code/README.md).

У MCP SDK доступні два різні типи серверів: звичайний сервер і низькорівневий. Зазвичай для додавання функцій використовують звичайний сервер. Однак у деяких випадках варто скористатися низькорівневим сервером, наприклад:

- Краща архітектура. Можна створити чисту архітектуру як зі звичайним, так і з низькорівневим сервером, але можна стверджувати, що з низькорівневим сервером це трохи простіше.
- Керування протоколом. Низькорівневий сервер безпосередньо надає типізовані обробники запитів
  Для викликів моделей, керованих клієнтом, використовуйте
  [LLM-клієнти прямого виклику провайдера](../03-llm-client/README.md), а не застарілий механізм
  Вибірка. Для нечутливих даних користувача використовуйте
  [запит MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Звичайний сервер і низькорівневий сервер

Ось як виглядає створення сервера MCP за допомогою звичайного сервера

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

Суть у тому, що ви явно додаєте кожен інструмент, ресурс або підказку, які має надавати сервер. У цьому немає нічого поганого.  

### Підхід із низькорівневим сервером

За низькорівневого підходу ви безпосередньо обробляєте методи протоколу. Для
інструментів у цьому прикладі визначимо два обробники:

- Перелік усіх інструментів. Одна функція відповідатиме за всі спроби отримати перелік інструментів.
- Обробка викликів усіх інструментів. Тут також лише одна функція обробляє виклики інструментів

Звучить так, ніби роботи буде менше, правда? Тобто замість реєстрації інструмента мені потрібно лише переконатися, що він відображається в переліку всіх інструментів і викликається, коли надходить запит на його виклик. 

Погляньмо, як тепер виглядає код:

**Python:** У SDK 2.x (`mcp>=2.3.0,<3`), передавайте асинхронні обробники в
`Server` конструктор. Кожен отримує контекст запиту й типізовані параметри
та повертає повний об’єкт результату. У вправі показано
[обробник переліку](#-3--handle-tool-listing).

Обробник переліку [TypeScript](#-3--handle-tool-listing) міститься в тій самій
вправі.

Ці обробники повертають визначення інструментів. Кожен інструмент має назву й схему
вхідних даних; у вправі з Python також наведено опис. Визначення можна
зберігати в окремій теці, наприклад:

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

Чудово, нашу архітектуру можна зробити доволі чистою.

А як щодо виклику інструментів: принцип той самий, тобто один обробник для виклику будь-якого інструмента? Саме так. Ось відповідний код:

**Python:** Дивіться [обробник виклику](#-4--handle-calling-a-tool) у вправі.
Він вибирає інструмент за назвою, перевіряє його аргументи й повертає результат роботи інструмента.

Приклад [TypeScript](#-3--handle-tool-listing) містить обидва обробники: він
знаходить інструмент за назвою, перевіряє аргументи й викликає його функцію зворотного виклику.

## Удосконалення підходу за допомогою перевірки

Обробники інструментів також мають перевіряти отримані аргументи. У цьому прикладі в Python використовується
Pydantic, а в TypeScript — Zod. Ідея полягає в тому, щоб:

- Перенести логіку створення функції (інструмента, ресурсу або підказки) до відповідної теки.
- Додати спосіб перевіряти вхідні запити, наприклад запит на виклик інструмента.

### Створення функції

Для різних функцій потрібні різні поля. У вправі з [інструментом](#-2--creating-a-tool)
визначено `add` інструмент і його схему вхідних даних. Обробник Python перевіряє його
аргументи за допомогою Pydantic; про помилку перевірки клієнта повідомляє
обробник виклику.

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

Обробник [виклику TypeScript](#-3--handle-tool-listing) аналізує вхідні
аргументи за допомогою схеми Zod інструмента, перш ніж викликати його функцію зворотного виклику. Так
перевірка й логіка інструмента відокремлюються від обробників запитів сервера.

## Вправа: створення низькорівневого сервера

У цій вправі ми зробимо таке:

1. Створимо низькорівневий сервер, який обробляє перелік інструментів і їхні виклики.
1. Реалізуємо архітектуру, яку можна розвивати.
1. Додамо перевірку, щоб переконатися, що виклики інструментів проходять належну перевірку.

### -1- Створення архітектури

Спершу потрібно продумати архітектуру, яка допоможе масштабувати рішення в міру додавання нових функцій. Ось як вона виглядає:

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

Тепер ми налаштували архітектуру, яка дає змогу легко додавати нові інструменти до теки tools. За бажанням створіть у ній підтеки для ресурсів і підказок.

### -2- Створення інструмента

Розгляньмо, як створюється інструмент. Спершу його потрібно створити у власній *теці інструмента* ось так:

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

Словник `add` містить назву, опис, схему вхідних даних і обробник.

Також є файл *schema.py* який використовується для визначення схеми вхідних даних інструмента:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Також потрібно заповнити *__init__.py* щоб тека інструментів розглядалася як модуль. Крім того, потрібно відкрити доступ до модулів у ній ось так:

```python
from .add import add

tools = {
  add["name"] : add
}
```

У міру додавання інструментів ми можемо доповнювати цей файл.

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

Тут ми створюємо словник із такими властивостями:

- name — назва інструмента.
- rawSchema — схема Zod, яка використовується для перевірки вхідних запитів на виклик цього інструмента.
- inputSchema — схема JSON, яку показують клієнтам під час отримання переліку інструментів.
- callback — використовується для виклику інструмента.

Файл `schema.ts` визначає схему вхідних даних:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Файл `index.ts` збирає інструменти для сервера:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Чудово, тепер перейдемо до обробки переліку інструментів.

### -3- Обробка переліку інструментів

Щоб обробляти перелік інструментів, потрібно налаштувати обробник запитів. Ось що потрібно додати до файлу сервера:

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

Тут ми реалізуємо функцію `handle_list_tools` і згодом передаємо її серверу як `on_list_tools=handle_list_tools`. Ця функція має сформувати перелік інструментів. Зауважте, що кожен інструмент повинен мати назву, опис і схему вхідних даних (`input_schema` у Python, `inputSchema` у протоколі). `convert_to_json` перетворює модель Pydantic на схему JSON; її реалізацію дивіться у файлі [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) .   

**TypeScript**

Використовуйте `setRequestHandler` зі рядком методу `"tools/list"` щоб зареєструвати обробник переліку:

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

Чудово, тепер ми розібралися з переліком інструментів. Погляньмо, як можна викликати інструменти.

### -4- Обробка виклику інструмента

Щоб викликати інструмент, потрібно налаштувати ще один обробник запитів, цього разу для запиту, у якому вказано, яку функцію викликати та з якими аргументами.

**Python**

Реалізуймо функцію на кшталт `handle_call_tool` і передаймо її серверу як `on_call_tool=handle_call_tool`. У цій функції потрібно визначити назву інструмента та його аргументи, а також переконатися, що аргументи відповідають вимогам цього інструмента. Перевіряти аргументи можна в цій функції або нижче за потоком — у самому інструменті.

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

Ось що відбувається:

- Назва інструмента й аргументи надходять із параметрів запиту, `params.name` а `params.arguments`.

- інструмент викликається через `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Перевірка аргументів виконується у властивості `handler` , що вказує на функцію; у разі помилки буде згенеровано виняток. 

Ось і все — тепер ми повністю розуміємо, як перелічувати й викликати інструменти за допомогою низькорівневого сервера.

Дивіться [повний приклад](./code/README.md) тут

## Завдання

Додайте інструмент до теки tools і її індексу. Для ресурсів або підказок
також додайте відповідні обробники й реєстрації.

Скористайтеся [повними прикладами](./code/README.md) як відправною точкою.

## Підсумок

У цьому розділі ми розглянули принцип роботи низькорівневого сервера та те, як він допомагає створити зручну архітектуру, яку можна й надалі розвивати. Ми також обговорили перевірку даних і розглянули, як працювати з бібліотеками перевірки для створення схем валідації вхідних даних.

## Перевірте свої знання

Навіщо перевіряти аргументи в низькорівневому обробнику? Викликач може надіслати некоректні дані;
обробник має відхилити їх, а не вважати, що вони відповідають оголошеній схемі.

## Що далі

Поверніться до [навчального маршруту](../README.md#your-learning-path) або перейдіть до
[запиту MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->