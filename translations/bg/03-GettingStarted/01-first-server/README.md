# Първи стъпки с MCP

Този урок е за [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ниво:** Начинаещо. **Ориентировъчно време:** 45–90 минути, без времето за настройка.
**Предварителни знания:** [основни понятия](../../01-CoreConcepts/README.md) и основни познания по
програмиране на избрания от вас език.

**Път:** [Предишен: Основни понятия](../../01-CoreConcepts/README.md) |
[Следващ: Създаване на клиент](../02-client/README.md).

Добре дошли в първите си стъпки с Model Context Protocol (MCP)! Независимо дали тепърва се запознавате с MCP, или искате да задълбочите познанията си, това ръководство ще ви преведе през основните стъпки за настройка и разработка. Ще разберете как MCP осигурява безпроблемна интеграция между модели с изкуствен интелект и приложения и ще научите как бързо да подготвите средата си за създаване и тестване на решения, базирани на MCP.

> Накратко; ако създавате приложения с изкуствен интелект, знаете, че можете да добавяте инструменти и други ресурси към своя LLM (голям езиков модел), за да направите LLM по-информиран. Ако обаче поставите тези инструменти и ресурси на сървър, приложението и възможностите на сървъра могат да се използват от всеки клиент, със/или без LLM.

## Общ преглед

Този урок ще ви преведе през създаването и тестването на базов MCP сървър. В
следващия урок ще представим клиент, който се свързва с него.

Model Context Protocol (MCP) е отворен протокол, който стандартизира начина, по който приложенията предоставят контекст на LLM. Мислете за MCP като за USB-C порт за приложения с изкуствен интелект — той предоставя стандартизиран начин за свързване на модели с изкуствен интелект към различни източници на данни и инструменти.

## Цели на обучението

В края на този урок ще можете да:

- Настройвате среди за разработка на MCP на C#, Java, Python, TypeScript и Rust
- Създавате локален MCP сървър с инструменти и ресурси за конкретния език
- Тествате сървъра и отстранявате често срещани проблеми с настройката

## Настройване на средата за MCP

Преди да започнете работа с MCP, е важно да подготвите средата си за разработка и да разберете основния работен процес. В този раздел ще ви преведем през първоначалните стъпки за настройка, за да започнете безпроблемно работа с MCP.

### Предварителни изисквания

Преди да се захванете с разработка на MCP, уверете се, че разполагате със следното:

- **Среда за разработка**: За избрания от вас език (C#, Java, Python, TypeScript или Rust)
- **IDE/редактор**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm или друг съвременен редактор на код
- **Мениджъри на пакети**: NuGet, Maven/Gradle, pip, npm/yarn или Cargo
- **API ключове**: Не са необходими за локалния сървър. Примерите, които извикват услуга с изкуствен
  интелект, може да изискват ключ; никога не го добавяйте в системата за контрол на версиите.

## Основна структура на MCP сървър

MCP сървърът обикновено включва:

- **Конфигурация на сървъра**: Настройка на порт, удостоверяване и други параметри
- **Ресурси**: Данни и контекст, достъпни за LLM
- **Инструменти**: Функционалност, която моделите могат да извикват
- **Промптове**: Шаблони за генериране или структуриране на текст

В упражнението ще създадете сървър, регистрирате инструмент и ще го стартирате, за да
обработва заявки. Примерът на TypeScript регистрира също ресурс за поздрави
и промпт за преглед на код.

### Как изглеждат една заявка и един отговор

SDK изгражда вместо вас обвивката JSON-RPC, но е полезно да разпознавате структурата ѝ,
когато преглеждате журнали или трасета в Inspector. Ето една `tools/call` заявка за
`add` инструмента, който ще създадете, и след това резултата му. Структурата съответства на
споделения [транскрипт на обмена](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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
| `jsonrpc`, `id` | Обвивка JSON-RPC 2.0. Отговорът повтаря заявката `id` , за да може клиентът да съпостави двете. При повторен опит се използва нова `id`. |
| `method`, `params.name`, `params.arguments` | Какво да направите: извикайте инструмента `add` с тези аргументи. |
| `_meta` › `protocolVersion` | Задължително във всяка заявка. Сървърът отговаря `-32022` ако не поддържа версията. |
| `_meta` › `clientCapabilities` | Задължително във всяка заявка, дори когато е празно. Сървърите НЕ ТРЯБВА да извеждат възможностите от предишни заявки. |
| `_meta` › `clientInfo` | Незадължително. Клиентите ТРЯБВА да го изпращат. Информацията се съобщава от самия клиент и не се проверява, затова сървърите НЕ ТРЯБВА да я използват при вземане на решения за сигурността. Данните за удостоверяване се предават чрез транспортния механизъм, например HTTP `Authorization` заглавката, а не тук. |
| `result.resultType` | Задължително в резултатите от 2026-07-28. `complete` означава, че това е окончателният отговор. |
| `result.content` | Резултатът от инструмента. Неуспешното извикване на инструмент пак е резултат, със `isError: true`. |
| `result._meta` › `serverInfo` | Незадължително. Сървърите ТРЯБВА да го изпращат; то се съобщава от самия сървър, подобно на `clientInfo`. |

Няма `initialize` ръкостискане преди тази заявка и няма идентификатор на сесия: всяка
заявка съдържа собствена версия и възможности. При HTTP същите стойности
се дублират и в заглавките `Mcp-Method`, `Mcp-Name`, както и в заглавките `MCP-Protocol-Version`
, с които ще се запознаете в [HTTP поточно предаване](../06-http-streaming/README.md).
За пълния списък с полета за всяка заявка вижте
[Общи полета: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Тестване и отстраняване на грешки

Преди да започнете тестването на MCP сървъра си, е важно да разберете кои инструменти са налични и кои са най-добрите практики за отстраняване на грешки. Ефективното тестване гарантира, че сървърът ви се държи според очакванията, и ви помага бързо да откривате и решавате проблеми. В следващия раздел са описани препоръчителни подходи за проверка на MCP имплементацията ви.

MCP предоставя инструменти за тестване и отстраняване на грешки в сървърите ви:

- **Инструмент Inspector**, този графичен интерфейс ви позволява да се свържете със сървъра си и да тествате инструментите, промптовете и ресурсите му.
- **curl**, можете също да се свържете със сървъра чрез инструмент от командния ред, като curl, или друг клиент, който може да създава и изпълнява HTTP команди.

### Използване на MCP Inspector

Инструментът [MCP Inspector](https://github.com/modelcontextprotocol/inspector) е инструмент за визуално тестване, който ви помага да:

1. **Откривате възможностите на сървъра**: Откривате автоматично наличните ресурси, инструменти и промптове
2. **Тествате изпълнението на инструменти**: Изпробвате различни параметри и виждате отговорите в реално време
3. **Преглеждате метаданните на сървъра**: Проверявате информацията за сървъра, схемите и конфигурациите

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Изпълнете това от готовото [решение на TypeScript](./solution/typescript/README.md).
Изберете в Inspector съвременната ера на протокола, след което се свържете със сървъра и
изведете списъка с инструментите му. Ако версия 2.18.0 не е налична във вашия npm регистър, вижте
урока за [Inspector](../13-mcp-inspector/README.md#installation) за
алтернативата с официалната версия.

Тази стара екранна снимка на Inspector 0.8.0 показва свързан stdio сървър:
зеленият индикатор **Connected** е видим. Изгледът и разделите му не са
представителни за Inspector 2.18.0.

![Inspector 0.8.0, показващ свързан stdio сървър и зелен индикатор Connected.](../../../../translated_images/bg/connected.73d1e042c24075d3.webp)

## Често срещани проблеми с настройката и решения

| Проблем | Възможно решение |
|-------|-------------------|
| Връзката е отказана | Проверете дали сървърът работи и дали портът е правилен |
| Грешки при изпълнение на инструменти | Прегледайте проверката на параметрите и обработката на грешки |
| Неуспешно удостоверяване | Проверете API ключовете и разрешенията |
| Грешки при проверка на схемата | Уверете се, че параметрите съответстват на зададената схема |
| Сървърът не стартира | Проверете за конфликти на портове или липсващи зависимости |
| Грешки CORS | Конфигурирайте правилните CORS заглавки за заявки от различни източници |
| Проблеми с удостоверяването | Проверете валидността на токена и разрешенията |

## Локална разработка

При локална разработка клиентът може да стартира сървър като подпроцес и да
обменя съобщения чрез стандартните потоци за вход и изход (stdio). Решението на
[TypeScript](./solution/typescript/README.md) обяснява как да го създадете
и стартирате. То очаква MCP съобщения на stdin и не отваря HTTP порт;
не се опитвайте да се свържете с него чрез URL адрес в браузър.

## Създаване на първия ви MCP сървър

Разгледахме [основните понятия](../../01-CoreConcepts/README.md) в предишния урок; сега е време да приложите наученото на практика.

### Какво може да прави сървърът

Преди да започнем да пишем код, нека си припомним какво може да прави сървърът:

Например MCP сървърът може да:

- Осъществява достъп до локални файлове и бази данни
- Свързва се с отдалечени API
- Извършва изчисления
- Интегрира се с други инструменти и услуги
- Предоставя потребителски интерфейс за взаимодействие

Чудесно, след като вече знаем какво можем да направим, нека започнем да пишем код.

## Упражнение: Създаване на сървър

Изберете един език и следвайте съответния раздел във всяка стъпка. За да създадете сървър:

- Инсталирайте MCP SDK.
- Създайте проект и настройте структурата му.
- Напишете кода на сървъра.
- Тествайте сървъра.

### -1- Създаване на проект

#### TypeScript

Използвайте включеното в хранилището [решение на TypeScript](solution/typescript/README.md)или създайте нов проект с ES модул:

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

За Java създайте проект Spring Boot:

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

Разархивирайте zip файла:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Добавете следната пълна конфигурация към файла *pom.xml* :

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

Включеният в хранилището пример използва Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 и Java 25. Не са необходими хранилища за snapshot или milestone версии.

Изберете самостоятелния съвременен протокол, който се предоставя на адрес `/mcp`, във
*src/main/resources/application.properties*. Не разчитайте на транспортен механизъм по
подразбиране и не използвайте вместо него стария режим Streamable HTTP, базиран на сесии:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

За локалния HTTP сървър копирайте включения в хранилището файл
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
в същия път на пакета във вашия проект. Той проверява заглавките Host и Origin
за достъп до loopback адреси. Сървърът е локален пример, а не защитено
внедряване от разстояние.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Добавяне на зависимости

След като вече сте създали проекта си, нека добавим зависимостите:

#### TypeScript

Използвайте Node.js 26.14.0 LTS. Инсталирайте разделения SDK, а не стария монолитен пакет:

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

В macOS или Linux активирайте средата с командата `source venv/bin/activate`
вместо това.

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

### -3- Създаване на файловете на проекта

#### TypeScript

Пакетът [с решението](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) съдържа възпроизводим lockfile и скриптове за изграждане. Използвайте неговия `tsconfig.json`, създайте `src/index.ts`и изградете с `npm run build`.

#### Python

Създайте файл с име *server.py* в редактора си.

#### .NET

Инсталирайте необходимите NuGet пакети (в този урок се използва .NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

При проекти Java Spring Boot структурата на проекта се създава автоматично.

#### Rust

При Rust файлът *src/main.rs* се създава по подразбиране, когато изпълните `cargo init`. Отворете файла и изтрийте кода по подразбиране.

### -4- Създаване на кода на сървъра

#### TypeScript

Импортирайте съвременния сървър и входната точка за предоставянето му. Поставете регистрациите във фабрика; входната точка добавя откриване, метаданни за всяка заявка и полета за резултатите на ниво протокол.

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

За Java създайте основните компоненти на сървъра. Първо променете основния клас на приложението:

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

Създайте услугата за калкулатора *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Незадължителни диагностични компоненти за Java</summary>

Тези допълнения не защитават сървъра
за продукционна среда; за внедряване от разстояние са необходими допълнителни мерки за контрол.

Създайте конфигурация при стартиране *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Създайте контролер за състоянието *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Създайте обработчик на изключения *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Създайте персонализиран банер *src/main/resources/banner.txt*:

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

Добавете следния код в началото на файла *src/main.rs* Този файл импортира необходимите библиотеки и модули за вашия MCP сървър.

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

Сървърът за калкулатор ще бъде прост и ще може да събира две числа. Нека създадем структура, която да представя заявката към калкулатора.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

След това създайте структура, която да представя сървъра за калкулатор. Тя ще съдържа маршрутизатора на инструментите, използван за регистрирането им.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Сега можем да реализираме `Calculator` структурата, за да създадем нов екземпляр на сървъра, и да реализираме обработчика на сървъра, който предоставя информация за него.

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

Накрая трябва да реализираме основната функция, която стартира сървъра. Тя ще създаде екземпляр на структурата `Calculator` и ще го обслужва чрез стандартния вход/и изход.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Сървърът вече е настроен да предоставя основна информация за себе си. След това ще добавим инструмент за събиране.

### -5- Добавяне на инструмент и ресурс

Добавете инструмент и ресурс, като включите следния код:

#### TypeScript

Във фабриката регистрирайте инструмент с пълна схема и шаблон за ресурс:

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

Резултатите от инструментите съдържат `content`; резултатите от ресурсите съдържат `contents`. SDK добавя `resultType: "complete"` на границата на протокола.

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

В предходния код направихме следното:

- Дефинирахме инструмент `add` който приема параметри `a` и `b`, като и двете са цели числа.
- Създадохме ресурс, наречен `greeting` който приема параметър `name`.

#### .NET

Добавете това във файла Program.cs:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Инструментите вече бяха създадени в предходната стъпка.

#### Rust

Добавете нов инструмент в блока `impl Calculator` :

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Окончателен код

Нека добавим останалия код, необходим за стартирането на сървъра:

#### TypeScript

Стартирайте фабриката, вместо да свързвате ръчно остаряла връзка. Завършете `src/index.ts`:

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

Създайте файл Program.cs със следното съдържание:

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

Пълният код на основния ви клас трябва да изглежда така:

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

Окончателният код за сървъра на Rust трябва да изглежда така:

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

### -7- Тестване на сървъра

Стартирайте сървъра със следната команда:

#### TypeScript

Компилирайте проекта, преди да се свържете с клиент:

```sh
npm run build
```

`npm start` чака JSON-RPC през stdin. Клиентът или Inspector обикновено стартира този процес вместо вас.

#### Python

```sh
mcp run server.py
```

Сървърът чака клиент през stdio. Спрете го с Ctrl+C, преди да стартирате
Inspector, който стартира собствен процес на сървъра.

#### .NET

От директорията на проекта:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Изпълнете следните команди, за да форматирате и стартирате сървъра:

```sh
cargo fmt
cargo run
```

### -8- Използване с Inspector

Inspector е чудесен инструмент, който може да стартира сървъра ви и ви позволява да взаимодействате с него, за да проверите дали работи. Нека го стартираме:

> [!NOTE]
> Полето „command“ може да изглежда различно, тъй като съдържа командата за стартиране на сървър с конкретната среда за изпълнение, която използвате./

#### TypeScript

Стартирайте Inspector 2.18.0 с активирано съвременно откриване:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Изберете поколение на протокола **modern** и в потребителския интерфейс на Inspector. Клиентът трябва да фиксира `2026-07-28`; клиентският SDK по подразбиране използва остарелия режим.

#### Python

От директорията, съдържаща `server.py`, стартирайте фиксираната версия на Inspector:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Ако използвате инструмент или IDE, който ви позволява да конфигурирате команди и аргументи за изпълнение на скриптове, 
не забравяйте да зададете `python` в `Command` полето и `server.py` като `Arguments`. Така ще гарантирате, че скриптът ще се изпълни правилно.

#### .NET

От директорията на проекта:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Уверете се, че сървърът за калкулатор работи, след което стартирайте Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

В уеб интерфейса на Inspector:

1. Изберете „Streamable HTTP“ като тип на транспорта
2. Задайте URL адреса на: `http://127.0.0.1:8080/mcp`
3. Щракнете върху „Connect“

Следващата екранна снимка от по-старата версия Inspector 0.10.2 показва резултат от инструмент. Тя
показва остарелия транспорт HTTP+SSE, а не актуалната конфигурация на Java по-горе.

![Inspector 0.10.2, показващ резултат от деление през остарелия HTTP+SSE.](../../../../translated_images/bg/tool.163d33e3ee307e20.webp)

След това взаимодействайте със сървъра.

Следващите две екранни снимки показват Inspector 0.8.0 с друг сървър, използващ stdio.
Те показват само състоянието на връзката, а не конфигурацията на Java или
актуалния изглед на Inspector.

![Inspector 0.8.0, показващ прекъсната връзка със сървър, използващ stdio, и бутон Connect.](../../../../translated_images/bg/connect.141db0b2bd05f096.webp)

1. Свържете се със сървъра. По-старата екранна снимка по-долу показва зеления индикатор
   **Свързан** .

   ![Inspector 0.8.0, показващ свързан сървър, използващ stdio, и зелен индикатор „Свързан“.](../../../../translated_images/bg/connected.73d1e042c24075d3.webp)

1. Изберете **Инструменти**, за да покажете списъка с инструменти, изберете `add`и попълнете стойностите на параметрите.

   По-старата екранна снимка на stdio по-долу показва резултат от `add` :

   ![Inspector 0.8.0, показващ входни стойности 7 и 9 за събиране и резултат 16.](../../../../translated_images/bg/ran-tool.a5a6ee878c1369ec.webp)

Поздравления, успяхте да създадете и стартирате първия си сървър!

#### Rust

За да стартирате сървъра на Rust с интерфейса за команден ред на MCP Inspector, използвайте следната команда:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Официални SDK пакети

MCP предоставя официални SDK пакети за няколко езика:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) – Поддържа се в сътрудничество с Microsoft
- [SDK за Java](https://github.com/modelcontextprotocol/java-sdk) – Поддържа се в сътрудничество със Spring AI
- [SDK за TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) – Официалната реализация за TypeScript
- [SDK за Python](https://github.com/modelcontextprotocol/python-sdk) – Официалната реализация за Python
- [SDK за Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) – Официалната реализация за Kotlin
- [SDK за Swift](https://github.com/modelcontextprotocol/swift-sdk) – Поддържа се в сътрудничество с Loopwork AI
- [SDK за Rust](https://github.com/modelcontextprotocol/rust-sdk) – Официалната реализация за Rust

## Основни изводи

- Настройването на среда за разработка с MCP е лесно благодарение на езиково специфичните SDK пакети
- Създаването на MCP сървъри включва създаване и регистриране на инструменти с ясни схеми
- Тестването и отстраняването на грешки са от съществено значение за надеждните реализации на MCP

## Проверете знанията си

Какво се случва, когато клиент извика инструмент на сървър? Сървърът изпълнява обработчика на инструмента
и връща резултата му на клиента. Безопасният обработчик трябва да валидира
входните данни.

## Примерни реализации

- [Калкулатор на Java](../samples/java/calculator/README.md)
- [Калкулатор на .NET](../../../../03-GettingStarted/samples/csharp)
- [Калкулатор на JavaScript](../samples/javascript/README.md)
- [Калкулатор на TypeScript](../samples/typescript/README.md)
- [Калкулатор на Python](../../../../03-GettingStarted/samples/python)
- [Калкулатор на Rust](../../../../03-GettingStarted/samples/rust)

## Задание

Създайте прост MCP сървър с инструмент по ваш избор:

1. Реализирайте инструмента на предпочитания от вас език (.NET, Java, Python, TypeScript или Rust).
2. Дефинирайте входните параметри и върнатите стойности.
3. Стартирайте инструмента Inspector, за да се уверите, че сървърът работи според очакванията.
4. Тествайте реализацията с различни входни данни.

## Решение

[Решение](./solution/README.md)

## Допълнителни ресурси

- [Създаване на агенти с Model Context Protocol в Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Какво следва

Следващо: [Първи стъпки с MCP клиентите](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->