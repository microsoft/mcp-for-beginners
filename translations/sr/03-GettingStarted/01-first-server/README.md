# Почетак рада са MCP-ом

Ова лекција је намењена [спецификацији MCP-а 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ниво:** Почетни. **Процењено време:** 45–90 минута, не рачунајући подешавање.
**Предуслов:** [Основни концепти](../../01-CoreConcepts/README.md) и основно
познавање програмирања у изабраном језику.

**Путања:** [Претходно: Основни концепти](../../01-CoreConcepts/README.md) |
[Следеће: Направите клијент](../02-client/README.md).

Добро дошли у прве кораке са Model Context Protocol-ом (MCP)! Било да сте нови у свету MCP-а или желите да продубите своје знање, овај водич ће вас провести кроз неопходан поступак подешавања и развоја. Открићете како MCP омогућава беспрекорну интеграцију AI модела и апликација и научићете како да брзо припремите окружење за прављење и тестирање решења заснованих на MCP-у.

> Укратко; ако правите AI апликације, знате да свом LLM-у можете да додате алате и друге ресурсе (велики језички модел), како бисте LLM учинили упућенијим. Међутим, ако те алате и ресурсе поставите на сервер, могућности апликације и сервера могу да користе сви клијенти/и без LLM-а.

## Преглед

Ова лекција вас води кроз прављење и тестирање основног MCP сервера. У
следећој лекцији представљен је клијент који се повезује са њим.

Model Context Protocol (MCP) је отворени протокол који стандардизује начин на који апликације пружају контекст LLM-овима. Замислите MCP као USB-C прикључак за AI апликације — он пружа стандардизован начин повезивања AI модела са различитим изворима података и алатима.

## Циљеви учења

На крају ове лекције моћи ћете да:

- Подесите развојна окружења за MCP у C#, Java, Python, TypeScript и Rust
- Направите локални MCP сервер са алатима и ресурсима специфичним за језик
- Тестирате сервер и отклањате уобичајене проблеме при подешавању

## Подешавање окружења за MCP

Пре него што почнете да радите са MCP-ом, важно је да припремите развојно окружење и разумете основни ток рада. У овом одељку водич ће вас провести кроз почетне кораке подешавања како бисте без проблема започели рад са MCP-ом.

### Предуслови

Пре него што се упустите у развој за MCP, уверите се да имате:

- **Развојно окружење**: За изабрани језик (C#, Java, Python, TypeScript или Rust)
- **IDE/Уређивач**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm или било који савремени уређивач кода
- **Управљачи пакетима**: NuGet, Maven/Gradle, pip, npm/yarn или Cargo
- **API кључеве**: Нису потребни за локални сервер. За примере који позивају AI
  услугу можда ће бити потребан кључ; никада га не предајте у систем за контролу верзија.

## Основна структура MCP сервера

MCP сервер обично обухвата:

- **Конфигурацију сервера**: Подешавање порта, потврде идентитета и других поставки
- **Ресурсе**: Податке и контекст доступне LLM-овима
- **Алате**: Функционалности које модели могу да позову
- **Упите**: Предлошке за генерисање или обликовање текста

У овој вежби направићете сервер, регистровати алат и покренути га да би
обрађивао захтеве. Пример у TypeScript-у такође региструје ресурс за поздрављање
и упит за преглед кода.

### Како изгледа један захтев и одговор

SDK за вас саставља JSON-RPC омотач, али корисно је да га препознајете
када читате евиденције или трагове Inspector-а. Ево `tools/call` захтева за
`add` алат који ћете направити, а затим и његовог резултата. Облик одговара
заједничком [транскрипту комуникације](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Поље | Значење |
| --- | --- |
| `jsonrpc`, `id` | уоквиривање JSON-RPC 2.0. Одговор понавља идентификатор захтева `id` како би клијент могао да их упари. При поновном покушају користи се нови идентификатор `id`. |
| `method`, `params.name`, `params.arguments` | Шта урадити: позвати `add` алат са овим аргументима. |
| `_meta` › `protocolVersion` | Обавезно у сваком захтеву. Сервер одговара `-32022` ако не подржава верзију. |
| `_meta` › `clientCapabilities` | Обавезно у сваком захтеву, чак и када је празно. Сервери НЕ СМЕЈУ да закључују о могућностима на основу ранијих захтева. |
| `_meta` › `clientInfo` | Опционално. Клијенти БИ ТРЕБАЛО да га шаљу. Вредност се пријављује самостално и није проверена, па сервери НЕ БИ ТРЕБАЛО да је користе за безбедносне одлуке. Акредитиви се преносе транспортом, на пример у HTTP `Authorization` заглављу, а никада овде. |
| `result.resultType` | Обавезно у резултатима за 2026-07-28. `complete` значи да је ово коначан одговор. |
| `result.content` | Излаз алата. Неуспешан позив алата и даље враћа резултат са `isError: true`. |
| `result._meta` › `serverInfo` | Опционално. Сервери БИ ТРЕБАЛО да га шаљу; пријављује се самостално, као и `clientInfo`. |

Пре овог захтева нема `initialize` руковања успостављањем везе нити ID-ја сесије: сваки
захтев садржи сопствену верзију и могућности. Преко HTTP-а исте вредности
се такође пресликавају у заглавља `Mcp-Method`, `Mcp-Name`, и `MCP-Protocol-Version`
, са којима ћете се упознати у одељку [HTTP стриминг](../06-http-streaming/README.md).
Потпун списак поља за појединачни захтев потражите у одељку
[Општа поља: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Тестирање и отклањање грешака

Пре него што почнете да тестирате MCP сервер, важно је да разумете доступне алате и најбоље праксе за отклањање грешака. Ефикасно тестирање осигурава да се сервер понаша очекивано и помаже вам да брзо препознате и решите проблеме. У следећем одељку представљени су препоручени начини за проверу имплементације MCP-а.

MCP пружа алате који вам помажу да тестирате сервере и отклањате грешке:

- **Алат Inspector**, Овај графички интерфејс омогућава вам да се повежете са сервером и тестирате његове алате, упите и ресурсе.
- **curl**, можете да се повежете са сервером и помоћу алата командне линије као што је curl, или других клијената који могу да креирају и извршавају HTTP команде.

### Коришћење MCP Inspector-а

Алат [MCP Inspector](https://github.com/modelcontextprotocol/inspector) је визуелни алат за тестирање који вам помаже да:

1. **Откријете могућности сервера**: Аутоматски откријете доступне ресурсе, алате и упите
2. **Тестирате извршавање алата**: Испробате различите параметре и видите одговоре у реалном времену
3. **Прикажете метаподатке сервера**: Прегледате информације о серверу, шеме и конфигурације

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Покрените ово из изграђеног [решења у TypeScript-у](./solution/typescript/README.md).
У Inspector-у изаберите савремену еру протокола, затим се повежите са сервером и
излистајте његове алате. Ако верзија 2.18.0 није доступна у вашем npm регистру, погледајте
лекцију о [Inspector-у](../13-mcp-inspector/README.md#installation) за
алтернативу са званичним издањем.

Овај старији снимак екрана Inspector-а 0.8.0 приказује повезани stdio сервер:
видљив је зелени **индикатор Connected** (Повезано). Његов распоред и картице нису
референтни пример за Inspector 2.18.0.

![Inspector 0.8.0 приказује повезани stdio сервер и зелени индикатор Connected (Повезано).](../../../../translated_images/sr/connected.73d1e042c24075d3.webp)

## Уобичајени проблеми при подешавању и решења

| Проблем | Могуће решење |
|-------|-------------------|
| Веза је одбијена | Проверите да ли сервер ради и да ли је порт исправан |
| Грешке при извршавању алата | Проверите валидацију параметара и обраду грешака |
| Неуспешна потврда идентитета | Проверите API кључеве и дозволе |
| Грешке при валидацији шеме | Уверите се да параметри одговарају дефинисаној шеми |
| Сервер се не покреће | Проверите да ли постоји сукоб портова или недостају зависности |
| CORS грешке | Подесите одговарајућа CORS заглавља за захтеве са других извора |
| Проблеми са потврдом идентитета | Проверите важење токена и дозволе |

## Локални развој

При локалном развоју клијент може да покрене сервер као потпроцес и
размењује поруке преко стандардног улаза и излаза (stdio). У
[решењу у TypeScript-у](./solution/typescript/README.md) објашњено је како да га направите
и покренете. Он чека MCP поруке на stdin-у и не отвара HTTP порт;
немојте покушавати да се повежете са њим преко URL адресе у прегледачу.

## Прављење првог MCP сервера

Обрадили смо [основне концепте](../../01-CoreConcepts/README.md) у претходној лекцији, а сада је време да то знање примените у пракси.

### Шта сервер може да ради

Пре него што почнемо да пишемо код, подсетимо се шта сервер може да ради:

MCP сервер, на пример, може да:

- Приступа локалним датотекама и базама података
- Повезује се са удаљеним API-јима
- Обавља прорачуне
- Интегрише се са другим алатима и услугама
- Пружа кориснички интерфејс за интеракцију

Одлично, сада када знамо шта можемо да урадимо помоћу њега, почнимо да пишемо код.

## Вежба: Прављење сервера

Изаберите један језик и пратите одговарајући одељак у сваком кораку. Да бисте направили сервер:

- Инсталирајте MCP SDK.
- Направите пројекат и подесите његову структуру.
- Напишите код сервера.
- Тестирајте сервер.

### -1- Направите пројекат

#### TypeScript

Користите већ укључено решење [за TypeScript](solution/typescript/README.md), или направите нови пројекат ES модула:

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

За Java направите Spring Boot пројекат:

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

Распакујте ZIP датотеку:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Додајте следећу потпуну конфигурацију у датотеку *pom.xml* :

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

У приложеном примеру користе се Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 и Java 25. Нису потребни snapshot ни milestone репозиторијуми.

Изаберите самостални савремени протокол који се сервира на адреси `/mcp`, у датотеци
*src/main/resources/application.properties*. Немојте се ослањати на подразумевани транспорт
нити га заменити застарелим режимом Streamable HTTP-а заснованим на сесијама:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

За локални HTTP сервер копирајте већ укључену датотеку
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
на исту путању пакета у пројекту. Она проверава Host и Origin заглавља
за приступ преко loopback адресе. Сервер је локални пример, а не обезбеђена
удаљена инсталација.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Додајте зависности

Сада када сте направили пројекат, додајмо зависности:

#### TypeScript

Користите Node.js 26.14.0 LTS. Инсталирајте подељени SDK, а не застарели монолитни пакет:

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

На macOS-у или Linux-у активирајте окружење помоћу `source venv/bin/activate`
уместо тога.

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

### -3- Направите датотеке пројекта

#### TypeScript

Пакет [решења](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) садржи поновљиву lock датотеку и скрипте за изградњу. Користите његову команду `tsconfig.json`, направите пројекат помоћу `src/index.ts`, а затим га изградите помоћу `npm run build`.

#### Python

Направите датотеку под називом *server.py* у уређивачу.

#### .NET

Инсталирајте потребне NuGet пакете (у овој лекцији се користи .NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Код Java Spring Boot пројеката структура пројекта се аутоматски креира.

#### Rust

За Rust, датотека *src/main.rs* се подразумевано креира када покренете `cargo init`. Отворите датотеку и избришите подразумевани код.

### -4- Напишите код сервера

#### TypeScript

Увезите улазну тачку за савремени сервер и његово опслуживање. Регистрације сместите у фабричку функцију; улазна тачка за опслуживање додаје откривање, метаподатке за сваки захтев и поља резултата на нивоу протокола.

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

За Java направите основне компоненте сервера. Прво измените главну класу апликације:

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

Направите услугу за калкулатор *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Опционалне Java дијагностичке компоненте</summary>

Ови додаци не обезбеђују сервер
за продукционо окружење; за удаљено постављање потребне су додатне мере контроле.

Направите конфигурацију покретања *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Направите контролер за проверу исправности *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Направите обрађивач изузетака *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Направите прилагођени банер *src/main/resources/banner.txt*:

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

Додајте следећи код на врх датотеке *src/main.rs* Ова датотека увози неопходне библиотеке и модуле за ваш MCP сервер.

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

Сервер калкулатора биће једноставан сервер који може да сабере два броја. Направимо структуру која представља захтев калкулатора.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Затим направите структуру која представља сервер калкулатора. Ова структура ће садржати рутер алата, који служи за регистровање алата.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Сада можемо да имплементирамо `Calculator` структуру да бисмо направили нову инстанцу сервера, као и обрађивач сервера који пружа информације о серверу.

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

На крају, треба да имплементирамо главну функцију за покретање сервера. Ова функција ће направити инстанцу структуре `Calculator` и послуживати је преко стандардног улаза/излаза.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Сервер је сада подешен да пружа основне информације о себи. Затим ћемо додати алат за сабирање.

### -5- Додавање алата и ресурса

Додајте алат и ресурс помоћу следећег кода:

#### TypeScript

Унутар фабрике региструјте алат са потпуном шемом и шаблон ресурса:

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

Резултати алата садрже `content`; резултати ресурса садрже `contents`. SDK додаје `resultType: "complete"` на граници преноса.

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

У претходном коду смо:

- Дефинисали алат `add` који прима параметре `a` и `b`, који су оба целобројна.
- Направили ресурс под називом `greeting` који прима параметар `name`.

#### .NET

Додајте ово у датотеку Program.cs:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Алати су већ направљени у претходном кораку.

#### Rust

Додајте нови алат унутар блока `impl Calculator` :

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Завршни код

Додајмо последњи део кода који је потребан за покретање сервера:

#### TypeScript

Послужујте фабрику уместо да ручно повезујете застарелу везу. Довршите `src/index.ts`:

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

Направите датотеку Program.cs са следећим садржајем:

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

Ваша комплетна главна класа апликације треба да изгледа овако:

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

Завршни код за Rust сервер треба да изгледа овако:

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

### -7- Тестирање сервера

Покрените сервер следећом командом:

#### TypeScript

Изградите пројекат пре повезивања клијента:

```sh
npm run build
```

`npm start` чека JSON-RPC поруке на stdin-у. Клијент или Inspector обично сам покреће овај процес.

#### Python

```sh
mcp run server.py
```

Сервер чека клијента преко стандардног улаза/излаза. Зауставите га помоћу Ctrl+C пре покретања
Inspector-а, који покреће сопствени процес сервера.

#### .NET

Из директоријума пројекта:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Покрените следеће команде да бисте форматирали и покренули сервер:

```sh
cargo fmt
cargo run
```

### -8- Покретање помоћу Inspector-а

Inspector је одличан алат који може да покрене ваш сервер и омогућава вам интеракцију с њим, како бисте проверили да ли ради. Покренимо га:

> [!NOTE]
> може изгледати другачије у пољу „command“, јер садржи команду за покретање сервера у вашем конкретном окружењу/

#### TypeScript

Покрените Inspector 2.18.0 са омогућеним модерним откривањем:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Изаберите еру протокола **modern** и у интерфејсу Inspector-а. Клијент мора да фиксира `2026-07-28`; подразумевана вредност SDK клијента је legacy.

#### Python

Из директоријума који садржи `server.py`, покрените фиксирану верзију Inspector-а:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Ако користите алатку или IDE који вам омогућава да конфигуришете команде и аргументе за покретање скрипти, 
обавезно поставите `python` у поље `Command` и `server.py` као `Arguments`. Тиме се осигурава да се скрипта исправно покреће.

#### .NET

Из директоријума пројекта:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Уверите се да је сервер калкулатора покренут, па затим покрените Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

У веб-интерфејсу Inspector-а:

1. Изаберите „Streamable HTTP“ као тип преноса
2. Подесите URL на: `http://127.0.0.1:8080/mcp`
3. Кликните на „Connect“

Следећи старији снимак екрана Inspector-а 0.10.2 приказује резултат алата. Он
приказује застарели пренос HTTP+SSE, а не актуелно Java подешавање изнад.

![Inspector 0.10.2 приказује резултат дељења преко застарелог HTTP+SSE-а.](../../../../translated_images/sr/tool.163d33e3ee307e20.webp)

Затим ступите у интеракцију са сервером.

Следећа два снимка екрана приказују Inspector 0.8.0 са другим сервером који користи стандардни улаз/излаз.
Они приказују само статус везе, а не Java конфигурацију нити
актуелни изглед Inspector-а.

![Inspector 0.8.0 приказује неповезани сервер који користи стандардни улаз/излаз и дугме Connect.](../../../../translated_images/sr/connect.141db0b2bd05f096.webp)

1. Повежите се са сервером. Старији снимак екрана испод приказује зелени индикатор
   **Повезано** .

   ![Inspector 0.8.0 приказује повезани сервер који користи стандардни улаз/излаз и зелени индикатор „Повезано“.](../../../../translated_images/sr/connected.73d1e042c24075d3.webp)

1. Изаберите **алатке**, да бисте видели листу алата, изаберите `add`и попуните вредности параметара.

   Старији снимак екрана сервера који користи стандардни улаз/излаз испод приказује `add` резултат:

   ![Inspector 0.8.0 приказује уносе за сабирање 7 и 9 и резултат 16.](../../../../translated_images/sr/ran-tool.a5a6ee878c1369ec.webp)

Честитамо, успели сте да направите и покренете свој први сервер!

#### Rust

Да бисте покренули Rust сервер помоћу MCP Inspector CLI-ја, користите следећу команду:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Званични SDK-ови

MCP пружа званичне SDK-ове за више програмских језика:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) — одржава се у сарадњи са Microsoft-ом
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) — одржава се у сарадњи са Spring AI-јем
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) — званична имплементација за TypeScript
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) — званична имплементација за Python
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) — званична имплементација за Kotlin
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) — одржава се у сарадњи са Loopwork AI-јем
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) — званична имплементација за Rust

