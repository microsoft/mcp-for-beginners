# Servidor MCP com transporte stdio

Esta aula aborda [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Iniciante. **Estimativa de duração:** 45–90 minutos, sem incluir a configuração.
**Pré-requisito:** [Seu primeiro servidor](../01-first-server/README.md).

**Jornada:** [Anterior: VS Code](../04-vscode/README.md) |
[Próxima: HTTP Streamable](../06-http-streaming/README.md).

Use **stdio** quando um cliente inicia um processo de servidor local. Use
**HTTP Streamable** para um servidor hospedado separadamente, com autenticação
e controles de segurança HTTP. Nenhum dos transportes é universalmente mais seguro
ou mais rápido; escolha de acordo com o limite de implantação.

O transporte stdio transmite mensagens MCP pela entrada e saída padrão do processo filho.
O transporte HTTP+SSE legado está obsoleto; isso não
torna obsoletas as respostas SSE no HTTP Streamable atual.

## Visão geral

Esta aula aborda como criar e usar servidores MCP com o transporte stdio.

## Objetivos de aprendizagem

Ao final desta aula, você será capaz de:

- Criar um servidor MCP usando o transporte stdio.
- Depurar um servidor MCP usando o Inspector.
- Usar um servidor MCP com o Visual Studio Code.
- Escolher stdio para um processo local gerenciado pelo cliente e HTTP para um servidor hospedado.


## Transporte stdio: como funciona

O transporte stdio é um dos dois transportes padrão na especificação MCP
`2026-07-28`. Veja como funciona:

- **Comunicação simples**: O servidor lê mensagens JSON-RPC da entrada padrão (`stdin`) e envia mensagens para a saída padrão (`stdout`).
- **Baseado em processo**: O cliente inicia o servidor MCP como um subprocesso.
- **Formato das mensagens**: As mensagens são solicitações, notificações ou respostas JSON-RPC individuais, delimitadas por quebras de linha.
- **Registro em log**: O servidor PODE gravar cadeias UTF-8 na saída de erro padrão (`stderr`) para fins de registro em log.

### Requisitos principais:
- As mensagens DEVEM ser delimitadas por quebras de linha e NÃO DEVEM conter quebras de linha incorporadas
- O servidor NÃO DEVE gravar nada em `stdout` que não seja uma mensagem MCP válida
- O cliente NÃO DEVE gravar nada na `stdin` do servidor que não seja uma mensagem MCP válida

### TypeScript

O [exemplo em TypeScript](#typescript-stdio-server-example) usa a entrada moderna
de serviço em vez de uma conexão de handshake legada.

### Python

O [laboratório de Python](#step-1-create-a-basic-stdio-server) cria um `MCPServer`
(chamado `FastMCP` no SDK 1.x), registra ferramentas com decoradores e inicia o
transporte stdio com `server.run(transport="stdio")`.

### .NET

Este trecho configura o transporte; o exemplo completo abaixo também
define a classe `Tools` .

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

// The console logger writes to stdout by default; stdout carries the JSON-RPC
// messages, so send all log output to stderr instead
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

var app = builder.Build();
await app.RunAsync();
```

Ao contrário dos servidores que usam o transporte HTTP+SSE legado, os servidores stdio:

- Não exigem configuração de servidor Web nem endpoints HTTP
- São iniciados pelo cliente como subprocessos
- Se comunicam por meio dos fluxos stdin/e stdout
- São mais simples de implementar e depurar

## Exercício: criando um servidor stdio

Para criar nosso servidor, precisamos ter duas coisas em mente:

- O cliente inicia o servidor como um subprocesso e se comunica com ele por meio de stdin/e stdout, portanto não são necessários um servidor Web nem endpoints HTTP.
- stdout é reservado para mensagens JSON-RPC, portanto todo registro em log deve ser enviado para stderr.

## Laboratório: criando um servidor MCP stdio simples

Neste laboratório, crie um servidor stdio local com ferramentas que um cliente MCP pode chamar.

### Pré-requisitos

- Python 3.10 ou posterior
- SDK MCP para Python: `pip install "mcp[cli]>=2.3.0,<3"`
- Conhecimento básico de programação assíncrona

## Principais diferenças em relação à abordagem SSE obsoleta

Aqui, a abordagem obsoleta refere-se ao transporte HTTP+SSE legado, não ao
formato de resposta SSE usado pelo HTTP Streamable.

**Transporte stdio (Padrão atual):**

- Modelo simples de subprocesso: o cliente inicia o servidor como processo filho
- Comunicação por meio de stdin/e stdout, usando mensagens JSON-RPC
- Não é necessária a configuração de um servidor HTTP
- Nenhum listener de rede para o processo do servidor local
- Depuração e desenvolvimento mais fáceis

**Transporte HTTP+SSE** (obsoleto desde
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Exigia um servidor HTTP com endpoints SSE
- Configuração mais complexa, com infraestrutura de servidor Web
- Considerações adicionais de segurança para endpoints HTTP
- Agora substituído pelo HTTP Streamable em cenários baseados na Web

### Criando um servidor com transporte stdio

Para criar nosso servidor stdio, precisamos:

1. **Importar as bibliotecas necessárias** - Precisamos dos componentes do servidor MCP e do transporte stdio
2. **Criar uma instância do servidor** - Definir o servidor com seus recursos
3. **Definir ferramentas** - Adicionar a funcionalidade que queremos expor
4. **Configurar o transporte** - Configurar a comunicação stdio
5. **Executar o servidor** - Iniciar o servidor e processar mensagens

Vamos criar isso passo a passo:

### Etapa 1: criar um servidor stdio básico

```python
import logging

from mcp.server import MCPServer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the server
server = MCPServer("example-stdio-server")

@server.tool()
def get_greeting(name: str) -> str:
    """Generate a personalized greeting"""
    return f"Hello, {name}! Welcome to MCP stdio server."

if __name__ == "__main__":
    # Run the server over the stdio transport
    server.run(transport="stdio")
```

### Etapa 2: adicionar mais ferramentas

Adicione estas funções a `server.py` antes do bloco `if __name__ == "__main__"`
. Caso contrário, o servidor será iniciado antes que elas sejam registradas.

```python
@server.tool()
def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers"""
    return a + b

@server.tool()
def calculate_product(a: int, b: int) -> int:
    """Calculate the product of two numbers"""
    return a * b

@server.tool()
def get_server_info() -> dict:
    """Get information about this MCP server"""
    return {
        "server_name": "example-stdio-server",
        "version": "1.0.0",
        "transport": "stdio",
        "capabilities": ["tools"]
    }
```

### Etapa 3: executar o servidor

Salve o código como `server.py` e execute-o pela linha de comando:

```bash
python server.py
```

O servidor será iniciado e aguardará a entrada de dados por stdin. Ele se comunica usando mensagens JSON-RPC pelo transporte stdio.

### Etapa 4: testar com o Inspector

Você pode testar seu servidor usando o MCP Inspector:

1. Inicie o Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Selecione a **era do protocolo moderno** e conecte-se ao seu servidor
3. Teste as ferramentas que você criou

## Depurando seu servidor stdio

### Usando o MCP Inspector

O MCP Inspector é uma ferramenta valiosa para depurar e testar servidores MCP. Veja como usá-lo com seu servidor stdio:

1. **Execute o Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Selecione o modo de protocolo moderno e conecte-se**, e então teste seu servidor:
   - Visualize os recursos do servidor
   - Teste ferramentas com parâmetros diferentes
   - Monitore as mensagens JSON-RPC
   - Depure problemas de conexão

Se o registro npm não disponibilizar o Inspector 2.18.0, consulte a
[alternativa de compilação do código-fonte da CLI](../13-mcp-inspector/README.md#installation).

### Usando o VS Code

O Inspector inicia seu próprio processo de servidor. Uma inicialização de depuração separada do VS Code
inicia um processo diferente, portanto os pontos de interrupção não observarão o servidor do Inspector.
Use registros em stderr ou anexe um depurador ao processo iniciado pelo
cliente.

### Dicas comuns de depuração

- Use `stderr` para registro em log; nunca grave em `stdout` porque esse fluxo é reservado para mensagens MCP
- Verifique se todas as mensagens JSON-RPC estão delimitadas por quebras de linha
- Teste primeiro com ferramentas simples, antes de adicionar funcionalidades complexas
- Use o Inspector para verificar os formatos das mensagens

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Conecte seu servidor stdio ao Claude Desktop

Depois de criar seu servidor MCP stdio, você pode conectá-lo ao Claude Desktop
como um host separado, se o cliente MCP dele for compatível com a versão do protocolo do servidor.
Para o VS Code com o Copilot, siga a
[aula do VS Code](../04-vscode/README.md) em vez disso.

### Configuração

1. **Adicione uma entrada de servidor MCP** a `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) ou `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Crie o arquivo, caso ele não exista, e preserve as entradas existentes.
   Substitua o caminho de exemplo pelo caminho absoluto para seu servidor:

   ```json
   {
     "mcpServers": {
       "example-stdio-server": {
         "command": "python",
         "args": ["path/to/your/server.py"]
       }
     }
   }
   ```

   Defina `command` como o executável do Python no ambiente em que você
   instalou as dependências do servidor. Escape as barras invertidas nos caminhos do Windows
   como `\\` em JSON.

2. **Reinicie o Claude**: Feche e reabra o Claude para carregar a nova configuração do servidor.

3. **Teste a conexão**: Inicie uma conversa com o Claude e experimente usar as ferramentas do servidor:
   - "Você pode me cumprimentar usando a ferramenta de saudação?"
   - "Calcule a soma de 15 e 27"
   - "Quais são as informações do servidor?"

### Exemplo de servidor stdio em TypeScript

A solução incluída no repositório [em TypeScript](solution/typescript/README.md) implementa estas quatro ferramentas. Este é seu ponto de entrada completo:

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### Exemplo de servidor stdio em .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);

builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

var app = builder.Build();
await app.RunAsync();

[McpServerToolType]
public class Tools
{
    [McpServerTool, Description("Get a personalized greeting")]
    public string GetGreeting(string name)
    {
        return $"Hello, {name}! Welcome to MCP stdio server.";
    }

    [McpServerTool, Description("Calculate the sum of two numbers")]
    public int CalculateSum(int a, int b)
    {
        return a + b;
    }
}
```

## Resumo

Nesta aula atualizada, você aprendeu a:

- Criar servidores MCP locais usando o transporte **stdio atual**
- Diferenciar o transporte HTTP+SSE obsoleto de stdio e HTTP Streamable
- Criar ferramentas que podem ser chamadas por clientes MCP
- Depurar seu servidor usando o MCP Inspector
- Integrar seu servidor stdio ao VS Code e ao Claude

O stdio evita abrir um listener HTTP para um processo filho local. Ele não
substitui a autorização, o design seguro de ferramentas nem o transporte HTTP moderno para
implantações remotas.


## Exercício: testando seu servidor stdio

Agora que você criou seu servidor stdio, vamos testá-lo para garantir que funciona corretamente.

### Pré-requisitos

1. Tenha Node.js e npm disponíveis para o Inspector 2.18.0.
2. Salve o código do servidor como `server.py`.

### Testando com o Inspector

1. **Inicie o Inspector com seu servidor**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Abra a interface Web**, selecione o modo de protocolo moderno e conecte-se.

3. **Teste as ferramentas**: 
   - Experimente a ferramenta `get_greeting` com nomes diferentes
   - Teste a ferramenta `calculate_sum` com vários números
   - Chame a ferramenta `get_server_info` para ver os metadados do servidor

4. **Monitore a comunicação**: O Inspector mostra as mensagens JSON-RPC trocadas entre o cliente e o servidor.

### O que você deve ver

Quando seu servidor for iniciado corretamente, você deverá ver:
- Os recursos do servidor listados no Inspector
- Ferramentas disponíveis para teste
- Trocas de mensagens JSON-RPC bem-sucedidas
- Respostas das ferramentas exibidas na interface

### Problemas comuns e soluções

**O servidor não inicia:**
- Verifique se todas as dependências estão instaladas: `pip install "mcp[cli]>=2.3.0,<3"`
- Verifique a sintaxe e a indentação do Python
- Procure mensagens de erro no console

**As ferramentas não aparecem:**
- Verifique se os decoradores `@server.tool()` estão presentes
- Confira se as funções das ferramentas estão definidas antes de `main()`
- Verifique se o servidor está configurado corretamente

**Problemas de conexão:**
- Verifique se o servidor está usando o transporte stdio corretamente
- Confira se nenhum outro processo está causando interferência
- Verifique a sintaxe do comando do Inspector

## Tarefa

Adicione uma ferramenta local ao seu servidor e teste-a com várias entradas. Se você
optar por chamar uma API externa, evite enviar dados confidenciais e trate a resposta dela
como não confiável.
## Solução

[Solução](./solution/README.md) Veja uma possível solução com código funcional.

## Principais conclusões

As principais conclusões deste capítulo são as seguintes:

- O transporte stdio é o mecanismo recomendado para servidores MCP locais.
- O transporte stdio permite a comunicação contínua entre servidores e clientes MCP usando fluxos de entrada e saída padrão.
- Você pode usar o Inspector e o Visual Studio Code para consumir servidores stdio diretamente, simplificando a depuração e a integração.

## Verifique sua compreensão

Onde um servidor stdio deve gravar os registros de diagnóstico? Use stderr; stdout transporta
as mensagens MCP para o cliente.

## Exemplos 

- [Calculadora em Java](../samples/java/calculator/README.md)
- [Calculadora em .NET](../../../../03-GettingStarted/samples/csharp)
- [Calculadora em JavaScript](../samples/javascript/README.md)
- [Calculadora em TypeScript](../samples/typescript/README.md)
- [Calculadora em Python](../../../../03-GettingStarted/samples/python) 

## Próximos passos

Agora que você aprendeu a criar servidores MCP com o transporte stdio, pode explorar tópicos mais avançados:

- **Próximo**: [Transmissão HTTP com MCP (HTTP Streamable)](../06-http-streaming/README.md) - Saiba mais sobre o outro mecanismo de transporte compatível com servidores remotos
- **Avançado**: [Práticas recomendadas de segurança do MCP](../../02-Security/README.md) - Implemente segurança em seus servidores MCP
- **Produção**: [Estratégias de implantação](../09-deployment/README.md) - Implante seus servidores para uso em produção

## Recursos adicionais

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [Especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Especificação atual
- [Documentação do SDK MCP](https://github.com/modelcontextprotocol) - Referências do SDK para todas as linguagens
- [Exemplos da comunidade](../../06-CommunityContributions/README.md) - Mais exemplos de servidores da comunidade

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->