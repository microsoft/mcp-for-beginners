# Προηγμένη χρήση διακομιστή

Αυτό το μάθημα αφορά την [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Επίπεδο:** Για προχωρημένους· προαιρετικό. **Εκτίμηση χρόνου:** 60–120 λεπτά, χωρίς να περιλαμβάνεται η
ρύθμιση. **Προαπαιτούμενο:** Δημιουργήστε και δοκιμάστε έναν διακομιστή στη
[βασική μαθησιακή διαδρομή](../README.md#your-learning-path).

**Προαιρετική διαδρομή:** Από [τη μαθησιακή διαδρομή](../README.md#your-learning-path);
και, στη συνέχεια, επιστρέψτε σε αυτήν ή εξερευνήστε την
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Τι θα μάθετε

Να συγκρίνετε την εγγραφή υψηλού επιπέδου με τους χειριστές χαμηλού επιπέδου και να επικυρώνετε τα
ορίσματα εργαλείων με χρήση Pydantic ή Zod.

Τα παρακάτω τμήματα κώδικα παρουσιάζουν μεμονωμένα μέρη της υλοποίησης.
Για πλήρεις οδηγίες ρύθμισης και εκτελέσιμα παραδείγματα, επιλέξτε τον οδηγό
[Python ή TypeScript](./code/README.md).

Υπάρχουν δύο διαφορετικοί τύποι διακομιστών που παρέχονται από το MCP SDK: ο κανονικός διακομιστής και ο διακομιστής χαμηλού επιπέδου. Συνήθως, χρησιμοποιείτε τον κανονικό διακομιστή για να προσθέσετε δυνατότητες. Σε ορισμένες περιπτώσεις, όμως, θέλετε να βασιστείτε στον διακομιστή χαμηλού επιπέδου, για παράδειγμα όταν χρειάζεστε:

- Καλύτερη αρχιτεκτονική. Μπορείτε να δημιουργήσετε μια καθαρή αρχιτεκτονική τόσο με τον κανονικό διακομιστή όσο και με έναν διακομιστή χαμηλού επιπέδου, αλλά μπορεί να υποστηριχθεί ότι αυτό είναι λίγο ευκολότερο με έναν διακομιστή χαμηλού επιπέδου.
- Έλεγχο πρωτοκόλλου. Ένας διακομιστής χαμηλού επιπέδου εκθέτει τυποποιημένους χειριστές αιτημάτων
  απευθείας. Για κλήσεις μοντέλων που ανήκουν στον πελάτη, χρησιμοποιήστε τους
  [πελάτες LLM απευθείας από τον πάροχο](../03-llm-client/README.md), όχι τους παρωχημένους
  Δειγματοληψία. Για μη ευαίσθητα δεδομένα εισόδου χρήστη, χρησιμοποιήστε το
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Κανονικός διακομιστής έναντι διακομιστή χαμηλού επιπέδου

Έτσι φαίνεται η δημιουργία ενός MCP Server με τον κανονικό διακομιστή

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

Το ζητούμενο είναι ότι προσθέτετε ρητά κάθε εργαλείο, πόρο ή προτροπή που θέλετε να διαθέτει ο διακομιστής. Δεν υπάρχει τίποτα κακό σε αυτό.  

### Προσέγγιση διακομιστή χαμηλού επιπέδου

Με την προσέγγιση χαμηλού επιπέδου, χειρίζεστε απευθείας τις μεθόδους του πρωτοκόλλου. Για τα
εργαλεία σε αυτό το παράδειγμα, ορίστε δύο χειριστές:

- Καταχώριση όλων των εργαλείων. Μία συνάρτηση θα είναι υπεύθυνη για κάθε προσπάθεια καταχώρισης εργαλείων.
- Χειρισμός κλήσεων για όλα τα εργαλεία. Και εδώ, υπάρχει μόνο μία συνάρτηση που χειρίζεται τις κλήσεις εργαλείων

Ακούγεται σαν να απαιτεί δυνητικά λιγότερη δουλειά, σωστά; Αντί να καταχωρίσω ένα εργαλείο, χρειάζεται απλώς να βεβαιωθώ ότι το εργαλείο εμφανίζεται όταν καταχωρίζω όλα τα εργαλεία και ότι καλείται όταν έρχεται ένα αίτημα κλήσης του. 

Ας δούμε πώς είναι τώρα ο κώδικας:

**Python:** Στο SDK 2.x (`mcp>=2.3.0,<3`), περάστε ασύγχρονους χειριστές στον
`Server` κατασκευαστή. Καθένας λαμβάνει ένα πλαίσιο περιβάλλοντος αιτήματος και τυποποιημένες παραμέτρους
και επιστρέφει ένα πλήρες αντικείμενο αποτελέσματος. Η άσκηση παρουσιάζει
[τον χειριστή καταχώρισης](#-3--handle-tool-listing).

Ο [χειριστής καταχώρισης TypeScript](#-3--handle-tool-listing) εμφανίζεται στην ίδια
άσκηση.

Αυτοί οι χειριστές επιστρέφουν ορισμούς εργαλείων. Κάθε εργαλείο έχει όνομα και σχήμα
εισόδου· η άσκηση Python περιλαμβάνει επίσης μια περιγραφή. Οι ορισμοί μπορούν
να βρίσκονται σε ξεχωριστό φάκελο, για παράδειγμα:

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

Εξαιρετικά, μπορούμε να διαμορφώσουμε την αρχιτεκτονική μας έτσι ώστε να είναι αρκετά καθαρή.

Τι γίνεται με την κλήση εργαλείων; Ακολουθεί την ίδια ιδέα, δηλαδή έναν χειριστή για την κλήση οποιουδήποτε εργαλείου; Ναι, ακριβώς· δείτε τον σχετικό κώδικα:

**Python:** Δείτε [τον χειριστή κλήσης](#-4--handle-calling-a-tool) στην άσκηση.
Επιλέγει το εργαλείο με το συγκεκριμένο όνομα, επικυρώνει τα ορίσματά του και επιστρέφει ένα αποτέλεσμα εργαλείου.

Το [παράδειγμα TypeScript](#-3--handle-tool-listing) περιλαμβάνει και τους δύο χειριστές:
εντοπίζει το εργαλείο με το συγκεκριμένο όνομα, επικυρώνει τα ορίσματα και καλεί τη συνάρτησή του.

## Βελτίωση της προσέγγισης με επικύρωση

Οι χειριστές εργαλείων πρέπει επίσης να επικυρώνουν τα ορίσματα που λαμβάνουν. Σε αυτό το παράδειγμα, η Python χρησιμοποιεί
Pydantic και η TypeScript χρησιμοποιεί Zod. Η ιδέα είναι να:

- Μεταφέρετε τη λογική δημιουργίας μιας δυνατότητας (—εργαλείου, πόρου ή προτροπής—) στον αντίστοιχο αποκλειστικό φάκελό της.
- Προσθέσετε έναν τρόπο επικύρωσης ενός εισερχόμενου αιτήματος, για παράδειγμα για κλήση εργαλείου.

### Δημιουργία δυνατότητας

Οι δυνατότητες έχουν διαφορετικά υποχρεωτικά πεδία. Η [άσκηση εργαλείου](#-2--creating-a-tool)
ορίζει ένα `add` εργαλείο και το σχήμα εισόδου του. Ο χειριστής Python επικυρώνει τα
ορίσματά του με το Pydantic· ένα σφάλμα επικύρωσης αναφέρεται στον πελάτη από τον
χειριστή κλήσης.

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

Ο [χειριστής κλήσης TypeScript](#-3--handle-tool-listing) αναλύει τα εισερχόμενα
ορίσματα με το σχήμα Zod του εργαλείου πριν καλέσει τη συνάρτησή του. Έτσι
διαχωρίζονται η επικύρωση και η λογική του εργαλείου από τους χειριστές αιτημάτων του διακομιστή.

## Άσκηση: Δημιουργία διακομιστή χαμηλού επιπέδου

Σε αυτή την άσκηση, θα κάνουμε τα εξής:

1. Θα δημιουργήσουμε έναν διακομιστή χαμηλού επιπέδου που χειρίζεται την καταχώριση και την κλήση εργαλείων.
1. Θα υλοποιήσουμε μια αρχιτεκτονική πάνω στην οποία μπορείτε να βασιστείτε.
1. Θα προσθέσουμε επικύρωση, ώστε να διασφαλίσουμε ότι οι κλήσεις των εργαλείων σας επικυρώνονται σωστά.

### -1- Δημιουργία αρχιτεκτονικής

Το πρώτο πράγμα που πρέπει να φροντίσουμε είναι μια αρχιτεκτονική που θα μας επιτρέπει να κλιμακωνόμαστε καθώς προσθέτουμε περισσότερες δυνατότητες. Δείτε πώς είναι:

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

Τώρα έχουμε διαμορφώσει μια αρχιτεκτονική που μας επιτρέπει να προσθέτουμε εύκολα νέα εργαλεία σε έναν φάκελο tools. Μπορείτε να ακολουθήσετε αυτή την προσέγγιση και να προσθέσετε υποκαταλόγους για πόρους και προτροπές.

### -2- Δημιουργία εργαλείου

Ας δούμε τώρα πώς δημιουργείται ένα εργαλείο. Αρχικά, πρέπει να δημιουργηθεί στον δικό του *φάκελο εργαλείου* ως εξής:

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

Το `add` λεξικό περιέχει το όνομα, την περιγραφή, το σχήμα εισόδου και τον χειριστή.

Υπάρχει επίσης το *schema.py* που χρησιμοποιείται για τον ορισμό του σχήματος εισόδου του εργαλείου μας:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Πρέπει επίσης να συμπληρώσουμε το *__init__.py* ώστε ο κατάλογος tools να αντιμετωπίζεται ως λειτουργική μονάδα. Επιπλέον, πρέπει να εκθέσουμε τις λειτουργικές μονάδες που περιέχει, ως εξής:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Μπορούμε να συνεχίσουμε να προσθέτουμε περιεχόμενο σε αυτό το αρχείο καθώς προσθέτουμε εργαλεία.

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

Εδώ δημιουργούμε ένα λεξικό που αποτελείται από τις εξής ιδιότητες:

- name, το όνομα του εργαλείου.
- rawSchema, το σχήμα Zod που θα χρησιμοποιηθεί για την επικύρωση εισερχόμενων αιτημάτων κλήσης του εργαλείου.
- inputSchema, το σχήμα JSON που εμφανίζεται στους πελάτες όταν καταχωρίζουν εργαλεία.
- callback, η ιδιότητα που χρησιμοποιείται για την κλήση του εργαλείου.

Το `schema.ts` αρχείο ορίζει το σχήμα εισόδου:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Το `index.ts` αρχείο συγκεντρώνει τα εργαλεία του διακομιστή:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Ωραία, ας προχωρήσουμε τώρα στον χειρισμό της καταχώρισης των εργαλείων μας.

### -3- Χειρισμός καταχώρισης εργαλείων

Στη συνέχεια, για να χειριστούμε την καταχώριση των εργαλείων μας, πρέπει να ρυθμίσουμε έναν χειριστή αιτημάτων. Δείτε τι πρέπει να προσθέσουμε στο αρχείο του διακομιστή μας:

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

Εδώ υλοποιούμε τη συνάρτηση `handle_list_tools` και στη συνέχεια τη μεταβιβάζουμε στον διακομιστή ως `on_list_tools=handle_list_tools`. Σε αυτή τη συνάρτηση, πρέπει να δημιουργήσουμε μια λίστα εργαλείων. Παρατηρήστε ότι κάθε εργαλείο πρέπει να έχει όνομα, περιγραφή και σχήμα εισόδου (`input_schema` στην Python, `inputSchema` κατά τη μεταφορά). `convert_to_json` μετατρέπει το μοντέλο Pydantic σε σχήμα JSON· δείτε το [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) για την υλοποίησή του.   

**TypeScript**

Χρησιμοποιήστε το `setRequestHandler` με τη συμβολοσειρά μεθόδου `"tools/list"` για να εγκαταστήσετε τον χειριστή καταχώρισης:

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

Ωραία, ολοκληρώσαμε το μέρος της καταχώρισης εργαλείων. Ας δούμε τώρα πώς μπορούμε να καλούμε εργαλεία.

### -4- Χειρισμός κλήσης εργαλείου

Για να καλέσουμε ένα εργαλείο, πρέπει να ρυθμίσουμε έναν ακόμη χειριστή αιτημάτων, αυτή τη φορά για να διαχειρίζεται ένα αίτημα που καθορίζει ποια δυνατότητα θα κληθεί και με ποια ορίσματα.

**Python**

Ας υλοποιήσουμε μια συνάρτηση όπως η `handle_call_tool` και ας τη μεταβιβάσουμε στον διακομιστή ως `on_call_tool=handle_call_tool`. Μέσα σε αυτή τη συνάρτηση, πρέπει να εξαγάγουμε το όνομα του εργαλείου και τα ορίσματά του και να διασφαλίσουμε ότι τα ορίσματα είναι έγκυρα για το συγκεκριμένο εργαλείο. Μπορούμε να επικυρώσουμε τα ορίσματα είτε σε αυτή τη συνάρτηση είτε παρακάτω, μέσα στο ίδιο το εργαλείο.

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

Δείτε τι συμβαίνει:

- Το όνομα του εργαλείου και τα ορίσματά του προέρχονται από τις παραμέτρους του αιτήματος, `params.name` και `params.arguments`.

- Το εργαλείο καλείται με `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Η επικύρωση των ορισμάτων γίνεται στην `handler` ιδιότητα που παραπέμπει σε μια συνάρτηση· αν αποτύχει, θα προκληθεί εξαίρεση. 

Έτσι, τώρα κατανοούμε πλήρως την καταχώριση και την κλήση εργαλείων με χρήση διακομιστή χαμηλού επιπέδου.

Δείτε το [πλήρες παράδειγμα](./code/README.md) εδώ

## Εργασία

Προσθέστε ένα εργαλείο στον κατάλογο tools και στο ευρετήριό του. Για πόρους ή προτροπές,
προσθέστε επίσης τους αντίστοιχους χειριστές και τις εγγραφές.

Χρησιμοποιήστε τα [πλήρη παραδείγματα](./code/README.md) ως σημείο εκκίνησης.

## Σύνοψη

Σε αυτό το κεφάλαιο είδαμε πώς λειτουργεί η προσέγγιση διακομιστή χαμηλού επιπέδου και πώς μπορεί να μας βοηθήσει να δημιουργήσουμε μια καλή αρχιτεκτονική, πάνω στην οποία μπορούμε να συνεχίσουμε να χτίζουμε. Συζητήσαμε επίσης την επικύρωση και είδατε πώς να χρησιμοποιείτε βιβλιοθήκες επικύρωσης για τη δημιουργία σχημάτων επικύρωσης εισόδου.

## Έλεγχος κατανόησης

Γιατί να επικυρώνετε τα ορίσματα σε έναν χειριστή χαμηλού επιπέδου; Ένας καλών μπορεί να στείλει μη έγκυρα δεδομένα εισόδου·
ο χειριστής πρέπει να τα απορρίψει, αντί να υποθέσει ότι συμφωνούν με το διαφημιζόμενο σχήμα.

## Επόμενα βήματα

Επιστρέψτε στη [μαθησιακή διαδρομή](../README.md#your-learning-path) ή εξερευνήστε το
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->