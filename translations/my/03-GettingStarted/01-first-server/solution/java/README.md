# အခြေခံ calculator MCP ဝန်ဆောင်မှု

> [!NOTE]
> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> ၎င်းတွင် Spring Boot 4.1.2၊ Spring AI 2.1.0၊ MCP Java SDK 2.2.0 နှင့် Java 25 LTS ကို အသုံးပြုထားသည်။
> ဤ `MODERN` သယ်ယူပို့ဆောင်ရေးစနစ်သည် သီးခြား POST တောင်းဆိုမှုများကို `/mcp`.

ဤဝန်ဆောင်မှုသည် Model Context Protocol မှတစ်ဆင့် အခြေခံ calculator လုပ်ဆောင်ချက်များကို ပံ့ပိုးပေးသည် (MCP) ကို WebFlux Streamable HTTP သယ်ယူပို့ဆောင်ရေးစနစ်ပါ Spring Boot ဖြင့် အသုံးပြုထားသည်။ MCP အကောင်အထည်ဖော်မှုများကို လေ့လာနေသော အစပြုသူများအတွက် ရိုးရှင်းသည့် ဥပမာအဖြစ် ရည်ရွယ်ထားသည်။

## သင်လေ့လာရမည့်အရာများ

ဒေသတွင်း HTTP ဆာဗာတစ်ခု တည်ဆောက်ပြီး ၎င်း၏ calculator ကိရိယာများကို ရှာဖွေခြင်း သို့မဟုတ် ခေါ်ယူခြင်း။

ပိုမိုသိရှိလိုပါက [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) ရည်ညွှန်းစာတမ်းကို ကြည့်ပါ။


## ဝန်ဆောင်မှုကို အသုံးပြုခြင်း

ဝန်ဆောင်မှုသည် MCP ပရိုတိုကောမှတစ်ဆင့် အောက်ပါကိရိယာများကို ပေးထားသည်။

- `add(a, b)`: ဂဏန်းနှစ်ခုကို ပေါင်းထည့်သည်
- `subtract(a, b)`: ဒုတိယဂဏန်းကို ပထမဂဏန်းမှ နုတ်သည်
- `multiply(a, b)`: ဂဏန်းနှစ်ခုကို မြှောက်သည်
- `divide(a, b)`: ပထမဂဏန်းကို ဒုတိယဂဏန်းဖြင့် စားသည် (သုညဖြင့် စားခြင်းကို စစ်ဆေးမှု ပါဝင်သည်)
- `power(base, exponent)`: ဂဏန်းတစ်ခု၏ ထပ်ကိန်းကို တွက်ချက်သည်
- `squareRoot(number)`: နှစ်ထပ်ကိန်းရင်းကို တွက်ချက်သည် (အနုတ်ဂဏန်းကို စစ်ဆေးမှု ပါဝင်သည်)
- `modulus(a, b)`: စားပြီးနောက် ကြွင်းကျန်သည့်တန်ဖိုးကို တွက်ချက်သည်
- `absolute(number)`: ပကတိတန်ဖိုးကို တွက်ချက်သည်
- `help()`: ရရှိနိုင်သော calculator လုပ်ဆောင်ချက်များကို စာရင်းပြုစုသည်

## လိုအပ်ချက်များ

