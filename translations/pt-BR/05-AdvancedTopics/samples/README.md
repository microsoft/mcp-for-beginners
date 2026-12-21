# Exemplos avançados de MCP prontos para execução

Estas amostras têm como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, e
`azure-ai-ml` **1.35.2**, com todas as versões fixadas em
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Os testes usam `pytest` **9.2.0**.
Solicitações com várias idas e voltas (MRTR) permitem que um servidor solicite entrada antes que um cliente
tente novamente uma operação com a resposta.

Siga a [configuração do módulo](../README.md#run-and-validate) para criar e ativar
um ambiente virtual. Em `05-AdvancedTopics`, execute:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Origem | Lição | Serviço externo |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) e [cliente](../../../../05-AdvancedTopics/samples/advanced_client.py) | Manipuladores de contexto, roteamento, mídia, progresso, recursos, prompts, MRTR | Nenhum; dados sintéticos públicos |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | HTTP Streamable sem estado, verificações de Host/Origin | Nenhum; apenas aritmética, local e sem autenticação |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Adaptador de fluxo limitado e limpeza | Nenhum; filas do SDK no mesmo processo |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Substituição direta do provedor para Sampling | Implantação configurada de modelo do Foundry |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Ferramenta de trabalhos do Azure ML e modelos registrados, revisada | Workspace, trabalho e modelo configurados |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Dois agentes opostos e um juiz usando evidências MCP compartilhadas | Cliente de provedor injetado |
| [Servidor de pesquisa](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Quatro ferramentas SerpAPI | Chave da SerpAPI para execução em tempo real |
| [Ponte do Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Chamadas de função de agente aprovadas por meio do MCP moderno | Projeto do Foundry configurado |

Os testes simulam/provedores de nuvem pagos em seus limites, nunca como um
substituto. Os testes locais não exercitam Azure/Foundry, SerpAPI nem
brokers distribuídos; eles exigem recursos provisionados e credenciais. Nenhum
teste local aprovado representa uma afirmação de autorização ou capacidade na nuvem.

O vínculo de identidade do servidor de contexto é o usuário do SO que o inicia, sendo adequado
somente para stdio local. Não o exponha como um serviço HTTP compartilhado. Use o
[exemplo de OAuth](../mcp-oauth2-demo/README.md) e as
[orientações de segurança](../mcp-security/README.md) para recursos remotos protegidos.

Para consultar as APIs subjacentes do SDK, veja o
[SDK do Python](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[chamadas de função do Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
e o [SDK do Azure ML](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Volte ao [índice do módulo](../README.md) para escolher uma lição e seu exercício.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->