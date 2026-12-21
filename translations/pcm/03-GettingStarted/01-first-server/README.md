# How to Start with MCP

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Beginner. **Time wey e fit take:** 45–90 minutes, no count setup.
**Wetin you need before:** [Core concepts](../../01-CoreConcepts/README.md) and basic
programming for di language wey you choose.

**Journey:** [Previous: Core concepts](../../01-CoreConcepts/README.md) |
[Next: Create a client](../02-client/README.md).

Welcome to your first steps with Model Context Protocol (MCP)! Whether na your first time with MCP or you wan sabi am more, dis guide go take you through di important setup and development process. You go see how MCP dey make AI models and applications work together smoothly, and learn how to prepare your environment sharp-sharp to build and test MCP-powered solutions.

> TLDR; If you dey build AI apps, you sabi say you fit add tools and other resources to your LLM (large language model), to make di LLM sabi more things. But if you put those tools and resources for server, any client fit use di app and server abilities/whether e get LLM or no.

## Overview

Dis lesson go guide you as you build and test basic MCP server. Di
next lesson go introduce client wey go connect to am.

Model Context Protocol (MCP) na open protocol wey dey standardize how applications dey give LLMs context. Think of MCP like USB-C port for AI applications - e dey provide one standard way to connect AI models to different data sources and tools.

## Learning Objectives

Before dis lesson finish, you go fit:

- Set up development environments for MCP with C#, Java, Python, TypeScript, and Rust
- Build local MCP server with tools and resources wey match each language
- Test di server and solve common setup problems

## Set Up Your MCP Environment

Before you start to work with MCP, e important to prepare your development environment and understand di basic workflow. Dis section go guide you through di first setup steps make you fit start MCP without wahala.

### Wetin You Need Before

Before you start MCP development, make sure say you get:

