# Primeiros passos com MCP

Esta lição tem como alvo a [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Iniciante. **Estimativa de planejamento:** 45–90 minutos, sem contar a configuração.
**Pré-requisito:** [Conceitos básicos](../../01-CoreConcepts/README.md) e noções básicas de
programação na linguagem escolhida.

**Jornada:** [Anterior: Conceitos básicos](../../01-CoreConcepts/README.md) |
[Próxima: Criar um cliente](../02-client/README.md).

Boas-vindas aos seus primeiros passos com o Model Context Protocol (MCP)! Seja você iniciante em MCP ou queira aprofundar seus conhecimentos, este guia mostrará o processo essencial de configuração e desenvolvimento. Você descobrirá como o MCP permite a integração perfeita entre modelos de IA e aplicativos e aprenderá a preparar rapidamente seu ambiente para criar e testar soluções com MCP.

> Em resumo: se você cria aplicativos de IA, sabe que pode adicionar ferramentas e outros recursos ao seu LLM (modelo de linguagem grande), para torná-lo mais bem informado. No entanto, se você colocar essas ferramentas e recursos em um servidor, o aplicativo e os recursos do servidor poderão ser usados por qualquer cliente/sem um LLM.

## Visão geral

Esta lição orienta você na criação e no teste de um servidor MCP básico. A
próxima lição apresenta um cliente que se conecta a ele.

O Model Context Protocol (MCP) é um protocolo aberto que padroniza como os aplicativos fornecem contexto aos LLMs. Pense no MCP como uma porta USB-C para aplicativos de IA: ele oferece uma forma padronizada de conectar modelos de IA a diferentes fontes de dados e ferramentas.

## Objetivos de aprendizagem

Ao final desta lição, você será capaz de:

- Configurar ambientes de desenvolvimento para MCP em C#, Java, Python, TypeScript e Rust
- Criar um servidor MCP local com ferramentas e recursos específicos da linguagem
- Testar o servidor e solucionar problemas comuns de configuração

## Configurando seu ambiente MCP

Antes de começar a trabalhar com MCP, é importante preparar seu ambiente de desenvolvimento e entender o fluxo de trabalho básico. Esta seção orientará você pelas etapas iniciais de configuração para garantir um começo tranquilo com MCP.

### Pré-requisitos

Antes de começar o desenvolvimento com MCP, certifique-se de ter:

- **Ambiente de desenvolvimento**: Para a linguagem escolhida (C#, Java, Python, TypeScript ou Rust)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm ou qualquer editor de código moderno
- **Gerenciadores de pacotes**: NuGet, Maven/Gradle, pip, npm/yarn ou Cargo
- **Chaves de API**: Não são necessárias para o servidor local. Exemplos que chamam um serviço de IA
  podem exigir uma chave; nunca a envie para o controle de versão.

## Estrutura básica de um servidor MCP

Um servidor MCP normalmente inclui:

- **Configuração do servidor**: Configuração da porta, autenticação e outros ajustes
- **Recursos**: Dados e contexto disponibilizados aos LLMs
- **Ferramentas**: Funcionalidades que os modelos podem invocar
- **Prompts**: Modelos para gerar ou estruturar texto

No exercício, você criará um servidor, registrará uma ferramenta e o iniciará para
lidar com solicitações. O exemplo em TypeScript também registra um recurso de saudação
e um prompt de revisão de código.

### Como é uma solicitação e resposta

O SDK cria o envelope JSON-RPC para você, mas é útil reconhecê-lo
ao ler logs ou rastreamentos do Inspector. Veja uma `tools/call` solicitação para a
`add` ferramenta que você criará, seguida do resultado. O formato corresponde à
transcrição compartilhada de protocolo da [aula](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "add",
    "arguments": { "a": 5, "b": 3 },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": { "name": "my-client", "version": "1.0.0" }
    }
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "result": {
    "resultType": "complete",
    "content": [{ "type": "text", "text": "8" }],
    "_meta": {
      "io.modelcontextprotocol/serverInfo": { "name": "Demo", "version": "1.0.0" }
    }
  }
}
```

| Campo | O que significa |
| --- | --- |
| `jsonrpc`, `id` | enquadramento JSON-RPC 2.0. A resposta repete o `id` da solicitação para que o cliente possa associá-los. Uma nova tentativa usa um `id`. |
| `method`, `params.name`, `params.arguments` | O que fazer: chamar a ferramenta `add` com estes argumentos. |
| `_meta` › `protocolVersion` | Obrigatório em todas as solicitações. O servidor responde `-32022` se não for compatível com a versão. |
| `_meta` › `clientCapabilities` | Obrigatório em todas as solicitações, mesmo quando estiver vazio. Os servidores NÃO DEVEM inferir capacidades com base em solicitações anteriores. |
| `_meta` › `clientInfo` | Opcional. Os clientes DEVEM enviá-lo. É autodeclarado e não verificado, portanto os servidores NÃO DEVEM usá-lo para decisões de segurança. As credenciais são transmitidas no transporte, como no cabeçalho HTTP `Authorization` , nunca aqui. |
| `result.resultType` | Obrigatório nos resultados de 2026-07-28. `complete` significa que esta é a resposta final. |
| `result.content` | A saída da ferramenta. Uma chamada de ferramenta com falha ainda é um resultado, com `isError: true`. |
| `result._meta` › `serverInfo` | Opcional. Os servidores DEVEM enviá-lo; é autodeclarado, assim como `clientInfo`. |

Não há `initialize` handshake antes desta solicitação nem ID de sessão: cada
solicitação contém sua própria versão e capacidades. Por HTTP, os mesmos valores
também são espelhados nos cabeçalhos `Mcp-Method`, `Mcp-Name`e `MCP-Protocol-Version`
, que você conhecerá em [Transmissão HTTP](../06-http-streaming/README.md).
Para ver a lista completa de campos por solicitação, consulte
[Campos gerais: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Testes e depuração

Antes de começar a testar seu servidor MCP, é importante entender as ferramentas disponíveis e as práticas recomendadas para depuração. Testes eficazes garantem que seu servidor se comporte como esperado e ajudam a identificar e resolver problemas rapidamente. A seção a seguir apresenta abordagens recomendadas para validar sua implementação MCP.

O MCP oferece ferramentas para ajudar você a testar e depurar seus servidores:

- **Ferramenta Inspector**, esta interface gráfica permite conectar-se ao servidor e testar suas ferramentas, prompts e recursos.
- **curl**, você também pode se conectar ao servidor usando uma ferramenta de linha de comando como curl ou outros clientes capazes de criar e executar comandos HTTP.

### Usando o MCP Inspector

O [MCP Inspector](https://github.com/modelcontextprotocol/inspector) é uma ferramenta visual de teste que ajuda você a:

1. **Descobrir os recursos do servidor**: Detectar automaticamente os recursos, as ferramentas e os prompts disponíveis
2. **Testar a execução de ferramentas**: Experimentar parâmetros diferentes e ver as respostas em tempo real
3. **Ver os metadados do servidor**: Examinar informações, esquemas e configurações do servidor

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Execute isto a partir da solução [em TypeScript](./solution/typescript/README.md).
Selecione a era moderna do protocolo no Inspector, conecte-se ao servidor e
liste as ferramentas. Se a versão 2.18.0 não estiver disponível no seu registro npm, consulte
a [lição sobre o Inspector](../13-mcp-inspector/README.md#installation) para conhecer a alternativa com a versão
oficial.

Esta captura de tela mais antiga do Inspector 0.8.0 mostra um servidor stdio conectado:
o indicador verde **Conectado** está visível. O layout e as guias não são uma
referência para o Inspector 2.18.0.

![Inspector 0.8.0 mostrando um servidor stdio conectado e um indicador verde Conectado.](../../../../translated_images/pt-BR/connected.73d1e042c24075d3.webp)

## Problemas comuns de configuração e soluções

| Problema | Possível solução |
|-------|-------------------|
| Conexão recusada | Verifique se o servidor está em execução e se a porta está correta |
| Erros na execução de ferramentas | Revise a validação de parâmetros e o tratamento de erros |
| Falhas de autenticação | Verifique as chaves de API e as permissões |
| Erros de validação de esquema | Certifique-se de que os parâmetros correspondam ao esquema definido |
| O servidor não inicia | Verifique se há conflitos de porta ou dependências ausentes |
| Erros de CORS | Configure os cabeçalhos CORS apropriados para solicitações entre origens |
| Problemas de autenticação | Verifique a validade do token e as permissões |

## Desenvolvimento local

No desenvolvimento local, um cliente pode iniciar um servidor como subprocesso e
trocar mensagens pela entrada e saída padrão (stdio). A
[solução em TypeScript](./solution/typescript/README.md) explica como criá-lo
e executá-lo. Ele aguarda mensagens MCP em stdin e não abre uma porta HTTP;
não tente se conectar a ele usando uma URL no navegador.

## Criando seu primeiro servidor MCP

Já abordamos os [conceitos básicos](../../01-CoreConcepts/README.md) em uma lição anterior; agora é hora de colocar esse conhecimento em prática.

### O que um servidor pode fazer

Antes de começar a escrever código, vamos relembrar o que um servidor pode fazer:

Um servidor MCP pode, por exemplo:

- Acessar arquivos e bancos de dados locais
- Conectar-se a APIs remotas
- Realizar cálculos
- Integrar-se a outras ferramentas e serviços
- Oferecer uma interface de usuário para interação

Ótimo, agora que sabemos o que podemos fazer com ele, vamos começar a programar.

## Exercício: Criando um servidor

Escolha uma linguagem e siga a seção correspondente em cada etapa. Para criar um servidor:

- Instale o SDK do MCP.
- Crie um projeto e configure sua estrutura.
- Escreva o código do servidor.
- Teste o servidor.

### -1- Criar projeto

#### TypeScript

Use a solução [em TypeScript](solution/typescript/README.md)incluída no repositório ou crie um novo projeto de módulo ES:

```sh
mkdir mcp-server
cd mcp-server
npm init -y
npm pkg set type=module
npm pkg set "scripts.build=tsc" "scripts.start=node build/index.js"
```

#### Python

```sh
# Create project dir
mkdir calculator-server
cd calculator-server
# Open the folder in Visual Studio Code - Skip this if you are using a different IDE
code .
```

#### .NET

```sh
dotnet new console -n McpCalculatorServer --framework net10.0
cd McpCalculatorServer
```

#### Java

Para Java, crie um projeto Spring Boot:

```bash
curl https://start.spring.io/starter.zip \
  -d dependencies=web \
  -d javaVersion=25 \
  -d type=maven-project \
  -d groupId=com.example \
  -d artifactId=calculator-server \
  -d name=McpServer \
  -d packageName=com.microsoft.mcp.sample.server \
  -o calculator-server.zip
```

Extraia o arquivo zip:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Adicione a configuração completa a seguir ao seu arquivo *pom.xml* :

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    
    <!-- Spring Boot parent for dependency management -->
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>4.1.2</version>
        <relativePath />
    </parent>

    <!-- Project coordinates -->
    <groupId>com.example</groupId>
    <artifactId>calculator-server</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>Calculator Server</name>
    <description>Basic calculator MCP service for beginners</description>

    <!-- Properties -->
    <properties>
        <java.version>25</java.version>
        <maven.compiler.source>25</maven.compiler.source>
        <maven.compiler.target>25</maven.compiler.target>
    </properties>

    <!-- Spring AI BOM for version management -->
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

    <!-- Dependencies -->
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-actuator</artifactId>
        </dependency>
        <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
    </dependencies>

    <!-- Build configuration -->
    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <configuration>
                    <release>25</release>
                </configuration>
            </plugin>
        </plugins>
    </build>
</project>
```

O exemplo incluído no repositório usa Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 e Java 25. Não são necessários repositórios de snapshots ou milestones.

Selecione o protocolo moderno autocontido, disponibilizado em `/mcp`, em
*src/main/resources/application.properties*. Não dependa de um
transporte padrão nem substitua-o pelo modo legado de HTTP Streamable baseado em sessão:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Para o servidor HTTP local, copie o arquivo incluído no repositório
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
para o mesmo caminho de pacote no seu projeto. Ele valida os cabeçalhos Host e Origin
para acesso de loopback. O servidor é um exemplo local, não uma implantação
remota segura.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Adicionar dependências

Agora que você criou seu projeto, vamos adicionar as dependências:

#### TypeScript

Use Node.js 26.14.0 LTS. Instale o SDK dividido em pacotes, não o pacote monolítico legado:

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### Python

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

No macOS ou Linux, ative o ambiente com `source venv/bin/activate`
em vez disso.

#### Java

```bash
./mvnw clean install -DskipTests
```

#### Rust

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### -3- Criar arquivos do projeto

#### TypeScript

O [pacote da solução](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) inclui um arquivo de bloqueio reproduzível e scripts de compilação. Use os comandos `tsconfig.json`para criar `src/index.ts`e compilar. `npm run build`.

#### Python

Crie um arquivo chamado *server.py* no seu editor.

#### .NET

Instale os pacotes NuGet necessários (esta lição usa o SDK do .NET 10):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Em projetos Java Spring Boot, a estrutura do projeto é criada automaticamente.

#### Rust

Para Rust, um arquivo *src/main.rs* é criado por padrão quando você executa `cargo init`. Abra o arquivo e exclua o código padrão.

### -4- Criar o código do servidor

#### TypeScript

Importe o servidor moderno e a entrada de disponibilização. Coloque os registros em uma fábrica; a entrada de disponibilização adiciona descoberta, metadados por solicitação e campos de resultado no protocolo.

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" });
  // Add the registrations from the next step here.
  return server;
}
```

#### Python

```python
# server.py

