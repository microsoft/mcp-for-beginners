# Serviço MCP de calculadora básica

> [!NOTE]
> Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Use Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 e LangChain4j 1.24.1.
> O `MODERN` transporte atende a solicitações POST independentes em `/mcp`.

Este serviço oferece operações básicas de calculadora por meio do Model Context Protocol (MCP) usando Spring Boot com o transporte HTTP Streamable do WebFlux. Ele foi projetado como um exemplo simples para iniciantes que estão aprendendo sobre implementações MCP.

Para mais informações, consulte a [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) documentação de referência.

## O que você vai aprender

Criar um servidor de calculadora local, descobrir suas ferramentas e diferenciar um
teste offline do protocolo de um cliente conectado a um modelo.

## Pré-requisitos

Consulte a [lição do primeiro servidor](../../../01-first-server/README.md) e
instale o Java 25. O wrapper do Maven incluído baixa o Maven quando necessário.
O Inspector requer Node.js 26.14.0; o cliente de modelo opcional também precisa de uma implantação do
Microsoft Foundry e de credenciais.

## Visão geral

O serviço demonstra:
- Suporte ao transporte Streamable HTTP (`/mcp` endpoint)
- Registro automático de ferramentas usando as `@Tool` anotações do Spring AI
- Funções básicas de calculadora:
  - Adição, subtração, multiplicação e divisão
  - Cálculo de potência e raiz quadrada
  - Módulo (resto) e valor absoluto
  - Função de ajuda com descrições das operações

## Usar o serviço

O serviço expõe os seguintes endpoints de API por meio do protocolo MCP:

- `add(a, b)`: Somar dois números
- `subtract(a, b)`: Subtrair o segundo número do primeiro
- `multiply(a, b)`: Multiplicar dois números
- `divide(a, b)`: Dividir o primeiro número pelo segundo (com verificação de divisão por zero)
- `power(base, exponent)`: Calcular a potência de um número
- `squareRoot(number)`: Calcular a raiz quadrada (com verificação de número negativo)
- `modulus(a, b)`: Calcular o resto de uma divisão
- `absolute(number)`: Calcular o valor absoluto
- `help()`: Obter informações sobre as operações disponíveis

## Cliente de teste

Um cliente de teste simples está incluído no `com.microsoft.mcp.sample.client` pacote. A `SDKClient` classe demonstra as operações disponíveis do serviço de calculadora.

## Usar o cliente LangChain4j

O projeto inclui um cliente de exemplo LangChain4j em
`com.microsoft.mcp.sample.client.LangChain4jClient` que demonstra como
integrar o serviço de calculadora a um modelo do Microsoft Foundry.

### Pré-requisitos

1. Crie um recurso do Microsoft Foundry e implante um modelo ativo, como
   `gpt-5.1`.
