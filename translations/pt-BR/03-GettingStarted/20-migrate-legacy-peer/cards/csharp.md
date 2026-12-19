# C# cartão de migração

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use este cartão para migrar um peer MCP em C# da revisão 2025-11-25 para
2026-07-28 com o SDK oficial de C# 2.4.1. Ele aborda a atualização de patch da versão 2.4.0 para 2.4.1
HTTP sem estado, clientes que priorizam a descoberta, APIs obsoletas e onde fica a
extensão Tasks.

## Escolha a biblioteca

- **SDK oficial.** Use o SDK de C# 2.4.1 no SDK do .NET 10.0.404 (runtime 10.0.15),
  com destino ao `net10.0`. O C# está no Nível 1 da
  [lista do SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hospedagem, injeção de dependência e stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: servidores HTTP Streamable
    (`WithHttpTransport` e `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 chega por meio dos dois pacotes.
- **Um pacote, duas revisões.** Ao contrário do Java, não há um pacote "moderno" separado.
  Você escolhe a revisão com `ProtocolVersion` no servidor e
  as opções do cliente.

## Da versão 2.4.0 para 2.4.1

[A versão 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
foi lançada em 2026-12-04. É uma correção de serialização, não uma mudança de protocolo. A
[visualização de comparação](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
não altera o código de descoberta nem de negociação do cliente. As três mudanças:

- **Conteúdo anotado
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  Na versão 2.4.0, o conteúdo com `annotations` e os links de recursos com `icons`
  não eram serializados corretamente. O cliente recebia `-32603` "Ocorreu um erro." A versão 2.4.1
  corrige isso.
- **Propriedades nulas
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Agora, as opções padrão do serializador gravam `null` propriedades definidas pelo usuário,
  em `structuredContent` e nos argumentos de ferramentas enviados pelos clientes. Os tipos do protocolo
  continuam omitindo membros nulos. Um servidor Tasks agora sempre grava `ttlMs`
  (`null` significa ilimitado), e um cliente Tasks 2.4.0 não consegue ler
  `"ttlMs": null`. Atualize primeiro os clientes Tasks ou defina um limite finito para o armazenamento
  `DefaultTimeToLive`.
- **Mídia de sampling
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Os dados de imagem e áudio do sampling não são mais codificados duas vezes em base64.

Nenhuma dessas mudanças afeta as chamadas usadas nos exemplos da lição. Todos os exemplos em C# de exemplo
compilados com `0 Warning(s)` e `0 Error(s)` passaram na suíte em ambas as
versões. As verificações do contrato em
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) comprovam as duas
correções. Na versão 2.4.0, elas falham pelo motivo esperado:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Servidor: HTTP sem estado é o padrão

`HttpServerTransportOptions.SessionMode` tem como padrão
`HttpServerSessionMode.Stateless` desde 2026-07-28 (SEP-2567). `Stateless` é
uma propriedade de conveniência sobre `SessionMode`: `Stateless = true` seleciona
`HttpServerSessionMode.Stateless`. Os exemplos da lição a definem explicitamente para que a
intenção fique clara:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | solicitações 2026-07-28 | `initialize` clientes |
| --- | --- | --- |
| `Stateless` (padrão) | Atendido por solicitação. Sem `Mcp-Session-Id`; GET, DELETE e `/sse` estão desativados. | Sem sessão; cada solicitação é independente. |
| `Stateful` | Recusado com `-32022`, então um cliente com dois caminhos faz downgrade. | Obtenha uma sessão. |
| `StatefulForInitializeClients` | Atendido por solicitação no mesmo endpoint. | Obtenha uma sessão. Use isso para migrar os clientes gradualmente. |

O modo sem estado não pode enviar solicitações do servidor para o cliente. Em vez disso, use solicitações
de várias interações (`input_required`) ; consulte a
[lição 18](../../18-multi-round-trip/README.md). As opções que só fazem
sentido com sessões, como `IdleTimeout`, `MaxIdleSessionCount`e
`EventStreamStore`, são obsoletas em `MCP9006`.

`McpServerOptions.ProtocolVersion` determina o que o servidor aceita:

- `null`: todas as cinco revisões. `initialize` os clientes recebem a versão solicitada
  ou `2025-11-25`. Clientes de descoberta recebem `2026-07-28`.
- `"2026-07-28"`: o servidor rejeita `initialize`.
- Um valor anterior: o servidor rejeita metadados por solicitação de 2026-07-28.

## Cliente: primeiro a descoberta, depois o fallback

`McpClientOptions.ProtocolVersion` controla a negociação:

- **`null` (padrão).** O cliente prefere 2026-07-28 e faz uma sondagem com
  `server/discover`. Se a sondagem gerar um erro ou atingir o tempo limite, ele recorre ao
  `initialize` handshake e faz downgrade para uma versão oferecida pelo servidor.
- **`"2026-07-28"`.** Esta é a versão solicitada e também a mínima.
  O cliente nunca usa uma versão anterior; em vez disso, lança `McpException` . Cada
  solicitação contém `io.modelcontextprotocol/protocolVersion` em `_meta`.
- **Uma versão anterior, como `"2025-11-25"`.** O cliente ignora a sondagem
  e usa `initialize`.

A sondagem aguarda `DiscoverProbeTimeout`, com 5 segundos por padrão. Um processo filho stdio em inicialização a frio, como
por exemplo `dotnet` carregar uma DLL em um agente de compilação ocupado, pode não responder a tempo.
Um cliente com versão fixada então lança "O servidor não oferece suporte à versão de protocolo solicitada
'2026-07-28'", e um cliente sem versão fixada recorre silenciosamente a
`initialize`. Aumente o tempo limite para peers em inicialização a frio:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Isso aconteceu durante a validação da versão 2.4.1. Com várias suítes em execução ao mesmo tempo,
os testes do cliente SDK stdio das lições 17 e 18 falharam com esse erro. Executadas
isoladamente, ambas as suítes passaram duas vezes.

## APIs obsoletas geram avisos na compilação

Roots, sampling e logging compartilham `MCP9005`diagnósticos. Cada mensagem diz
"O recurso *está* obsoleto desde a versão 2026-07-28 da especificação
e pode ser removido em uma versão futura. Consulte SEP-2577 para saber mais."
Os membros afetados:

- Roots: `McpClientHandlers.RootsHandler` e `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, ambos os `McpServer.SampleAsync`
  sobrecargas, `McpServer.AsSamplingChatClient`e
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Trate cada aviso como uma tarefa de migração. Migre as solicitações do servidor para o cliente para
solicitações de várias interações, em vez de suprimir o aviso. Se precisar
manter uma chamada para peers mais antigos, suprima `MCP9005` somente nessa chamada. Procure também outras
APIs obsoletas, como: `MCP9004` (SSE legado), `MCP9006` (somente para sessão
opções HTTP)e `MCP9007` (`AuthorizationRedirectDelegate`; use
`AuthorizationCallbackHandler`). Consulte a
[lista de diagnósticos](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Os exemplos em C# deste repositório são compilados sem avisos, portanto nenhum deles
chama essas APIs.

## Tasks é um pacote separado

A extensão Tasks é distribuída como
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
. Seu pacote depende exatamente da versão `ModelContextProtocol [2.4.1]`, então atualize ambos
juntos. Ela não está marcada como experimental.

- Servidor: `WithTasks(store)` anuncia `io.modelcontextprotocol/tasks` e
  atende `tasks/get`, `tasks/update`, e `tasks/cancel`.
- Cliente: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, e
  `CallToolWithPollingAsync`.

Dois pontos que você precisa resolver por conta própria:

- `InMemoryMcpTaskStore` não associa uma tarefa ao seu chamador.
- O `tasks/cancel` manipulador confirma o recebimento da solicitação mesmo quando o armazenamento
  a recusa. Para negar um cancelamento, o armazenamento precisa lançar uma exceção.

O [exemplo de Tasks em C# mostra a ativação opcional, a sondagem, o cancelamento e um armazenamento que associa cada tarefa ao seu chamador.](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
mostra como executá-lo

## Execute-o

Use o SDK do .NET 10.0.404 e o Python 3.13.17. Os testes do Python usam apenas a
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

Várias interações
([lição 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Testes smoke do módulo 03 e verificações de contrato do SDK: compile os sete projetos listados
no [guia de testes do .NET](../../tests/dotnet/README.md)e, em seguida, execute:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Espere estes resultados na versão 2.4.1:

- **Compila:** `0 Warning(s)` e `0 Error(s)` para cada projeto.
- **Teste de protocolo da lição 17:** `Ran 5 tests` e `OK`.
- **Teste de transcrição da lição 17:** `Ran 1 test` e `OK`. O teste reproduz todas as
  nove etapas da transcrição compartilhada do protocolo, de
  `first-request-without-discovery` a `missing-envelope`.
- **Teste de protocolo da lição 18:** `Ran 5 tests` e `OK`.
- **Testes smoke:** três `PASS contract` linhas (fixação de protocolo, saída estruturada anulável
  e conteúdo anotado), depois
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** cinco `PASS` verificações, depois
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Essas verificações abrangem a descoberta, o envelope por solicitação e os erros de versão,
as dicas de cache, os identificadores associados ao chamador, as solicitações de várias interações e a
extensão Tasks. Elas não abrangem `subscriptions/listen` nem autorização.

## Execute o teste com peer antigo

O [teste de migração em C# executa o autoteste](../solution/csharp/README.md) usando os peers Python congelados em
no diretório [`solution/python`](../solution/python/README.md) com o SDK
2.4.1. Ele registra o tráfego de rede e comprova qual revisão foi executada. Você precisa do Python
3.10 ou posterior no seu `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Espere sete `PASS` verificações, depois
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

A execução confirma o comportamento do cliente descrito acima e mostra detalhes que
este cartão não aborda em outras partes:

- **Todos os erros JSON-RPC na sondagem levam ao fallback,** inclusive `-32601`,
  `-32602`, `-32000`, e o erro de permissão `-32010`. No stdio, o
  cliente sem versão fixada envia `initialize` após um `-32010`. O
  `ConnectAsync` wrapper do laboratório interrompe isso `initialize` antes que chegue ao tráfego de rede.
- **Os erros HTTP 401 e 403 não levam ao fallback.** Eles são apresentados como
  `HttpRequestException`, e somente `server/discover` é enviado. Um
  HTTP 400 vazio leva ao fallback.
- **Um tempo limite na sondagem envia `notifications/cancelled`,** e então `initialize`.
- **Um cliente com versão fixada ainda faz a sondagem,** e então lança `McpException` antes de
  `initialize`. Após um `-32010`, a mensagem ainda diz que o servidor "parece
  exigir o handshake de inicialização", então consulte o rastreamento para descobrir a causa real.
- **Um resultado de descoberta `{}` vazio gera uma exceção `JsonException`** em vez de recorrer
  a uma versão anterior.
- **O cliente não valida `structuredContent` em relação a `outputSchema`.**
  Valide por conta própria.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->