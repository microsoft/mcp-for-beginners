# .NET: agente hospedado com Foundry Toolbox

**Opcional – requer nuvem.** Este exemplo faz parte da
[lição 5.18](../README.md), que está fora da trilha gratuita para iniciantes.

> [!WARNING]
> **Requer Azure (recursos pagos).** Você precisa de uma assinatura do Azure, um
> projeto do Microsoft Foundry com uma toolbox e um modelo implantado. Esses
> recursos podem gerar custos enquanto existirem. Siga as instruções de
> [Limpeza](#clean-up) ao terminar.

<!-- Separate callouts. -->

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Observação sobre o endpoint hospedado:** Esse alvo se aplica ao código
e às ferramentas locais deste curso, não ao endpoint hospedado do Foundry Toolbox. Este exemplo não
atesta qual revisão do MCP esse endpoint usa. Leia a observação em
[lição 5.18](../README.md) antes de confiar em qualquer `2026-07-28` comportamento e
acompanhe o progresso em [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## O que há aqui

| Projeto | Finalidade |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Agente hospedado em `http://localhost:8088`. Obtém suas ferramentas de uma toolbox com `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Envia uma pergunta ao agente e solicita sua aprovação antes de executar qualquer ferramenta que exija aprovação. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | A verificação de aprovação. Sem dependências de pacotes, por isso é fácil de testar. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Testes rápidos offline da verificação de aprovação. Não requer Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Modelo para suas configurações. Copie-o para `.env`; nunca faça commit de `.env`. |

`HostedAgent` usa `Microsoft.Agents.AI.Foundry` e
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, que são
pacotes de pré-lançamento.

## Pré-requisitos

- [SDK do .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0).
- Uma assinatura do Azure, um projeto do Foundry, um modelo de chat implantado e uma
  toolbox. Para a demonstração de aprovação, marque uma ferramenta da toolbox como
  `require_approval=always`. Consulte
  [Obter o endpoint da toolbox](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- A [CLI do Azure](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  com sessão iniciada com `az login`, com acesso ao projeto.

## Configuração

Execute estes comandos nesta `dotnet` pasta:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Edite `.env` e defina:

- `FOUNDRY_PROJECT_ENDPOINT`: o endpoint do seu projeto,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: o nome da implantação do seu modelo.
- `TOOLBOX_NAME`: o nome da sua toolbox.

O agente para com um erro se algum desses valores estiver ausente. `AddFoundryToolboxes`
se conecta ao endpoint de consumo da toolbox, portanto este exemplo sempre segue a
versão padrão da toolbox. Para usar uma nova versão, promova-a; consulte
[Fixar uma versão da toolbox](../README.md#pin-a-toolbox-version).

## Executar os testes offline

```bash
dotnet run --project tests
```

A execução exibe `PASS` para cada verificação e retorna um código diferente de zero se alguma
verificação falhar.

## Executar o agente e o cliente

1. Inicie o agente hospedado em um terminal:

   ```bash
   dotnet run --project HostedAgent
   ```

2. Em um segundo terminal, faça uma pergunta que exija sua ferramenta de aprovação:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Quando o agente quiser usar uma ferramenta que exige aprovação, o cliente mostra o
   nome e os argumentos e pergunta `Approve this MCP tool call? (y/N):`. Digite `n`
   (ou pressione Enter) e confirme que a ferramenta não será executada. Execute o cliente
   novamente e digite `y` para permitir que ela seja executada.

Se você redirecionar a entrada para o cliente, ele negará todas as solicitações de aprovação
sem perguntar. O cliente nunca envia `"store": false`, porque o host precisa de
estado armazenado para associar sua resposta à solicitação. Consulte
[A aprovação é responsabilidade do seu código](../README.md#approval-is-your-codes-job).

## Limpeza

1. Interrompa o agente com Ctrl+C e exclua `.env`.
2. Exclua a toolbox e quaisquer outros recursos criados. Siga as instruções de
   [Limpeza ao terminar](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->