from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")
```

#### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

// add features
```

#### Java

Em Java, crie os componentes principais do servidor. Primeiro, modifique a classe principal do aplicativo:

*src/main/java/com/microsoft/mcp/sample/server/McpServerApplication.java*:

```java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

Crie o serviço de calculadora *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

```java
package com.microsoft.mcp.sample.server.service;

import org.springframework.ai.tool.annotation.Tool;
import org.springframework.stereotype.Service;

/**
 * Service for basic calculator operations.
 * This service provides simple calculator functionality through MCP.
 */
@Service
public class CalculatorService {

    /**
     * Add two numbers
     * @param a The first number
     * @param b The second number
     * @return The sum of the two numbers
     */
    @Tool(description = "Add two numbers together")
    public String add(double a, double b) {
        double result = a + b;
        return formatResult(a, "+", b, result);
    }

    /**
     * Subtract one number from another
     * @param a The number to subtract from
     * @param b The number to subtract
     * @return The result of the subtraction
     */
    @Tool(description = "Subtract the second number from the first number")
    public String subtract(double a, double b) {
        double result = a - b;
        return formatResult(a, "-", b, result);
    }

    /**
     * Multiply two numbers
     * @param a The first number
     * @param b The second number
     * @return The product of the two numbers
     */
    @Tool(description = "Multiply two numbers together")
    public String multiply(double a, double b) {
        double result = a * b;
        return formatResult(a, "*", b, result);
    }

