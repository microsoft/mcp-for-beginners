# Soluções de servidores MCP via stdio

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Depois da [lição sobre stdio](../README.md), escolha uma solução. Cada guia explica
os respetivos pré-requisitos de execução e como a executar. O stdio (entrada e saída padrão)
liga um cliente a um processo local. Utilize Streamable HTTP para alojar separadamente um
servidor; o HTTP+SSE legado está obsoleto.

Escolha um ambiente de execução:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

As soluções demonstram ferramentas através de stdio. O stdio evita um ponto de escuta HTTP local
mas não substitui a implementação segura de ferramentas nem a autorização. Siga as
instruções do guia para um cliente compatível com o protocolo de destino.

## O que se segue

Continue com [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->