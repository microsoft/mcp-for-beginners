# Основна MCP услуга за калкулатор

> [!NOTE]
> Този урок е насочен към [спецификацията MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Използвайте Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 и LangChain4j 1.24.1.
> Транспортът `MODERN` обслужва независими POST заявки към `/mcp`.

Тази услуга предоставя основни операции с калкулатор чрез Model Context Protocol (MCP) със Spring Boot и транспорта WebFlux Streamable HTTP. Тя е замислена като прост пример за начинаещи, които се запознават с реализациите на MCP.

За повече информация вижте [справочната документация за MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) .

## Какво ще научите

Да създадете локален сървър за калкулатор, да откривате инструментите му и да разграничавате
офлайн тест на протокола от клиент, използващ модел.

## Предварителни изисквания

Прегледайте [урока за първия сървър](../../../01-first-server/README.md) и
инсталирайте Java 25. Включеният Maven wrapper изтегля Maven при нужда.
Inspector изисква Node.js 26.14.0; за незадължителния клиент с модел е необходима и
инсталация на Microsoft Foundry и идентификационни данни.

## Общ преглед

Услугата демонстрира:
- поддръжка на транспорта Streamable HTTP (`/mcp` крайна точка)
- автоматична регистрация на инструменти чрез `@Tool` анотациите на Spring AI
- основни функции на калкулатора:
  - събиране, изваждане, умножение, деление
  - степенуване и квадратен корен
  - остатък от деление (остатък) и абсолютна стойност
  - помощна функция с описания на операциите

## Използване на услугата

Услугата предоставя следните крайни точки на API чрез протокола MCP:

- `add(a, b)`: Събира две числа
- `subtract(a, b)`: Изважда второто число от първото
- `multiply(a, b)`: Умножава две числа
- `divide(a, b)`: Делѝ първото число на второто (с проверка за нула)
- `power(base, exponent)`: Изчислява степен на число
- `squareRoot(number)`: Изчислява квадратния корен (с проверка за отрицателно число)
- `modulus(a, b)`: Изчислява остатъка при деление
- `absolute(number)`: Изчислява абсолютната стойност
- `help()`: Предоставя информация за наличните операции

## Клиент за тестване

Включен е прост клиент за тестване в пакета `com.microsoft.mcp.sample.client` . Класът `SDKClient` демонстрира наличните операции на услугата за калкулатор.

## Използване на клиента LangChain4j

Проектът включва примерен клиент LangChain4j във файла
`com.microsoft.mcp.sample.client.LangChain4jClient` който демонстрира как да
интегрирате услугата за калкулатор с модел на Microsoft Foundry.

### Предварителни изисквания

1. Създайте ресурс в Microsoft Foundry и разположете активен модел, например
   `gpt-5.1`.
2. Задайте крайната точка на модела, API ключа и името на разполагането:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   В PowerShell използвайте:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Проверете
   [графика за извеждане от употреба на модели в Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   преди да изберете разполагане.
4. Уверете се, че сървърът за калкулатор работи на `localhost:8080`.

### Стартиране на клиента LangChain4j

Този пример демонстрира:
- Свързване със сървъра MCP за калкулатор чрез транспорта Streamable HTTP (`http://localhost:8080/mcp`)
- Използване на LangChain4j за създаване на чатбот, който използва операциите на калкулатора
- Интегриране с разположен модел на Microsoft Foundry

Клиентът изпраща следните примерни заявки, за да демонстрира функционалността:
1. Изчисляване на сбора на две числа
2. Намиране на квадратния корен на число
3. Получаване на помощна информация за наличните операции на калкулатора

Докато сървърът работи, отворете втори терминал в директорията на проекта и
стартирайте клиента. Клиентът е в тестовите изходни файлове, затова се нуждае от
пътя до класовете за тестване:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

В PowerShell използвайте:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Проверете изхода в конзолата, за да видите как моделът използва инструментите на калкулатора.
Отговорите зависят от разположения модел. Клиентът записва заявките и
отговорите в журнала, затова не споделяйте журнали, съдържащи поверителна информация.

### Конфигуриране на модел Microsoft Foundry

Клиентът LangChain4j използва крайна точка, съвместима с Azure OpenAI v1, предоставена от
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

`AZURE_OPENAI_DEPLOYMENT` трябва да съвпада с името, зададено при разполагането на модела,
което може да се различава от името на базовия модел.

## Зависимости

Проектът изисква следните основни зависимости:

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

Сървърът преминава към транспорта Streamable HTTP във `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Компилиране на проекта

Компилирайте проекта с Maven:
```bash
./mvnw clean verify
```

В Windows изпълнете `.\mvnw.cmd clean verify`. Тестовете стартират на произволен loopback
порт и използват MCP Java SDK 2.2.0 и LangChain4j 1.24.1, за да открият и извикат
всички инструменти на калкулатора.
Не са необходими идентификационни данни за облачни услуги. Директните извиквания към Microsoft Foundry са
отделна стъпка, за която са нужни идентификационни данни.

Сървърът се свързва към `127.0.0.1` и проверява заглавките Host и Origin спрямо списъците с разрешени адреси за loopback. Всяка заявка носи собствена версия и набор от възможности.
Всяка заявка носи собствена версия и набор от възможности.

## Стартиране на сървъра

### Използвайте Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Използване на MCP Inspector

MCP Inspector е полезен инструмент за взаимодействие с MCP услуги. За да го използвате с тази услуга за калкулатор:

1. **Инсталирайте и стартирайте MCP Inspector** в нов прозорец на терминала:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Отворете уеб интерфейса** като щракнете върху URL адреса, показан от приложението (обикновено http://localhost:6274)

3. **Конфигурирайте връзката**:
   - Задайте типа транспорт на „Streamable HTTP“
   - Задайте URL адреса на крайната точка MCP на работещия сървър: `http://127.0.0.1:8080/mcp`
   - Щракнете върху „Connect“

4. **Използвайте инструментите**:
   - Щракнете върху „List Tools“, за да видите наличните операции на калкулатора
   - Изберете инструмент и щракнете върху „Run Tool“, за да изпълните операция

Следната екранна снимка от стара версия на Inspector v0.10.2 показва само `divide`
резултат. Нейният SSE транспорт и `/sse` URL адрес не съответстват на текущата конфигурация по-горе.

![Стара версия на Inspector, показваща деление на 1 на 2 с успешен резултат 0.50.](../../../../../../translated_images/bg/tool.c75a0b2380efcf1a.webp)

За детерминистична проверка през CLI на текущия протокол задайте изрично ерата на протокола:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Инструментът връща `5.00 + 3.00 = 8.00`. В противен случай целите, задавани ad hoc в Inspector,
по подразбиране използват по-старата ера на протокола.

### Използване на Docker

Проектът включва Dockerfile за разполагане в контейнер:

1. **Създайте образ на Docker**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Стартирайте контейнера на Docker**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Това ще:
- създаде многоетапен образ на Docker с Maven 3.9.16 и Eclipse Temurin 25
- създаде оптимизиран образ на контейнера
- изложи услугата на порт 8080
- стартира услугата MCP за калкулатор в контейнера

Можете да осъществите достъп до услугата на `http://localhost:8080` след стартирането на контейнера.
`SERVER_ADDRESS` позволява пренасочване на портовете на контейнера; публикуваният порт на хоста
остава достъпен само чрез loopback. Преди разполагане извън локалната среда прегледайте списъците с разрешени адреси и настройките за оторизация. Изпълнението в контейнер е отделно от тестовете на Maven.
Изпълнението в контейнер е отделно от тестовете на Maven.

## Отстраняване на неизправности

### Често срещани проблеми със свързването към модела

1. **Грешки при удостоверяване**: Потвърдете, че `AZURE_OPENAI_API_KEY` принадлежи към ресурса, посочен от
   ресурса, идентифициран чрез `AZURE_OPENAI_ENDPOINT`.
2. **Разполагането не е намерено**: Потвърдете, че `AZURE_OPENAI_DEPLOYMENT` съвпада точно с
   името на разполагането в Microsoft Foundry.
3. **Ограничаване на честотата на заявките**: Проверете квотата за разполагане и опитайте отново след интервала,
   посочен от услугата.
4. **Отказана е връзката с калкулатора**: Потвърдете, че сървърът работи на порт
   8080. Клиентът LangChain4j използва `localhost`, докато сървърът приема заявки на
   IPv4 loopback (`127.0.0.1`). Ако `localhost` на вашата машина се разрешава до IPv6,
   настройте Java да предпочита IPv4, преди да стартирате Maven клиента:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   В POSIX обвивка използвайте
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` вместо това.

За повече помощ вижте
[документацията на LangChain4j](https://github.com/langchain4j/langchain4j) и
[документацията на Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## Проверка на знанията

Нужен ли е активен модел, за да премине локален тест? Не. Тестовете на Maven
използват локални фикстури; за директни извиквания към модела са нужни отделни идентификационни данни и разполагане.

## Обобщение

Калкулаторът предоставя аритметични инструменти чрез локален Streamable HTTP. Офлайн
тестовете проверяват MCP услугата отделно от незадължителния клиент с модел.

## Какво следва

Продължете с [първия си клиент](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->