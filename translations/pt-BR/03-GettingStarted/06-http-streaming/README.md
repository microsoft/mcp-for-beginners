# HTTP Streamable com Model Context Protocol (MCP)

Esta lição tem como referência [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Iniciante. **Estimativa de planejamento:** 45–90 minutos, sem contar a configuração.
**Pré-requisito:** [O transporte stdio](../05-stdio-server/README.md) e
familiaridade básica com HTTP.

**Jornada:** [Anterior: transporte stdio](../05-stdio-server/README.md) |
[Próxima: MCP Inspector](../13-mcp-inspector/README.md).

Esta lição apresenta o streaming com HTTP Streamable. Os exemplos locais usam
HTTP em loopback; uma implantação remota requer HTTPS e autorização adequada
e controles de rede. Você explorará transportes, notificações de progresso e
a migração do transporte HTTP+SSE mais antigo.

## O que você aprenderá

- Escolher entre stdio e HTTP Streamable para uma implantação.
- Explicar as notificações de progresso no escopo da solicitação.
- Executar um exemplo HTTP local e identificar os controles necessários para uma implantação remota.

> [!NOTE]
> As soluções incluídas no repositório têm como alvo a **Especificação MCP `2026-07-28`**.
> As solicitações atuais de HTTP Streamable são autocontidas
> solicitações POST com `MCP-Protocol-Version` e `Mcp-Method` cabeçalhos, além de
> `Mcp-Name` quando necessário. Consulte
> [O que mudou no MCP: a especificação de 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> antes de usar esses exemplos em uma nova implementação.

## Mecanismos de transporte e streaming no MCP

Esta seção explora os diferentes mecanismos de transporte disponíveis no MCP e seu papel na habilitação de recursos de streaming para a comunicação em tempo real entre clientes e servidores.

### O que é um mecanismo de transporte?

Um mecanismo de transporte define como os dados são trocados entre o cliente e o servidor. O MCP oferece suporte a vários tipos de transporte para atender a diferentes ambientes e requisitos:

- **stdio**: Entrada padrão/e saída padrão, adequado para ferramentas locais e baseadas em CLI. É simples, mas não serve para a Web ou para a nuvem.
- **HTTP+SSE**: O transporte remoto legado, obsoleto no MCP `2025-03-26`
    e substituído pelo HTTP Streamable. Não o use em novas implementações.
- **HTTP Streamable**: Transporte moderno de streaming baseado em HTTP, com suporte a notificações e melhor escalabilidade. Recomendado para a maioria dos cenários de produção e nuvem.

### Tabela comparativa

Confira a tabela comparativa abaixo para entender as diferenças entre esses mecanismos de transporte:

| Transporte | Status | Notificações | Uso típico |
|---|---|---|---|
| stdio | Atual | Sim | Subprocessos locais |
| HTTP+SSE | Obsoleto | Sim | Implementações remotas legadas |
| HTTP Streamable | Atual | Sim | Servidores remotos e na nuvem |

> **Dica:** A escolha do transporte certo afeta o desempenho, a escalabilidade e a experiência do usuário. **HTTP Streamable** é recomendado para aplicações modernas, escaláveis e prontas para a nuvem.

Os transportes padrão são stdio e HTTP Streamable. HTTP+SSE aparece apenas em
exemplos mais antigos.

## Streaming: conceitos e motivação

Entender os conceitos fundamentais e as motivações por trás do streaming é essencial para implementar sistemas eficazes de comunicação em tempo real.

**Streaming** é uma técnica de programação de rede que permite enviar e receber dados em partes pequenas e gerenciáveis ou como uma sequência de eventos, em vez de esperar que uma resposta inteira esteja pronta. Isso é especialmente útil para:

- Arquivos ou conjuntos de dados grandes.
- Atualizações em tempo real (por exemplo, chat e barras de progresso).
- Computações demoradas em que você quer manter o usuário informado.

Veja o que você precisa saber sobre streaming em linhas gerais:

- Os dados são entregues progressivamente, não de uma só vez.
- O cliente pode processar os dados à medida que chegam.
- Reduz a latência percebida e melhora a experiência do usuário.

### Por que usar streaming?

Os motivos para usar streaming são os seguintes:

- Os usuários recebem feedback imediatamente, não apenas no final
- Permite aplicações em tempo real e interfaces responsivas
- Uso mais eficiente dos recursos de rede e computação

### Exemplo: streaming atual do MCP e streaming HTTP genérico

O exemplo em Python usa o MCP atual. A breve comparação com Java WebFlux
abaixo é de HTTP genérico, **não é uma implementação do MCP**: seu endpoint GET
não implementa descoberta, ferramentas nem metadados da solicitação. Para implementações completas e atuais do MCP em
Java, use o guia de [servidor e cliente](solution/java/README.md),
que informa o progresso durante uma `calculate` chamada de ferramenta.

#### Python

**Servidor (Python, usando o aplicativo HTTP oficial do MCP):**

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

**Cliente (Python, usando o cliente oficial do MCP):**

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

O servidor envia três notificações de progresso antes de retornar um resultado de ferramenta completo.
O SDK gerencia o fluxo da resposta POST e associa o progresso
ao callback da chamada. Não é necessária nenhuma dependência de `requests` ou FastAPI.

#### Java

**Servidor (Java, usando Spring Boot e Server-Sent Events):**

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

**Cliente (Java, usando Spring WebFlux WebClient):**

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

**Observações sobre a implementação em Java:**

- Usa a pilha reativa do Spring Boot com `Flux` para streaming
- `ServerSentEvent` fornece streaming estruturado de eventos com tipos de evento
- `WebClient` com `bodyToFlux()` permite o consumo reativo do streaming
- `delayElements()` simula o tempo de processamento entre os eventos
- Os eventos podem ter tipos (`info`, `result`) para facilitar o tratamento pelo cliente

### Comparação: streaming clássico versus streaming do MCP

As diferenças entre o funcionamento do streaming da maneira "clássica" e no MCP podem ser representadas assim:

| Recurso                | Streaming HTTP clássico         | Streaming do MCP (Notificações)      |
|------------------------|-------------------------------|-------------------------------------|
| Resposta principal          | Em blocos                       | Única, no final                      |
| Atualizações de progresso       | Enviadas como blocos de dados           | Enviadas como notificações               |
| Requisitos do cliente    | Precisa processar o fluxo           | Callback de progresso do SDK por chamada      |
| Caso de uso               | Arquivos grandes, fluxos de tokens de IA | Progresso no escopo da solicitação             |

### Recomendações

Escolha entre um endpoint HTTP genérico, como a `/calculate`
comparação com Java, e MCP com base no contrato do cliente. Um endpoint genérico pode ser adequado para
fluxos de dados simples; as notificações de progresso do MCP ajudam a informar o status de
chamadas demoradas de ferramentas, mantendo separado o resultado final.

## Streaming no MCP

No MCP, a resposta final da ferramenta continua sendo um resultado JSON-RPC completo.
Enquanto uma solicitação está em andamento, o fluxo de resposta pode transmitir
`notifications/progress` mensagens correlacionadas ao token de progresso dessa solicitação.

### Como funciona

O resultado principal ainda é enviado como uma única resposta. No entanto, notificações podem ser enviadas como mensagens separadas durante o processamento e, assim, atualizar o cliente em tempo real. O cliente precisa ser capaz de processar e exibir essas notificações.

### Exercício: consumir o progresso no escopo da solicitação

Inicie o [servidor Python local](./solution/python/README.md). Este cliente
usa a ferramenta incluída no repositório, em vez de presumir que um serviço externo `process_files` hospedado é compatível com a especificação atual. Nenhum dado sai do loopback.
Com CPython 3.13.17 e um ambiente virtual ativado, instale o SDK:

Salve isso como

```sh
python -m pip install "mcp==2.3.0"
```

e execute `progress_client.py` Espere três atualizações de progresso crescentes, seguidas do resultado completo do arquivo. `python progress_client.py`:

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

O script verifica
porque uma ferramenta pode falhar mesmo quando o HTTP funciona. `is_error` O progresso pertence a esta resposta POST; não é necessária uma sessão de protocolo persistente,
um fluxo GET independente nem um identificador de sessão.
O que é uma notificação?

## Dissemos "notificação"; o que isso significa no contexto do MCP?

Uma notificação é uma mensagem JSON-RPC que não tem um

e não `id` recebe uma resposta. O MCP usa notificações para progresso, cancelamento e
outros eventos unidirecionais.
O MCP

não tem handshake de inicialização nem `2026-07-28` . O SDK envia metadados da solicitação de forma independente
`notifications/initialized`em cada operação.
Uma notificação se parece com isto, como mensagem JSON:

O cliente fornece o token de progresso nos metadados da solicitação que inicia a operação.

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

Use callbacks de progresso do SDK em vez de construir tokens manualmente.
O progresso não é um canal fora de banda: ele pertence à solicitação ativa.
Para diagnósticos, use stderr com stdio ou observabilidade estruturada, como
OpenTelemetry, e não o recurso de registro em log do protocolo, que está obsoleto.
Implementação de notificações no MCP

## Para implementar notificações no MCP, é necessário configurar os lados do servidor e do cliente para lidar com atualizações em tempo real. Isso permite que sua aplicação forneça feedback imediato aos usuários durante operações demoradas.

Lado do servidor: envio de notificações

### Vamos começar pelo lado do servidor. No MCP, você define ferramentas que podem enviar notificações enquanto processam solicitações. O servidor usa o objeto de contexto

geralmente (para enviar mensagens ao cliente. `ctx`) Python

#### A ferramenta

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

informa o progresso durante o processamento dos arquivos. `process_files` envia
`ctx.report_progress(...)` ; ela não usa `notifications/progress`o callback de registro em log obsoleto.
Mantenha o streaming da resposta HTTP ativado para o progresso e forneça um

ao chamar a ferramenta. O servidor incluído no repositório é executado da seguinte forma:
`progress_callback` .NET

```python
# app was built with stateless_http=True and Host/Origin checks.
import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)
```

#### Neste exemplo em .NET, a ferramenta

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

é marcada com o atributo `ProcessFiles` e envia três notificações de progresso ao cliente enquanto processa cada arquivo. O SDK injeta o parâmetro `[McpServerTool]` automaticamente `IProgress<ProgressNotificationValue>` ele não aparece no esquema de entrada da ferramenta (, e cada chamada)envia uma mensagem `progress.Report(...)` ao cliente. `notifications/progress` Para habilitar notificações no servidor MCP .NET, verifique se você está usando o transporte HTTP Streamable do pacote

: `ModelContextProtocol.AspNetCore` Lado do cliente: recebimento de notificações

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

### O cliente precisa implementar um manipulador de mensagens para processar e exibir notificações à medida que chegam.

Python

#### No cliente do

exercício [processa o progresso da chamada. A descoberta explícita pela rede instala](#exercise-consume-request-scoped-progress),
`show_progress` os recursos do servidor antes da
; o SDK associa as atualizações à solicitação que iniciou a operação. `call_tool`.NET
Neste exemplo em .NET, o cliente passa um manipulador de

#### para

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

. O SDK anexa um token de progresso à solicitação `IProgress<ProgressNotificationValue>`
e encaminha as mensagens `CallToolAsync`correspondentes a esse manipulador.
O agendamento do callback pode afetar quando a saída aparece. Para outros tipos `notifications/progress` de notificação, você pode registrar um manipulador com
No HTTP Streamable, mantenha o streaming da resposta ativado e forneça um callback de progresso na solicitação. O stdio também oferece suporte a notificações.
Notificações de progresso e cenários `client.RegisterNotificationHandler(...)`.

Esta seção explica o conceito de notificações de progresso no MCP, por que elas são importantes e como implementá-las usando HTTP Streamable. Você também encontrará um exercício prático para consolidar seu aprendizado.
Notificações de progresso são mensagens em tempo real enviadas pelo servidor ao cliente durante operações demoradas. Em vez de esperar que todo o processo termine, o servidor mantém o cliente informado sobre o status atual. Isso aumenta a transparência e melhora a experiência do usuário, além de facilitar a depuração.

## Exemplo

Como implementar notificações de progresso

Veja como implementar notificações de progresso no MCP:

**No servidor:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Use

como

- **cada item é processado, antes de retornar o resultado final.:** No cliente `ctx.report_progress(progress, total, message)` Implemente um manipulador de mensagens que escute e exiba as notificações à medida que chegam. Esse manipulador distingue as notificações do resultado final.
  O
- **exercício:** inclui um cliente Python completo e links para o servidor correspondente.

Considerações de segurança [A segurança deve ser uma prioridade máxima ao implementar qualquer servidor, especialmente ao usar transportes baseados em HTTP, como HTTP Streamable no MCP.](#exercise-consume-request-scoped-progress) Ao implementar servidores MCP com transportes baseados em HTTP, a segurança se torna uma preocupação fundamental que exige atenção cuidadosa a vários vetores de ataque e mecanismos de proteção.
Visão geral

## A segurança é essencial ao expor servidores MCP por HTTP. O HTTP Streamable introduz novas superfícies de ataque e exige configuração cuidadosa.

Aqui estão algumas considerações importantes de segurança:

Validação de Host e Origin

### Valide o host HTTP e qualquer cabeçalho

conforme exigido pelo transporte, para ajudar a se defender contra o DNS rebinding.

As verificações de Origin não são autenticação; clientes que não sejam navegadores podem omitir o cabeçalho.

- **Vinculação a loopback**: Para desenvolvimento local, vincule-se a um endereço de loopback, `Origin`
  como
  em vez de uma interface pública.
- **Autenticação**: Implemente autenticação
  por exemplo, chaves de API e OAuth `127.0.0.1` para implantações em produção.
- **CORS**: Configure o compartilhamento de recursos entre origens (CORS) para restringir o acesso.
- **HTTPS**: Use HTTPS em produção para criptografar o tráfego. (Práticas recomendadas) Além disso, veja algumas práticas recomendadas para implementar a segurança no seu servidor de streaming MCP:
- **Nunca confie em solicitações recebidas sem validá-las.**: Monitore o acesso e os erros sem registrar credenciais ou entradas confidenciais.

### Atualize regularmente as dependências para corrigir vulnerabilidades de segurança.

Desafios

- Você enfrentará alguns desafios ao implementar a segurança em servidores de streaming MCP:
- Equilibrar a segurança com a facilidade de desenvolvimento
- Garantir a compatibilidade com diversos ambientes de cliente

### Migrar de SSE para HTTP Streamable

Migração de SSE para HTTP Streamable

- Atualizar de SSE para HTTP Streamable
- Atualizando de SSE para HTTP Streamable

## Atualização de SSE para HTTP Streamable

Para aplicativos que usam o transporte HTTP+SSE legado, migre para Streamable
HTTP. Os Server-Sent Events (SSE) continuam sendo um formato de resposta no Streamable HTTP.

### Por que atualizar?

Use o Streamable HTTP moderno para servidores MCP remotos. O SSE ainda pode transmitir
o progresso em uma resposta POST; isso não é motivo para manter o transporte
HTTP+SSE independente ou uma sessão de protocolo obsoletos.

### Etapas da migração

Veja como migrar de HTTP+SSE para Streamable HTTP:

- **Atualize o servidor** para o aplicativo HTTP sem estado mostrado na solução incluída no repositório.
- **Fixe o cliente** em `2026-07-28` e descubra explicitamente os recursos reais.
- **Adicione um callback de progresso** a cada chamada de ferramenta de longa duração.
- **Teste o contrato da comunicação**: metadados da solicitação, cabeçalhos de roteamento, resultados completos,
  erros de versão não compatível e verificações de Host/e Origin.

### Manutenção da compatibilidade

Esses exemplos rejeitam a negociação legada em vez de fazer downgrade silenciosamente.
Migre clientes e servidores em conjunto. Se for necessário um endpoint de compatibilidade
separado para produção, isole-o e documente quando será desativado; ele não faz parte
destes exemplos que seguem a especificação atual.

### Desafios

Durante a migração, certifique-se de lidar com os seguintes desafios:

- Garantir que todos os clientes sejam atualizados
- Lidar com diferenças na entrega de notificações

### Atividade: crie seu próprio aplicativo MCP com streaming

**Cenário:**
Crie um servidor e um cliente MCP em que o servidor processe uma lista de itens, (por exemplo, arquivos ou documentos,) e envie uma notificação para cada item processado. O cliente deve exibir cada notificação assim que ela chegar.

**Etapas:**

1. Implemente uma ferramenta no servidor que processe uma lista e envie notificações para cada item.
2. Implemente um cliente com um callback de progresso por chamada para exibir atualizações.
3. Teste sua implementação executando o servidor e o cliente e observando as notificações.

[Solução](./solution/README.md)

## Resumo

O Streamable HTTP envia solicitações autocontidas e pode retornar notificações de progresso
enquanto uma solicitação está em andamento. Exemplos com loopback local precisam de
controles de segurança adicionais antes da implantação remota.

## Teste seus conhecimentos

Onde chegam as notificações de progresso vinculadas a uma solicitação? No fluxo de resposta
da solicitação que as gerou, antes da resposta final.

## Leitura complementar e próximos passos

Para continuar sua jornada com o streaming MCP e ampliar seus conhecimentos, esta seção oferece recursos adicionais e sugestões de próximos passos para criar aplicativos mais avançados.

### Leitura complementar

- [Microsoft: ler fluxos de resposta HTTP no .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS no ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: solicitações com streaming](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Próximos passos

- Experimente criar ferramentas MCP mais avançadas que usem streaming para análises em tempo real, chat ou edição colaborativa.
- Explore a integração do streaming MCP com frameworks de front-end (React, Vue etc.) para atualizações da interface em tempo real.
- A seguir: [Depuração com o MCP Inspector](../13-mcp-inspector/README.md).
- Opcional: [Use o Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->