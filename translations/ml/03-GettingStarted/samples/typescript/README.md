# TypeScript കാൽക്കുലേറ്റർ ഉദാഹരണം

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP സ്പെസിഫിക്കേഷൻ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## നിങ്ങൾ പഠിക്കുന്നത്

stdio വഴി ഗണിത ടൂളുകൾ ലഭ്യമാക്കുന്ന ഒരു പ്രാദേശിക കാൽക്കുലേറ്റർ പ്രവർത്തിപ്പിക്കുകയും പരിശോധിക്കുകയും ചെയ്യുക.

## മുൻവ്യവസ്ഥകൾ

ഈ കാൽക്കുലേറ്റർ modular SDK 2.4.0-യും ഓരോ അഭ്യർത്ഥനയ്ക്കുമുള്ള ആധുനിക stdio-യും ഉപയോഗിക്കുന്നു. ആരംഭിക്കുന്ന
സന്ദേശങ്ങൾ stderr-ലേക്കാണ് പോകുന്നത്; stdout MCP JSON-RPC സന്ദേശങ്ങൾക്കായി നീക്കിവച്ചിരിക്കുന്നു. ഉപയോഗിക്കുക
Node.js 26.14.0 LTS.

ഈ ഐച്ഛിക ഉദാഹരണം അനുബന്ധമായി വരുന്നത് [നിങ്ങളുടെ ആദ്യ സെർവർ](../../01-first-server/README.md).
AI സേവനമോ API കീ-യോ ഇല്ലാതെ, ഇത് ഒരു പ്രാദേശിക MCP ക്ലയന്റിന് ഗണിത ടൂളുകൾ ലഭ്യമാക്കുന്നു.
Stdio എന്നാൽ സ്റ്റാൻഡേർഡ് ഇൻപുട്ടും ഔട്ട്പുട്ടും എന്നാണ്; സെർവറിന് അഭ്യർത്ഥനകൾ ലഭിക്കുന്നത് ഒരു
ഈ സ്ട്രീമുകൾ വഴി പ്രാദേശിക ക്ലയന്റിൽ നിന്നാണ്.

ഇതാ കാൽക്കുലേറ്റർ നടപ്പാക്കൽ [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## ഇൻസ്റ്റാൾ ചെയ്യുക

ഇതിൽ നിന്ന് `03-GettingStarted/samples/typescript`, പ്രവർത്തിപ്പിക്കുക:

```bash
npm install
```

## പ്രവർത്തിപ്പിക്കുക

```bash
npm start
```

സ്റ്റാൻഡേർഡ് ഇൻപുട്ടിൽ MCP സന്ദേശങ്ങൾക്കായി സെർവർ കാത്തിരിക്കുന്നു; ഇത് ഒരു വെബ് സെർവർ അല്ല.
ഇത് നിർത്താൻ Ctrl+C അമർത്തുക. അനുയോജ്യമായ ഒരു MCP ഹോസ്റ്റ് ഇതിനെ സബ്‌പ്രോസസായി ആരംഭിക്കണം.

## ബിൽഡ് ചെയ്ത് പരിശോധിക്കുക

ദീർഘനേരം പ്രവർത്തിക്കുന്ന സെർവർ ആരംഭിക്കാതെ ബിൽഡ് ചെയ്യുക:

```bash
npm run build
```

പ്രാദേശിക stdio സ്മോക്ക് ടെസ്റ്റ് പ്രവർത്തിപ്പിക്കുക; ഇത് ഉദാഹരണം ബിൽഡ് ചെയ്ത്, എല്ലാ കാൽക്കുലേറ്റർ ടൂളുകളും പട്ടികപ്പെടുത്തുകയും വിളിക്കുകയും, പൂജ്യം കൊണ്ട് ഹരിക്കുന്നതും പരിശോധിക്കുകയും ചെയ്യുന്നു:
പ്രാദേശിക stdio സ്മോക്ക് ടെസ്റ്റ് പ്രവർത്തിപ്പിക്കുക; ഇത് ഉദാഹരണം ബിൽഡ് ചെയ്ത്, എല്ലാ കാൽക്കുലേറ്റർ ടൂളുകളും പട്ടികപ്പെടുത്തുകയും വിളിക്കുകയും, പൂജ്യം കൊണ്ട് ഹരിക്കുന്നതും പരിശോധിക്കുകയും ചെയ്യുന്നു:

```bash
npm test
```

ഈ ടെസ്റ്റ് ടൂളുകൾ കണ്ടെത്തുന്നതും, നാല് ഗണിത പ്രവർത്തനങ്ങളും, പൂജ്യം കൊണ്ട് ഹരിക്കുമ്പോഴുള്ള പിശകും പരിശോധിക്കുന്നു. ഡിപെൻഡൻസികൾ ഇല്ലെങ്കിൽ, ഈ ഡയറക്ടറിയിൽ ഇൻസ്റ്റാൾ ഘട്ടം പ്രവർത്തിപ്പിക്കുക;
ബിൽഡ് പരാജയപ്പെട്ടാൽ, Node.js 26.14.0 തിരഞ്ഞെടുത്തിട്ടുണ്ടെന്ന് ഉറപ്പാക്കുക.
ബിൽഡ് പരാജയപ്പെട്ടാൽ, Node.js 26.14.0 തിരഞ്ഞെടുത്തിട്ടുണ്ടെന്ന് ഉറപ്പാക്കുക.

## നിങ്ങളുടെ ധാരണ പരിശോധിക്കുക

എന്തുകൊണ്ടാണ് `npm start` ഒരു വെബ് പേജ് തുറക്കാത്തത്? ഈ സെർവർ ഒരു ക്ലയന്റിൽ നിന്ന് stdio വഴി MCP സന്ദേശങ്ങൾക്കായി കാത്തിരിക്കുന്നു.
ഒരു ക്ലയന്റിൽ നിന്ന് stdio വഴി MCP സന്ദേശങ്ങൾക്കായി കാത്തിരിക്കുന്നു.

## സംഗ്രഹം

ഈ ഐച്ഛിക കാൽക്കുലേറ്റർ ഒരു പ്രാദേശിക stdio ക്ലയന്റിന് ഗണിത ടൂളുകൾ ലഭ്യമാക്കുന്നു.

## അടുത്തത്

തുടരുക [നിങ്ങളുടെ ആദ്യ ക്ലയന്റ്](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->