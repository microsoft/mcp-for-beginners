# Tarefas em C## (.NET)

Esta lição tem como alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta variante usa o
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
pacote em vez de escrever a extensão manualmente. Leia a
[visão geral da lição](../../README.md) primeiro. A [solução em Python](../python/README.md)
é o laboratório completo. Esta é um exemplo menor. Ele mostra a adesão opcional, o
identificador da tarefa, a consulta de status, o cancelamento e como vincular cada tarefa ao chamador que a
criou.

## Pré-requisitos

| Ferramenta ou pacote | Versão |
| --- | --- |
| SDK do .NET | 10.0.404 (destino `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks é uma extensão, então é distribuída em seu próprio pacote. O pacote principal
`ModelContextProtocol` não a inclui.

## Arquivos

| Arquivo | O que faz |
| --- | --- |
| `TasksReport.csproj` | O projeto e suas versões fixadas dos pacotes. |
| `ReportTools.cs` | A ferramenta lenta `generate_report` . Ela não conhece tarefas. |
| `OwnedTaskStore.cs` | Um `IMcpTaskStore` wrapper que vincula cada tarefa ao chamador que a criou. |
| `Program.cs` | O servidor stdio `AddReportServer` registra a ferramenta e chama `WithTasks(store)`. |
| `SelfTest.cs` | Cinco verificações de aceitação com o SDK real, executadas com `--self-test`. |

## Executar o autoteste

Neste diretório:

```powershell
dotnet run -- --self-test
```

O código de saída é `0` somente quando todas as verificações passam. Espere esta saída. Os IDs das tarefas
diferem a cada execução.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

As primeiras quatro verificações conectam dois chamadores, Alice e Bob, por meio de fluxos em memória.
Cada chamador recebe sua própria instância de servidor, mas ambos compartilham um único armazenamento de tarefas,
como dois usuários conectados de uma implantação. A última verificação inicia este
programa como um servidor stdio em um processo filho.

Todo cliente fixa `McpClientOptions.ProtocolVersion` em `2026-07-28`, então um
servidor que só fala uma revisão anterior falha na execução. Ele não recua
para uma versão anterior.

## Executar o servidor

Sem `--self-test`, o programa é um servidor MCP stdio. Aponte um host MCP
para ele:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Os logs vão para stderr, porque stdout carrega as mensagens JSON-RPC.

## Como funciona

O servidor adere uma vez:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` anuncia a `io.modelcontextprotocol/tasks` extensão e
atende a `tasks/get`, `tasks/update`, e `tasks/cancel`. Por padrão, todas as ferramentas
podem ser executadas como tarefas. Uma chamada se torna uma tarefa somente quando a solicitação opta por isso:

- `CallToolAsync` não opta, então o resultado volta embutido com
  `resultType: "complete"`.
- `CallToolAsTaskAsync` adiciona a extensão à solicitação. O servidor retorna
  um `CreateTaskResult` com `resultType: "task"`, um ID de tarefa e um intervalo de consulta, e então executa a ferramenta em segundo plano.
  retorna
- `GetTaskAsync(taskId)` retorna `working` até que a tarefa chegue a
  `completed`, `failed`, ou `cancelled`. Aguarde `PollIntervalMs` entre as chamadas.
- `CancelTaskAsync(taskId)` apenas declara que você quer que a tarefa seja interrompida. Continue
  consultando o status final. Uma tarefa que já terminou mantém seu
  status.

## Vincular tarefas ao chamador

`InMemoryMcpTaskStore` não rastreia quem criou uma tarefa. Por conta própria, qualquer
cliente que descubra um ID de tarefa pode ler ou cancelar essa tarefa. `OwnedTaskStore`
envolve o armazenamento compartilhado uma vez por chamador:

- `CreateTaskAsync` registra o chamador como proprietário.
- `GetTaskAsync` retorna `null` para a tarefa de outro chamador. O SDK então
  responde `-32602 Unknown task`, o mesmo erro que para um ID inexistente, assim
  ninguém pode sondar os IDs de tarefa de outros chamadores.
- `SetCancelledAsync` e `ResolveInputRequestsAsync` lançam esse mesmo erro
  para a tarefa de outro chamador.

A negação de cancelamento deve **lançar**. No SDK 2.4.1, o manipulador `tasks/cancel` ignora o
que `bool` retorna. Em seguida, cancela o trabalho em execução se esse trabalho estiver na mesma instância do servidor, e sempre `SetCancelledAsync` confirma. A verificação
falha se o armazenamento ignora
o chamador ou retorna `different caller denied` em vez de lançar uma exceção.
Limitações `false` Armazenamento em memória

## As tarefas não sobrevivem a uma reinicialização. A

- **solução em Python.** mostra um armazenamento SQLite durável que
  [retoma uma tarefa em um novo processo.](../python/README.md) A identidade do chamador é uma string fixa
  o stdio tem um único usuário local, então o
- **servidor usa.** . Em HTTP, derive o chamador da entidade
  autenticada. Essa vinculação HTTP é `local:stdio`NÃO VERIFICADA
  este exemplo **não implementa nem testa isso.**: Atualize os dois pacotes juntos
  2.4.1 depende exatamente de
- **, então fixe.** `ModelContextProtocol.Extensions.Tasks`
  ambos na mesma versão. Leia as `ModelContextProtocol` 2.4.1 (`[2.4.1]`)notas da versão
  antes de atualizar.
  [Atualize os clientes primeiro](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  A partir da versão 2.4.1, os resultados de Tasks sempre incluem
- **, e uma duração ilimitada é enviada como.** . Clientes Tasks
  `ttlMs`na versão 2.4.0 não conseguem ler esse `"ttlMs": null`Este servidor define
  como 15 minutos, então envia um número. `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  falha se o armazenamento ignora `DefaultTimeToLive` o chamador ou retorna

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->