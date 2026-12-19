# Integrar o MCP com serviços de IA empresarial

Esta lição tem como alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilize Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, e
`azure-ai-ml` **1.35.2**, fixado em [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avançado · Duração estimada: 60–120 minutos**, excluindo a configuração, as transferências
e o aprovisionamento da cloud. Conclua [Módulo 09](../../09-CaseStudy/README.md)
antes de regressar a esta lição. Para o ambiente de teste local, siga a
[configuração do módulo](../README.md#run-and-validate).
O controlo de acesso baseado em funções (RBAC) concede permissões através de funções atribuídas.
O Microsoft Foundry disponibiliza serviços para criar aplicações de IA. O Azure
Machine Learning (Azure ML) disponibiliza serviços para gerir tarefas e modelos de ML.

## Objetivos de aprendizagem

- Invoque um modelo Azure OpenAI configurado/modelo do Foundry a partir de uma ferramenta MCP.
- Ligue um agente do Microsoft Foundry a ferramentas através do cliente MCP oficial.
- Submeta um pipeline do Azure ML configurado por um operador e exponha os metadados do modelo.
- Mantenha as credenciais da cloud e a seleção de recursos fora dos dados controlados pelo modelo.

## Escolher um exemplo

Estes ficheiros de origem utilizam SDKs atuais. Os respetivos testes utilizam fornecedores simulados e
clientes MCP oficiais:

| Integração | Origem | Limite |
| --- | --- | --- |
| Geração direta de modelos | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | A ferramenta MCP invoca uma implementação configurada da Responses API |
| Orquestração de agentes do Foundry | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | O anfitrião associa chamadas de funções aprovadas ao MCP moderno |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | O servidor local expõe uma tarefa revista e a versão exata do modelo registado |

O MCP transporta pedidos, esquemas e resultados. A inferência do modelo,
o estado da conversação do agente e a computação de ML continuam a ser serviços externos ao protocolo.
Nem a descoberta nem uma anotação de ferramenta concedem autorização para os utilizar.

## Configuração direta de modelos e agentes

Siga [a geração direta do fornecedor](../mcp-sampling/README.md) para o
ponto final compatível com OpenAI e a [integração com o Foundry](../mcp-foundry-agent-integration/README.md)
para o ponto final do projeto. Utilize o nome de implementação real do seu recurso,
não um nome de modelo copiado de um tutorial. Os tipos de ponto final não são intercambiáveis.

`DefaultAzureCredential` utiliza a sua identidade de desenvolvimento autorizada ou a identidade gerida de uma
implementação. Conceda apenas as funções necessárias para cada serviço.
O token bearer do serviço de modelos não é um token de acesso MCP; não o transmita
a outro recurso.

## Configuração do Azure ML

O exemplo de ML não aceita argumentos de ferramenta com uma subscrição, um modelo, um caminho do sistema de ficheiros
ou uma tarefa executável arbitrários. O operador define:

| Variável | Valor |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Subscrição que contém a área de trabalho |
| `AZURE_RESOURCE_GROUP` | Grupo de recursos da área de trabalho |
| `AZURE_ML_WORKSPACE` | Área de trabalho existente |
| `AZURE_ML_JOB_FILE` | Caminho absoluto para a tarefa revista/YAML do pipeline |
| `AZURE_ML_MODEL_NAME` | Nome do modelo registado existente |
| `AZURE_ML_MODEL_VERSION` | Versão exata do modelo registado |

A partir de `05-AdvancedTopics`, com os requisitos fixados instalados e uma identidade
autorizada:

```powershell
python samples\ml_server.py
```

Configure o anfitrião MCP para iniciar esse comando stdio. `model_metadata` lê
a identidade e a versão do modelo configurado. `submit_pipeline` chama
`MLClient.jobs.create_or_update` com a tarefa carregada por `load_job`; a ferramenta
devolve o nome, o ID e o estado da submissão, sem afirmar que foi concluída.
O YAML revisto tem de referenciar recursos de computação, ambientes e entradas autorizados.

**A submissão de um pipeline é um efeito secundário e pode gerar custos.** Exija aprovação do anfitrião
e RBAC do Azure antes da execução. As/anotações não idempotentes
e destrutivas são apenas indicações, não um mecanismo de aplicação. Não exponha este processo
local como um serviço remoto sem autenticação nem repita automaticamente uma
submissão cujo resultado seja incerto. A implementação de um novo ponto final de modelo online é, deliberadamente,
uma tarefa do operador, não um efeito secundário oculto na descoberta de modelos.

## Validação e exercício

```powershell
python -m pytest tests\test_providers.py -q
```

Os testes utilizam tipos de modelo dos SDKs atuais e simulações para operações de cloud/pagas.
Não testam a geração em direto do Foundry, a criação de agentes, a submissão ao Azure ML,
o acesso a modelos nem a implementação. Teste estas operações com credenciais e
recursos aprovisionados; o comportamento simulado não comprova as permissões em vigor nem a
disponibilidade do modelo.

Escolha uma integração e defina os limites relativos à identidade, ao consentimento, à retenção de dados e aos
custos. Teste uma falha do fornecedor e uma operação recusada antes de executar
o exercício em direto. Guarde os IDs das tarefas devolvidos para que um operador possa inspecionar ou
cancelar o trabalho sem o submeter novamente.

## Verificação e resumo

Se `submit_pipeline` devolver um ID de tarefa, significa que a formação foi concluída? Não. O ID
confirma a submissão, não a conclusão; inspecione separadamente o estado da tarefa. O
anfitrião tem de aprovar o efeito secundário e as credenciais da cloud têm de permanecer separadas da
autorização MCP.

## Referências

- [SDK do Azure ML 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Chamadas de funções do Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Suporte do SDK do Azure OpenAI](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## O que se segue

**Anterior:** [Estudo de caso do Módulo 09](../../09-CaseStudy/README.md) ·
**Seguinte:** [conteúdo multimodal](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->