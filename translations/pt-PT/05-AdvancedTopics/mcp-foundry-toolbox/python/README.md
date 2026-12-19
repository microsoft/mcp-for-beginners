# Exemplo de Python: agente alojado com Foundry Toolbox

**Opcional – requer acesso à cloud.** Este exemplo faz parte da
[lição 5.18](../README.md), que está fora do percurso gratuito para principiantes.

> [!WARNING]
> **Requer Azure (recursos pagos).** Precisa de uma subscrição do Azure, de um
> projeto Microsoft Foundry com uma toolbox e de um modelo implementado. Estes
> recursos podem ter custos enquanto existirem. Siga
> [Limpar](#clean-up) quando terminar.

<!-- Separate callouts. -->

> Esta lição tem como objetivo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nota sobre o endpoint alojado:** Esse objetivo aplica-se ao código local
e às ferramentas deste curso, não ao endpoint alojado do Foundry Toolbox. Este exemplo não
atesta qual a revisão MCP utilizada por esse endpoint. Leia a nota em
[lição 5.18](../README.md) antes de confiar em qualquer `2026-07-28` comportamento, e
acompanhe o progresso em [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## O que está incluído

| Ficheiro | Finalidade |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Agente alojado em `http://localhost:8088`. Obtém as ferramentas de uma toolbox com `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Envia uma pergunta ao agente e pede a sua aprovação antes de executar qualquer ferramenta que a exija. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | A verificação de aprovação: apenas com a biblioteca padrão, por isso é fácil de testar. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Testes offline da verificação de aprovação. Não é necessário Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Modelo para as suas definições. Copie-o para `.env`; nunca faça commit de `.env`. |

## Pré-requisitos

- Python 3.13 ou posterior.
- Uma subscrição do Azure, um projeto Foundry, um modelo de chat implementado e uma
  toolbox. Para a demonstração de aprovação, marque uma ferramenta da toolbox
  `require_approval=always`. Consulte
  [Obter o endpoint da toolbox](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- O [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  com sessão iniciada com `az login`, com acesso ao projeto.

## Configuração

Execute estes comandos a partir desta `python` pasta:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Edite `.env` e defina:

- `FOUNDRY_PROJECT_ENDPOINT`: o endpoint do projeto,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: o nome da implementação do modelo.
- `TOOLBOX_NAME`: o nome da toolbox. O agente segue a versão predefinida da
  toolbox.
- Opcional `TOOLBOX_ENDPOINT`: defina-o como um endpoint com versão
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) para fixar uma
  versão. Tem prioridade sobre `TOOLBOX_NAME`.

## Executar os testes offline

Estes testes verificam as regras de aprovação sem Azure:

```bash
python -m pytest -q
```

## Executar o agente e o cliente

1. Inicie o agente alojado num terminal:

   ```bash
   python main.py
   ```

2. Num segundo terminal (com o mesmo ambiente virtual ativo), faça uma
   pergunta que necessite da sua ferramenta de aprovação:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Quando o agente quiser usar uma ferramenta que exija aprovação, o cliente apresenta o nome e os argumentos da ferramenta e pergunta
   e pede `Approve this MCP tool call? (y/N):`. Escreva `n`
   (ou prima Enter) e confirme que a ferramenta não é executada. Execute o cliente
   novamente e escreva `y` para permitir que seja executada.

Se canalizar a entrada para o cliente ou o executar sem um terminal, este recusa todos os pedidos de
aprovação sem perguntar. O cliente nunca envia `"store": false`,
porque o anfitrião precisa de manter o estado armazenado para associar a sua resposta ao pedido. Consulte
[A aprovação é da responsabilidade do seu código](../README.md#approval-is-your-codes-job).

## Limpar

1. Pare o agente com Ctrl+C, elimine `.env`e
   desative e elimine `.venv` se não precisar dele.
2. Elimine a toolbox e quaisquer outros recursos que tenha criado. Siga
   [Limpar quando terminar.](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->