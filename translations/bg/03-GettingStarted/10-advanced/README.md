# Разширено използване на сървър

Този урок е предназначен за [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ниво:** Разширено; по избор. **Оценка за времето:** 60–120 минути, без да се включва
настройката. **Предварително условие:** Създайте и тествайте сървър в
[основния учебен път](../README.md#your-learning-path).

**Път по избор:** От [учебния път](../README.md#your-learning-path);
после се върнете към него или разгледайте
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Какво ще научите

Сравнете регистрацията на високо ниво с обработчиците на ниско ниво и валидирайте аргументите на инструментите
с помощта на Pydantic или Zod.

Фрагментите от код по-долу илюстрират отделни части от реализацията.
За пълна настройка и изпълними примери изберете ръководството за
[Python или TypeScript](./code/README.md).

В MCP SDK има два различни типа сървъри: обикновен сървър и сървър от ниско ниво. Обикновено използвате обикновения сървър, за да добавяте към него функционалности. В някои случаи обаче искате да разчитате на сървър от ниско ниво, например когато ви е необходимо:

- По-добра архитектура. Възможно е да създадете чиста архитектура както с обикновен сървър, така и със сървър от ниско ниво, но може да се твърди, че със сървър от ниско ниво това е малко по-лесно.
- Контрол над протокола. Сървърът от ниско ниво предоставя типизирани обработчици на заявки
  директно. За извиквания на модели, управлявани от клиента, използвайте
  [LLM клиенти, които се свързват директно с доставчика](../03-llm-client/README.md), а не остарелото
  Sampling. За нечувствителен потребителски вход използвайте
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Обикновен сървър спрямо сървър от ниско ниво

Ето как изглежда създаването на MCP сървър с обикновения сървър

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

Същността е, че изрично добавяте всеки инструмент, ресурс или подкана, които искате да има сървърът. В това няма нищо лошо.  

### Подход със сървър от ниско ниво

При подхода от ниско ниво обработвате методите на протокола директно. За
инструментите в този пример дефинирайте два обработчика:

- Извеждане на всички инструменти. Една функция ще отговаря за всички заявки за извеждане на инструменти.
- обработка на извикванията към всички инструменти. И тук има само една функция, която обработва извикванията към инструментите

Звучи така, сякаш работата може да е по-малко, нали? Вместо да регистрирам инструмент, трябва само да се погрижа той да бъде включен в списъка при извеждане на всички инструменти и да бъде извикан при постъпване на заявка за извикването му. 

Нека видим как изглежда кодът сега:

**Python:** В SDK 2.x (`mcp>=2.3.0,<3`)предавайте асинхронни обработчици на
`Server` конструктора. Всеки получава контекст на заявката и типизирани параметри
и връща пълен обект с резултат. Упражнението показва
[обработчика за извеждане на списъка](#-3--handle-tool-listing).

Обработчикът за извеждане на списъка на [TypeScript](#-3--handle-tool-listing) се намира в същото
упражнение.

Тези обработчици връщат дефиниции на инструменти. Всеки инструмент има име и схема на входните данни;
упражнението за Python включва и описание. Дефинициите могат
да се намират в отделна папка, например:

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

Чудесно, архитектурата ни може да бъде доста изчистена.

А какво ще кажете за извикването на инструменти — идеята същата ли е, тоест един обработчик за извикване на произволен инструмент? Да, точно така. Ето кода за това:

**Python:** Вижте [обработчика за извикване](#-4--handle-calling-a-tool) в упражнението.
Той избира инструмента по име, валидира аргументите му и връща резултат от инструмента.

Примерът за [TypeScript](#-3--handle-tool-listing) включва и двата обработчика: той
намира инструмента по име, валидира аргументите и извиква обратното му извикване.

## Подобряване на подхода чрез валидация

Обработчиците на инструменти трябва също да валидират получените аргументи. В този пример Python използва
Pydantic, а TypeScript — Zod. Идеята е да:

- Преместите логиката за създаване на функционалност — (инструмент, ресурс или подкана —) в съответната ѝ папка.
- Добавите начин за валидиране на входяща заявка, например такава за извикване на инструмент.

### Създаване на функционалност

Функционалностите имат различни задължителни полета. Упражнението за [инструмент](#-2--creating-a-tool)
дефинира `add` инструмент и неговата схема на входните данни. Обработчикът за Python валидира
аргументите му с Pydantic; грешка при валидацията се съобщава на клиента от
обработчика за извикване.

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

Обработчикът за извикване на [TypeScript](#-3--handle-tool-listing) анализира входящите
аргументи със схемата на инструмента в Zod, преди да извика обратното му извикване. Така
валидацията и логиката на инструмента се отделят от обработчиците на заявки на сървъра.

## Упражнение: Създаване на сървър от ниско ниво

В това упражнение ще направим следното:

1. Създадем сървър от ниско ниво, който обработва извеждането на списъка с инструменти и извикването им.
1. Реализираме архитектура, която може да се надгражда.
1. Добавим валидация, за да сме сигурни, че извикванията на инструментите се валидират правилно.

### -1- Създаване на архитектура

Първо трябва да обмислим архитектура, която ще ни помогне да се мащабираме с добавянето на нови функционалности. Ето как изглежда тя:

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

Вече сме създали архитектура, която улеснява добавянето на нови инструменти в папка за инструменти. Можете да използвате същия подход и да добавите подпапки за ресурси и подкани.

### -2- Създаване на инструмент

Нека видим как се създава инструмент. Първо той трябва да бъде създаден в собствената си *папка за инструменти* по следния начин:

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

Речникът `add` съдържа името, описанието, схемата на входните данни и обработчика.

Има и файлът *schema.py* който се използва за дефиниране на схемата на входните данни за инструмента:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Трябва също да попълним *__init__.py* за да се третира папката с инструментите като модул. Освен това трябва да предоставим достъп до модулите в нея, както следва:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Можем да продължим да добавяме към този файл с добавянето на нови инструменти.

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

Тук създаваме речник със следните свойства:

- name — името на инструмента.
- rawSchema — схемата на Zod, която ще се използва за валидиране на входящи заявки за извикване на инструмента.
- inputSchema — схемата на JSON, която се предоставя на клиентите при извеждане на списъка с инструменти.
- callback — използва се за извикване на инструмента.

Файлът `schema.ts` дефинира схемата на входните данни:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Файлът `index.ts` събира инструментите за сървъра:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Чудесно, нека продължим с обработката на списъка с инструменти.

### -3- Обработка на списъка с инструменти

За да обработим извеждането на списъка с инструменти, трябва да настроим обработчик на заявки. Ето какво трябва да добавим към файла на сървъра:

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

Тук реализираме функцията `handle_list_tools` и по-късно я предаваме на сървъра като `on_list_tools=handle_list_tools`. В тази функция трябва да създадем списък с инструменти. Обърнете внимание, че всеки инструмент трябва да има име, описание и схема на входните данни (`input_schema` в Python, `inputSchema` при предаването). `convert_to_json` преобразува модела на Pydantic в схема на JSON; вижте файла [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) за реализацията му.   

**TypeScript**

Използвайте `setRequestHandler` с низа на метода `"tools/list"` за да зададете обработчика за извеждане на списъка:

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

Чудесно, вече сме решили частта с извеждането на списъка с инструменти. Нека видим как можем да извикваме инструменти.

### -4- Обработка на извикване на инструмент

За да извикаме инструмент, трябва да настроим още един обработчик на заявки — този път за обработка на заявка, в която е посочено коя функционалност да бъде извикана и с какви аргументи.

**Python**

Нека реализираме функция като `handle_call_tool` и я предадем на сървъра като `on_call_tool=handle_call_tool`. В тази функция трябва да извлечем името на инструмента и аргументите му, както и да се уверим, че аргументите са валидни за съответния инструмент. Можем да валидираме аргументите в тази функция или по-нататък, в самия инструмент.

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

Ето какво се случва:

- Името на инструмента и аргументите му идват от параметрите на заявката, `params.name` а `params.arguments`.

- инструментът се извиква чрез `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Валидирането на аргументите се извършва в свойството `handler` което сочи към функция; ако валидацията е неуспешна, ще бъде повдигнато изключение. 

Ето, вече разбираме напълно как се извежда списъкът с инструменти и как те се извикват чрез сървър от ниско ниво.

Вижте [пълния пример](./code/README.md) тук

## Задание

Добавете инструмент в папката с инструменти и в нейния индекс. За ресурси или подкани
добавете и съответните обработчици и регистрации.

Използвайте [пълните примери](./code/README.md) като отправна точка.

## Обобщение

В тази глава видяхме как работи подходът със сървър от ниско ниво и как той може да ни помогне да създадем добра архитектура, която можем да надграждаме. Обсъдихме също валидацията и видяхте как да използвате библиотеки за валидация, за да създавате схеми за валидиране на входните данни.

## Проверете разбирането си

Защо да валидираме аргументите в обработчик от ниско ниво? Извикващата страна може да изпрати невалидни входни данни;
обработчикът трябва да ги отхвърли, вместо да приема, че съответстват на обявената схема.

## Какво следва

Върнете се към [учебния път](../README.md#your-learning-path) или разгледайте
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->