# Criando um cliente com LLM

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Iniciante. **Estimativa de planejamento:** 45–90 minutos, sem incluir a configuração
e o provisionamento do serviço. **Pré-requisito:** [Criar um cliente](../02-client/README.md).
Alguns exemplos exigem um serviço de modelo externo e credenciais.

**Trilha:** [Anterior: Criar um cliente](../02-client/README.md) |
[Próxima: VS Code](../04-vscode/README.md).

> [!NOTE]
> Os exemplos de cliente em Java se conectam por HTTP com streaming em
> `http://127.0.0.1:8080/mcp`. O servidor de calculadora em Java negocia MCP
> `2026-07-28` por meio da descoberta moderna, sem fallback legado.

Até agora, você criou um servidor e um cliente que o chama diretamente. Nesta
lição, você adicionará um modelo de linguagem grande (LLM) ao cliente. O modelo pode
interpretar uma solicitação em linguagem natural e sugerir uma ferramenta MCP; o cliente
então envia essa chamada de ferramenta ao servidor. Revise as chamadas de ferramentas antes de permitir
operações com efeitos colaterais. As soluções em Python, TypeScript, .NET, Java e Rust
solicitam aprovação. Use apenas ferramentas confiáveis e não destrutivas neste exercício.
Os trechos didáticos abaixo nem sempre incluem essas verificações de aprovação; use as
soluções completas vinculadas em vez de copiar um trecho sem proteção.
Prompts, definições de ferramentas e, em alguns exemplos, resultados de ferramentas são enviados ao
provedor do modelo. Não use dados confidenciais e verifique os termos e custos.

## Visão geral

Aprenda como um cliente disponibiliza as ferramentas do servidor para um modelo e trata uma
chamada de ferramenta sugerida.

## Objetivos de aprendizagem

Ao final desta lição, você será capaz de:

- Criar um cliente com um LLM.
- Interagir perfeitamente com um servidor MCP usando um LLM.
- Oferecer uma melhor experiência ao usuário final no lado do cliente.

## Abordagem

Veja como o cliente interagirá com o servidor:

1. Conectar-se ao servidor e listar suas ferramentas e os esquemas de entrada delas.
1. Enviar uma solicitação do usuário e as definições das ferramentas ao modelo.
1. Se o modelo sugerir uma chamada de ferramenta, enviá-la ao servidor.
1. Inspecionar o resultado retornado pelo servidor.

## Exercício: Criando um cliente com um LLM

Neste exercício, aprenderemos a adicionar um LLM ao nosso cliente.
Escolha uma linguagem e siga o guia de solução vinculado para ver as dependências,
os comandos, o comportamento esperado e a solução de problemas. Os trechos ilustram
cada etapa; nem todos são programas independentes.

### Configure seu provedor de modelo

Os exemplos em TypeScript, .NET e Rust usam o Microsoft Foundry. O
[exemplo em Python](./solution/python/README.md) usa um provedor compatível com OpenAI,
e o exemplo em Java abaixo usa o MiniMax. Configure apenas o
provedor necessário para a linguagem escolhida.

