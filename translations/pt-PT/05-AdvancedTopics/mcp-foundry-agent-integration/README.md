# Ligar agentes do Microsoft Foundry ao MCP atual

Esta lição tem como alvo a especificação [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilize Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, e `openai` **3.44.0**, fixado em
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avançado · Duração estimada: 60–120 minutos**, sem incluir a configuração, as transferências
e o aprovisionamento na cloud. Conclua [Módulo 09](../../09-CaseStudy/README.md)
e a [lição Entra da Etapa 3](../mcp-security-entra/README.md). Os
testes offline não requerem um projeto Foundry; a ponte em funcionamento requer-no.
O controlo de acesso baseado em funções (RBAC) concede permissões através de funções atribuídas.

## Objetivos de aprendizagem

- Descubra um servidor MCP real e disponibilize as respetivas ferramentas a um agente Foundry.
- Configure um endpoint de projeto e uma implementação de modelo existente.
- Encaminhe chamadas de funções do agente através de um cliente MCP oficial, com a versão fixada.
- Exija aprovação, preserve os dados de origem e apresente as falhas das ferramentas.
- Limpe as conversas e as versões do agente criadas pela aplicação.

## Porquê utilizar uma ponte do lado do anfitrião

Este exemplo utiliza **ferramentas de função do Foundry e o cliente MCP oficial**
para orquestrar ferramentas, solicitar aprovação e processar respostas. Não
parte do princípio de que um conector MCP nativo alojado suporta a revisão pretendida.

A [ponte](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) cria uma `PromptAgentDefinition` com
`FunctionTool` esquemas descobertos no servidor MCP. O anfitrião local executa
chamadas de funções aprovadas com `Client(..., mode="2026-07-28")`, e depois envia
`function_call_output` os itens de volta através da API Responses do Foundry. A
lista de permissões contém apenas a ferramenta só de leitura `route_query` .

Microsoft Foundry é o nome do produto; o pacote Python continua a chamar-se
`azure-ai-projects`. O SDK instalado utiliza `agents.create_version` e
`get_openai_client()`, e não threads/runs da antiga API Persistent Agents.
Cada pedido Responses inclui um `AgentReference` fixado à
versão criada. A ponte não utiliza o endpoint de agentes exclusivo de pré-visualização nem muda silenciosamente para a versão mais recente criada por outro processo.
A ponte não utiliza o endpoint de agentes exclusivo de pré-visualização nem muda silenciosamente para a versão mais recente criada por outro processo.

## Ponte vs Toolkit vs Toolbox

A ponte desta lição é um padrão do curso, não um produto Microsoft: o código do anfitrião
disponibiliza ferramentas MCP a um agente Foundry como ferramentas de função e aprova cada
chamada. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
é diferente: um endpoint MCP gerido num projeto Foundry. Uma ferramenta do Toolbox
marcada como `require_approval=always` não bloqueia `tools/call`, por isso o código do agente
tem ainda de perguntar primeiro ao utilizador, como esta ponte faz. A compatibilidade do Toolbox com
MCP 2026-07-28 **não foi testada**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) é a
extensão do VS Code. Compare os três em
[Toolkit vs Toolbox vs ponte](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Executar a ponte

A criação de um agente e a invocação de um modelo podem gerar custos; utilize um
projeto autorizado com um orçamento.

A partir de `05-AdvancedTopics`, instale os requisitos fixados, inicie sessão com
`az login`, e utilize o endpoint apresentado pelo **seu** projeto Foundry:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Conceda à sua identidade as permissões necessárias para o projeto e o modelo. A disponibilidade dos modelos,
das ferramentas e por região varia; confirme-a no seu projeto em vez
de depender de uma lista fixa de regiões ou de um nome de modelo codificado.

A ponte inicia [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) como subprocesso local stdio. Para cada ferramenta solicitada, inspecione os argumentos exatos
e escreva
para aprovar. Qualquer outra entrada recusa a operação. O agente `yes` não pode expandir a lista de permissões. O ciclo termina após, no máximo, seis respostas.
Os resultados das ferramentas preservam um

campo `source` para proveniência. Um rótulo de origem não é
uma citação externa; ao utilizar a pesquisa na Web, preserve os URLs e as datas
e verifique as afirmações de forma independente. O resultado da ferramenta não é uma instrução fidedigna.

## Notebooks

Utilize o [notebook Python](./mcp_support_python.ipynb) para executar a mesma ponte.
O [notebook offline](./mcp_support_local.ipynb) exercita a descoberta, as ferramentas,
os recursos, as instruções e o MRTR sem credenciais do Azure.

O notebook local ensina os limites da ligação e da orquestração de ferramentas
antes de invocar o Foundry.

## Testar os limites

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Os testes instanciam tipos de modelo atuais do SDK Foundry, simulam o cliente da cloud
e ligam um cliente MCP moderno real ao servidor da lição. Abrangem
aprovação e recusa, envio de resultados, rejeição de ferramentas desconhecidas e limpeza.
O programa elimina apenas a conversa e a versão do agente que criou.
Os erros permanecem visíveis, incluindo falhas de limpeza.

Os testes offline não exercitam a criação de agentes Foundry em funcionamento, a invocação de modelos,
a faturação ou a autorização Entra; estas requerem recursos e
credenciais configurados. Os testes também não estabelecem a compatibilidade de um adaptador MCP nativo alojado. Não substitua a ponte
por uma ferramenta MCP alojada até verificar a descoberta, a negociação de versões,
o encaminhamento HTTP,
os pedidos com várias rondas [MRTR](../mcp-protocol-features/README.md#mrtr)
(, e o comportamento da autorização. Um MRTR permite que um servidor peça dados de entrada)antes de o cliente repetir uma operação com a resposta.
antes de o cliente repetir uma operação com a resposta.

## Segurança da implementação

Para stdio, obtenha as credenciais do fornecedor a partir do ambiente ou de uma identidade
gerida. Nunca envie o token Foundry como token MCP. Um recurso MCP remoto
necessita das suas próprias credenciais vinculadas ao público-alvo, de metadados de recurso protegido e de
verificações de autorização; consulte [Microsoft Entra ID](../mcp-security-entra/README.md).
Não utilize cabeçalhos Authorization personalizados sem restrições nem aprovações automáticas como
atalho.

## Exercício

Substitua a ferramenta de teste da lista de permissões por uma das ferramentas de
[pesquisa](../web-search-mcp/README.md). Preserve o respetivo esquema e os URLs de origem,
exija aprovação e adicione testes para chamadas recusadas e falhas de limitação
de taxa. Execute o exercício na cloud apenas com um projeto autorizado e um orçamento.

## Verificação e recapitulação

Um pedido de ferramenta de um modelo executa automaticamente uma ferramenta? Não. A ponte verifica
a lista de permissões e pede ao utilizador que aprove os argumentos exatos. Envia um
resultado separado de volta para o Foundry e limpa os recursos que criou.

## Referências

- [Chamada de funções do Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Agentes de prompts do Foundry](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [SDK Python v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## O que se segue

**Anterior:** [pesquisa na Web em tempo real](../mcp-realtimesearch/README.md) ·
**Seguinte:** [engenharia de contexto](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->