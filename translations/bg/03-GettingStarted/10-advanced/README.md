# Разширено използване на сървъра

Този урок е съобразен със [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ниво:** Разширено; по избор. **Ориентировъчно време:** 60–120 минути, без да се включва
настройката. **Предварително условие:** Изградете и тествайте сървър в
[основния учебен план](../README.md#your-learning-path).

**Път по избор:** От [учебния план](../README.md#your-learning-path);
след това се върнете към него или разгледайте
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Какво ще научите

Сравнете регистрацията на високо ниво с обработчиците на ниско ниво и валидирайте аргументите на инструментите
с помощта на Pydantic или Zod.

Фрагментите от код по-долу илюстрират отделни части от реализацията.
За пълна настройка и работещи примери изберете ръководството за
[Python или TypeScript](./code/README.md).

В MCP SDK се поддържат два различни вида сървъри: обикновен сървър и сървър от ниско ниво. Обикновено използвате обикновения сървър, за да добавяте функционалности. В някои случаи обаче може да искате да разчитате на сървър от ниско ниво, например когато ви трябва:

- По-добра архитектура. Възможно е да изградите чиста архитектура както с обикновен сървър, така и със сървър от ниско ниво, но може да се твърди, че със сървър от ниско ниво това е малко по-лесно.
- Контрол върху протокола. Сървърът от ниско ниво предоставя типизирани обработчици на заявки
  директно. За извиквания на модели, управлявани от клиента, използвайте
  [LLM клиенти за директен доставчик](../03-llm-client/README.md), а не остарелите
  Извличане на данни. За нечувствителни потребителски входни данни използвайте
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

Идеята е изрично да добавите всеки инструмент, ресурс или подкана, които искате да има сървърът. В това няма нищо лошо.  

### Подход със сървър от ниско ниво

При подхода с ниско ниво обработвате директно методите на протокола. За
инструментите в този пример дефинирайте два обработчика:

- Извеждане на списък с всички инструменти. Една функция отговаря за всички заявки за извеждане на списъка с инструменти.
- Обработване на извикванията към всички инструменти. И тук само една функция обработва извикванията към даден инструмент

Звучи сякаш изисква по-малко работа, нали? Вместо да регистрирам инструмент, трябва само да се уверя, че той е включен в списъка с всички инструменти и че се извиква при входяща заявка за извикване на инструмент. 

Нека видим как изглежда кодът сега:

**Python:** В SDK 2.x (`mcp>=2.3.0,<3`)предавайте асинхронни обработчици на
`Server` конструктора. Всеки получава контекст на заявката и типизирани параметри
и връща пълен обект с резултат. Упражнението показва
[обработчика за извеждане на списък](#-3--handle-tool-listing).

Обработчикът за извеждане на списък за [TypeScript](#-3--handle-tool-listing) се намира в същото
упражнение.

Тези обработчици връщат дефиниции на инструменти. Всеки инструмент има име и входна
схема; упражнението за Python включва и описание. Дефинициите могат да
се намират в отделна папка, например:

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

Чудесно, архитектурата ни може да бъде организирана доста чисто.

А как стоят нещата с извикването на инструменти? Същата ли е идеята — един обработчик за извикване на който и да е инструмент? Да, точно така. Ето кода за това:

**Python:** Вижте [обработчика за извикване](#-4--handle-calling-a-tool) в упражнението.
Той избира инструмента по име, валидира аргументите му и връща резултат от инструмент.

Примерът за [TypeScript](#-3--handle-tool-listing) включва и двата обработчика: той
намира инструмента по име, валидира аргументите и извиква обратното му извикване.

## Подобряване на подхода чрез валидация

Обработчиците на инструменти трябва също да валидират получените аргументи. В този пример Python използва
Pydantic, а TypeScript — Zod. Идеята е да:

- преместите логиката за създаване на функционалност (— инструмент, ресурс или подкана —) в съответната ѝ папка.
- Добавите начин за валидиране на входяща заявка, например за извикване на инструмент.

### Създаване на функционалност

Различните функционалности изискват различни полета. Упражнението за [инструмент](#-2--creating-a-tool)
дефинира `add` инструмент и входната му схема. Обработчикът за Python валидира
аргументите му с Pydantic; грешка при валидация се съобщава на клиента от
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
аргументи чрез схемата на инструмента в Zod, преди да извика обратното му извикване. Така
валидацията и логиката на инструмента са отделени от обработчиците на заявки на сървъра.

## Упражнение: Създаване на сървър от ниско ниво

В това упражнение ще направим следното:

1. Създадем сървър от ниско ниво, който обработва извеждането на списък с инструменти и извикването им.
1. Реализираме архитектура, която може да надграждате.
1. Добавим валидация, за да гарантираме, че извикванията на инструментите ви се валидират правилно.

### -1- Създаване на архитектура

Първо трябва да изградим архитектура, която да ни помага да разширяваме системата с добавянето на нови функционалности. Ето как изглежда тя:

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

Вече имаме архитектура, която ни позволява лесно да добавяме нови инструменти в папка tools. Можете да следвате този подход и да добавите поддиректории за ресурси и подкани.

### -2- Създаване на инструмент

След това нека видим как се създава инструмент. Първо трябва да бъде създаден в своята *папка с инструменти* поддиректория, както следва:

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

Обектът `add` съдържа името, описанието, входната схема и обработчика.

Има и файлът *schema.py* който се използва за дефиниране на входната схема на инструмента ни:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Трябва също да попълним *__init__.py* за да бъде разпознавана директорията с инструментите като модул. Освен това трябва да предоставим достъп до модулите в нея по следния начин:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Можем да продължаваме да добавяме към този файл, когато добавяме инструменти.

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
- rawSchema — схемата на Zod, която ще се използва за валидиране на входящите заявки за извикване на този инструмент.
- inputSchema — JSON схемата, която се показва на клиентите при извеждане на списъка с инструменти.
- callback — използва се за извикване на инструмента.

Файлът `schema.ts` дефинира входната схема:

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

Чудесно, нека преминем към обработването на списъка с инструментите.

### -3- Обработване на списъка с инструменти

За да обработваме списъка с инструментите, трябва да настроим обработчик на заявки. Ето какво трябва да добавим към файла на сървъра:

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

Тук реализираме функцията `handle_list_tools` и по-късно я предаваме на сървъра като `on_list_tools=handle_list_tools`. В тази функция трябва да създадем списък с инструменти. Обърнете внимание, че всеки инструмент трябва да има име, описание и входна схема (`input_schema` в Python, `inputSchema` при предаване по мрежата). `convert_to_json` преобразува модела на Pydantic в JSON схема; вижте [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) за неговата реализация.   

**TypeScript**

Използвайте `setRequestHandler` с низа на метода `"tools/list"` за да зададете обработчика за извеждане на списък:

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

Чудесно, вече решихме задачата за извеждане на списъка с инструменти. Нека видим как можем да ги извикваме.

### -4- Обработване на извикване на инструмент

За да извикаме инструмент, трябва да настроим още един обработчик на заявки. Този път той ще обработва заявка, която указва коя функционалност да бъде извикана и с какви аргументи.

**Python**

Нека реализираме функция като `handle_call_tool` и я предадем на сървъра като `on_call_tool=handle_call_tool`. Във функцията трябва да извлечем името на инструмента и аргументите му и да се уверим, че аргументите са валидни за съответния инструмент. Можем да валидираме аргументите в тази функция или по-надолу, в самия инструмент.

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

- Името на инструмента и аргументите му се получават от параметрите на заявката, `params.name` а `params.arguments`.

- Инструментът се извиква чрез `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Валидацията на аргументите се извършва в свойството `handler` , което сочи към функция; ако валидацията не успее, ще бъде генерирано изключение. 

Така вече имаме пълна представа как се извежда списък с инструменти и как се извикват те чрез сървър от ниско ниво.

Вижте [пълния пример](./code/README.md) тук

## Задание

Добавете инструмент в директорията tools и в нейния индекс. За ресурси или подкани
добавете и съответните обработчици и регистрации.

Използвайте [пълните примери](./code/README.md) като отправна точка.

## Обобщение

В тази глава разгледахме как работи подходът със сървър от ниско ниво и как той може да ни помогне да създадем добра архитектура, която да продължим да надграждаме. Обсъдихме и валидацията и показахме как да използвате библиотеки за валидация, за да създавате схеми за валидиране на входните данни.

## Проверете знанията си

Защо аргументите трябва да се валидират в обработчик от ниско ниво? Извикващата страна може да изпрати невалидни входни данни;
обработчикът трябва да ги отхвърли, вместо да приема, че съответстват на обявената схема.

## Какво следва

Върнете се към [учебния план](../README.md#your-learning-path) или разгледайте
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->