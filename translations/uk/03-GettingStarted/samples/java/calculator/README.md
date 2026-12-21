# Служба MCP простого калькулятора

> [!NOTE]
> Цей урок орієнтовано на [специфікацію MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Використовуйте Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 і LangChain4j 1.24.1.
> Транспорт `MODERN` обслуговує окремі POST-запити за адресою `/mcp`.

Ця служба надає базові операції калькулятора через Model Context Protocol (MCP) за допомогою Spring Boot із транспортом WebFlux Streamable HTTP. Це простий приклад для початківців, які вивчають реалізації MCP.

Докладніші відомості див. у [довідковій документації MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) .

## Чого ви навчитеся

Створювати локальний сервер калькулятора, знаходити його інструменти та розрізняти
офлайновий тест протоколу й клієнт, що використовує модель.

## Попередні вимоги

Перегляньте [урок про перший сервер](../../../01-first-server/README.md) і
встановіть Java 25. За потреби вбудована оболонка Maven завантажить Maven.
Для Inspector потрібен Node.js 26.14.0; необов’язковому клієнту моделі також потрібні
розгортання Microsoft Foundry та облікові дані.

## Огляд

Служба демонструє:
- Підтримку транспорту Streamable HTTP (`/mcp` кінцеву точку)
- Автоматичну реєстрацію інструментів за допомогою `@Tool` анотації Spring AI
- Базові функції калькулятора:
  - Додавання, віднімання, множення, ділення
  - Піднесення до степеня та добування квадратного кореня
  - Остачу від ділення (остачу) й абсолютне значення
  - Довідкову функцію з описами операцій

## Використання служби

Служба надає такі кінцеві точки API через протокол MCP:

- `add(a, b)`: додавання двох чисел
- `subtract(a, b)`: віднімання другого числа від першого
- `multiply(a, b)`: множення двох чисел
- `divide(a, b)`: ділення першого числа на друге (із перевіркою на нуль)
- `power(base, exponent)`: обчислення степеня числа
- `squareRoot(number)`: обчислення квадратного кореня (із перевіркою на від’ємне число)
- `modulus(a, b)`: обчислення остачі від ділення
- `absolute(number)`: обчислення абсолютного значення
- `help()`: отримання інформації про доступні операції

## Тестовий клієнт

До складу `com.microsoft.mcp.sample.client` пакета входить простий тестовий клієнт. Клас `SDKClient` демонструє доступні операції служби калькулятора.

## Використання клієнта LangChain4j

Проєкт містить приклад клієнта LangChain4j у
`com.microsoft.mcp.sample.client.LangChain4jClient` , який демонструє, як
інтегрувати службу калькулятора з моделлю Microsoft Foundry.

### Попередні вимоги

1. Створіть ресурс Microsoft Foundry і розгорніть активну модель, наприклад
   `gpt-5.1`.
2. Задайте кінцеву точку моделі, ключ API та назву розгортання:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   У PowerShell виконайте:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Перевірте
   [розклад виведення моделей Microsoft Foundry з експлуатації](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   перш ніж вибирати розгортання.
4. Переконайтеся, що сервер калькулятора запущено на `localhost:8080`.

### Запуск клієнта LangChain4j

Цей приклад демонструє:
- Підключення до сервера MCP-калькулятора через транспорт Streamable HTTP (`http://localhost:8080/mcp`)
- Використання LangChain4j для створення чат-бота, який застосовує операції калькулятора
- Інтеграцію з розгорнутою моделлю Microsoft Foundry

Щоб продемонструвати функціональність, клієнт надсилає такі приклади запитів:
1. Обчислення суми двох чисел
2. Добування квадратного кореня з числа
3. Отримання довідкової інформації про доступні операції калькулятора

Коли сервер запущено, відкрийте другий термінал у каталозі цього проєкту й
запустіть клієнт. Клієнт розміщений у тестових вихідних файлах, тому йому потрібен
classpath тестів:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

У PowerShell виконайте:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Перегляньте вивід консолі, щоб побачити, як модель використовує інструменти калькулятора.
Відповіді залежать від розгорнутої моделі. Клієнт записує запити й
відповіді в журнал, тому не поширюйте журнали з конфіденційною інформацією.

### Налаштування моделі Microsoft Foundry

Клієнт LangChain4j використовує кінцеву точку, сумісну з Azure OpenAI v1, яку надає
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

`AZURE_OPENAI_DEPLOYMENT` має відповідати назві, призначеній під час розгортання моделі,
яка може відрізнятися від назви базової моделі.

## Залежності

Проєкт потребує таких основних залежностей:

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

Сервер переходить на транспорт Streamable HTTP у `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Збірка проєкту

Зберіть проєкт за допомогою Maven:
```bash
./mvnw clean verify
```

У Windows виконайте `.\mvnw.cmd clean verify`. Тести запускаються на випадковому локальному
порті та використовують MCP Java SDK 2.2.0 і LangChain4j 1.24.1, щоб знаходити й викликати
усі інструменти калькулятора.
Облікові дані хмарних служб не потрібні. Виклики Microsoft Foundry у реальному часі — це
окремий крок, що потребує облікових даних.

Сервер прив’язується до `127.0.0.1` і перевіряє заголовки Host та Origin за списками дозволених локальних адрес. Кожен запит містить власну версію та можливості.
Кожен запит несе власні дані про версію та можливості.

## Запуск сервера

### Використання Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Використання MCP Inspector

MCP Inspector — зручний інструмент для взаємодії зі службами MCP. Щоб скористатися ним із цією службою калькулятора:

1. **Встановіть і запустіть MCP Inspector** у новому вікні термінала:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Відкрийте вебінтерфейс** натиснувши URL-адресу, яку показує застосунок (зазвичай http://localhost:6274)

3. **Налаштуйте підключення**:
   - Установіть тип транспорту «Streamable HTTP»
   - Укажіть URL-адресу кінцевої точки MCP запущеного сервера: `http://127.0.0.1:8080/mcp`
   - Натисніть «Connect»

4. **Використовуйте інструменти**:
   - Натисніть «List Tools», щоб переглянути доступні операції калькулятора
   - Виберіть інструмент і натисніть «Run Tool», щоб виконати операцію

На наведеному нижче історичному знімку екрана Inspector v0.10.2 показано лише `divide`
результат. Його транспорт SSE та `/sse` URL-адреса не відповідають поточному налаштуванню вище.

![Стара версія Inspector: ділення 1 на 2 із успішним результатом 0.50.](../../../../../../translated_images/uk/tool.c75a0b2380efcf1a.webp)

Для детермінованої перевірки CLI з поточним протоколом явно вкажіть епоху протоколу:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Інструмент повертає `5.00 + 3.00 = 8.00`. Якщо ціль Inspector задано довільно, за замовчуванням
використовується старіша епоха протоколу.

### Використання Docker

Проєкт містить Dockerfile для розгортання в контейнері:

1. **Зберіть образ Docker**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Запустіть контейнер Docker**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Це виконає такі дії:
- Збере багатоетапний образ Docker із Maven 3.9.16 та Eclipse Temurin 25
- Створить оптимізований образ контейнера
- Відкриє доступ до служби через порт 8080
- Запустить службу MCP-калькулятора всередині контейнера

Служба буде доступна за адресою `http://localhost:8080` після запуску контейнера.
`SERVER_ADDRESS` дозволяє перенаправляти порт контейнера; опублікований порт вузла
залишається доступним лише через loopback. Перш ніж розгортати службу
поза локальним середовищем, перегляньте списки дозволених адрес і налаштування авторизації. Запуск у контейнері не пов’язаний із тестами Maven.

## Усунення несправностей

### Поширені проблеми з підключенням до моделі

1. **Помилки автентифікації**: Переконайтеся, що `AZURE_OPENAI_API_KEY` належить
   ресурсу, визначеному як `AZURE_OPENAI_ENDPOINT`.
2. **Розгортання не знайдено**: Переконайтеся, що `AZURE_OPENAI_DEPLOYMENT` точно відповідає
   назві розгортання в Microsoft Foundry.
3. **Обмеження частоти запитів**: Перевірте квоту розгортання та повторіть спробу після інтервалу
   очікування, вказаного службою.
4. **Не вдалося підключитися до калькулятора**: Переконайтеся, що сервер працює на порту
   8080. Клієнт LangChain4j використовує `localhost`, тоді як сервер прослуховує
   адресу IPv4 loopback (`127.0.0.1`). Якщо `localhost` на вашому
   комп’ютері адресується через IPv6, налаштуйте Java на надання переваги IPv4 перед запуском клієнта Maven:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   У POSIX-оболонці виконайте
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` замість цього.

Докладніші відомості див. у
[документації LangChain4j](https://github.com/langchain4j/langchain4j) та
[документації Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## Перевірте свої знання

Чи потрібне активне розгортання моделі для успішного локального тесту? Ні. Тести Maven
використовують локальні фікстури; для викликів моделі в реальному часі потрібні окремі облікові дані й розгортання.

## Підсумок

Калькулятор надає арифметичні інструменти через локальний транспорт Streamable HTTP. Офлайнові
тести перевіряють службу MCP окремо від необов’язкового клієнта моделі.

## Що далі

Продовжте з уроком [про ваш перший клієнт](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->