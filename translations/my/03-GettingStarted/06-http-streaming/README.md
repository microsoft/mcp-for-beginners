# Model Context Protocol နှင့် Streamable HTTP (MCP)

ဤသင်ခန်းစာသည် [MCP သတ်မှတ်ချက် 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**အဆင့်:** အစပြုသူ။ **ခန့်မှန်းကြာချိန်:** ပြင်ဆင်မှုအချိန်မပါဘဲ ၄၅–၉၀ မိနစ်။
**ကြိုတင်လိုအပ်ချက်:** [stdio သယ်ယူပို့ဆောင်ရေး](../05-stdio-server/README.md) နှင့်
HTTP အကြောင်း အခြေခံရင်းနှီးမှု။

**သင်ယူမှုလမ်းကြောင်း:** [ယခင်သင်ခန်းစာ- stdio သယ်ယူပို့ဆောင်ရေး](../05-stdio-server/README.md) |
[နောက်သင်ခန်းစာ- MCP Inspector](../13-mcp-inspector/README.md).

ဤသင်ခန်းစာတွင် Streamable HTTP ဖြင့် streaming ကို မိတ်ဆက်ပေးထားသည်။ စက်တွင်းဥပမာများသည်
loopback ပေါ်ရှိ HTTP ကို အသုံးပြုထားသည်။ အဝေးမှဖြန့်ချိအသုံးပြုရာတွင် HTTPS၊ သင့်လျော်သော ခွင့်ပြုချက်စစ်ဆေးမှု
နှင့် ကွန်ရက်ထိန်းချုပ်မှုများ လိုအပ်သည်။ သယ်ယူပို့ဆောင်ရေးနည်းလမ်းများ၊ တိုးတက်မှုအကြောင်းကြားချက်များနှင့်
ယခင် HTTP+SSE သယ်ယူပို့ဆောင်ရေးမှ ပြောင်းရွှေ့ခြင်းတို့ကို လေ့လာပါမည်။

## သင်ယူရမည့်အချက်များ

- ဖြန့်ချိအသုံးပြုမှုအတွက် stdio နှင့် Streamable HTTP တို့အနက် ရွေးချယ်နိုင်မည်။
- တောင်းဆိုချက်တစ်ခုနှင့် သက်ဆိုင်သော တိုးတက်မှုအကြောင်းကြားချက်များကို ရှင်းပြနိုင်မည်။
- စက်တွင်း HTTP ဥပမာကို လုပ်ဆောင်ပြီး အဝေးမှဖြန့်ချိအသုံးပြုရန် လိုအပ်သည့် ထိန်းချုပ်မှုများကို ဖော်ထုတ်နိုင်မည်။

> [!NOTE]
> သိမ်းဆည်းထားသော ဖြေရှင်းချက်များသည် **MCP သတ်မှတ်ချက် `2026-07-28`**.
> လက်ရှိ Streamable HTTP တောင်းဆိုချက်များသည် သီးခြားစီ အပြည့်အစုံပါဝင်သည်
> POST တောင်းဆိုချက်များတွင် `MCP-Protocol-Version` နှင့် `Mcp-Method` ခေါင်းစီးများအပြင်
> `Mcp-Name` လိုအပ်သည့်အခါတွင် ပါဝင်သည်။ ကြည့်ရန်
> [MCP တွင် ပြောင်းလဲသွားသည့်အရာများ- 2026-07-28 သတ်မှတ်ချက်](../../01-CoreConcepts/mcp-2026-07-28.md)
> အကောင်အထည်ဖော်မှုအသစ်တစ်ခုတွင် ဤဥပမာများကို မသုံးမီ။

## MCP ရှိ သယ်ယူပို့ဆောင်ရေးနည်းလမ်းများနှင့် Streaming

ဤအပိုင်းတွင် client နှင့် server များအကြား အချိန်နှင့်တပြေးညီ ဆက်သွယ်နိုင်စေရန် streaming လုပ်ဆောင်ချက်များကို ဖော်ဆောင်ရာ၌ MCP တွင် ရရှိနိုင်သော သယ်ယူပို့ဆောင်ရေးနည်းလမ်းအမျိုးမျိုးနှင့် ၎င်းတို့၏ အခန်းကဏ္ဍကို လေ့လာထားသည်။

### သယ်ယူပို့ဆောင်ရေးနည်းလမ်းဆိုသည်မှာ အဘယ်နည်း။

သယ်ယူပို့ဆောင်ရေးနည်းလမ်းသည် client နှင့် server အကြား ဒေတာဖလှယ်ပုံကို သတ်မှတ်ပေးသည်။ မတူညီသော ပတ်ဝန်းကျင်များနှင့် လိုအပ်ချက်များအတွက် MCP သည် သယ်ယူပို့ဆောင်ရေးအမျိုးအစားများစွာကို ပံ့ပိုးပေးသည်-

- **stdio**: ပုံမှန်ထည့်သွင်းမှု/နှင့် အထွက်တို့ဖြစ်ပြီး၊ စက်တွင်းနှင့် CLI အခြေပြုကိရိယာများအတွက် သင့်လျော်သည်။ ရိုးရှင်းသော်လည်း ဝဘ် သို့မဟုတ် cloud အတွက် မသင့်လျော်ပါ။
- **HTTP+SSE**: အမွေဆက်ခံထားသော အဝေးမှသယ်ယူပို့ဆောင်ရေးဖြစ်ပြီး MCP တွင် ကန့်ကွက်သတ်မှတ်ထားကာ `2025-03-26`
    Streamable HTTP ဖြင့် အစားထိုးထားသည်။ အကောင်အထည်ဖော်မှုအသစ်များတွင် မသုံးပါနှင့်။
- **Streamable HTTP**: အကြောင်းကြားချက်များနှင့် ပိုမိုကောင်းမွန်သော အရွယ်ချဲ့နိုင်မှုကို ပံ့ပိုးသည့် ခေတ်မီ HTTP အခြေပြု streaming သယ်ယူပို့ဆောင်ရေးနည်းလမ်းဖြစ်သည်။ ထုတ်လုပ်ရေးနှင့် cloud အခြေအနေအများစုအတွက် အကြံပြုထားသည်။

### နှိုင်းယှဉ်ဇယား

ဤသယ်ယူပို့ဆောင်ရေးနည်းလမ်းများ၏ ကွာခြားချက်များကို နားလည်ရန် အောက်ပါနှိုင်းယှဉ်ဇယားကို ကြည့်ပါ-

| သယ်ယူပို့ဆောင်ရေးနည်းလမ်း | အခြေအနေ | အကြောင်းကြားချက်များ | ပုံမှန်အသုံးပြုမှု |
|---|---|---|---|
| stdio | လက်ရှိအသုံးပြုဆဲ | ရှိသည် | စက်တွင်း subprocess များ |
| HTTP+SSE | ကန့်ကွက်သတ်မှတ်ထားသည် | ရှိသည် | အမွေဆက်ခံထားသော အဝေးမှအကောင်အထည်ဖော်မှုများ |
| Streamable HTTP | လက်ရှိအသုံးပြုဆဲ | ရှိသည် | အဝေးမှနှင့် cloud server များ |

> **အကြံပြုချက်:** သင့်လျော်သော သယ်ယူပို့ဆောင်ရေးနည်းလမ်းကို ရွေးချယ်ခြင်းသည် စွမ်းဆောင်ရည်၊ အရွယ်ချဲ့နိုင်မှုနှင့် အသုံးပြုသူအတွေ့အကြုံတို့အပေါ် သက်ရောက်မှုရှိသည်။ **Streamable HTTP** သည် ခေတ်မီပြီး အရွယ်ချဲ့နိုင်ကာ cloud အသုံးပြုရန် အသင့်ဖြစ်သော အက်ပလီကေးရှင်းများအတွက် အကြံပြုထားသည်။

စံသတ်မှတ်ထားသော သယ်ယူပို့ဆောင်ရေးနည်းလမ်းများမှာ stdio နှင့် Streamable HTTP ဖြစ်သည်။ HTTP+SSE ကို
ယခင်ဥပမာများတွင်သာ တွေ့ရသည်။

## Streaming- အယူအဆများနှင့် ရည်ရွယ်ချက်

ထိရောက်သော အချိန်နှင့်တပြေးညီ ဆက်သွယ်ရေးစနစ်များကို အကောင်အထည်ဖော်ရန် streaming ၏ အခြေခံအယူအဆများနှင့် ရည်ရွယ်ချက်များကို နားလည်ထားရန် အရေးကြီးသည်။

**Streaming** သည် ကွန်ရက်ပရိုဂရမ်ရေးသားခြင်းတွင် ဒေတာတစ်ခုလုံး အဆင်သင့်ဖြစ်သည်အထိ စောင့်မည့်အစား ဒေတာများကို စီမံရလွယ်ကူသော အပိုင်းငယ်များအဖြစ် သို့မဟုတ် ဖြစ်ရပ်များအစဉ်လိုက် ပေးပို့လက်ခံနိုင်စေသည့် နည်းလမ်းတစ်ခုဖြစ်သည်။ အောက်ပါအခြေအနေများတွင် အထူးအသုံးဝင်သည်-

- ဖိုင်ကြီးများ သို့မဟုတ် ဒေတာအစုများ။
- အချိန်နှင့်တပြေးညီ အပ်ဒိတ်များ (ဥပမာ- ချတ်၊ တိုးတက်မှုဘားများ).
- အသုံးပြုသူကို အခြေအနေသိစေလိုသည့် အချိန်ကြာမြင့်သော တွက်ချက်မှုများ။

အဆင့်မြင့်သဘောတရားအရ streaming အကြောင်း သိထားသင့်သည်များမှာ-

- ဒေတာကို တစ်ခါတည်းမဟုတ်ဘဲ အဆင့်ဆင့် ပေးပို့သည်။
- ဒေတာရောက်လာသည်နှင့် client က ဆက်လက်လုပ်ဆောင်နိုင်သည်။
- ခံစားရသော နှောင့်နှေးမှုကို လျှော့ချပြီး အသုံးပြုသူအတွေ့အကြုံကို မြှင့်တင်ပေးသည်။

### Streaming ကို ဘာကြောင့်သုံးသလဲ။

Streaming ကို အသုံးပြုရသည့် အကြောင်းရင်းများမှာ အောက်ပါအတိုင်းဖြစ်သည်-

- အသုံးပြုသူများသည် အဆုံးသတ်မှသာမဟုတ်ဘဲ ချက်ချင်း တုံ့ပြန်ချက်ရရှိသည်
- အချိန်နှင့်တပြေးညီ အက်ပလီကေးရှင်းများနှင့် တုံ့ပြန်မှုမြန်သော UI များကို ဖန်တီးနိုင်သည်
- ကွန်ရက်နှင့် တွက်ချက်မှုအရင်းအမြစ်များကို ပိုမိုထိရောက်စွာ အသုံးပြုနိုင်သည်

### ဥပမာ- လက်ရှိ MCP နှင့် ယေဘုယျ HTTP streaming

Python ဥပမာတွင် လက်ရှိ MCP ကို အသုံးပြုထားသည်။ အောက်ပါ Java WebFlux နှိုင်းယှဉ်ချက်တို
သည် ယေဘုယျ HTTP သာဖြစ်ပြီး **MCP အကောင်အထည်ဖော်မှု မဟုတ်ပါ**: ၎င်း၏ GET endpoint သည်
ရှာဖွေဖော်ထုတ်မှု၊ ကိရိယာများ သို့မဟုတ် တောင်းဆိုချက် metadata ကို အကောင်အထည်မဖော်ပါ။ လက်ရှိ Java MCP အကောင်အထည်ဖော်မှု အပြည့်အစုံအတွက်
server နှင့် client လမ်းညွှန်ကို အသုံးပြုပါ။ [server နှင့် client လမ်းညွှန်](solution/java/README.md),
၎င်းသည် `calculate` ကိရိယာခေါ်ဆိုမှုတစ်ခုအတွင်း တိုးတက်မှုကို အစီရင်ခံသည်။

#### Python

**Server (Python၊ တရားဝင် MCP HTTP app ကို အသုံးပြုထားသည်):**

```python
"""Stateless MCP Streamable HTTP with request-scoped progress."""

import asyncio

from mcp.server import MCPServer
from mcp.server.mcpserver import Context
from mcp.server.transport_security import TransportSecuritySettings

mcp = MCPServer("File processing")
security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)


@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}


app = mcp.streamable_http_app(
    stateless_http=True, transport_security=security, host="127.0.0.1",
)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
```

**Client (Python၊ တရားဝင် MCP client ကို အသုံးပြုထားသည်):**

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

server သည် တိုးတက်မှုအကြောင်းကြားချက် သုံးခုကို အစီရင်ခံပြီးနောက် ရလဒ်အပြည့်အစုံတစ်ခုကို ပြန်ပေးသည်။
SDK သည် POST တုံ့ပြန်မှု stream ကို စီမံပေးပြီး တိုးတက်မှုကို
ခေါ်ဆိုမှု၏ callback နှင့် ချိတ်ဆက်ပေးသည်။ `requests` သို့မဟုတ် FastAPI မှီခိုမှု မလိုအပ်ပါ။

#### Java

**Server (Java၊ Spring Boot နှင့် Server-Sent Events ကို အသုံးပြုထားသည်):**

```java
@RestController
public class CalculatorController {

    @GetMapping(value = "/calculate", produces = MediaType.TEXT_EVENT_STREAM_VALUE)
    public Flux<ServerSentEvent<String>> calculate(@RequestParam double a,
                                                   @RequestParam double b,
                                                   @RequestParam String op) {
        
        double result;
        switch (op) {
            case "add": result = a + b; break;
            case "sub": result = a - b; break;
            case "mul": result = a * b; break;
            case "div": result = b != 0 ? a / b : Double.NaN; break;
            default: result = Double.NaN;
        }

        return Flux.<ServerSentEvent<String>>just(
                    ServerSentEvent.<String>builder()
                        .event("info")
                        .data("Calculating: " + a + " " + op + " " + b)
                        .build(),
                    ServerSentEvent.<String>builder()
                        .event("result")
                        .data(String.valueOf(result))
                        .build()
                )
                .delayElements(Duration.ofSeconds(1));
    }
}
```

**Client (Java၊ Spring WebFlux WebClient ကို အသုံးပြုထားသည်):**

```java
@SpringBootApplication
public class CalculatorClientApplication implements CommandLineRunner {

    private final WebClient client = WebClient.builder()
            .baseUrl("http://localhost:8080")
            .build();

    @Override
    public void run(String... args) {
        client.get()
                .uri(uriBuilder -> uriBuilder
                        .path("/calculate")
                        .queryParam("a", 7)
                        .queryParam("b", 5)
                        .queryParam("op", "mul")
                        .build())
                .accept(MediaType.TEXT_EVENT_STREAM)
                .retrieve()
                .bodyToFlux(String.class)
                .doOnNext(System.out::println)
                .blockLast();
    }
}
```

**Java အကောင်အထည်ဖော်မှု မှတ်စုများ:**

- Spring Boot ၏ reactive stack ကို `Flux` streaming အတွက် အသုံးပြုသည်
- `ServerSentEvent` ဖွဲ့စည်းပုံကျသော event streaming ကို event အမျိုးအစားများဖြင့် ပံ့ပိုးပေးသည်
- `WebClient` ကို အသုံးပြုသည် `bodyToFlux()` reactive streaming ကို လက်ခံရယူနိုင်စေသည်
- `delayElements()` ဖြစ်ရပ်များကြား လုပ်ဆောင်ချိန်ကို အတုယူဖော်ပြသည်
- ဖြစ်ရပ်များတွင် (`info`, `result`) client က ပိုမိုကောင်းမွန်စွာ ကိုင်တွယ်နိုင်ရန် အမျိုးအစားများ ပါဝင်နိုင်သည်

### နှိုင်းယှဉ်ချက်- ရိုးရာ Streaming နှင့် MCP Streaming

Streaming သည် “ရိုးရာ” နည်းလမ်းနှင့် MCP တွင် မည်သို့အလုပ်လုပ်ပုံ ကွာခြားသည်ကို အောက်ပါအတိုင်း ဖော်ပြနိုင်သည်-

| အင်္ဂါရပ်                | ရိုးရာ HTTP Streaming         | MCP Streaming (အကြောင်းကြားချက်များ)      |
|------------------------|-------------------------------|-------------------------------------|
| အဓိကတုံ့ပြန်မှု          | အပိုင်းခွဲထားသည်                       | အဆုံးတွင် တစ်ကြိမ်တည်း                      |
| တိုးတက်မှုအပ်ဒိတ်များ       | ဒေတာအပိုင်းများအဖြစ် ပေးပို့သည်           | အကြောင်းကြားချက်များအဖြစ် ပေးပို့သည်               |
| Client လိုအပ်ချက်များ    | Stream ကို ကိုယ်တိုင်စီမံရမည်           | ခေါ်ဆိုမှုတစ်ခုချင်းစီအတွက် SDK တိုးတက်မှု callback      |
| အသုံးပြုမှု               | ဖိုင်ကြီးများ၊ AI token stream များ | တောင်းဆိုချက်တစ်ခုနှင့် သက်ဆိုင်သော တိုးတက်မှု             |

### အကြံပြုချက်များ

Java `/calculate`
နှိုင်းယှဉ်ချက်ကဲ့သို့ ယေဘုယျ HTTP endpoint နှင့် MCP တို့အနက် client စာချုပ်အပေါ် မူတည်၍ ရွေးချယ်ပါ။ ယေဘုယျ endpoint သည်
ရိုးရှင်းသော ဒေတာ stream များအတွက် သင့်တော်နိုင်သည်။ MCP တိုးတက်မှုအကြောင်းကြားချက်များက
နောက်ဆုံးရလဒ်ကို သီးခြားထားလျက် ကြာမြင့်သော ကိရိယာခေါ်ဆိုမှုများ၏ အခြေအနေကို အစီရင်ခံရန် ကူညီပေးသည်။

## MCP တွင် Streaming

MCP တွင် နောက်ဆုံးကိရိယာတုံ့ပြန်မှုသည် JSON-RPC ရလဒ်အပြည့်အစုံအဖြစ် ဆက်လက်ရှိနေသည်။
တောင်းဆိုချက်တစ်ခု လုပ်ဆောင်နေစဉ် ၎င်း၏ တုံ့ပြန်မှု stream တွင်
`notifications/progress` ထိုတောင်းဆိုချက်၏ တိုးတက်မှု token နှင့် ဆက်စပ်သည့် မက်ဆေ့ချ်များ ပါဝင်နိုင်သည်။

### အလုပ်လုပ်ပုံ

အဓိကရလဒ်ကို တုံ့ပြန်မှုတစ်ခုတည်းအဖြစ် ပေးပို့ဆဲဖြစ်သည်။ သို့သော် လုပ်ဆောင်နေစဉ် အကြောင်းကြားချက်များကို သီးခြားမက်ဆေ့ချ်များအဖြစ် ပေးပို့နိုင်ပြီး client ကို အချိန်နှင့်တပြေးညီ အပ်ဒိတ်လုပ်နိုင်သည်။ Client သည် ဤအကြောင်းကြားချက်များကို ကိုင်တွယ်ပြီး ပြသနိုင်ရမည်။

### လေ့ကျင့်ခန်း- တောင်းဆိုချက်နှင့် သက်ဆိုင်သော တိုးတက်မှုကို လက်ခံရယူခြင်း

စတင်ပါ [စက်တွင်း Python server](./solution/python/README.md)။ ဤ client သည်
သိမ်းဆည်းထားသော `process_files` ကိရိယာကို အသုံးပြုပြီး လက်ရှိသတ်မှတ်ချက်ကို ပြင်ပ
host လုပ်ထားသော ဝန်ဆောင်မှုတစ်ခုက ပံ့ပိုးမည်ဟု မယူဆပါ။ ဒေတာသည် loopback ပြင်ပသို့ မထွက်ပါ။

CPython 3.13.17 နှင့် virtual environment ကို ဖွင့်ထားပြီးနောက် SDK ကို ထည့်သွင်းပါ-

```sh
python -m pip install "mcp==2.3.0"
```

ဤအမည်ဖြင့် သိမ်းဆည်းပါ `progress_client.py` ပြီးနောက် လုပ်ဆောင်ပါ `python progress_client.py`:

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

တိုးတက်မှု အဆင့်ဆင့်မြင့်တက်သည့် အပ်ဒိတ်သုံးခုနောက်တွင် ဖိုင်ရလဒ်အပြည့်အစုံကို မျှော်လင့်ပါ။
ဤ script သည် `is_error` ကို စစ်ဆေးသည်။ HTTP အောင်မြင်သော်လည်း ကိရိယာတစ်ခု အမှားဖြစ်နိုင်သောကြောင့် ဖြစ်သည်။
တိုးတက်မှုသည် ဤ POST တုံ့ပြန်မှုနှင့် သက်ဆိုင်သည်။ ဆက်လက်တည်ရှိသော protocol session၊
သီးခြား GET stream သို့မဟုတ် session identifier မလိုအပ်ပါ။

## အကြောင်းကြားချက်ဆိုသည်မှာ အဘယ်နည်း။

“အကြောင်းကြားချက်” ဟု ဆိုခဲ့သည်။ MCP အခြေအနေတွင် ၎င်းသည် ဘာကိုဆိုလိုသနည်း။

အကြောင်းကြားချက်သည် `id` မပါဝင်သည့် JSON-RPC မက်ဆေ့ချ်ဖြစ်ပြီး
တုံ့ပြန်မှုကိုလည်း လက်ခံရရှိခြင်း မရှိပါ။ MCP သည် တိုးတက်မှု၊ ပယ်ဖျက်မှုနှင့်
အခြား တစ်ဖက်သို့သာ ပေးပို့သည့် ဖြစ်ရပ်များအတွက် အကြောင်းကြားချက်များကို အသုံးပြုသည်။

MCP `2026-07-28` တွင် စတင်သတ်မှတ်မှု handshake သို့မဟုတ်
`notifications/initialized`မရှိပါ။ SDK သည် တောင်းဆိုချက် metadata ကို သီးခြားပေးပို့သည်
လုပ်ဆောင်မှုတစ်ခုချင်းစီတွင်။

JSON မက်ဆေ့ချ်အဖြစ် အကြောင်းကြားချက်တစ်ခုသည် အောက်ပါအတိုင်း ဖြစ်သည်-

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/progress",
  "params": {
    "progressToken": "request-42",
    "progress": 1,
    "total": 3,
    "message": "Processed file 1"
  }
}
```

စတင်သည့် တောင်းဆိုချက်၏ metadata တွင် client က တိုးတက်မှု token ကို ပေးသည်။
token များကို ကိုယ်တိုင်တည်ဆောက်မည့်အစား SDK တိုးတက်မှု callback များကို အသုံးပြုပါ။
တိုးတက်မှုသည် အပြင်ဘက်သီးခြား channel တစ်ခု မဟုတ်ပါ။ လက်ရှိတောင်းဆိုချက်နှင့် သက်ဆိုင်သည်။
စစ်ဆေးရှာဖွေရန် stdio တွင် stderr ကို အသုံးပြုပါ၊ သို့မဟုတ်
ကန့်ကွက်သတ်မှတ်ထားသော protocol Logging လုပ်ဆောင်ချက်အစား OpenTelemetry ကဲ့သို့ ဖွဲ့စည်းပုံကျသော စောင့်ကြည့်လေ့လာမှုကို အသုံးပြုပါ။

## MCP တွင် အကြောင်းကြားချက်များကို အကောင်အထည်ဖော်ခြင်း

MCP တွင် အကြောင်းကြားချက်များကို အကောင်အထည်ဖော်ရန် အချိန်နှင့်တပြေးညီ အပ်ဒိတ်များကို ကိုင်တွယ်နိုင်သည့် server နှင့် client နှစ်ဖက်စလုံးကို ပြင်ဆင်ရမည်။ ယင်းကြောင့် အချိန်ကြာမြင့်သော လုပ်ဆောင်မှုများအတွင်း အက်ပလီကေးရှင်းက အသုံးပြုသူများကို ချက်ချင်းတုံ့ပြန်ချက် ပေးနိုင်သည်။

### Server ဘက်- အကြောင်းကြားချက်များ ပေးပို့ခြင်း

Server ဘက်မှ စကြပါစို့။ MCP တွင် တောင်းဆိုချက်များကို လုပ်ဆောင်နေစဉ် အကြောင်းကြားချက်များ ပေးပို့နိုင်သော ကိရိယာများကို သတ်မှတ်နိုင်သည်။ Server သည် context object ကို အသုံးပြု၍ (ပုံမှန်အားဖြင့် `ctx`) client ထံသို့ မက်ဆေ့ချ်များ ပေးပို့သည်။

#### Python

```python
from mcp.server.mcpserver import Context

