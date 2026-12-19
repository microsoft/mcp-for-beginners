# Tarefas em C## (.NET)

Esta lição visa a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta variante utiliza o pacote oficial
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
em vez de escrever a extensão manualmente. Leia a
[visão geral da lição](../../README.md) primeiro. A [solução em Python](../python/README.md)
é o laboratório completo. Esta é uma versão mais pequena. Mostra a ativação explícita, o identificador da tarefa
, a sondagem, o cancelamento e como associar cada tarefa ao chamador que a
criou.

## Pré-requisitos

| Ferramenta ou pacote | Versão |
| --- | --- |
| SDK .NET | 10.0.404 (destino `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks é uma extensão, por isso é distribuída no seu próprio pacote. O pacote principal
`ModelContextProtocol` não a inclui.

## Ficheiros

| Ficheiro | Função |
| --- | --- |
| `TasksReport.csproj` | O projeto e as versões fixadas dos seus pacotes. |
| `ReportTools.cs` | A ferramenta lenta. Não sabe trabalhar com tarefas. `generate_report` A ferramenta lenta. Não sabe trabalhar com tarefas. |
| `OwnedTaskStore.cs` | Um `IMcpTaskStore` invólucro que associa cada tarefa ao chamador que a criou. |
| `Program.cs` | O servidor stdio. `AddReportServer` regista a ferramenta e chama `WithTasks(store)`. |
| `SelfTest.cs` | Cinco verificações de aceitação com o SDK real, executadas com `--self-test`. |

## Executar o autoteste

Neste diretório:

```powershell
dotnet run -- --self-test
```

O código de saída é `0` apenas quando todas as verificações passam. É este o resultado esperado. Os IDs das tarefas
são diferentes em cada execução.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

As primeiras quatro verificações ligam dois chamadores, Alice e Bob, através de
fluxos em memória. Cada chamador obtém a sua própria instância do servidor, mas ambos partilham um único armazenamento de tarefas,
como dois utilizadores com sessão iniciada numa implementação. A última verificação inicia este
programa como servidor stdio num processo filho.

Cada cliente fixa `McpClientOptions.ProtocolVersion` a versão `2026-07-28`, pelo que um
servidor que só suporte uma revisão mais antiga faz com que a execução falhe. Não
recua para uma versão mais antiga.

## Executar o servidor

Sem `--self-test`, o programa é um servidor MCP stdio. Aponte um anfitrião MCP
para ele:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Os registos são enviados para stderr, porque stdout transporta as mensagens JSON-RPC.

## Como funciona

O servidor ativa a extensão uma única vez:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` anuncia a `io.modelcontextprotocol/tasks` extensão e
disponibiliza `tasks/get`, `tasks/update`e `tasks/cancel`. Por predefinição, todas as ferramentas
podem ser executadas como tarefas. Uma chamada só se torna uma tarefa quando o pedido opta por isso:

- `CallToolAsync` não opta por isso, pelo que o resultado é devolvido em linha com
  `resultType: "complete"`.
- `CallToolAsTaskAsync` adiciona a extensão ao pedido. O servidor devolve
  um `CreateTaskResult` com `resultType: "task"`, um ID de tarefa e um intervalo de sondagem
  e, em seguida, executa a ferramenta em segundo plano.
- `GetTaskAsync(taskId)` devolve `working` até a tarefa atingir
  `completed`, `failed`, ou `cancelled`. Aguarde `PollIntervalMs` entre chamadas.
- `CancelTaskAsync(taskId)` apenas indica que pretende parar a tarefa. Continue a
  sondar para ver o estado final. Uma tarefa que já terminou mantém o seu
  estado.

## Associar tarefas ao chamador

`InMemoryMcpTaskStore` não regista quem criou uma tarefa. Por si só, qualquer
cliente que descubra um ID de tarefa pode ler essa tarefa ou cancelá-la. `OwnedTaskStore`
envolve o armazenamento partilhado uma vez por chamador:

- `CreateTaskAsync` regista o chamador como proprietário.
- `GetTaskAsync` devolve `null` para a tarefa de outro chamador. O SDK responde então
  com `-32602 Unknown task`, o mesmo erro que para um ID inexistente, para que
  ninguém possa sondar os IDs de tarefa de outros chamadores.
- `SetCancelledAsync` e `ResolveInputRequestsAsync` lançam esse mesmo erro
  para a tarefa de outro chamador.

A recusa do cancelamento tem de **lançar uma exceção**. No SDK 2.4.1, o `tasks/cancel` processador ignora o
que `bool` devolve. Em seguida, cancela o `SetCancelledAsync` trabalho em execução se este estiver na mesma instância do servidor e responde sempre
com uma confirmação.
A verificação `different caller denied` falha se o armazenamento ignorar
o chamador ou devolver `false` em vez de lançar uma exceção.

## Limitações

- **Armazenamento em memória.** As tarefas não sobrevivem a um reinício. A
  [solução em Python](../python/README.md) apresenta um armazenamento SQLite persistente que
  retoma uma tarefa num novo processo.
- **A identidade do chamador é uma cadeia fixa.** o stdio tem um único utilizador local, pelo que o
  servidor utiliza `local:stdio`. Por HTTP, obtenha o chamador a partir da
  identidade autenticada. Esta associação por HTTP é **NÃO VERIFICADA**: neste exemplo
  não a implementa nem a testa.
- **Atualize ambos os pacotes em conjunto.** `ModelContextProtocol.Extensions.Tasks`
  A versão 2.4.1 depende exatamente da versão `ModelContextProtocol` 2.4.1 (`[2.4.1]`), pelo que fixe
  ambos na mesma versão. Leia as
  [notas de lançamento](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  antes de atualizar.
- **Atualize primeiro os clientes.** A partir da versão 2.4.1, os resultados de Tasks incluem sempre
  `ttlMs`, e um prazo de validade ilimitado é enviado como `"ttlMs": null`. Os clientes Tasks
  na versão 2.4.0 não conseguem ler esse valor `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Este servidor define `DefaultTimeToLive` para 15 minutos, pelo que envia um número.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->