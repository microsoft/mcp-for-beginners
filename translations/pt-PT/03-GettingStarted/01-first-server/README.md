# Introdução ao MCP

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Iniciante. **Estimativa de planeamento:** 45–90 minutos, sem contar a configuração.
**Pré-requisito:** [Conceitos fundamentais](../../01-CoreConcepts/README.md) e conhecimentos básicos de
programação na linguagem escolhida.

**Percurso:** [Anterior: Conceitos fundamentais](../../01-CoreConcepts/README.md) |
[Seguinte: Criar um cliente](../02-client/README.md).

Bem-vindo aos primeiros passos com o Model Context Protocol (MCP)! Quer esteja a começar agora com o MCP ou queira aprofundar os seus conhecimentos, este guia irá orientá-lo ao longo do processo essencial de configuração e desenvolvimento. Vai descobrir como o MCP permite uma integração perfeita entre modelos de IA e aplicações, e aprender a preparar rapidamente o seu ambiente para criar e testar soluções baseadas no MCP.

> Em resumo: se cria aplicações de IA, sabe que pode adicionar ferramentas e outros recursos ao seu LLM (modelo de linguagem de grande dimensão), para tornar o LLM mais bem informado. No entanto, se colocar essas ferramentas e esses recursos num servidor, a aplicação e as capacidades do servidor podem ser utilizadas por qualquer cliente/sem um LLM.

## Descrição geral

Esta lição orienta-o na criação e no teste de um servidor MCP básico. A
lição seguinte apresenta um cliente que se liga a esse servidor.

O Model Context Protocol (MCP) é um protocolo aberto que normaliza a forma como as aplicações fornecem contexto aos LLMs. Pense no MCP como uma porta USB-C para aplicações de IA: proporciona uma forma normalizada de ligar modelos de IA a diferentes origens de dados e ferramentas.

## Objetivos de aprendizagem

No final desta lição, será capaz de:

- Configurar ambientes de desenvolvimento para MCP em C#, Java, Python, TypeScript e Rust
- Criar um servidor MCP local com ferramentas e recursos específicos da linguagem
- Testar o servidor e resolver problemas comuns de configuração

## Configurar o seu ambiente MCP

Antes de começar a trabalhar com o MCP, é importante preparar o ambiente de desenvolvimento e compreender o fluxo de trabalho básico. Esta secção irá orientá-lo pelos passos iniciais de configuração para garantir um início sem dificuldades com o MCP.

### Pré-requisitos

Antes de começar a desenvolver com MCP, certifique-se de que tem:

- **Ambiente de desenvolvimento**: Para a linguagem escolhida (C#, Java, Python, TypeScript ou Rust)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm ou qualquer editor de código moderno
- **Gestores de pacotes**: NuGet, Maven/Gradle, pip, npm/yarn ou Cargo
- **Chaves de API**: Não são necessárias para o servidor local. Os exemplos que chamam um serviço de IA
  podem exigir uma chave; nunca a inclua no controlo de versões do código-fonte.

## Estrutura básica de um servidor MCP

Um servidor MCP inclui normalmente:

- **Configuração do servidor**: Configuração da porta, autenticação e outras definições
- **Recursos**: Dados e contexto disponibilizados aos LLMs
- **Ferramentas**: Funcionalidade que os modelos podem invocar
- **Prompts**: Modelos para gerar ou estruturar texto

No exercício, irá criar um servidor, registar uma ferramenta e iniciá-lo para
processar pedidos. O exemplo de TypeScript também regista um recurso de saudação
e um prompt de revisão de código.

### Como é um pedido e uma resposta

O SDK cria o envelope JSON-RPC por si, mas é útil reconhecê-lo
quando consulta registos ou rastreios do Inspector. Eis um `tools/call` pedido para a
`add` ferramenta que irá criar, seguido do respetivo resultado. A estrutura corresponde à
transcrição partilhada do protocolo da [formação](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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
| `jsonrpc`, `id` | Enquadramento JSON-RPC 2.0. A resposta repete o identificador do pedido `id` para que o cliente os possa associar. Uma nova tentativa usa um identificador novo `id`. |
| `method`, `params.name`, `params.arguments` | O que fazer: chamar a ferramenta `add` com estes argumentos. |
| `_meta` › `protocolVersion` | Obrigatório em todos os pedidos. O servidor responde `-32022` se não suportar a versão. |
| `_meta` › `clientCapabilities` | Obrigatório em todos os pedidos, mesmo quando está vazio. Os servidores NÃO DEVEM inferir capacidades a partir de pedidos anteriores. |
| `_meta` › `clientInfo` | Opcional. Os clientes DEVEM enviá-lo. É autodeclarado e não verificado, pelo que os servidores NÃO DEVEM utilizá-lo para decisões de segurança. As credenciais são transmitidas no transporte, como no cabeçalho HTTP `Authorization` , nunca aqui. |
| `result.resultType` | Obrigatório nos resultados de 2026-07-28. `complete` significa que esta é a resposta final. |
| `result.content` | O resultado da ferramenta. Uma chamada de ferramenta que falha continua a ser um resultado, com `isError: true`. |
| `result._meta` › `serverInfo` | Opcional. Os servidores DEVEM enviá-lo; é autodeclarado, tal como `clientInfo`. |

Não existe `initialize` negociação antes deste pedido nem ID de sessão: cada
pedido transporta a sua própria versão e capacidades. Em HTTP, os mesmos valores
também são replicados nos cabeçalhos `Mcp-Method`, `Mcp-Name`e `MCP-Protocol-Version`
, que irá conhecer em [HTTP em fluxo](../06-http-streaming/README.md).
Para ver a lista completa dos campos por pedido, consulte
[Campos gerais: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Testes e depuração

Antes de começar a testar o seu servidor MCP, é importante compreender as ferramentas disponíveis e as práticas recomendadas para a depuração. Os testes eficazes garantem que o servidor se comporta como esperado e ajudam a identificar e resolver rapidamente os problemas. A secção seguinte apresenta as abordagens recomendadas para validar a sua implementação do MCP.

O MCP disponibiliza ferramentas para o ajudar a testar e depurar os seus servidores:

- **Ferramenta Inspector**, esta interface gráfica permite-lhe ligar-se ao servidor e testar as ferramentas, os prompts e os recursos.
- **curl**, também pode ligar-se ao servidor através de uma ferramenta de linha de comandos como curl ou de outros clientes capazes de criar e executar pedidos HTTP.

### Utilizar o MCP Inspector

O [MCP Inspector](https://github.com/modelcontextprotocol/inspector) é uma ferramenta visual de testes que o ajuda a:

1. **Descobrir as capacidades do servidor**: Detetar automaticamente os recursos, as ferramentas e os prompts disponíveis
2. **Testar a execução de ferramentas**: Experimentar diferentes parâmetros e ver as respostas em tempo real
3. **Consultar os metadados do servidor**: Examinar informações, esquemas e configurações do servidor

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Execute este comando a partir da solução [TypeScript compilada](./solution/typescript/README.md).
Selecione a versão moderna do protocolo no Inspector, ligue-se ao servidor e
apresente a lista das respetivas ferramentas. Se a versão 2.18.0 não estiver disponível no seu registo npm, consulte
a [lição sobre o Inspector](../13-mcp-inspector/README.md#installation) para ver a alternativa da
versão oficial.

Esta captura de ecrã mais antiga do Inspector 0.8.0 mostra um servidor stdio ligado:
o indicador verde **Ligado** está visível. O esquema e os separadores não são uma
referência para o Inspector 2.18.0.

![Inspector 0.8.0 a mostrar um servidor stdio ligado e um indicador Ligado verde.](../../../../translated_images/pt-PT/connected.73d1e042c24075d3.webp)

## Problemas comuns de configuração e soluções

| Problema | Solução possível |
|-------|-------------------|
| Ligação recusada | Verifique se o servidor está em execução e se a porta está correta |
| Erros na execução de ferramentas | Reveja a validação de parâmetros e o tratamento de erros |
| Falhas de autenticação | Verifique as chaves de API e as permissões |
| Erros de validação do esquema | Certifique-se de que os parâmetros correspondem ao esquema definido |
| O servidor não inicia | Verifique se existem conflitos de portas ou dependências em falta |
| Erros de CORS | Configure os cabeçalhos CORS adequados para pedidos de outras origens |
| Problemas de autenticação | Verifique a validade do token e as permissões |

## Desenvolvimento local

No desenvolvimento local, um cliente pode iniciar um servidor como subprocesso e
trocar mensagens através da entrada e saída padrão (stdio). A
[solução de TypeScript](./solution/typescript/README.md) explica como criá-lo
e executá-lo. Aguarda mensagens MCP em stdin e não abre uma porta HTTP;
não tente ligar-se a ele através de um URL num navegador.

## Criar o seu primeiro servidor MCP

Já abordámos os [conceitos fundamentais](../../01-CoreConcepts/README.md) numa lição anterior; agora é altura de pôr esses conhecimentos em prática.

### O que pode fazer um servidor

Antes de começarmos a escrever código, vamos recordar o que um servidor pode fazer:

Por exemplo, um servidor MCP pode:

- Aceder a ficheiros e bases de dados locais
- Ligar-se a APIs remotas
- Efetuar cálculos
- Integrar-se com outras ferramentas e serviços
- Disponibilizar uma interface de utilizador para interação

Muito bem, agora que sabemos o que podemos fazer com ele, vamos começar a programar.

## Exercício: criar um servidor

Escolha uma linguagem e siga a respetiva secção em cada passo. Para criar um servidor:

- Instale o SDK do MCP.
- Crie um projeto e configure a respetiva estrutura.
- Escreva o código do servidor.
- Teste o servidor.

### -1- Criar um projeto

#### TypeScript

Utilize a solução [TypeScript incluída no repositório](solution/typescript/README.md), ou crie um novo projeto de módulos ES:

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

Extraia o ficheiro zip:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Adicione a seguinte configuração completa ao seu ficheiro *pom.xml* :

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

O exemplo incluído no repositório utiliza Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 e Java 25. Não são necessários repositórios de snapshots nem de marcos de desenvolvimento.

Selecione o protocolo moderno autónomo, disponibilizado em `/mcp`, em
*src/main/resources/application.properties*. Não dependa de um
transporte predefinido nem o substitua pelo modo Streamable HTTP legado baseado em sessões:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Para o servidor HTTP local, copie o ficheiro incluído no repositório
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
para o mesmo caminho de pacote no seu projeto. Valida os cabeçalhos Host e Origin
para o acesso por loopback. O servidor é um exemplo local, não uma implementação
segura para ambientes remotos.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Adicionar dependências

Agora que criou o projeto, vamos adicionar as dependências:

#### TypeScript

Utilize o Node.js 26.14.0 LTS. Instale o SDK dividido em pacotes, não o pacote monolítico legado:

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

Em macOS ou Linux, ative o ambiente com `source venv/bin/activate`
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

### -3- Criar ficheiros do projeto

#### TypeScript

O pacote da [solução](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) inclui um ficheiro de bloqueio reproduzível e scripts de compilação. Utilize o seu `tsconfig.json`, crie o `src/index.ts`e compile com `npm run build`.

#### Python

Crie um ficheiro com o nome *server.py* no seu editor.

#### .NET

Instale os pacotes NuGet necessários (esta lição utiliza o SDK .NET 10):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Nos projetos Java Spring Boot, a estrutura do projeto é criada automaticamente.

#### Rust

Em Rust, é criado por predefinição um ficheiro *src/main.rs* quando executa `cargo init`. Abra o ficheiro e elimine o código predefinido.

### -4- Criar o código do servidor

#### TypeScript

Importe o servidor moderno e a entrada de disponibilização. Coloque os registos numa fábrica; a entrada de disponibilização adiciona a descoberta, os metadados por pedido e os campos de resultado do protocolo.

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

Em Java, crie os componentes principais do servidor. Primeiro, modifique a classe principal da aplicação:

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
<summary>Componentes Java de diagnóstico opcionais</summary>

Estas adições não protegem o servidor
para produção; a implementação remota requer controlos adicionais.

Crie uma configuração de arranque *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Crie um controlador de estado *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Crie um processador de exceções *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Adicione o seguinte código no início do ficheiro *src/main.rs* Este ficheiro importa as bibliotecas e os módulos necessários para o seu servidor MCP.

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

O servidor de calculadora será simples: poderá somar dois números. Vamos criar uma estrutura para representar o pedido de cálculo.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Em seguida, crie uma estrutura para representar o servidor de calculadora. Esta estrutura irá conter o encaminhador de ferramentas, utilizado para registar ferramentas.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Agora, podemos implementar a `Calculator` estrutura para criar uma nova instância do servidor e implementar o processador do servidor para fornecer informações sobre o servidor.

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

Por fim, temos de implementar a função principal para iniciar o servidor. Esta função irá criar uma instância da `Calculator` estrutura e servi-la através da entrada padrão/e da saída padrão.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

O servidor está agora configurado para fornecer informações básicas sobre si próprio. Em seguida, vamos adicionar uma ferramenta para efetuar somas.

### -5- Adicionar uma ferramenta e um recurso

Adicione uma ferramenta e um recurso, acrescentando o seguinte código:

#### TypeScript

Dentro da factory, registe uma ferramenta com um esquema completo e um modelo de recurso:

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

Os resultados das ferramentas contêm `content`; os resultados dos recursos contêm `contents`. O SDK adiciona `resultType: "complete"` no limite de transmissão.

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

No código anterior, fizemos o seguinte:

- Definimos uma ferramenta `add` que recebe parâmetros `a` e `b`, ambos números inteiros.
- Criámos um recurso chamado `greeting` que recebe o parâmetro `name`.

#### .NET

Adicione isto ao ficheiro Program.cs:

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

Adicione uma nova ferramenta dentro do `impl Calculator` bloco:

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

Vamos adicionar o último código de que precisamos para iniciar o servidor:

#### TypeScript

Sirva a factory em vez de configurar manualmente uma ligação legada. Conclua `src/index.ts`:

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

Crie um ficheiro Program.cs com o seguinte conteúdo:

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

A classe completa da sua aplicação principal deverá ter o seguinte aspeto:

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

O código final do servidor Rust deverá ter o seguinte aspeto:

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

### -7- Testar o servidor

Inicie o servidor com o seguinte comando:

#### TypeScript

Compile antes de ligar um cliente:

```sh
npm run build
```

`npm start` aguarda mensagens JSON-RPC em stdin. Normalmente, o cliente ou o Inspector inicia este processo automaticamente.

#### Python

```sh
mcp run server.py
```

O servidor aguarda um cliente através de stdio. Pare-o com Ctrl+C antes de iniciar o
Inspector, que inicia o seu próprio processo de servidor.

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

### -8- Executar com o inspector

O inspector é uma excelente ferramenta que pode iniciar o seu servidor e permite-lhe interagir com ele para testar se funciona. Vamos iniciá-lo:

> [!NOTE]
> o aspeto do campo "command" poderá ser diferente, uma vez que contém o comando para executar um servidor com o seu ambiente de execução específico/

#### TypeScript

Execute o Inspector 2.18.0 com a descoberta moderna ativada:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Selecione a geração do protocolo **modern** também na interface do Inspector. Um cliente tem de fixar `2026-07-28`; o valor predefinido do cliente SDK é legacy.

#### Python

No diretório que contém `server.py`, inicie o Inspector com a versão fixada:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Se estiver a utilizar uma ferramenta ou um IDE que permita configurar comandos e argumentos para executar scripts, 
certifique-se de definir `python` no campo `Command` e `server.py` como `Arguments`. Isto garante que o script é executado corretamente.

#### .NET

No diretório do projeto:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Certifique-se de que o servidor de calculadora está em execução e, em seguida, inicie o Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Na interface Web do inspector:

1. Selecione "Streamable HTTP" como tipo de transporte
2. Defina o URL como: `http://127.0.0.1:8080/mcp`
3. Clique em "Connect"

A captura de ecrã seguinte, mais antiga, do Inspector 0.10.2 ilustra o resultado de uma ferramenta. Mostra
o transporte HTTP+SSE obsoleto, não a configuração Java atual apresentada acima.

![Inspector 0.10.2 a mostrar um resultado de divisão através do HTTP+SSE legado.](../../../../translated_images/pt-PT/tool.163d33e3ee307e20.webp)

Em seguida, interaja com o servidor.

As duas capturas de ecrã seguintes mostram o Inspector 0.8.0 com um servidor stdio diferente.
Ilustram apenas o estado da ligação, não a configuração Java nem o
esquema atual do Inspector.

![Inspector 0.8.0 a mostrar um servidor stdio desligado e um botão Connect.](../../../../translated_images/pt-PT/connect.141db0b2bd05f096.webp)

1. Ligue-se ao servidor. A captura de ecrã mais antiga abaixo mostra o indicador verde
   **Ligado** .

   ![Inspector 0.8.0 a mostrar um servidor stdio ligado e um indicador verde Ligado.](../../../../translated_images/pt-PT/connected.73d1e042c24075d3.webp)

1. Selecione **Ferramentas**, para ver a lista de ferramentas, selecione `add`e preencha os valores dos parâmetros.

   A captura de ecrã stdio mais antiga abaixo ilustra um resultado da operação `add` :

   ![Inspector 0.8.0 a mostrar os valores de entrada 7 e 9 para a soma e o resultado 16.](../../../../translated_images/pt-PT/ran-tool.a5a6ee878c1369ec.webp)

Parabéns, conseguiu criar e executar o seu primeiro servidor!

#### Rust

Para executar o servidor Rust com a CLI do MCP Inspector, utilize o seguinte comando:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### SDKs oficiais

O MCP disponibiliza SDKs oficiais para várias linguagens:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Mantido em colaboração com a Microsoft
- [SDK de Java](https://github.com/modelcontextprotocol/java-sdk) - Mantido em colaboração com o Spring AI
- [SDK de TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - A implementação oficial de TypeScript
- [SDK de Python](https://github.com/modelcontextprotocol/python-sdk) - A implementação oficial de Python
- [SDK de Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - A implementação oficial de Kotlin
- [SDK de Swift](https://github.com/modelcontextprotocol/swift-sdk) - Mantido em colaboração com a Loopwork AI
- [SDK de Rust](https://github.com/modelcontextprotocol/rust-sdk) - A implementação oficial de Rust

## Principais conclusões

- A configuração de um ambiente de desenvolvimento MCP é simples com SDKs específicos para cada linguagem
- A criação de servidores MCP implica criar e registar ferramentas com esquemas claros
- Testar e depurar são essenciais para obter implementações MCP fiáveis

## Verifique se compreendeu

O que acontece quando um cliente chama uma ferramenta do servidor? O servidor executa o
processador da ferramenta e devolve o respetivo resultado ao cliente. Um processador seguro tem de validar
os respetivos parâmetros.

## Exemplos

- [Calculadora em Java](../samples/java/calculator/README.md)
- [Calculadora em .NET](../../../../03-GettingStarted/samples/csharp)
- [Calculadora em JavaScript](../samples/javascript/README.md)
- [Calculadora em TypeScript](../samples/typescript/README.md)
- [Calculadora em Python](../../../../03-GettingStarted/samples/python)
- [Calculadora em Rust](../../../../03-GettingStarted/samples/rust)

## Exercício

Crie um servidor MCP simples com uma ferramenta à sua escolha:

1. Implemente a ferramenta na linguagem que preferir (.NET, Java, Python, TypeScript ou Rust).
2. Defina os parâmetros de entrada e os valores devolvidos.
3. Execute a ferramenta inspector para garantir que o servidor funciona como previsto.
4. Teste a implementação com vários valores de entrada.

## Solução

[Solução](./solution/README.md)

## Recursos adicionais

- [Criar agentes com o Model Context Protocol no Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## O que se segue

A seguir: [Introdução aos clientes MCP](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->