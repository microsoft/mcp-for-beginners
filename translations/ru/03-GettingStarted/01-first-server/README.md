# Начало работы с MCP

В этом уроке рассматривается [спецификация MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Уровень:** Начальный. **Примерная продолжительность:** 45–90 минут без учёта настройки.
**Предварительные знания:** [Основные понятия](../../01-CoreConcepts/README.md) и базовые знания
программирования на выбранном вами языке.

**Путь обучения:** [Предыдущий урок: Основные понятия](../../01-CoreConcepts/README.md) |
[Следующий урок: Создание клиента](../02-client/README.md).

Добро пожаловать в мир Model Context Protocol (MCP)! Если вы только знакомитесь с MCP или хотите углубить свои знания, это руководство проведёт вас через основные этапы настройки и разработки. Вы узнаете, как MCP обеспечивает простую интеграцию моделей ИИ с приложениями, а также как быстро подготовить среду для создания и тестирования решений на базе MCP.

> Кратко: если вы создаёте приложения с ИИ, то знаете, что можете добавлять инструменты и другие ресурсы к своей LLM (большой языковой модели), чтобы сделать её более осведомлённой. Но если разместить эти инструменты и ресурсы на сервере, возможности приложения и сервера смогут использовать любые клиенты/без LLM.

## Обзор

В этом уроке вы создадите и протестируете базовый сервер MCP. В
следующем уроке мы познакомим вас с подключающимся к нему клиентом.

Model Context Protocol (MCP) — это открытый протокол, который стандартизирует способы предоставления приложениями контекста для LLM. Представьте MCP как порт USB-C для приложений с ИИ: он обеспечивает стандартизированный способ подключения моделей ИИ к различным источникам данных и инструментам.

## Цели обучения

К концу этого урока вы научитесь:

- Настраивать среды разработки MCP для C#, Java, Python, TypeScript и Rust
- Создавать локальный сервер MCP с инструментами и ресурсами для выбранного языка
- Тестировать сервер и устранять распространённые проблемы настройки

## Настройка среды MCP

Прежде чем приступать к работе с MCP, важно подготовить среду разработки и понять общий процесс. В этом разделе описаны начальные этапы настройки, которые помогут вам без затруднений начать работу с MCP.

### Предварительные требования

Прежде чем приступать к разработке на MCP, убедитесь, что у вас есть:

- **Среда разработки**: Для выбранного вами языка (C#, Java, Python, TypeScript или Rust)
- **IDE/Редактор**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm или любой современный редактор кода
- **Менеджеры пакетов**: NuGet, Maven/Gradle, pip, npm/yarn или Cargo
- **Ключи API**: Для локального сервера не нужны. Для примеров, вызывающих службу ИИ,
  может потребоваться ключ; никогда не добавляйте его в систему контроля версий.

## Базовая структура сервера MCP

Сервер MCP обычно включает:

- **Конфигурацию сервера**: Настройку порта, аутентификации и других параметров
- **Ресурсы**: Данные и контекст, доступные LLM
- **Инструменты**: Функции, вызываемые моделями
- **Промпты**: Шаблоны для создания текста или задания его структуры

В упражнении вы создадите сервер, зарегистрируете инструмент и запустите его для
обработки запросов. В примере TypeScript также регистрируются ресурс с приветствием
и промпт для проверки кода.

### Как выглядит один запрос и ответ

SDK формирует оболочку JSON-RPC за вас, но полезно понимать её устройство,
когда вы просматриваете журналы или трассировки Inspector. Вот `tools/call` запрос к
`add` инструменту, который вы создадите, и следующий за ним результат. Формат соответствует
общей [транскрипции обмена по протоколу](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Поле | Значение |
| --- | --- |
| `jsonrpc`, `id` | Обрамление JSON-RPC 2.0. Ответ повторяет идентификатор запроса, `id` чтобы клиент мог сопоставить их. При повторной попытке используется новый идентификатор `id`. |
| `method`, `params.name`, `params.arguments` | Действие: вызовите инструмент `add` с этими аргументами. |
| `_meta` › `protocolVersion` | Обязателен для каждого запроса. Если сервер не поддерживает версию, он отвечает `-32022` сообщением об ошибке. |
| `_meta` › `clientCapabilities` | Обязателен для каждого запроса, даже если он пуст. Серверы НЕ ДОЛЖНЫ определять возможности по предыдущим запросам. |
| `_meta` › `clientInfo` | Необязателен. Клиентам СЛЕДУЕТ передавать его. Он указывается самим клиентом и не проверяется, поэтому серверам НЕ СЛЕДУЕТ использовать его для принятия решений, связанных с безопасностью. Учётные данные передаются в транспортном заголовке, например HTTP `Authorization` , а не здесь. |
| `result.resultType` | Обязателен в результатах версии 2026-07-28. `complete` означает, что это окончательный ответ. |
| `result.content` | Вывод инструмента. Даже неудачный вызов инструмента возвращает результат с `isError: true`. |
| `result._meta` › `serverInfo` | Необязательно. Серверу СЛЕДУЕТ передавать его; как и `clientInfo`. |

Здесь нет `initialize` рукопожатия до этого запроса и нет идентификатора сеанса: каждый
запрос содержит собственные версию и возможности. При работе через HTTP те же значения
также дублируются в `Mcp-Method`, `Mcp-Name`и заголовках `MCP-Protocol-Version`
, с которыми вы познакомитесь в разделе [Потоковая передача по HTTP](../06-http-streaming/README.md).
Полный список полей для каждого запроса см. в разделе
[Общие поля: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Тестирование и отладка

Прежде чем начать тестирование сервера MCP, важно узнать о доступных инструментах и рекомендациях по отладке. Эффективное тестирование помогает убедиться, что сервер работает ожидаемым образом, а также быстро выявлять и устранять проблемы. В следующем разделе описаны рекомендуемые способы проверки реализации MCP.

В MCP предусмотрены инструменты для тестирования серверов и отладки:

- **Инструмент Inspector**, этот графический интерфейс позволяет подключиться к серверу и тестировать его инструменты, промпты и ресурсы.
- **curl**, к серверу также можно подключиться с помощью командной строки, например curl, или других клиентов, способных формировать и выполнять HTTP-запросы.

### Использование MCP Inspector

Средство [MCP Inspector](https://github.com/modelcontextprotocol/inspector) представляет собой визуальный инструмент тестирования, который помогает:

1. **Обнаруживать возможности сервера**: Автоматически находить доступные ресурсы, инструменты и промпты
2. **Тестировать выполнение инструментов**: Проверять различные параметры и просматривать ответы в реальном времени
3. **Просматривать метаданные сервера**: Изучать сведения о сервере, схемы и конфигурации

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Запустите эту команду из собранного [решения на TypeScript](./solution/typescript/README.md).
Выберите в Inspector современную эру протокола, затем подключитесь к серверу и
выведите список его инструментов. Если версия 2.18.0 недоступна в вашем реестре npm, см.
урок [по Inspector](../13-mcp-inspector/README.md#installation) с альтернативой для
официального выпуска.

На этом старом снимке Inspector 0.8.0 показан подключённый сервер stdio:
виден зелёный индикатор **Connected** . Его интерфейс и вкладки не являются
образцом для Inspector 2.18.0.

![Inspector 0.8.0 с подключённым сервером stdio и зелёным индикатором Connected.](../../../../translated_images/ru/connected.73d1e042c24075d3.webp)

## Распространённые проблемы настройки и их решения

| Проблема | Возможное решение |
|-------|-------------------|
| Отказано в подключении | Убедитесь, что сервер запущен и указан правильный порт |
| Ошибки выполнения инструмента | Проверьте проверку параметров и обработку ошибок |
| Сбои аутентификации | Проверьте ключи API и разрешения |
| Ошибки проверки схемы | Убедитесь, что параметры соответствуют заданной схеме |
| Сервер не запускается | Проверьте, не конфликтуют ли порты и установлены ли все зависимости |
| Ошибки CORS | Настройте правильные заголовки CORS для междоменных запросов |
| Проблемы аутентификации | Проверьте срок действия токена и разрешения |

## Локальная разработка

При локальной разработке клиент может запустить сервер как дочерний процесс и
обмениваться сообщениями через стандартные потоки ввода и вывода (stdio). В
[решении на TypeScript](./solution/typescript/README.md) объясняется, как его собрать
и запустить. Он ожидает сообщения MCP через stdin и не открывает порт HTTP;
не пытайтесь подключаться к нему через URL в браузере.

## Создание первого сервера MCP

Мы рассмотрели [основные понятия](../../01-CoreConcepts/README.md) в предыдущем уроке; теперь применим эти знания на практике.

### Возможности сервера

Прежде чем писать код, давайте вспомним, что может делать сервер:

Например, сервер MCP может:

- Получать доступ к локальным файлам и базам данных
- Подключаться к удалённым API
- Выполнять вычисления
- Интегрироваться с другими инструментами и службами
- Предоставлять пользовательский интерфейс для взаимодействия

Отлично, теперь, когда мы знаем, что сервер может делать, давайте начнём писать код.

## Упражнение: создание сервера

Выберите язык и выполняйте соответствующие инструкции на каждом этапе. Чтобы создать сервер:

- Установите SDK MCP.
- Создайте проект и настройте его структуру.
- Напишите код сервера.
- Протестируйте сервер.

### -1- Создание проекта

#### TypeScript

Используйте включённое в репозиторий [решение на TypeScript](solution/typescript/README.md)или создайте новый проект ES-модуля:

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

Для Java создайте проект Spring Boot:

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

Распакуйте zip-файл:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Добавьте следующую полную конфигурацию в файл *pom.xml* :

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

Включённый в репозиторий пример использует Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 и Java 25. Репозитории для snapshot- и milestone-версий не требуются.

Выберите самодостаточный современный протокол, доступный по адресу `/mcp`, в
*src/main/resources/application.properties*. Не полагайтесь на транспорт по
умолчанию и не подменяйте его устаревшим режимом Streamable HTTP на основе сеансов:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Для локального HTTP-сервера скопируйте включённый в репозиторий файл
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
в тот же путь пакета в проекте. Он проверяет заголовки Host и Origin
для доступа через loopback. Сервер предназначен для локального примера, а не для
защищённого удалённого развёртывания.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Добавление зависимостей

Теперь, когда проект создан, добавим зависимости:

#### TypeScript

Используйте Node.js 26.14.0 LTS. Установите разделённый SDK, а не устаревший монолитный пакет:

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

В macOS или Linux активируйте среду командой `source venv/bin/activate`
вместо этого.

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

### -3- Создание файлов проекта

#### TypeScript

Пакет [решения](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) содержит воспроизводимый lock-файл и сценарии сборки. Используйте его `tsconfig.json`, создайте `src/index.ts`и выполните сборку с помощью `npm run build`.

#### Python

Создайте в редакторе файл с именем *server.py* .

#### .NET

Установите необходимые пакеты NuGet (в этом уроке используется SDK .NET 10):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

В проектах Java Spring Boot структура проекта создаётся автоматически.

#### Rust

В Rust файл *src/main.rs* создаётся по умолчанию при запуске `cargo init`. Откройте файл и удалите код по умолчанию.

### -4- Создание кода сервера

#### TypeScript

Импортируйте современный сервер и точку входа для его запуска. Размещайте регистрации в фабричной функции; точка входа для запуска добавляет обнаружение, метаданные для каждого запроса и поля результата протокола.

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

Для Java создайте основные компоненты сервера. Сначала измените главный класс приложения:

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

Создайте службу калькулятора *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Необязательные диагностические компоненты Java</summary>

Эти дополнения не обеспечивают защиту сервера
для эксплуатации в рабочей среде; для удалённого развёртывания нужны дополнительные меры контроля.

Создайте конфигурацию запуска *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Создайте контроллер проверки работоспособности *src/main/java/com/mcp/sample/server/controller/HealthController.java/Создайте обработчик исключений*:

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

src *main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java/Создайте собственный баннер*:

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

src *main/resources/banner.txt/banner.txt*:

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

Добавьте следующий код в начало файла *src/main.rs* . Он импортирует необходимые библиотеки и модули для вашего MCP-сервера.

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

Сервер калькулятора будет простым: он сможет складывать два числа. Создадим структуру для представления запроса к калькулятору.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Затем создайте структуру для представления сервера калькулятора. В этой структуре будет храниться маршрутизатор инструментов, используемый для их регистрации.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Теперь мы можем реализовать `Calculator` структуру, чтобы создать новый экземпляр сервера, и реализовать обработчик сервера, предоставляющий сведения о сервере.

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

Наконец, нужно реализовать главную функцию для запуска сервера. Эта функция создаст экземпляр `Calculator` структуры и будет обслуживать его через стандартные потоки ввода/и вывода.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Теперь сервер настроен на предоставление основных сведений о себе. Далее мы добавим инструмент для выполнения сложения.

### -5- Добавление инструмента и ресурса

Добавьте инструмент и ресурс, включив следующий код:

#### TypeScript

Внутри фабрики зарегистрируйте инструмент с полной схемой и шаблон ресурса:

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

Результаты вызова инструмента содержат `content`; результаты ресурса содержат `contents`. SDK добавляет `resultType: "complete"` на границе передачи данных.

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

В приведённом выше коде мы:

- Определили инструмент `add` с параметрами `a` и `b`, оба целочисленные.
- Создали ресурс с именем `greeting` с параметром `name`.

#### .NET

Добавьте это в файл Program.cs:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Инструменты уже созданы на предыдущем шаге.

#### Rust

Добавьте новый инструмент внутрь блока `impl Calculator` :

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Итоговый код

Добавим последний необходимый код, чтобы запустить сервер:

#### TypeScript

Обслуживайте фабрику, а не настраивайте вручную устаревшее подключение. Завершите `src/index.ts`:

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

Создайте файл Program.cs со следующим содержимым:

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

Ваш полный класс приложения должен выглядеть так:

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

Итоговый код сервера Rust должен выглядеть так:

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

### -7- Тестирование сервера

Запустите сервер следующей командой:

#### TypeScript

Соберите проект перед подключением клиента:

```sh
npm run build
```

`npm start` ожидает JSON-RPC через stdin. Обычно клиент или Inspector запускает этот процесс самостоятельно.

#### Python

```sh
mcp run server.py
```

Сервер ожидает подключения клиента через stdio. Остановите его с помощью Ctrl+C, прежде чем запускать
Inspector, который запустит собственный процесс сервера.

#### .NET

Из каталога проекта:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Выполните следующие команды, чтобы отформатировать код и запустить сервер:

```sh
cargo fmt
cargo run
```

### -8- Запуск с помощью Inspector

Inspector — отличный инструмент, который может запустить ваш сервер и позволяет взаимодействовать с ним, чтобы проверить его работу. Давайте запустим его:

> [!NOTE]
> Поле «command» может выглядеть иначе, поскольку в нём указана команда для запуска сервера с вашей конкретной средой выполнения/

#### TypeScript

Запустите Inspector 2.18.0 с включённым современным обнаружением:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Также выберите эпоху протокола **modern** в интерфейсе Inspector. Клиент должен явно указать `2026-07-28`; по умолчанию клиент SDK использует legacy.

#### Python

Из каталога, содержащего `server.py`, запустите закреплённую версию Inspector:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Если вы используете инструмент или IDE, позволяющие настроить команды и аргументы для запуска скриптов, 
обязательно укажите `python` в поле `Command` и `server.py` в качестве `Arguments`. Это обеспечит корректный запуск скрипта.

#### .NET

Из каталога проекта:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Убедитесь, что сервер калькулятора запущен, а затем запустите Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

В веб-интерфейсе Inspector:

1. Выберите «Streamable HTTP» в качестве типа транспорта
2. Укажите URL: `http://127.0.0.1:8080/mcp`
3. Нажмите «Connect»

На следующем снимке экрана старой версии Inspector 0.10.2 показан результат работы инструмента. На нём
показан устаревший транспорт HTTP+SSE, а не текущая настройка Java, приведённая выше.

![Inspector 0.10.2: результат деления через устаревший HTTP+SSE.](../../../../translated_images/ru/tool.163d33e3ee307e20.webp)

Затем взаимодействуйте с сервером.

На следующих двух снимках экрана показан Inspector 0.8.0 с другим сервером stdio.
Они иллюстрируют только состояние подключения, а не конфигурацию Java или
текущий интерфейс Inspector.

![Inspector 0.8.0: отключённый сервер stdio и кнопка Connect.](../../../../translated_images/ru/connect.141db0b2bd05f096.webp)

1. Подключитесь к серверу. На приведённом ниже снимке экрана старой версии показан зелёный индикатор
   **Connected** .

   ![Inspector 0.8.0: подключённый сервер stdio и зелёный индикатор Connected.](../../../../translated_images/ru/connected.73d1e042c24075d3.webp)

1. Выберите **Tools**, для просмотра списка инструментов, выберите `add`и укажите значения параметров.

   На приведённом ниже старом снимке экрана для stdio показан результат `add` :

   ![Inspector 0.8.0: входные значения для сложения — 7 и 9, результат — 16.](../../../../translated_images/ru/ran-tool.a5a6ee878c1369ec.webp)

Поздравляем, вы создали и запустили свой первый сервер!

#### Rust

Чтобы запустить сервер Rust с помощью CLI MCP Inspector, используйте следующую команду:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Официальные SDK

Для MCP доступны официальные SDK для нескольких языков:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) — поддерживается совместно с Microsoft
- [SDK для Java](https://github.com/modelcontextprotocol/java-sdk) — поддерживается совместно с Spring AI
- [SDK для TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) — официальная реализация на TypeScript
- [SDK для Python](https://github.com/modelcontextprotocol/python-sdk) — официальная реализация на Python
- [SDK для Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) — официальная реализация на Kotlin
- [SDK для Swift](https://github.com/modelcontextprotocol/swift-sdk) — поддерживается совместно с Loopwork AI
- [SDK для Rust](https://github.com/modelcontextprotocol/rust-sdk) — официальная реализация на Rust

## Ключевые выводы

- Настроить среду разработки MCP просто благодаря SDK для конкретных языков
- Создание серверов MCP включает разработку и регистрацию инструментов с чёткими схемами
- Тестирование и отладка необходимы для надёжной реализации MCP

## Проверьте, насколько вы усвоили материал

Что происходит, когда клиент вызывает инструмент сервера? Сервер запускает обработчик инструмента
и возвращает его результат клиенту. Безопасный обработчик должен проверять
входные данные.

## Примеры

- [Калькулятор на Java](../samples/java/calculator/README.md)
- [Калькулятор на .NET](../../../../03-GettingStarted/samples/csharp)
- [Калькулятор на JavaScript](../samples/javascript/README.md)
- [Калькулятор на TypeScript](../samples/typescript/README.md)
- [Калькулятор на Python](../../../../03-GettingStarted/samples/python)
- [Калькулятор на Rust](../../../../03-GettingStarted/samples/rust)

## Задание

Создайте простой MCP-сервер с инструментом на ваш выбор:

1. Реализуйте инструмент на предпочитаемом вами языке (.NET, Java, Python, TypeScript или Rust).
2. Определите входные параметры и возвращаемые значения.
3. Запустите инструмент Inspector, чтобы убедиться, что сервер работает как задумано.
4. Проверьте реализацию с различными входными данными.

## Решение

[Решение](./solution/README.md)

## Дополнительные ресурсы

- [Создание агентов с помощью Model Context Protocol в Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Что дальше

Далее: [Начало работы с клиентами MCP](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->