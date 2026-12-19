# Criar um cliente com LLM

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Iniciante. **Estimativa de planeamento:** 45–90 minutos, sem contar com a configuração
e o aprovisionamento do serviço. **Pré-requisito:** [Criar um cliente](../02-client/README.md).
Alguns exemplos requerem um serviço de modelos externo e credenciais.

**Percurso:** [Anterior: Criar um cliente](../02-client/README.md) |
[Seguinte: VS Code](../04-vscode/README.md).

> [!NOTE]
> Os exemplos de Java estabelecem ligação através de HTTP Streamable em
> `http://127.0.0.1:8080/mcp`. O servidor de calculadora Java negoceia MCP
> `2026-07-28` através da descoberta moderna, sem recurso a mecanismos alternativos legados.

Até agora, criou um servidor e um cliente que lhe faz chamadas diretamente. Nesta
lição, vai adicionar um modelo de linguagem de grande dimensão (LLM) ao cliente. O modelo pode
interpretar um pedido em linguagem natural e sugerir uma ferramenta MCP; o cliente
envia então essa chamada de ferramenta ao servidor. Reveja as chamadas de ferramentas antes de permitir
operações com efeitos secundários. As soluções em Python, TypeScript, .NET, Java e Rust
pedem aprovação. Para este exercício, utilize apenas ferramentas fidedignas e não destrutivas.
Os fragmentos didáticos abaixo nem todos incluem estas verificações de aprovação; utilize as
soluções completas ligadas em vez de copiar um fragmento sem proteção.
Os pedidos, as definições das ferramentas e, em alguns exemplos, os resultados das ferramentas são enviados ao
fornecedor do modelo. Não utilize dados confidenciais e verifique os respetivos termos e custos.

## Descrição geral

Aprenda como um cliente disponibiliza as ferramentas do servidor a um modelo e processa uma
chamada de ferramenta sugerida.

## Objetivos de aprendizagem

No final desta lição, será capaz de:

- Criar um cliente com um LLM.
- Interagir de forma integrada com um servidor MCP através de um LLM.
- Proporcionar uma melhor experiência ao utilizador final no lado do cliente.

## Abordagem

Eis como o cliente irá interagir com o servidor:

1. Estabelecer ligação ao servidor e apresentar as respetivas ferramentas e esquemas de entrada.
1. Enviar um pedido do utilizador e as definições das ferramentas ao modelo.
1. Se o modelo sugerir uma chamada de ferramenta, enviar essa chamada ao servidor.
1. Inspecionar o resultado devolvido pelo servidor.

## Exercício: Criar um cliente com um LLM

Neste exercício, vamos aprender a adicionar um LLM ao nosso cliente.
Escolha uma linguagem e siga o respetivo guia de soluções ligado para consultar as dependências,
os comandos, o comportamento esperado e a resolução de problemas. Os excertos ilustram
cada passo; nem todos são programas autónomos.

### Configurar o fornecedor do modelo

Os exemplos em TypeScript, .NET e Rust utilizam o Microsoft Foundry. O
[exemplo em Python](./solution/python/README.md) utiliza um fornecedor compatível com OpenAI,
e o exemplo de Java abaixo utiliza o MiniMax. Configure apenas o
fornecedor necessário para a linguagem escolhida.

