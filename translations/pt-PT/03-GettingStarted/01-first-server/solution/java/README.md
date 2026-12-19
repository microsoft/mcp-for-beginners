# Serviço MCP de calculadora básica

> [!NOTE]
> Esta lição tem como alvo a especificação [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Utiliza Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 e Java 25 LTS.
> O `MODERN` serve pedidos POST independentes em `/mcp`.

Este serviço disponibiliza operações básicas de calculadora através do protocolo Model Context Protocol (MCP) com Spring Boot e o transporte WebFlux Streamable HTTP. Foi concebido como um exemplo simples para principiantes que estão a aprender sobre implementações MCP.

## O que vai aprender

Criar um servidor HTTP local e descobrir ou chamar as respetivas ferramentas de calculadora.

Para mais informações, consulte a [referência do MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) .


## Utilizar o serviço

O serviço disponibiliza as seguintes ferramentas através do protocolo MCP:

- `add(a, b)`: Somar dois números
- `subtract(a, b)`: Subtrair o segundo número ao primeiro
- `multiply(a, b)`: Multiplicar dois números
- `divide(a, b)`: Dividir o primeiro número pelo segundo (com verificação de divisão por zero)
- `power(base, exponent)`: Calcular a potência de um número
- `squareRoot(number)`: Calcular a raiz quadrada (com verificação de número negativo)
- `modulus(a, b)`: Calcular o resto da divisão
- `absolute(number)`: Calcular o valor absoluto
- `help()`: Listar as operações de calculadora disponíveis

## Pré-requisitos

- Java 25 LTS (JDK), por exemplo, [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). O wrapper Maven incluído transfere o Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) para `npx`, para testar o servidor
  com o MCP Inspector.

Execute os comandos abaixo a partir deste diretório.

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

O servidor fica à escuta em `127.0.0.1`. O validador de cabeçalhos do SDK só permite valores de loopback para
Host e Origin. Não requer uma sessão nem um handshake de inicialização: cada
pedido inclui a sua versão e capacidades.
Este exemplo local não autentica os clientes; não o exponha publicamente.

## Compilar o projeto

Compile o projeto utilizando o wrapper Maven:

```bash
./mvnw clean verify
```

No Windows, utilize `.\mvnw.cmd clean verify`. Os testes iniciam numa porta local aleatória,
utilizam o cliente oficial do SDK para descobrir e chamar as nove ferramentas e verificam
os tipos de resultado ao nível do protocolo, a política de cache, a incompatibilidade de versões e a rejeição de Origin.

## Executar o servidor

### Utilize Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

O servidor fica à escuta em `127.0.0.1:8080`. Mantenha-o em execução enquanto o testa,
porque o Inspector estabelece ligação através de HTTP. Verifique-o com
`curl http://127.0.0.1:8080/health`; a resposta inclui `"status":"UP"`.

### Utilizar o MCP Inspector

O MCP Inspector é uma ferramenta útil para interagir com serviços MCP. Para o utilizar com este serviço de calculadora:

1. **Instale e execute o MCP Inspector** numa nova janela do terminal:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Aceda à interface Web** clicando no URL apresentado pela aplicação (normalmente http://localhost:6274)

3. **Configure a ligação**:
   - Defina o tipo de transporte como «Streamable HTTP»
   - Defina o URL para o endpoint MCP do servidor em execução:
     `http://127.0.0.1:8080/mcp`
   - Clique em «Connect»

4. **Utilize as ferramentas**:
   - Clique em «List Tools» para ver as operações de calculadora disponíveis
   - Selecione uma ferramenta e clique em «Run Tool» para executar uma operação

Esta imagem histórica do Inspector 0.10.2 ilustra uma chamada de ferramenta. Mostra o transporte
HTTP+SSE obsoleto, não as definições de ligação atuais acima.

![Versão anterior do Inspector a mostrar os valores de entrada da divisão e um resultado bem-sucedido de 0,50.](../../../../../../translated_images/pt-PT/tool.40e180a7b0d0fe20.webp)

### Utilizar o MCP Inspector no modo CLI

Com o servidor em execução, também pode testá-lo a partir da linha de comandos:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

O `add` texto do resultado é `5.00 + 3.00 = 8.00`. Os outros campos da saída do
Inspector podem variar.

Indique `--protocol-era modern` explicitamente: caso contrário, os destinos ad hoc do Inspector
utilizam por predefinição a era do protocolo anterior. O Inspector normaliza a saída da CLI; a
resposta bruta do servidor também inclui `resultType: "complete"`, abrangido pelos
testes automatizados do protocolo.

## Resolução de problemas

Se o cliente não conseguir estabelecer ligação, verifique se o servidor está em execução na porta 8080.
Se o pacote fixado do Inspector não estiver disponível no seu registo npm, utilize as
[instruções para compilar a partir do código-fonte](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
como alternativa apenas para CLI.

## Verifique o que aprendeu

Porque é que deve manter o servidor Java em execução quando utiliza o Inspector? O Inspector estabelece ligação ao
endpoint HTTP existente do servidor, em vez de iniciar o servidor.

## Resumo

O servidor local disponibiliza ferramentas de calculadora através de Streamable HTTP.

## O que se segue

Continue com o [seu primeiro cliente](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->