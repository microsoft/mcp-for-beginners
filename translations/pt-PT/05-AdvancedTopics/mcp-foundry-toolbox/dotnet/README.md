# .NET: exemplo de agente alojado com Foundry Toolbox

**Opcional – requer a cloud.** Este exemplo faz parte da
[lição 5.18](../README.md), que está fora do percurso gratuito para principiantes.

> [!WARNING]
> **Requer Azure (recursos pagos).** Precisa de uma subscrição do Azure, de um
> projeto Microsoft Foundry com uma toolbox e de um modelo implementado. Estes
> recursos podem ter custos enquanto existirem. Siga
> [Limpar](#clean-up) quando terminar.

<!-- Separate callouts. -->

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ressalva sobre o endpoint alojado:** Esse alvo aplica-se ao código
e às ferramentas locais deste curso, não ao endpoint alojado da Foundry Toolbox. Este exemplo não
atesta qual a revisão do MCP que esse endpoint suporta. Leia a ressalva na
[lição 5.18](../README.md) antes de confiar em qualquer `2026-07-28` comportamento, e
acompanhe o progresso em [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## O que está incluído

| Projeto | Finalidade |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Agente alojado em `http://localhost:8088`. Obtém as ferramentas de uma toolbox com `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Envia uma pergunta ao agente e pergunta-lhe antes de executar qualquer ferramenta que necessite de aprovação. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | A verificação de aprovação. Sem dependências de pacotes, por isso é fácil de testar. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Testes rápidos offline da verificação de aprovação. Não é necessário Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Modelo para as suas definições. Copie-o para `.env`; nunca submeta `.env`. |

`HostedAgent` utiliza `Microsoft.Agents.AI.Foundry` e
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, que são
pacotes de pré-lançamento.

## Pré-requisitos

- [SDK do .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0).
- Uma subscrição do Azure, um projeto Foundry, um modelo de chat implementado e uma
  toolbox. Para a demonstração de aprovação, marque uma ferramenta da toolbox como
  `require_approval=always`. Consulte
  [Obter o endpoint da toolbox](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- A [CLI do Azure](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  com sessão iniciada `az login`, com acesso ao projeto.

## Configurar

Execute estes comandos a partir desta `dotnet` pasta:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Edite `.env` e defina:

- `FOUNDRY_PROJECT_ENDPOINT`: o endpoint do seu projeto,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: o nome da implementação do seu modelo.
- `TOOLBOX_NAME`: o nome da sua toolbox.

O agente termina com um erro se algum destes valores estiver em falta. `AddFoundryToolboxes`
liga-se ao endpoint de consumidor da toolbox, pelo que este exemplo utiliza sempre a
versão predefinida da toolbox. Para utilizar uma versão nova, promova-a; consulte
[Fixar uma versão da toolbox](../README.md#pin-a-toolbox-version).

## Executar os testes offline

```bash
dotnet run --project tests
```

A execução apresenta `PASS` para cada verificação e termina com um código diferente de zero se alguma
verificação falhar.

## Executar o agente e o cliente

1. Inicie o agente alojado num terminal:

   ```bash
   dotnet run --project HostedAgent
   ```

2. Num segundo terminal, faça uma pergunta que necessite da sua ferramenta de aprovação:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Quando o agente pretende utilizar uma ferramenta que necessita de aprovação, o cliente apresenta o nome
   da ferramenta e os argumentos e pergunta `Approve this MCP tool call? (y/N):`. Escreva `n`
   (ou prima Enter) e confirme que a ferramenta não é executada. Execute o cliente
   novamente e escreva `y` para permitir a execução.

Se redirecionar a entrada para o cliente, este rejeita todos os pedidos de aprovação
sem perguntar. O cliente nunca envia `"store": false`, porque o anfitrião precisa de
estado armazenado para associar a sua resposta ao pedido. Consulte
[A aprovação é da responsabilidade do seu código](../README.md#approval-is-your-codes-job).

## Limpar

1. Pare o agente com Ctrl+C e elimine `.env`.
2. Elimine a toolbox e quaisquer outros recursos que tenha criado. Siga
   [Limpar quando terminar](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->