    /**
     * Divide one number by another
     * @param a The numerator
     * @param b The denominator
     * @return The result of the division
     */
    @Tool(description = "Divide the first number by the second number")
    public String divide(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a / b;
        return formatResult(a, "/", b, result);
    }

    /**
     * Calculate the power of a number
     * @param base The base number
     * @param exponent The exponent
     * @return The result of raising the base to the exponent
     */
    @Tool(description = "Calculate the power of a number (base raised to an exponent)")
    public String power(double base, double exponent) {
        double result = Math.pow(base, exponent);
        return formatResult(base, "^", exponent, result);
    }

    /**
     * Calculate the square root of a number
     * @param number The number to find the square root of
     * @return The square root of the number
     */
    @Tool(description = "Calculate the square root of a number")
    public String squareRoot(double number) {
        if (number < 0) {
            return "Error: Cannot calculate square root of a negative number";
        }
        double result = Math.sqrt(number);
        return String.format("√%.2f = %.2f", number, result);
    }

    /**
     * Calculate the modulus (remainder) of division
     * @param a The dividend
     * @param b The divisor
     * @return The remainder of the division
     */
    @Tool(description = "Calculate the remainder when one number is divided by another")
    public String modulus(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a % b;
        return formatResult(a, "%", b, result);
    }

