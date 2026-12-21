# Soluções de servidor MCP stdio

Esta lição tem como referência a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Depois da [lição sobre stdio](../README.md), escolha uma solução. Cada guia explica
seus pré-requisitos de runtime e como executá-lo. O stdio (entrada e saída padrão)
conecta um cliente a um processo local. Use Streamable HTTP para um servidor hospedado separadamente; o HTTP+SSE legado está obsoleto.
o HTTP+SSE legado está obsoleto.

Escolha um runtime:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

As soluções demonstram ferramentas via stdio. O stdio evita um listener HTTP local
mas não substitui a implementação segura de ferramentas nem a autorização. Siga as
instruções de cada guia para um cliente compatível com o protocolo de destino.

## O que vem a seguir

Continue com [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->