Para TypeScript, .NET ou Rust, crie um recurso do Microsoft Foundry,
implemente um modelo ativo, como `gpt-5.1`, e defina estas variáveis de ambiente:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Utilize o nome da implementação nas chamadas à API. Pode ser diferente do nome do modelo
subjacente. Consulte o
[calendário de descontinuação de modelos do Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
antes de escolher um modelo.

O GitHub Models foi descontinuado em 30 de julho de 2026.

### -1- Ligar ao servidor

Vamos começar por criar o nosso cliente:

#### TypeScript

Utilize a [solução executável em TypeScript](solution/typescript/README.md) com Node.js 26.14.0. Utiliza `@modelcontextprotocol/client@2.4.0` e fixa a descoberta moderna:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Utilize o [guia da solução em Python](./solution/python/README.md) para instalar as
dependências, configurar o fornecedor e executar o cliente completo.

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

No código anterior, fizemos o seguinte:

- Importámos as bibliotecas necessárias para MCP
- Criámos um cliente

#### .NET

Utilize o [guia da solução .NET](./solution/dotnet/README.md) para compilar o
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
[guia da solução de Java](./solution/java/README.md).

Primeiro, terá de adicionar as dependências do LangChain4j ao seu `pom.xml` ficheiro. Adicione estas dependências para ativar a integração com MCP e a API MiniMax compatível com OpenAI:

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

Defina a chave da API MiniMax e, opcionalmente, o ponto final e o modelo.
O modelo predefinido é `MiniMax-M3.1-Flash`; utilize `MiniMax-M3` para o outro modelo
atual. Os valores legados explícitos ou personalizados `MINIMAX_MODEL_ID` são transmitidos
sem alterações; a disponibilidade depende do ponto final. Se `OPENAI_BASE_URL`
não estiver definido, `MINIMAX_REGION` suporta `global_en` e `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Para selecionar o ponto final por região, em alternativa, omita `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Em seguida, crie a classe do cliente Java:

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

No código anterior, fizemos o seguinte:

- **Adicionámos dependências do LangChain4j**: Necessárias para a integração com MCP e a API MiniMax compatível com OpenAI
- **Importámos as bibliotecas do LangChain4j**: Para a integração com MCP e as funcionalidades do modelo de chat OpenAI
- **Criámos um `ChatModel`**: Configurado para utilizar o MiniMax com a sua chave de API MiniMax, o ponto final e o ID de modelo suportado
- **Configurámos o transporte HTTP**: Ligar ao servidor MCP em `http://127.0.0.1:8080/mcp` através de HTTP Streamable.
- **Criámos um cliente MCP**: Que irá tratar da comunicação com o servidor
- **Utilizámos o suporte MCP integrado do LangChain4j**: O que simplifica a integração entre LLMs e servidores MCP

#### Rust

A [solução Rust](./solution/rust/README.md) incluída no repositório inicia o
[exemplo Rust first-server](../01-first-server/solution/rust/README.md) como um
processo filho. O projeto já contém estas dependências:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Não existe uma biblioteca oficial de Rust para OpenAI; no entanto, o `async-openai` crate [mantido pela comunidade](https://docs.rs/async-openai/latest/async_openai/) é utilizado frequentemente.

Abra o `src/main.rs` ficheiro e substitua o respetivo conteúdo pelo código seguinte:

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

Este código configura uma aplicação Rust que estabelece ligação a um servidor MCP e a uma
implementação de modelo do Microsoft Foundry para interações com LLMs.

> [!IMPORTANT]
> Defina `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, e
> `AZURE_OPENAI_DEPLOYMENT` antes de executar a aplicação.

Ótimo, no próximo passo vamos listar as capacidades do servidor.

### -2- Listar as capacidades do servidor

Agora vamos ligar-nos ao servidor e pedir as respetivas capacidades:

#### TypeScript

Obtenha os esquemas completos das ferramentas. Não envie apenas os respetivos `properties` ao modelo:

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

Eis o que adicionámos:

- Listámos os recursos e as ferramentas e apresentámo-los. No caso das ferramentas, também listamos `input_schema` (o `inputSchema` da ferramenta no protocolo MCP,) que utilizaremos mais tarde.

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

No código anterior, fizemos o seguinte:

- Listámos as ferramentas disponíveis no servidor MCP
- Para cada ferramenta, listámos o nome, a descrição e o respetivo esquema. É este último que iremos utilizar em breve para chamar as ferramentas.

#### Java

Este fragmento didático não pede aprovação. A
[solução Java](./solution/java/README.md) envolve o fornecedor para exigir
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

No código anterior, fizemos o seguinte:

- Criámos um `McpToolProvider` que descobre e regista automaticamente todas as ferramentas do servidor MCP
- O fornecedor de ferramentas trata internamente da conversão entre os esquemas das ferramentas MCP e o formato de ferramentas do LangChain4j
- Esta abordagem abstrai o processo manual de listagem e conversão das ferramentas

#### Rust

A obtenção de ferramentas do servidor MCP é feita através do `list_tools` método. Na sua `main` função, depois de configurar o cliente MCP, adicione o seguinte código:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Converter as capacidades do servidor em ferramentas LLM

Depois de listar as capacidades do servidor, o passo seguinte é convertê-las para um formato que o LLM compreenda. Feito isso, podemos disponibilizar estas capacidades como ferramentas ao nosso LLM.

#### TypeScript

Transmita o MCP `inputSchema` completo como `parameters`da função do modelo. Mantenha `type`, `properties`, `required`e quaisquer restrições aninhadas intactas:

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

    Na função acima, `convert_to_llm_tools` transformamos uma resposta de ferramenta MCP num formato que o LLM consegue compreender.

2. Em seguida, vamos atualizar o código do cliente para utilizar esta função, da seguinte forma:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Aqui, estamos a adicionar uma chamada a `convert_to_llm_tool` para converter a resposta da ferramenta MCP em algo que possamos fornecer mais tarde ao LLM.

#### .NET

1. Vamos adicionar código para converter a resposta da ferramenta MCP em algo que o LLM consiga compreender

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

No código anterior, fizemos o seguinte:

- Criámos uma função `ConvertFrom` que recebe o nome, a descrição e o esquema de entrada.
- Criámos um `ChatTool` OpenAI a partir do esquema JSON da ferramenta MCP.

2. Vejamos como podemos atualizar algum código existente para tirar partido da função acima:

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

No código anterior, fizemos o seguinte:

- Atualizámos a função para converter a resposta da ferramenta MCP numa ferramenta LLM. Destaquemos o código que adicionámos:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Transmitimos o `Tool.JsonSchema` completo a `ConvertFrom`, incluindo `type`, `properties`e `required`. A transmissão apenas de `properties` perde as restrições de validação. O dispositivo de teste do modelo local verifica este esquema completo.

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

No código anterior, fizemos o seguinte:

- Definimos uma interface `Bot` simples para interações em linguagem natural
- Utilizámos o `AiServices` do LangChain4j para associar automaticamente o LLM ao fornecedor de ferramentas MCP
- A framework trata automaticamente da conversão do esquema das ferramentas e da chamada de funções em segundo plano
- Esta abordagem elimina a conversão manual de ferramentas: o LangChain4j trata de toda a complexidade de converter ferramentas MCP para um formato compatível com LLMs

#### Rust

Para converter a resposta da ferramenta MCP num formato que o LLM consiga compreender, vamos adicionar uma função auxiliar que formata a listagem das ferramentas. Adicione o código seguinte ao seu `main.rs` ficheiro, abaixo da `main` função. Esta função será chamada ao fazer pedidos ao LLM:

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

Ótimo, já temos a configuração necessária para processar pedidos dos utilizadores. Vamos tratar disso a seguir.

### -4- Processar o pedido do utilizador

Nesta parte do código, vamos processar os pedidos dos utilizadores.

#### TypeScript

A [solução TypeScript](./solution/typescript/README.md) valida e pede
aprovação para os argumentos fornecidos pelo modelo. O fragmento didático seguinte
chama ferramentas automaticamente; não o utilize com ferramentas que tenham efeitos secundários. Execute
`npm test` para um dispositivo de teste de modelo local; as chamadas em tempo real ao Azure OpenAI requerem
credenciais e não são abrangidas por esse teste.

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

2. Em seguida, vamos adicionar a função que chamará o LLM. Este fragmento didático
    executa chamadas automaticamente; a
    [solução Python](./solution/python/README.md) exige aprovação.
    Este exemplo utiliza o modelo
    ativo `gpt-5.1` . Consulte o
    [calendário de descontinuação de modelos do Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    ao selecionar um modelo para a sua aplicação.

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

    No código anterior, fizemos o seguinte:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Passo final: vamos atualizar o nosso código principal:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Pronto, esse foi o passo final. No código acima, estamos a:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Os seguintes excertos didáticos executam as ferramentas sugeridas sem aprovação.
Utilize a [solução .NET](./solution/dotnet/README.md) para rever e aprovar
o nome e os argumentos da ferramenta antes da execução.

1. Vamos ver algum código para fazer um pedido de prompt ao LLM:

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

    No código anterior, fizemos o seguinte:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Como último passo, vamos ver se o LLM considera que devemos chamar uma função:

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

    No código anterior, fizemos o seguinte:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Segue o código completo:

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

No código anterior, fizemos o seguinte:

- Utilizámos prompts simples em linguagem natural para interagir com as ferramentas do servidor MCP
- A framework LangChain4j trata automaticamente de:
  - Converter os prompts dos utilizadores em chamadas de ferramentas, quando necessário
  - Chamar as ferramentas MCP adequadas, com base na decisão do LLM
  - Gerir o fluxo da conversa entre o LLM e o servidor MCP
- O `bot.chat()` método devolve respostas em linguagem natural que podem incluir resultados da execução de ferramentas MCP
- Esta abordagem proporciona uma experiência de utilizador simples, na qual os utilizadores não precisam de conhecer a implementação MCP subjacente

Para consultar o cliente completo, incluindo a `Bot` interface, consulte o
[guia da solução Java](./solution/java/README.md).

#### Rust

É aqui que ocorre a maior parte do trabalho. Chamaremos o LLM com o prompt inicial do utilizador e, em seguida, processaremos a resposta para verificar se é necessário chamar alguma ferramenta. Se for, chamaremos essas ferramentas e continuaremos a conversa com o LLM até não serem necessárias mais chamadas de ferramentas e obtermos uma resposta final.

O seguinte excerto didático executa as ferramentas sugeridas sem aprovação.
Utilize a [solução Rust](./solution/rust/README.md) para rever e aprovar
o nome e os argumentos da ferramenta antes da execução.

Vamos fazer várias chamadas ao LLM, por isso vamos definir uma função que tratará da chamada ao LLM. Adicione a seguinte função ao seu `main.rs` ficheiro:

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

Esta função recebe o cliente LLM, uma lista de mensagens (que inclui o prompt do utilizador), as ferramentas do servidor MCP, e envia um pedido ao LLM, devolvendo a resposta.

A resposta do LLM conterá uma matriz de `choices`. Teremos de processar o resultado para verificar se existem `tool_calls` presentes. Isto indica-nos que o LLM está a pedir que uma ferramenta específica seja chamada com argumentos. Adicione o seguinte código ao final do seu `main.rs` ficheiro para definir uma função que trate a resposta do LLM:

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

Se `tool_calls` estiverem presentes, extrai as informações da ferramenta, chama o servidor MCP com o pedido da ferramenta e adiciona os resultados às mensagens da conversa. Em seguida, continua a conversa com o LLM e atualiza as mensagens com a resposta do assistente e os resultados da chamada à ferramenta.

Para extrair as informações das chamadas de ferramentas que o LLM devolve para as chamadas MCP, vamos adicionar outra função auxiliar que extrai tudo o que é necessário para fazer a chamada. Adicione o seguinte código ao final do seu `main.rs` ficheiro:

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

Com todas as peças no lugar, podemos agora tratar do prompt inicial do utilizador e chamar o LLM. Atualize a sua `main` função para incluir o seguinte código:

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

Este código fará um pedido ao LLM com o prompt inicial do utilizador, solicitando a soma de dois números, e processará a resposta para tratar dinamicamente as chamadas de ferramentas.

Excelente, conseguiu!

## Exercício

Pegue no código do exercício e desenvolva o servidor, adicionando mais algumas ferramentas. Em seguida, crie um cliente com um LLM, como no exercício, e teste-o com diferentes prompts para garantir que todas as ferramentas do servidor são chamadas dinamicamente. Esta forma de criar um cliente proporciona uma excelente experiência ao utilizador final, que pode utilizar prompts em vez de comandos específicos do cliente, sem se aperceber de que está a ser chamado qualquer servidor MCP.

## Solução

[Solução](./solution/README.md)

## Principais conclusões

- Adicionar um LLM ao cliente proporciona aos utilizadores uma forma melhor de interagir com os servidores MCP.
- É necessário converter a resposta do servidor MCP num formato que o LLM consiga compreender.

## Verifique a sua compreensão

O modelo executa diretamente a ferramenta MCP? Não. O cliente recebe a
escolha da ferramenta feita pelo modelo e chama o servidor. Alguns clientes devolvem o resultado ao
modelo; os exemplos de TypeScript e .NET apresentam-no em vez disso.

## Exemplos

- [Calculadora Java](../samples/java/calculator/README.md)
- [Calculadora .NET](../../../../03-GettingStarted/samples/csharp)
- [Calculadora JavaScript](../samples/javascript/README.md)
- [Calculadora TypeScript](../samples/typescript/README.md)
- [Calculadora Python](../../../../03-GettingStarted/samples/python)
- [Calculadora Rust](../../../../03-GettingStarted/samples/rust)

## Recursos adicionais

## O que se segue

- Seguinte: [Utilizar um servidor com o Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->