# HTTP Streamable com Model Context Protocol (MCP)

Esta lição destina-se à [especificação MCP de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Iniciante. **Estimativa de duração:** 45–90 minutos, sem contar a configuração.
**Pré-requisito:** [O transporte stdio](../05-stdio-server/README.md) e
conhecimentos básicos de HTTP.

**Percurso:** [Anterior: transporte stdio](../05-stdio-server/README.md) |
[Seguinte: MCP Inspector](../13-mcp-inspector/README.md).

Esta lição apresenta o streaming com HTTP Streamable. Os exemplos locais utilizam
HTTP em loopback; uma implementação remota requer HTTPS e autorização adequada
e controlos de rede. Vai explorar transportes, notificações de progresso e a
migração do transporte HTTP+SSE mais antigo.

## O que vai aprender

- Escolher entre stdio e HTTP Streamable para uma implementação.
- Explicar as notificações de progresso associadas a pedidos.
- Executar um exemplo HTTP local e identificar os controlos necessários para uma implementação remota.

> [!NOTE]
> As soluções incluídas no repositório destinam-se à **Especificação MCP `2026-07-28`**.
> Os pedidos HTTP Streamable atuais são autónomos
> pedidos POST com `MCP-Protocol-Version` e `Mcp-Method` cabeçalhos, além de
> `Mcp-Name` quando necessário. Consulte
> [O que mudou no MCP: a especificação de 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> antes de utilizar estes exemplos numa nova implementação.

## Mecanismos de transporte e streaming no MCP

Esta secção explora os diferentes mecanismos de transporte disponíveis no MCP e o seu papel na disponibilização de capacidades de streaming para a comunicação em tempo real entre clientes e servidores.

### O que é um mecanismo de transporte?

Um mecanismo de transporte define a forma como os dados são trocados entre o cliente e o servidor. O MCP suporta vários tipos de transporte para se adaptar a diferentes ambientes e requisitos:

- **stdio**: entrada padrão/e saída padrão, adequado para ferramentas locais e baseadas na linha de comandos. Simples, mas inadequado para a Web ou para a cloud.
- **HTTP+SSE**: O transporte remoto legado, obsoleto no MCP `2025-03-26`
    e substituído pelo HTTP Streamable. Não o utilize em novas implementações.
- **HTTP Streamable**: Transporte moderno de streaming baseado em HTTP, que suporta notificações e oferece maior escalabilidade. Recomendado para a maioria dos cenários de produção e cloud.

### Tabela comparativa

Consulte a tabela comparativa abaixo para compreender as diferenças entre estes mecanismos de transporte:

| Transporte | Estado | Notificações | Utilização típica |
|---|---|---|---|
| stdio | Atual | Sim | Subprocessos locais |
| HTTP+SSE | Obsoleto | Sim | Implementações remotas legadas |
| HTTP Streamable | Atual | Sim | Servidores remotos e na cloud |

> **Sugestão:** A escolha do transporte adequado afeta o desempenho, a escalabilidade e a experiência do utilizador. **O HTTP Streamable** é recomendado para aplicações modernas, escaláveis e preparadas para a cloud.

Os transportes padrão são stdio e HTTP Streamable. O HTTP+SSE só aparece em
exemplos mais antigos.

## Streaming: conceitos e motivação

Compreender os conceitos fundamentais e as motivações por detrás do streaming é essencial para implementar sistemas eficazes de comunicação em tempo real.

**O streaming** é uma técnica de programação de redes que permite enviar e receber dados em blocos pequenos e manejáveis, ou como uma sequência de eventos, em vez de esperar que uma resposta completa esteja pronta. É especialmente útil para:

- Ficheiros ou conjuntos de dados grandes.
- Atualizações em tempo real (por exemplo, chat e barras de progresso).
- Cálculos de longa duração em que pretende manter o utilizador informado.

Eis o que precisa de saber, em termos gerais, sobre o streaming:

- Os dados são entregues progressivamente, não todos de uma vez.
- O cliente pode processar os dados à medida que chegam.
- Reduz a latência aparente e melhora a experiência do utilizador.

### Porquê utilizar streaming?

As razões para utilizar streaming são as seguintes:

- Os utilizadores recebem feedback imediatamente, não apenas no final
- Permite aplicações em tempo real e interfaces de utilizador reativas
- Utilização mais eficiente dos recursos de rede e de computação

### Exemplo: streaming HTTP genérico e MCP atual

O exemplo em Python utiliza o MCP atual. A breve comparação com Java WebFlux
abaixo é HTTP genérico, **não uma implementação MCP**: o respetivo ponto final GET
não implementa descoberta, ferramentas nem metadados de pedidos. Para obter
implementações MCP completas e atuais em Java, utilize o [guia de servidor e cliente](solution/java/README.md),
que comunica o progresso durante uma `calculate` chamada de ferramenta.

#### Python

**Servidor (Python, utilizando a aplicação HTTP oficial do MCP):**

```python
"""Stateless MCP Streamable HTTP with request-scoped progress."""

import asyncio

from mcp.server import MCPServer
from mcp.server.mcpserver import Context
from mcp.server.transport_security import TransportSecuritySettings

mcp = MCPServer("File processing")
security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)


@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}


app = mcp.streamable_http_app(
    stateless_http=True, transport_security=security, host="127.0.0.1",
)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
```

**Cliente (Python, utilizando o cliente oficial do MCP):**

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

O servidor envia três notificações de progresso antes de devolver um único
resultado de ferramenta completo. O SDK gere o fluxo da resposta POST e associa
o progresso ao callback da chamada. Não é necessária uma dependência de `requests` ou do FastAPI.

#### Java

**Servidor (Java, utilizando Spring Boot e Server-Sent Events):**

```java
@RestController
public class CalculatorController {

    @GetMapping(value = "/calculate", produces = MediaType.TEXT_EVENT_STREAM_VALUE)
    public Flux<ServerSentEvent<String>> calculate(@RequestParam double a,
                                                   @RequestParam double b,
                                                   @RequestParam String op) {
        
        double result;
        switch (op) {
            case "add": result = a + b; break;
            case "sub": result = a - b; break;
            case "mul": result = a * b; break;
            case "div": result = b != 0 ? a / b : Double.NaN; break;
            default: result = Double.NaN;
        }

        return Flux.<ServerSentEvent<String>>just(
                    ServerSentEvent.<String>builder()
                        .event("info")
                        .data("Calculating: " + a + " " + op + " " + b)
                        .build(),
                    ServerSentEvent.<String>builder()
                        .event("result")
                        .data(String.valueOf(result))
                        .build()
                )
                .delayElements(Duration.ofSeconds(1));
    }
}
```

**Cliente (Java, utilizando Spring WebFlux WebClient):**

```java
@SpringBootApplication
public class CalculatorClientApplication implements CommandLineRunner {

    private final WebClient client = WebClient.builder()
            .baseUrl("http://localhost:8080")
            .build();

    @Override
    public void run(String... args) {
        client.get()
                .uri(uriBuilder -> uriBuilder
                        .path("/calculate")
                        .queryParam("a", 7)
                        .queryParam("b", 5)
                        .queryParam("op", "mul")
                        .build())
                .accept(MediaType.TEXT_EVENT_STREAM)
                .retrieve()
                .bodyToFlux(String.class)
                .doOnNext(System.out::println)
                .blockLast();
    }
}
```

**Notas sobre a implementação em Java:**

- Utiliza a pilha reativa do Spring Boot com `Flux` para streaming
- `ServerSentEvent` disponibiliza streaming de eventos estruturados com tipos de eventos
- `WebClient` com `bodyToFlux()` permite o consumo reativo do streaming
- `delayElements()` simula o tempo de processamento entre eventos
- Os eventos podem ter tipos (`info`, `result`) para facilitar o processamento pelo cliente

### Comparação: streaming clássico e streaming MCP

As diferenças entre o funcionamento do streaming de forma «clássica» e o seu funcionamento no MCP podem ser representadas da seguinte forma:

| Funcionalidade                | Streaming HTTP clássico         | Streaming MCP (Notificações)      |
|------------------------|-------------------------------|-------------------------------------|
| Resposta principal          | Em blocos                       | Única, no final                      |
| Atualizações de progresso       | Enviadas como blocos de dados           | Enviadas como notificações               |
| Requisitos do cliente    | Tem de processar o fluxo           | Callback de progresso do SDK por chamada      |
| Caso de utilização               | Ficheiros grandes, fluxos de tokens de IA | Progresso associado ao pedido             |

### Recomendações

Escolha entre um ponto final HTTP genérico, como a `/calculate`
comparação em Java, e MCP, consoante o contrato do cliente. Um ponto final genérico pode ser adequado para
fluxos de dados simples; as notificações de progresso do MCP ajudam a comunicar o estado de
chamadas de ferramentas de longa duração, mantendo separado o resultado final.

## Streaming no MCP

No MCP, a resposta final da ferramenta continua a ser um resultado JSON-RPC completo.
Enquanto um pedido está em execução, o respetivo fluxo de resposta pode transportar
`notifications/progress` mensagens associadas ao token de progresso desse pedido.

### Como funciona

O resultado principal continua a ser enviado como uma única resposta. No entanto, podem ser enviadas notificações como mensagens separadas durante o processamento, atualizando assim o cliente em tempo real. O cliente tem de conseguir processar e apresentar estas notificações.

### Exercício: consumir progresso associado ao pedido

Inicie o [servidor Python local](./solution/python/README.md). Este cliente
utiliza a ferramenta `process_files` incluída no repositório, em vez de presumir que um serviço externo
alojado suporta a especificação atual. Nenhum dado sai do loopback.

Com CPython 3.13.17 e um ambiente virtual ativado, instale o SDK:

```sh
python -m pip install "mcp==2.3.0"
```

Guarde isto como `progress_client.py` e execute `python progress_client.py`:

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

Espere três atualizações de progresso crescentes, seguidas do resultado completo do ficheiro.
O script verifica `is_error` porque uma ferramenta pode falhar mesmo quando o HTTP é bem-sucedido.
O progresso pertence a esta resposta POST; não é necessária uma sessão de protocolo
persistente, um fluxo GET autónomo nem um identificador de sessão.

## O que é uma notificação?

Dissemos «notificação». O que significa isso no contexto do MCP?

Uma notificação é uma mensagem JSON-RPC que não tem um `id` e não
recebe uma resposta. O MCP utiliza notificações para progresso, cancelamento e
outros eventos unidirecionais.

O MCP `2026-07-28` não tem handshake de inicialização nem
`notifications/initialized`. O SDK envia metadados do pedido de forma independente
em cada operação.

Uma notificação tem o seguinte aspeto enquanto mensagem JSON:

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/progress",
  "params": {
    "progressToken": "request-42",
    "progress": 1,
    "total": 3,
    "message": "Processed file 1"
  }
}
```

O cliente fornece o token de progresso nos metadados do pedido que inicia a operação.
Utilize callbacks de progresso do SDK, em vez de construir tokens manualmente.
O progresso não é um canal fora de banda: pertence ao pedido ativo.
Para diagnósticos, utilize stderr com stdio ou observabilidade estruturada, como
OpenTelemetry, e não a funcionalidade de registo do protocolo, que está obsoleta.

## Implementar notificações no MCP

Para implementar notificações no MCP, tem de configurar os lados do servidor e do cliente para processarem atualizações em tempo real. Isto permite à aplicação fornecer feedback imediato aos utilizadores durante operações de longa duração.

### Lado do servidor: enviar notificações

Comecemos pelo lado do servidor. No MCP, define ferramentas que podem enviar notificações enquanto processam pedidos. O servidor utiliza o objeto de contexto (normalmente `ctx`) para enviar mensagens ao cliente.

#### Python

```python
from mcp.server.mcpserver import Context

@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}
```

A ferramenta `process_files` comunica o progresso durante o processamento dos ficheiros.
`ctx.report_progress(...)` envia `notifications/progress`; não utiliza
o callback de registo obsoleto.

Mantenha o streaming da resposta HTTP ativado para o progresso e forneça um
`progress_callback` ao chamar a ferramenta. O servidor incluído no repositório é executado da seguinte forma:

```python
# app was built with stateless_http=True and Host/Origin checks.
import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)
```

#### .NET

```csharp
using System.ComponentModel;
using ModelContextProtocol;
using ModelContextProtocol.Server;