Para TypeScript, .NET ou Rust, crie um recurso do Microsoft Foundry,
implante um modelo ativo, como `gpt-5.1`, e defina estas variáveis de ambiente:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Use o nome da implantação nas chamadas à API. Ele pode ser diferente do nome
do modelo subjacente. Consulte o
[cronograma de descontinuação de modelos do Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
antes de escolher um modelo.

O GitHub Models foi desativado em 30 de julho de 2026.

### -1- Conectar-se ao servidor

Vamos primeiro criar nosso cliente:

#### TypeScript

Use a [solução executável em TypeScript](solution/typescript/README.md) com Node.js 26.14.0. Ela usa `@modelcontextprotocol/client@2.4.0` e fixa a descoberta moderna:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Use o [guia da solução em Python](./solution/python/README.md) para instalar
as dependências, configurar o provedor e executar o cliente completo.

```python
from mcp.types import DiscoverResult
import asyncio
from pathlib import Path
import sys
from mcp import Client, StdioServerParameters

async def main() -> None:
    parameters = StdioServerParameters(
        command=sys.executable, args=[str(Path(__file__).with_name("server.py"))],
    )
    async with Client(parameters, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        print(discovery.supported_versions)

if __name__ == "__main__":
    asyncio.run(main())
```

No código anterior, nós:

- Importamos as bibliotecas necessárias para MCP
- Criamos um cliente

#### .NET

Use o [guia da solução em .NET](./solution/dotnet/README.md) para compilar o
servidor e o cliente antes de executar o exemplo.

```csharp
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;
using System.Text.Json;

var endpoint = Environment.GetEnvironmentVariable("AZURE_OPENAI_ENDPOINT");
var apiKey = Environment.GetEnvironmentVariable("AZURE_OPENAI_API_KEY");
var deployment = Environment.GetEnvironmentVariable("AZURE_OPENAI_DEPLOYMENT") ?? "gpt-5.1";
if (string.IsNullOrWhiteSpace(endpoint) || string.IsNullOrWhiteSpace(apiKey))
{
    Console.WriteLine("Please set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY.");
    return;
}

var client = new ChatClient(
    model: deployment,
    credential: new ApiKeyCredential(apiKey),
    options: new OpenAIClientOptions
    {
        Endpoint = new Uri($"{endpoint.TrimEnd('/')}/openai/v1/")
    });

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../../../02-client/solution/server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });
```

#### Java

Inicie o servidor de calculadora conforme descrito no
[guia da solução em Java](./solution/java/README.md).

Primeiro, você precisará adicionar as dependências do LangChain4j ao seu `pom.xml` arquivo. Adicione estas dependências para habilitar a integração com MCP e a API MiniMax compatível com OpenAI:

```xml
<properties>
    <java.version>25</java.version>
    <langchain4j.version>1.24.1</langchain4j.version>
</properties>

<!-- The LangChain4j BOM pins every LangChain4j module to the matching release -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependencies>
    <!-- LangChain4j MCP Integration (the BOM selects the matching version) -->
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-mcp</artifactId>
    </dependency>

    <!-- OpenAI Official API Client (the BOM selects the matching version) -->
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-open-ai-official</artifactId>
    </dependency>

    <!-- Spring Boot Starter (optional, for production apps) -->
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-actuator</artifactId>
    </dependency>
</dependencies>
```

Defina sua chave de API do MiniMax e, opcionalmente, o endpoint e o modelo.
O modelo padrão é `MiniMax-M3.1-Flash`; use `MiniMax-M3` para o outro modelo
atual. Valores legados explícitos ou personalizados `MINIMAX_MODEL_ID` são repassados
sem alterações; a disponibilidade depende do endpoint. Se `OPENAI_BASE_URL`
não estiver definido, `MINIMAX_REGION` dá suporte a `global_en` e `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Para selecionar o endpoint por região, em vez disso, omita `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Em seguida, crie sua classe de cliente Java:

```java
import dev.langchain4j.mcp.McpToolProvider;
import dev.langchain4j.mcp.client.DefaultMcpClient;
import dev.langchain4j.mcp.client.McpClient;
import dev.langchain4j.mcp.client.transport.McpTransport;
import dev.langchain4j.mcp.client.transport.http.StreamableHttpMcpTransport;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.openaiofficial.OpenAiOfficialChatModel;
import dev.langchain4j.service.AiServices;
import dev.langchain4j.service.tool.ToolProvider;

import java.time.Duration;
import java.util.List;
import java.util.Map;
import java.util.TreeSet;

public class LangChain4jClient {

    private static final String DEFAULT_BASE_URL = "https://api.minimax.io/v1";
    private static final String DEFAULT_MODEL_ID = "MiniMax-M3.1-Flash";
    private static final Map<String, String> REGIONAL_BASE_URLS = Map.of(
            "global_en", "https://api.minimax.io/v1",
            "cn_zh", "https://api.minimaxi.com/v1");

    public static void main(String[] args) throws Exception {
        ChatModel model = OpenAiOfficialChatModel.builder()
                .baseUrl(resolveBaseUrl())
                .apiKey(requireEnv("OPENAI_API_KEY"))
                .timeout(Duration.ofSeconds(60))
                .modelName(resolveModelName())
                .build();

        // Create MCP transport for connecting to server
        McpTransport transport = StreamableHttpMcpTransport.builder()
                .url("http://127.0.0.1:8080/mcp")
                .timeout(Duration.ofSeconds(60))
                .build();

        // Create MCP client
        McpClient mcpClient = new DefaultMcpClient.Builder()
                .protocolVersion("2026-07-28")
                .subscribeToToolListChanges(false)
                .transport(transport)
                .build();
    }

    private static String resolveBaseUrl() {
        String baseUrl = System.getenv("OPENAI_BASE_URL");
        if (baseUrl != null && !baseUrl.isBlank()) {
            return baseUrl;
        }

        String region = System.getenv("MINIMAX_REGION");
        if (region == null || region.isBlank()) {
            return DEFAULT_BASE_URL;
        }

        String regionalBaseUrl = REGIONAL_BASE_URLS.get(region);
        if (regionalBaseUrl == null) {
            throw new IllegalArgumentException("Unsupported MINIMAX_REGION value: " + region
                    + ". Supported values: " + new TreeSet<>(REGIONAL_BASE_URLS.keySet()));
        }
        return regionalBaseUrl;
    }

    private static String resolveModelName() {
        String modelId = System.getenv("MINIMAX_MODEL_ID");
        if (modelId == null || modelId.isBlank()) {
            return DEFAULT_MODEL_ID;
        }
        // Preserve explicit legacy and custom model IDs.
        return modelId;
    }

    private static String requireEnv(String name) {
        String value = System.getenv(name);
        if (value == null || value.isBlank()) {
            throw new IllegalStateException(name + " environment variable is not set");
        }
        return value;
    }
}
```

No código anterior, nós:

- **Adicionamos as dependências do LangChain4j**: Necessárias para a integração com MCP e a API MiniMax compatível com OpenAI
- **Importamos as bibliotecas do LangChain4j**: Para integração com MCP e funcionalidades do modelo de chat OpenAI
- **Criamos um `ChatModel`**: Configurado para usar o MiniMax com sua chave de API MiniMax, endpoint e ID de modelo compatível
- **Configuramos o transporte HTTP**: Conecte-se ao servidor MCP em `http://127.0.0.1:8080/mcp` usando HTTP com streaming.
- **Criamos um cliente MCP**: Que cuidará da comunicação com o servidor
- **Usamos o suporte integrado a MCP do LangChain4j**: O que simplifica a integração entre LLMs e servidores MCP

#### Rust

A solução Rust [incluída no repositório](./solution/rust/README.md) inicia o
[exemplo Rust first-server](../01-first-server/solution/rust/README.md) como um
processo filho. O projeto já inclui estas dependências:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Não existe uma biblioteca oficial de Rust para OpenAI; no entanto, o `async-openai` crate [mantido pela comunidade](https://docs.rs/async-openai/latest/async_openai/) é amplamente utilizado.

Abra o `src/main.rs` arquivo e substitua seu conteúdo pelo código a seguir:

```rust
use async_openai::{Client, config::OpenAIConfig};
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ListToolsResult, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt, RoleClient, RunningService},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use serde_json::{Value, json};
use std::error::Error;
use tokio::process::Command;

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    // Initial message
    let mut messages = vec![json!({"role": "user", "content": "What is the sum of 3 and 2?"})];

    // Setup OpenAI client
    let endpoint = std::env::var("AZURE_OPENAI_ENDPOINT")?;
    let api_key = std::env::var("AZURE_OPENAI_API_KEY")?;
    let openai_client = Client::with_config(
        OpenAIConfig::new()
            .with_api_base(format!("{}/openai/v1", endpoint.trim_end_matches('/')))
            .with_api_key(api_key),
    );

    // Setup MCP client (point to 01-first-server/solution/rust)
    let server_dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
        .parent() // solution
        .and_then(|p| p.parent()) // 03-llm-client
        .and_then(|p| p.parent()) // 03-GettingStarted
        .map(|p| p.join("01-first-server/solution/rust"))
        .expect("Failed to resolve server directory path");

    let mcp_client = ClientConfig::default()
        .with_protocol_version(ProtocolVersion::V_2026_07_28)
        .serve_with_lifecycle(
            TokioChildProcess::new(Command::new("cargo").configure(|cmd| {
                cmd.args(["run", "--quiet", "--locked"])
                    .current_dir(server_dir);
            }))
            .map_err(RmcpError::transport_creation::<TokioChildProcess>)?,
            ClientLifecycleMode::Discover {
                preferred_versions: vec![ProtocolVersion::V_2026_07_28],
            },
        )
        .await?;

    // TODO: Get MCP tool listing 

    // TODO: LLM conversation with tool calls

    Ok(())
}
```

Este código configura um aplicativo Rust que se conecta a um servidor MCP e a uma
implantação de modelo do Microsoft Foundry para interações com LLM.

> [!IMPORTANT]
> Defina `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, e
> `AZURE_OPENAI_DEPLOYMENT` antes de executar o aplicativo.

Ótimo, para a próxima etapa, vamos listar os recursos do servidor.

### -2- Listar os recursos do servidor

Agora vamos nos conectar ao servidor e solicitar seus recursos:

#### TypeScript

Recupere os esquemas completos das ferramentas. Não envie apenas os `properties` ao modelo:

```typescript
const toolsResult = await client.listTools();
const tools = toolsResult.tools.map(tool => ({
  type: "function" as const,
  function: { name: tool.name, description: tool.description, parameters: tool.inputSchema },
}));
```

#### Python

```python
resources = await client.list_resources()
print([str(resource.uri) for resource in resources.resources])
tools = await client.list_tools()
for tool in tools.tools:
    print(tool.name, tool.input_schema)
```

Veja o que adicionamos:

- Listamos os recursos e as ferramentas e os exibimos. Para as ferramentas, também listamos `input_schema` (a `inputSchema` da ferramenta no protocolo MCP,) que usaremos mais adiante.

#### .NET

```csharp
async Task<List<ChatTool>> GetMcpTools()
{
    Console.WriteLine("Listing tools");
    var tools = await mcpClient.ListToolsAsync();

    List<ChatTool> toolDefinitions = [];

    foreach (var tool in tools)
    {
        Console.WriteLine($"Connected to server with tools: {tool.Name}");
        Console.WriteLine($"Tool description: {tool.Description}");
        Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

        // TODO: convert tool definition from MCP tool to LLm tool     
    }

    return toolDefinitions;
}
```

No código anterior, nós:

- Listamos as ferramentas disponíveis no servidor MCP
- Para cada ferramenta, listamos o nome, a descrição e seu esquema. Este último será usado em breve para chamar as ferramentas.

#### Java

Este trecho didático não solicita aprovação. A
[solução Java](./solution/java/README.md) envolve o provedor para exigir
aprovação antes de executar uma ferramenta sugerida pelo modelo.

```java
// Create a tool provider that automatically discovers MCP tools
ToolProvider toolProvider = McpToolProvider.builder()
        .mcpClients(List.of(mcpClient))
        .build();

// The MCP tool provider automatically handles:
// - Listing available tools from the MCP server
// - Converting MCP tool schemas to LangChain4j format
// - Managing tool execution and responses
```

No código anterior, nós:

- Criamos um `McpToolProvider` que descobre e registra automaticamente todas as ferramentas do servidor MCP
- O provedor de ferramentas trata internamente da conversão entre os esquemas de ferramentas MCP e o formato de ferramentas do LangChain4j
- Essa abordagem abstrai o processo manual de listagem e conversão de ferramentas

#### Rust

A recuperação de ferramentas do servidor MCP é feita usando o `list_tools` método. Na sua `main` função, depois de configurar o cliente MCP, adicione o código a seguir:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Converter os recursos do servidor em ferramentas de LLM

Depois de listar os recursos do servidor, a próxima etapa é convertê-los para um formato que o LLM entenda. Feito isso, podemos fornecer esses recursos como ferramentas ao nosso LLM.

#### TypeScript

Passe o MCP `inputSchema` completo como o `parameters`da função do modelo. Mantenha `type`, `properties`, `required`e todas as restrições aninhadas intactas:

```typescript
import type { Tool } from "@modelcontextprotocol/client";

function openAiToolAdapter(tool: Tool) {
  return {
    type: "function" as const,
    function: { name: tool.name, description: tool.description, parameters: tool.inputSchema },
  };
}
```

#### Python

1. Primeiro, vamos criar a seguinte função de conversão

    ```python
    def convert_to_llm_tool(tool):
        return {
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description or tool.name,
                "parameters": tool.input_schema,
            },
        }
    ```

    Na função acima, `convert_to_llm_tools` pegamos uma resposta de ferramenta MCP e a convertemos para um formato que o LLM consiga entender.

2. Em seguida, vamos atualizar o código do cliente para usar essa função, assim:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Aqui, estamos adicionando uma chamada a `convert_to_llm_tool` para converter a resposta da ferramenta MCP em algo que possamos fornecer ao LLM mais tarde.

#### .NET

1. Vamos adicionar código para converter a resposta da ferramenta MCP em algo que o LLM consiga entender

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

No código anterior, nós:

- Criamos uma função `ConvertFrom` que recebe o nome, a descrição e o esquema de entrada.
- Criamos um `ChatTool` OpenAI a partir do esquema JSON da ferramenta MCP.

2. Vamos ver como atualizar um trecho de código existente para aproveitar essa função:

    ```csharp
    async Task<List<ChatTool>> GetMcpTools()
    {
        Console.WriteLine("Listing tools");
        var tools = await mcpClient.ListToolsAsync();

        List<ChatTool> toolDefinitions = [];

        foreach (var tool in tools)
        {
            Console.WriteLine($"Connected to server with tools: {tool.Name}");
            Console.WriteLine($"Tool description: {tool.Description}");
            Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

            var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
            Console.WriteLine($"Tool definition: {def}");
            toolDefinitions.Add(def);
        }

        return toolDefinitions;
    }
    ```

No código anterior, nós:

- Atualizamos a função para converter a resposta da ferramenta MCP em uma ferramenta de LLM. Vamos destacar o código que adicionamos:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Passe o `Tool.JsonSchema` completo para `ConvertFrom`, incluindo `type`, `properties`e `required`. Passar apenas `properties` perde as restrições de validação. O fixture de modelo local verifica esse esquema completo.

#### Java

```java
// Create a Bot interface for natural language interaction
public interface Bot {
    String chat(String prompt);
}

// Configure the AI service with LLM and MCP tools
Bot bot = AiServices.builder(Bot.class)
        .chatModel(model)
        .toolProvider(toolProvider)
        .build();
```

No código anterior, nós:

- Definimos uma `Bot` interface simples para interações em linguagem natural
- Usamos o `AiServices` do LangChain4j para vincular automaticamente o LLM ao provedor de ferramentas MCP
- A estrutura trata automaticamente da conversão do esquema de ferramentas e das chamadas de função em segundo plano
- Essa abordagem elimina a conversão manual de ferramentas: o LangChain4j cuida de toda a complexidade de convertê-las do MCP para um formato compatível com LLMs

#### Rust

Para converter a resposta da ferramenta MCP em um formato que o LLM consiga entender, adicionaremos uma função auxiliar que formata a listagem das ferramentas. Adicione o código a seguir ao seu `main.rs` arquivo, abaixo da função `main` . Essa função será chamada ao fazer solicitações ao LLM:

```rust
fn format_tools(tools: &ListToolsResult) -> Result<Vec<Value>, Box<dyn Error>> {
    let tools_json = serde_json::to_value(tools)?;
    let tools_array = tools_json["tools"]
        .as_array()
        .ok_or("Missing MCP tools list")?;

    let formatted_tools = tools_array
        .iter()
        .map(|tool| {
            json!({
                "type": "function",
                "function": {
                    "name": tool["name"],
                    "description": tool["description"],
                    "parameters": tool["inputSchema"]
                }
            })
        })
        .collect();

    Ok(formatted_tools)
}
```

Ótimo, agora estamos prontos para tratar solicitações dos usuários. Vamos abordar isso a seguir.

### -4- Tratar solicitações de prompt do usuário

Nesta parte do código, trataremos as solicitações dos usuários.

#### TypeScript

A [solução em TypeScript](./solution/typescript/README.md) valida os argumentos fornecidos pelo modelo e solicita
aprovação. O trecho didático a seguir
chama ferramentas automaticamente; não o use com ferramentas que tenham efeitos colaterais. Execute
`npm test` para um fixture de modelo local; chamadas ao vivo do Azure OpenAI exigem
credenciais e não são cobertas por esse teste.

```typescript
import { Client, type Tool } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";
import type { Transport } from "@modelcontextprotocol/client";
import OpenAI from "openai";
import { z } from "zod"; // Import zod for schema validation

class MyClient {
    private openai: OpenAI;
    private client: Client;
    constructor(){
      const endpoint = process.env.AZURE_OPENAI_ENDPOINT;
      const apiKey = process.env.AZURE_OPENAI_API_KEY;
      if (!endpoint || !apiKey) {
        throw new Error("AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY are required");
      }

        this.openai = new OpenAI({
        baseURL: `${endpoint.replace(/\/$/, "")}/openai/v1/`,
        apiKey,
        });



        this.client = new Client(
            {
                name: "example-client",
                version: "1.0.0"
            },
            {
              capabilities: {},
              versionNegotiation: { mode: { pin: "2026-07-28" } }
            }
            );    
    }

    async connectToServer(transport: Transport) {
        await this.client.connect(transport);
        console.error("MCPClient started on stdin/stdout");
        try {
          await this.run();
        } finally {
          // Close the connection so the process can exit
          await this.client.close();
        }
    }

    openAiToolAdapter(tool: Tool) {
          return {
            type: "function" as const, // Explicitly set type to "function"
            function: {
              name: tool.name,
              description: tool.description,
              parameters: tool.inputSchema,
            },
          };
    }

    async callTools(
        tool_calls: OpenAI.Chat.Completions.ChatCompletionMessageToolCall[]
      ) {
        for (const tool_call of tool_calls) {
          if (tool_call.type !== "function") {
            throw new Error(`Unsupported tool call type: ${tool_call.type}`);
          }
          const toolName = tool_call.function.name;
          const args = tool_call.function.arguments;

          console.log(`Calling tool ${toolName} with args ${JSON.stringify(args)}`);


          // 2. Call the server's tool 
          const toolResult = await this.client.callTool({
            name: toolName,
            arguments: z.record(z.string(), z.unknown()).parse(JSON.parse(args)),
          });

          console.log("Tool result: ", toolResult);

          // 3. Do something with the result
          // TODO  

         }
    }

    async run() {
        console.log("Asking server for available tools");
        const toolsResult = await this.client.listTools();
        const tools = toolsResult.tools.map((tool) => {
            return this.openAiToolAdapter({
              name: tool.name,
              description: tool.description,
              inputSchema: tool.inputSchema,
            });
        });

        const messages: OpenAI.Chat.Completions.ChatCompletionMessageParam[] = [
            {
                role: "user",
                content: "What is the sum of 2 and 3?",
            },
        ];

        console.log("Querying LLM: ", messages[0].content);
        let response = this.openai.chat.completions.create({
          model: process.env.AZURE_OPENAI_DEPLOYMENT ?? "gpt-5.1",
          max_completion_tokens: 1000,
            messages,
            tools: tools,
        });    

        // 1. Go through the LLM response, for each choice, check if it has tool calls
        for (const choice of (await response).choices) {
          const message = choice.message;
          if (message.tool_calls) {
              console.log("Making tool call")
              await this.callTools(message.tool_calls);
          }
        }
    }

}

let client = new MyClient();
 const transport = new StdioClientTransport({
            command: "node",
            args: ["./build/index.js"]
        });

await client.connectToServer(transport);
```

#### Python

1. Vamos adicionar algumas importações necessárias para chamar um LLM

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Em seguida, vamos adicionar a função que chamará o LLM. Este trecho didático
    executa chamadas automaticamente; a
    [solução em Python](./solution/python/README.md) exige aprovação.
    Este exemplo usa o modelo
    ativo `gpt-5.1` . Consulte o
    [cronograma de descontinuação de modelos do Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    ao selecionar um modelo para seu aplicativo.

    ```python
    async def answer(client: Client, provider: AsyncOpenAI, model: str, prompt: str) -> str:
        """Return tool results to the model before requesting its final answer."""
        tools = (await client.list_tools()).tools
        definitions = [
            {"type": "function", "function": {
                "name": tool.name,
                "description": tool.description or tool.name,
                "parameters": tool.input_schema,
            }}
            for tool in tools
        ]
        allowed = {tool.name for tool in tools}
        messages = [{"role": "user", "content": prompt}]
        response = await provider.chat.completions.create(model=model, messages=messages, tools=definitions)
        message = response.choices[0].message
        messages.append(message.model_dump(exclude_none=True))
        for call in message.tool_calls or []:
            if call.type != "function" or call.function.name not in allowed:
                raise ValueError("Provider requested an unadvertised tool")
            arguments = json.loads(call.function.arguments)
            if not isinstance(arguments, dict):
                raise ValueError("Tool arguments must be a JSON object")
            result = await client.call_tool(call.function.name, arguments)
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": result.model_dump_json(by_alias=True, exclude_none=True),
            })
        if message.tool_calls:
            response = await provider.chat.completions.create(model=model, messages=messages)
            message = response.choices[0].message
        if not message.content:
            raise RuntimeError("The provider returned no final answer")
        return message.content
    ```

    No código anterior, nós:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Etapa final: vamos atualizar nosso código principal:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Pronto, essa foi a etapa final. No código acima, estamos:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Os seguintes trechos didáticos executam as ferramentas sugeridas sem aprovação.
Use a [solução .NET](./solution/dotnet/README.md) para revisar e aprovar
o nome e os argumentos da ferramenta antes da execução.

1. Vamos ver um exemplo de código para fazer uma solicitação de prompt ao LLM:

    ```csharp
    var tools = await GetMcpTools();

    for (int i = 0; i < tools.Count; i++)
    {
        var tool = tools[i];
        Console.WriteLine($"MCP Tools def: {i}: {tool}");
    }

    // 0. Define the chat history and the user message
    var userMessage = "add 2 and 4";

    chatHistory.Add(new UserChatMessage(userMessage));


    // 2. Define options, including the tools
    var options = new ChatCompletionOptions
    {
        Tools = { tools[0] }
    };

    // 3. Call the model  

    ChatCompletion response = await client.CompleteChatAsync(chatHistory, options);
    var content = response.Content.FirstOrDefault()?.Text;

    ```

    No código anterior, nós:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Para finalizar, vamos ver se o LLM considera que devemos chamar uma função:

    ```csharp
    // 4. Check if the response contains a function call
    for (int i = 0; i < response.ToolCalls.Count; i++)
    {
        var call = response.ToolCalls[i];
        Console.WriteLine($"Tool call {i}: {call.FunctionName} with arguments {call.FunctionArguments}");
        //Tool call 0: add with arguments {"a":2,"b":4}

        var dict = JsonSerializer.Deserialize<Dictionary<string, object>>(call.FunctionArguments);
        var result = await mcpClient.CallToolAsync(
            call.FunctionName,
            dict!,
            cancellationToken: CancellationToken.None
        );

        var textBlock = result.Content.OfType<TextContentBlock>().FirstOrDefault();
        if (textBlock != null)
        {
            Console.WriteLine(textBlock.Text);
        }

    }
    ```

    No código anterior, nós:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Confira o código completo:

```csharp
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;
using System.Text.Json;

