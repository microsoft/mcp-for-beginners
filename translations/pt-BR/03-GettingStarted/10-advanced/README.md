# Uso avançado do servidor

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Avançado; opcional. **Estimativa de duração:** 60–120 minutos, sem incluir a
configuração. **Pré-requisito:** Criar e testar um servidor no
[caminho de aprendizagem principal](../README.md#your-learning-path).

**Caminho opcional:** A partir do [caminho de aprendizagem](../README.md#your-learning-path);
depois, retorne a ele ou explore a
[elicitação MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## O que você aprenderá

Compare o registro de alto nível com os manipuladores de baixo nível e valide os
argumentos das ferramentas usando Pydantic ou Zod.

Os trechos de código abaixo ilustram partes individuais da implementação.
Para ver a configuração completa e exemplos executáveis, escolha o guia de
[Python ou TypeScript](./code/README.md).

Há dois tipos diferentes de servidores expostos no SDK MCP: o servidor normal e o servidor de baixo nível. Normalmente, você usaria o servidor normal para adicionar recursos. Em alguns casos, porém, você pode querer recorrer ao servidor de baixo nível, por exemplo:

- Arquitetura melhor. É possível criar uma arquitetura limpa tanto com o servidor normal quanto com um servidor de baixo nível, mas pode-se argumentar que é um pouco mais fácil com um servidor de baixo nível.
- Controle do protocolo. Um servidor de baixo nível expõe manipuladores de solicitação tipados
  diretamente. Para chamadas de modelo controladas pelo cliente, use os clientes LLM de
  [provedores diretos](../03-llm-client/README.md), não os obsoletos
  Amostragem. Para entradas de usuário não confidenciais, use a
  [elicitação MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Servidor normal vs. servidor de baixo nível

Veja como é a criação de um servidor MCP com o servidor normal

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

A questão é que você adiciona explicitamente cada ferramenta, recurso ou prompt que deseja que o servidor tenha. Não há nada de errado nisso.  

### Abordagem com servidor de baixo nível

Com a abordagem de baixo nível, você lida diretamente com os métodos do protocolo. Para as
ferramentas neste exemplo, defina dois manipuladores:

- Listar todas as ferramentas. Uma função seria responsável por todas as solicitações para listar ferramentas.
- Lidar com chamadas a todas as ferramentas. Aqui também há apenas uma função que trata as chamadas de uma ferramenta.

Parece que dá menos trabalho, certo? Então, em vez de registrar uma ferramenta, só preciso garantir que ela seja listada quando eu listar todas as ferramentas e que seja chamada quando houver uma solicitação para chamá-la. 

Vamos ver como fica o código agora:

**Python:** No SDK 2.x (`mcp>=2.3.0,<3`), passe manipuladores assíncronos ao
`Server` construtor. Cada um recebe um contexto de solicitação e parâmetros tipados
e retorna um objeto de resultado completo. O exercício mostra o
[manipulador de listagem](#-3--handle-tool-listing).

O [manipulador de listagem do TypeScript](#-3--handle-tool-listing) aparece no mesmo
exercício.

Esses manipuladores retornam definições de ferramentas. Cada ferramenta tem um nome e um
esquema de entrada; o exercício de Python também inclui uma descrição. As definições podem
ficar em uma pasta separada, por exemplo:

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

Ótimo, nossa arquitetura pode ficar bem organizada.

E quanto a chamar ferramentas? A ideia é a mesma, um manipulador para chamar qualquer ferramenta? Sim, exatamente. Veja o código:

**Python:** Veja [o manipulador de chamadas](#-4--handle-calling-a-tool) no exercício.
Ele seleciona a ferramenta pelo nome, valida os argumentos e retorna um resultado da ferramenta.

O [exemplo de TypeScript](#-3--handle-tool-listing) inclui os dois manipuladores: ele
encontra a ferramenta pelo nome, valida os argumentos e chama o callback dela.

## Aprimorando a abordagem com validação

Os manipuladores de ferramentas também precisam validar os argumentos que recebem. Neste exemplo, o Python usa
Pydantic, e o TypeScript usa Zod. A ideia é:

- Mover a lógica para criar um recurso — (ferramenta, recurso ou prompt —) para a pasta correspondente.
- Adicionar uma forma de validar uma solicitação recebida, por exemplo, para chamar uma ferramenta.

### Criar um recurso

Os recursos têm campos obrigatórios diferentes. O [exercício de ferramenta](#-2--creating-a-tool)
define uma `add` ferramenta e seu esquema de entrada. O manipulador de Python valida seus
argumentos com Pydantic; um erro de validação é informado ao cliente pelo
manipulador de chamadas.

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

O [manipulador de chamadas do TypeScript](#-3--handle-tool-listing) analisa os
argumentos recebidos com o esquema Zod da ferramenta antes de invocar o callback. Isso
separa a validação e a lógica da ferramenta dos manipuladores de solicitação do servidor.

## Exercício: criar um servidor de baixo nível

Neste exercício, faremos o seguinte:

1. Criar um servidor de baixo nível que lide com a listagem e a chamada de ferramentas.
1. Implementar uma arquitetura que possa servir de base para futuras expansões.
1. Adicionar validação para garantir que as chamadas às ferramentas sejam devidamente validadas.

### -1- Criar uma arquitetura

A primeira coisa a resolver é uma arquitetura que nos ajude a escalar à medida que adicionamos mais recursos. Veja como ela fica:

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

Agora configuramos uma arquitetura que facilita adicionar novas ferramentas a uma pasta tools. Sinta-se à vontade para seguir esse modelo e adicionar subdiretórios para recursos e prompts.

### -2- Criar uma ferramenta

Vamos ver como criar uma ferramenta. Primeiro, ela precisa ser criada em seu *subdiretório de ferramentas* da seguinte forma:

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

O `add` dicionário contém o nome, a descrição, o esquema de entrada e o manipulador.

Também há o arquivo *schema.py* que é usado para definir o esquema de entrada da nossa ferramenta:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Também precisamos preencher *__init__.py* para garantir que o diretório tools seja tratado como um módulo. Além disso, precisamos expor os módulos contidos nele, da seguinte forma:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Podemos continuar adicionando itens a este arquivo à medida que criamos mais ferramentas.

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

Aqui criamos um dicionário composto por propriedades:

- name, o nome da ferramenta.
- rawSchema, o esquema Zod, que será usado para validar as solicitações recebidas para chamar esta ferramenta.
- inputSchema, o esquema JSON anunciado aos clientes quando listam as ferramentas.
- callback, usado para invocar a ferramenta.

O arquivo `schema.ts` define o esquema de entrada:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

O arquivo `index.ts` reúne as ferramentas do servidor:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Ótimo, vamos agora cuidar da listagem das ferramentas.

### -3- Lidar com a listagem de ferramentas

Em seguida, para lidar com a listagem das ferramentas, precisamos configurar um manipulador de solicitação. Veja o que precisamos adicionar ao arquivo do servidor:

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

Aqui, implementamos a função `handle_list_tools` e depois a passamos ao servidor como `on_list_tools=handle_list_tools`. Nesta função, precisamos produzir uma lista de ferramentas. Observe que cada ferramenta precisa ter um nome, uma descrição e um esquema de entrada (`input_schema` em Python, `inputSchema` no transporte). `convert_to_json` converte o modelo Pydantic em um esquema JSON; veja [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) para conferir a implementação.   

**TypeScript**

Use `setRequestHandler` com a string de método `"tools/list"` para instalar o manipulador de listagem:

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

Ótimo, agora resolvemos a parte de listar ferramentas. Vamos ver como chamar ferramentas.

### -4- Lidar com a chamada de uma ferramenta

Para chamar uma ferramenta, precisamos configurar outro manipulador de solicitação, desta vez voltado a lidar com uma solicitação que especifica qual recurso chamar e com quais argumentos.

**Python**

Vamos implementar uma função como `handle_call_tool` e passá-la ao servidor como `on_call_tool=handle_call_tool`. Dentro dessa função, precisamos extrair o nome da ferramenta e seus argumentos, além de garantir que os argumentos sejam válidos para a ferramenta em questão. Podemos validar os argumentos nesta função ou mais adiante, na própria ferramenta.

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

Veja o que acontece:

- O nome da ferramenta e seus argumentos vêm dos parâmetros da solicitação, `params.name` e `params.arguments`.

- A ferramenta é chamada com `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. A validação dos argumentos acontece na propriedade `handler` , que aponta para uma função; se a validação falhar, uma exceção será gerada. 

Pronto, agora entendemos completamente como listar e chamar ferramentas usando um servidor de baixo nível.

Veja o [exemplo completo](./code/README.md) aqui

## Atividade

Adicione uma ferramenta ao diretório tools e ao índice correspondente. Para recursos ou prompts,
adicione também os manipuladores e registros correspondentes.

Use os [exemplos completos](./code/README.md) como ponto de partida.

## Resumo

Neste capítulo, vimos como funciona a abordagem de servidor de baixo nível e como ela pode nos ajudar a criar uma arquitetura organizada, que podemos continuar expandindo. Também discutimos validação, e você viu como trabalhar com bibliotecas de validação para criar esquemas de validação de entrada.

## Verifique sua compreensão

Por que validar os argumentos em um manipulador de baixo nível? Um solicitante pode enviar uma entrada inválida;
o manipulador precisa rejeitá-la, em vez de presumir que ela corresponde ao esquema anunciado.

## Próximos passos

Volte ao [caminho de aprendizagem](../README.md#your-learning-path) ou explore a
[elicitação MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->