# 고급 서버 사용법

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 고급; 선택 사항. **예상 소요 시간:** 60~120분, 제외
설정 시간. **선수 조건:** 다음에서 서버를 빌드하고 테스트하기
[핵심 학습 경로](../README.md#your-learning-path).

**선택 경로:** 에서 [학습 경로](../README.md#your-learning-path);
그런 다음 돌아오거나 살펴보세요
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## 학습 내용

상위 수준 등록과 저수준 핸들러를 비교하고 도구
인수를 Pydantic 또는 Zod로 검증합니다.

아래 코드 조각은 구현의 개별 부분을 보여 줍니다.
완전한 설정 및 실행 가능한 예제를 보려면
[Python 또는 TypeScript 가이드](./code/README.md).

MCP SDK에는 서로 다른 두 가지 서버 유형, 즉 일반 서버와 저수준 서버가 있습니다. 일반적으로는 기능을 추가할 때 일반 서버를 사용합니다. 하지만 다음과 같은 경우에는 저수준 서버를 사용하는 편이 좋습니다:

- 더 나은 아키텍처. 일반 서버와 저수준 서버를 함께 사용해 깔끔한 아키텍처를 만들 수도 있지만, 저수준 서버를 사용하면 조금 더 쉽다고 볼 수 있습니다.
- 프로토콜 제어. 저수준 서버는 형식이 지정된 요청 핸들러를
  직접 노출합니다. 클라이언트가 소유한 모델 호출에는
  [직접 제공자 LLM 클라이언트](../03-llm-client/README.md)를 사용하고, 더 이상 사용되지 않는
  Sampling은 사용하지 마세요. 민감하지 않은 사용자 입력에는
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## 일반 서버와 저수준 서버 비교

일반 서버를 사용해 MCP 서버를 생성하는 방법은 다음과 같습니다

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

요점은 서버에 추가하려는 각 도구, 리소스 또는 프롬프트를 명시적으로 추가한다는 것입니다. 물론 이것도 괜찮습니다.  

### 저수준 서버 접근 방식

저수준 접근 방식에서는 프로토콜 메서드를 직접 처리합니다. 이 예제의
도구에는 두 개의 핸들러를 정의합니다:

- 모든 도구 목록 조회. 도구 목록을 조회하려는 모든 요청을 하나의 함수가 처리합니다.
- 모든 도구 호출 처리. 여기서도 도구 호출을 처리하는 함수는 하나뿐입니다

그러면 작업이 더 적을 것 같죠? 도구를 등록하는 대신, 모든 도구를 나열할 때 해당 도구가 목록에 포함되도록 하고 도구 호출 요청이 들어올 때 호출되도록 하면 되니까요. 

코드가 어떻게 바뀌었는지 살펴보겠습니다:

**Python:** SDK 2.x에서는 (`mcp>=2.3.0,<3`)비동기 핸들러를
`Server` 생성자에 전달합니다. 각 핸들러는 요청 컨텍스트와 형식이 지정된 매개변수를 받고
완전한 결과 객체를 반환합니다. 연습에서는
[목록 조회 핸들러](#-3--handle-tool-listing).

을 보여 줍니다. [TypeScript의 목록 조회 핸들러](#-3--handle-tool-listing) 도 같은
연습에 나옵니다.

이 핸들러는 도구 정의를 반환합니다. 각 도구에는 이름과 입력
스키마가 있으며, Python 연습에는 설명도 포함되어 있습니다. 정의는
예를 들어 다음과 같이 별도의 폴더에 둘 수 있습니다:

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

좋습니다. 아키텍처를 꽤 깔끔하게 구성할 수 있겠네요.

도구 호출은 어떨까요? 도구 종류에 관계없이 하나의 핸들러가 호출을 처리하는 것도 같은 개념일까요? 네, 맞습니다. 코드는 다음과 같습니다:

**Python:** 연습의 [호출 핸들러](#-4--handle-calling-a-tool) 를 참조하세요.
이 핸들러는 이름이 지정된 도구를 선택하고 인수를 검증한 다음 도구 결과를 반환합니다.

다음 [TypeScript 예제](#-3--handle-tool-listing) 에는 두 핸들러가 모두 포함되어 있습니다. 이 예제는
이름이 지정된 도구를 찾아 인수를 검증하고 콜백을 호출합니다.

## 검증을 통한 접근 방식 개선

도구 핸들러는 전달받은 인수도 검증해야 합니다. 이 예제에서는 Python이
Pydantic을, TypeScript가 Zod를 사용합니다. 방법은 다음과 같습니다:

- 기능을 만드는 로직을 (도구, 리소스 또는 프롬프트) 전용 폴더로 옮깁니다.
- 예를 들어 도구 호출을 요청하는 수신 요청을 검증하는 방법을 추가합니다.

### 기능 만들기

기능마다 필요한 필드가 다릅니다. [도구 연습](#-2--creating-a-tool)
에서는 `add` 도구와 해당 입력 스키마를 정의합니다. Python 핸들러는
Pydantic으로 인수를 검증하며, 검증 오류는
호출 핸들러를 통해 클라이언트에 보고됩니다.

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

다음 [TypeScript 호출 핸들러](#-3--handle-tool-listing) 는 콜백을 호출하기 전에 수신된
인수를 도구의 Zod 스키마로 파싱합니다. 이렇게 하면
검증 및 도구 로직이 서버의 요청 핸들러와 분리됩니다.

## 연습: 저수준 서버 만들기

이 연습에서는 다음을 수행합니다:

1. 도구 목록 조회와 도구 호출을 처리하는 저수준 서버를 만듭니다.
1. 확장 가능한 아키텍처를 구현합니다.
1. 도구 호출이 올바르게 검증되도록 검증을 추가합니다.

### -1- 아키텍처 만들기

먼저 해결해야 할 것은 기능을 더 추가해도 확장할 수 있는 아키텍처입니다. 구조는 다음과 같습니다:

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

이제 tools 폴더에 새 도구를 쉽게 추가할 수 있는 아키텍처를 설정했습니다. 이를 참고해 리소스와 프롬프트용 하위 디렉터리도 추가해 보세요.

### -2- 도구 만들기

이제 도구를 만드는 방법을 살펴보겠습니다. 먼저 도구를 해당 <em>도구</em> 하위 디렉터리에 다음과 같이 만들어야 합니다:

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

이 `add` 딕셔너리에는 이름, 설명, 입력 스키마, 핸들러가 포함됩니다.

또한 *schema.py* 도구에서 사용할 입력 스키마를 정의하는 파일도 있습니다:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

또한 *__init__.py* 를 채워 tools 디렉터리가 모듈로 취급되도록 해야 합니다. 그리고 다음과 같이 내부 모듈을 노출해야 합니다:

```python
from .add import add

tools = {
  add["name"] : add
}
```

도구를 추가할 때 이 파일에 계속 추가하면 됩니다.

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

여기서는 다음 속성으로 구성된 딕셔너리를 만듭니다:

- name: 도구의 이름입니다.
- rawSchema: 수신된 도구 호출 요청을 검증하는 데 사용할 Zod 스키마입니다.
- inputSchema: 클라이언트가 도구 목록을 조회할 때 표시되는 JSON 스키마입니다.
- callback: 도구를 호출하는 데 사용됩니다.

다음 `schema.ts` 파일에서 입력 스키마를 정의합니다:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

다음 `index.ts` 파일에서 서버용 도구를 모읍니다:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

좋습니다. 이제 도구 목록 조회를 처리하는 방법을 살펴보겠습니다.

### -3- 도구 목록 조회 처리

다음으로 도구 목록 조회를 처리하려면 요청 핸들러를 설정해야 합니다. 서버 파일에 다음을 추가하면 됩니다:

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

여기서 함수를 구현한 다음 `handle_list_tools` 나중에 서버에 `on_list_tools=handle_list_tools`로 전달합니다. 이 함수에서는 도구 목록을 만들어야 합니다. 각 도구에는 이름, 설명, 입력 스키마가 있어야 한다는 점에 유의하세요 (`input_schema` Python에서는, `inputSchema` 전송 시). `convert_to_json` Pydantic 모델을 JSON 스키마로 변환합니다. 구현은 [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) 에서 확인할 수 있습니다.   

**TypeScript**

다음과 함께 `setRequestHandler` 메서드 문자열을 사용해 `"tools/list"` 목록 조회 핸들러를 설치합니다:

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

좋습니다. 이제 도구 목록 조회를 구현했으니, 다음으로 도구 호출 방법을 살펴보겠습니다.

### -4- 도구 호출 처리

도구를 호출하려면 또 다른 요청 핸들러를 설정해야 합니다. 이번에는 어떤 기능을 어떤 인수로 호출할지 지정하는 요청을 처리합니다.

**Python**

다음과 같은 함수를 구현해 `handle_call_tool` 서버에 `on_call_tool=handle_call_tool`로 전달합니다. 이 함수에서는 도구 이름과 인수를 파싱하고 해당 도구에 유효한 인수인지 확인해야 합니다. 이 함수 안에서 인수를 검증하거나 실제 도구 쪽으로 넘겨 검증할 수 있습니다.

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

작동 방식은 다음과 같습니다:

- 도구 이름과 인수는 요청 매개변수에서 가져오며, `params.name` 그리고 `params.arguments`.

- 도구는 `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`로 호출됩니다. 인수 검증은 함수가 가리키는 `handler` 속성에서 이루어지며, 검증에 실패하면 예외가 발생합니다. 

이제 저수준 서버를 사용해 도구를 나열하고 호출하는 방법을 모두 살펴봤습니다.

여기에서 [전체 예제](./code/README.md) 를 확인하세요

## 과제

tools 디렉터리에 도구를 추가하고 인덱스에도 등록하세요. 리소스나 프롬프트의 경우에는
해당 핸들러와 등록도 추가하세요.

다음을 [완전한 예제](./code/README.md) 의 시작점으로 사용하세요.

## 요약

이 장에서는 저수준 서버 접근 방식이 어떻게 작동하는지, 그리고 이를 통해 계속 확장할 수 있는 깔끔한 아키텍처를 어떻게 만들 수 있는지 살펴봤습니다. 또한 검증에 관해 논의하고 입력 검증 스키마를 만들 때 검증 라이브러리를 사용하는 방법도 알아봤습니다.

## 이해도 확인

저수준 핸들러에서 인수를 검증해야 하는 이유는 무엇인가요? 호출자가 잘못된 입력을 보낼 수 있으므로,
핸들러는 입력이 표시된 스키마와 일치한다고 가정하지 말고 잘못된 입력을 거부해야 합니다.

## 다음 단계

다음으로 돌아가거나 [학습 경로](../README.md#your-learning-path) 를 살펴보거나
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->