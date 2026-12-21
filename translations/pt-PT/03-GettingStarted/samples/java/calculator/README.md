# Serviço MCP de calculadora básica

> [!NOTE]
> Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Utilize Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 e LangChain4j 1.24.1.
> O `MODERN` transporte serve pedidos POST independentes em `/mcp`.

Este serviço disponibiliza operações básicas de calculadora através do Model Context Protocol (MCP) utilizando Spring Boot com o transporte WebFlux Streamable HTTP. Foi concebido como exemplo simples para principiantes que estejam a aprender sobre implementações MCP.

Para obter mais informações, consulte a documentação de referência do [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) .

## O que vai aprender

Criar um servidor de calculadora local, descobrir as respetivas ferramentas e distinguir um
teste de protocolo offline de um cliente apoiado por um modelo.

## Pré-requisitos

Consulte a lição [do primeiro servidor](../../../01-first-server/README.md) e
instale Java 25. O wrapper do Maven incluído transfere o Maven quando necessário.
O Inspector requer Node.js 26.14.0; o cliente de modelo opcional também precisa de uma implementação e credenciais do
Microsoft Foundry.

## Descrição geral

O serviço demonstra:
- Suporte para o transporte Streamable HTTP (`/mcp` ponto final)
- Registo automático de ferramentas através das `@Tool` anotações
- Funções básicas de calculadora:
  - Adição, subtração, multiplicação, divisão
  - Cálculo de potências e raiz quadrada
  - Módulo (resto) e valor absoluto
  - Função de ajuda com descrições das operações

## Utilizar o serviço

O serviço disponibiliza os seguintes pontos finais da API através do protocolo MCP:

- `add(a, b)`: Somar dois números
- `subtract(a, b)`: Subtrair o segundo número ao primeiro
- `multiply(a, b)`: Multiplicar dois números
- `divide(a, b)`: Dividir o primeiro número pelo segundo (com verificação de divisão por zero)
- `power(base, exponent)`: Calcular a potência de um número
- `squareRoot(number)`: Calcular a raiz quadrada (com verificação de número negativo)
- `modulus(a, b)`: Calcular o resto de uma divisão
- `absolute(number)`: Calcular o valor absoluto
- `help()`: Obter informações sobre as operações disponíveis

## Cliente de teste

Está incluído um cliente de teste simples no `com.microsoft.mcp.sample.client` pacote. A classe `SDKClient` demonstra as operações disponíveis do serviço de calculadora.

## Utilizar o cliente LangChain4j

O projeto inclui um cliente de exemplo LangChain4j em
`com.microsoft.mcp.sample.client.LangChain4jClient` que demonstra como
integrar o serviço de calculadora com um modelo Microsoft Foundry.

### Pré-requisitos

1. Crie um recurso Microsoft Foundry e implemente um modelo ativo, como
   `gpt-5.1`.