    /**
     * Calculate the absolute value of a number
     * @param number The number to find the absolute value of
     * @return The absolute value of the number
     */
    @Tool(description = "Calculate the absolute value of a number")
    public String absolute(double number) {
        double result = Math.abs(number);
        return String.format("|%.2f| = %.2f", number, result);
    }

    /**
     * Get help about available calculator operations
     * @return Information about available operations
     */
    @Tool(description = "Get help about available calculator operations")
    public String help() {
        return "Basic Calculator MCP Service\n\n" +
               "Available operations:\n" +
               "1. add(a, b) - Adds two numbers\n" +
               "2. subtract(a, b) - Subtracts the second number from the first\n" +
               "3. multiply(a, b) - Multiplies two numbers\n" +
               "4. divide(a, b) - Divides the first number by the second\n" +
               "5. power(base, exponent) - Raises a number to a power\n" +
               "6. squareRoot(number) - Calculates the square root\n" + 
               "7. modulus(a, b) - Calculates the remainder of division\n" +
               "8. absolute(number) - Calculates the absolute value\n\n" +
               "Example usage: add(5, 3) will return 5 + 3 = 8";
    }

    /**
     * Format the result of a calculation
     */
    private String formatResult(double a, String operator, double b, double result) {
        return String.format("%.2f %s %.2f = %.2f", a, operator, b, result);
    }
}
```

<details>
<summary>Componentes de diagnóstico Java opcionais</summary>

Essas adições não protegem o servidor
para uso em produção; a implantação remota exige controles adicionais.

Crie uma configuração de inicialização *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

```java
package com.microsoft.mcp.sample.server.config;

