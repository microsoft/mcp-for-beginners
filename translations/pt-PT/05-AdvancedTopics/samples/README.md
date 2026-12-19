# Exemplos avançados de MCP executáveis

Estas amostras destinam-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, e
`azure-ai-ml` **1.35.2**, com as versões completas fixadas em
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Os testes usam `pytest` **9.2.0**.
Pedidos de várias rondas (MRTR) permitem que um servidor solicite dados antes de um cliente
repetir uma operação com a resposta.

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
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) e [cliente](../../../../05-AdvancedTopics/samples/advanced_client.py) | Gestores de contexto, encaminhamento, multimédia, progresso, recursos, pedidos, MRTR | Nenhum; dados sintéticos públicos |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | HTTP Streamable sem estado, verificações de/Host/Origin | Nenhum; apenas operações aritméticas, local e sem autenticação |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Adaptador de fluxo limitado e limpeza | Nenhum; filas do SDK em processo |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Substituição direta do fornecedor para Sampling | Implementação de modelo Foundry configurada |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Ferramenta para tarefas Azure ML revistas e modelos registados | Área de trabalho, tarefa e modelo configurados |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Dois agentes com posições opostas e um juiz, com base em evidências MCP partilhadas | Cliente do fornecedor injetado |
| [Servidor de pesquisa](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Quatro ferramentas SerpAPI | Chave SerpAPI para execução em tempo real |
| [Ponte Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Chamadas de funções de agentes aprovadas através do MCP moderno | Projeto Foundry configurado |

Os testes simulam os fornecedores de cloud pagos/nos respetivos limites, nunca como alternativa de produção
de contingência. Os testes locais não exercitam o Azure/Foundry, SerpAPI ou
brokers distribuídos; estes requerem recursos aprovisionados e credenciais. Nenhum
teste local bem-sucedido constitui uma garantia de autorização ou capacidade na cloud.

A associação da identidade do servidor de contexto corresponde ao utilizador do SO que o inicia, sendo adequada
apenas para stdio local. Não o exponha como serviço HTTP partilhado. Use o
[exemplo de OAuth](../mcp-oauth2-demo/README.md) e as
[orientações de segurança](../mcp-security/README.md) para recursos remotos protegidos.

Para consultar as APIs subjacentes do SDK, veja o
[SDK de Python](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[chamadas de funções do Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
e o [SDK do Azure ML](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Regresse ao [índice do módulo](../README.md) para escolher uma lição e o respetivo exercício.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->