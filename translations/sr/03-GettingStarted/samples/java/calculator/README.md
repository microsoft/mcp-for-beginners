# Основна услуга MCP калкулатора

> [!NOTE]
> Ова лекција је усмерена на [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Користите Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 и LangChain4j 1.24.1.
> Транспорт `MODERN` обрађује независне POST захтеве на `/mcp`.

Ова услуга пружа основне операције калкулатора путем протокола Model Context Protocol (MCP) користећи Spring Boot са WebFlux Streamable HTTP транспортом. Замишљена је као једноставан пример за почетнике који уче о имплементацијама протокола MCP.

За више информација погледајте [Почетни пакет за MCP сервер](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) референтну документацију.

## Шта ћете научити

Направите локални сервер калкулатора, откријте његове алате и разликујте
офлајн тест протокола од клијента који користи модел.

## Предуслови

Погледајте [лекцију о првом серверу](../../../01-first-server/README.md) и
инсталирајте Java 25. Укључени Maven омотач преузима Maven када је потребно.
За Inspector је потребан Node.js 26.14.0; опционалном клијенту модела потребни су и
Microsoft Foundry применa и акредитиви.

## Преглед

Услуга приказује:
- Подршку за Streamable HTTP транспорт (`/mcp` крајњу тачку)
- Аутоматску регистрацију алата помоћу Spring AI `@Tool` анотације
- Основне функције калкулатора:
  - Сабирање, одузимање, множење, дељење
  - Степеновање и квадратни корен
  - Остатак при дељењу (остатак) и апсолутну вредност
  - Функцију помоћи са описима операција

## Коришћење услуге

Услуга излаже следеће API крајње тачке путем MCP протокола:

- `add(a, b)`: Сабира два броја
- `subtract(a, b)`: Одузима други број од првог
- `multiply(a, b)`: Множи два броја
- `divide(a, b)`: Дели први број другим (уз проверу дељења нулом)
- `power(base, exponent)`: Израчунава степен броја
- `squareRoot(number)`: Израчунава квадратни корен (уз проверу негативног броја)
- `modulus(a, b)`: Израчунава остатак при дељењу
- `absolute(number)`: Израчунава апсолутну вредност
- `help()`: Приказује информације о доступним операцијама

## Тестни клијент

Једноставан тестни клијент је укључен у `com.microsoft.mcp.sample.client` пакет. Класа `SDKClient` приказује доступне операције услуге калкулатора.

## Коришћење клијента LangChain4j

Пројекат садржи пример клијента LangChain4j у
`com.microsoft.mcp.sample.client.LangChain4jClient` који показује како да
интегришете услугу калкулатора са моделом Microsoft Foundry.

### Предуслови

1. Направите ресурс Microsoft Foundry и примените активан модел, као што је
   `gpt-5.1`.
2. Подесите крајњу тачку модела, API кључ и назив примене:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   У PowerShell-у користите:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Проверите
   [распоред повлачења модела Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   пре него што изаберете примену.
4. Уверите се да сервер калкулатора ради на `localhost:8080`.

### Покретање клијента LangChain4j

Овај пример приказује:
- Повезивање са MCP сервером калкулатора путем Streamable HTTP транспорта (`http://localhost:8080/mcp`)
- Коришћење LangChain4j за прављење четбота који користи операције калкулатора
- Интеграцију са примењеним моделом Microsoft Foundry

Клијент шаље следеће пробне упите ради приказа функционалности:
1. Израчунавање збира два броја
2. Проналажење квадратног корена броја
3. Добијање информација помоћи о доступним операцијама калкулатора

Док сервер ради, отворите други терминал у директоријуму овог пројекта и
покрените клијента. Клијент се налази у тестним изворним датотекама, па му је потребна
путања класа за тестирање:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

У PowerShell-у користите:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Погледајте излаз конзоле да бисте видели како модел користи алате калкулатора.
Одговори зависе од примењеног модела. Клијент бележи захтеве и
одговоре, зато немојте делити евиденције које садрже осетљиве информације.

### Конфигурација модела Microsoft Foundry

Клијент LangChain4j користи крајњу тачку компатибилну са Azure OpenAI v1 коју излаже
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

`AZURE_OPENAI_DEPLOYMENT` мора да се подудара са именом додељеним моделу приликом
примене, које се може разликовати од имена основног модела.

## Зависности

Пројекат захтева следеће кључне зависности:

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

Сервер прелази на Streamable HTTP транспорт у `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Изградња пројекта

Изградите пројекат помоћу Maven-а:
```bash
./mvnw clean verify
```

У оперативном систему Windows покрените `.\mvnw.cmd clean verify`. Тестови покрећу насумични loopback
порт и користе MCP Java SDK 2.2.0 и LangChain4j 1.24.1 за откривање и позивање
сваког алата калкулатора.
Акредитиви за облак нису потребни. Позиви Microsoft Foundry-ју уживо остају
засебан корак који захтева акредитиве.

Сервер се везује за `127.0.0.1` и проверава Host и Origin заглавља у односу на
loopback спискове дозвољених вредности. Сваки захтев носи сопствену верзију и могућности.

## Покретање сервера

### Коришћење Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Коришћење MCP Inspector-а

MCP Inspector је користан алат за интеракцију са MCP услугама. Да бисте га користили са овом услугом калкулатора:

1. **Инсталирајте и покрените MCP Inspector** у новом прозору терминала:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Отворите веб-интерфејс** кликом на URL који апликација прикаже (обично http://localhost:6274)

3. **Конфигуришите везу**:
   - Подесите тип транспорта на „Streamable HTTP“
   - Подесите URL на MCP крајњу тачку покренутог сервера: `http://127.0.0.1:8080/mcp`
   - Кликните на „Connect“

4. **Користите алате**:
   - Кликните на „List Tools“ да бисте видели доступне операције калкулатора
   - Изаберите алат и кликните на „Run Tool“ да бисте извршили операцију

Следећи историјски снимак екрана из Inspector v0.10.2 приказује само `divide`
резултат. Његов SSE транспорт и `/sse` URL нису део тренутног подешавања наведеног изнад.

![Старији Inspector приказује дељење 1 са 2 и успешан резултат 0,50.](../../../../../../translated_images/sr/tool.c75a0b2380efcf1a.webp)

За детерминистичку проверу тренутног протокола из командне линије, изричито наведите верзију протокола:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Алат враћа `5.00 + 3.00 = 8.00`. Циљеви Inspector-а наведени ручно иначе
подразумевано користе старију верзију протокола.

### Коришћење Docker-а

Пројекат садржи Dockerfile за постављање у контејнер:

1. **Изградите Docker слику**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Покрените Docker контејнер**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Тиме ће се:
- Изградити Docker слика у више фаза са Maven 3.9.16 и Eclipse Temurin 25
- Направити оптимизована слика контејнера
- Изложити услуга на порту 8080
- Покренути MCP калкулатор унутар контејнера

Услузи можете приступити на `http://localhost:8080` када се контејнер покрене.
`SERVER_ADDRESS` омогућава прослеђивање портова контејнера; објављени порт хоста
остаје доступан само преко loopback адресе. Пре било каквог
постављања ван локалног окружења проверите спискове дозвољених вредности и ауторизацију. Покретање у контејнеру је одвојено од Maven тестова.

## Решавање проблема

### Уобичајени проблеми са повезивањем модела

1. **Грешке при аутентификацији**: Проверите да `AZURE_OPENAI_API_KEY` припада
   ресурсу означеном са `AZURE_OPENAI_ENDPOINT`.
2. **Примена није пронађена**: Проверите да `AZURE_OPENAI_DEPLOYMENT` се тачно подудара са
   називом примене у Microsoft Foundry-ју.
3. **Ограничење броја захтева**: Проверите квоту примене и покушајте поново након интервала
   који је вратила услуга.
4. **Веза са калкулатором је одбијена**: Проверите да ли сервер ради на порту
   8080. Клијент LangChain4j користи `localhost`, док сервер слуша на
   IPv4 loopback адреси (`127.0.0.1`). Ако се `localhost` на вашем рачунару разрешава на IPv6
   адресу, подесите Java да даје предност IPv4 пре покретања Maven клијента:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   У POSIX љусци користите
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` уместо тога.

За додатну помоћ погледајте
[документацију LangChain4j](https://github.com/langchain4j/langchain4j) и
[документацију Microsoft Foundry-ја](https://learn.microsoft.com/azure/ai-foundry/).

## Проверите своје разумевање

Да ли успешан локални тест захтева активну примену модела? Не. Maven тестови
користе локалне фикстуре; за позиве моделу уживо потребни су засебни акредитиви и примена.

## Сажетак

Калкулатор излаже аритметичке алате преко локалног Streamable HTTP транспорта. Офлајн
тестови испитују MCP услугу независно од опционалног клијента модела.

## Шта следи

Наставите са [својим првим клијентом](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->