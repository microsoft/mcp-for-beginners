# Utilização avançada do servidor

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Avançado; opcional. **Estimativa de duração:** 60–120 minutos, excluindo a
configuração. **Pré-requisito:** Criar e testar um servidor no
[percurso de aprendizagem principal](../README.md#your-learning-path).

**Percurso opcional:** A partir do [percurso de aprendizagem](../README.md#your-learning-path);
regresse a ele ou explore a
[elicitação MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## O que vai aprender

Comparar o registo de alto nível com os handlers de baixo nível e validar os
argumentos das ferramentas com Pydantic ou Zod.

Os fragmentos de código abaixo ilustram partes individuais da implementação.
Para obter a configuração completa e exemplos executáveis, escolha o guia de
[Python ou TypeScript](./code/README.md).

O SDK MCP disponibiliza dois tipos diferentes de servidores: o servidor normal e o servidor de baixo nível. Normalmente, utilizaria o servidor normal para lhe adicionar funcionalidades. Em alguns casos, porém, poderá querer recorrer ao servidor de baixo nível, por exemplo:

- Melhor arquitetura. É possível criar uma arquitetura limpa tanto com o servidor normal como com um servidor de baixo nível, mas pode argumentar-se que é ligeiramente mais fácil fazê-lo com um servidor de baixo nível.
- Controlo do protocolo. Um servidor de baixo nível expõe diretamente handlers de pedidos tipados
  . Para chamadas de modelos controladas pelo cliente, utilize os clientes LLM de
  [acesso direto ao fornecedor](../03-llm-client/README.md), e não os obsoletos
  Amostragem. Para dados de entrada do utilizador não sensíveis, utilize a
  [elicitação MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Servidor normal vs. servidor de baixo nível

É este o aspeto da criação de um servidor MCP com o servidor normal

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

A questão é que adiciona explicitamente cada ferramenta, recurso ou prompt que pretende que o servidor tenha. Não há nada de errado nisso.  

### Abordagem com servidor de baixo nível

Com a abordagem de baixo nível, trata diretamente os métodos do protocolo. Para as
ferramentas deste exemplo, defina dois handlers:

- Listar todas as ferramentas. Uma função seria responsável por todos os pedidos para listar ferramentas.
- Tratar as chamadas a todas as ferramentas. Também aqui, há apenas uma função a tratar as chamadas a uma ferramenta

Parece que dá menos trabalho, não é? Assim, em vez de registar uma ferramenta, só preciso de garantir que ela aparece quando listo todas as ferramentas e que é chamada quando chega um pedido para chamar uma ferramenta. 

Vejamos agora o aspeto do código:

**Python:** No SDK 2.x (`mcp>=2.3.0,<3`), passe handlers assíncronos ao
`Server` construtor. Cada um recebe um contexto do pedido e parâmetros tipados
e devolve um objeto de resultado completo. O exercício apresenta
[o handler de listagem](#-3--handle-tool-listing).

O handler de listagem em [TypeScript](#-3--handle-tool-listing) surge no mesmo
exercício.

Estes handlers devolvem definições de ferramentas. Cada ferramenta tem um nome e um
esquema de entrada; o exercício de Python também inclui uma descrição. As definições podem
estar numa pasta separada, por exemplo:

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

Ótimo, podemos estruturar a nossa arquitetura de forma bastante organizada.

E quanto a chamar ferramentas? A ideia é a mesma, com um handler para chamar qualquer ferramenta? Sim, exatamente. Eis o código para isso:

**Python:** Consulte [o handler de chamadas](#-4--handle-calling-a-tool) no exercício.
Seleciona a ferramenta com o nome indicado, valida os respetivos argumentos e devolve um resultado de ferramenta.

O exemplo de [TypeScript](#-3--handle-tool-listing) inclui ambos os handlers:
encontra a ferramenta com o nome indicado, valida os argumentos e chama a respetiva função de callback.

## Melhorar a abordagem com validação

Os handlers das ferramentas também têm de validar os argumentos que recebem. Neste exemplo, Python utiliza
Pydantic e TypeScript utiliza Zod. A ideia é:

- Transferir a lógica de criação de uma funcionalidade — (ferramenta, recurso ou prompt —) para a respetiva pasta.
- Adicionar uma forma de validar um pedido recebido, por exemplo, para chamar uma ferramenta.

### Criar uma funcionalidade

As funcionalidades têm campos obrigatórios diferentes. O exercício da [ferramenta](#-2--creating-a-tool)
define uma `add` ferramenta e o respetivo esquema de entrada. O handler de Python valida os
argumentos com Pydantic; o handler de chamadas comunica um erro de validação ao
cliente.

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

O [handler de chamadas de TypeScript](#-3--handle-tool-listing) analisa os
argumentos recebidos com o esquema Zod da ferramenta antes de invocar a respetiva função de callback. Isto
separa a validação e a lógica da ferramenta dos handlers de pedidos do servidor.

## Exercício: Criar um servidor de baixo nível

Neste exercício, vamos fazer o seguinte:

1. Criar um servidor de baixo nível que trate da listagem e da chamada de ferramentas.
1. Implementar uma arquitetura que possa servir de base para evoluções.
1. Adicionar validação para garantir que as chamadas às ferramentas são devidamente validadas.

### -1- Criar uma arquitetura

A primeira questão a resolver é a arquitetura, que nos permitirá escalar à medida que adicionamos funcionalidades. Eis o seu aspeto:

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

Agora temos uma arquitetura que nos permite adicionar facilmente novas ferramentas a uma pasta tools. Se quiser, siga este modelo para adicionar subdiretórios para recursos e prompts.

### -2- Criar uma ferramenta

Vejamos agora o aspeto da criação de uma ferramenta. Primeiro, tem de ser criada no respetivo *subdiretório da ferramenta* , desta forma:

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

O `add` dicionário contém o nome, a descrição, o esquema de entrada e o handler.

Existe também o ficheiro *schema.py* , utilizado para definir o esquema de entrada da ferramenta:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Também temos de preencher o ficheiro *__init__.py* para garantir que o diretório tools é tratado como um módulo. Além disso, temos de expor os módulos que contém, desta forma:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Podemos continuar a acrescentar elementos a este ficheiro à medida que adicionamos ferramentas.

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

Aqui criamos um dicionário composto pelas seguintes propriedades:

- name: o nome da ferramenta.
- rawSchema: o esquema Zod, utilizado para validar os pedidos recebidos para chamar esta ferramenta.
- inputSchema: o esquema JSON apresentado aos clientes quando listam as ferramentas.
- callback: utilizado para invocar a ferramenta.

O ficheiro `schema.ts` define o esquema de entrada:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

O ficheiro `index.ts` reúne as ferramentas do servidor:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Ótimo, vamos agora tratar da listagem das nossas ferramentas.

### -3- Tratar da listagem de ferramentas

Em seguida, para tratar da listagem das ferramentas, temos de configurar um handler de pedidos. Eis o que temos de adicionar ao ficheiro do servidor:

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

Aqui, implementamos a função `handle_list_tools` e, mais tarde, passamo-la ao servidor como `on_list_tools=handle_list_tools`. Nesta função, temos de produzir uma lista de ferramentas. Repare que cada ferramenta tem de ter um nome, uma descrição e um esquema de entrada (`input_schema` em Python, `inputSchema` na comunicação). `convert_to_json` converte o modelo Pydantic num esquema JSON; consulte [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) para ver a respetiva implementação.   

**TypeScript**

Utilize `setRequestHandler` com a cadeia de método `"tools/list"` para instalar o handler de listagem:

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

Ótimo, já resolvemos a parte da listagem de ferramentas. Vejamos agora como podemos chamar ferramentas.

### -4- Tratar da chamada de uma ferramenta

Para chamar uma ferramenta, temos de configurar outro handler de pedidos, desta vez dedicado a tratar um pedido que especifica qual a funcionalidade a chamar e com que argumentos.

**Python**

Vamos implementar uma função como `handle_call_tool` e passá-la ao servidor como `on_call_tool=handle_call_tool`. Nessa função, temos de obter o nome da ferramenta e os respetivos argumentos, e garantir que estes são válidos para a ferramenta em questão. Podemos validar os argumentos nesta função ou mais abaixo, na própria ferramenta.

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

Eis o que acontece:

- O nome da ferramenta e os respetivos argumentos são obtidos a partir dos parâmetros do pedido, `params.name` e `params.arguments`.

- A ferramenta é chamada com `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. A validação dos argumentos ocorre na propriedade `handler` , que aponta para uma função; se a validação falhar, é lançada uma exceção. 

Pronto, agora compreendemos totalmente como listar e chamar ferramentas com um servidor de baixo nível.

Consulte o [exemplo completo](./code/README.md) aqui

## Tarefa

Adicione uma ferramenta ao diretório tools e ao respetivo índice. Para recursos ou prompts,
adicione também os handlers e registos correspondentes.

Utilize os [exemplos completos](./code/README.md) como ponto de partida.

## Resumo

Neste capítulo, vimos como funciona a abordagem de servidor de baixo nível e como esta nos pode ajudar a criar uma arquitetura organizada, que podemos continuar a desenvolver. Também abordámos a validação e mostramos como trabalhar com bibliotecas de validação para criar esquemas de validação de entrada.

## Verifique o que aprendeu

Por que motivo se validam os argumentos num handler de baixo nível? Um chamador pode enviar dados de entrada inválidos;
o handler tem de os rejeitar em vez de presumir que correspondem ao esquema anunciado.

## Próximos passos

Regresse ao [percurso de aprendizagem](../README.md#your-learning-path) ou explore a
[elicitação MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->