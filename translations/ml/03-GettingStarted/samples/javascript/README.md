# JavaScript കാൽക്കുലേറ്റർ ഉദാഹരണം

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ഈ കാൽക്കുലേറ്റർ modular SDK 2.4.0-യും ആധുനിക ഓരോ അഭ്യർത്ഥനയ്ക്കുമുള്ള stdio-യും ഉപയോഗിക്കുന്നു. ആരംഭത്തിലെ
സന്ദേശങ്ങൾ stderr-ലേക്ക് പോകുന്നു; stdout MCP JSON-RPC സന്ദേശങ്ങൾക്കായി മാറ്റിവെച്ചിരിക്കുന്നു. ഉപയോഗിക്കുക
Node.js 26.14.0 LTS.

ഈ ഐച്ഛിക ഉദാഹരണം ഇതോടൊപ്പമുള്ളതാണ് [നിങ്ങളുടെ ആദ്യ സെർവർ](../../01-first-server/README.md).
AI സേവനമോ API key-യോ ഇല്ലാതെ, ഒരു പ്രാദേശിക MCP ക്ലയന്റിന് ഗണിതക്രിയാ ടൂളുകൾ ഇത് ലഭ്യമാക്കുന്നു.

## നിങ്ങൾ എന്താണ് പഠിക്കുക

stdio വഴി ഗണിതക്രിയാ ടൂളുകൾ ലഭ്യമാക്കുന്ന ഒരു പ്രാദേശിക കാൽക്കുലേറ്റർ പ്രവർത്തിപ്പിക്കുകയും പരീക്ഷിക്കുകയും ചെയ്യുക.

## മുൻവ്യവസ്ഥകൾ

മുകളിലെ ആദ്യ സെർവർ പാഠം അവലോകനം ചെയ്ത് Node.js 26.14.0 LTS ഉപയോഗിക്കുക.
stdio എന്നാൽ സ്റ്റാൻഡേർഡ് ഇൻപുട്ടും ഔട്ട്പുട്ടുമാണ്; ആ സ്ട്രീമുകൾ വഴി സെർവറിന് അഭ്യർത്ഥനകൾ ലഭിക്കുന്നത് ഒരു
പ്രാദേശിക ക്ലയന്റിൽ നിന്നാണ്.

ഇതിൽ കാൽക്കുലേറ്റർ നടപ്പാക്കൽ കാണാം [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## ഇൻസ്റ്റാൾ ചെയ്യുക

ഇതിൽ നിന്ന് `03-GettingStarted/samples/javascript`, പ്രവർത്തിപ്പിക്കുക:

```bash
npm install
```

## പ്രവർത്തിപ്പിക്കുക

```bash
npm start
```

സെർവർ സ്റ്റാൻഡേർഡ് ഇൻപുട്ടിൽ MCP സന്ദേശങ്ങൾക്കായി കാത്തിരിക്കുന്നു; ഇതൊരു വെബ് സെർവറല്ല.
അത് നിർത്താൻ Ctrl+C അമർത്തുക. അനുയോജ്യമായ ഒരു MCP ഹോസ്റ്റ് അതിനെ ഒരു സബ്‌പ്രോസസായി ആരംഭിക്കണം.

## പരീക്ഷിക്കുക

സെർവർ ആരംഭിക്കുകയും എല്ലാ കാൽക്കുലേറ്റർ ടൂളുകളും പട്ടികപ്പെടുത്തുകയും വിളിക്കുകയും, പൂജ്യം കൊണ്ട് ഹരിക്കുന്നതും പരിശോധിക്കുകയും ചെയ്യുന്ന പ്രാദേശിക stdio സ്മോക്ക് ടെസ്റ്റ്
പ്രവർത്തിപ്പിക്കുക:

```bash
npm test
```

ഈ ടെസ്റ്റ് കണ്ടെത്തൽ, നാല് ഗണിതക്രിയകൾ, പൂജ്യം കൊണ്ട് ഹരിക്കുമ്പോഴുള്ള
പിശക് എന്നിവ പരിശോധിക്കുന്നു. ഡിപെൻഡൻസികൾ ലഭ്യമല്ലെങ്കിൽ, ഈ ഡയറക്ടറിയിലെ ഇൻസ്റ്റാൾ ഘട്ടം പ്രവർത്തിപ്പിക്കുക;
സെർവർ ആരംഭിക്കുന്നില്ലെങ്കിൽ, Node.js 26.14.0 തിരഞ്ഞെടുത്തിട്ടുണ്ടെന്ന് ഉറപ്പാക്കുക.

## നിങ്ങളുടെ ധാരണ പരിശോധിക്കുക

എന്തുകൊണ്ട് `npm start` ഒരു വെബ് പേജ് തുറക്കുന്നില്ല? ഈ സെർവർ MCP സന്ദേശങ്ങൾക്കായി കാത്തിരിക്കുന്നു
ഒരു ക്ലയന്റിൽ നിന്ന് stdio വഴി.

## സംഗ്രഹം

കാൽക്കുലേറ്റർ ഒരു പ്രാദേശിക stdio ക്ലയന്റിന് ഗണിതക്രിയാ ടൂളുകൾ ലഭ്യമാക്കുന്നു.

## അടുത്തത്

തുടരുക [നിങ്ങളുടെ ആദ്യ ക്ലയന്റ്](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->