[McpServerToolType]
public sealed class FileTools
{
    [McpServerTool, Description("A tool that sends progress notifications")]
    public static async Task<string> ProcessFiles(
        string message,
        IProgress<ProgressNotificationValue> progress,
        CancellationToken cancellationToken)
    {
        for (int i = 1; i <= 3; i++)
        {
            progress.Report(new ProgressNotificationValue
            {
                Progress = i,
                Total = 3,
                Message = $"Processing file {i}/3..."
            });
            await Task.Delay(500, cancellationToken);
        }

        return $"Done: {message}";
    }
}
```

Neste exemplo em .NET, a ferramenta `ProcessFiles` é marcada com o atributo `[McpServerTool]` e envia três notificações de progresso ao cliente à medida que processa cada ficheiro. O SDK injeta automaticamente o parâmetro `IProgress<ProgressNotificationValue>` automaticamente (não aparece no esquema de entrada da ferramenta), e cada chamada `progress.Report(...)` envia uma mensagem `notifications/progress` ao cliente.

Para ativar notificações no servidor MCP .NET, certifique-se de que está a utilizar o transporte HTTP Streamable do pacote `ModelContextProtocol.AspNetCore` :

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Configuration["AllowedHosts"] = "localhost;127.0.0.1;[::1]";
builder.WebHost.UseUrls("http://127.0.0.1:5000");

builder.Services
    .AddMcpServer()
    .WithHttpTransport(options => options.Stateless = true)
    .WithTools<FileTools>();

var app = builder.Build();
app.Use(async (context, next) =>
{
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 &&
        (origin.Count != 1 || !string.Equals(origin[0],
            $"{context.Request.Scheme}://{context.Request.Host}", StringComparison.OrdinalIgnoreCase)))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    await next(context);
});
app.MapMcp("/mcp");
app.Run();
```