2. Defina o endpoint do modelo, a chave de API e o nome da implantação:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   No PowerShell, use:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Verifique o
   [cronograma de descontinuação de modelos do Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   antes de selecionar uma implantação.
4. Verifique se o servidor da calculadora está em execução em `localhost:8080`.

### Executar o cliente LangChain4j

Este exemplo demonstra:
- Conexão ao servidor MCP da calculadora pelo transporte Streamable HTTP (`http://localhost:8080/mcp`)
- Uso do LangChain4j para criar um chatbot que utiliza operações da calculadora
- Integração com um modelo implantado do Microsoft Foundry

O cliente envia as seguintes consultas de exemplo para demonstrar a funcionalidade:
1. Calcular a soma de dois números
2. Encontrar a raiz quadrada de um número
3. Obter informações de ajuda sobre as operações disponíveis da calculadora

Com o servidor em execução, abra um segundo terminal neste diretório do projeto e
execute o cliente. O cliente está nos fontes de teste, portanto precisa do
classpath de teste:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

No PowerShell, use:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Verifique a saída do console para ver como o modelo usa as ferramentas da calculadora.
As respostas dependem do modelo implantado. O cliente registra solicitações e
respostas, portanto não compartilhe registros que contenham informações confidenciais.

### Configuração do modelo do Microsoft Foundry

O cliente LangChain4j usa o endpoint compatível com Azure OpenAI v1 exposto pelo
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

`AZURE_OPENAI_DEPLOYMENT` deve corresponder ao nome atribuído quando o modelo foi
implantado, que pode ser diferente do nome do modelo subjacente.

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

Compile o projeto usando Maven:
```bash
./mvnw clean verify
```

No Windows, execute `.\mvnw.cmd clean verify`. Os testes iniciam uma porta aleatória de loopback
e usam MCP Java SDK 2.2.0 e LangChain4j 1.24.1 para descobrir e chamar
todas as ferramentas da calculadora.
Não são necessárias credenciais de nuvem. As chamadas reais ao Microsoft Foundry continuam sendo uma
etapa separada, que depende de credenciais.

O servidor se vincula a `127.0.0.1` e valida os cabeçalhos Host e Origin em relação às listas de permissões de loopback. Cada solicitação carrega sua própria versão e seus recursos.
Cada solicitação carrega sua própria versão e seus recursos.

## Executar o servidor

### Usar Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Usar o MCP Inspector

O MCP Inspector é uma ferramenta útil para interagir com serviços MCP. Para usá-lo com este serviço de calculadora:

1. **Instale e execute o MCP Inspector** em uma nova janela de terminal:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Acesse a interface web** clicando na URL exibida pelo aplicativo (geralmente http://localhost:6274)

3. **Configure a conexão**:
   - Defina o tipo de transporte como "Streamable HTTP"
   - Defina a URL como o endpoint MCP do servidor em execução: `http://127.0.0.1:8080/mcp`
   - Clique em "Connect"

4. **Use as ferramentas**:
   - Clique em "List Tools" para ver as operações de calculadora disponíveis
   - Selecione uma ferramenta e clique em "Run Tool" para executar uma operação

A captura de tela histórica a seguir do Inspector v0.10.2 ilustra apenas um `divide`
resultado. O transporte SSE e a `/sse` URL não correspondem à configuração atual acima.

![Versão antiga do Inspector mostrando a divisão de 1 por 2 com resultado bem-sucedido de 0,50.](../../../../../../translated_images/pt-BR/tool.c75a0b2380efcf1a.webp)

Para uma verificação determinística da CLI com o protocolo atual, informe explicitamente a versão do protocolo:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

A ferramenta retorna `5.00 + 3.00 = 8.00`. Os destinos do Inspector definidos de forma avulsa, caso contrário,
usam por padrão a versão de protocolo mais antiga.

### Usar o Docker

O projeto inclui um Dockerfile para implantação em contêiner:

1. **Compile a imagem do Docker**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Execute o contêiner do Docker**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Isso vai:
- Criar uma imagem Docker de vários estágios com Maven 3.9.16 e Eclipse Temurin 25
- Criar uma imagem de contêiner otimizada
- Expor o serviço na porta 8080
- Iniciar o serviço MCP de calculadora dentro do contêiner

Você pode acessar o serviço em `http://localhost:8080` assim que o contêiner estiver em execução.
`SERVER_ADDRESS` permite o encaminhamento de portas do contêiner; a porta publicada no host
permanece restrita ao loopback. Revise as listas de permissões e a autorização antes de qualquer
implantação fora da máquina local. A execução em contêiner é independente dos testes do Maven.

## Solução de problemas

### Problemas comuns de conexão com o modelo

1. **Erros de autenticação**: Confirme que `AZURE_OPENAI_API_KEY` pertence ao recurso
   identificado por `AZURE_OPENAI_ENDPOINT`.
2. **Implantação não encontrada**: Confirme que `AZURE_OPENAI_DEPLOYMENT` corresponde exatamente a
   o nome da implantação no Microsoft Foundry.
3. **Limitação de taxa**: Revise a cota da implantação e tente novamente após o intervalo
   informado pelo serviço.
4. **Conexão recusada pela calculadora**: Confirme se o servidor está em execução na porta
   8080. O cliente LangChain4j usa `localhost`, enquanto o servidor escuta em
   loopback IPv4 (`127.0.0.1`). Se `localhost` for resolvido para IPv6 na sua
   máquina, configure o Java para priorizar IPv4 antes de iniciar o cliente Maven:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   Em um shell POSIX, use
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` em vez disso.

Para obter mais ajuda, consulte a
[documentação do LangChain4j](https://github.com/langchain4j/langchain4j) e a
[documentação do Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## Verifique o que você aprendeu

Um teste local aprovado exige uma implantação de modelo ativa? Não. Os testes do Maven
usam recursos locais; chamadas a modelos ativos exigem credenciais e uma implantação separadas.

## Resumo

A calculadora expõe ferramentas aritméticas por HTTP Streamable local. Os testes
offline exercitam o serviço MCP separadamente do cliente de modelo opcional.

## Próximos passos

Continue com [seu primeiro cliente](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->