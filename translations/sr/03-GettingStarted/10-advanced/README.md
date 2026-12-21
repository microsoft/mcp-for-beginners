# Напредно коришћење сервера

Ова лекција је намењена [спецификацији MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ниво:** Напредни; опционо. **Процењено време:** 60–120 минута, не укључујући
подешавање. **Предуслов:** Направите и тестирајте сервер у
[основној путањи учења](../README.md#your-learning-path).

**Опциона путања:** Пратите [путању учења](../README.md#your-learning-path);
па се вратите на њу или истражите
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Шта ћете научити

Упоредите регистрацију високог нивоа са руковаоцима ниског нивоа и проверите аргументе
алата користећи Pydantic или Zod.

Фрагменти кода у наставку приказују појединачне делове имплементације.
За потпуна упутства за подешавање и примере који могу да се покрену, изаберите
[водич за Python или TypeScript](./code/README.md).

У MCP SDK-у постоје две различите врсте сервера: уобичајени сервер и сервер ниског нивоа. Обично бисте користили уобичајени сервер да бисте му додали функције. Међутим, у неким случајевима желите да се ослоните на сервер ниског нивоа, на пример када вам треба:

- Боља архитектура. Могуће је направити чисту архитектуру и са уобичајеним сервером и са сервером ниског нивоа, али може се тврдити да је то нешто лакше са сервером ниског нивоа.
- Контрола протокола. Сервер ниског нивоа директно излаже типизоване руковаоце захтева
  клијенту. За позиве модела које покреће клијент користите
  [LLM клијенте директних провајдера](../03-llm-client/README.md), а не застареле
  Узорковање. За кориснички унос који није осетљив користите
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Уобичајени сервер у односу на сервер ниског нивоа

Ево како изгледа креирање MCP сервера помоћу уобичајеног сервера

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

Суштина је у томе да изричито додајете сваки алат, ресурс или упит који желите да сервер има. У томе нема ничег лошег.  

### Приступ са сервером ниског нивоа

Код приступа ниског нивоа директно обрађујете методе протокола. За
алате у овом примеру дефинишите два руковаоца:

- Излиставање свих алата. Једна функција би била задужена за све захтеве за излиставање алата.
- руковање позивима свих алата. И овде постоји само једна функција која обрађује позиве алата

Звучи као да би могло бити мање посла, зар не? Дакле, уместо да региструјем алат, треба само да се уверим да је алат наведен када излиставам све алате и да се позове када стигне захтев за позив алата. 

Хајде да погледамо како сада изгледа код:

**Python:** У SDK-у 2.x (`mcp>=2.3.0,<3`), проследите асинхроне руковаоце
`Server` конструктору. Сваки прима контекст захтева и типизоване параметре
и враћа потпун објекат резултата. Вежба приказује
[руковаоц за излиставање](#-3--handle-tool-listing).

Руковалац за излиставање у [TypeScript-у](#-3--handle-tool-listing) налази се у истој
вежби.

Ови руковаоци враћају дефиниције алата. Сваки алат има име и улазну
шему; вежба за Python садржи и опис. Дефиниције могу да
се налазе у посебној фасцикли, на пример:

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

Одлично, наша архитектура сада може да изгледа прилично уредно.

А шта је са позивањем алата? Да ли је идеја иста — један руковалац за позивање алата, без обзира на то који је алат у питању? Да, управо тако. Ево кода за то:

**Python:** Погледајте [руковаоц за позивање](#-4--handle-calling-a-tool) у вежби.
Он бира именовани алат, проверава његове аргументе и враћа резултат алата.

Пример за [TypeScript](#-3--handle-tool-listing) садржи оба руковаоца: он
проналази именовани алат, проверава аргументе и позива његову повратну функцију.

## Побољшавање приступа помоћу валидације

Руковаоци алата морају и да провере аргументе које примају. У овом примеру Python користи
Pydantic, а TypeScript Zod. Идеја је да:

- Преместите логику за креирање функције (алата, ресурса или упита) у њену наменску фасциклу.
- Додате начин за валидацију долазног захтева, на пример захтева за позивање алата.

### Креирање функције

Функције имају различита обавезна поља. Вежба за [алат](#-2--creating-a-tool)
дефинише `add` алат и његову улазну шему. Руковалац у Python-у проверава његове
аргументе помоћу Pydantic-а; грешка у валидацији се пријављује клијенту преко
руковаоца за позивање.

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

Руковалац за позивање у [TypeScript-у](#-3--handle-tool-listing) рашчлањује долазне
аргументе помоћу Zod шеме алата пре позивања његове повратне функције. Тиме се
валидација и логика алата одвајају од руковалаца захтева сервера.

## Вежба: Креирање сервера ниског нивоа

У овој вежби урадићемо следеће:

1. Направићемо сервер ниског нивоа који обрађује излиставање алата и њихово позивање.
1. Имплементираћемо архитектуру на којој можете даље да градите.
1. Додаћемо валидацију како бисмо се уверили да су позиви алата правилно проверени.

### -1- Креирање архитектуре

Прво треба да осмислимо архитектуру која ће нам помоћи да повећавамо обим решења додавањем нових функција. Ево како она изгледа:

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

Сада смо поставили архитектуру која нам омогућава да лако додајемо нове алате у фасциклу tools. Слободно пратите овај образац и додајте подфасцикле за ресурсе и упите.

### -2- Креирање алата

Хајде да видимо како се креира алат. Најпре га треба креирати у његовој *фасцикли tool* на следећи начин:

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

Речник `add` садржи име, опис, улазну шему и руковалац.

Ту је и *schema.py* који се користи за дефинисање улазне шеме нашег алата:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Треба и да попунимо *__init__.py* како бисмо осигурали да се фасцикла tools третира као модул. Поред тога, треба да изложимо и модуле у њој, на следећи начин:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Ову датотеку можемо да допуњујемо како будемо додавали алате.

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

Овде креирамо речник који се састоји од следећих својстава:

- name, име алата.
- rawSchema, Zod шема која ће се користити за валидацију долазних захтева за позивање овог алата.
- inputSchema, JSON шема која се приказује клијентима када излиставају алате.
- callback, користи се за позивање алата.

Датотека `schema.ts` дефинише улазну шему:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Датотека `index.ts` прикупља алате за сервер:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Одлично, хајде да наставимо и обрадимо излиставање алата.

### -3- Обрада излиставања алата

Затим, да бисмо обрадили излиставање алата, треба да подесимо руковалац захтева. Ево шта треба да додамо у датотеку сервера:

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

Овде имплементирамо функцију `handle_list_tools` и касније је прослеђујемо серверу као `on_list_tools=handle_list_tools`. У овој функцији треба да направимо листу алата. Обратите пажњу на то да сваки алат мора да има име, опис и улазну шему (`input_schema` у Python-у, `inputSchema` на жици). `convert_to_json` претвара Pydantic модел у JSON шему; погледајте [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) за њену имплементацију.   

**TypeScript**

Користите `setRequestHandler` са стрингом методе `"tools/list"` да бисте инсталирали руковаоц за излиставање:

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

Одлично, сада смо решили део који се односи на излиставање алата. Хајде да видимо како можемо да их позивамо.

### -4- Обрада позива алата

Да бисмо позвали алат, треба да подесимо још један руковалац захтева, овог пута усмерен на обраду захтева који наводи коју функцију треба позвати и са којим аргументима.

**Python**

Хајде да имплементирамо функцију као што је `handle_call_tool` и проследимо је серверу као `on_call_tool=handle_call_tool`. Унутар те функције треба да издвојимо име алата и његове аргументе, као и да проверимо да ли су аргументи исправни за дати алат. Аргументе можемо да проверимо у овој функцији или касније, у самом алату.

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

Ево шта се дешава:

- Име алата и његови аргументи долазе из параметара захтева, `params.name` а `params.arguments`.

- алат се позива помоћу `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Валидација аргумената се обавља у својству `handler` које указује на функцију; ако валидација не успе, изузетак ће бити подигнут. 

Ето, сада у потпуности разумемо како се алати излиставају и позивају помоћу сервера ниског нивоа.

Погледајте [цео пример](./code/README.md) овде

## Задатак

Додајте алат у фасциклу tools и њен индекс. За ресурсе или упите
додајте и одговарајуће руковаоце и регистрације.

Користите [потпуне примере](./code/README.md) као полазну основу.

## Резиме

У овом поглављу смо видели како функционише приступ са сервером ниског нивоа и како нам може помоћи да направимо добру архитектуру коју можемо даље да надограђујемо. Разговарали смо и о валидацији, а показано вам је и како да користите библиотеке за валидацију да бисте креирали шеме за проверу улаза.

## Проверите своје знање

Зашто треба валидирати аргументе у руковаоцу ниског нивоа? Позивалац може да пошаље неисправан унос;
руковалац мора да га одбије уместо да претпостави да одговара објављеној шеми.

## Шта следи

Вратите се на [путању учења](../README.md#your-learning-path) или истражите
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->