var endpoint = Environment.GetEnvironmentVariable("AZURE_OPENAI_ENDPOINT");
var apiKey = Environment.GetEnvironmentVariable("AZURE_OPENAI_API_KEY");
var deployment = Environment.GetEnvironmentVariable("AZURE_OPENAI_DEPLOYMENT") ?? "gpt-5.1";
if (string.IsNullOrWhiteSpace(endpoint) || string.IsNullOrWhiteSpace(apiKey))
{
    Console.WriteLine("Please set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY.");
    return;
}

var client = new ChatClient(
    model: deployment,
    credential: new ApiKeyCredential(apiKey),
    options: new OpenAIClientOptions
    {
        Endpoint = new Uri($"{endpoint.TrimEnd('/')}/openai/v1/")
    });
var chatHistory = new List<ChatMessage>
{
    new SystemChatMessage("You are a helpful assistant that knows about AI")
};

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../../../02-client/solution/server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

Console.WriteLine("Setting up stdio transport");

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}

async Task<List<ChatTool>> GetMcpTools()
{
    Console.WriteLine("Listing tools");
    var tools = await mcpClient.ListToolsAsync();

    List<ChatTool> toolDefinitions = [];

    foreach (var tool in tools)
    {
        Console.WriteLine($"Connected to server with tools: {tool.Name}");
        Console.WriteLine($"Tool description: {tool.Description}");
        Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

        var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
        Console.WriteLine($"Tool definition: {def}");
        toolDefinitions.Add(def);
    }

    return toolDefinitions;
}

