# Servidor MCP com transporte stdio

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Principiante. **Tempo estimado:** 45–90 minutos, sem contar a configuração.
**Pré-requisito:** [O seu primeiro servidor](../01-first-server/README.md).

**Percurso:** [Anterior: VS Code](../04-vscode/README.md) |
[Seguinte: Streamable HTTP](../06-http-streaming/README.md).

Utilize **stdio** quando um cliente inicia um processo de servidor local. Utilize
**Streamable HTTP** para um servidor alojado separadamente, com autenticação
e controlos de segurança HTTP. Nenhum dos transportes é universalmente mais seguro
ou mais rápido; escolha de acordo com os limites da sua implementação.

O transporte stdio transmite mensagens MCP através da entrada e da saída padrão
do processo subordinado. O transporte HTTP+SSE legado está obsoleto; isso não
significa que as respostas SSE do Streamable HTTP atual estejam obsoletas.

## Descrição geral

Esta lição aborda a criação e utilização de servidores MCP com o transporte stdio.

## Objetivos de aprendizagem

No final desta lição, será capaz de:

- Criar um servidor MCP com o transporte stdio.
- Depurar um servidor MCP com o Inspector.
- Utilizar um servidor MCP com o Visual Studio Code.
- Escolher stdio para um processo local gerido pelo cliente e HTTP para um servidor alojado.


## Transporte stdio — Como funciona

O transporte stdio é um dos dois transportes padrão na especificação MCP
`2026-07-28`. Eis como funciona:

- **Comunicação simples**: O servidor lê mensagens JSON-RPC a partir da entrada padrão (`stdin`) e envia mensagens para a saída padrão (`stdout`).
- **Baseado em processos**: O cliente inicia o servidor MCP como um subprocesso.
- **Formato das mensagens**: As mensagens são pedidos, notificações ou respostas JSON-RPC individuais, delimitados por novas linhas.
- **Registo**: O servidor PODE escrever cadeias UTF-8 na saída de erro padrão (`stderr`) para fins de registo.

### Requisitos principais:
- As mensagens TÊM de ser delimitadas por novas linhas e NÃO PODEM conter novas linhas incorporadas
- O servidor NÃO PODE escrever nada em `stdout` que não seja uma mensagem MCP válida
- O cliente NÃO PODE escrever nada no `stdin` do servidor que não seja uma mensagem MCP válida

### TypeScript