## Кључне поуке

- Подешавање развојног окружења за MCP је једноставно уз SDK-ове за појединачне програмске језике
- Израда MCP сервера подразумева креирање и регистровање алата са јасним шемама
- Тестирање и отклањање грешака су неопходни за поуздане MCP имплементације

## Проверите своје разумевање

Шта се дешава када клијент позове алат сервера? Сервер покреће обрађивач
алата и враћа његов резултат клијенту. Безбедан обрађивач мора да провери
улазне вредности.

## Примери

- [Калкулатор у Java-и](../samples/java/calculator/README.md)
- [Калкулатор у .NET-у](../../../../03-GettingStarted/samples/csharp)
- [Калкулатор у JavaScript-у](../samples/javascript/README.md)
- [Калкулатор у TypeScript-у](../samples/typescript/README.md)
- [Калкулатор у Python-у](../../../../03-GettingStarted/samples/python)
- [Калкулатор у Rust-у](../../../../03-GettingStarted/samples/rust)

## Задатак

Направите једноставан MCP сервер са алатом по свом избору:

1. Имплементирајте алат у програмском језику по свом избору (.NET, Java, Python, TypeScript или Rust).
2. Дефинишите улазне параметре и повратне вредности.
3. Покрените алатку Inspector да бисте проверили да ли сервер ради како је предвиђено.
4. Тестирајте имплементацију са различитим улазним вредностима.

## Решење

[Решење](./solution/README.md)

## Додатни ресурси

- [Израда агената помоћу протокола Model Context Protocol на Azure-у](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Шта следи

Следеће: [Почетак рада са MCP клијентима](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->