// 1. List tools on mcp server

var tools = await GetMcpTools();
for (int i = 0; i < tools.Count; i++)
{
    var tool = tools[i];
    Console.WriteLine($"MCP Tools def: {i}: {tool}");
}

// 2. Define the chat history and the user message
var userMessage = "add 2 and 4";

chatHistory.Add(new UserChatMessage(userMessage));

// 3. Define options, including the tools
var options = new ChatCompletionOptions
{
    Tools = { tools[0] }
};

// 4. Call the model  

ChatCompletion response = await client.CompleteChatAsync(chatHistory, options);
var content = response.Content.FirstOrDefault()?.Text;

// 5. Check if the response contains a function call
for (int i = 0; i < response.ToolCalls.Count; i++)
{
    var call = response.ToolCalls[i];
    Console.WriteLine($"Tool call {i}: {call.FunctionName} with arguments {call.FunctionArguments}");
    //Tool call 0: add with arguments {"a":2,"b":4}

    var dict = JsonSerializer.Deserialize<Dictionary<string, object>>(call.FunctionArguments);
    var result = await mcpClient.CallToolAsync(
        call.FunctionName,
        dict!,
        cancellationToken: CancellationToken.None
    );

    var textBlock = result.Content.OfType<TextContentBlock>().FirstOrDefault();
    if (textBlock != null)
    {
        Console.WriteLine(textBlock.Text);
    }

}