- **Development Environment**: For di language wey you choose (C#, Java, Python, TypeScript, or Rust)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm, or any modern code editor
- **Package Managers**: NuGet, Maven/Gradle, pip, npm/yarn, or Cargo
- **API keys**: You no need am for local server. Examples wey dey call AI
  service fit need key; no ever commit am to source control.

## Basic MCP Server Structure

MCP server usually get:

- **Server Configuration**: Setup port, authentication, and other settings
- **Resources**: Data and context wey LLMs fit use
- **Tools**: Things wey models fit call to do work
- **Prompts**: Templates to generate or arrange text

For di exercise, you go create server, register tool, and start am to
handle requests. Di TypeScript example go also register greeting resource
and code-review prompt.

### How one request and response dey look

Di SDK dey build JSON-RPC envelope for you, but e good make you sabi am
when you dey read logs or Inspector traces. See `tools/call` request for di
`add` tool wey you go build, then di result. E get same format as di
course [shared wire transcript](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Field | Wetin e mean |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0 framing. Di response go repeat di request `id` so client fit match dem. Retry go use new `id`. |
| `method`, `params.name`, `params.arguments` | Wetin to do: call di `add` tool with dis arguments. |
| `_meta` › `protocolVersion` | You need am for every request. Di server go answer `-32022` if e no support di version. |
| `_meta` › `clientCapabilities` | You need am for every request, even if e empty. Servers MUST NOT guess capabilities from old requests. |
| `_meta` › `clientInfo` | Optional. Clients SHOULD send am. Na information wey client report by itself and nobody verify, so servers SHOULD NOT use am to make security decisions. Credentials dey travel through di transport, like HTTP `Authorization` header, no be here. |
| `result.resultType` | You need am for results wey use 2026-07-28. `complete` mean say na di final answer. |
| `result.content` | Di tool output. Even if tool call fail, e still be result, with `isError: true`. |
| `result._meta` › `serverInfo` | Optional. Servers SHOULD send am; na information wey client report by itself, like `clientInfo`. |

No dey `initialize` handshake before dis request and no session ID: each
request carry its own version and capabilities. For HTTP, di same values
dey also appear inside di `Mcp-Method`, `Mcp-Name`, and `MCP-Protocol-Version`
headers, wey you go meet for [HTTP streaming](../06-http-streaming/README.md).
For full list of fields wey each request get, see
[General fields: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Testing and Debugging

Before you start to test your MCP server, e important to understand di tools wey dey available and di best ways to debug. Good testing make sure say your server dey work as expected, and help you find and fix problems sharp-sharp. Di next section dey explain ways we recommend to check your MCP implementation.

MCP get tools wey fit help you test and debug your servers:

- **Inspector tool**, dis graphical interface let you connect to your server and test your tools, prompts, and resources.
- **curl**, you fit also connect to your server with command-line tool like curl, or other clients wey fit create and run HTTP commands.

### Use MCP Inspector

Di [MCP Inspector](https://github.com/modelcontextprotocol/inspector) na visual testing tool wey dey help you to:

1. **Find Server Capabilities**: Automatically detect resources, tools, and prompts wey dey available
2. **Test Tool Execution**: Try different parameters and see responses as dem happen
3. **See Server Metadata**: Check server info, schemas, and configurations

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Run dis from di built [TypeScript solution](./solution/typescript/README.md).
Choose di modern protocol era inside Inspector, then connect to di server and
list di tools wey e get. If version 2.18.0 no dey for your npm registry, check
di [Inspector lesson](../13-mcp-inspector/README.md#installation) for di
alternative wey use official release.

Dis old Inspector 0.8.0 screenshot show stdio server wey don connect:
di green **Connected** indicator dey show. Di layout and tabs no be
reference for Inspector 2.18.0.

![Inspector 0.8.0 wey dey show connected stdio server and green Connected indicator.](../../../../translated_images/pcm/connected.73d1e042c24075d3.webp)

## Common Setup Problems and Solutions

| Problem | Possible Solution |
|-------|-------------------|
| Connection refused | Check whether server dey run and whether port correct |
| Tool execution errors | Check parameter validation and error handling |
| Authentication failures | Check API keys and permissions |
| Schema validation errors | Make sure say parameters match di schema wey dem define |
| Server no dey start | Check whether port dey clash or dependencies dey miss |
| CORS errors | Set correct CORS headers for cross-origin requests |
| Authentication issues | Check whether token valid and permissions correct |

## Local Development

For local development, client fit start server as subprocess and
exchange messages through standard input and output (stdio). Di
[TypeScript solution](./solution/typescript/README.md) explain how to build
and run am. E dey wait for MCP messages for stdin and e no open HTTP port;
no try connect to am with browser URL.

## Build Your First MCP Server

We don cover [Core concepts](../../01-CoreConcepts/README.md) for previous lesson; now na time to use wetin you don learn.

### Wetin Server Fit Do

Before we start to write code, make we quickly remember wetin server fit do:

For example, MCP server fit:

- Access local files and databases
- Connect to remote APIs
- Do calculations
- Connect with other tools and services
- Provide user interface wey people fit use interact

Good, now we sabi wetin e fit do, make we start to code.

## Exercise: Create a server

Choose one language and follow di section for am at every step. To create server:

- Install MCP SDK.
- Create project and arrange di project structure.
- Write di server code.
- Test di server.

### -1- Create project

#### TypeScript

Use di solution wey dey checked in [TypeScript solution](solution/typescript/README.md), or create new ES module project:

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

For Java, create Spring Boot project:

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

Extract di zip file:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Add all dis configuration to your *pom.xml* file:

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

Di sample wey dey checked in dey use Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0, and Java 25. You no need snapshot or milestone repositories.

Choose di self-contained modern protocol, wey dey served at `/mcp`, inside
*src/main/resources/application.properties*. No depend on transport
default or use di old session-based Streamable HTTP mode instead:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

For local HTTP server, copy di file wey dey checked in
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
to di same package path for your project. E dey check Host and Origin headers
for loopback access. Di server na local example, e no be secure remote
deployment.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Add dependencies

Now wey you don create your project, make we add dependencies next:

#### TypeScript

Use Node.js 26.14.0 LTS. Install di SDK wey dem don split, no be di old monolithic package:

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

For macOS or Linux, activate di environment with `source venv/bin/activate`
instead.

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

### -3- Create project files

#### TypeScript

Di [solution package](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) get lockfile and build scripts wey you fit reproduce. Use am to `tsconfig.json`, create `src/index.ts`, and build with `npm run build`.

#### Python

Create file wey dem name *server.py* inside your editor.

#### .NET

Install di NuGet packages wey you need (dis lesson dey use .NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

For Java Spring Boot projects, dem dey create di project structure automatically.

#### Rust

For Rust, dem dey create *src/main.rs* file by default when you run `cargo init`. Open di file and delete di default code.

### -4- Create server code

#### TypeScript

Import di modern server and serving entry. Put registrations inside factory; di serving entry go add discovery, metadata for each request, and wire result fields.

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

For Java, create di main server components. First, change di main application class:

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

Create di calculator service *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Optional Java diagnostic components</summary>

Dis additions no go secure di server
for production; remote deployment need more controls.

Create startup configuration *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Create health controller *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Create exception handler *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Create custom banner *src/main/resources/banner.txt*:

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

Add dis code for di top of di *src/main.rs* file. Dis one import di libraries and modules wey your MCP server need.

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

Di calculator server go simple, e go fit add two numbers. Make we create one struct to represent di calculator request.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Next, create one struct to represent di calculator server. Dis struct go hold di tool router, wey dem dey use register tools.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Now, we fit implement di `Calculator` struct to create new instance of di server, and implement di server handler to provide information about di server.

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

Last, we need implement di main function to start di server. Dis function go create one instance of di `Calculator` struct and serve am through standard input/output.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Di server don set up now to provide basic information about imself. Next, we go add one tool to do addition.

### -5- Add one tool and one resource

Add one tool and one resource by adding dis code:

#### TypeScript

Inside di factory, register one tool wey get complete schema and one resource template:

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

Tool results get `content`; resource results get `contents`. Di SDK dey add `resultType: "complete"` for di wire boundary.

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

For di code wey come before, we don:

- Define one tool `add` wey dey take parameters `a` and `b`, both integers.
- Create one resource wey dem call `greeting` wey dey take parameter `name`.

#### .NET

Add dis one to your Program.cs file:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Dem don already create di tools for di previous step.

#### Rust

Add one new tool inside di `impl Calculator` block:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Final code

Make we add di last code we need so di server fit start:

#### TypeScript

Serve di factory instead of wiring one old connection by hand. Complete `src/index.ts`:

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

Create one Program.cs file wey get dis content:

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

Your complete main application class suppose look like dis:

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

Di final code for di Rust server suppose look like dis:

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

### -7- Test di server

Start di server with dis command:

#### TypeScript

Build am before you connect client:

```sh
npm run build
```

`npm start` dey wait for JSON-RPC for stdin. Di client or Inspector dey normally launch dis process by itself.

#### Python

```sh
mcp run server.py
```

Di server dey wait for client through stdio. Stop am with Ctrl+C before you start
Inspector, wey dey launch its own server process.

#### .NET

From di project directory:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Run dis commands to format and run di server:

```sh
cargo fmt
cargo run
```

### -8- Run am with Inspector

Inspector na one useful tool wey fit start your server and let you interact with am so you fit test say e dey work. Make we start am:

> [!NOTE]
> e fit look different for di "command" field because e get di command to run server with your own runtime/

#### TypeScript

Run Inspector 2.18.0 with modern discovery turned on:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Select protocol era **modern** for di Inspector UI too. Client must pin `2026-07-28`; di SDK client default na legacy.

#### Python

From di directory wey get `server.py`, start Inspector wey you pin:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

If you dey use tool or IDE wey let you configure commands and arguments to run scripts, 
make sure say you set `python` for di `Command` field and `server.py` as `Arguments`. Dis go make sure say di script run well.

#### .NET

From di project directory:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Make sure say your calculator server dey run, then start Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

For di Inspector web interface:

1. Select "Streamable HTTP" as di transport type
2. Set di URL to: `http://127.0.0.1:8080/mcp`
3. Click "Connect"

Dis older Inspector 0.10.2 screenshot show one tool result. E
show di deprecated HTTP+SSE transport, no be di current Java setup wey dey above.

![Inspector 0.10.2 wey dey show divide result through legacy HTTP+SSE.](../../../../translated_images/pcm/tool.163d33e3ee307e20.webp)

Next, interact with di server.

Di next two screenshots show Inspector 0.8.0 with another stdio server.
Dem only show connection status, no be di Java configuration or di
current Inspector layout.

![Inspector 0.8.0 wey dey show disconnected stdio server and one Connect button.](../../../../translated_images/pcm/connect.141db0b2bd05f096.webp)

1. Connect to di server. Di old screenshot wey dey below show di green
   **Connected** indicator.

   ![Inspector 0.8.0 wey dey show connected stdio server and green Connected indicator.](../../../../translated_images/pcm/connected.73d1e042c24075d3.webp)

1. Select **Tools**, to list di tools, select `add`, and fill di parameter values.

   Di old stdio screenshot wey dey below show one `add` result:

   ![Inspector 0.8.0 wey dey show add inputs 7 and 9 and di result 16.](../../../../translated_images/pcm/ran-tool.a5a6ee878c1369ec.webp)

Congratulations, you don create and run your first server!

#### Rust

To run di Rust server with MCP Inspector CLI, use dis command:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Official SDKs

MCP get official SDKs for plenty programming languages:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoft dey maintain am together with di team
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Spring AI dey maintain am together with di team
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - Di official TypeScript implementation
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - Di official Python implementation
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - Di official Kotlin implementation
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AI dey maintain am together with di team
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - Di official Rust implementation

## Main points

- E easy to set up MCP development environment with SDKs for different languages
- To build MCP servers, you need create and register tools with clear schemas
- Testing and debugging dey important so MCP implementations go work well

## Check wetin you don understand

Wetin dey happen when client call server tool? Di server dey run di tool
handler and return di result to di client. Handler wey safe must validate
its inputs.

## Samples

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../../../../03-GettingStarted/samples/python)
- [Rust Calculator](../../../../03-GettingStarted/samples/rust)

## Assignment

Create one simple MCP server with any tool wey you choose:

1. Implement di tool with di language wey you prefer (.NET, Java, Python, TypeScript, or Rust).
2. Define input parameters and return values.
3. Run di Inspector tool to make sure say di server dey work as expected.
4. Test di implementation with different inputs.

## Solution

[Solution](./solution/README.md)

## Extra Resources

- [Build Agents with Model Context Protocol on Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Wetin dey next

Next: [Getting Started with MCP Clients](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->