# TypeScript calculator နမူနာ

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## သင်ယူရမည့်အရာများ

stdio မှတစ်ဆင့် ဂဏန်းသင်္ချာလုပ်ဆောင်ချက်များကို ပံ့ပိုးပေးသည့် ဒေသတွင်း calculator တစ်ခုကို စတင်အသုံးပြုပြီး စမ်းသပ်ပါ။

## လိုအပ်ချက်များ

ဤ calculator သည် modular SDK 2.4.0 နှင့် request တစ်ခုချင်းစီအတွက် ခေတ်မီ stdio ကို အသုံးပြုသည်။ စတင်ချိန်
မက်ဆေ့ချ်များကို stderr သို့ ပို့ပြီး stdout ကို MCP JSON-RPC မက်ဆေ့ချ်များအတွက်သာ သီးသန့်ထားသည်။ အသုံးပြုပါ
Node.js 26.14.0 LTS။

ဤရွေးချယ်နိုင်သော နမူနာသည် [သင်၏ ပထမဆုံး server](../../01-first-server/README.md).
နှင့်အတူ ပါဝင်သည်။ ၎င်းသည် AI ဝန်ဆောင်မှု သို့မဟုတ် API key မလိုဘဲ ဒေသတွင်း MCP client တစ်ခုအတွက် ဂဏန်းသင်္ချာလုပ်ဆောင်ချက်များကို ပံ့ပိုးပေးသည်။
stdio ဆိုသည်မှာ standard input နှင့် output ကို ဆိုလိုသည်။ server သည် request များကို
ထို stream များမှတစ်ဆင့် ဒေသတွင်း client တစ်ခုထံမှ လက်ခံရရှိသည်။

ဤသည် calculator ကို အကောင်အထည်ဖော်ထားသော ကုဒ်ဖြစ်သည် [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

```typescript
// src/index.ts - Sample MCP Calculator Server implementation in TypeScript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
const server = new McpServer({
  name: "Calculator MCP Server",
  version: "1.0.0"
});

// Define calculator tools for each operation
server.registerTool(
  "add",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

server.registerTool(
  "subtract",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a - b) }]
  })
);

server.registerTool(
  "multiply",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a * b) }]
  })
);

server.registerTool(
  "divide",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => {
    if (b === 0) {
      return {
        content: [{ type: "text", text: "Error: Cannot divide by zero" }],
        isError: true
      };
    }
    return {
      content: [{ type: "text", text: String(a / b) }]
    };
  }
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("Calculator MCP Server started");
```

## တပ်ဆင်ခြင်း

မှ `03-GettingStarted/samples/typescript`ကို run ပါ:

```bash
npm install
```

## စတင်အသုံးပြုခြင်း

```bash
npm start
```

server သည် standard input မှ MCP မက်ဆေ့ချ်များကို စောင့်ဆိုင်းနေသည်။ ၎င်းသည် web server မဟုတ်ပါ။
ရပ်တန့်ရန် Ctrl+C ကို နှိပ်ပါ။ ကိုက်ညီသော MCP host တစ်ခုက ၎င်းကို subprocess အဖြစ် စတင်ပေးရမည်။

## တည်ဆောက်ပြီး စမ်းသပ်ခြင်း

အချိန်ကြာမြင့်စွာ အလုပ်လုပ်နေမည့် server ကို မစတင်ဘဲ တည်ဆောက်ပါ:

```bash
npm run build
```

ဒေသတွင်း stdio smoke test ကို run ပါ။ ၎င်းသည် နမူနာကို တည်ဆောက်ပြီး calculator လုပ်ဆောင်ချက်အားလုံးကို စာရင်းပြုစုကာ ခေါ်ယူ၍ သုညဖြင့်စားခြင်းကို စစ်ဆေးသည်:
calculator tool များအားလုံးကို စာရင်းပြုစုကာ ခေါ်ယူပြီး သုညဖြင့်စားခြင်းကို စစ်ဆေးသည်:

```bash
npm test
```

ဤစမ်းသပ်မှုသည် ရှာဖွေတွေ့ရှိမှု၊ ဂဏန်းသင်္ချာလုပ်ဆောင်ချက် လေးမျိုးနှင့် သုညဖြင့်စားသည့်အခါ ဖြစ်ပေါ်သော
အမှားကို စစ်ဆေးသည်။ မှီခိုမှုများ မရှိပါက ဤလမ်းညွှန်ထဲတွင် တပ်ဆင်မှုအဆင့်ကို လုပ်ဆောင်ပါ။
တည်ဆောက်မှု မအောင်မြင်ပါက Node.js 26.14.0 ကို ရွေးထားကြောင်း စစ်ဆေးပါ။

## သင်နားလည်မှုကို စစ်ဆေးပါ

ဘာကြောင့် `npm start` က web စာမျက်နှာကို မဖွင့်တာလဲ။ ဤ server သည် client ထံမှ stdio မှတစ်ဆင့် MCP မက်ဆေ့ချ်များကို စောင့်ဆိုင်းနေသည်။
။

## အနှစ်ချုပ်

ဤရွေးချယ်နိုင်သော calculator သည် ဒေသတွင်း stdio client တစ်ခုအတွက် ဂဏန်းသင်္ချာလုပ်ဆောင်ချက်များကို ပံ့ပိုးပေးသည်။

## နောက်တစ်ဆင့်

ဆက်လက်၍ [သင်၏ ပထမဆုံး client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->