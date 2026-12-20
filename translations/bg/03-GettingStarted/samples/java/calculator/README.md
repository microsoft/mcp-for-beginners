# Основна MCP услуга за калкулатор

> [!NOTE]
> Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Използвайте Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 и LangChain4j 1.24.1.
> Транспортът `MODERN` обслужва независими POST заявки на `/mcp`.

Тази услуга предоставя основни операции с калкулатор чрез протокола Model Context Protocol (MCP) с помощта на Spring Boot и транспорта Streamable HTTP на WebFlux. Тя е замислена като прост пример за начинаещи, които се запознават с реализациите на MCP.

За повече информация вижте [справочната документация за MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) .

## Какво ще научите

Да създадете локален сървър за калкулатор, да откривате инструментите му и да разграничавате
офлайн тест на протокола от клиент, свързан с модел.

## Предварителни изисквания

Прегледайте [урока за първия сървър](../../../01-first-server/README.md) и
инсталирайте Java 25. Включеният Maven wrapper изтегля Maven при необходимост.
Inspector изисква Node.js 26.14.0; за незадължителния клиент с модел е необходима и
инсталация на Microsoft Foundry и идентификационни данни.

## Общ преглед

Услугата демонстрира:
- Поддръжка на транспорта Streamable HTTP (`/mcp` крайна точка)
- Автоматична регистрация на инструменти чрез `@Tool` анотациите на Spring AI
- Основни функции на калкулатора:
  - Събиране, изваждане, умножение и деление
  - Повдигане на степен и квадратен корен
  - Модулно деление (остатък) и абсолютна стойност
  - Функция за помощ с описания на операциите

## Използване на услугата

Услугата предоставя следните крайни точки на API чрез протокола MCP:

- `add(a, b)`: Събира две числа
- `subtract(a, b)`: Изважда второто число от първото
- `multiply(a, b)`: Умножава две числа
- `divide(a, b)`: Деление на първото число на второто (с проверка за деление на нула)
- `power(base, exponent)`: Изчислява степен на число
- `squareRoot(number)`: Изчислява квадратен корен (с проверка за отрицателно число)
- `modulus(a, b)`: Изчислява остатъка при деление
- `absolute(number)`: Изчислява абсолютната стойност
- `help()`: Предоставя информация за наличните операции

## Тестов клиент

В пакета е включен прост тестов клиент `com.microsoft.mcp.sample.client` . Класът `SDKClient` демонстрира наличните операции на услугата за калкулатор.

## Използване на клиента LangChain4j

Проектът включва примерен клиент LangChain4j в
`com.microsoft.mcp.sample.client.LangChain4jClient` който демонстрира как да
интегрирате услугата за калкулатор с модел на Microsoft Foundry.

### Предварителни изисквания

1. Създайте ресурс на Microsoft Foundry и разположете активен модел, например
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
   [графика за извеждане от употреба на моделите на Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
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
път до класовете за тестове:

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

Проверете изхода на конзолата, за да видите как моделът използва инструментите на калкулатора.
Отговорите зависят от разположения модел. Клиентът записва заявките и
отговорите в журнала, затова не споделяйте журнали, съдържащи поверителна информация.

### Конфигуриране на модел в Microsoft Foundry

Клиентът LangChain4j използва крайната точка, съвместима с Azure OpenAI v1, предоставена от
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

`AZURE_OPENAI_DEPLOYMENT` трябва да съвпада с името, зададено при разполагането на модела
, което може да се различава от името на базовия модел.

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

В Windows изпълнете `.\mvnw.cmd clean verify`. Тестовете стартират на случаен принцип избран loopback
порт и използват MCP Java SDK 2.2.0 и LangChain4j 1.24.1, за да открият и извикат
всеки инструмент на калкулатора.
Не са необходими идентификационни данни за облака. Извикванията към Microsoft Foundry в реално време остават
отделна стъпка, изискваща идентификационни данни.

Сървърът се свързва към `127.0.0.1` и проверява заглавките Host и Origin спрямо списъци с разрешени loopback адреси. Всяка заявка носи собствените си версия и възможности.
Всяка заявка носи собствените си версия и възможности.

## Стартиране на сървъра

### Използване на Java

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
   - Задайте URL адреса на MCP крайната точка на работещия сървър: `http://127.0.0.1:8080/mcp`
   - Щракнете върху „Connect“

4. **Използвайте инструментите**:
   - Щракнете върху „List Tools“, за да видите наличните операции на калкулатора
   - Изберете инструмент и щракнете върху „Run Tool“, за да изпълните операция

Следната историческа екранна снимка на Inspector v0.10.2 показва само `divide`
резултат. Нейният SSE транспорт и `/sse` URL адрес не съответстват на текущата настройка по-горе.

![По-стара версия на Inspector, показваща успешно деление на 1 на 2 с резултат 0.50.](../../../../../../translated_images/bg/tool.c75a0b2380efcf1a.webp)

За детерминирана проверка през текущия протокол от командния ред задайте изрично ерата на протокола:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Инструментът връща `5.00 + 3.00 = 8.00`. В противен случай целите, зададени ръчно в Inspector,
по подразбиране използват по-старата ера на протокола.

### Използване на Docker

Проектът включва Dockerfile за разполагане в контейнер:

1. **Създаване на Docker образ**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Стартиране на Docker контейнера**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Това ще:
- Създаде многоетапен Docker образ с Maven 3.9.16 и Eclipse Temurin 25
- Създаде оптимизиран образ на контейнера
- Изложи услугата на порт 8080
- Стартира услугата MCP за калкулатор в контейнера

Можете да получите достъп до услугата на `http://localhost:8080` след стартирането на контейнера.
`SERVER_ADDRESS` позволява препращане на портове на контейнера; публикуваният порт на хоста
остава ограничен до loopback интерфейса. Прегледайте списъците с разрешени адреси и оторизацията, преди да разполагате извън локалната машина. Изпълнението в контейнер е отделно от тестовете на Maven.
Изпълнението в контейнер е отделно от тестовете на Maven.

## Отстраняване на неизправности

### Често срещани проблеми с връзката към модела

1. **Грешки при удостоверяване**: Потвърдете, че `AZURE_OPENAI_API_KEY` принадлежи на
   ресурса, идентифициран чрез `AZURE_OPENAI_ENDPOINT`.
2. **Разполагането не е намерено**: Потвърдете, че `AZURE_OPENAI_DEPLOYMENT` съвпада точно с
   името на разполагането в Microsoft Foundry.
3. **Ограничаване на честотата на заявките**: Проверете квотата на разполагането и опитайте отново след интервала
   върнат от услугата.
4. **Отказана връзка с калкулатора**: Потвърдете, че сървърът работи на порт
   8080. Клиентът LangChain4j използва `localhost`, а сървърът слуша на
   IPv4 loopback интерфейс (`127.0.0.1`). Ако `localhost` се преобразува към IPv6 на вашата
   машина, конфигурирайте Java да предпочита IPv4, преди да стартирате Maven клиента:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   В POSIX обвивка използвайте
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` вместо това.

За повече помощ вижте документацията за
[LangChain4j](https://github.com/langchain4j/langchain4j) и
[Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## Проверка на разбирането

Изисква ли успешният локален тест работещо разполагане на модел? Не. Тестовете на Maven
използват локални заместители; извикванията към работещ модел изискват отделни идентификационни данни и разполагане.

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