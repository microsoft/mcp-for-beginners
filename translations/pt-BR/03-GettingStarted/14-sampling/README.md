# Onde a lição 3.14 mudou: pergunte a um usuário ou a um modelo

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Os exemplos independentes de resumo para blog e descrição de produto foram
removidos. O Sampling está obsoleto segundo a SEP-2577, mesmo quando a carga útil é enviada
por meio de uma solicitação com várias idas e voltas (MRTR). As novas implementações devem usar
APIs diretas de provedores de modelos. Consulte o [registro de recursos obsoletos](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
e o [registro de revisões](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## O que entrou no lugar

Escolha a linha que corresponde ao que você quer fazer:

| Você quer… | Acesse | Por quê |
| --- | --- | --- |
| **Perguntar a um usuário** um valor ausente e não confidencial | [3.18 solicitações com várias idas e voltas](../18-multi-round-trip/README.md) | O servidor retorna um `input_required` resultado com uma solicitação de elicitação, e o cliente tenta novamente com a resposta do usuário. Os exemplos em Python, TypeScript e C# são executáveis. |
| **Pedir a um modelo** para gerar texto a partir do seu servidor | [5.6 Chamar um modelo diretamente](../../05-AdvancedTopics/mcp-sampling/README.md) | O servidor controla a configuração do provedor, os limites de custo e as credenciais. Isso também substitui a comparação direta com LLM, que foi removida. |
| **Pedir a um modelo** a partir do seu cliente ou host | [3.3 Clientes de LLM](../03-llm-client/README.md) | O cliente mantém as credenciais do provedor, a seleção do modelo e a aprovação de ferramentas. Os exemplos abrangem Python, TypeScript e C#, Java e Rust. |
| **Fornecer contexto ao servidor**, como qual documento usar | [3.17 núcleo sem estado](../17-stateless-core/README.md) e [5.4 contexto explícito](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Use argumentos permitidos por lista de permissões, URIs de recursos e identificadores vinculados ao chamador, em vez de um recurso Roots. |

Mantenha o estado de continuação opaco e retransmita-o sem alterações. A integridade e a
expiração do estado não substituem a autorização do chamador nem impedem gravações duplicadas:
autorize cada nova tentativa e use idempotência durável vinculada ao chamador para mutações.
As [verificações compartilhadas em Python](../tests/python/README.md#protocol-and-security-checks)
mantêm a cobertura contra adulteração, expiração e vinculação da solicitação/do chamador, além da cobertura contra repetição, com um dispositivo de teste
exclusivo para elicitação.

Esta opção permanece como uma nota de substituição para favoritos existentes. Não há mais atribuição de Sampling
nem exemplos executáveis de Sampling aqui.

## O que vem a seguir

Continue com [MCP Apps](../15-mcp-apps/README.md) ou volte à
[trilha de aprendizagem](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->