2. Defina o ponto final do modelo, a chave da API e o nome da implementação:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   No PowerShell, utilize:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Consulte o
   [calendário de descontinuação de modelos do Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   antes de selecionar uma implementação.
4. Certifique-se de que o servidor de calculadora está em execução em `localhost:8080`.

### Executar o cliente LangChain4j

Este exemplo demonstra:
- Ligar ao servidor MCP de calculadora através do transporte Streamable HTTP (`http://localhost:8080/mcp`)
- Utilizar LangChain4j para criar um chatbot que recorre a operações de calculadora
- Integrar com um modelo Microsoft Foundry implementado

O cliente envia as seguintes consultas de exemplo para demonstrar a funcionalidade:
1. Calcular a soma de dois números
2. Encontrar a raiz quadrada de um número
3. Obter informações de ajuda sobre as operações de calculadora disponíveis

Com o servidor em execução, abra um segundo terminal neste diretório do projeto e
execute o cliente. O cliente encontra-se no código-fonte de teste, pelo que precisa do
classpath de teste:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

No PowerShell, utilize:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Consulte a saída da consola para ver como o modelo utiliza as ferramentas de calculadora.
As respostas dependem do modelo implementado. O cliente regista pedidos e
respostas, por isso não partilhe registos que contenham informações confidenciais.

### Configuração do modelo Microsoft Foundry

O cliente LangChain4j utiliza o ponto final compatível com Azure OpenAI v1 exposto pelo
Microsoft Foundry:

```java
String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
ChatModel model = OpenAiOfficialChatModel.builder()
   .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
   .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
   .isMicrosoftFoundry(true)
   .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
    .timeout(Duration.ofSeconds(60))
    .build();
```

`AZURE_OPENAI_DEPLOYMENT` tem de corresponder ao nome atribuído quando o modelo foi
implementado, que pode ser diferente do nome do modelo subjacente.

## Dependências

O projeto requer as seguintes dependências principais:

```xml
<!-- Pinned BOMs manage the Spring AI and LangChain4j module versions -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<!-- For MCP Server -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>

<!-- For LangChain4j integration (version managed by the BOM) -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
</dependency>

<!-- For Microsoft Foundry's OpenAI-compatible endpoint -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
</dependency>
```

O servidor muda para o transporte Streamable HTTP em `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Compilar o projeto

Compile o projeto com o Maven:
```bash
./mvnw clean verify
```

No Windows, execute `.\mvnw.cmd clean verify`. Os testes iniciam uma porta de loopback aleatória
e utilizam MCP Java SDK 2.2.0 e LangChain4j 1.24.1 para descobrir e chamar
todas as ferramentas de calculadora.
Não são necessárias credenciais da cloud. As chamadas em direto ao Microsoft Foundry continuam a ser uma
etapa separada que requer credenciais.

O servidor liga-se a `127.0.0.1` e valida os cabeçalhos Host e Origin em relação às listas de permissões de
loopback. Cada pedido inclui a sua própria versão e capacidades.

## Executar o servidor

### Utilizar Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Utilizar o MCP Inspector

O MCP Inspector é uma ferramenta útil para interagir com serviços MCP. Para o utilizar com este serviço de calculadora:

1. **Instale e execute o MCP Inspector** numa nova janela de terminal:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Aceda à interface Web** clicando no URL apresentado pela aplicação (normalmente http://localhost:6274)

3. **Configure a ligação**:
   - Defina o tipo de transporte como "Streamable HTTP"
   - Defina o URL como o ponto final MCP do servidor em execução: `http://127.0.0.1:8080/mcp`
   - Clique em "Connect"

4. **Utilize as ferramentas**:
   - Clique em "List Tools" para ver as operações de calculadora disponíveis
   - Selecione uma ferramenta e clique em "Run Tool" para executar uma operação

A captura de ecrã seguinte do Inspector v0.10.2, já desatualizado, ilustra apenas um `divide`
resultado. O transporte SSE e o `/sse` URL não correspondem à configuração atual acima.

![Versão antiga do Inspector a mostrar a divisão de 1 por 2, com um resultado bem-sucedido de 0,50.](../../../../../../translated_images/pt-PT/tool.c75a0b2380efcf1a.webp)

Para uma verificação determinística da versão atual do protocolo através da CLI, indique explicitamente a era do protocolo:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

A ferramenta devolve `5.00 + 3.00 = 8.00`. Os destinos do Inspector especificados ad hoc, caso contrário,
utilizam por predefinição a era do protocolo mais antiga.

### Utilizar o Docker

O projeto inclui um Dockerfile para implementação em contentor:

1. **Crie a imagem Docker**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Execute o contentor Docker**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Isto irá:
- Criar uma imagem Docker de várias etapas com Maven 3.9.16 e Eclipse Temurin 25
- Criar uma imagem de contentor otimizada
- Expor o serviço na porta 8080
- Iniciar o serviço MCP de calculadora dentro do contentor

Pode aceder ao serviço em `http://localhost:8080` assim que o contentor estiver em execução.
`SERVER_ADDRESS` permite o reencaminhamento de portas do contentor; a porta publicada no anfitrião
permanece limitada ao loopback. Reveja as listas de permissões e a autorização antes de qualquer
implementação não local. A execução do contentor é independente dos testes Maven.

## Resolução de problemas

### Problemas comuns de ligação ao modelo

1. **Erros de autenticação**: Confirme que `AZURE_OPENAI_API_KEY` pertence ao recurso
   identificado por `AZURE_OPENAI_ENDPOINT`.
2. **Implementação não encontrada**: Confirme que `AZURE_OPENAI_DEPLOYMENT` corresponde exatamente a
   o nome da implementação no Microsoft Foundry.
3. **Limitação de taxa**: Verifique a quota da implementação e tente novamente após o intervalo
   indicado pelo serviço.
4. **Ligação recusada pelo servidor de calculadora**: Confirme que o servidor está em execução na porta
   8080. O cliente LangChain4j utiliza `localhost`, enquanto o servidor escuta em
   loopback IPv4 (`127.0.0.1`). Se `localhost` for resolvido para IPv6 na sua
   máquina, configure o Java para preferir IPv4 antes de iniciar o cliente Maven:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   Numa shell POSIX, utilize
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` em alternativa.

Para obter mais ajuda, consulte a
[documentação do LangChain4j](https://github.com/langchain4j/langchain4j) e a
[documentação do Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## Verifique se compreendeu

Um teste local bem-sucedido exige uma implementação de modelo ativa? Não. Os testes Maven
utilizam recursos locais; as chamadas a modelos ativos exigem credenciais e uma implementação separadas.

## Resumo

A calculadora disponibiliza ferramentas aritméticas através de HTTP Streamable local. Os
testes offline exercitam o serviço MCP separadamente do cliente de modelo opcional.

## O que se segue

Continue com [o seu primeiro cliente](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->