O [exemplo de TypeScript](#typescript-stdio-server-example) utiliza a entrada de serviço moderna em vez de uma ligação de handshake legada.
em vez de uma ligação de handshake legada.

### Python

O [laboratório de Python](#step-1-create-a-basic-stdio-server) cria um `MCPServer`
(chamado `FastMCP` no SDK 1.x), regista ferramentas com decoradores e inicia o transporte
stdio com `server.run(transport="stdio")`.

### .NET

Este fragmento configura o transporte; o exemplo completo abaixo também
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

Ao contrário dos servidores que utilizam o transporte HTTP+SSE legado, os servidores stdio:

- Não precisam de configuração de servidor Web nem de pontos finais HTTP
- São iniciados pelo cliente como subprocessos
- Comunicam através dos fluxos stdin/e stdout
- São mais simples de implementar e depurar

## Exercício: Criar um servidor stdio

Para criar o nosso servidor, temos de ter em conta duas coisas:

- O cliente inicia o servidor como um subprocesso e comunica com ele através de stdin/e stdout, pelo que não são necessários um servidor Web nem pontos finais HTTP.
- stdout está reservado para mensagens JSON-RPC; por isso, todos os registos têm de ser enviados para stderr.

## Laboratório: Criar um servidor MCP stdio simples

Neste laboratório, crie um servidor stdio local com ferramentas que um cliente MCP possa chamar.

### Pré-requisitos

- Python 3.10 ou posterior
- SDK MCP para Python: `pip install "mcp[cli]>=2.3.0,<3"`
- Conhecimentos básicos de programação assíncrona

## Principais diferenças em relação à abordagem SSE obsoleta

Aqui, a abordagem obsoleta refere-se ao transporte HTTP+SSE legado, não ao
formato de resposta SSE utilizado pelo Streamable HTTP.

**Transporte stdio (Padrão atual):**

- Modelo simples de subprocessos — o cliente inicia o servidor como processo subordinado
- Comunicação através de stdin/e stdout com mensagens JSON-RPC
- Não é necessária a configuração de um servidor HTTP
- Não é necessário um ponto de escuta de rede para o processo do servidor local
- Depuração e desenvolvimento mais simples

**Transporte HTTP+SSE** (obsoleto desde
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Servidor HTTP obrigatório com pontos finais SSE
- Configuração mais complexa, com infraestrutura de servidor Web
- Considerações adicionais de segurança para pontos finais HTTP
- Agora substituído pelo Streamable HTTP em cenários baseados na Web

### Criar um servidor com transporte stdio

Para criar o nosso servidor stdio, temos de:

1. **Importar as bibliotecas necessárias** - Precisamos dos componentes do servidor MCP e do transporte stdio
2. **Criar uma instância do servidor** - Definir o servidor e as respetivas capacidades
3. **Definir ferramentas** - Adicionar a funcionalidade que pretendemos expor
4. **Configurar o transporte** - Configurar a comunicação stdio
5. **Executar o servidor** - Iniciar o servidor e processar mensagens

Vamos construir isto passo a passo:

### Passo 1: Criar um servidor stdio básico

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

### Passo 2: Adicionar mais ferramentas

Adicione estas funções a `server.py` antes do bloco `if __name__ == "__main__"`
. Caso contrário, o servidor é iniciado antes de as funções serem registadas.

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

### Passo 3: Executar o servidor

Guarde o código como `server.py` e execute-o a partir da linha de comandos:

```bash
python server.py
```

O servidor será iniciado e aguardará a entrada de dados através de stdin. Comunica através de mensagens JSON-RPC pelo transporte stdio.

### Passo 4: Testar com o Inspector

Pode testar o seu servidor com o MCP Inspector:

1. Inicie o Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Selecione a era do protocolo **moderna** e ligue-se ao seu servidor
3. Teste as ferramentas que criou

## Depurar o servidor stdio

### Utilizar o MCP Inspector

O MCP Inspector é uma ferramenta útil para depurar e testar servidores MCP. Eis como utilizá-lo com o seu servidor stdio:

1. **Execute o Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Selecione o modo de protocolo moderno e estabeleça a ligação**, e, em seguida, teste o seu servidor:
   - Veja as capacidades do servidor
   - Teste ferramentas com diferentes parâmetros
   - Monitorize as mensagens JSON-RPC
   - Depure problemas de ligação

Se o seu registo npm não disponibilizar o Inspector 2.18.0, consulte a
[alternativa de compilação a partir do código-fonte da CLI](../13-mcp-inspector/README.md#installation).

### Utilizar o VS Code

O Inspector inicia o seu próprio processo de servidor. Uma sessão de depuração separada do VS Code
inicia um processo diferente, pelo que os respetivos pontos de interrupção não irão observar o servidor do
Inspector. Utilize registos stderr ou associe um depurador ao processo iniciado pelo
cliente.

### Sugestões comuns de depuração

- Utilize `stderr` para registos — nunca escreva em `stdout` uma vez que está reservado para mensagens MCP
- Certifique-se de que todas as mensagens JSON-RPC estão delimitadas por novas linhas
- Comece por testar ferramentas simples antes de adicionar funcionalidades complexas
- Utilize o Inspector para verificar os formatos das mensagens

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Ligar o servidor stdio ao Claude Desktop

Depois de criar o seu servidor MCP stdio, pode ligá-lo ao Claude Desktop
como anfitrião separado, se o respetivo cliente MCP for compatível com a versão do protocolo do servidor.
Para o VS Code com Copilot, siga a
[lição do VS Code](../04-vscode/README.md) em vez disso.

### Configuração

1. **Adicione uma entrada de servidor MCP** a `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) ou `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Crie o ficheiro se ainda não existir e mantenha as entradas já existentes.
   Substitua o caminho de exemplo pelo caminho absoluto para o seu servidor:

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

   Defina `command` com o executável Python do ambiente onde
   instalou as dependências do servidor. Nas localizações do Windows, escape as barras invertidas
   como `\\` em JSON.

2. **Reinicie o Claude**: Feche e volte a abrir o Claude para carregar a nova configuração do servidor.

3. **Teste a ligação**: Inicie uma conversa com o Claude e experimente utilizar as ferramentas do servidor:
   - «Podes cumprimentar-me com a ferramenta de saudação?»
   - «Calcula a soma de 15 e 27»
   - «Quais são as informações do servidor?»

### Exemplo de servidor stdio em TypeScript

A solução [TypeScript](solution/typescript/README.md) incluída no repositório implementa estas quatro ferramentas. O ponto de entrada completo é:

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

Nesta lição atualizada, aprendeu a:

- Criar servidores MCP locais com o transporte **stdio atual**
- Distinguir o transporte HTTP+SSE obsoleto de stdio e Streamable HTTP
- Criar ferramentas que podem ser chamadas por clientes MCP
- Depurar o seu servidor com o MCP Inspector
- Integrar o servidor stdio com o VS Code e o Claude

Stdio evita abrir um ponto de escuta HTTP para um processo subordinado local. Não
substitui a autorização, a conceção segura de ferramentas ou o transporte HTTP moderno para
implementações remotas.


## Exercício: Testar o servidor stdio

Agora que criou o seu servidor stdio, vamos testá-lo para garantir que funciona corretamente.

### Pré-requisitos

1. Tenha o Node.js e o npm disponíveis para o Inspector 2.18.0.
2. Guarde o código do servidor como `server.py`.

### Testar com o Inspector

1. **Inicie o Inspector com o seu servidor**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Abra a interface Web**, selecione o modo de protocolo moderno e estabeleça a ligação.

3. **Teste as ferramentas**: 
   - Experimente a ferramenta `get_greeting` com nomes diferentes
   - Teste a ferramenta `calculate_sum` com vários números
   - Chame a ferramenta `get_server_info` para ver os metadados do servidor

4. **Monitorize a comunicação**: O Inspector mostra as mensagens JSON-RPC trocadas entre o cliente e o servidor.

### O que deverá ver

Quando o servidor for iniciado corretamente, deverá ver:
- As capacidades do servidor listadas no Inspector
- Ferramentas disponíveis para teste
- Trocas de mensagens JSON-RPC bem-sucedidas
- Respostas das ferramentas apresentadas na interface

### Problemas comuns e soluções

**O servidor não inicia:**
- Verifique se todas as dependências estão instaladas: `pip install "mcp[cli]>=2.3.0,<3"`
- Verifique a sintaxe e a indentação do Python
- Procure mensagens de erro na consola

**As ferramentas não aparecem:**
- Certifique-se de que os decoradores `@server.tool()` estão presentes
- Verifique se as funções das ferramentas estão definidas antes de `main()`
- Confirmar que o servidor está corretamente configurado

**Problemas de ligação:**
- Certifique-se de que o servidor está a utilizar corretamente o transporte stdio
- Verifique se outros processos não estão a causar interferências
- Verifique a sintaxe do comando do Inspector

## Trabalho

Adicione uma ferramenta local ao seu servidor e teste-a com várias entradas. Se
optar por chamar uma API externa, evite enviar dados confidenciais e trate a respetiva
resposta como não fiável.
## Solução

[Solução](./solution/README.md) Eis uma possível solução com código funcional.

## Principais conclusões

As principais conclusões deste capítulo são as seguintes:

- O transporte stdio é o mecanismo recomendado para servidores MCP locais.
- O transporte stdio permite uma comunicação fluida entre servidores e clientes MCP através dos fluxos de entrada e saída padrão.
- Pode utilizar tanto o Inspector como o Visual Studio Code para consumir diretamente servidores stdio, o que facilita a depuração e a integração.

## Verifique a sua compreensão

Onde deve um servidor stdio escrever os registos de diagnóstico? Utilize stderr; stdout transporta
as mensagens MCP para o cliente.

## Exemplos 

- [Calculadora Java](../samples/java/calculator/README.md)
- [Calculadora .NET](../../../../03-GettingStarted/samples/csharp)
- [Calculadora JavaScript](../samples/javascript/README.md)
- [Calculadora TypeScript](../samples/typescript/README.md)
- [Calculadora Python](../../../../03-GettingStarted/samples/python) 

## O que se segue

Agora que aprendeu a criar servidores MCP com o transporte stdio, pode explorar tópicos mais avançados:

- **Seguinte**: [Transmissão HTTP com MCP (Streamable HTTP)](../06-http-streaming/README.md) - Saiba mais sobre o outro mecanismo de transporte suportado para servidores remotos
- **Avançado**: [Boas práticas de segurança do MCP](../../02-Security/README.md) - Implemente segurança nos seus servidores MCP
- **Produção**: [Estratégias de implementação](../09-deployment/README.md) - Implemente os seus servidores em produção

## Recursos adicionais

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [Especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Especificação atual
- [Documentação do SDK MCP](https://github.com/modelcontextprotocol) - Referências do SDK para todas as linguagens
- [Exemplos da comunidade](../../06-CommunityContributions/README.md) - Mais exemplos de servidores da comunidade

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->