@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}
```

ဤ `process_files` ကိရိယာသည် ဖိုင်များကို လုပ်ဆောင်နေစဉ် တိုးတက်မှုကို အစီရင်ခံသည်။
`ctx.report_progress(...)` သည် `notifications/progress`ကို ပေးပို့ပြီး၊ ၎င်းသည်
ကန့်ကွက်သတ်မှတ်ထားသော logging callback ကို အသုံးမပြုပါ။

တိုးတက်မှုအတွက် HTTP တုံ့ပြန်မှု streaming ကို ဖွင့်ထားပြီး
`progress_callback` ကိရိယာကို ခေါ်သည့်အခါ ပေးပါ။ သိမ်းဆည်းထားသော server ကို အောက်ပါအတိုင်း လုပ်ဆောင်သည်-

```python
# app was built with stateless_http=True and Host/Origin checks.
import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)
```

#### .NET

```csharp
using System.ComponentModel;
using ModelContextProtocol;
using ModelContextProtocol.Server;

[McpServerToolType]
public sealed class FileTools
{
    [McpServerTool, Description("A tool that sends progress notifications")]
    public static async Task<string> ProcessFiles(
        string message,
        IProgress<ProgressNotificationValue> progress,
        CancellationToken cancellationToken)
    {
        for (int i = 1; i <= 3; i++)
        {
            progress.Report(new ProgressNotificationValue
            {
                Progress = i,
                Total = 3,
                Message = $"Processing file {i}/3..."
            });
            await Task.Delay(500, cancellationToken);
        }

        return $"Done: {message}";
    }
}
```

ဤ .NET ဥပမာတွင် `ProcessFiles` ကိရိယာကို `[McpServerTool]` attribute ဖြင့် အမှတ်အသားပြုထားပြီး ဖိုင်တစ်ခုချင်းစီကို လုပ်ဆောင်စဉ် client ထံ တိုးတက်မှုအကြောင်းကြားချက် သုံးခု ပေးပို့သည်။ SDK သည် `IProgress<ProgressNotificationValue>` ပါရာမီတာကို အလိုအလျောက် ထည့်သွင်းပေးသည် (၎င်းသည် ကိရိယာ၏ input schema တွင် မပါဝင်ပါ)နှင့် `progress.Report(...)` ခေါ်ဆိုမှုတစ်ခုစီသည် client ထံသို့ `notifications/progress` မက်ဆေ့ချ်တစ်ခု ပေးပို့သည်။

.NET MCP server တွင် အကြောင်းကြားချက်များကို ဖွင့်ရန်၊ `ModelContextProtocol.AspNetCore` package မှ Streamable HTTP သယ်ယူပို့ဆောင်ရေးကို အသုံးပြုနေကြောင်း သေချာပါစေ-

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Configuration["AllowedHosts"] = "localhost;127.0.0.1;[::1]";
builder.WebHost.UseUrls("http://127.0.0.1:5000");

builder.Services
    .AddMcpServer()
    .WithHttpTransport(options => options.Stateless = true)
    .WithTools<FileTools>();

var app = builder.Build();
app.Use(async (context, next) =>
{
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 &&
        (origin.Count != 1 || !string.Equals(origin[0],
            $"{context.Request.Scheme}://{context.Request.Host}", StringComparison.OrdinalIgnoreCase)))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    await next(context);
});
app.MapMcp("/mcp");
app.Run();
```

