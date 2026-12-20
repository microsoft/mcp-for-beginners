# JavaScript ဂဏန်းတွက်စက် နမူနာ

ဤသင်ခန်းစာသည် [MCP သတ်မှတ်ချက် 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ဤဂဏန်းတွက်စက်သည် modular SDK 2.4.0 နှင့် ခေတ်မီသော တောင်းဆိုမှုတစ်ခုချင်းစီအလိုက် stdio ကို အသုံးပြုသည်။ စတင်ချိန်
မက်ဆေ့ချ်များကို stderr သို့ ပို့ပြီး stdout ကို MCP JSON-RPC မက်ဆေ့ချ်များအတွက်သာ သီးသန့်ထားသည်။ အသုံးပြုပါ
Node.js 26.14.0 LTS။

ဤရွေးချယ်နိုင်သော နမူနာသည် [သင်၏ ပထမဆုံး server](../../01-first-server/README.md).
AI ဝန်ဆောင်မှု သို့မဟုတ် API key မလိုဘဲ ဒေသတွင်း MCP client တစ်ခုသို့ ဂဏန်းသင်္ချာဆိုင်ရာ ကိရိယာများကို ပံ့ပိုးပေးသည်။

## သင် သင်ယူရမည့်အရာများ

stdio မှတစ်ဆင့် ဂဏန်းသင်္ချာဆိုင်ရာ ကိရိယာများကို ပံ့ပိုးပေးသည့် ဒေသတွင်း ဂဏန်းတွက်စက်ကို လုပ်ဆောင်ပြီး စမ်းသပ်ပါ။

## လိုအပ်ချက်များ

အထက်ပါ ပထမဆုံး server သင်ခန်းစာကို ပြန်လည်လေ့လာပြီး Node.js 26.14.0 LTS ကို အသုံးပြုပါ။
Stdio ဆိုသည်မှာ standard input နှင့် output ကို ဆိုလိုသည်။ ဆာဗာသည် တောင်းဆိုမှုများကို
ထို stream များမှတစ်ဆင့် ဒေသတွင်း client တစ်ခုထံမှ လက်ခံရရှိသည်။

ဤတွင် ဂဏန်းတွက်စက်ကို အကောင်အထည်ဖော်ထားပုံကို [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

```javascript
// index.js - Sample MCP Calculator Server implementation in JavaScript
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

## ထည့်သွင်းရန်

အောက်ပါလမ်းကြောင်း `03-GettingStarted/samples/javascript`မှ၊ လုပ်ဆောင်ပါ:

```bash
npm install
```

## လုပ်ဆောင်ရန်

```bash
npm start
```

ဆာဗာသည် standard input မှ MCP မက်ဆေ့ချ်များကို စောင့်နေသည်။ ၎င်းသည် ဝဘ်ဆာဗာ မဟုတ်ပါ။
၎င်းကို ရပ်တန့်ရန် Ctrl+C ကို နှိပ်ပါ။ ကိုက်ညီသော MCP host တစ်ခုက ၎င်းကို subprocess အဖြစ် စတင်ရမည်။

## စမ်းသပ်ရန်

ဆာဗာကို စတင်ကာ ဂဏန်းတွက်စက်ကိရိယာအားလုံးကို စာရင်းပြုစု၍ ခေါ်ဆိုပြီး
သုညဖြင့် စားခြင်းကို စစ်ဆေးသည့် ဒေသတွင်း stdio smoke test ကို လုပ်ဆောင်ပါ:

```bash
npm test
```

ဤစမ်းသပ်မှုသည် ရှာဖွေတွေ့ရှိမှု၊ ဂဏန်းသင်္ချာလုပ်ဆောင်ချက် လေးခုနှင့် သုညဖြင့်စားခြင်းဆိုင်ရာ
အမှားကို စစ်ဆေးသည်။ လိုအပ်သော dependencies များ မရှိပါက ဤလမ်းညွှန်တွင် install အဆင့်ကို လုပ်ဆောင်ပါ။
ဆာဗာ မစတင်ပါက Node.js 26.14.0 ကို ရွေးထားကြောင်း စစ်ဆေးပါ။

## နားလည်မှုကို စစ်ဆေးပါ

ဘာကြောင့် `npm start` က ဝဘ်စာမျက်နှာကို မဖွင့်တာလဲ။ ဤဆာဗာသည် client တစ်ခုထံမှ stdio
မှတစ်ဆင့် ပေးပို့လာမည့် MCP မက်ဆေ့ချ်များကို စောင့်နေသည်။

## အနှစ်ချုပ်

ဂဏန်းတွက်စက်သည် ဒေသတွင်း stdio client တစ်ခုသို့ ဂဏန်းသင်္ချာဆိုင်ရာ ကိရိယာများကို ပံ့ပိုးပေးသည်။

## နောက်တစ်ဆင့်

ဆက်လက်လေ့လာရန် [သင်၏ ပထမဆုံး client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->