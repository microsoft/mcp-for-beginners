# Початок роботи з MCP

Цей урок стосується [специфікації MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Рівень:** Початковий. **Орієнтовний час:** 45–90 хвилин, без урахування налаштування.
**Попередні знання:** [Основні поняття](../../01-CoreConcepts/README.md) та базове
програмування обраною мовою.

**Маршрут:** [Попередній: Основні поняття](../../01-CoreConcepts/README.md) |
[Далі: Створення клієнта](../02-client/README.md).

Ласкаво просимо до перших кроків із Model Context Protocol (MCP)! Незалежно від того, чи ви тільки знайомитеся з MCP, чи хочете поглибити свої знання, цей посібник допоможе вам пройти основні етапи налаштування та розробки. Ви дізнаєтеся, як MCP забезпечує безперешкодну інтеграцію між моделями ШІ та застосунками, а також навчитеся швидко готувати середовище для створення й тестування рішень на базі MCP.

> Коротко: якщо ви створюєте застосунки зі ШІ, то знаєте, що до LLM можна додавати інструменти та інші ресурси (великої мовної моделі), щоб зробити LLM обізнанішою. Але якщо розмістити ці інструменти й ресурси на сервері, можливостями застосунку та сервера зможе користуватися будь-який клієнт/як із LLM, так і без неї.

## Огляд

У цьому уроці ви створите й протестуєте базовий сервер MCP. У
наступному уроці ми представимо клієнт, який під’єднується до нього.

Model Context Protocol (MCP) — це відкритий протокол, який стандартизує спосіб надання застосунками контексту для LLM. Уявіть MCP як порт USB-C для застосунків ШІ: він забезпечує стандартизований спосіб підключення моделей ШІ до різних джерел даних та інструментів.

## Навчальні цілі

Після завершення цього уроку ви зможете:

- Налаштовувати середовища розробки MCP для C#, Java, Python, TypeScript і Rust
- Створювати локальний сервер MCP з інструментами й ресурсами для конкретної мови
- Тестувати сервер і усувати типові проблеми налаштування

## Налаштування середовища MCP

Перш ніж працювати з MCP, важливо підготувати середовище розробки й зрозуміти основний робочий процес. У цьому розділі описано початкові кроки налаштування, які допоможуть безперешкодно розпочати роботу з MCP.

### Попередні вимоги

Перш ніж почати розробку з MCP, переконайтеся, що у вас є:

- **Середовище розробки**: для обраної мови (C#, Java, Python, TypeScript або Rust)
- **IDE/Редактор**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm або будь-який сучасний редактор коду
- **Менеджери пакетів**: NuGet, Maven/Gradle, pip, npm/yarn або Cargo
- **Ключі API**: Для локального сервера не потрібні. Для прикладів, що викликають службу ШІ,
  може знадобитися ключ; ніколи не додавайте його до системи керування версіями.

## Базова структура сервера MCP

Сервер MCP зазвичай містить:

- **Конфігурація сервера**: Налаштування порту, автентифікації та інших параметрів
- **Ресурси**: Дані й контекст, доступні для LLM
- **Інструменти**: Функціональність, яку можуть викликати моделі
- **Промпти**: Шаблони для створення або структурування тексту

У цій вправі ви створите сервер, зареєструєте інструмент і запустите його для
обробки запитів. У прикладі TypeScript також реєструється ресурс привітання
і промпт для перевірки коду.

### Як виглядає один запит і відповідь

SDK формує для вас оболонку JSON-RPC, але корисно розпізнавати її,
читаючи журнали або трасування Inspector. Ось `tools/call` запит до
`add` інструмента, який ви створите, а за ним — результат. Структура відповідає
спільному [транскрипту обміну даними](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Поле | Значення |
| --- | --- |
| `jsonrpc`, `id` | Обрамлення JSON-RPC 2.0. У відповіді повторюється `id` запиту, щоб клієнт міг зіставити їх. Для повторної спроби використовується нове `id`. |
| `method`, `params.name`, `params.arguments` | Дія: викликати `add` інструмент із цими аргументами. |
| `_meta` › `protocolVersion` | Обов’язкове для кожного запиту. Якщо сервер не підтримує версію, він відповідає `-32022` відповідною помилкою. |
| `_meta` › `clientCapabilities` | Обов’язкове для кожного запиту, навіть якщо воно порожнє. Сервери НЕ МАЮТЬ визначати можливості на основі попередніх запитів. |
| `_meta` › `clientInfo` | Необов’язкове. Клієнтам ВАРТО надсилати його. Це дані, заявлені самим клієнтом і не перевірені, тому серверам НЕ ВАРТО використовувати їх для рішень безпеки. Облікові дані передаються транспортом, наприклад у заголовку HTTP `Authorization` , а не тут. |
| `result.resultType` | Обов’язкове в результатах версії 2026-07-28. `complete` означає, що це остаточна відповідь. |
| `result.content` | Результат роботи інструмента. Навіть невдалий виклик інструмента повертає результат із `isError: true`. |
| `result._meta` › `serverInfo` | Необов’язкове. Сервери ВАРТО його надсилати; це дані, заявлені самим сервером, як-от `clientInfo`. |

Перед цим запитом немає `initialize` рукостискання й ідентифікатора сеансу: кожен
запит містить власні версію та можливості. Через HTTP ті самі значення
також дублюються в заголовках `Mcp-Method`, `Mcp-Name`, а також у `MCP-Protocol-Version`
заголовках, з якими ви познайомитеся в розділі [Потокова передача через HTTP](../06-http-streaming/README.md).
Повний перелік полів для кожного запиту наведено в розділі
[Загальні поля: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Тестування та налагодження

Перш ніж тестувати сервер MCP, важливо ознайомитися з доступними інструментами й рекомендованими методами налагодження. Ефективне тестування допомагає переконатися, що сервер працює належним чином, і швидко виявляти та усувати проблеми. У наступному розділі описано рекомендовані підходи до перевірки реалізації MCP.

MCP надає інструменти для тестування й налагодження серверів:

- **Інструмент Inspector**, цей графічний інтерфейс дає змогу під’єднатися до сервера й тестувати інструменти, промпти та ресурси.
- **curl**, також можна під’єднатися до сервера за допомогою командного рядка, наприклад curl, або інших клієнтів, здатних формувати й надсилати HTTP-запити.

### Використання MCP Inspector

Засіб [MCP Inspector](https://github.com/modelcontextprotocol/inspector) — це інструмент візуального тестування, який дає змогу:

1. **Виявляти можливості сервера**: Автоматично знаходити доступні ресурси, інструменти й промпти
2. **Тестувати виконання інструментів**: Перевіряти різні параметри й переглядати відповіді в реальному часі
3. **Переглядати метадані сервера**: Перевіряти відомості про сервер, схеми й конфігурації

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Запустіть це з готового [рішення TypeScript](./solution/typescript/README.md).
Виберіть в Inspector сучасну епоху протоколу, а потім під’єднайтеся до сервера й
перегляньте його інструменти. Якщо версія 2.18.0 недоступна у вашому реєстрі npm, дивіться
урок [про Inspector](../13-mcp-inspector/README.md#installation) з
альтернативним варіантом офіційного випуску.

На цьому знімку екрана старішої версії Inspector 0.8.0 показано під’єднаний сервер stdio:
видно зелений індикатор **Connected** . Його макет і вкладки не є
орієнтиром для Inspector 2.18.0.

![Inspector 0.8.0 із під’єднаним сервером stdio та зеленим індикатором Connected.](../../../../translated_images/uk/connected.73d1e042c24075d3.webp)

## Типові проблеми налаштування та їх вирішення

| Проблема | Можливе рішення |
|-------|-------------------|
| Відмовлено в підключенні | Перевірте, чи запущено сервер і чи правильно вказано порт |
| Помилки виконання інструмента | Перевірте перевірку параметрів і обробку помилок |
| Помилки автентифікації | Перевірте ключі API та дозволи |
| Помилки перевірки схеми | Переконайтеся, що параметри відповідають визначеній схемі |
| Сервер не запускається | Перевірте, чи немає конфліктів портів або відсутніх залежностей |
| Помилки CORS | Налаштуйте належні заголовки CORS для запитів між джерелами |
| Проблеми автентифікації | Перевірте дійсність токена та дозволи |

## Локальна розробка

Під час локальної розробки клієнт може запустити сервер як дочірній процес і
обмінюватися повідомленнями через стандартні потоки введення й виведення (stdio). У
[рішенні TypeScript](./solution/typescript/README.md) пояснюється, як його зібрати
та запустити. Сервер очікує повідомлення MCP у stdin і не відкриває порт HTTP;
не намагайтеся під’єднатися до нього за URL-адресою в браузері.

## Створення першого сервера MCP

Ми розглянули [основні поняття](../../01-CoreConcepts/README.md) в попередньому уроці; тепер час застосувати ці знання на практиці.

### Можливості сервера

Перш ніж писати код, згадаймо, що може робити сервер:

Наприклад, сервер MCP може:

- Отримувати доступ до локальних файлів і баз даних
- Під’єднуватися до віддалених API
- Виконувати обчислення
- Інтегруватися з іншими інструментами й службами
- Надавати інтерфейс користувача для взаємодії

Чудово, тепер, коли ми знаємо, що можна зробити, почнімо писати код.

## Вправа: створення сервера

Виберіть одну мову й виконайте відповідний розділ на кожному кроці. Щоб створити сервер:

- Установіть MCP SDK.
- Створіть проєкт і налаштуйте його структуру.
- Напишіть код сервера.
- Протестуйте сервер.

### -1- Створення проєкту

#### TypeScript

Використайте наявне в репозиторії [рішення TypeScript](solution/typescript/README.md)або створіть новий проєкт ES-модуля:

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

Для Java створіть проєкт Spring Boot:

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

Розпакуйте zip-файл:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Додайте наведений нижче повний конфігураційний файл до *pom.xml* :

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

У прикладі з репозиторію використовуються Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 і Java 25. Репозиторії зі знімками чи проміжними версіями не потрібні.

Виберіть самодостатній сучасний протокол, що обслуговується за адресою `/mcp`, у
*src/main/resources/application.properties*. Не покладайтеся на транспорт
за замовчуванням і не підміняйте його застарілим режимом Streamable HTTP на основі сеансів:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Для локального HTTP-сервера скопіюйте наявний у репозиторії файл
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
у той самий шлях пакета вашого проєкту. Він перевіряє заголовки Host і Origin
для доступу через loopback. Це локальний приклад сервера, а не захищене
розгортання на віддаленому сервері.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Додавання залежностей

Тепер, коли проєкт створено, додамо залежності:

#### TypeScript

Використовуйте Node.js 26.14.0 LTS. Установіть розділений SDK, а не застарілий монолітний пакет:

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

У macOS або Linux активуйте середовище за допомогою `source venv/bin/activate`
замість цього.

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

### -3- Створення файлів проєкту

#### TypeScript

Пакет [рішення](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) містить відтворюваний файл блокування залежностей і скрипти збірки. Використайте його `tsconfig.json`, створіть `src/index.ts`і виконайте збірку за допомогою `npm run build`.

#### Python

Створіть файл із назвою *server.py* у редакторі.

#### .NET

Установіть потрібні пакети NuGet (у цьому уроці використовується .NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

У проєктах Java Spring Boot структура проєкту створюється автоматично.

#### Rust

У Rust файл *src/main.rs* створюється за замовчуванням під час запуску `cargo init`. Відкрийте файл і видаліть стандартний код.

### -4- Створення коду сервера

#### TypeScript

Імпортуйте сучасний сервер і точку входу для обслуговування. Реєстрації розмістіть у фабриці; точка входу додає виявлення, метадані для кожного запиту та поля результату обміну.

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

Для Java створіть основні компоненти сервера. Спочатку змініть головний клас застосунку:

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

Створіть службу калькулятора *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Додаткові діагностичні компоненти Java</summary>

Ці доповнення не захищають сервер
для використання у виробничому середовищі; віддалене розгортання потребує додаткових засобів контролю.

Створіть конфігурацію запуску *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Створіть контролер стану працездатності *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Створіть обробник винятків *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Створіть власний банер *src/main/resources/banner.txt*:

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

Додайте наведений нижче код на початок файлу *src/main.rs* . Він імпортує необхідні бібліотеки та модулі для вашого MCP-сервера.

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

Сервер-калькулятор буде простим і зможе додавати два числа. Створімо структуру для представлення запиту до калькулятора.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Далі створімо структуру для сервера-калькулятора. У цій структурі зберігатиметься маршрутизатор інструментів, який використовується для їх реєстрації.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Тепер ми можемо реалізувати `Calculator` структуру, щоб створити новий екземпляр сервера, а також реалізувати обробник сервера, який надаватиме інформацію про нього.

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

Нарешті, потрібно реалізувати головну функцію для запуску сервера. Ця функція створить екземпляр `Calculator` структури та обслуговуватиме запити через стандартне введення/і виведення.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Тепер сервер налаштовано для надання основної інформації про себе. Далі ми додамо інструмент для виконання додавання.

### -5- Додавання інструмента й ресурсу

Додайте інструмент і ресурс, додавши наведений нижче код:

#### TypeScript

Усередині фабрики зареєструйте інструмент із повною схемою та шаблон ресурсу:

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

Результати інструментів містять `content`; результати ресурсів містять `contents`. SDK додає `resultType: "complete"` на межі протоколу.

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

У наведеному вище коді ми:

- Визначили інструмент `add` який приймає параметри `a` і `b`, обидва цілі числа.
- Створили ресурс під назвою `greeting` який приймає параметр `name`.

#### .NET

Додайте це у файл Program.cs:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Інструменти вже створено на попередньому кроці.

#### Rust

Додайте новий інструмент усередині блоку `impl Calculator` :

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Підсумковий код

Додаймо останній код, необхідний для запуску сервера:

#### TypeScript

Обслуговуйте фабрику замість того, щоб вручну налаштовувати застаріле з’єднання. Завершіть `src/index.ts`:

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

Створіть файл Program.cs із таким вмістом:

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

Повний клас головного застосунку має виглядати так:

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

Підсумковий код сервера на Rust має виглядати так:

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

### -7- Тестування сервера

Запустіть сервер за допомогою такої команди:

#### TypeScript

Зберіть проєкт перед підключенням клієнта:

```sh
npm run build
```

`npm start` очікує на повідомлення JSON-RPC у stdin. Зазвичай клієнт або Inspector самостійно запускає цей процес.

#### Python

```sh
mcp run server.py
```

Сервер очікує на клієнта через stdio. Зупиніть його клавішами Ctrl+C, перш ніж запустити
Inspector, який запустить власний процес сервера.

#### .NET

З каталогу проєкту:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Виконайте наведені нижче команди, щоб відформатувати код і запустити сервер:

```sh
cargo fmt
cargo run
```

### -8- Запуск за допомогою Inspector

Inspector — чудовий інструмент, який може запустити ваш сервер і дати змогу взаємодіяти з ним, щоб перевірити його роботу. Запустімо його:

> [!NOTE]
> у полі "command" це може виглядати інакше, оскільки там указано команду для запуску сервера з вашим конкретним середовищем виконання/

#### TypeScript

Запустіть Inspector 2.18.0 із підтримкою сучасного виявлення:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Виберіть епоху протоколу **modern** також в інтерфейсі Inspector. Клієнт має явно вказати `2026-07-28`; за замовчуванням клієнт SDK використовує legacy.

#### Python

З каталогу, що містить `server.py`, запустіть зафіксовану версію Inspector:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Якщо ви використовуєте інструмент або IDE, де можна налаштувати команди й аргументи для запуску скриптів, 
обов’язково вкажіть `python` у полі `Command` і `server.py` як `Arguments`. Це забезпечить правильний запуск скрипту.

#### .NET

З каталогу проєкту:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Переконайтеся, що сервер-калькулятор запущено, а потім запустіть Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

У вебінтерфейсі Inspector:

1. Виберіть "Streamable HTTP" як тип транспорту
2. Укажіть URL-адресу: `http://127.0.0.1:8080/mcp`
3. Натисніть "Connect"

На наведеному нижче старому знімку екрана Inspector 0.10.2 показано результат роботи інструмента. На ньому
показано застарілий транспорт HTTP+SSE, а не поточне налаштування Java, наведене вище.

![Inspector 0.10.2: результат ділення через застарілий HTTP+SSE.](../../../../translated_images/uk/tool.163d33e3ee307e20.webp)

Далі взаємодійте із сервером.

На наступних двох знімках екрана показано Inspector 0.8.0 з іншим сервером stdio.
На них показано лише стан підключення, а не конфігурацію Java чи
поточний інтерфейс Inspector.

![Inspector 0.8.0: відключений сервер stdio та кнопка Connect.](../../../../translated_images/uk/connect.141db0b2bd05f096.webp)

1. Підключіться до сервера. На старому знімку екрана нижче показано зелений індикатор
   **Connected** .

   ![Inspector 0.8.0: підключений сервер stdio та зелений індикатор Connected.](../../../../translated_images/uk/connected.73d1e042c24075d3.webp)

1. Виберіть **Tools**, щоб переглянути список інструментів, виберіть `add`і введіть значення параметрів.

   На старому знімку екрана з stdio нижче показано результат `add` :

   ![Inspector 0.8.0: вхідні значення 7 і 9 для add та результат 16.](../../../../translated_images/uk/ran-tool.a5a6ee878c1369ec.webp)

Вітаємо, вам вдалося створити й запустити свій перший сервер!

#### Rust

Щоб запустити сервер на Rust за допомогою CLI MCP Inspector, скористайтеся такою командою:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Офіційні SDK

Для MCP доступні офіційні SDK для кількох мов програмування:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) — підтримується у співпраці з Microsoft
- [SDK для Java](https://github.com/modelcontextprotocol/java-sdk) — підтримується у співпраці зі Spring AI
- [SDK для TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) — офіційна реалізація для TypeScript
- [SDK для Python](https://github.com/modelcontextprotocol/python-sdk) — офіційна реалізація для Python
- [SDK для Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) — офіційна реалізація для Kotlin
- [SDK для Swift](https://github.com/modelcontextprotocol/swift-sdk) — підтримується у співпраці з Loopwork AI
- [SDK для Rust](https://github.com/modelcontextprotocol/rust-sdk) — офіційна реалізація для Rust

## Основні висновки

- Налаштувати середовище розробки MCP просто завдяки SDK для конкретних мов програмування
- Створення MCP-серверів передбачає створення та реєстрацію інструментів із чіткими схемами
- Тестування та налагодження необхідні для надійної реалізації MCP

## Перевірте свої знання

Що відбувається, коли клієнт викликає інструмент сервера? Сервер запускає обробник
інструмента й повертає його результат клієнту. Безпечний обробник має перевіряти
вхідні дані.

## Приклади

- [Калькулятор на Java](../samples/java/calculator/README.md)
- [Калькулятор на .NET](../../../../03-GettingStarted/samples/csharp)
- [Калькулятор на JavaScript](../samples/javascript/README.md)
- [Калькулятор на TypeScript](../samples/typescript/README.md)
- [Калькулятор на Python](../../../../03-GettingStarted/samples/python)
- [Калькулятор на Rust](../../../../03-GettingStarted/samples/rust)

## Завдання

Створіть простий MCP-сервер з інструментом на власний вибір:

1. Реалізуйте інструмент бажаною мовою програмування (.NET, Java, Python, TypeScript або Rust).
2. Визначте вхідні параметри та значення, що повертаються.
3. Запустіть Inspector, щоб переконатися, що сервер працює належним чином.
4. Перевірте реалізацію на різних вхідних даних.

## Розв’язання

[Розв’язання](./solution/README.md)

## Додаткові ресурси

- [Створення агентів за допомогою Model Context Protocol в Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Що далі

Далі: [Початок роботи з MCP-клієнтами](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->