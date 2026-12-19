# Integrar o MCP a serviços corporativos de IA

Esta lição tem como alvo a [especificação do MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, e
`azure-ai-ml` **1.35.2**, fixadas em [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avançado · Estimativa de 60–120 minutos**, sem incluir configuração, downloads,
e provisionamento na nuvem. Conclua o [Módulo 09](../../09-CaseStudy/README.md)
antes de voltar a esta lição. Para o ambiente de teste local, siga a
[configuração do módulo](../README.md#run-and-validate).
O controle de acesso baseado em função (RBAC) concede permissões por meio das funções atribuídas.
O Microsoft Foundry fornece serviços para criar aplicativos de IA. O Azure
Machine Learning (Azure ML) fornece serviços para gerenciar trabalhos e modelos de ML.

## Objetivos de aprendizagem

- Invocar um modelo configurado do Azure OpenAI/ou do Foundry a partir de uma ferramenta MCP.
- Conectar um agente do Microsoft Foundry a ferramentas por meio do cliente MCP oficial.
- Enviar um pipeline do Azure ML configurado pelo operador e expor metadados do modelo.
- Manter as credenciais da nuvem e a seleção de recursos fora das entradas controladas pelo modelo.

## Escolha um exemplo

Estes arquivos de origem usam SDKs atuais. Os testes usam provedores simulados e
clientes MCP oficiais:

| Integração | Origem | Limite |
| --- | --- | --- |
| Geração direta de modelo | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | A ferramenta MCP invoca uma implantação configurada da API Responses |
| Orquestração de agente do Foundry | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | O host mapeia chamadas de função aprovadas para o MCP moderno |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | O servidor local expõe um trabalho revisado e a versão exata do modelo registrado |

O MCP transporta solicitações, esquemas e resultados. A inferência do modelo,
o estado da conversa do agente e a computação de ML permanecem em serviços externos ao protocolo.
Nem a descoberta nem uma anotação de ferramenta concedem permissão para usá-los.

## Configuração direta de modelo e agente

Siga [a geração direta pelo provedor](../mcp-sampling/README.md) para o
endpoint compatível com OpenAI e a [integração com o Foundry](../mcp-foundry-agent-integration/README.md)
para o endpoint do projeto. Use o nome real da implantação do seu recurso,
não o nome de um modelo copiado de um tutorial. Os tipos de endpoint não são intercambiáveis.

`DefaultAzureCredential` usa sua identidade de desenvolvimento autorizada ou a identidade gerenciada de uma
implantação. Conceda somente as funções exigidas por cada serviço.
O token bearer do serviço de modelo não é um token de acesso MCP; não o passe
para outro recurso.

## Configuração do Azure ML

O exemplo de ML não aceita assinaturas, modelos, caminhos de sistema de arquivos
ou trabalhos executáveis arbitrários nos argumentos da ferramenta. O operador define:

| Variável | Valor |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Assinatura que contém o workspace |
| `AZURE_RESOURCE_GROUP` | Grupo de recursos do workspace |
| `AZURE_ML_WORKSPACE` | Workspace existente |
| `AZURE_ML_JOB_FILE` | Caminho absoluto para o trabalho revisado/YAML do pipeline |
| `AZURE_ML_MODEL_NAME` | Nome do modelo registrado existente |
| `AZURE_ML_MODEL_VERSION` | Versão exata do modelo registrado |

A partir de `05-AdvancedTopics`, com os requisitos fixados instalados e uma identidade
autorizada:

```powershell
python samples\ml_server.py
```

Configure seu host MCP para iniciar esse comando stdio. `model_metadata` lê
a identidade e a versão do modelo configurado. `submit_pipeline` chama
`MLClient.jobs.create_or_update` com o trabalho carregado por `load_job`; a ferramenta
retorna o nome, o ID e o status do envio, sem afirmar que ele foi concluído.
O YAML revisado deve se referir a recursos de computação, ambientes e entradas autorizados.

**O envio do pipeline é um efeito colateral e pode gerar custos.** Exija aprovação do host
e RBAC do Azure antes da execução. As anotações destrutivas e/não idempotentes
são dicas, não um mecanismo de imposição. Não exponha esse processo local
como um serviço remoto sem autenticação nem repita automaticamente um envio
de resultado incerto. A implantação de um novo endpoint de modelo online é, deliberadamente,
uma tarefa do operador, não um efeito colateral oculto na descoberta do modelo.

## Validação e exercício

```powershell
python -m pytest tests\test_providers.py -q
```

Os testes usam tipos de modelo dos SDKs atuais e simulações para operações/pagas na nuvem.
Eles não exercitam geração ao vivo no Foundry, criação de agentes, envio ao Azure ML,
acesso ao modelo ou implantação. Teste esses itens com credenciais e
recursos provisionados; o comportamento simulado não comprova permissões reais nem a
disponibilidade do modelo.

Escolha uma integração e mapeie os limites de identidade, consentimento, retenção de dados e
custos. Teste uma falha do provedor e uma operação negada antes de executar
o exercício ao vivo. Preserve os IDs de trabalho retornados para que um operador possa inspecionar ou
cancelar o trabalho sem enviá-lo novamente.

## Verificação e resumo

Se `submit_pipeline` retornar um ID de trabalho, o treinamento foi concluído? Não. O ID
confirma o envio, não a conclusão; verifique separadamente o status do trabalho. O
host deve aprovar o efeito colateral, e as credenciais da nuvem permanecem separadas da
autorização MCP.

## Referências

- [SDK do Azure ML 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Chamada de função do Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Suporte do SDK do Azure OpenAI](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Próximos passos

**Anterior:** [Estudo de caso do Módulo 09](../../09-CaseStudy/README.md) ·
**Próximo:** [conteúdo multimodal](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->