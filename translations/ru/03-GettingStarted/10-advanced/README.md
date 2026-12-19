# Расширенное использование сервера

Этот урок рассчитан на [спецификацию MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Уровень:** Продвинутый; необязательно. **Оценка времени:** 60–120 минут, не считая
настройки. **Предварительные требования:** Создайте и протестируйте сервер в
[основном учебном курсе](../README.md#your-learning-path).

**Дополнительный путь:** Сначала пройдите [учебный курс](../README.md#your-learning-path);
а затем вернитесь к этому уроку или изучите
[запрос данных MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Чему вы научитесь

Сравнивать регистрацию высокого уровня с обработчиками низкого уровня и проверять аргументы инструментов
с помощью Pydantic или Zod.

Приведённые ниже фрагменты кода иллюстрируют отдельные части реализации.
Полные инструкции по настройке и работающие примеры см. в руководстве для
[Python или TypeScript](./code/README.md).

В SDK MCP предусмотрены два разных типа серверов: обычный и низкоуровневый. Как правило, для добавления функций используется обычный сервер. Однако в некоторых случаях стоит выбрать низкоуровневый сервер, например:

- Более продуманная архитектура. Можно создать чистую архитектуру как с обычным, так и с низкоуровневым сервером, но можно утверждать, что с низкоуровневым это немного проще.
- Контроль над протоколом. Низкоуровневый сервер предоставляет типизированные обработчики запросов
  напрямую. Для вызовов модели, инициируемых клиентом, используйте
  [LLM-клиенты прямых поставщиков](../03-llm-client/README.md), а не устаревший механизм
  Выборка. Для пользовательского ввода, не содержащего конфиденциальных данных, используйте
  [запрос данных MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Обычный сервер и низкоуровневый сервер

Вот как выглядит создание сервера MCP с помощью обычного сервера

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

Идея в том, что вы явно добавляете каждый инструмент, ресурс или шаблон запроса, который должен быть доступен серверу. В этом нет ничего плохого.  

### Подход с низкоуровневым сервером

При низкоуровневом подходе вы напрямую обрабатываете методы протокола. Для
инструментов в этом примере задаются два обработчика:

- Перечисление всех инструментов. Одна функция отвечает за все запросы на перечисление инструментов.
- Обработка вызовов всех инструментов. Здесь тоже только одна функция обрабатывает вызовы инструментов

Звучит так, будто работы может быть меньше, верно? Вместо регистрации инструмента мне нужно лишь убедиться, что он перечисляется при запросе списка всех инструментов и вызывается при поступлении запроса на его вызов. 

Посмотрим, как теперь выглядит код:

**Python:** В SDK 2.x (`mcp>=2.3.0,<3`), передавайте асинхронные обработчики в
`Server` конструктор. Каждый из них получает контекст запроса и типизированные параметры
и возвращает полный объект результата. В упражнении показан
[обработчик перечисления](#-3--handle-tool-listing).

Обработчик перечисления в [TypeScript](#-3--handle-tool-listing) приведён в том же
упражнении.

Эти обработчики возвращают определения инструментов. Для каждого инструмента задаются имя и схема
входных данных; в упражнении на Python также указывается описание. Определения можно
хранить в отдельной папке, например:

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

Отлично, теперь архитектура выглядит достаточно чистой.

А вызов инструментов устроен так же — один обработчик для вызова любого инструмента? Да, именно. Вот соответствующий код:

**Python:** См. [обработчик вызова](#-4--handle-calling-a-tool) в упражнении.
Он выбирает инструмент по имени, проверяет его аргументы и возвращает результат работы инструмента.

В примере на [TypeScript](#-3--handle-tool-listing) есть оба обработчика: он
находит инструмент по имени, проверяет аргументы и вызывает его функцию обратного вызова.

## Улучшаем подход с помощью валидации

Обработчики инструментов также должны проверять получаемые аргументы. В этом примере для Python используется
Pydantic, а для TypeScript — Zod. Нужно:

- Перенести логику создания (инструмента, ресурса или шаблона запроса) в соответствующую папку.
- Добавить способ проверять входящие запросы, например запросы на вызов инструмента.

### Создание функции

Для разных функций требуются разные поля. В [упражнении с инструментом](#-2--creating-a-tool)
определены `add` инструмент и его схема входных данных. Обработчик Python проверяет
аргументы с помощью Pydantic; об ошибке валидации обработчик вызова сообщает
клиенту.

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

В [обработчике вызова TypeScript](#-3--handle-tool-listing) входящие
аргументы проверяются по схеме Zod инструмента до вызова его функции обратного вызова. Это
отделяет валидацию и логику инструмента от обработчиков запросов сервера.

## Упражнение: создание низкоуровневого сервера

В этом упражнении мы выполним следующие действия:

1. Создадим низкоуровневый сервер, который обрабатывает перечисление инструментов и их вызов.
1. Реализуем архитектуру, которую можно будет развивать.
1. Добавим валидацию, чтобы гарантировать корректную проверку вызовов инструментов.

### -1- Создание архитектуры

Сначала нужно продумать архитектуру, которая позволит масштабировать проект по мере добавления новых функций. Вот как она выглядит:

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

Теперь у нас есть архитектура, позволяющая легко добавлять новые инструменты в папку tools. При желании можно создать таким же образом подпапки для ресурсов и шаблонов запросов.

### -2- Создание инструмента

Сначала посмотрим, как создать инструмент. Для начала его нужно поместить в собственную *папку* инструмента, например так:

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

Словарь `add` содержит имя, описание, схему входных данных и обработчик.

Кроме того, есть файл *schema.py* который используется для определения схемы входных данных инструмента:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Также нужно заполнить файл *__init__.py* чтобы папка tools распознавалась как модуль. Кроме того, нужно экспортировать содержащиеся в ней модули, например так:

```python
from .add import add

tools = {
  add["name"] : add
}
```

По мере добавления инструментов этот файл можно дополнять.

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

Здесь мы создаём словарь со следующими свойствами:

- name — имя инструмента.
- rawSchema — схема Zod, используемая для проверки входящих запросов на вызов этого инструмента.
- inputSchema — схема JSON, которая предоставляется клиентам при перечислении инструментов.
- callback — функция, используемая для вызова инструмента.

Файл `schema.ts` определяет схему входных данных:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Файл `index.ts` собирает инструменты для сервера:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Отлично, теперь перейдём к обработке списка инструментов.

### -3- Обработка списка инструментов

Чтобы обрабатывать запросы на перечисление инструментов, нужно настроить обработчик запросов. Вот что нужно добавить в файл сервера:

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

Здесь мы реализуем функцию `handle_list_tools` а затем передаём её серверу в качестве `on_list_tools=handle_list_tools`. Эта функция должна формировать список инструментов. Обратите внимание: для каждого инструмента нужны имя, описание и схема входных данных (`input_schema` в Python, `inputSchema` при передаче по сети). `convert_to_json` преобразует модель Pydantic в схему JSON; реализацию см. в файле [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) .   

**TypeScript**

Используйте `setRequestHandler` со строковым значением метода `"tools/list"` для установки обработчика перечисления:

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

Отлично, с перечислением инструментов разобрались. Теперь посмотрим, как их вызывать.

### -4- Обработка вызова инструмента

Чтобы вызывать инструмент, нужно настроить ещё один обработчик запросов. На этот раз он будет обрабатывать запрос с указанием вызываемой функции и её аргументов.

**Python**

Реализуем функцию вроде `handle_call_tool` и передадим её серверу в качестве `on_call_tool=handle_call_tool`. Внутри этой функции нужно извлечь имя инструмента и его аргументы, а также убедиться, что аргументы допустимы для выбранного инструмента. Проверять аргументы можно как в этой функции, так и ниже по цепочке — непосредственно в инструменте.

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

Вот что происходит:

- Имя инструмента и его аргументы передаются в параметрах запроса, `params.name` а `params.arguments`.

- инструмент вызывается с помощью `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Проверка аргументов выполняется в свойстве `handler` , которое указывает на функцию; при ошибке будет вызвано исключение. 

Теперь мы полностью разобрались в том, как перечислять инструменты и вызывать их с помощью низкоуровневого сервера.

Полный пример см. [здесь](./code/README.md) .

## Задание

Добавьте инструмент в папку tools и в её индекс. Для ресурсов и шаблонов запросов
добавьте соответствующие обработчики и регистрации.

Используйте [полные примеры](./code/README.md) как отправную точку.

## Итоги

В этой главе мы рассмотрели работу низкоуровневого сервера и то, как он помогает создать удобную архитектуру, которую можно развивать дальше. Мы также обсудили валидацию и показали, как использовать библиотеки валидации для создания схем проверки входных данных.

## Проверьте свои знания

Зачем проверять аргументы в низкоуровневом обработчике? Вызывающая сторона может отправить некорректные данные;
обработчик должен отклонить их, а не считать, что они соответствуют объявленной схеме.

## Что дальше

Вернитесь к [учебному курсу](../README.md#your-learning-path) или изучите
[запрос данных MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->