### Lado do cliente: receber notificações

O cliente tem de implementar um processador de mensagens para processar e apresentar as notificações à medida que chegam.

#### Python

No cliente do [exercício](#exercise-consume-request-scoped-progress),
`show_progress` processa o progresso da chamada. A descoberta explícita através do protocolo instala
as capacidades do servidor antes da `call_tool`; o SDK associa as atualizações
ao pedido que iniciou a operação.

#### .NET

```csharp
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var transport = new HttpClientTransport(new()
{
    Endpoint = new Uri("http://127.0.0.1:5000/mcp")
});

await using var client = await McpClient.CreateAsync(transport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

// Handle progress notifications as they arrive
var progress = new Progress<ProgressNotificationValue>(p =>
    Console.WriteLine($"NOTIFICATION: {p.Progress}/{p.Total} {p.Message}"));

var result = await client.CallToolAsync(
    "process_files",
    new Dictionary<string, object?> { ["message"] = "hello" },
    progress);

Console.WriteLine(result.Content.OfType<TextContentBlock>().First().Text);
```

Neste exemplo em .NET, o cliente passa um processador de `IProgress<ProgressNotificationValue>`
a `CallToolAsync`. O SDK associa um token de progresso ao pedido
e encaminha as mensagens `notifications/progress` correspondentes para esse processador.
A calendarização dos callbacks pode afetar o momento em que a saída aparece. Para outros tipos de
notificação, pode registar um processador com `client.RegisterNotificationHandler(...)`.

Para HTTP Streamable, mantenha ativado o streaming da resposta e forneça um callback de progresso
no pedido. O stdio também suporta notificações.

## Notificações de progresso e cenários

Esta secção explica o conceito de notificações de progresso no MCP, a sua importância e como implementá-las com HTTP Streamable. Inclui também um exercício prático para consolidar os seus conhecimentos.

As notificações de progresso são mensagens em tempo real enviadas pelo servidor ao cliente durante operações de longa duração. Em vez de esperar que todo o processo termine, o servidor mantém o cliente atualizado sobre o estado atual. Isto melhora a transparência e a experiência do utilizador, além de facilitar a depuração.

**Exemplo:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Como implementar notificações de progresso

Eis como pode implementar notificações de progresso no MCP:

- **No servidor:** Utilize `ctx.report_progress(progress, total, message)` à medida que
  cada item é processado, antes de devolver o resultado final.
- **No cliente:** Implemente um processador de mensagens que detete e apresente as notificações à medida que chegam. Este processador distingue as notificações do resultado final.

O [exercício](#exercise-consume-request-scoped-progress) inclui um cliente Python completo e uma ligação para o respetivo
servidor.

## Considerações de segurança

A segurança deve ser uma prioridade máxima ao implementar qualquer servidor, sobretudo ao utilizar transportes baseados em HTTP, como o HTTP Streamable no MCP.

Ao implementar servidores MCP com transportes baseados em HTTP, a segurança torna-se uma preocupação primordial que exige atenção cuidadosa a vários vetores de ataque e mecanismos de proteção.

### Descrição geral

A segurança é fundamental ao expor servidores MCP através de HTTP. O HTTP Streamable introduz novas superfícies de ataque e requer uma configuração cuidadosa.

Eis algumas considerações de segurança importantes:

- **Validação de Host e Origin**: Valide o host HTTP e qualquer cabeçalho `Origin`
  conforme exigido pelo transporte, para ajudar a proteger contra ataques de DNS rebinding.
  As verificações de Origin não são autenticação; os clientes que não sejam browsers podem omitir o cabeçalho.
- **Associação ao loopback**: Para desenvolvimento local, associe-se a um endereço de loopback
  como `127.0.0.1` em vez de uma interface pública.
- **Autenticação**: Implemente autenticação (por exemplo, chaves API ou OAuth) para implementações em produção.
- **CORS**: Configure o Cross-Origin Resource Sharing (CORS) com políticas que restrinjam o acesso.
- **HTTPS**: Utilize HTTPS em produção para encriptar o tráfego.

### Práticas recomendadas

Além disso, eis algumas práticas recomendadas a seguir ao implementar a segurança no seu servidor MCP com streaming:

- Nunca confie em pedidos recebidos sem os validar.
- Monitorize o acesso e os erros sem registar credenciais nem dados sensíveis de entrada.
- Atualize regularmente as dependências para corrigir vulnerabilidades de segurança.

### Desafios

Irá enfrentar alguns desafios ao implementar a segurança em servidores MCP com streaming:

- Equilibrar a segurança com a facilidade de desenvolvimento
- Garantir a compatibilidade com vários ambientes de cliente

## Migrar de SSE para HTTP Streamable

Para aplicações que utilizam o transporte HTTP+SSE legado, migre para Streamable
HTTP. Server-Sent Events (SSE) continuam a ser um formato de resposta no Streamable HTTP.

### Porquê atualizar?

Utilize o Streamable HTTP moderno para servidores MCP remotos. O SSE ainda pode codificar
o progresso numa resposta POST; não é motivo para manter o transporte HTTP+SSE
autónomo preterido nem uma sessão de protocolo.

### Passos da migração

Eis como migrar de HTTP+SSE para Streamable HTTP:

- **Atualize o servidor** para a aplicação HTTP sem estado apresentada na solução incluída no repositório.
- **Fixe a versão do cliente** em `2026-07-28` e descubra explicitamente as capacidades reais.
- **Associe uma função de retorno de chamada de progresso** a cada chamada de ferramenta de longa duração.
- **Teste o contrato de comunicação**: metadados do pedido, cabeçalhos de encaminhamento, resultados completos,
  erros de versão não suportada e verificações de Host/e Origin.

### Manutenção da compatibilidade

Estes exemplos rejeitam a negociação legada em vez de recorrerem silenciosamente a uma versão anterior.
Migre os clientes e os servidores em conjunto. Se for necessário um ponto final
de compatibilidade separado para produção, isole-o e documente a sua descontinuação; não faz
parte destes exemplos conformes com a especificação atual.

### Desafios

Certifique-se de que aborda os seguintes desafios durante a migração:

- Garantir que todos os clientes são atualizados
- Lidar com diferenças na entrega de notificações

### Tarefa: crie a sua própria aplicação MCP de transmissão em fluxo

**Cenário:**
Crie um servidor e um cliente MCP em que o servidor processe uma lista de itens (por exemplo, ficheiros ou documentos) e envie uma notificação por cada item processado. O cliente deve apresentar cada notificação à medida que chega.

**Passos:**

1. Implemente uma ferramenta de servidor que processe uma lista e envie notificações para cada item.
2. Implemente um cliente com uma função de retorno de chamada de progresso por chamada para apresentar as atualizações.
3. Teste a sua implementação executando o servidor e o cliente e observe as notificações.

[Solução](./solution/README.md)

## Resumo

O Streamable HTTP envia pedidos autónomos e pode devolver notificações de progresso
enquanto um pedido está em execução. Os exemplos de loopback local precisam de
controlos de segurança adicionais antes da implementação remota.

## Verifique a sua compreensão

Onde chegam as notificações de progresso associadas ao pedido? No fluxo de resposta
do pedido que as originou, antes da resposta final.

## Leitura adicional e próximos passos

Para continuar a sua aprendizagem sobre a transmissão em fluxo no MCP e aprofundar os seus conhecimentos, esta secção apresenta recursos adicionais e próximos passos sugeridos para criar aplicações mais avançadas.

### Leitura adicional

- [Microsoft: ler fluxos de resposta HTTP em .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS no ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: pedidos em fluxo](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Próximos passos

- Experimente criar ferramentas MCP mais avançadas que utilizem a transmissão em fluxo para análises em tempo real, conversação ou edição colaborativa.
- Explore a integração da transmissão em fluxo do MCP com estruturas de frontend (React, Vue, etc.) para atualizações da interface do utilizador em tempo real.
- Seguinte: [Depuração com o MCP Inspector](../13-mcp-inspector/README.md).
- Opcional: [Utilize o Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->