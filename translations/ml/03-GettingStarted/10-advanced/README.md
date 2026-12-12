# വിപുലമായ സെർവർ ഉപയോഗം

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**നില:** വിപുലമായത്; ഐച്ഛികം. **ആസൂത്രിത സമയം:** 60–120 മിനിറ്റ്, ഒഴിവാക്കി
സജ്ജീകരണ സമയം. **മുൻവ്യവസ്ഥ:** ഇതിൽ ഒരു സെർവർ നിർമ്മിക്കുകയും പരിശോധിക്കുകയും ചെയ്യുക
[അടിസ്ഥാന പഠനപാത](../README.md#your-learning-path).

**ഐച്ഛിക പാത:** ഇതിൽ നിന്ന് [പഠനപാത](../README.md#your-learning-path);
ശേഷം ഇതിലേക്ക് മടങ്ങുകയോ പര്യവേക്ഷണം ചെയ്യുകയോ ചെയ്യുക
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## നിങ്ങൾ പഠിക്കുന്നത്

ഉയർന്നതല രജിസ്ട്രേഷനും താഴ്ന്നതല ഹാൻഡ്ലറുകളും താരതമ്യം ചെയ്യുക; ടൂളിന്റെ
ആർഗ്യുമെന്റുകൾ Pydantic അല്ലെങ്കിൽ Zod ഉപയോഗിച്ച് സാധൂകരിക്കുക.

താഴെയുള്ള കോഡ് ശകലങ്ങൾ നടപ്പാക്കലിന്റെ ഓരോ ഭാഗവും ഉദാഹരിക്കുന്നു.
സമ്പൂർണ സജ്ജീകരണത്തിനും പ്രവർത്തിപ്പിക്കാവുന്ന ഉദാഹരണങ്ങൾക്കും തിരഞ്ഞെടുക്കുക
[Python അല്ലെങ്കിൽ TypeScript ഗൈഡ്](./code/README.md).

MCP SDK-യിൽ ലഭ്യമാക്കിയിരിക്കുന്ന സെർവറുകൾ രണ്ട് തരത്തിലുണ്ട്: സാധാരണ സെർവറും താഴ്ന്നതല സെർവറും. സാധാരണയായി, സവിശേഷതകൾ ചേർക്കാൻ നിങ്ങൾ സാധാരണ സെർവർ ഉപയോഗിക്കും. എന്നാൽ ചില സാഹചര്യങ്ങളിൽ, താഴ്ന്നതല സെർവറിനെ ആശ്രയിക്കാൻ നിങ്ങൾ ആഗ്രഹിച്ചേക്കാം. ഉദാഹരണത്തിന്:

- മികച്ച ആർക്കിടെക്ചർ. സാധാരണ സെർവറും താഴ്ന്നതല സെർവറും ഉപയോഗിച്ച് വൃത്തിയുള്ള ആർക്കിടെക്ചർ സൃഷ്ടിക്കാനാകും; എന്നാൽ താഴ്ന്നതല സെർവർ ഉപയോഗിച്ച് അത് കുറച്ചുകൂടി എളുപ്പമാണെന്ന് വാദിക്കാം.
- പ്രോട്ടോക്കോൾ നിയന്ത്രണം. താഴ്ന്നതല സെർവർ ടൈപ്പ് ചെയ്ത അഭ്യർത്ഥനാ ഹാൻഡ്ലറുകൾ
  നേരിട്ട് ലഭ്യമാക്കുന്നു. ക്ലയന്റ് ഉടമസ്ഥതയിലുള്ള മോഡൽ കോളുകൾക്കായി, ഒഴിവാക്കിയ
  [നേരിട്ടുള്ള പ്രൊവൈഡർ LLM ക്ലയന്റുകൾ](../03-llm-client/README.md)ഉപയോഗിക്കരുത്
  സാംപ്ലിങ്. സംവേദനക്ഷമമല്ലാത്ത ഉപയോക്തൃ ഇൻപുട്ടിനായി, ഉപയോഗിക്കുക
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## സാധാരണ സെർവറും താഴ്ന്നതല സെർവറും തമ്മിൽ

സാധാരണ സെർവർ ഉപയോഗിച്ച് ഒരു MCP സെർവർ സൃഷ്ടിക്കുന്നത് ഇങ്ങനെയാണ്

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

സെർവറിൽ ഉൾപ്പെടുത്താൻ ആഗ്രഹിക്കുന്ന ഓരോ ടൂളും റിസോഴ്‌സും പ്രോംപ്റ്റും നിങ്ങൾ വ്യക്തമായി ചേർക്കുന്നു എന്നതാണ് കാര്യം. അതിൽ തെറ്റൊന്നുമില്ല.  

### താഴ്ന്നതല സെർവർ സമീപനം

താഴ്ന്നതല സമീപനത്തിൽ, പ്രോട്ടോക്കോൾ രീതികൾ നിങ്ങൾ നേരിട്ട് കൈകാര്യം ചെയ്യുന്നു. ഈ ഉദാഹരണത്തിലെ
ടൂളുകൾക്കായി, രണ്ട് ഹാൻഡ്ലറുകൾ നിർവചിക്കുക:

- എല്ലാ ടൂളുകളും പട്ടികപ്പെടുത്തൽ. ടൂളുകൾ പട്ടികപ്പെടുത്താനുള്ള എല്ലാ ശ്രമങ്ങളും കൈകാര്യം ചെയ്യാൻ ഒരു ഫങ്ഷൻ ഉണ്ടായിരിക്കും.
- എല്ലാ ടൂളുകളും വിളിക്കൽ. ഇവിടെയും, ഒരു ടൂളിലേക്കുള്ള കോളുകൾ കൈകാര്യം ചെയ്യുന്നത് ഒരേയൊരു ഫങ്ഷനാണ്

അത് കുറച്ച് അധ്വാനമേ ആവശ്യപ്പെടൂ എന്ന് തോന്നുന്നില്ലേ? അതായത്, ഒരു ടൂൾ രജിസ്റ്റർ ചെയ്യുന്നതിനുപകരം, എല്ലാ ടൂളുകളും പട്ടികപ്പെടുത്തുമ്പോൾ അത് പട്ടികയിൽ ഉൾപ്പെടുന്നുവെന്നും ടൂൾ വിളിക്കാനുള്ള അഭ്യർത്ഥന വരുമ്പോൾ അത് വിളിക്കപ്പെടുന്നുവെന്നും ഉറപ്പാക്കിയാൽ മതി. 

കോഡ് എങ്ങനെയുണ്ടെന്ന് നോക്കാം:

**Python:** SDK 2.x-ൽ (`mcp>=2.3.0,<3`)അസിങ്ക്രണസ് ഹാൻഡ്ലറുകൾ
`Server` കൺസ്ട്രക്റ്ററിലേക്ക് നൽകുക. ഓരോന്നിനും അഭ്യർത്ഥനാ സന്ദർഭവും ടൈപ്പ് ചെയ്ത പാരാമീറ്ററുകളും ലഭിക്കും
കൂടാതെ പൂർണമായ ഫല ഒബ്ജക്റ്റ് നൽകും. ഈ അഭ്യാസം കാണിക്കുന്നത്
[പട്ടികപ്പെടുത്തൽ ഹാൻഡ്ലറാണ്](#-3--handle-tool-listing).

ഇതേ [TypeScript പട്ടികപ്പെടുത്തൽ ഹാൻഡ്ലർ](#-3--handle-tool-listing) അതേ
അഭ്യാസത്തിൽ കാണാം.

ഈ ഹാൻഡ്ലറുകൾ ടൂൾ നിർവചനങ്ങൾ നൽകുന്നു. ഓരോ ടൂളിനും ഒരു പേരും ഇൻപുട്ട്
സ്കീമയും ഉണ്ട്; Python അഭ്യാസത്തിൽ വിവരണവും ഉൾപ്പെടുന്നു. നിർവചനങ്ങൾ
ഒരു പ്രത്യേക ഫോൾഡറിൽ സൂക്ഷിക്കാം, ഉദാഹരണത്തിന്:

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

കൊള്ളാം, നമ്മുടെ ആർക്കിടെക്ചർ വളരെ വൃത്തിയായി ക്രമീകരിക്കാനാകും.

ടൂളുകൾ വിളിക്കുന്നതെന്ത്? അതും ഇതേ ആശയമാണോ—ഏത് ടൂളായാലും വിളിക്കാൻ ഒരു ഹാൻഡ്ലർ? അതെ, കൃത്യമായി. അതിനുള്ള കോഡ് ഇതാ:

**Python:** കാണുക [കോൾ ഹാൻഡ്ലർ](#-4--handle-calling-a-tool) അഭ്യാസത്തിൽ.
ഇത് പേരുനൽകിയ ടൂൾ തിരഞ്ഞെടുക്കുകയും അതിന്റെ ആർഗ്യുമെന്റുകൾ സാധൂകരിക്കുകയും ടൂൾ ഫലം നൽകുകയും ചെയ്യുന്നു.

ഇതിലെ [TypeScript ഉദാഹരണം](#-3--handle-tool-listing) രണ്ട് ഹാൻഡ്ലറുകളും ഉൾക്കൊള്ളുന്നു: അത്
പേരുനൽകിയ ടൂൾ കണ്ടെത്തുകയും ആർഗ്യുമെന്റുകൾ സാധൂകരിക്കുകയും അതിന്റെ കോൾബാക്ക് വിളിക്കുകയും ചെയ്യുന്നു.

## സാധൂകരണം ഉപയോഗിച്ച് സമീപനം മെച്ചപ്പെടുത്തൽ

ടൂൾ ഹാൻഡ്ലറുകൾക്ക് ലഭിക്കുന്ന ആർഗ്യുമെന്റുകളും സാധൂകരിക്കണം. ഈ ഉദാഹരണത്തിൽ Python ഉപയോഗിക്കുന്നത്
Pydantic-ഉം TypeScript ഉപയോഗിക്കുന്നത് Zod-ഉം ആണ്. ഇതിന്റെ ആശയം:

- ഒരു സവിശേഷത സൃഷ്ടിക്കുന്നതിനുള്ള ലൊജിക് മാറ്റുക (ടൂൾ, റിസോഴ്‌സ് അല്ലെങ്കിൽ പ്രോംപ്റ്റ്) അതിന്റെ പ്രത്യേക ഫോൾഡറിലേക്ക്.
- ഉദാഹരണത്തിന്, ഒരു ടൂൾ വിളിക്കാൻ ആവശ്യപ്പെടുന്ന ഇൻകമിങ് അഭ്യർത്ഥന സാധൂകരിക്കുന്ന സംവിധാനം ചേർക്കുക.

### ഒരു സവിശേഷത സൃഷ്ടിക്കൽ

സവിശേഷതകൾക്ക് ആവശ്യമായ ഫീൽഡുകൾ വ്യത്യസ്തമാണ്. ഈ [ടൂൾ അഭ്യാസം](#-2--creating-a-tool)
ഒരു `add` ടൂളും അതിന്റെ ഇൻപുട്ട് സ്കീമയും നിർവചിക്കുന്നു. Python ഹാൻഡ്ലർ അതിന്റെ
ആർഗ്യുമെന്റുകൾ Pydantic ഉപയോഗിച്ച് സാധൂകരിക്കുന്നു; സാധൂകരണ പിശക് ക്ലയന്റിനെ അറിയിക്കുന്നത്
കോൾ ഹാൻഡ്ലറാണ്.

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

ഇതിലെ [TypeScript കോൾ ഹാൻഡ്ലർ](#-3--handle-tool-listing) ഇൻകമിങ് ആർഗ്യുമെന്റുകൾ
കോൾബാക്ക് വിളിക്കുന്നതിന് മുമ്പ് ടൂളിന്റെ Zod സ്കീമ ഉപയോഗിച്ച് പാഴ്സ് ചെയ്യുന്നു. ഇതിലൂടെ
സാധൂകരണവും ടൂൾ ലൊജിക്കും സെർവറിന്റെ അഭ്യർത്ഥനാ ഹാൻഡ്ലറുകളിൽ നിന്ന് വേർതിരിക്കുന്നു.

## അഭ്യാസം: താഴ്ന്നതല സെർവർ സൃഷ്ടിക്കൽ

ഈ അഭ്യാസത്തിൽ, നാം ചെയ്യുന്നത്:

1. ടൂളുകൾ പട്ടികപ്പെടുത്തുന്നതും വിളിക്കുന്നതും കൈകാര്യം ചെയ്യുന്ന താഴ്ന്നതല സെർവർ സൃഷ്ടിക്കുക.
1. വികസിപ്പിക്കാവുന്ന ഒരു ആർക്കിടെക്ചർ നടപ്പാക്കുക.
1. ടൂൾ കോളുകൾ ശരിയായി സാധൂകരിക്കപ്പെടുന്നുവെന്ന് ഉറപ്പാക്കാൻ സാധൂകരണം ചേർക്കുക.

### -1- ഒരു ആർക്കിടെക്ചർ സൃഷ്ടിക്കുക

ആദ്യം ചെയ്യേണ്ടത്, കൂടുതൽ സവിശേഷതകൾ ചേർക്കുമ്പോൾ വികസിപ്പിക്കാൻ സഹായിക്കുന്ന ആർക്കിടെക്ചർ ഒരുക്കുകയാണ്. അത് ഇങ്ങനെയാണ്:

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

ഇപ്പോൾ, tools ഫോൾഡറിൽ പുതിയ ടൂളുകൾ എളുപ്പത്തിൽ ചേർക്കാൻ കഴിയുന്ന ആർക്കിടെക്ചർ സജ്ജമാക്കി. റിസോഴ്‌സുകൾക്കും പ്രോംപ്റ്റുകൾക്കുമായി ഉപഡയറക്ടറികൾ ചേർക്കാനും ഇതേ രീതി പിന്തുടരാം.

### -2- ഒരു ടൂൾ സൃഷ്ടിക്കൽ

അടുത്തതായി ഒരു ടൂൾ സൃഷ്ടിക്കുന്നത് എങ്ങനെയെന്ന് നോക്കാം. ആദ്യം, അത് അതിന്റെ *ടൂൾ* ഉപഡയറക്ടറിയിൽ ഇങ്ങനെ സൃഷ്ടിക്കണം:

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

ഇതിലെ `add` ഡിക്ഷണറിയിൽ പേര്, വിവരണം, ഇൻപുട്ട് സ്കീമ, ഹാൻഡ്ലർ എന്നിവ അടങ്ങിയിരിക്കുന്നു.

കൂടാതെ *schema.py* എന്നതും ഉണ്ട്; നമ്മുടെ ടൂൾ ഉപയോഗിക്കുന്ന ഇൻപുട്ട് സ്കീമ നിർവചിക്കാൻ ഇത് ഉപയോഗിക്കുന്നു:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

നമുക്ക് പൂരിപ്പിക്കേണ്ടതുണ്ട് *__init__.py* tools ഡയറക്ടറി ഒരു മൊഡ്യൂളായി പരിഗണിക്കപ്പെടുന്നുവെന്ന് ഉറപ്പാക്കാൻ. കൂടാതെ, അതിനുള്ളിലെ മൊഡ്യൂളുകൾ ഇങ്ങനെ ലഭ്യമാക്കണം:

```python
from .add import add

tools = {
  add["name"] : add
}
```

കൂടുതൽ ടൂളുകൾ ചേർക്കുമ്പോൾ ഈ ഫയലിലും ചേർത്തുകൊണ്ടിരിക്കാം.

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

ഇവിടെ, പ്രോപ്പർട്ടികൾ അടങ്ങിയ ഒരു ഡിക്ഷണറി സൃഷ്ടിക്കുന്നു:

- name, ടൂളിന്റെ പേര്.
- rawSchema, ഇൻകമിങ് അഭ്യർത്ഥനകൾ ഈ ടൂൾ വിളിക്കാൻ സാധൂകരിക്കാൻ ഉപയോഗിക്കുന്ന Zod സ്കീമ.
- inputSchema, ടൂളുകൾ പട്ടികപ്പെടുത്തുമ്പോൾ ക്ലയന്റുകൾക്ക് അറിയിക്കുന്ന JSON സ്കീമ.
- callback, ടൂൾ വിളിക്കാൻ ഉപയോഗിക്കുന്നത്.

ഈ `schema.ts` ഫയൽ ഇൻപുട്ട് സ്കീമ നിർവചിക്കുന്നു:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

ഈ `index.ts` ഫയൽ സെർവറിനുള്ള ടൂളുകൾ ശേഖരിക്കുന്നു:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

നല്ലത്, ഇനി നമ്മുടെ ടൂളുകൾ പട്ടികപ്പെടുത്തുന്നത് കൈകാര്യം ചെയ്യാം.

### -3- ടൂൾ പട്ടികപ്പെടുത്തൽ കൈകാര്യം ചെയ്യുക

അടുത്തതായി, നമ്മുടെ ടൂളുകൾ പട്ടികപ്പെടുത്തുന്നത് കൈകാര്യം ചെയ്യാൻ ഒരു അഭ്യർത്ഥനാ ഹാൻഡ്ലർ സജ്ജമാക്കണം. സെർവർ ഫയലിൽ ചേർക്കേണ്ടത് ഇതാ:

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

ഇവിടെ, നാം ഈ ഫങ്ഷൻ നടപ്പാക്കുന്നു `handle_list_tools` പിന്നീട് ഇത് സെർവറിലേക്ക് ഇങ്ങനെ നൽകുന്നു `on_list_tools=handle_list_tools`. ഈ ഫങ്ഷനിൽ, ടൂളുകളുടെ ഒരു പട്ടിക തയ്യാറാക്കണം. ഓരോ ടൂളിനും പേര്, വിവരണം, ഇൻപുട്ട് സ്കീമ എന്നിവ വേണമെന്നത് ശ്രദ്ധിക്കുക (`input_schema` Python-ൽ, `inputSchema` വയർ വഴി കൈമാറുമ്പോൾ). `convert_to_json` Pydantic മോഡലിനെ JSON സ്കീമയാക്കി മാറ്റുന്നു; നടപ്പാക്കലിനായി കാണുക [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) ഫയൽ.   

**TypeScript**

ഉപയോഗിക്കുക `setRequestHandler` രീതി സ്ട്രിങ്ങിനൊപ്പം `"tools/list"` പട്ടികപ്പെടുത്തൽ ഹാൻഡ്ലർ ഇൻസ്റ്റാൾ ചെയ്യാൻ:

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

നല്ലത്, ഇപ്പോൾ ടൂളുകൾ പട്ടികപ്പെടുത്തുന്ന ഭാഗം പൂർത്തിയായി. അടുത്തതായി ടൂളുകൾ വിളിക്കുന്നത് എങ്ങനെയെന്ന് നോക്കാം.

### -4- ഒരു ടൂൾ വിളിക്കുന്നത് കൈകാര്യം ചെയ്യുക

ഒരു ടൂൾ വിളിക്കാൻ, മറ്റൊരു അഭ്യർത്ഥനാ ഹാൻഡ്ലർ സജ്ജമാക്കണം. ഏത് സവിശേഷതയാണ് വിളിക്കേണ്ടതെന്നും എന്തൊക്കെ ആർഗ്യുമെന്റുകളോടെയെന്നും വ്യക്തമാക്കുന്ന അഭ്യർത്ഥന കൈകാര്യം ചെയ്യുന്നതിലാണ് ഇത് ശ്രദ്ധ കേന്ദ്രീകരിക്കുന്നത്.

**Python**

ഇതുപോലൊരു ഫങ്ഷൻ നടപ്പാക്കി `handle_call_tool` സെർവറിലേക്ക് ഇങ്ങനെ നൽകാം `on_call_tool=handle_call_tool`. ആ ഫങ്ഷനിൽ, ടൂളിന്റെ പേരും അതിന്റെ ആർഗ്യുമെന്റും വേർതിരിച്ചെടുക്കുകയും ബന്ധപ്പെട്ട ടൂളിന് ആർഗ്യുമെന്റുകൾ സാധുവാണെന്ന് ഉറപ്പാക്കുകയും വേണം. ആർഗ്യുമെന്റുകൾ ഈ ഫങ്ഷനിലോ യഥാർഥ ടൂളിൽ പിന്നീടോ സാധൂകരിക്കാം.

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

ഇവിടെ സംഭവിക്കുന്നത് ഇതാണ്:

- ടൂളിന്റെ പേരും അതിന്റെ ആർഗ്യുമെന്റുകളും അഭ്യർത്ഥനാ പാരാമീറ്ററുകളിൽ നിന്നാണ് ലഭിക്കുന്നത്, `params.name` കൂടാതെ `params.arguments`.

- ടൂൾ വിളിക്കുന്നത് `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`ഉപയോഗിച്ചാണ്. ആർഗ്യുമെന്റുകളുടെ സാധൂകരണം നടക്കുന്നത് `handler` ഒരു ഫങ്ഷനിലേക്കുള്ള സൂചന നൽകുന്ന പ്രോപ്പർട്ടിയിലാണ്; സാധൂകരണം പരാജയപ്പെട്ടാൽ ഒരു എക്സെപ്ഷൻ ഉയരും. 

അങ്ങനെ, താഴ്ന്നതല സെർവർ ഉപയോഗിച്ച് ടൂളുകൾ പട്ടികപ്പെടുത്തുന്നതും വിളിക്കുന്നതും സംബന്ധിച്ച പൂർണമായ ധാരണ ഇപ്പോൾ നമുക്കുണ്ട്.

ഇവിടെ കാണുക [പൂർണ ഉദാഹരണം](./code/README.md) ഇവിടെ

## അസൈൻമെന്റ്

tools ഡയറക്ടറിയിലും അതിന്റെ ഇൻഡക്സിലും ഒരു ടൂൾ ചേർക്കുക. റിസോഴ്‌സുകൾക്കോ പ്രോംപ്റ്റുകൾക്കോ,
അതിനനുസരിച്ചുള്ള ഹാൻഡ്ലറുകളും രജിസ്ട്രേഷനുകളും ചേർക്കുക.

ഉപയോഗിക്കുക [പൂർണ ഉദാഹരണങ്ങൾ](./code/README.md) തുടക്കമിടാൻ.

## സംഗ്രഹം

ഈ അധ്യായത്തിൽ, താഴ്ന്നതല സെർവർ സമീപനം എങ്ങനെ പ്രവർത്തിക്കുന്നുവെന്നും തുടർന്നു വികസിപ്പിക്കാവുന്ന വൃത്തിയായ ആർക്കിടെക്ചർ സൃഷ്ടിക്കാൻ അത് എങ്ങനെ സഹായിക്കുമെന്നും കണ്ടു. സാധൂകരണത്തെക്കുറിച്ചും ചർച്ച ചെയ്തു; ഇൻപുട്ട് സാധൂകരണത്തിനുള്ള സ്കീമകൾ സൃഷ്ടിക്കാൻ സാധൂകരണ ലൈബ്രറികൾ എങ്ങനെ ഉപയോഗിക്കാമെന്നും കാണിച്ചു.

## നിങ്ങളുടെ ധാരണ പരിശോധിക്കുക

താഴ്ന്നതല ഹാൻഡ്ലറിൽ ആർഗ്യുമെന്റുകൾ സാധൂകരിക്കുന്നത് എന്തിന്? വിളിക്കുന്നയാൾ അസാധുവായ ഇൻപുട്ട് അയച്ചേക്കാം;
പരസ്യപ്പെടുത്തിയ സ്കീമയുമായി അത് പൊരുത്തപ്പെടുമെന്ന് കരുതുന്നതിനുപകരം ഹാൻഡ്ലർ അത് നിരസിക്കണം.

## അടുത്തത്

മടങ്ങുക [പഠനപാതയിലേക്ക്](../README.md#your-learning-path) അല്ലെങ്കിൽ പര്യവേക്ഷണം ചെയ്യുക
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->