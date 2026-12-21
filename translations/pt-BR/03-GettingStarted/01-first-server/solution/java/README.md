# Serviço MCP de calculadora básica

> [!NOTE]
> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Ela usa Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 e Java 25 LTS.
> O `MODERN` transporte atende a solicitações POST independentes em `/mcp`.

Este serviço oferece operações básicas de calculadora por meio do Model Context Protocol (MCP) usando Spring Boot com o transporte WebFlux Streamable HTTP. Ele foi projetado como um exemplo simples para iniciantes que estão aprendendo sobre implementações de MCP.

## O que você vai aprender

Criar um servidor HTTP local e descobrir ou chamar suas ferramentas de calculadora.

Para mais informações, consulte a [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) documentação de referência.


## Usar o serviço

O serviço disponibiliza as seguintes ferramentas por meio do protocolo MCP:

- `add(a, b)`: somar dois números
- `subtract(a, b)`: subtrair o segundo número do primeiro
- `multiply(a, b)`: multiplicar dois números
- `divide(a, b)`: dividir o primeiro número pelo segundo (com verificação de divisão por zero)
- `power(base, exponent)`: calcular a potência de um número
- `squareRoot(number)`: calcular a raiz quadrada (com verificação de número negativo)
- `modulus(a, b)`: calcular o resto de uma divisão
- `absolute(number)`: calcular o valor absoluto
- `help()`: listar as operações de calculadora disponíveis

## Pré-requisitos

- Java 25 LTS (JDK), por exemplo [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). O Maven wrapper incluído baixa o Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) para `npx`, para testar o servidor
  com o MCP Inspector.

Execute os comandos abaixo neste diretório.

## Dependências

O projeto requer as seguintes dependências principais:

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

O transporte é selecionado em `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

O servidor é vinculado a `127.0.0.1`. O validador de cabeçalhos do SDK permite apenas valores de Host e Origin de loopback
. Ele não exige uma sessão nem um handshake de inicialização
: cada solicitação inclui sua versão e seus recursos.
Este exemplo local não autentica os clientes; não o exponha publicamente.

## Compilar o projeto

Compile o projeto usando o Maven wrapper:

```bash
./mvnw clean verify
```

No Windows, use `.\mvnw.cmd clean verify`. Os testes iniciam uma porta local aleatória,
usam o cliente oficial do SDK para descobrir e chamar todas as nove ferramentas e verificam
os tipos de resultado no nível do protocolo, a política de cache, a incompatibilidade de versão e a rejeição de Origin.

## Executar o servidor

### Use Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

O servidor escuta em `127.0.0.1:8080`. Mantenha-o em execução enquanto testa,
pois o Inspector se conecta a ele por HTTP. Verifique-o com
`curl http://127.0.0.1:8080/health`; a resposta inclui `"status":"UP"`.

### Usar o MCP Inspector

O MCP Inspector é uma ferramenta útil para interagir com serviços MCP. Para usá-lo com este serviço de calculadora:

1. **Instale e execute o MCP Inspector** em uma nova janela do terminal:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Acesse a interface web** clicando na URL exibida pelo aplicativo (normalmente http://localhost:6274)

3. **Configure a conexão**:
   - Defina o tipo de transporte como "Streamable HTTP"
   - Defina a URL como o endpoint MCP do servidor em execução:
     `http://127.0.0.1:8080/mcp`
   - Clique em "Connect"

4. **Use as ferramentas**:
   - Clique em "List Tools" para ver as operações de calculadora disponíveis
   - Selecione uma ferramenta e clique em "Run Tool" para executar uma operação

Esta imagem histórica do Inspector 0.10.2 ilustra uma chamada de ferramenta. Ela mostra o transporte
HTTP+SSE obsoleto, não as configurações de conexão atuais acima.

![Versão anterior do Inspector mostrando os dados de entrada da divisão e um resultado bem-sucedido de 0,50.](../../../../../../translated_images/pt-BR/tool.40e180a7b0d0fe20.webp)

### Usar o MCP Inspector no modo CLI

Com o servidor em execução, você também pode testá-lo pela linha de comando:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

O texto do resultado é `add` result text is `5.00 + 3.00 = 8.00`. Os outros campos na saída do
Inspector podem variar.

Passe `--protocol-era modern` explicitamente: caso contrário, os destinos ad hoc do Inspector
usam como padrão uma versão antiga do protocolo. O Inspector normaliza a saída da CLI; a
resposta bruta do servidor também inclui `resultType: "complete"`, coberto pelos
testes automatizados no nível do protocolo.

## Solução de problemas

Se o cliente não conseguir se conectar, verifique se o servidor está em execução na porta 8080.
Se o pacote fixado do Inspector não estiver no seu registro npm, use as
[instruções para compilar a partir do código-fonte](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
como alternativa somente de CLI.

## Verifique o que aprendeu

Por que manter o servidor Java em execução ao usar o Inspector? O Inspector se conecta ao
endpoint HTTP existente do servidor, em vez de iniciar o servidor.

## Resumo

O servidor local disponibiliza ferramentas de calculadora por meio do Streamable HTTP.

## Próximos passos

Continue com [seu primeiro cliente](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->