# Cartão de migração Java

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use este cartão para migrar um peer MCP Java da revisão 2025-11-25 para
2026-07-28. Abrange apenas a paridade das funcionalidades principais e não inclui exercícios sobre extensões.

## Escolher a biblioteca

- **SDK oficial.** Use o MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  A API de 2026-07-28 encontra-se em `io.modelcontextprotocol.modern.server` (ponto de
  entrada `McpServer`) e `io.modelcontextprotocol.modern.client` (ponto de entrada
  `McpClient`). O legado `io.modelcontextprotocol.server` e
  `io.modelcontextprotocol.client` os pacotes
  continuam a falar as revisões mais antigas. Escolhe-se o protocolo escolhendo o pacote. Consulte as
  [notas de lançamento da versão 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  e o
  [guia do servidor moderno](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Selecione explicitamente o protocolo moderno. Sem a
  definição, um servidor ou uma ligação mantém-se no protocolo legado:
  - Servidor: `spring.ai.mcp.server.protocol=MODERN`. Consulte
    [MCP 2026-07-28 («Moderno») Servidores](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Cliente: defina `protocol: MODERN` em cada
    `spring.ai.mcp.client.streamable-http.connections.<name>` ponto de entrada. Consulte
    [MCP 2026-07-28 («Moderno») Ligações](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** não é o SDK MCP oficial. A
  [lista de SDKs](https://modelcontextprotocol.io/docs/sdk) indica SDKs
  `modelcontextprotocol/java-sdk` para Java. Um exemplo de LangChain4j não demonstra a
  conformidade com 2026-07-28.

## O modo sem estado legado não é o modo sem estado de julho

O servidor sem estado legado do SDK (`McpStatelessSyncServer` com
`HttpServletStatelessServerTransport`) é compatível com 2025-11-25 e revisões anteriores
. Executá-lo sem sessões não o torna num servidor 2026-07-28.
As notas de lançamento da versão 2.2.0 colocam o novo protocolo num pacote próprio «para
distinguir este protocolo “moderno, sem estado” da implementação
“legada, sem estado”».

## O que muda

- Não existe `initialize` negociação inicial. O servidor moderno rejeita `initialize`
  com um erro de versão não suportada. Os clientes chamam `server/discover`, ou enviam um
  pedido diretamente.
- Cada pedido inclui a versão do protocolo, as capacidades do cliente e as
  informações do cliente em `_meta`. A ausência do envelope gera Invalid Params (`-32602`), e uma versão
  não suportada gera `-32022`.
- Não existe `Mcp-Session-Id` cabeçalho. O estado reside em identificadores emitidos pelo servidor
  que estão associados ao chamador.
- Os clientes HTTP enviam `Mcp-Method` e `Mcp-Name`, e o servidor verifica-os
  em relação ao corpo (`-32020` se houver uma incompatibilidade).
- Os pedidos iniciados pelo servidor são substituídos por pedidos com várias rondas: o
  servidor devolve um resultado com `resultType: "input_required"`. As raízes, a
  amostragem e o registo são
  [obsoletos](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Consulte o
  [registo de alterações](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Níveis e extensões

Java é de Nível 2 na [lista de SDKs](https://modelcontextprotocol.io/docs/sdk).
A [página dos níveis dos SDKs](https://modelcontextprotocol.io/community/sdk-tiers) indica que
os SDKs de Nível 2 «são mantidos ativamente e estão a trabalhar para oferecer suporte integral à especificação». Um nível nunca garante suporte a extensões: a mesma página indica que
as extensões do protocolo, como Tasks, «não são obrigatórias para nenhum nível». O SDK Java
2.2.0 inclui Tasks na secção «Ainda não suportado» para o
servidor
[e inclui «Extensões, incluindo Tasks» para o](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
cliente
[Não afirme que o Java suporta extensões com base neste cartão.](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Não afirme que o Java suporta extensões com base neste cartão.

## Executar a verificação de paridade

A conversão para Java da
[lição principal sem estado](../../17-stateless-core/solution/java/README.md) executa
os mesmos testes independentes da linguagem que as soluções em Python, TypeScript e C# .
Use Temurin JDK 25.0.5.1+2, Maven 3.9.x e Python 3.13.17. A partir de
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Resultado esperado:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Teste do protocolo:** `Ran 5 tests` e `OK`.
- **teste da transcrição:** `Ran 1 test` e `OK`. O teste reproduz os nove passos
  da transcrição partilhada na rede.

Estas verificações abrangem a descoberta, o envelope por pedido e os erros de versão,
as indicações de cache com uma ordem fixa das ferramentas e um identificador associado ao chamador entre
duas réplicas. Não abrangem pedidos com várias rondas,
`subscriptions/listen`recursos nem quaisquer extensões.

## Executar o exercício com peer antigo

O [exercício Java com peer antigo](../solution/java/README.md) liga os clientes modernos e legados do SDK 2.2.0
aos mesmos peers Python congelados que a solução Python e verifica a comunicação na rede. Use o mesmo JDK e Maven, e Python 3.10 ou
posterior, como
posterior, como `python`. A partir de
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Resultado esperado `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Os testes
observaram o seguinte sobre o SDK 2.2.0:

- **Não existe fallback automático.** O cliente moderno nunca envia
  `initialize`, e o cliente legado envia-o sempre. Escolher o pacote é
  escolher a era, pelo que a solução só recorre ao fallback se optar por isso.
- **O cliente moderno não faz a sondagem por si só.** Chame `discover()` primeiro.
  Sem isso, um `tools/call` pedido a um peer 2025-11-25 é bem-sucedido sem qualquer erro,
  porque o cliente considera que a ausência de `resultType` significa que está completo. Só uma
  verificação de rastreio deteta esse caso.
- **O cliente moderno não valida `structuredContent`** em relação à
  `outputSchema`. A solução valida com o
  `JsonSchemaValidator`. O cliente legado só valida quando chama
  `enableCallToolSchemaCaching(true)`.
- **As respostas HTTP 401 e 403 chegam como `McpHttpStatusException`** com o estado,
  os cabeçalhos e o corpo, pelo que o `WWW-Authenticate` desafio é preservado. A
  solução nunca envia `initialize` depois dessas respostas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->