# Cliente de calculadora MCP para Java

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Ela usa o SDK oficial do MCP para Java 2.2.0, gerenciado pelo Spring AI 2.1.0,
no Spring Boot 4.1.2.

## O que você vai aprender

- Descobrir um servidor e listar suas ferramentas.
- Chamar cada ferramenta de calculadora usando os builders tipados de solicitação do SDK.
- Enviar solicitações HTTP independentes, sem sessão nem handshake de inicialização.

## Pré-requisitos

- Java 25 LTS, como o Temurin 25.0.5.1+2.
- Maven 3.9.16 ou o wrapper do Maven incluído.
- O [servidor de calculadora do capítulo 1](../../../01-first-server/solution/java/README.md)
  em execução em `http://127.0.0.1:8080/mcp` com `spring.ai.mcp.server.protocol=MODERN`.
- Consulte a [primeira lição sobre o cliente](../../README.md).

## Compilar e testar

Neste diretório:

```powershell
.\mvnw.cmd clean verify
```

No macOS ou Linux, use `./mvnw clean verify`.

## Executar

Mantenha o servidor de calculadora em execução em outro terminal:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

O cliente exibe a descoberta, a lista de ferramentas e os resultados de adição,
subtração, multiplicação, divisão, potência, raiz quadrada e módulo,
valor absoluto e ajuda. Por exemplo, a adição retorna `5.00 + 3.00 = 8.00`.
O separador decimal segue a localidade do sistema.

## Como as solicitações funcionam

`SDKClient.java` usa os pacotes modernos do SDK oficial:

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

O SDK fornece metadados de versão e recursos por solicitação, além dos
`MCP-Protocol-Version`, `Mcp-Method` e `Mcp-Name` cabeçalhos HTTP.
O servidor retorna resultados com `resultType: "complete"` e metadados de cache
para descoberta e listagens.

## Solução de problemas

Se a conexão for recusada, inicie primeiro o servidor do capítulo 1. Se a descoberta
falhar, verifique se ele usa o Spring AI 2.1.0 e `MODERN`, e não o transporte legado baseado em sessão
Este cliente não inicia um servidor embutido.

## Verifique sua compreensão

Por que iniciar o servidor de calculadora separadamente? Este cliente se conecta ao seu
endpoint Streamable HTTP, em vez de iniciar um processo de servidor.

## Resumo

O cliente descobre um servidor HTTP em execução e chama suas ferramentas de calculadora.

## Próximos passos

Continue com a [lição sobre o cliente LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->