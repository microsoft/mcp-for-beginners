# Onde foi parar a lição 3.14: perguntar a um utilizador ou a um modelo

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Os exemplos autónomos de resumo para blogues e descrição de produtos foram
removidos. A amostragem está obsoleta ao abrigo da SEP-2577, mesmo quando o respetivo payload é transmitido
através de um pedido com várias rondas de ida e volta (MRTR). As novas implementações devem utilizar
APIs diretas dos fornecedores de modelos. Consulte o [registo de funcionalidades obsoletas](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
e o [registo de alterações](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## O que veio substituir isto

Escolha a linha correspondente ao que pretende fazer:

| Quer… | Consulte | Porquê |
| --- | --- | --- |
| **Perguntar a um utilizador** para obter um valor em falta e não sensível | [3.18 pedidos com várias rondas de ida e volta](../18-multi-round-trip/README.md) | O servidor devolve um `input_required` resultado com um pedido de elicitação, e o cliente tenta novamente com a resposta do utilizador. Os exemplos em Python, TypeScript e C# são executáveis. |
| **Pedir a um modelo** para gerar texto a partir do seu servidor | [5.6 Chamar um modelo diretamente](../../05-AdvancedTopics/mcp-sampling/README.md) | O servidor controla a configuração do fornecedor, os limites de custos e as credenciais. Isto também substitui a comparação direta com LLM eliminada. |
| **Pedir a um modelo** a partir do seu cliente ou anfitrião | [3.3 clientes de LLM](../03-llm-client/README.md) | O cliente mantém as credenciais do fornecedor, a seleção do modelo e a aprovação de ferramentas. Os exemplos abrangem Python, TypeScript e C#, Java e Rust. |
| **Fornecer contexto ao servidor**, como, por exemplo, o documento a utilizar | [3.17 núcleo sem estado](../17-stateless-core/README.md) e [5.4 contexto explícito](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Utilize argumentos numa lista de permissões, URIs de recursos e identificadores associados ao chamador em vez de uma capacidade Roots. |

Mantenha o estado de continuação opaco e devolva-o sem alterações. A integridade do estado e
a expiração não substituem a autorização do chamador nem impedem escritas duplicadas:
autorize cada nova tentativa e utilize idempotência duradoura, associada ao chamador, para mutações.
As [verificações partilhadas em Python](../tests/python/README.md#protocol-and-security-checks)
mantêm a cobertura de adulteração, expiração, associação do chamador ao pedido/e repetição, com uma configuração de teste exclusiva para elicitação.
com uma configuração de teste exclusiva para elicitação.

Esta via mantém-se como nota de substituição para favoritos existentes. Não existe aqui qualquer tarefa de Sampling
nem exemplo de Sampling executável.

## O que se segue

Continue com [MCP Apps](../15-mcp-apps/README.md) ou regresse ao
[percurso de aprendizagem](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->