### Client ဘက်- အကြောင်းကြားချက်များကို လက်ခံရယူခြင်း

Client သည် ရောက်လာသော အကြောင်းကြားချက်များကို စီမံပြီး ပြသရန် မက်ဆေ့ချ်ကိုင်တွယ်သူတစ်ခု အကောင်အထည်ဖော်ရမည်။

#### Python

တွင် [လေ့ကျင့်ခန်း client](#exercise-consume-request-scoped-progress),
`show_progress` သည် ခေါ်ဆိုမှု၏ တိုးတက်မှုကို ကိုင်တွယ်သည်။ ရှင်းလင်းစွာ wire discovery လုပ်ခြင်းဖြင့်
မလုပ်မီ server ၏ စွမ်းဆောင်ရည်များကို ထည့်သွင်းသတ်မှတ်သည် `call_tool`။ SDK သည် အပ်ဒိတ်များကို
စတင်သည့် တောင်းဆိုချက်နှင့် ချိတ်ဆက်ပေးသည်။

#### .NET

```csharp
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var transport = new HttpClientTransport(new()
{
    Endpoint = new Uri("http://127.0.0.1:5000/mcp")
});

await using var client = await McpClient.CreateAsync(transport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

// Handle progress notifications as they arrive
var progress = new Progress<ProgressNotificationValue>(p =>
    Console.WriteLine($"NOTIFICATION: {p.Progress}/{p.Total} {p.Message}"));

var result = await client.CallToolAsync(
    "process_files",
    new Dictionary<string, object?> { ["message"] = "hello" },
    progress);

Console.WriteLine(result.Content.OfType<TextContentBlock>().First().Text);
```

ဤ .NET ဥပမာတွင် client သည် `IProgress<ProgressNotificationValue>`
ကိုင်တွယ်သူတစ်ခုကို `CallToolAsync`သို့ ပေးပို့သည်။ SDK သည် တောင်းဆိုချက်တွင် တိုးတက်မှု token ကို ထည့်သွင်းပေးပြီး
ကိုက်ညီသော `notifications/progress` မက်ဆေ့ချ်များကို ထိုကိုင်တွယ်သူထံ ပို့ဆောင်ပေးသည်။
Callback များကို စီစဉ်လုပ်ဆောင်ပုံသည် အထွက်ပြသသည့်အချိန်အပေါ် သက်ရောက်နိုင်သည်။ အခြားအကြောင်းကြားချက်
အမျိုးအစားများအတွက် `client.RegisterNotificationHandler(...)`.

နှင့်အတူ ကိုင်တွယ်သူတစ်ခုကို မှတ်ပုံတင်နိုင်သည်။ Streamable HTTP အတွက် တုံ့ပြန်မှု streaming ကို ဖွင့်ထားပြီး တောင်းဆိုချက်တွင် တိုးတက်မှု
callback တစ်ခု ပေးပါ။ stdio တွင်လည်း အကြောင်းကြားချက်များကို ပံ့ပိုးသည်။

## တိုးတက်မှုအကြောင်းကြားချက်များနှင့် အသုံးချမှုအခြေအနေများ

ဤအပိုင်းတွင် MCP ၏ တိုးတက်မှုအကြောင်းကြားချက် အယူအဆ၊ ၎င်းတို့၏ အရေးပါမှုနှင့် Streamable HTTP ကို အသုံးပြု၍ အကောင်အထည်ဖော်ပုံတို့ကို ရှင်းပြထားသည်။ နားလည်မှုကို အားဖြည့်ရန် လက်တွေ့လုပ်ငန်းတာဝန်တစ်ခုလည်း ပါဝင်သည်။

တိုးတက်မှုအကြောင်းကြားချက်များသည် အချိန်ကြာမြင့်သော လုပ်ဆောင်မှုများအတွင်း server မှ client ထံ ပေးပို့သည့် အချိန်နှင့်တပြေးညီ မက်ဆေ့ချ်များဖြစ်သည်။ လုပ်ငန်းစဉ်တစ်ခုလုံး ပြီးဆုံးသည်အထိ စောင့်နေမည့်အစား server သည် လက်ရှိအခြေအနေကို client ထံ အပ်ဒိတ်ပေးနေသည်။ ယင်းက ပွင့်လင်းမြင်သာမှုနှင့် အသုံးပြုသူအတွေ့အကြုံကို မြှင့်တင်ပေးပြီး အမှားရှာဖွေရန် ပိုမိုလွယ်ကူစေသည်။

**ဥပမာ:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### တိုးတက်မှုအကြောင်းကြားချက်များကို အကောင်အထည်ဖော်ပုံ

MCP တွင် တိုးတက်မှုအကြောင်းကြားချက်များကို အောက်ပါအတိုင်း အကောင်အထည်ဖော်နိုင်သည်-

- **Server ဘက်တွင်:** ကို အသုံးပြု၍ `ctx.report_progress(progress, total, message)` အဖြစ်
  အရာတစ်ခုချင်းစီကို လုပ်ဆောင်စဉ်၊ နောက်ဆုံးရလဒ်ကို မပြန်မီ ပေးပို့ပါ။
- **Client ဘက်တွင်:** ရောက်လာသည့်အခါ အကြောင်းကြားချက်များကို နားထောင်ပြီး ပြသသည့် မက်ဆေ့ချ်ကိုင်တွယ်သူကို အကောင်အထည်ဖော်ပါ။ ဤကိုင်တွယ်သူသည် အကြောင်းကြားချက်များနှင့် နောက်ဆုံးရလဒ်တို့ကို ခွဲခြားပေးသည်။

ဤ [လေ့ကျင့်ခန်း](#exercise-consume-request-scoped-progress) တွင် အပြည့်အစုံပါဝင်သော
Python client နှင့် ၎င်း၏ server သို့ လင့်ခ်များ ပါဝင်သည်။

## လုံခြုံရေးဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ

အထူးသဖြင့် MCP တွင် Streamable HTTP ကဲ့သို့ HTTP အခြေပြု သယ်ယူပို့ဆောင်ရေးကို အသုံးပြုသောအခါ server တစ်ခုခုကို အကောင်အထည်ဖော်ရာတွင် လုံခြုံရေးသည် အဓိကဦးစားပေး ဖြစ်သင့်သည်။

HTTP အခြေပြု သယ်ယူပို့ဆောင်ရေးကို အသုံးပြုသည့် MCP server များကို အကောင်အထည်ဖော်ရာတွင် လုံခြုံရေးသည် အရေးအကြီးဆုံးဖြစ်လာပြီး တိုက်ခိုက်နိုင်သည့် နေရာများနှင့် ကာကွယ်ရေးနည်းလမ်းများစွာကို ဂရုတစိုက် ထည့်သွင်းစဉ်းစားရန် လိုအပ်သည်။

### ခြုံငုံသုံးသပ်ချက်

MCP server များကို HTTP မှတစ်ဆင့် ဖွင့်လှစ်ပေးရာတွင် လုံခြုံရေးသည် အလွန်အရေးကြီးသည်။ Streamable HTTP သည် တိုက်ခိုက်နိုင်သည့် မျက်နှာပြင်အသစ်များကို ဖြစ်ပေါ်စေပြီး ဂရုတစိုက် ပြင်ဆင်သတ်မှတ်ရန် လိုအပ်သည်။

အဓိက လုံခြုံရေးဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်အချို့မှာ-

- **Host နှင့် Origin စစ်ဆေးအတည်ပြုခြင်း**: HTTP host နှင့် လိုအပ်သည့် `Origin`
  ခေါင်းစီးကို သယ်ယူပို့ဆောင်ရေးသတ်မှတ်ချက်အတိုင်း စစ်ဆေးအတည်ပြုခြင်းဖြင့် DNS rebinding ကို ကာကွယ်ရန် ကူညီနိုင်သည်။
  Origin စစ်ဆေးခြင်းသည် အထောက်အထားအတည်ပြုခြင်း မဟုတ်ပါ။ browser မဟုတ်သော client များသည် ထိုခေါင်းစီးကို ချန်လှပ်နိုင်သည်။
- **Loopback ချိတ်ဆက်မှု**: စက်တွင်းဖွံ့ဖြိုးရေးအတွက် loopback လိပ်စာတစ်ခုနှင့် ချိတ်ဆက်ပါ
  ကဲ့သို့သော `127.0.0.1` လိပ်စာကို အသုံးပြုပြီး အများသုံး interface တစ်ခုနှင့် မချိတ်ဆက်ပါနှင့်။
- **အထောက်အထားအတည်ပြုခြင်း**: အထောက်အထားအတည်ပြုခြင်းကို အကောင်အထည်ဖော်ပါ (ဥပမာ- API key များ၊ OAuth) ထုတ်လုပ်ရေးဖြန့်ချိမှုများအတွက်။
- **CORS**: Cross-Origin Resource Sharing ကို ပြင်ဆင်သတ်မှတ်ပါ (CORS) ဝင်ရောက်အသုံးပြုမှုကို ကန့်သတ်ရန် မူဝါဒများ။
- **HTTPS**: ထုတ်လုပ်ရေးတွင် သွားလာမှုကို စာဝှက်ရန် HTTPS ကို အသုံးပြုပါ။

### အကောင်းဆုံး လုပ်ဆောင်နည်းများ

ထို့အပြင် MCP streaming server တွင် လုံခြုံရေးကို အကောင်အထည်ဖော်ရာ၌ လိုက်နာသင့်သည့် အကောင်းဆုံး လုပ်ဆောင်နည်းအချို့မှာ-

- ဝင်လာသော တောင်းဆိုချက်များကို စစ်ဆေးအတည်မပြုဘဲ မယုံကြည်ပါနှင့်။
- အထောက်အထားများ သို့မဟုတ် အထိခိုက်မခံသော ထည့်သွင်းဒေတာများကို မှတ်တမ်းမတင်ဘဲ ဝင်ရောက်အသုံးပြုမှုနှင့် အမှားများကို စောင့်ကြည့်ပါ။
- လုံခြုံရေးအားနည်းချက်များကို ပြင်ဆင်ရန် မှီခိုမှုများကို ပုံမှန် အပ်ဒိတ်လုပ်ပါ။

### စိန်ခေါ်မှုများ

MCP streaming server များတွင် လုံခြုံရေးကို အကောင်အထည်ဖော်ရာ၌ အောက်ပါ စိန်ခေါ်မှုအချို့ကို ကြုံတွေ့ရမည်-

- လုံခြုံရေးနှင့် ဖွံ့ဖြိုးရေးလွယ်ကူမှုတို့အကြား ချိန်ညှိခြင်း
- client ပတ်ဝန်းကျင်အမျိုးမျိုးနှင့် ကိုက်ညီမှုရှိစေခြင်း

## SSE မှ Streamable HTTP သို့ အဆင့်မြှင့်ခြင်း

ယခင် HTTP+SSE သယ်ယူပို့ဆောင်ရေးနည်းလမ်းကို အသုံးပြုသော အက်ပ်များအတွက် Streamable
HTTP။ Server-Sent Events (SSE) သည် Streamable HTTP အတွင်းရှိ တုံ့ပြန်မှုပုံစံတစ်ခုအဖြစ် ဆက်လက်ရှိနေသည်။

### ဘာကြောင့် အဆင့်မြှင့်တင်သင့်သလဲ။

အဝေးမှ MCP ဆာဗာများအတွက် ခေတ်မီသော Streamable HTTP ကို အသုံးပြုပါ။ SSE သည်
POST တုံ့ပြန်မှုတစ်ခုတွင် တိုးတက်မှုအခြေအနေကို ကုဒ်သွင်းပေးနိုင်ဆဲဖြစ်သည်။ ၎င်းသည် ကန့်ကွက်ထားသော သီးခြား
HTTP+SSE သယ်ယူပို့ဆောင်ရေးနည်းလမ်း သို့မဟုတ် ပရိုတိုကောဆက်ရှင်ကို ဆက်လက်အသုံးပြုရန် အကြောင်းပြချက်မဟုတ်ပါ။

### ပြောင်းရွှေ့ခြင်း အဆင့်များ

HTTP+SSE မှ Streamable HTTP သို့ ပြောင်းရွှေ့ပုံမှာ အောက်ပါအတိုင်းဖြစ်သည်။

- **ဆာဗာကို အပ်ဒိတ်လုပ်ပါ** စစ်ဆေးထားသော ဖြေရှင်းချက်တွင် ပြထားသည့် stateless HTTP app သို့ ပြောင်းပါ။
- **ကလိုင်းယင့်ကို သတ်မှတ်ပါ** အောက်ပါအတိုင်း `2026-07-28` ဖြစ်အောင်လုပ်ပြီး အမှန်တကယ် ပံ့ပိုးနိုင်သော လုပ်ဆောင်ချက်များကို ရှာဖွေပါ။
- **တိုးတက်မှု callback တစ်ခုကို ပူးတွဲပါ** ကြာရှည်လုပ်ဆောင်ရသော tool ခေါ်ဆိုမှုတစ်ခုစီတွင်။
- **ဝါယာကြိုးပေါ်ရှိ စာချုပ်ကို စမ်းသပ်ပါ**: တောင်းဆိုမှု metadata၊ လမ်းကြောင်းသတ်မှတ်မှု ခေါင်းစီးများ၊ ရလဒ်အပြည့်အစုံ၊
  ပံ့ပိုးမထားသော ဗားရှင်းအမှားများနှင့် Host/Origin စစ်ဆေးမှုများ။

### လိုက်ဖက်ညီမှုကို ထိန်းသိမ်းခြင်း

ဤနမူနာများသည် ယခင်ပုံစံအတိုင်း ညှိနှိုင်းခြင်းကို တိတ်တဆိတ် အောက်သို့ပြောင်းလဲမည့်အစား ပယ်ချသည်။
ကလိုင်းယင့်များနှင့် ဆာဗာများကို တစ်ပြိုင်နက် ပြောင်းရွှေ့ပါ။ သီးခြား ထုတ်လုပ်မှုပတ်ဝန်းကျင်ဆိုင်ရာ လိုက်ဖက်ညီမှု
အဆုံးမှတ်တစ်ခု လိုအပ်ပါက ၎င်းကို သီးခြားထားပြီး ဖယ်ရှားမည့်အချိန်ကို မှတ်တမ်းတင်ပါ။ ၎င်းသည်
လက်ရှိ သတ်မှတ်ချက်အတိုင်း ပြုလုပ်ထားသော ဤနမူနာများတွင် မပါဝင်ပါ။

### စိန်ခေါ်မှုများ

ပြောင်းရွှေ့နေစဉ် အောက်ပါစိန်ခေါ်မှုများကို ဖြေရှင်းရန် သေချာပါစေ။

- ကလိုင်းယင့်အားလုံးကို အပ်ဒိတ်လုပ်ခြင်း
- အသိပေးချက်များ ပေးပို့ပုံ ကွာခြားမှုများကို ကိုင်တွယ်ခြင်း

### တာဝန်ပေးချက်- ကိုယ်ပိုင် Streaming MCP App တစ်ခု တည်ဆောက်ပါ

**အခြေအနေ:**
ဆာဗာက အကြောင်းအရာများစာရင်းတစ်ခုကို လုပ်ဆောင်ပြီး လုပ်ဆောင်ပြီးသည့် အကြောင်းအရာတစ်ခုစီအတွက် အသိပေးချက်တစ်ခု ပေးပို့မည့် MCP ဆာဗာနှင့် ကလိုင်းယင့်တစ်ခုကို (ဥပမာ၊ ဖိုင်များ သို့မဟုတ် စာရွက်စာတမ်းများ) တည်ဆောက်ပါ။ ကလိုင်းယင့်သည် အသိပေးချက်တစ်ခုစီ ရောက်လာသည်နှင့် ပြသသင့်သည်။

**အဆင့်များ:**

1. စာရင်းတစ်ခုကို လုပ်ဆောင်ပြီး အကြောင်းအရာတစ်ခုစီအတွက် အသိပေးချက်များ ပေးပို့သည့် ဆာဗာ tool တစ်ခုကို အကောင်အထည်ဖော်ပါ။
2. အပ်ဒိတ်များကို ပြသရန် ခေါ်ဆိုမှုတစ်ခုစီအတွက် progress callback ပါဝင်သည့် ကလိုင်းယင့်တစ်ခုကို အကောင်အထည်ဖော်ပါ။
3. ဆာဗာနှင့် ကလိုင်းယင့် နှစ်ခုစလုံးကို လုပ်ဆောင်ပြီး အသိပေးချက်များကို ကြည့်ရှုခြင်းဖြင့် သင့်အကောင်အထည်ဖော်မှုကို စမ်းသပ်ပါ။

[ဖြေရှင်းချက်](./solution/README.md)

## အနှစ်ချုပ်

Streamable HTTP သည် ကိုယ်တိုင်ပြည့်စုံသော တောင်းဆိုမှုများကို ပေးပို့ပြီး တောင်းဆိုမှု လုပ်ဆောင်နေစဉ် တိုးတက်မှု
အသိပေးချက်များကို ပြန်ပေးနိုင်သည်။ Local loopback နမူနာများကို အဝေးမှ ဖြန့်ချိအသုံးပြုမီ
နောက်ထပ် လုံခြုံရေးထိန်းချုပ်မှုများ ထည့်သွင်းရန် လိုအပ်သည်။

## သင့်နားလည်မှုကို စစ်ဆေးပါ

တောင်းဆိုမှုတစ်ခုအတွက် သီးသန့်ဖြစ်သော တိုးတက်မှုအသိပေးချက်များကို မည်သည့်နေရာတွင် လက်ခံရရှိသနည်း။ ၎င်းတို့ကို ထုတ်ပေးခဲ့သော တောင်းဆိုမှု၏
တုံ့ပြန်မှု stream ပေါ်တွင် နောက်ဆုံးတုံ့ပြန်မှုမတိုင်မီ ရရှိသည်။

## ထပ်မံဖတ်ရှုရန်နှင့် နောက်တစ်ဆင့် ဘာလုပ်မလဲ။

MCP streaming ကို ဆက်လက်လေ့လာပြီး သင့်အသိပညာကို တိုးချဲ့နိုင်ရန်၊ ပိုမိုအဆင့်မြင့်သော အက်ပ်များ တည်ဆောက်ရာတွင် အသုံးဝင်မည့် အရင်းအမြစ်များနှင့် အကြံပြုထားသော နောက်တစ်ဆင့်များကို ဤအပိုင်းတွင် ဖော်ပြထားသည်။

### ထပ်မံဖတ်ရှုရန်

- [Microsoft: .NET တွင် HTTP တုံ့ပြန်မှု stream များကို ဖတ်ရှုခြင်း](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: ASP.NET Core တွင် CORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Streaming Requests](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### နောက်တစ်ဆင့် ဘာလုပ်မလဲ။

- အချိန်နှင့်တစ်ပြေးညီ ခွဲခြမ်းစိတ်ဖြာမှု၊ စကားပြောခန်း သို့မဟုတ် ပူးပေါင်းတည်းဖြတ်ခြင်းအတွက် streaming ကို အသုံးပြုသည့် ပိုမိုအဆင့်မြင့်သော MCP tool များကို တည်ဆောက်ကြည့်ပါ။
- MCP streaming ကို frontend framework များနှင့် ပေါင်းစည်းအသုံးပြုခြင်းကို လေ့လာပါ (React၊ Vue စသည်တို့) တိုက်ရိုက် UI အပ်ဒိတ်များအတွက်။
- နောက်တစ်ခု- [MCP Inspector ဖြင့် အမှားရှာဖွေခြင်း](../13-mcp-inspector/README.md).
- ရွေးချယ်နိုင်သည်- [Microsoft Foundry Toolkit ကို အသုံးပြုပါ](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->