// 6. Print the generic response
Console.WriteLine($"Assistant response: {content}");
```

#### Java

```java
try {
    // Execute natural language requests that automatically use MCP tools
    String response = bot.chat("Calculate the sum of 24.5 and 17.3 using the calculator service");
    System.out.println(response);

    response = bot.chat("What's the square root of 144?");
    System.out.println(response);

    response = bot.chat("Show me the help for the calculator service");
    System.out.println(response);
} finally {
    mcpClient.close();
}
```

No código anterior, nós:

- Usamos prompts simples em linguagem natural para interagir com as ferramentas do servidor MCP
- A estrutura LangChain4j lida automaticamente com:
  - A conversão de prompts do usuário em chamadas de ferramentas, quando necessário
  - A chamada das ferramentas MCP apropriadas com base na decisão do LLM
  - O gerenciamento do fluxo da conversa entre o LLM e o servidor MCP
- O método `bot.chat()` retorna respostas em linguagem natural que podem incluir resultados da execução de ferramentas MCP
- Essa abordagem proporciona uma experiência perfeita para o usuário, que não precisa conhecer a implementação MCP subjacente

Para ver o cliente completo, incluindo a interface `Bot` , consulte o
[guia da solução Java](./solution/java/README.md).

#### Rust

É aqui que acontece a maior parte do trabalho. Chamaremos o LLM com o prompt inicial do usuário e, em seguida, processaremos a resposta para verificar se alguma ferramenta precisa ser chamada. Se for o caso, chamaremos essas ferramentas e continuaremos a conversa com o LLM até que não sejam necessárias mais chamadas de ferramentas e tenhamos uma resposta final.

O seguinte trecho didático executa as ferramentas sugeridas sem aprovação.
Use a [solução Rust](./solution/rust/README.md) para revisar e aprovar
o nome e os argumentos da ferramenta antes da execução.

Faremos várias chamadas ao LLM, então vamos definir uma função para lidar com a chamada ao LLM. Adicione a seguinte função ao seu `main.rs` arquivo:

```rust
async fn call_llm(
    client: &Client<OpenAIConfig>,
    messages: &[Value],
    tools: &ListToolsResult,
) -> Result<Value, Box<dyn Error>> {
    let model = std::env::var("AZURE_OPENAI_DEPLOYMENT").unwrap_or_else(|_| "gpt-5.1".to_string());
    let response = client
        .chat()
        .create_byot(json!({
            "messages": messages,
            "model": model,
            "tools": format_tools(tools)?,
        }))
        .await?;
    Ok(response)
}
```

Esta função recebe o cliente do LLM, uma lista de mensagens (incluindo o prompt do usuário), as ferramentas do servidor MCP e envia uma solicitação ao LLM, retornando a resposta.

A resposta do LLM conterá um array de `choices`. Precisaremos processar o resultado para verificar se há alguma `tool_calls` presente. Isso nos indica que o LLM está solicitando que uma ferramenta específica seja chamada com argumentos. Adicione o seguinte código ao final do seu `main.rs` arquivo para definir uma função que lide com a resposta do LLM:

```rust
async fn process_llm_response(
    llm_response: &Value,
    mcp_client: &RunningService<RoleClient, ClientConfig>,
    openai_client: &Client<OpenAIConfig>,
    mcp_tools: &ListToolsResult,
    messages: &mut Vec<Value>,
) -> Result<(), Box<dyn Error>> {
    let Some(message) = llm_response
        .get("choices")
        .and_then(|c| c.as_array())
        .and_then(|choices| choices.first())
        .and_then(|choice| choice.get("message"))
    else {
        return Err("Model response is missing choices[0].message".into());
    };

    // Print content if available
    if let Some(content) = message.get("content").and_then(|c| c.as_str()) {
        println!("🤖 {}", content);
    }

    // Handle tool calls
    if let Some(tool_calls) = message.get("tool_calls").and_then(|tc| tc.as_array()) {
        messages.push(message.clone()); // Add assistant message

        // Execute each tool call
        for tool_call in tool_calls {
            let (tool_id, name, args) = extract_tool_call_info(tool_call)?;
            println!("⚡ Calling tool: {}", name);

            let result =
                mcp_client
                    .call_tool(CallToolRequestParams::new(name).with_arguments(
                        serde_json::from_str::<serde_json::Map<String, Value>>(&args)?,
                    ))
                    .await?;

            // Add tool result to messages
            messages.push(json!({
                "role": "tool",
                "tool_call_id": tool_id,
                "content": serde_json::to_string_pretty(&result)?
            }));
        }

        // Continue conversation with tool results
        let response = call_llm(openai_client, messages, mcp_tools).await?;
        Box::pin(process_llm_response(
            &response,
            mcp_client,
            openai_client,
            mcp_tools,
            messages,
        ))
        .await?;
    }
    Ok(())
}
```

Se houver `tool_calls` , as informações da ferramenta são extraídas, o servidor MCP é chamado com a solicitação da ferramenta e os resultados são adicionados às mensagens da conversa. Em seguida, a conversa com o LLM continua, e as mensagens são atualizadas com a resposta do assistente e os resultados da chamada da ferramenta.

Para extrair as informações de chamadas de ferramentas que o LLM retorna para chamadas MCP, adicionaremos outra função auxiliar que extrairá tudo o que é necessário para fazer a chamada. Adicione o seguinte código ao final do seu `main.rs` arquivo:

```rust
fn extract_tool_call_info(tool_call: &Value) -> Result<(String, String, String), Box<dyn Error>> {
    let tool_id = tool_call
        .get("id")
        .and_then(|id| id.as_str())
        .filter(|value| !value.is_empty())
        .ok_or("Missing tool call id")?
        .to_string();
    let function = tool_call.get("function").ok_or("Missing function")?;
    let name = function
        .get("name")
        .and_then(|n| n.as_str())
        .filter(|value| !value.is_empty())
        .ok_or("Missing tool name")?
        .to_string();
    let args = function
        .get("arguments")
        .and_then(|a| a.as_str())
        .ok_or("Missing tool arguments")?
        .to_string();
    Ok((tool_id, name, args))
}
```

Com todas as partes prontas, agora podemos tratar o prompt inicial do usuário e chamar o LLM. Atualize sua `main` função para incluir o seguinte código:

```rust
// LLM conversation with tool calls
let response = call_llm(&openai_client, &messages, &tools).await?;
process_llm_response(
    &response,
    &mcp_client,
    &openai_client,
    &tools,
    &mut messages,
)
.await?;
mcp_client.cancel().await?;
```

Isso consultará o LLM com o prompt inicial do usuário, solicitando a soma de dois números, e processará a resposta para lidar dinamicamente com chamadas de ferramentas.

Ótimo, você conseguiu!

## Exercício

Pegue o código do exercício e amplie o servidor adicionando mais algumas ferramentas. Em seguida, crie um cliente com um LLM, como no exercício, e teste-o com diferentes prompts para garantir que todas as ferramentas do servidor sejam chamadas dinamicamente. Essa forma de criar um cliente proporciona uma ótima experiência ao usuário final, pois permite que ele use prompts em vez de comandos exatos do cliente, sem nem perceber que um servidor MCP está sendo chamado.

## Solução

[Solução](./solution/README.md)

## Principais conclusões

- Adicionar um LLM ao cliente oferece aos usuários uma maneira melhor de interagir com servidores MCP.
- É necessário converter a resposta do servidor MCP para algo que o LLM consiga entender.

## Verifique sua compreensão

O modelo executa a ferramenta MCP diretamente? Não. O cliente recebe a
escolha de ferramenta do modelo e chama o servidor. Alguns clientes retornam o resultado ao
modelo; os exemplos em TypeScript e .NET o exibem em vez disso.

## Exemplos

- [Calculadora Java](../samples/java/calculator/README.md)
- [Calculadora .NET](../../../../03-GettingStarted/samples/csharp)
- [Calculadora JavaScript](../samples/javascript/README.md)
- [Calculadora TypeScript](../samples/typescript/README.md)
- [Calculadora Python](../../../../03-GettingStarted/samples/python)
- [Calculadora Rust](../../../../03-GettingStarted/samples/rust)

## Recursos adicionais

## Próximos passos

- Próximo: [Consumir um servidor usando o Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->