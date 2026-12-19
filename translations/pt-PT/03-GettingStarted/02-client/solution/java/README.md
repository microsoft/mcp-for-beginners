# Cliente de calculadora MCP em Java

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utiliza o SDK oficial do MCP para Java 2.2.0, gerido através do Spring AI 2.1.0,
com Spring Boot 4.1.2.

## O que vai aprender

- Descobrir um servidor e listar as respetivas ferramentas.
- Chamar cada ferramenta de calculadora com os construtores de pedidos tipados do SDK.
- Enviar pedidos HTTP independentes, sem sessão nem handshake de arranque.

## Pré-requisitos

- Java 25 LTS, como o Temurin 25.0.5.1+2.
- Maven 3.9.16 ou o Maven wrapper incluído.
- O [servidor de calculadora do capítulo 1](../../../01-first-server/solution/java/README.md)
  em execução em `http://127.0.0.1:8080/mcp` com `spring.ai.mcp.server.protocol=MODERN`.
- Consulte a [primeira lição sobre clientes](../../README.md).

## Compilar e testar

A partir deste diretório:

```powershell
.\mvnw.cmd clean verify
```

No macOS ou Linux, utilize `./mvnw clean verify`.

## Executar

Mantenha o servidor de calculadora em execução noutro terminal:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

O cliente apresenta a descoberta, a lista de ferramentas e os resultados da adição,
subtração, multiplicação, divisão, potência, raiz quadrada e módulo,
valor absoluto e ajuda. Por exemplo, a adição devolve `5.00 + 3.00 = 8.00`.
O separador decimal depende da sua região.

## Como funcionam os pedidos

`SDKClient.java` utiliza os pacotes modernos do SDK oficial:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Crie um cliente síncrono e descubra o servidor:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Chame uma ferramenta:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

O SDK fornece metadados de versão e de capacidades por pedido, bem como os
`MCP-Protocol-Version`, `Mcp-Method` e `Mcp-Name` cabeçalhos HTTP.
O servidor devolve resultados com `resultType: "complete"` e metadados de cache
para a descoberta e as listas.

## Resolução de problemas

Se a ligação for recusada, inicie primeiro o servidor do capítulo 1. Se a descoberta
falhar, certifique-se de que utiliza Spring AI 2.1.0 e `MODERN`, e não o transporte legado baseado em sessões
de transporte. Este cliente não inicia um servidor incorporado.

## Verifique a sua compreensão

Porque é que o servidor de calculadora deve ser iniciado separadamente? Este cliente liga-se ao seu
ponto final HTTP Streamable, em vez de iniciar um processo de servidor.

## Resumo

O cliente descobre um servidor HTTP em execução e chama as respetivas ferramentas de calculadora.

## O que se segue

Continue com a [lição sobre clientes LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->