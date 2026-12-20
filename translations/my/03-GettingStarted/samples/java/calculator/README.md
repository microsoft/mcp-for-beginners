# အခြေခံတွက်ချက်စက် MCP ဝန်ဆောင်မှု

> [!NOTE]
> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Java 25 LTS ကို အသုံးပြုပါ (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0၊ MCP Java SDK 2.2.0 နှင့် LangChain4j 1.24.1 ကို အသုံးပြုပါ။
> ဤ `MODERN` သယ်ယူပို့ဆောင်ရေးစနစ်သည် သီးခြား POST တောင်းဆိုမှုများကို `/mcp`.

ဤဝန်ဆောင်မှုသည် Model Context Protocol (MCP) ကို အသုံးပြု၍ Spring Boot နှင့် WebFlux Streamable HTTP သယ်ယူပို့ဆောင်ရေးစနစ်မှတစ်ဆင့် အခြေခံတွက်ချက်စက်လုပ်ဆောင်ချက်များကို ပံ့ပိုးပေးသည်။ MCP အကောင်အထည်ဖော်မှုများကို လေ့လာနေသော စတင်သူများအတွက် ရိုးရှင်းသော ဥပမာတစ်ခုအဖြစ် ဒီဇိုင်းထုတ်ထားသည်။

နောက်ထပ်အချက်အလက်များအတွက် [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) ကိုးကားစာတမ်းကို ကြည့်ပါ။

## သင်ယူရမည့်အချက်များ

စက်တွင်းသုံးတွက်ချက်စက်ဆာဗာတစ်ခု တည်ဆောက်ခြင်း၊ ၎င်း၏ tools များကို ရှာဖွေခြင်းနှင့်
အော့ဖ်လိုင်း ပရိုတိုကောစမ်းသပ်မှုကို မော်ဒယ်အခြေပြု client မှ ခွဲခြားသိမြင်ခြင်း။

## လိုအပ်ချက်များ

ဤ [ပထမဆုံး server သင်ခန်းစာ](../../../01-first-server/README.md) ကို ပြန်လည်လေ့လာပြီး
Java 25 ကို ထည့်သွင်းပါ။ လိုအပ်ပါက ပါဝင်သော Maven wrapper က Maven ကို ဒေါင်းလုဒ်လုပ်ပေးမည်။
Inspector အတွက် Node.js 26.14.0 လိုအပ်ပြီး ရွေးချယ်နိုင်သော မော်ဒယ် client အတွက်လည်း
Microsoft Foundry deployment နှင့် အထောက်အထားများ လိုအပ်သည်။

## ခြုံငုံသုံးသပ်ချက်

ဤဝန်ဆောင်မှုတွင် အောက်ပါတို့ကို ပြသထားသည်-
- Streamable HTTP သယ်ယူပို့ဆောင်ရေးစနစ်ကို ပံ့ပိုးခြင်း (`/mcp` endpoint)
- Spring AI ၏ `@Tool` annotation ကို အသုံးပြု၍ tools များကို အလိုအလျောက် မှတ်ပုံတင်ခြင်း
- အခြေခံတွက်ချက်စက်လုပ်ဆောင်ချက်များ-
  - ပေါင်းခြင်း၊ နုတ်ခြင်း၊ မြှောက်ခြင်း၊ စားခြင်း
  - ထပ်ကိန်းတွက်ခြင်းနှင့် နှစ်ထပ်ကိန်းရင်းတွက်ခြင်း
  - စားကြွင်းတွက်ခြင်း (ကြွင်း) နှင့် ပကတိတန်ဖိုးတွက်ခြင်း
  - လုပ်ဆောင်ချက်များအကြောင်း ဖော်ပြချက်များကို ရယူရန် အကူအညီလုပ်ဆောင်ချက်

## ဝန်ဆောင်မှုကို အသုံးပြုခြင်း

ဝန်ဆောင်မှုသည် MCP ပရိုတိုကောမှတစ်ဆင့် အောက်ပါ API endpoint များကို ဖော်ထုတ်ပေးသည်-

- `add(a, b)`: ဂဏန်းနှစ်ခုကို ပေါင်းခြင်း
- `subtract(a, b)`: ဒုတိယဂဏန်းကို ပထမဂဏန်းမှ နုတ်ခြင်း
- `multiply(a, b)`: ဂဏန်းနှစ်ခုကို မြှောက်ခြင်း
- `divide(a, b)`: ပထမဂဏန်းကို ဒုတိယဂဏန်းဖြင့် စားခြင်း ((သုညဖြင့်စားမှုကို စစ်ဆေးခြင်း))
- `power(base, exponent)`: ဂဏန်းတစ်ခု၏ ထပ်ကိန်းကို တွက်ခြင်း
- `squareRoot(number)`: ဂဏန်းတစ်ခု၏ နှစ်ထပ်ကိန်းရင်းကို တွက်ခြင်း ((အနုတ်ဂဏန်းဖြစ်မှုကို စစ်ဆေးခြင်း))
- `modulus(a, b)`: စားခြင်းမှရရှိသော ကြွင်းကို တွက်ခြင်း
- `absolute(number)`: ပကတိတန်ဖိုးကို တွက်ခြင်း
- `help()`: ရရှိနိုင်သော လုပ်ဆောင်ချက်များအကြောင်း အချက်အလက်ကို ရယူခြင်း

## စမ်းသပ်မှု client

ရိုးရှင်းသော စမ်းသပ်မှု client တစ်ခုကို `com.microsoft.mcp.sample.client` package တွင် ထည့်သွင်းထားသည်။ `SDKClient` class သည် တွက်ချက်စက်ဝန်ဆောင်မှု၏ ရရှိနိုင်သော လုပ်ဆောင်ချက်များကို ပြသထားသည်။

## LangChain4j client ကို အသုံးပြုခြင်း

ပရောဂျက်တွင် LangChain4j ဥပမာ client တစ်ခုကို
`com.microsoft.mcp.sample.client.LangChain4jClient` တွင် ထည့်သွင်းထားပြီး၊ ၎င်းက
တွက်ချက်စက်ဝန်ဆောင်မှုကို Microsoft Foundry မော်ဒယ်တစ်ခုနှင့် ပေါင်းစည်းအသုံးပြုပုံကို ပြသထားသည်။

### လိုအပ်ချက်များ

1. Microsoft Foundry resource တစ်ခုကို ဖန်တီးပြီး အသုံးပြုနိုင်သော မော်ဒယ်တစ်ခုကို deploy လုပ်ပါ၊ ဥပမာ
   `gpt-5.1`.
2. မော်ဒယ် endpoint၊ API key နှင့် deployment အမည်ကို သတ်မှတ်ပါ-

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   PowerShell တွင် အောက်ပါအတိုင်း အသုံးပြုပါ-

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. deployment တစ်ခုကို ရွေးချယ်မီ
   [Microsoft Foundry မော်ဒယ် ရပ်ဆိုင်းမည့် အချိန်ဇယား](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   ကို စစ်ဆေးပါ။
4. တွက်ချက်စက်ဆာဗာသည် `localhost:8080`.

### တွင် လည်ပတ်နေကြောင်း သေချာပါစေ။

ဤဥပမာတွင် အောက်ပါတို့ကို ပြသထားသည်-
- Streamable HTTP သယ်ယူပို့ဆောင်ရေးစနစ်မှတစ်ဆင့် တွက်ချက်စက် MCP ဆာဗာသို့ ချိတ်ဆက်ခြင်း (`http://localhost:8080/mcp`)
- တွက်ချက်စက်လုပ်ဆောင်ချက်များကို အသုံးပြုသည့် chat bot တစ်ခုဖန်တီးရန် LangChain4j ကို အသုံးပြုခြင်း
- deploy လုပ်ထားသော Microsoft Foundry မော်ဒယ်တစ်ခုနှင့် ပေါင်းစည်းခြင်း

လုပ်ဆောင်နိုင်စွမ်းကို ပြသရန် client သည် အောက်ပါနမူနာမေးခွန်းများကို ပေးပို့သည်-
1. ဂဏန်းနှစ်ခု၏ ပေါင်းလဒ်ကို တွက်ခြင်း
2. ဂဏန်းတစ်ခု၏ နှစ်ထပ်ကိန်းရင်းကို ရှာခြင်း
3. ရရှိနိုင်သော တွက်ချက်စက်လုပ်ဆောင်ချက်များအကြောင်း အကူအညီအချက်အလက် ရယူခြင်း

ဆာဗာ လည်ပတ်နေချိန်တွင် ဤပရောဂျက်လမ်းညွှန်ထဲ၌ ဒုတိယ terminal တစ်ခုဖွင့်ပြီး
client ကို လည်ပတ်ပါ။ Client သည် test source များတွင် ရှိသောကြောင့် test
classpath လိုအပ်သည်-

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

PowerShell တွင် အောက်ပါအတိုင်း အသုံးပြုပါ-

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

မော်ဒယ်က တွက်ချက်စက် tools များကို မည်သို့အသုံးပြုသည်ကို ကြည့်ရန် console output ကို စစ်ဆေးပါ။
တုံ့ပြန်မှုများသည် deploy လုပ်ထားသော မော်ဒယ်အပေါ် မူတည်သည်။ Client သည် တောင်းဆိုမှုများနှင့်
တုံ့ပြန်မှုများကို log မှတ်တမ်းတင်သဖြင့် အထိခိုက်မခံသော အချက်အလက်များပါဝင်သည့် log များကို မမျှဝေပါနှင့်။

### Microsoft Foundry မော်ဒယ် ပြင်ဆင်သတ်မှတ်မှု

LangChain4j client သည် Microsoft Foundry က ဖော်ထုတ်ပေးသော Azure OpenAI v1 နှင့် ကိုက်ညီသည့် endpoint ကို
အသုံးပြုသည်-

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

`AZURE_OPENAI_DEPLOYMENT` မော်ဒယ်ကို deploy လုပ်စဉ် သတ်မှတ်ပေးခဲ့သော အမည်နှင့် ကိုက်ညီရမည်။ ၎င်းသည် အခြေခံမော်ဒယ်အမည်နှင့်
ကွဲပြားနိုင်သည်။

## မှီခိုမှုများ

ပရောဂျက်အတွက် အောက်ပါ အဓိကမှီခိုမှုများ လိုအပ်သည်-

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

ဆာဗာသည် Streamable HTTP သယ်ယူပို့ဆောင်ရေးစနစ်ကို `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## ပရောဂျက်ကို တည်ဆောက်ခြင်း

Maven ကို အသုံးပြု၍ ပရောဂျက်ကို တည်ဆောက်ပါ-
```bash
./mvnw clean verify
```

Windows တွင် `.\mvnw.cmd clean verify`ကို လည်ပတ်ပါ။ စမ်းသပ်မှုများသည် ကျပန်း loopback
port တစ်ခုကို စတင်အသုံးပြုပြီး MCP Java SDK 2.2.0 နှင့် LangChain4j 1.24.1 ကို အသုံးပြုကာ
တွက်ချက်စက် tool တစ်ခုစီကို ရှာဖွေပြီး ခေါ်ယူသည်။
Cloud အထောက်အထားများ မလိုအပ်ပါ။ Microsoft Foundry ကို တိုက်ရိုက်ခေါ်ယူခြင်းသည်
သီးခြားဖြစ်ပြီး အထောက်အထားများ လိုအပ်သော အဆင့်ဖြစ်သည်။

ဆာဗာသည် `127.0.0.1` တွင် bind လုပ်ပြီး Host နှင့် Origin header များကို
loopback allowlist များနှင့် တိုက်စစ်အတည်ပြုသည်။ တောင်းဆိုမှုတိုင်းတွင် ကိုယ်ပိုင် version နှင့် capabilities များ ပါဝင်သည်။

## ဆာဗာကို လည်ပတ်ခြင်း

### Java ကို အသုံးပြုပါ

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### MCP Inspector ကို အသုံးပြုပါ

MCP Inspector သည် MCP ဝန်ဆောင်မှုများနှင့် အပြန်အလှန်ဆက်သွယ်ရန် အသုံးဝင်သော ကိရိယာတစ်ခုဖြစ်သည်။ ဤတွက်ချက်စက်ဝန်ဆောင်မှုနှင့် အသုံးပြုရန်-

1. **MCP Inspector ကို ထည့်သွင်းပြီး လည်ပတ်ပါ** terminal window အသစ်တစ်ခုတွင်-
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **ဝဘ် UI ကို ဝင်ရောက်ပါ** အက်ပ်က ပြသသော URL ကို နှိပ်ခြင်းဖြင့် (ပုံမှန်အားဖြင့် http://localhost:6274)

3. **ချိတ်ဆက်မှုကို ပြင်ဆင်သတ်မှတ်ပါ**:
   - သယ်ယူပို့ဆောင်ရေးအမျိုးအစားကို "Streamable HTTP" ဟု သတ်မှတ်ပါ
   - URL ကို လည်ပတ်နေသော ဆာဗာ၏ MCP endpoint အဖြစ် သတ်မှတ်ပါ- `http://127.0.0.1:8080/mcp`
   - "Connect" ကို နှိပ်ပါ

4. **tools များကို အသုံးပြုပါ**:
   - ရရှိနိုင်သော တွက်ချက်စက်လုပ်ဆောင်ချက်များကို ကြည့်ရန် "List Tools" ကို နှိပ်ပါ
   - tool တစ်ခုကို ရွေးချယ်ပြီး လုပ်ဆောင်ချက်တစ်ခုကို လုပ်ဆောင်ရန် "Run Tool" ကို နှိပ်ပါ

အောက်ပါ Inspector v0.10.2 ၏ သမိုင်းဝင် screenshot သည် `divide`
ရလဒ်တစ်ခုတည်းကိုသာ ပြသထားသည်။ ၎င်း၏ SSE သယ်ယူပို့ဆောင်ရေးစနစ်နှင့် `/sse` URL သည် အထက်ပါ လက်ရှိပြင်ဆင်သတ်မှတ်မှု မဟုတ်ပါ။

![divide 1 by 2 ကို အောင်မြင်စွာတွက်ချက်ပြီး 0.50 ရလဒ်ပြသထားသော Inspector အဟောင်း။](../../../../../../translated_images/my/tool.c75a0b2380efcf1a.webp)

လက်ရှိပရိုတိုကောကို သတ်မှတ်ထားသောအတိုင်း CLI မှ စစ်ဆေးရန် ပရိုတိုကောခေတ်ကို အတိအလင်း ပေးပါ-

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

tool သည် `5.00 + 3.00 = 8.00`ကို ပြန်ပေးသည်။ သီးခြား Inspector target များသည် အခြားအခြေအနေတွင်
ပရိုတိုကောခေတ်အဟောင်းကို မူလသတ်မှတ်ချက်အဖြစ် အသုံးပြုသည်။

### Docker ကို အသုံးပြုခြင်း

ပရောဂျက်တွင် container ဖြင့် deploy လုပ်ရန် Dockerfile ပါဝင်သည်-

1. **Docker image ကို တည်ဆောက်ပါ**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Docker container ကို လည်ပတ်ပါ**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

ဤလုပ်ဆောင်ချက်သည်-
- Maven 3.9.16 နှင့် Eclipse Temurin 25 ပါဝင်သော အဆင့်များစွာရှိ Docker image တစ်ခုကို တည်ဆောက်မည်
- အကောင်းဆုံးဖြစ်အောင် ပြင်ဆင်ထားသော container image တစ်ခုကို ဖန်တီးမည်
- ဝန်ဆောင်မှုကို port 8080 တွင် ဖွင့်ပေးမည်
- container အတွင်း MCP တွက်ချက်စက်ဝန်ဆောင်မှုကို စတင်မည်

container လည်ပတ်ပြီးနောက် ဝန်ဆောင်မှုကို `http://localhost:8080` တွင် ဝင်ရောက်အသုံးပြုနိုင်သည်။
`SERVER_ADDRESS` သည် container port forwarding ကို ခွင့်ပြုသည်။ ထုတ်ဝေထားသော host port
သည် loopback အတွင်းသာ အသုံးပြုနိုင်သည်။ စက်တွင်းမဟုတ်သော
deployment များ မပြုလုပ်မီ allowlist များနှင့် ခွင့်ပြုချက်စနစ်ကို စစ်ဆေးပါ။ Container ဖြင့် လုပ်ဆောင်ခြင်းသည် Maven စမ်းသပ်မှုများနှင့် သီးခြားဖြစ်သည်။

## ပြဿနာဖြေရှင်းခြင်း

### မော်ဒယ်ချိတ်ဆက်မှုတွင် အဖြစ်များသော ပြဿနာများ

1. **အထောက်အထားပြသနာများ**: အောက်ပါတို့ကို အတည်ပြုပါ- `AZURE_OPENAI_API_KEY` သည်
   ဖြင့် သတ်မှတ်ထားသော `AZURE_OPENAI_ENDPOINT`.
2. **resource နှင့် သက်ဆိုင်သည်**: အောက်ပါတို့ကို အတည်ပြုပါ- `AZURE_OPENAI_DEPLOYMENT` အတိအကျ ကိုက်ညီကြောင်း
   Microsoft Foundry ရှိ deployment အမည်နှင့်။
3. **တောင်းဆိုမှုနှုန်း ကန့်သတ်ခြင်း**: deployment quota ကို စစ်ဆေးပြီး ဝန်ဆောင်မှုက ပြန်ပေးသော
   အချိန်ကာလကုန်သည်အထိ စောင့်ပြီးမှ ပြန်ကြိုးစားပါ။
4. **တွက်ချက်စက်သို့ ချိတ်ဆက်မှု ငြင်းပယ်ခံရခြင်း**: ဆာဗာသည် port
   8080. တွင် လည်ပတ်နေကြောင်း အတည်ပြုပါ။ LangChain4j client သည် `localhost`ကို အသုံးပြုသော်လည်း ဆာဗာသည်
   IPv4 loopback (`127.0.0.1`)တွင် နားထောင်နေသည်။ အကယ်၍ `localhost` သည် သင့်စက်တွင် IPv6 သို့
   ဖြေရှင်းသွားပါက Maven client ကို မစတင်မီ Java ကို IPv4 ကို ဦးစားပေးစေရန် ပြင်ဆင်သတ်မှတ်ပါ-

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   POSIX shell တွင်
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` ကို အစားထိုးအသုံးပြုပါ။

နောက်ထပ်အကူအညီအတွက်
[LangChain4j documentation](https://github.com/langchain4j/langchain4j) နှင့်
[Microsoft Foundry documentation](https://learn.microsoft.com/azure/ai-foundry/).

## သင်နားလည်မှုကို စစ်ဆေးပါ

စက်တွင်းစမ်းသပ်မှု အောင်မြင်ရန် live model deployment လိုအပ်ပါသလား။ မလိုအပ်ပါ။ Maven စမ်းသပ်မှုများသည်
စက်တွင်း fixtures များကို အသုံးပြုသည်။ live model ခေါ်ယူမှုများအတွက် သီးခြားအထောက်အထားများနှင့် deployment တစ်ခု လိုအပ်သည်။

## အနှစ်ချုပ်

တွက်ချက်စက်သည် စက်တွင်း Streamable HTTP မှတစ်ဆင့် ဂဏန်းသင်္ချာ tools များကို ဖော်ထုတ်ပေးသည်။ အော့ဖ်လိုင်း
စမ်းသပ်မှုများသည် ရွေးချယ်နိုင်သော မော်ဒယ် client နှင့် သီးခြားစီ MCP ဝန်ဆောင်မှုကို စမ်းသပ်သည်။

## ရှေ့ဆက်ရန်

ဆက်လက်လေ့လာရန် [သင်၏ ပထမဆုံး client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->