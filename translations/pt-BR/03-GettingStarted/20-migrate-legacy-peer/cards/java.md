# Cartão de migração para Java

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use este cartão para migrar um par MCP em Java da revisão 2025-11-25 para
2026-07-28. Ele aborda apenas a paridade dos recursos principais e não inclui exercícios sobre extensões.

## Escolha a biblioteca

- **SDK oficial.** Use o MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  A API 2026-07-28 está em `io.modelcontextprotocol.modern.server` (ponto
  de entrada `McpServer`) e `io.modelcontextprotocol.modern.client` (ponto de entrada
  `McpClient`). O legado `io.modelcontextprotocol.server` e os
  `io.modelcontextprotocol.client` pacotes permanecem inalterados e ainda usam as
  revisões anteriores. Você escolhe o protocolo ao escolher o pacote. Consulte as
  [notas de lançamento da versão 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  e o
  [guia moderno para servidores](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Selecione explicitamente o protocolo moderno. Sem a
  configuração, um servidor ou uma conexão permanece no protocolo legado:
  - Servidor: `spring.ai.mcp.server.protocol=MODERN`. Consulte
    [MCP 2026-07-28 ("Modern") Servers](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Cliente: defina `protocol: MODERN` em cada
    `spring.ai.mcp.client.streamable-http.connections.<name>` ponto de entrada. Consulte
    [MCP 2026-07-28 ("Modern") Connections](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** não é o SDK MCP oficial. A
  [lista de SDKs](https://modelcontextprotocol.io/docs/sdk) inclui
  `modelcontextprotocol/java-sdk` para Java. Um exemplo do LangChain4j não demonstra conformidade com
  2026-07-28.

## Sem estado no legado não é sem estado em julho

O servidor legado sem estado do SDK (`McpStatelessSyncServer` com
`HttpServletStatelessServerTransport`) usa a revisão 2025-11-25 e as anteriores
. Executá-lo sem sessões não o transforma em um servidor 2026-07-28.
As notas de lançamento da versão 2.2.0 colocam o novo protocolo em seu próprio pacote “para
diferenciar esse protocolo ‘moderno, sem estado’ da implementação ‘legada, sem estado’
”.

## O que muda

- Não há `initialize` handshake. O servidor moderno rejeita `initialize`
  com um erro de versão não compatível. Os clientes chamam `server/discover`, ou enviam uma
  solicitação diretamente.
- Cada solicitação inclui a versão do protocolo, os recursos do cliente e as
  informações do cliente em `_meta`. Um envelope ausente gera Invalid Params (`-32602`), e uma
  versão não compatível gera `-32022`.
- Não há `Mcp-Session-Id` cabeçalho. O estado fica em identificadores emitidos pelo servidor
  que são vinculados ao chamador.
- Os clientes HTTP enviam `Mcp-Method` e `Mcp-Name`, e o servidor os verifica
  em relação ao corpo (`-32020` em caso de incompatibilidade).
- As solicitações iniciadas pelo servidor são substituídas por solicitações de várias etapas: o
  servidor retorna um resultado com `resultType: "input_required"`Roots,
  sampling e logging são
  [obsoletos](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Consulte o
  [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Nível e extensões

Java está no nível 2 na [lista de SDKs](https://modelcontextprotocol.io/docs/sdk).
A [página sobre os níveis dos SDKs](https://modelcontextprotocol.io/community/sdk-tiers) diz que
os SDKs de nível 2 “são mantidos ativamente e estão trabalhando para oferecer suporte completo à especificação”. Um nível nunca garante suporte a extensões: a mesma página diz que
extensões do protocolo, como Tasks, “não são exigidas em nenhum nível”. O Java SDK
2.2.0 lista Tasks em “Ainda não compatível” para o
servidor
[e lista “Extensões, incluindo Tasks” para o](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
cliente
[Não afirme que o Java oferece suporte a extensões com base neste cartão.](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Não afirme que o Java oferece suporte a extensões com base neste cartão.

## Execute a verificação de paridade

A versão em Java da
[lição principal sobre operações sem estado](../../17-stateless-core/solution/java/README.md) executa
os mesmos testes independentes de linguagem das soluções em Python, TypeScript e C.# Use Temurin JDK 25.0.5.1+2, Maven 3.9.x e Python 3.13.17. A partir de
Resultados esperados:
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Maven

- **Teste de protocolo:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **e:** `Ran 5 tests` Teste de transcrição `OK`.
- **e:** `Ran 1 test` . O teste reproduz as nove etapas `OK`da transcrição compartilhada da comunicação.
  Essas verificações abrangem a descoberta, o envelope por solicitação e os erros de versão,

dicas de cache com uma ordem fixa de ferramentas e um identificador vinculado ao chamador entre
duas réplicas. Elas não abrangem solicitações de várias etapas,
, recursos ou qualquer extensão.
`subscriptions/listen`Execute o exercício com um par antigo

## O

exercício de Java com par antigo [conecta os clientes modernos e legados do SDK 2.2.0 aos mesmos pares Python congelados usados pela solução em Python e verifica a comunicação. Use o mesmo JDK e Maven, e Python 3.10 ou](../solution/java/README.md) posterior como
. A partir de
Resultados esperados
. Os testes `python`observaram o seguinte sobre o SDK 2.2.0:
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Não há fallback automático `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`O cliente moderno nunca envia
, e o cliente legado sempre envia. Escolher o pacote é

- **escolher a geração, então a solução só recorre ao fallback quando você opta por isso..** O cliente moderno não faz sondagem por conta própria
  `initialize`Chame
  primeiro.
- **Sem isso, uma.** para um par 2025-11-25 é bem-sucedida sem erro, `discover()` porque o cliente trata a ausência de
  como concluída. Só um `tools/call` rastreamento detecta isso.
  O cliente moderno não valida `resultType` em relação ao
  . A solução valida com o
- **do SDK. O cliente legado só valida quando você chama `structuredContent`** HTTP 401 e 403 chegam como
  `outputSchema`com o status, os
  `JsonSchemaValidator`cabeçalhos e o corpo, então o
  `enableCallToolSchemaCaching(true)`.
- **desafio é preservado. A `McpHttpStatusException`** solução nunca envia
  após eles. `WWW-Authenticate` A solução nunca envia
  após eles. `initialize` após eles.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->