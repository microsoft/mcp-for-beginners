# വിപുലമായ സെർവർ ഉപയോഗം

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**നില:** വിപുലം; ഐച്ഛികം. **ആസൂത്രിത സമയം:** 60–120 മിനിറ്റ്, ഇതിൽ ഉൾപ്പെടാത്തത്
സജ്ജീകരണ സമയം. **മുൻവ്യവസ്ഥ:** ഇതിൽ ഒരു സെർവർ നിർമ്മിക്കുകയും പരിശോധിക്കുകയും ചെയ്യുക
[പ്രധാന പഠനപാത](../README.md#your-learning-path).

**ഐച്ഛിക പാത:** ഇതിൽ നിന്ന് [പഠനപാത](../README.md#your-learning-path);
തുടർന്ന് അതിലേക്ക് മടങ്ങുകയോ പര്യവേക്ഷണം ചെയ്യുകയോ ചെയ്യുക
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## നിങ്ങൾ എന്തെല്ലാം പഠിക്കും

ഉയർന്ന തലത്തിലുള്ള രജിസ്ട്രേഷനും താഴ്ന്ന തലത്തിലുള്ള ഹാൻഡ്ലറുകളും താരതമ്യം ചെയ്യുക; ടൂൾ
ആർഗ്യുമെന്റുകൾ Pydantic അല്ലെങ്കിൽ Zod ഉപയോഗിച്ച് സാധൂകരിക്കുക.

താഴെയുള്ള കോഡ് ഭാഗങ്ങൾ നടപ്പാക്കലിലെ ഓരോ ഘടകവും ഉദാഹരിക്കുന്നു.
പൂർണ്ണ സജ്ജീകരണത്തിനും പ്രവർത്തിപ്പിക്കാവുന്ന ഉദാഹരണങ്ങൾക്കും, തിരഞ്ഞെടുക്കുക
[Python അല്ലെങ്കിൽ TypeScript ഗൈഡ്](./code/README.md).

MCP SDK-യിൽ പുറത്തുകാണിക്കുന്ന സെർവറുകൾ രണ്ട് തരത്തിലുണ്ട്: സാധാരണ സെർവറും താഴ്ന്ന തലത്തിലുള്ള സെർവറും. സാധാരണയായി, സവിശേഷതകൾ ചേർക്കാൻ സാധാരണ സെർവറാണ് ഉപയോഗിക്കുക. എന്നാൽ ചില സന്ദർഭങ്ങളിൽ താഴ്ന്ന തലത്തിലുള്ള സെർവർ ആശ്രയിക്കാൻ നിങ്ങൾ ആഗ്രഹിച്ചേക്കാം, ഉദാഹരണത്തിന്:

- മികച്ച ആർക്കിടെക്ചർ. സാധാരണ സെർവറും താഴ്ന്ന തലത്തിലുള്ള സെർവറും ചേർത്ത് വൃത്തിയുള്ള ഒരു ആർക്കിടെക്ചർ സൃഷ്ടിക്കാനാകും. എന്നാൽ താഴ്ന്ന തലത്തിലുള്ള സെർവർ ഉപയോഗിക്കുമ്പോൾ അത് അൽപ്പം എളുപ്പമാണെന്ന് വാദിക്കാം.
- പ്രോട്ടോക്കോൾ നിയന്ത്രണം. താഴ്ന്ന തലത്തിലുള്ള സെർവർ ടൈപ്പ് ചെയ്ത അഭ്യർത്ഥന ഹാൻഡ്ലറുകൾ
  നേരിട്ട് പുറത്തുകാണിക്കുന്നു. ക്ലയന്റിന്റെ ഉടമസ്ഥതയിലുള്ള മോഡൽ കോളുകൾക്ക്, ഉപയോഗിക്കുക
  [നേരിട്ടുള്ള പ്രൊവൈഡർ LLM ക്ലയന്റുകൾ](../03-llm-client/README.md), പകരം നിർത്തിയ
  സാമ്പിളിംഗ്. സംവേദനക്ഷമമല്ലാത്ത ഉപയോക്തൃ ഇൻപുട്ടിന്, ഉപയോഗിക്കുക
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## സാധാരണ സെർവറും താഴ്ന്ന തലത്തിലുള്ള സെർവറും

സാധാരണ സെർവർ ഉപയോഗിച്ച് MCP Server സൃഷ്ടിക്കുന്നത് ഇങ്ങനെയാണ്

**Python**

```python
from mcp.server import MCPServer

mcp = MCPServer("Demo")

# Add an addition tool

@mcp.tool()

def add(a: int, b: int) -> int:

    """Add two numbers"""

    return a + b
```

**TypeScript**

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { z } from "zod";
const server = new McpServer({ name: "demo-server", version: "1.0.0" });
server.registerTool("add", { inputSchema: z.object({ a: z.number(), b: z.number() }) }, async ({ a, b }) => ({ content: [{ type: "text", text: String(a + b) }] }));
```

സെർവറിന് വേണ്ട ഓരോ ടൂളും റിസോഴ്‌സും പ്രോംപ്റ്റും നിങ്ങൾ വ്യക്തമായി ചേർക്കുന്നു എന്നതാണ് കാര്യം. അതിൽ തെറ്റൊന്നുമില്ല.  

### താഴ്ന്ന തലത്തിലുള്ള സെർവർ സമീപനം

താഴ്ന്ന തലത്തിലുള്ള സമീപനത്തിൽ, പ്രോട്ടോക്കോൾ രീതികൾ നേരിട്ട് കൈകാര്യം ചെയ്യുന്നു. ഈ ഉദാഹരണത്തിലെ
ടൂളുകൾക്കായി, രണ്ട് ഹാൻഡ്ലറുകൾ നിർവചിക്കുക:

- എല്ലാ ടൂളുകളും പട്ടികപ്പെടുത്തൽ. ടൂളുകൾ പട്ടികപ്പെടുത്താനുള്ള എല്ലാ ശ്രമങ്ങൾക്കും ഒരു ഫംഗ്ഷൻ ഉത്തരവാദിയായിരിക്കും.
- എല്ലാ ടൂളുകളെയും വിളിക്കൽ. ഇവിടെയും, ടൂൾ വിളിക്കാനുള്ള അഭ്യർത്ഥനകൾ കൈകാര്യം ചെയ്യുന്നത് ഒരേയൊരു ഫംഗ്ഷനാണ്

അത് കുറച്ച് ജോലിയാണെന്ന് തോന്നുന്നില്ലേ? അതായത്, ഒരു ടൂൾ രജിസ്റ്റർ ചെയ്യുന്നതിനുപകരം, എല്ലാ ടൂളുകളും പട്ടികപ്പെടുത്തുമ്പോൾ അത് പട്ടികയിലുണ്ടെന്നും ടൂൾ വിളിക്കാനുള്ള അഭ്യർത്ഥന വരുമ്പോൾ അത് വിളിക്കപ്പെടുന്നുവെന്നും ഉറപ്പാക്കിയാൽ മതി. 

കോഡ് ഇപ്പോൾ എങ്ങനെയുണ്ടെന്ന് നോക്കാം:

**Python:** SDK 2.x-ൽ (`mcp>=2.3.0,<3`), അസിങ്ക് ഹാൻഡ്ലറുകൾ
`Server` കൺസ്ട്രക്ടറിലേക്ക് നൽകുക. ഓരോന്നിനും ഒരു അഭ്യർത്ഥനാ കോൺടെക്സ്റ്റും ടൈപ്പ് ചെയ്ത പാരാമീറ്ററുകളും ലഭിക്കും
കൂടാതെ പൂർണ്ണമായ ഫല ഒബ്ജക്റ്റ് തിരികെ നൽകും. ഈ അഭ്യാസം കാണിക്കുന്നത്
[പട്ടികപ്പെടുത്തൽ ഹാൻഡ്ലറാണ്](#-3--handle-tool-listing).

ഇതിലെ [TypeScript പട്ടികപ്പെടുത്തൽ ഹാൻഡ്ലർ](#-3--handle-tool-listing) അതേ
അഭ്യാസത്തിലാണ്.

ഈ ഹാൻഡ്ലറുകൾ ടൂൾ നിർവചനങ്ങൾ തിരികെ നൽകുന്നു. ഓരോ ടൂളിനും ഒരു പേരും ഇൻപുട്ട്
സ്കീമയും ഉണ്ട്; Python അഭ്യാസത്തിൽ ഒരു വിവരണവും ഉൾപ്പെടുത്തിയിട്ടുണ്ട്. നിർവചനങ്ങൾ
ഉദാഹരണത്തിന്, വേറൊരു ഫോൾഡറിൽ സൂക്ഷിക്കാം:

```text
app
--| tools
----| add
----| substract
--| resources
----| products
----| schemas
--| prompts
----| product-description
```

മികച്ചത്, നമ്മുടെ ആർക്കിടെക്ചർ വളരെ വൃത്തിയായി ക്രമീകരിക്കാനാകും.

ടൂളുകൾ വിളിക്കുന്നതെങ്ങനെ? ആശയവും അതുതന്നെയാണോ—ഏത് ടൂളായാലും വിളിക്കാൻ ഒരേയൊരു ഹാൻഡ്ലർ? അതെ, കൃത്യമായി. അതിനുള്ള കോഡ് ഇതാ:

**Python:** കാണുക [വിളിക്കൽ ഹാൻഡ്ലർ](#-4--handle-calling-a-tool) അഭ്യാസത്തിൽ.
ഇത് പേരിട്ട ടൂൾ തിരഞ്ഞെടുക്കുകയും അതിന്റെ ആർഗ്യുമെന്റുകൾ സാധൂകരിക്കുകയും ഒരു ടൂൾ ഫലം തിരികെ നൽകുകയും ചെയ്യുന്നു.

ഇതിലെ [TypeScript ഉദാഹരണത്തിൽ](#-3--handle-tool-listing) രണ്ട് ഹാൻഡ്ലറുകളും ഉൾപ്പെടുന്നു: അത്
പേരിട്ട ടൂൾ കണ്ടെത്തുകയും ആർഗ്യുമെന്റുകൾ സാധൂകരിക്കുകയും അതിന്റെ കോൾബാക്ക് വിളിക്കുകയും ചെയ്യുന്നു.

## സാധൂകരണത്തിലൂടെ സമീപനം മെച്ചപ്പെടുത്തൽ

ടൂൾ ഹാൻഡ്ലറുകൾക്ക് ലഭിക്കുന്ന ആർഗ്യുമെന്റുകളും സാധൂകരിക്കണം. ഈ ഉദാഹരണത്തിൽ Python ഉപയോഗിക്കുന്നത്
Pydantic ആണ്; TypeScript ഉപയോഗിക്കുന്നത് Zod ആണ്. ലക്ഷ്യം:

- ഒരു സവിശേഷത സൃഷ്ടിക്കുന്നതിനുള്ള ലോജിക് (ടൂൾ, റിസോഴ്‌സ്, അല്ലെങ്കിൽ പ്രോംപ്റ്റ്) അതിന്റെ നിർദ്ദിഷ്ട ഫോൾഡറിലേക്ക് മാറ്റുക.
- ഉദാഹരണത്തിന്, ടൂൾ വിളിക്കാൻ ആവശ്യപ്പെടുന്ന ഇൻകമിംഗ് അഭ്യർത്ഥന സാധൂകരിക്കാനുള്ള മാർഗം ചേർക്കുക.

### ഒരു സവിശേഷത സൃഷ്ടിക്കുക

സവിശേഷതകൾക്ക് വ്യത്യസ്ത ആവശ്യമായ ഫീൽഡുകളുണ്ട്. ടൂൾ [അഭ്യാസം](#-2--creating-a-tool)
ഒരു `add` ടൂളും അതിന്റെ ഇൻപുട്ട് സ്കീമയും നിർവചിക്കുന്നു. Python ഹാൻഡ്ലർ അതിന്റെ
ആർഗ്യുമെന്റുകൾ Pydantic ഉപയോഗിച്ച് സാധൂകരിക്കുന്നു; സാധൂകരണ പിശക് ക്ലയന്റിനെ അറിയിക്കുന്നത്
വിളിക്കൽ ഹാൻഡ്ലറാണ്.

**TypeScript**

```typescript
// tools/tool.ts
import { z } from 'zod';
import type { CallToolResult } from "@modelcontextprotocol/server";
import { MathInputSchema } from "./schema.js";

export interface Tool {
    name: string;
    inputSchema: z.core.JSONSchema.JSONSchema;
    rawSchema: typeof MathInputSchema;
    callback: (args: z.infer<typeof MathInputSchema>) => Promise<CallToolResult>;
}
```

ഇതിലെ [TypeScript വിളിക്കൽ ഹാൻഡ്ലർ](#-3--handle-tool-listing) ഇൻകമിംഗ് ആർഗ്യുമെന്റുകൾ ടൂളിന്റെ Zod സ്കീമ ഉപയോഗിച്ച് പാഴ്സ് ചെയ്യുന്നു; തുടർന്ന് അതിന്റെ
കോൾബാക്ക് വിളിക്കുന്നു. ഇത് സാധൂകരണത്തെയും ടൂൾ ലോജിക്കിനെയും സെർവറിന്റെ അഭ്യർത്ഥനാ ഹാൻഡ്ലറുകളിൽ നിന്ന്
വേർതിരിക്കുന്നു.

## അഭ്യാസം: താഴ്ന്ന തലത്തിലുള്ള സെർവർ സൃഷ്ടിക്കൽ

ഈ അഭ്യാസത്തിൽ നമ്മൾ ചെയ്യുന്നത്:

1. ടൂളുകൾ പട്ടികപ്പെടുത്തുകയും വിളിക്കുകയും ചെയ്യുന്ന ഒരു താഴ്ന്ന തലത്തിലുള്ള സെർവർ സൃഷ്ടിക്കുക.
1. വികസിപ്പിച്ചുകൊണ്ടുപോകാൻ കഴിയുന്ന ഒരു ആർക്കിടെക്ചർ നടപ്പിലാക്കുക.
1. ടൂൾ കോളുകൾ ശരിയായി സാധൂകരിക്കപ്പെടുന്നുവെന്ന് ഉറപ്പാക്കാൻ സാധൂകരണം ചേർക്കുക.

### -1- ഒരു ആർക്കിടെക്ചർ സൃഷ്ടിക്കുക

കൂടുതൽ സവിശേഷതകൾ ചേർക്കുമ്പോൾ വിപുലീകരിക്കാൻ സഹായിക്കുന്ന ആർക്കിടെക്ചറാണ് ആദ്യം പരിഗണിക്കേണ്ടത്. അത് ഇങ്ങനെയിരിക്കും:

**Python**

```text
server.py
--| tools
----| __init__.py
----| add.py
----| schema.py
client.py
```

**TypeScript**

```text
server.ts
--| tools
----| add.ts
----| schema.ts
client.ts
```

ഇപ്പോൾ, tools ഫോൾഡറിലേക്ക് പുതിയ ടൂളുകൾ എളുപ്പത്തിൽ ചേർക്കാനാകുന്ന ആർക്കിടെക്ചർ സജ്ജീകരിച്ചുകഴിഞ്ഞു. റിസോഴ്‌സുകൾക്കും പ്രോംപ്റ്റുകൾക്കുമായി ഉപഡയറക്ടറികൾ ചേർക്കാൻ ഇതേ രീതി പിന്തുടരാം.

### -2- ഒരു ടൂൾ സൃഷ്ടിക്കൽ

അടുത്തതായി ഒരു ടൂൾ സൃഷ്ടിക്കുന്നത് എങ്ങനെയെന്ന് നോക്കാം. ആദ്യം, അത് അതിന്റെ *tool* ഉപഡയറക്ടറിയിൽ ഇങ്ങനെ സൃഷ്ടിക്കണം:

**Python**

```python
from .schema import AddInputModel

async def add_handler(args) -> float:
    """Handler function for the add tool."""
    input_model = AddInputModel.model_validate(args)
    return float(input_model.a) + float(input_model.b)

add = {
    "name": "add",
    "description": "Adds two numbers",
    "input_schema": AddInputModel,
    "handler": add_handler
}
```

ഇതിലെ `add` dictionary-യിൽ പേര്, വിവരണം, ഇൻപുട്ട് സ്കീമ, ഹാൻഡ്ലർ എന്നിവയുണ്ട്.

കൂടാതെ *schema.py* എന്നതും ഉണ്ട്; നമ്മുടെ ടൂൾ ഉപയോഗിക്കുന്ന ഇൻപുട്ട് സ്കീമ നിർവചിക്കാൻ ഇത് ഉപയോഗിക്കുന്നു:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

നമ്മൾ *__init__.py* യും പൂരിപ്പിക്കണം; അങ്ങനെ tools ഡയറക്ടറി ഒരു മൊഡ്യൂളായി കണക്കാക്കപ്പെടും. കൂടാതെ, അതിലുള്ള മൊഡ്യൂളുകൾ ഇങ്ങനെ പുറത്തുകാണിക്കണം:

```python
from .add import add

tools = {
  add["name"] : add
}
```

കൂടുതൽ ടൂളുകൾ ചേർക്കുമ്പോൾ ഈ ഫയലിലേക്ക് കൂടുതൽ ചേർക്കാം.

**TypeScript**

```typescript
import { Tool } from "./tool.js";
import { MathInputSchema } from "./schema.js";
import { z } from "zod";

export default {
    name: "add",
    rawSchema: MathInputSchema,
    inputSchema: z.toJSONSchema(MathInputSchema, { target: "draft-7" }),
    callback: async ({ a, b }) => {
        return {
            content: [{ type: "text", text: String(a + b) }]
        };
    }
} as Tool;
```

ഇവിടെ ഗുണവിശേഷതകൾ അടങ്ങിയ ഒരു dictionary സൃഷ്ടിക്കുന്നു:

- name, ടൂളിന്റെ പേര്.
- rawSchema, ഇൻകമിംഗ് അഭ്യർത്ഥനകളിൽ ഈ ടൂൾ വിളിക്കാനുള്ള അഭ്യർത്ഥനകൾ സാധൂകരിക്കാൻ ഉപയോഗിക്കുന്ന Zod സ്കീമ.
- inputSchema, ക്ലയന്റുകൾ ടൂളുകൾ പട്ടികപ്പെടുത്തുമ്പോൾ അവർക്കു കാണിക്കുന്ന JSON സ്കീമ.
- callback, ടൂൾ പ്രവർത്തിപ്പിക്കാൻ ഇത് ഉപയോഗിക്കുന്നു.

ഈ `schema.ts` ഫയൽ ഇൻപുട്ട് സ്കീമ നിർവചിക്കുന്നു:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

ഈ `index.ts` ഫയൽ സെർവറിനായുള്ള ടൂളുകൾ ശേഖരിക്കുന്നു:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

ശരി, ഇനി നമ്മുടെ ടൂളുകൾ പട്ടികപ്പെടുത്തുന്നത് കൈകാര്യം ചെയ്യാം.

### -3- ടൂൾ പട്ടികപ്പെടുത്തൽ കൈകാര്യം ചെയ്യുക

അടുത്തതായി, ടൂളുകൾ പട്ടികപ്പെടുത്തുന്നത് കൈകാര്യം ചെയ്യാൻ അതിനായി ഒരു അഭ്യർത്ഥനാ ഹാൻഡ്ലർ സജ്ജീകരിക്കണം. സെർവർ ഫയലിൽ ചേർക്കേണ്ടത് ഇതാ:

**Python**

```python
import sys
import mcp.types as types
from mcp.server import ServerRequestContext
from tools import tools

def convert_to_json(model_cls: type) -> dict:
    return model_cls.model_json_schema()

async def handle_list_tools(
    ctx: ServerRequestContext, params: types.PaginatedRequestParams | None
) -> types.ListToolsResult:
    """List available tools."""
    vm_tools = []
    for tool in tools.values():
        # stdio servers must keep stdout for MCP messages, so log to stderr
        print(f"Registered tool: {tool['name']}", file=sys.stderr)
        vm_tools.append(
            types.Tool(
                name=tool["name"],
                description=tool["description"],
                input_schema=convert_to_json(tool["input_schema"]),
            )
        )
    return types.ListToolsResult(tools=vm_tools)
```

ഇവിടെ, നമ്മൾ ഫംഗ്ഷൻ നടപ്പിലാക്കുന്നു `handle_list_tools` പിന്നീട് അതിനെ സെർവറിലേക്ക് ഇങ്ങനെ നൽകുന്നു `on_list_tools=handle_list_tools`. ഈ ഫംഗ്ഷനിൽ ടൂളുകളുടെ ഒരു പട്ടിക തയ്യാറാക്കണം. ഓരോ ടൂളിനും പേര്, വിവരണം, ഇൻപുട്ട് സ്കീമ എന്നിവ ഉണ്ടായിരിക്കണമെന്ന് ശ്രദ്ധിക്കുക (`input_schema` Python-ൽ, `inputSchema` വയർ വഴി കൈമാറുമ്പോൾ). `convert_to_json` Pydantic മോഡലിനെ JSON സ്കീമയാക്കി മാറ്റുന്നു; നടപ്പാക്കൽ കാണാൻ [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) നോക്കുക.   

**TypeScript**

ഉപയോഗിക്കുക `setRequestHandler` രീതി സ്ട്രിംഗിനൊപ്പം `"tools/list"` പട്ടികപ്പെടുത്തൽ ഹാൻഡ്ലർ ഇൻസ്റ്റാൾ ചെയ്യാൻ:

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { tools } from "./tools/index.js";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" }, { capabilities: { tools: {} } });
  server.server.setRequestHandler("tools/list", async () => ({
    tools: tools.map(tool => ({
      name: tool.name, inputSchema: {
        ...tool.inputSchema,
        type: "object" as const,
        properties: z.record(z.string(), z.json()).parse(tool.inputSchema.properties),
      },
    })),
  }));
  server.server.setRequestHandler("tools/call", async request => {
    const tool = tools.find(tool => tool.name === request.params.name);
    if (!tool) {
      return { isError: true, content: [{ type: "text", text: `Tool ${request.params.name} not found.` }] };
    }
    const parsed = tool.rawSchema.safeParse(request.params.arguments);
    if (!parsed.success) {
      return { isError: true, content: [{ type: "text", text: `Invalid arguments: ${parsed.error.message}` }] };
    }
    const input = parsed.data;
    const result = await tool.callback(input);
      return {
        content: [{
          type: "text",
          text: `Tool ${tool.name} called with arguments: ${JSON.stringify(input)}, result: ${JSON.stringify(result)}`,
        }],
      };
  });
  return server;
}

export async function start(): Promise<void> {
  serveStdio(createServer, { legacy: "reject", onerror: console.error });
  console.error("Starting modern MCP server...");
}
```

ശരി, ഇപ്പോൾ ടൂളുകൾ പട്ടികപ്പെടുത്താനുള്ള ഭാഗം പൂർത്തിയായി. ഇനി ടൂളുകൾ എങ്ങനെ വിളിക്കാമെന്ന് നോക്കാം.

### -4- ഒരു ടൂൾ വിളിക്കുന്നത് കൈകാര്യം ചെയ്യുക

ഒരു ടൂൾ വിളിക്കാൻ മറ്റൊരു അഭ്യർത്ഥനാ ഹാൻഡ്ലർ സജ്ജീകരിക്കണം. ഏത് സവിശേഷത വിളിക്കണമെന്നും ഏതെല്ലാം ആർഗ്യുമെന്റുകളോടെയെന്നും വ്യക്തമാക്കുന്ന അഭ്യർത്ഥന കൈകാര്യം ചെയ്യുന്നതിലായിരിക്കും ഇതിന്റെ ശ്രദ്ധ.

**Python**

ഇതുപോലൊരു ഫംഗ്ഷൻ നടപ്പിലാക്കാം `handle_call_tool` അത് സെർവറിലേക്ക് ഇങ്ങനെ നൽകാം `on_call_tool=handle_call_tool`. ആ ഫംഗ്ഷനിൽ ടൂളിന്റെ പേരും ആർഗ്യുമെന്റുകളും വേർതിരിച്ചെടുക്കുകയും, ആ ടൂളിനുള്ള ആർഗ്യുമെന്റുകൾ സാധുവാണെന്ന് ഉറപ്പാക്കുകയും വേണം. ആർഗ്യുമെന്റുകൾ ഈ ഫംഗ്ഷനിലോ യഥാർത്ഥ ടൂളിലേക്കുള്ള തുടർനടപടിയിലോ സാധൂകരിക്കാം.

```python
async def handle_call_tool(
    ctx: ServerRequestContext, params: types.CallToolRequestParams
) -> types.CallToolResult:
    name = params.name
    arguments = params.arguments or {}

    # tools is a dictionary with tool names as keys
    if name not in tools:
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Unknown tool: {name}")],
            is_error=True,
        )

    tool = tools[name]

    try:
        result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)
    except ValueError as e:
        # Report tool failures as a result with is_error set, so the client
        # (and the LLM behind it) sees the message instead of a protocol error
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Error calling tool {name}: {e}")],
            is_error=True,
        )

    return types.CallToolResult(
        content=[types.TextContent(type="text", text=str(result))]
    )

server = Server("example-server", on_list_tools=handle_list_tools, on_call_tool=handle_call_tool)
```

ഇവിടെ നടക്കുന്നത് ഇതാണ്:

- ടൂളിന്റെ പേരും ആർഗ്യുമെന്റുകളും അഭ്യർത്ഥനാ പാരാമീറ്ററുകളിൽ നിന്നാണ് ലഭിക്കുന്നത്, `params.name` കൂടാതെ `params.arguments`.

- ടൂളിനെ വിളിക്കുന്നത് `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`ഉപയോഗിച്ചാണ്. ആർഗ്യുമെന്റുകളുടെ സാധൂകരണം നടക്കുന്നത് `handler` ഫംഗ്ഷനിലേക്ക് ചൂണ്ടിക്കാണിക്കുന്ന പ്രോപ്പർട്ടിയിലാണ്; പരാജയപ്പെട്ടാൽ അത് ഒരു എക്സെപ്ഷൻ ഉയർത്തും. 

ഇതോടെ താഴ്ന്ന തലത്തിലുള്ള സെർവർ ഉപയോഗിച്ച് ടൂളുകൾ പട്ടികപ്പെടുത്തുന്നതും വിളിക്കുന്നതും പൂർണ്ണമായി മനസ്സിലായി.

കാണുക [പൂർണ്ണമായ ഉദാഹരണം](./code/README.md) ഇവിടെ

## അസൈൻമെന്റ്

tools ഡയറക്ടറിയിലും അതിന്റെ ഇൻഡക്സിലും ഒരു ടൂൾ ചേർക്കുക. റിസോഴ്‌സുകൾക്കോ പ്രോംപ്റ്റുകൾക്കോ,
അനുബന്ധ ഹാൻഡ്ലറുകളും രജിസ്ട്രേഷനുകളും ചേർക്കുക.

ഉപയോഗിക്കുക [പൂർണ്ണ ഉദാഹരണങ്ങൾ](./code/README.md) ആരംഭ മാതൃകയായി.

## സംഗ്രഹം

ഈ അധ്യായത്തിൽ, താഴ്ന്ന തലത്തിലുള്ള സെർവർ സമീപനം എങ്ങനെ പ്രവർത്തിക്കുന്നുവെന്നും തുടർച്ചയായി വികസിപ്പിക്കാവുന്ന മികച്ച ആർക്കിടെക്ചർ സൃഷ്ടിക്കാൻ അത് എങ്ങനെ സഹായിക്കുമെന്നും കണ്ടു. സാധൂകരണത്തെക്കുറിച്ചും ചർച്ച ചെയ്തു; ഇൻപുട്ട് സാധൂകരണത്തിനുള്ള സ്കീമകൾ സൃഷ്ടിക്കാൻ സാധൂകരണ ലൈബ്രറികൾ എങ്ങനെ ഉപയോഗിക്കാമെന്നും പരിചയപ്പെടുത്തി.

## നിങ്ങളുടെ ധാരണ പരിശോധിക്കുക

താഴ്ന്ന തലത്തിലുള്ള ഹാൻഡ്ലറിൽ ആർഗ്യുമെന്റുകൾ സാധൂകരിക്കുന്നത് എന്തിന്? ഒരു വിളിക്കുന്നയാൾ അസാധുവായ ഇൻപുട്ട് അയയ്ക്കാം;
അത് പ്രഖ്യാപിച്ച സ്കീമയോട് പൊരുത്തപ്പെടുമെന്ന് കരുതാതെ ഹാൻഡ്ലർ അത് നിരസിക്കണം.

## അടുത്തത്

മടങ്ങുക [പഠനപാതയിലേക്ക്](../README.md#your-learning-path) അല്ലെങ്കിൽ പര്യവേക്ഷണം ചെയ്യുക
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->