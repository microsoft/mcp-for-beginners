# サーバーの高度な使い方

このレッスンの対象は [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 上級（任意）。 **所要時間の目安:** 60～120分（
セットアップを除く）。 **前提条件:** 「
[コア学習パス](../README.md#your-learning-path).

**任意の学習パス:** こちらの [学習パス](../README.md#your-learning-path);
に戻るか、または次の内容を学びます：
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## 学習内容

高レベルの登録と低レベルのハンドラーを比較し、ツールの引数を
PydanticまたはZodで検証する方法を学びます。

以下のコード断片は、実装の個々の部分を示しています。
セットアップ全体と実行可能な例については、
[PythonまたはTypeScriptのガイド](./code/README.md).

MCP SDKが公開するサーバーには、通常のサーバーと低レベルサーバーの2種類があります。通常は、通常のサーバーに機能を追加して使います。ただし、次のような場合には低レベルサーバーを利用したいことがあります。

- アーキテクチャの改善。通常のサーバーと低レベルサーバーを組み合わせて、すっきりしたアーキテクチャを作ることもできますが、低レベルサーバーのほうが少し簡単だと言えるでしょう。
- プロトコルの制御。低レベルサーバーでは、型付きリクエストハンドラーを
  直接扱えます。クライアント側が所有するモデル呼び出しには、非推奨の
  [直接プロバイダーを利用するLLMクライアント](../03-llm-client/README.md)ではなく、
  サンプリング。機密性のないユーザー入力には、
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## 通常のサーバーと低レベルサーバーの比較

通常のサーバーでMCPサーバーを作成すると、次のようになります。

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

要点は、サーバーに持たせたいツール、リソース、プロンプトをそれぞれ明示的に追加することです。これはこれで問題ありません。  

### 低レベルサーバーのアプローチ

低レベルのアプローチでは、プロトコルメソッドを直接処理します。この例の
ツールについては、2つのハンドラーを定義します。

- すべてのツールの一覧表示。ツール一覧表示の要求をすべて処理する関数を1つ用意します。
- すべてのツール呼び出しの処理。ここでも、ツール呼び出しを処理する関数は1つだけです。

こちらのほうが手間が少なそうですよね？ツールを登録する代わりに、すべてのツールを一覧表示するときにそのツールも一覧に含め、ツール呼び出しのリクエストが来たら呼び出されるようにすればよいだけです。 

コードがどのようになるか見てみましょう。

**Python:** SDK 2.xでは、 (`mcp>=2.3.0,<3`)非同期ハンドラーを
`Server` コンストラクターに渡します。それぞれがリクエストコンテキストと型付きパラメーターを受け取り、
完全な結果オブジェクトを返します。この演習では、
[一覧表示ハンドラー](#-3--handle-tool-listing).

を示します。 [TypeScriptの一覧表示ハンドラー](#-3--handle-tool-listing) も同じ
演習に含まれています。

これらのハンドラーはツール定義を返します。各ツールには名前と入力
スキーマがあり、Pythonの演習では説明も含まれています。定義は、たとえば次のように
別のフォルダーに置くことができます。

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

これで、アーキテクチャをかなりすっきりした形にできます。

ツールの呼び出しも同じ考え方で、どのツールでも呼び出すハンドラーは1つなのでしょうか？はい、そのとおりです。コードを見てみましょう。

**Python:** 演習の [呼び出しハンドラー](#-4--handle-calling-a-tool) を参照してください。
指定されたツールを選択し、引数を検証して、ツールの結果を返します。

TypeScriptの [例](#-3--handle-tool-listing) には両方のハンドラーが含まれており、
指定されたツールを見つけ、引数を検証して、そのコールバックを呼び出します。

## 検証によるアプローチの改善

ツールハンドラーは、受け取った引数も検証する必要があります。この例ではPythonで
Pydanticを、TypeScriptでZodを使っています。基本的な考え方は次のとおりです。

- 機能を作成するロジックを (ツール、リソース、プロンプトの) 専用フォルダーに移動する。
- たとえばツールの呼び出しなど、受信したリクエストを検証する方法を追加する。

### 機能を作成する

機能ごとに必須フィールドは異なります。 [ツールの演習](#-2--creating-a-tool)
では、 `add` ツールとその入力スキーマを定義します。Pythonのハンドラーは引数を
Pydanticで検証し、検証エラーは
呼び出しハンドラーによってクライアントに報告されます。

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

TypeScriptの [呼び出しハンドラー](#-3--handle-tool-listing) は、コールバックを実行する前に、ツールのZodスキーマを使って受信した
引数を解析します。これにより、検証とツールのロジックがサーバーの
リクエストハンドラーから分離されます。

## 演習：低レベルサーバーの作成

この演習では、次のことを行います。

1. ツールの一覧表示と呼び出しを処理する低レベルサーバーを作成する。
1. 拡張可能なアーキテクチャを実装する。
1. ツール呼び出しが適切に検証されるよう、検証処理を追加する。

### -1- アーキテクチャを作成する

まず、機能を追加しても拡張できるアーキテクチャを整えます。次のような構成です。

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

これで、toolsフォルダーに新しいツールを簡単に追加できるアーキテクチャが整いました。この構成に沿って、resourcesやpromptsのサブディレクトリを追加してもかまいません。

### -2- ツールを作成する

次に、ツールの作成方法を見てみましょう。まず、ツール専用の *tool* サブディレクトリに作成します。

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

この `add` ディクショナリには、名前、説明、入力スキーマ、ハンドラーが含まれます。

また、ツールで使う入力スキーマを定義する *schema.py* もあります。

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

さらに、 *__init__.py* を用意して、toolsディレクトリがモジュールとして扱われるようにする必要があります。加えて、次のようにその中のモジュールを公開します。

```python
from .add import add

tools = {
  add["name"] : add
}
```

ツールを追加するたびに、このファイルに追記できます。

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

ここでは、次のプロパティで構成されるディクショナリを作成します。

- name：ツールの名前。
- rawSchema：Zodスキーマ。ツール呼び出しの受信リクエストを検証するために使います。
- inputSchema：クライアントがツール一覧を取得するときに通知されるJSONスキーマ。
- callback：ツールの呼び出しに使います。

この `schema.ts` ファイルで入力スキーマを定義します。

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

この `index.ts` ファイルでサーバーのツールをまとめます。

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

それでは次に、ツール一覧の処理に進みましょう。

### -3- ツール一覧を処理する

次に、ツール一覧を処理するリクエストハンドラーを設定します。サーバーファイルに追加する内容は次のとおりです。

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

ここでは、関数を実装し、 `handle_list_tools` 後で `on_list_tools=handle_list_tools`としてサーバーに渡します。この関数では、ツールの一覧を生成します。各ツールには、名前、説明、入力スキーマが必要です。 (`input_schema` Pythonでは、 `inputSchema` 通信時に). `convert_to_json` PydanticモデルがJSONスキーマに変換されます。実装については [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) を参照してください。   

**TypeScript**

を使い、メソッド文字列 `setRequestHandler` を指定して `"tools/list"` 一覧表示ハンドラーを登録します。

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

これでツール一覧表示の処理ができました。次に、ツールを呼び出す方法を見てみましょう。

### -4- ツール呼び出しを処理する

ツールを呼び出すには、どの機能をどの引数で呼び出すかを指定したリクエストを処理する、別のリクエストハンドラーを設定する必要があります。

**Python**

のような関数を実装し、 `handle_call_tool` としてサーバーに渡します。この関数内で、ツール名とその引数を取り出し、対象のツールに対して引数が有効であることを確認します。引数の検証はこの関数内でも、実際のツール側でも行えます。 `on_call_tool=handle_call_tool`処理の流れは次のとおりです。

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

次のように処理されます。

- ツール名と引数はリクエストのパラメーターから取得し、 `params.name` さらに `params.arguments`.

- ツールは `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`を使って呼び出されます。引数の検証は、その関数を参照する `handler` プロパティ内で行われます。検証に失敗すると、例外が発生します。 

これで、低レベルサーバーを使ったツールの一覧表示と呼び出しについて一通り理解できました。

こちらの [完全な例](./code/README.md) を参照してください。

## 課題

toolsディレクトリとそのインデックスにツールを追加してください。リソースやプロンプトの場合は、
対応するハンドラーと登録も追加してください。

まずは [完全な例](./code/README.md) を参考にしてください。

## まとめ

この章では、低レベルサーバーのアプローチの仕組みと、それを活用して拡張し続けられる整ったアーキテクチャを作る方法を学びました。また、検証について説明し、入力検証用のスキーマを作成するために検証ライブラリを使う方法を紹介しました。

## 理解度チェック

低レベルハンドラーで引数を検証するのはなぜですか？呼び出し元が無効な入力を送る可能性があるため、
ハンドラーは、通知済みのスキーマに一致すると決めつけず、無効な入力を拒否しなければなりません。

## 次のステップ

「 [学習パス](../README.md#your-learning-path) に戻るか、
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->