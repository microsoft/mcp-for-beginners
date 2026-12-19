# Exemplo de Python: agente hospedado com Foundry Toolbox

**Opcional – requer nuvem.** Este exemplo faz parte de
[lição 5.18](../README.md), que fica fora da trilha gratuita para iniciantes.

> [!WARNING]
> **Requer Azure (recursos pagos).** Você precisa de uma assinatura do Azure, um
> projeto do Microsoft Foundry com uma toolbox e um modelo implantado. Esses
> recursos podem gerar custos enquanto existirem. Siga
> [Limpeza](#clean-up) ao terminar.

<!-- Separate callouts. -->

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ressalva sobre o endpoint hospedado:** Esse alvo se aplica ao código local
e às ferramentas deste curso, não ao endpoint hospedado do Foundry Toolbox. Este exemplo não
atesta qual revisão do MCP esse endpoint implementa. Leia a ressalva na
[lição 5.18](../README.md) antes de confiar em qualquer `2026-07-28` comportamento, e
acompanhe o progresso em [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## O que há aqui

| Arquivo | Finalidade |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Agente hospedado em `http://localhost:8088`. Obtém suas ferramentas de uma toolbox com `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Envia uma pergunta ao agente e pergunta a você antes de executar qualquer ferramenta que exija aprovação. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | A verificação de aprovação: somente biblioteca padrão, portanto é fácil de testar. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Testes offline da verificação de aprovação. Não precisa do Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Modelo para suas configurações. Copie-o para `.env`; nunca faça commit de `.env`. |

## Pré-requisitos

- Python 3.13 ou posterior.
- Uma assinatura do Azure, um projeto Foundry, um modelo de chat implantado e uma
  toolbox. Para a demonstração de aprovação, marque uma ferramenta da toolbox
  `require_approval=always`. Consulte
  [Obter o endpoint da toolbox](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- O [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  conectado com `az login`, com acesso ao projeto.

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

- `FOUNDRY_PROJECT_ENDPOINT`: o endpoint do seu projeto,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: o nome da implantação do modelo.
- `TOOLBOX_NAME`: o nome da sua toolbox. O agente segue a versão padrão da toolbox
  versão.
- Opcional `TOOLBOX_ENDPOINT`: defina-o como um endpoint com versão
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) para fixar uma
  versão. Ele tem prioridade sobre `TOOLBOX_NAME`.

## Executar os testes offline

Estes testes verificam as regras de aprovação sem Azure:

```bash
python -m pytest -q
```

## Executar o agente e o chamador

1. Inicie o agente hospedado em um terminal:

   ```bash
   python main.py
   ```

2. Em um segundo terminal (com o mesmo ambiente virtual ativado), faça uma
   pergunta que exija sua ferramenta de aprovação:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Quando o agente quiser usar uma ferramenta que exija aprovação, o chamador mostra o nome
   e os argumentos da ferramenta e pergunta `Approve this MCP tool call? (y/N):`. Digite `n`
   (ou pressione Enter) e confirme que a ferramenta não seja executada. Execute o chamador
   novamente e digite `y` para permitir que ela seja executada.

Se você redirecionar a entrada para o chamador ou executá-lo sem um terminal, ele nega todas as solicitações de
aprovação sem perguntar. O chamador nunca envia `"store": false`,
porque o host precisa de estado armazenado para associar sua resposta à solicitação. Consulte
[Aprovação é responsabilidade do seu código](../README.md#approval-is-your-codes-job).

## Limpeza

1. Pare o agente com Ctrl+C, exclua `.env`, e
   desative e exclua `.venv` se não precisar dele.
2. Exclua a toolbox e quaisquer outros recursos que você criou. Siga
   [Limpeza ao terminar](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->