import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class StartupConfig {
    
    @Bean
    public CommandLineRunner startupInfo() {
        return args -> {
            System.out.println("\n" + "=".repeat(60));
            System.out.println("Calculator MCP Server is starting...");
            System.out.println("MCP endpoint (Streamable HTTP): http://localhost:8080/mcp");
            System.out.println("Health check: http://localhost:8080/actuator/health");
            System.out.println("=".repeat(60) + "\n");
        };
    }
}
```

Crie um controlador de integridade *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

```java
package com.microsoft.mcp.sample.server.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.Map;

@RestController
public class HealthController {
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> healthCheck() {
        Map<String, Object> response = new HashMap<>();
        response.put("status", "UP");
        response.put("timestamp", LocalDateTime.now().toString());
        response.put("service", "Calculator MCP Server");
        return ResponseEntity.ok(response);
    }
}
```

Crie um manipulador de exceções *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

```java
package com.microsoft.mcp.sample.server.exception;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<ErrorResponse> handleIllegalArgumentException(IllegalArgumentException ex) {
        ErrorResponse error = new ErrorResponse(
            "Invalid_Input", 
            "Invalid input parameter: " + ex.getMessage());
        return new ResponseEntity<>(error, HttpStatus.BAD_REQUEST);
    }

    public static class ErrorResponse {
        private String code;
        private String message;

        public ErrorResponse(String code, String message) {
            this.code = code;
            this.message = message;
        }

        // Getters
        public String getCode() { return code; }
        public String getMessage() { return message; }
    }
}
```

Crie um banner personalizado *src/main/resources/banner.txt*:

```text
_____      _            _       _             
 / ____|    | |          | |     | |            