- Java 25 LTS (JDK), ဥပမာ [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2)။ ပါဝင်သော Maven wrapper သည် Maven 3.9.16 ကို ဒေါင်းလုဒ်လုပ်ပေးသည်။
- [Node.js 26.14.0 LTS](https://nodejs.org/) ကို `npx`ဆာဗာကို စမ်းသပ်ရန်
  MCP Inspector ဖြင့်။

အောက်ပါ command များကို ဤလမ်းညွှန်ထဲမှ လုပ်ဆောင်ပါ။

## မှီခိုမှုများ

ပရောဂျက်တွင် အောက်ပါ အဓိကမှီခိုမှုများ လိုအပ်သည်။

```xml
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

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

သယ်ယူပို့ဆောင်ရေးစနစ်ကို `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

ဆာဗာသည် `127.0.0.1`တွင် ချိတ်ဆက်လည်ပတ်သည်။ ၎င်း၏ SDK header validator သည် loopback
Host နှင့် Origin တန်ဖိုးများကိုသာ ခွင့်ပြုသည်။ ၎င်းသည် session သို့မဟုတ် initialization
handshake ကို မလိုအပ်ပါ။ တောင်းဆိုမှုတိုင်းတွင် ၎င်း၏ version နှင့် capabilities ပါဝင်သည်။
ဤဒေသတွင်းဥပမာတွင် ခေါ်ဆိုသူများကို အထောက်အထားစစ်ဆေးခြင်း မပြုပါ။ ၎င်းကို အများပြည်သူသို့ မဖွင့်ပါနှင့်။

## ပရောဂျက်ကို တည်ဆောက်ခြင်း

Maven wrapper ကို အသုံးပြုပြီး ပရောဂျက်ကို တည်ဆောက်ပါ။

```bash
./mvnw clean verify
```

Windows တွင် `.\mvnw.cmd clean verify`ကို အသုံးပြုပါ။ စမ်းသပ်မှုများသည် ကျပန်းရွေးချယ်ထားသော ဒေသတွင်း port တစ်ခုကို စတင်အသုံးပြုကာ
တရားဝင် SDK client ကို အသုံးပြုပြီး ကိရိယာ ကိုးခုလုံးကို ရှာဖွေခေါ်ယူကာ
wire အဆင့်ရှိ ရလဒ်အမျိုးအစားများ၊ cache မူဝါဒ၊ version မကိုက်ညီမှုနှင့် Origin ပယ်ချမှုတို့ကို စစ်ဆေးသည်။

## ဆာဗာကို စတင်လည်ပတ်ခြင်း

### Java ကို အသုံးပြုပါ

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

ဆာဗာသည် `127.0.0.1:8080`တွင် နားထောင်နေသည်။ စမ်းသပ်နေစဉ် ၎င်းကို ဆက်လက်လည်ပတ်ထားပါ၊
အကြောင်းမှာ Inspector သည် HTTP မှတစ်ဆင့် ၎င်းထံ ချိတ်ဆက်သောကြောင့်ဖြစ်သည်။ ၎င်းကို
`curl http://127.0.0.1:8080/health`ဖြင့် စစ်ဆေးပါ။ တုံ့ပြန်ချက်တွင် `"status":"UP"`.

### MCP Inspector ကို အသုံးပြုခြင်း

MCP Inspector သည် MCP ဝန်ဆောင်မှုများနှင့် အပြန်အလှန်လုပ်ဆောင်ရန် အသုံးဝင်သော ကိရိယာတစ်ခုဖြစ်သည်။ ဤ calculator ဝန်ဆောင်မှုနှင့်အတူ အသုံးပြုရန်-

1. **MCP Inspector ကို ထည့်သွင်းပြီး စတင်ပါ** terminal ဝင်းဒိုးအသစ်တစ်ခုတွင်။
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **ဝဘ် UI ကို ဝင်ရောက်ပါ** အက်ပ်တွင် ပြသထားသော URL ကို နှိပ်ခြင်းဖြင့် (ပုံမှန်အားဖြင့် http://localhost:6274)

3. **ချိတ်ဆက်မှုကို စီစဉ်သတ်မှတ်ပါ**:
   - သယ်ယူပို့ဆောင်ရေးအမျိုးအစားကို "Streamable HTTP" ဟု သတ်မှတ်ပါ
   - URL ကို လည်ပတ်နေသော ဆာဗာ၏ MCP endpoint သို့ သတ်မှတ်ပါ။
     `http://127.0.0.1:8080/mcp`
   - "Connect" ကို နှိပ်ပါ

4. **ကိရိယာများကို အသုံးပြုပါ**:
   - ရရှိနိုင်သော calculator လုပ်ဆောင်ချက်များကို ကြည့်ရန် "List Tools" ကို နှိပ်ပါ
   - ကိရိယာတစ်ခုကို ရွေးပြီး လုပ်ဆောင်ချက်တစ်ခု ပြုလုပ်ရန် "Run Tool" ကို နှိပ်ပါ

ဤ Inspector 0.10.2 ဗားရှင်းဟောင်း၏ ပုံတွင် ကိရိယာခေါ်ယူမှုတစ်ခုကို ပြထားသည်။ ၎င်းတွင်
လက်ရှိအထက်ပါ ချိတ်ဆက်မှုဆက်တင်များမဟုတ်ဘဲ အသုံးမပြုတော့သော HTTP+SSE သယ်ယူပို့ဆောင်ရေးစနစ်ကို ပြထားသည်။

![အစောပိုင်း Inspector တွင် divide ထည့်သွင်းချက်များနှင့် 0.50 ဟူသော အောင်မြင်သည့်ရလဒ်ကို ပြထားသည်။](../../../../../../translated_images/my/tool.40e180a7b0d0fe20.webp)

### MCP Inspector ကို CLI မုဒ်ဖြင့် အသုံးပြုခြင်း

ဆာဗာ လည်ပတ်နေစဉ် command line မှလည်း စမ်းသပ်နိုင်သည်။

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

ရလဒ်စာသား `add` မှာ `5.00 + 3.00 = 8.00`ဖြစ်သည်။
Inspector ရလဒ်ရှိ အခြားအကွက်များ ကွဲပြားနိုင်သည်။

ကို `--protocol-era modern` ကို အတိအလင်း ထည့်ပေးပါ။ သို့မဟုတ် Inspector ပစ်မှတ်များသည် မဟုတ်ပါက
ပရိုတိုကောခေတ်ဟောင်းကို မူလအဖြစ် အသုံးပြုမည်ဖြစ်သည်။ Inspector သည် ၎င်း၏ CLI ရလဒ်ကို ပုံမှန်ပုံစံပြောင်းပေးသည်။
ဆာဗာ၏ တိုက်ရိုက်တုံ့ပြန်ချက်တွင်လည်း `resultType: "complete"`ပါဝင်ပြီး ၎င်းကို
အလိုအလျောက် wire စမ်းသပ်မှုများတွင် စစ်ဆေးထားသည်။

## ပြဿနာဖြေရှင်းခြင်း

client ချိတ်ဆက်၍မရပါက ဆာဗာသည် port 8080 တွင် လည်ပတ်နေကြောင်း စစ်ဆေးပါ။
သတ်မှတ်ထားသော Inspector package ကို သင့် npm registry တွင် မတွေ့ပါက
[source မှ တည်ဆောက်ရန် ညွှန်ကြားချက်များ](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ကို CLI သီးသန့် အစားထိုးနည်းအဖြစ် အသုံးပြုပါ။

## နားလည်မှုကို စစ်ဆေးပါ

Inspector ကို အသုံးပြုနေစဉ် Java ဆာဗာကို ဘာကြောင့် ဆက်လက်လည်ပတ်ထားရသနည်း။ Inspector သည်
ဆာဗာကို စတင်ပေးခြင်းမဟုတ်ဘဲ ဆာဗာ၏ လက်ရှိ HTTP endpoint သို့ ချိတ်ဆက်သည်။

## အနှစ်ချုပ်

ဒေသတွင်းဆာဗာသည် Streamable HTTP မှတစ်ဆင့် calculator ကိရိယာများကို ပေးထားသည်။

## နောက်တစ်ဆင့်

ဆက်လက်လုပ်ဆောင်ရန် [သင်၏ ပထမဆုံး client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->