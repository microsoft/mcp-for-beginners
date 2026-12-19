# C# cartão de migração

> Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilize este cartão para migrar um par# C
de MCP da revisão 2025-11-25 para# 2026-07-28 com o SDK C oficial
. Abrange a atualização corretiva de 2.4.0 para 2.4.1, HTTP sem estado, clientes que começam pela descoberta, APIs obsoletas e onde se encontra a extensão Tasks.
A extensão Tasks.

## Escolher a biblioteca

- **SDK oficial.** Utilize C# SDK 2.4.1 no .NET SDK 10.0.404 (runtime 10.0.15),
  com destino ao `net10.0`. C# é de nível 1 na
  [lista do SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: alojamento, injeção de dependências e stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: servidores HTTP Streamable
    (`WithHttpTransport` e `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 chega através de ambos os pacotes.
- **Um pacote, ambas as revisões.** Ao contrário de Java, não existe um pacote «moderno» separado. Escolhe a revisão com
  no servidor e `ProtocolVersion` as opções do
  cliente.

## De 2.4.0 para 2.4.1

[A versão 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
foi lançada a 2026-12-04. É uma atualização corretiva de serialização, não uma alteração do protocolo. A
[vista de comparação](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
não toca no código de descoberta ou negociação do cliente. As três alterações:

- **Conteúdo anotado
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  Na versão 2.4.0, o conteúdo com `annotations` e as ligações a recursos com `icons`
  não eram serializados corretamente. O cliente recebia `-32603` «Ocorreu um erro.» A versão 2.4.1
  corrige-o.
- **Propriedades nulas
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  As opções predefinidas do serializador escrevem agora `null` propriedades definidas pelo utilizador,
  em `structuredContent` e nos argumentos das ferramentas enviados pelos clientes. Os tipos do protocolo
  continuam a omitir membros nulos. Um servidor Tasks escreve agora sempre `ttlMs`
  (`null` significa ilimitado), e um cliente Tasks 2.4.0 não consegue ler
  `"ttlMs": null`. Atualize primeiro os clientes Tasks ou atribua ao armazenamento um valor
  `DefaultTimeToLive`.
- **Dados multimédia de amostragem
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Os dados de imagem e áudio de amostragem já não são codificados duas vezes em base64.

Nenhuma destas alterações afeta as chamadas feitas pelos exemplos da lição. Todos os exemplos C# de exemplo
compilados com `0 Warning(s)` e `0 Error(s)` passaram a respetiva bateria de testes em ambas as
versões. Os testes de contrato em
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) comprovam as duas
correções. Na versão 2.4.0, falham pela razão certa:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Servidor: HTTP sem estado é a predefinição

`HttpServerTransportOptions.SessionMode` tem como predefinição
`HttpServerSessionMode.Stateless` desde 2026-07-28 (SEP-2567). `Stateless` é
uma propriedade de conveniência sobre `SessionMode`: `Stateless = true` seleciona
`HttpServerSessionMode.Stateless`. Os exemplos da lição definem-na explicitamente para que a
intenção seja clara:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | pedidos 2026-07-28 | `initialize` clientes |
| --- | --- | --- |
| `Stateless` (predefinida) | Processado por pedido. Sem `Mcp-Session-Id`; GET, DELETE e `/sse` estão desativados. | Sem sessão; cada pedido é independente. |
| `Stateful` | Recusado com `-32022`, pelo que um cliente com dois caminhos recua para a versão anterior. | Obter uma sessão. |
| `StatefulForInitializeClients` | Processado por pedido no mesmo ponto de acesso. | Obter uma sessão. Utilize esta opção para migrar gradualmente os clientes. |

O modo sem estado não pode enviar pedidos do servidor para o cliente. Utilize pedidos
de ida e volta (`input_required`) em vez disso; consulte a
[lição 18](../../18-multi-round-trip/README.md). As opções que só fazem
sentido com sessões, como `IdleTimeout`, `MaxIdleSessionCount`e
`EventStreamStore`, são obsoletas com `MCP9006`.

`McpServerOptions.ProtocolVersion` determina o que o servidor aceita:

- `null`: as cinco revisões. `initialize` os clientes recebem a versão que pedem
  ou `2025-11-25`. Os clientes que usam a descoberta recebem `2026-07-28`.
- `"2026-07-28"`: o servidor rejeita `initialize`.
- Um valor anterior: o servidor rejeita os metadados por pedido de 2026-07-28.

## Cliente: primeiro a descoberta, depois a alternativa

`McpClientOptions.ProtocolVersion` controla a negociação:

- **`null` (predefinida).** O cliente dá preferência a 2026-07-28 e faz uma sondagem com
  `server/discover`. Se a sondagem der erro ou exceder o tempo limite, recua para o
  `initialize` handshake e muda para uma versão disponibilizada pelo servidor.
- **`"2026-07-28"`.** Esta é a versão pedida e a versão mínima.
  O cliente nunca recua para outra versão; em vez disso, lança `McpException` . Cada
  pedido inclui `io.modelcontextprotocol/protocolVersion` em `_meta`.
- **Uma versão anterior, como `"2025-11-25"`.** O cliente ignora a sondagem
  e utiliza `initialize`.

A sondagem aguarda `DiscoverProbeTimeout`, 5 segundos por predefinição. Um processo filho stdio que arranque a frio, como
a `dotnet` carregar uma DLL num agente de compilação ocupado, pode não responder
a tempo. Nesse caso, um cliente com versão fixada lança «O servidor não suporta a versão do protocolo
pedida '2026-07-28'», enquanto um cliente sem versão fixada recua silenciosamente para
`initialize`. Aumente o tempo limite para os pares que arrancam a frio:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Isto aconteceu durante a validação da versão 2.4.1. Com várias baterias de testes a correr em simultâneo,
os testes do cliente SDK stdio das lições 17 e 18 falharam com esse erro. Executadas
isoladamente, ambas as baterias passaram duas vezes.

## As APIs obsoletas emitem avisos durante a compilação

Roots, sampling e logging partilham o diagnóstico `MCP9005`. Cada mensagem diz
«A funcionalidade *está* obsoleta desde a versão 2026-07-28 da especificação
e poderá ser removida numa versão futura. Consulte SEP-2577 para obter mais informações.»
Os membros afetados:

- Roots: `McpClientHandlers.RootsHandler` e `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, ambos os `McpServer.SampleAsync`
  overloads, `McpServer.AsSamplingChatClient`, e
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Trate cada aviso como uma tarefa de migração. Substitua os pedidos do servidor para o cliente por
pedidos de ida e volta, em vez de suprimir o aviso. Se tiver mesmo de
manter uma chamada para pares mais antigos, suprima `MCP9005` apenas nessa chamada. Outras
APIs obsoletas a procurar: `MCP9004` (SSE legado), `MCP9006` (exclusivamente de sessão
opções HTTP), e `MCP9007` (`AuthorizationRedirectDelegate`; utilize
`AuthorizationCallbackHandler`). Consulte a
[lista de diagnósticos](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Os exemplos C# deste repositório são compilados sem avisos, pelo que nenhum deles
chama estas APIs.

## Tasks é um pacote separado

A extensão Tasks é disponibilizada como
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
O respetivo pacote depende exatamente de `ModelContextProtocol [2.4.1]`, por isso atualize ambos
em conjunto. Não está assinalada como experimental.

- Servidor: `WithTasks(store)` anuncia `io.modelcontextprotocol/tasks` e
  disponibiliza `tasks/get`, `tasks/update`, e `tasks/cancel`.
- Cliente: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, e
  `CallToolWithPollingAsync`.

Há duas lacunas que terá de colmatar:

- `InMemoryMcpTaskStore` não associa uma tarefa ao respetivo autor do pedido.
- O `tasks/cancel` handler confirma o pedido mesmo quando o armazenamento
  o rejeita. Para recusar um cancelamento, o armazenamento tem de lançar uma exceção.

O [exemplo C# de Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
mostra a ativação explícita, a consulta periódica, o cancelamento e um armazenamento que associa cada tarefa ao respetivo autor do pedido.

## Executá-lo

Utilize o .NET SDK 10.0.404 e o Python 3.13.17. Os testes Python utilizam apenas a
biblioteca padrão. Cada bloco começa na raiz do repositório.

Núcleo sem estado
([lição 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Múltiplas viagens de ida e volta
([lição 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Testes de verificação do módulo 03 e testes de contrato do SDK: compile os sete projetos indicados
no [guia de testes do .NET](../../tests/dotnet/README.md), e depois execute:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Espere obter estes resultados na versão 2.4.1:

- **Compila:** `0 Warning(s)` e `0 Error(s)` para cada projeto.
- **Teste do protocolo da lição 17:** `Ran 5 tests` e `OK`.
- **teste da transcrição da lição 17:** `Ran 1 test` e `OK`. O teste reproduz os
  nove passos da transcrição partilhada na comunicação, desde
  `first-request-without-discovery` até `missing-envelope`.
- **Teste do protocolo da lição 18:** `Ran 5 tests` e `OK`.
- **Testes de verificação:** três `PASS contract` linhas (fixação da versão do protocolo, saída estruturada anulável
  e conteúdo anotado), depois
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** cinco `PASS` verificações, depois
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Estas verificações abrangem a descoberta, o envelope por pedido e os erros de versão,
as indicações de cache, os identificadores associados ao autor do pedido, os pedidos de ida e volta e a
extensão Tasks. Não abrangem `subscriptions/listen` nem a autorização.

## Executar o teste com pares antigos

O [teste C# de autoverificação da migração](../solution/csharp/README.md) utiliza os pares Python congelados em
em [`solution/python`](../solution/python/README.md) com o SDK
2.4.1. Regista a comunicação e comprova qual a revisão executada. Precisa do Python
3.10 ou posterior no seu `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Espere obter sete `PASS` verificações, depois
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

A execução confirma o comportamento do cliente descrito acima e mostra detalhes que este
cartão não aborda de outra forma:

- **Todos os erros JSON-RPC na sondagem fazem o cliente recuar,** incluindo `-32601`,
  `-32602`, `-32000`, e o erro de permissão `-32010`. Através de stdio, o
  cliente sem versão fixada envia `initialize` após um `-32010`. O
  `ConnectAsync` invólucro do laboratório interrompe essa mensagem `initialize` antes de chegar à comunicação.
- **Os erros HTTP 401 e 403 não fazem o cliente recuar.** São apresentados como
  `HttpRequestException`, e só é enviado `server/discover` . Um erro HTTP 400 vazio faz o cliente recuar.
  Um HTTP 400 vazio faz o cliente recuar.
- **Uma sondagem que exceda o tempo limite envia `notifications/cancelled`,** e depois `initialize`.
- **Um cliente com versão fixada continua a sondar,** e depois lança uma exceção `McpException` antes de
  `initialize`. Após um `-32010`, a mensagem continua a dizer que o servidor «parece
  exigir o handshake de inicialização», por isso consulte o registo para descobrir a causa real.
- **Um resultado de `{}` descoberta vazio lança uma exceção `JsonException`** em vez de recuar
  .
- **O cliente não valida `structuredContent` contra `outputSchema`.**
  Valide-o manualmente.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->