| |     __ _| | ___ _   _| | __ _| |_ ___  _ __ 
| |    / _` | |/ __| | | | |/ _` | __/ _ \| '__|
| |___| (_| | | (__| |_| | | (_| | || (_) | |   
 \_____\__,_|_|\___|\__,_|_|\__,_|\__\___/|_|   
                                                
Calculator MCP Server v1.0
Spring Boot MCP Application
```

</details>

#### Rust

Adicione o seguinte código ao início do arquivo *src/main.rs* . Isso importa as bibliotecas e os módulos necessários para seu servidor MCP.

```rust
use rmcp::{
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
    ServerHandler, ServiceExt,
};
use std::error::Error;
```

O servidor de calculadora será simples e poderá somar dois números. Vamos criar uma struct para representar a solicitação da calculadora.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Em seguida, crie uma struct para representar o servidor de calculadora. Essa struct conterá o roteador de ferramentas, usado para registrar ferramentas.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Agora, podemos implementar a `Calculator` struct para criar uma nova instância do servidor e implementar o manipulador do servidor para fornecer informações sobre ele.

```rust
#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}
```

Por fim, precisamos implementar a função principal para iniciar o servidor. Essa função criará uma instância da `Calculator` struct e a servirá pela entrada padrão/saída padrão.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

O servidor agora está configurado para fornecer informações básicas sobre si mesmo. Em seguida, adicionaremos uma ferramenta para realizar adições.

### -5- Adicionando uma ferramenta e um recurso

Adicione uma ferramenta e um recurso incluindo o seguinte código:

#### TypeScript

Dentro da fábrica, registre uma ferramenta com um esquema completo e um modelo de recurso:

```typescript
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);
```

Os resultados das ferramentas contêm `content`; os resultados dos recursos contêm `contents`. O SDK adiciona `resultType: "complete"` no limite de comunicação.

#### Python

```python
# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"
```

No código anterior, nós:

- Definimos uma ferramenta `add` que recebe parâmetros `a` e `b`, ambos inteiros.
- Criamos um recurso chamado `greeting` que recebe o parâmetro `name`.

#### .NET

Adicione isto ao seu arquivo Program.cs:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

As ferramentas já foram criadas na etapa anterior.

#### Rust

Adicione uma nova ferramenta dentro do bloco `impl Calculator` :

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Código final

Vamos adicionar o último código necessário para iniciar o servidor:

#### TypeScript

Sirva a fábrica em vez de configurar manualmente uma conexão legada. Complete `src/index.ts`:

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

#### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


# Main execution block - this is required to run the server
if __name__ == "__main__":
    mcp.run()
```

#### .NET

Crie um arquivo Program.cs com o seguinte conteúdo:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Sua classe completa da aplicação principal deve ter a seguinte aparência:

```java
// McpServerApplication.java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

#### Rust

O código final do servidor Rust deve ter a seguinte aparência:

```rust
use rmcp::{
    ServerHandler, ServiceExt,
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
};
use std::error::Error;

#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}

#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

impl Default for Calculator {
    fn default() -> Self {
        Self::new()
    }
}

#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }

    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

### -7- Testando o servidor

Inicie o servidor com o seguinte comando:

#### TypeScript

Compile antes de conectar um cliente:

```sh
npm run build
```

`npm start` aguarda mensagens JSON-RPC em stdin. Normalmente, o cliente ou o Inspector inicia esse processo.

#### Python

```sh
mcp run server.py
```

O servidor aguarda um cliente via stdio. Encerre-o com Ctrl+C antes de iniciar o
Inspector, que inicia seu próprio processo de servidor.

#### .NET

No diretório do projeto:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Execute os seguintes comandos para formatar e executar o servidor:

```sh
cargo fmt
cargo run
```

### -8- Executando com o Inspector

O Inspector é uma ótima ferramenta que pode iniciar seu servidor e permite interagir com ele para testar se está funcionando. Vamos iniciá-lo:

> [!NOTE]
> o campo "command" pode ser diferente, pois contém o comando para executar um servidor com seu ambiente de execução específico/

#### TypeScript

Execute o Inspector 2.18.0 com a descoberta moderna ativada:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Selecione a era do protocolo **modern** também na interface do Inspector. Um cliente deve fixar `2026-07-28`; o padrão do cliente do SDK é legado.

#### Python

No diretório que contém `server.py`, inicie o Inspector fixado:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Se você estiver usando uma ferramenta ou IDE que permite configurar comandos e argumentos para executar scripts, 
certifique-se de definir `python` no campo `Command` e `server.py` como `Arguments`. Isso garante que o script seja executado corretamente.

#### .NET

No diretório do projeto:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Verifique se o servidor de calculadora está em execução e, em seguida, inicie o Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Na interface web do Inspector:

1. Selecione "Streamable HTTP" como tipo de transporte
2. Defina a URL como: `http://127.0.0.1:8080/mcp`
3. Clique em "Connect"

A captura de tela a seguir, de uma versão mais antiga do Inspector 0.10.2, mostra o resultado de uma ferramenta. Ela
mostra o transporte HTTP+SSE obsoleto, não a configuração atual de Java acima.

![Inspector 0.10.2 mostrando um resultado de divisão pelo HTTP+SSE legado.](../../../../translated_images/pt-BR/tool.163d33e3ee307e20.webp)

Em seguida, interaja com o servidor.

As duas capturas de tela a seguir mostram o Inspector 0.8.0 com um servidor stdio diferente.
Elas ilustram apenas o status da conexão, não a configuração de Java nem o
layout atual do Inspector.

![Inspector 0.8.0 mostrando um servidor stdio desconectado e um botão Connect.](../../../../translated_images/pt-BR/connect.141db0b2bd05f096.webp)

1. Conecte-se ao servidor. A captura de tela antiga abaixo mostra o indicador verde
   **Connected** .

   ![Inspector 0.8.0 mostrando um servidor stdio conectado e um indicador Connected verde.](../../../../translated_images/pt-BR/connected.73d1e042c24075d3.webp)

1. Selecione **Tools**, para listar as ferramentas, selecione `add`e preencha os valores dos parâmetros.

   A captura de tela antiga do servidor stdio abaixo mostra um resultado de `add` :

   ![Inspector 0.8.0 mostrando os valores de entrada 7 e 9 para add e o resultado 16.](../../../../translated_images/pt-BR/ran-tool.a5a6ee878c1369ec.webp)

Parabéns, você conseguiu criar e executar seu primeiro servidor!

#### Rust

Para executar o servidor Rust com a CLI do MCP Inspector, use o seguinte comando:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### SDKs oficiais

O MCP oferece SDKs oficiais para várias linguagens:

- [SDK de# C](https://github.com/modelcontextprotocol/csharp-sdk) - Mantido em colaboração com a Microsoft
- [SDK de Java](https://github.com/modelcontextprotocol/java-sdk) - Mantido em colaboração com o Spring AI
- [SDK de TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - A implementação oficial de TypeScript
- [SDK de Python](https://github.com/modelcontextprotocol/python-sdk) - A implementação oficial de Python
- [SDK de Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - A implementação oficial de Kotlin
- [SDK de Swift](https://github.com/modelcontextprotocol/swift-sdk) - Mantido em colaboração com a Loopwork AI
- [SDK de Rust](https://github.com/modelcontextprotocol/rust-sdk) - A implementação oficial de Rust

## Principais conclusões

- Configurar um ambiente de desenvolvimento MCP é simples com SDKs específicos para cada linguagem
- Criar servidores MCP envolve criar e registrar ferramentas com esquemas claros
- Testar e depurar são essenciais para implementações MCP confiáveis

## Verifique seu entendimento

O que acontece quando um cliente chama uma ferramenta do servidor? O servidor executa o
manipulador da ferramenta e retorna o resultado ao cliente. Um manipulador seguro deve validar
suas entradas.

## Exemplos

- [Calculadora Java](../samples/java/calculator/README.md)
- [Calculadora .NET](../../../../03-GettingStarted/samples/csharp)
- [Calculadora JavaScript](../samples/javascript/README.md)
- [Calculadora TypeScript](../samples/typescript/README.md)
- [Calculadora Python](../../../../03-GettingStarted/samples/python)
- [Calculadora Rust](../../../../03-GettingStarted/samples/rust)

## Atividade

Crie um servidor MCP simples com uma ferramenta de sua escolha:

1. Implemente a ferramenta na linguagem de sua preferência (.NET, Java, Python, TypeScript ou Rust).
2. Defina os parâmetros de entrada e os valores de retorno.
3. Execute o Inspector para garantir que o servidor funcione como esperado.
4. Teste a implementação com vários valores de entrada.

## Solução

[Solução](./solution/README.md)

## Recursos adicionais

- [Criar agentes usando o Model Context Protocol no Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Próximos passos

Próximo: [Primeiros passos com clientes MCP](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->