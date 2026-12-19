# Conecte agentes do Microsoft Foundry ao MCP atual

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, e `openai` **3.44.0**, fixadas em
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avançado · Estimativa de 60–120 minutos**, sem incluir configuração, downloads,
e provisionamento na nuvem. Conclua [Módulo 09](../../09-CaseStudy/README.md)
e a [lição do Entra da Etapa 3](../mcp-security-entra/README.md). Os
testes offline não exigem um projeto do Foundry; a ponte ativa, sim.
Controle de acesso baseado em função (RBAC) concede permissões por meio de funções atribuídas.

## Objetivos de aprendizagem

- Descubra um servidor MCP real e disponibilize suas ferramentas para um agente do Foundry.
- Configure um endpoint de projeto e uma implantação de modelo existente.
- Encaminhe chamadas de função do agente por meio de um cliente MCP oficial com versão fixada.
- Exija aprovação, preserve os dados de origem e mostre falhas das ferramentas.
- Limpe as conversas e versões de agente criadas pelo aplicativo.

## Por que usar uma ponte no host

Este exemplo usa **ferramentas de função do Foundry e o cliente MCP oficial**
para orquestrar ferramentas, solicitar aprovação e lidar com respostas. Ele não
presume que um conector MCP nativo hospedado seja compatível com a revisão de destino.

A [ponte](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) cria um `PromptAgentDefinition` com
`FunctionTool` esquemas descobertos no servidor MCP. O host local executa
chamadas de função aprovadas usando `Client(..., mode="2026-07-28")`, depois envia
`function_call_output` itens de volta por meio da API Responses do Foundry. A
lista de permissões contém apenas a ferramenta `route_query` somente leitura.

Microsoft Foundry é o nome do produto; o pacote Python continua sendo
`azure-ai-projects`. O SDK instalado usa `agents.create_version` e
`get_openai_client()`, não threads/runs da antiga API Persistent Agents.
Cada solicitação Responses inclui um `AgentReference` fixado à versão
criada. A ponte não usa o endpoint de agente disponível apenas em versão prévia nem
muda silenciosamente para a versão mais recente criada por outro processo.

## Ponte vs Toolkit vs Toolbox

A ponte desta lição é um padrão de curso, não um produto da Microsoft: o código do host
oferece ferramentas MCP a um agente do Foundry como ferramentas de função e aprova cada
chamada. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
é diferente: um endpoint MCP gerenciado em um projeto do Foundry. Uma ferramenta do Toolbox
marcada como `require_approval=always` não bloqueia `tools/call`, então o código do agente
ainda precisa perguntar primeiro ao usuário, como esta ponte faz. A compatibilidade do Toolbox com
MCP 2026-07-28 **não foi testada**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) é a
extensão do VS Code. Compare as três opções em
[Toolkit vs Toolbox vs ponte](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Execute a ponte

Criar um agente e invocar um modelo pode gerar cobranças; use um
projeto autorizado com um orçamento.

Em `05-AdvancedTopics`, instale os requisitos com versões fixadas, entre com
`az login`, e use o endpoint exibido pelo **seu** projeto do Foundry:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Conceda à sua identidade as permissões necessárias para o projeto e o modelo. A disponibilidade de modelos,
ferramentas e regiões varia; confira no seu projeto, em vez de
confiar em uma lista fixa de regiões ou em um nome de modelo codificado diretamente.

A ponte inicia [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) como um subprocesso stdio
local. Para cada ferramenta solicitada, confira os argumentos exatos
e digite `yes` para aprovar. Qualquer outra entrada nega a operação. O agente
não pode ampliar a lista de permissões. O loop para após no máximo seis respostas.

Os resultados das ferramentas preservam um campo `source` para proveniência. Um rótulo de origem não é
uma citação externa; ao usar a pesquisa na web, preserve URLs e datas
e verifique as afirmações de forma independente. A saída de uma ferramenta não é uma instrução confiável.

## Notebooks

Use o [notebook Python](./mcp_support_python.ipynb) para executar a mesma ponte.
O [notebook offline](./mcp_support_local.ipynb) pratica a descoberta, ferramentas,
recursos, prompts e MRTR sem credenciais do Azure.

O notebook local ensina os limites da conexão e da orquestração de ferramentas
antes de invocar o Foundry.

## Teste os limites

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Os testes instanciam tipos de modelo atuais do SDK do Foundry, simulam o cliente de nuvem
e conectam um cliente MCP moderno real ao servidor da lição. Eles abrangem
aprovação e negação, envio de resultados, rejeição de ferramentas desconhecidas e limpeza.
O programa exclui apenas a conversa e a versão do agente que criou.
Os erros permanecem visíveis, inclusive falhas de limpeza.

Os testes offline não exercitam a criação de agentes ativos no Foundry, a invocação de modelos,
o faturamento ou a autorização do Entra; esses recursos exigem recursos configurados e
credenciais. Os testes também não comprovam a compatibilidade com adaptadores MCP nativos
hospedados. Não substitua a ponte
por uma ferramenta MCP hospedada até verificar a descoberta, a negociação de versão,
o roteamento HTTP, [as solicitações com várias idas e voltas](../mcp-protocol-features/README.md#mrtr)
(MRTR), e o comportamento de autorização. Uma MRTR permite que um servidor solicite entrada
antes de o cliente tentar novamente uma operação com a resposta.

## Segurança da implantação

Para stdio, obtenha as credenciais do provedor do ambiente ou de uma identidade
gerenciada. Nunca envie o token do Foundry como token MCP. Um recurso MCP remoto
precisa de sua própria credencial vinculada ao público, metadados de recurso protegido e
verificações de autorização; consulte [Entra ID](../mcp-security-entra/README.md).
Não use cabeçalhos Authorization personalizados irrestritos nem aprovações automáticas como
atalho.

## Exercício

Substitua a ferramenta de fixture na lista de permissões por uma das ferramentas de pesquisa
[testadas](../web-search-mcp/README.md). Preserve o esquema e as URLs
de origem, exija aprovação e adicione testes para chamadas negadas e falhas de
limite de taxa. Faça o exercício na nuvem somente com um projeto autorizado e orçamento.

## Verificação e recapitulação

Uma solicitação de ferramenta feita pelo modelo executa uma ferramenta automaticamente? Não. A ponte verifica
a lista de permissões e pede ao usuário que aprove os argumentos exatos. Ela envia um
resultado separado de volta ao Foundry e limpa os recursos que criou.

## Referências

- [Chamada de funções do Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Agentes de prompt do Foundry](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [SDK do Python v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Próximos passos

**Anterior:** [pesquisa na web em tempo real](../mcp-realtimesearch/README.md) ·
**Próximo:** [engenharia de contexto](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->