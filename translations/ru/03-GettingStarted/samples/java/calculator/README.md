# Сервис MCP-калькулятора

> [!NOTE]
> Этот урок ориентирован на [спецификацию MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Используйте Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 и LangChain4j 1.24.1.
> Транспорт `MODERN` обслуживает независимые POST-запросы по адресу `/mcp`.

Этот сервис предоставляет базовые операции калькулятора через Model Context Protocol (MCP) на базе Spring Boot с транспортом WebFlux Streamable HTTP. Это простой пример для новичков, которые изучают реализацию MCP.

Дополнительную информацию см. в [руководстве по MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) .

## Чему вы научитесь

Создадите локальный сервер-калькулятор, узнаете, как находить его инструменты, и отличать
автономный тест протокола от клиента, использующего модель.

## Предварительные требования

Ознакомьтесь с [уроком о создании первого сервера](../../../01-first-server/README.md) и
установите Java 25. Включённая оболочка Maven при необходимости загрузит Maven.
Для Inspector требуется Node.js 26.14.0; для дополнительного клиента модели также нужны
развёртывание Microsoft Foundry и учётные данные.

## Обзор

Сервис демонстрирует:
- поддержку транспорта Streamable HTTP (`/mcp` конечной точки)
- автоматическую регистрацию инструментов с помощью `@Tool` аннотации Spring AI
- базовые функции калькулятора:
  - сложение, вычитание, умножение и деление
  - возведение в степень и извлечение квадратного корня
  - вычисление остатка от деления (остатка) и абсолютного значения
  - функцию справки с описаниями операций

## Использование сервиса

Сервис предоставляет через протокол MCP следующие конечные точки API:

- `add(a, b)`: сложить два числа
- `subtract(a, b)`: вычесть второе число из первого
- `multiply(a, b)`: умножить два числа
- `divide(a, b)`: разделить первое число на второе (с проверкой деления на ноль)
- `power(base, exponent)`: вычислить степень числа
- `squareRoot(number)`: извлечь квадратный корень (с проверкой на отрицательное число)
- `modulus(a, b)`: вычислить остаток от деления
- `absolute(number)`: вычислить абсолютное значение
- `help()`: получить сведения о доступных операциях

## Тестовый клиент

В пакет включён простой тестовый клиент `com.microsoft.mcp.sample.client` . Класс `SDKClient` демонстрирует доступные операции сервиса-калькулятора.

## Использование клиента LangChain4j

В проект включён пример клиентского приложения LangChain4j в файле
`com.microsoft.mcp.sample.client.LangChain4jClient` , который демонстрирует, как
интегрировать сервис-калькулятор с моделью Microsoft Foundry.

### Предварительные требования

1. Создайте ресурс Microsoft Foundry и разверните активную модель, например
   `gpt-5.1`.
2. Укажите конечную точку модели, ключ API и имя развёртывания:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   В PowerShell выполните:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Перед выбором развёртывания проверьте
   [график вывода моделей Microsoft Foundry из эксплуатации](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   .
4. Убедитесь, что сервер-калькулятор запущен на `localhost:8080`.

### Запуск клиента LangChain4j

Этот пример демонстрирует:
- подключение к серверу MCP-калькулятора через транспорт Streamable HTTP (`http://localhost:8080/mcp`)
- использование LangChain4j для создания чат-бота, работающего с операциями калькулятора
- интеграцию с развёрнутой моделью Microsoft Foundry

Для демонстрации функций клиент отправляет следующие примеры запросов:
1. вычисление суммы двух чисел
2. извлечение квадратного корня из числа
3. получение справки о доступных операциях калькулятора

Когда сервер запущен, откройте второй терминал в каталоге проекта и
запустите клиент. Клиент находится в тестовых исходных файлах, поэтому ему нужен
путь к классам тестов:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

В PowerShell выполните:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Просмотрите вывод в консоли, чтобы увидеть, как модель использует инструменты калькулятора.
Ответы зависят от развёрнутой модели. Клиент записывает запросы и
ответы в журнал, поэтому не передавайте журналы, содержащие конфиденциальную информацию.

### Настройка модели Microsoft Foundry

Клиент LangChain4j использует конечную точку, совместимую с Azure OpenAI v1, предоставляемую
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

`AZURE_OPENAI_DEPLOYMENT` должно совпадать с именем, присвоенным модели при
развёртывании; оно может отличаться от имени базовой модели.

## Зависимости

Для проекта требуются следующие основные зависимости:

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

Сервер переключается на транспорт Streamable HTTP в `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Сборка проекта

Соберите проект с помощью Maven:
```bash
./mvnw clean verify
```

В Windows выполните `.\mvnw.cmd clean verify`. Тесты запускаются на случайном локальном порту
и используют MCP Java SDK 2.2.0 и LangChain4j 1.24.1 для обнаружения и вызова
всех инструментов калькулятора.
Учётные данные облачных сервисов не требуются. Вызовы Microsoft Foundry в реальном времени —
это отдельный шаг, требующий учётных данных.

Сервер привязывается к `127.0.0.1` и проверяет заголовки Host и Origin по спискам разрешённых значений
. Каждый запрос содержит собственные версию и набор возможностей.

## Запуск сервера

### Использование Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Использование MCP Inspector

MCP Inspector — удобный инструмент для взаимодействия с сервисами MCP. Чтобы использовать его с этим сервисом-калькулятором:

1. **Установите и запустите MCP Inspector** в новом окне терминала:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Откройте веб-интерфейс** нажав на URL, отображаемый приложением (обычно http://localhost:6274)

3. **Настройте подключение**:
   - Выберите тип транспорта «Streamable HTTP»
   - Укажите URL конечной точки MCP запущенного сервера: `http://127.0.0.1:8080/mcp`
   - Нажмите «Connect»

4. **Используйте инструменты**:
   - Нажмите «List Tools», чтобы увидеть доступные операции калькулятора
   - Выберите инструмент и нажмите «Run Tool», чтобы выполнить операцию

На следующем историческом снимке экрана Inspector v0.10.2 показан только `divide`
результат. Используемые там транспорт SSE и `/sse` URL не относятся к текущей конфигурации выше.

![Старая версия Inspector: деление 1 на 2 с успешным результатом 0,50.](../../../../../../translated_images/ru/tool.c75a0b2380efcf1a.webp)

Чтобы выполнить детерминированную проверку текущего протокола из командной строки, явно укажите его версию:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Инструмент возвращает `5.00 + 3.00 = 8.00`. В противном случае для целевых адресов Inspector, заданных вручную,
по умолчанию используется более старая версия протокола.

### Использование Docker

В проект включён Dockerfile для развёртывания в контейнере:

1. **Соберите образ Docker**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Запустите контейнер Docker**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

При этом будут выполнены следующие действия:
- Сборка многоэтапного образа Docker с Maven 3.9.16 и Eclipse Temurin 25
- Создание оптимизированного образа контейнера
- Предоставление доступа к сервису через порт 8080
- Запуск сервиса MCP-калькулятора в контейнере

Получить доступ к сервису можно по адресу `http://localhost:8080` после запуска контейнера.
`SERVER_ADDRESS` разрешает перенаправление портов контейнера; опубликованный порт узла
остаётся доступным только через loopback. Перед любым развёртыванием за пределами локального компьютера проверьте списки разрешённых значений и настройки авторизации.
Запуск в контейнере не связан с тестами Maven.

## Устранение неполадок

### Распространённые проблемы с подключением к модели

1. **Ошибки аутентификации**: Убедитесь, что `AZURE_OPENAI_API_KEY` относится к
   ресурсу, указанному в `AZURE_OPENAI_ENDPOINT`.
2. **Развёртывание не найдено**: Убедитесь, что `AZURE_OPENAI_DEPLOYMENT` точно совпадает с
   именем развёртывания в Microsoft Foundry.
3. **Ограничение частоты запросов**: Проверьте квоту развёртывания и повторите запрос по истечении интервала
   ожидания, указанного сервисом.
4. **Отказ в подключении к калькулятору**: Убедитесь, что сервер запущен на порту
   8080. Клиент LangChain4j использует `localhost`, а сервер прослушивает
   локальный интерфейс IPv4 (`127.0.0.1`). Если `localhost` на вашем компьютере разрешается в адрес IPv6,
   перед запуском клиента Maven настройте Java на предпочтительное использование IPv4:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   В оболочке POSIX выполните
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` вместо этого.

Дополнительную помощь см. в
[документации LangChain4j](https://github.com/langchain4j/langchain4j) и
[документации Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## Проверьте свои знания

Нужна ли работающая модель для успешного прохождения локального теста? Нет. В тестах Maven
используются локальные имитации; для вызовов работающей модели отдельно нужны учётные данные и развёрнутая модель.

## Итоги

Калькулятор предоставляет арифметические инструменты через локальный транспорт Streamable HTTP. Автономные
тесты проверяют сервис MCP отдельно от дополнительного клиента модели.

## Что дальше

Продолжите изучение с [создания первого клиента](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->