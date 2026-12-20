# Διακομιστής MCP με μεταφορά stdio

Αυτό το μάθημα βασίζεται στην [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Επίπεδο:** Αρχάριοι. **Εκτιμώμενος χρόνος:** 45–90 λεπτά, χωρίς τον χρόνο εγκατάστασης.
**Προαπαιτούμενο:** [Ο πρώτος σας διακομιστής](../01-first-server/README.md).

**Διαδρομή:** [Προηγούμενο: VS Code](../04-vscode/README.md) |
[Επόμενο: Streamable HTTP](../06-http-streaming/README.md).

Χρησιμοποιήστε **stdio** όταν ένας client εκκινεί μια τοπική διεργασία διακομιστή. Χρησιμοποιήστε
**Streamable HTTP** για έναν διακομιστή που φιλοξενείται ξεχωριστά, με έλεγχο ταυτότητας
και ελέγχους ασφάλειας HTTP. Καμία από τις δύο μεταφορές δεν είναι εκ φύσεως ασφαλέστερη
ή ταχύτερη· επιλέξτε με βάση τα όρια της ανάπτυξής σας.

Η μεταφορά stdio μεταφέρει μηνύματα MCP μέσω της τυπικής εισόδου και εξόδου
της θυγατρικής διεργασίας. Η παρωχημένη μεταφορά HTTP+SSE έχει καταργηθεί· αυτό δεν
σημαίνει ότι καταργούνται οι αποκρίσεις SSE στο πλαίσιο του τρέχοντος Streamable HTTP.

## Επισκόπηση

Αυτό το μάθημα καλύπτει τον τρόπο δημιουργίας και χρήσης διακομιστών MCP με τη μεταφορά stdio.

## Στόχοι μάθησης

Στο τέλος αυτού του μαθήματος, θα μπορείτε να:

- Δημιουργείτε διακομιστή MCP με τη μεταφορά stdio.
- Αποσφαλματώνετε διακομιστή MCP με το Inspector.
- Χρησιμοποιείτε διακομιστή MCP μέσω του Visual Studio Code.
- Επιλέγετε stdio για μια τοπική διεργασία που διαχειρίζεται ο client και HTTP για έναν φιλοξενούμενο διακομιστή.


## Μεταφορά stdio - Πώς λειτουργεί

Η μεταφορά stdio είναι μία από τις δύο τυπικές μεταφορές στην προδιαγραφή MCP
`2026-07-28`. Δείτε πώς λειτουργεί:

- **Απλή επικοινωνία**: Ο διακομιστής διαβάζει μηνύματα JSON-RPC από την τυπική είσοδο (`stdin`) και στέλνει μηνύματα στην τυπική έξοδο (`stdout`).
- **Βασισμένη σε διεργασία**: Ο client εκκινεί τον διακομιστή MCP ως υποδιεργασία.
- **Μορφή μηνυμάτων**: Τα μηνύματα είναι μεμονωμένα αιτήματα, ειδοποιήσεις ή αποκρίσεις JSON-RPC, οριοθετημένα με αλλαγές γραμμής.
- **Καταγραφή**: Ο διακομιστής ΜΠΟΡΕΙ να γράφει συμβολοσειρές UTF-8 στην τυπική έξοδο σφαλμάτων (`stderr`) για σκοπούς καταγραφής.

### Βασικές απαιτήσεις:
- Τα μηνύματα ΠΡΕΠΕΙ να οριοθετούνται με αλλαγές γραμμής και ΔΕΝ ΠΡΕΠΕΙ να περιέχουν ενσωματωμένες αλλαγές γραμμής
- Ο διακομιστής ΔΕΝ ΠΡΕΠΕΙ να γράφει στην `stdout` οτιδήποτε δεν είναι έγκυρο μήνυμα MCP
- Ο client ΔΕΝ ΠΡΕΠΕΙ να γράφει στην `stdin` του διακομιστή οτιδήποτε δεν είναι έγκυρο μήνυμα MCP

### TypeScript

Το [παράδειγμα TypeScript](#typescript-stdio-server-example) χρησιμοποιεί το σύγχρονο
σημείο εισόδου εξυπηρέτησης αντί για σύνδεση χειραψίας παλαιού τύπου.

### Python

Το [εργαστήριο Python](#step-1-create-a-basic-stdio-server) δημιουργεί ένα `MCPServer`
(με όνομα `FastMCP` στο SDK 1.x), καταχωρίζει εργαλεία με διακοσμητές και ξεκινά τη
μεταφορά stdio με `server.run(transport="stdio")`.

### .NET

Αυτό το απόσπασμα ρυθμίζει τη μεταφορά· το πλήρες παράδειγμα παρακάτω ορίζει επίσης την
κλάση `Tools` .

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

// The console logger writes to stdout by default; stdout carries the JSON-RPC
// messages, so send all log output to stderr instead
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

var app = builder.Build();
await app.RunAsync();
```

Σε αντίθεση με τους διακομιστές που χρησιμοποιούν την παρωχημένη μεταφορά HTTP+SSE, οι διακομιστές stdio:

- Δεν χρειάζονται ρύθμιση διακομιστή ιστού ή τελικά σημεία HTTP
- Εκκινούνται από τον client ως υποδιεργασίες
- Επικοινωνούν μέσω ροών stdin/και stdout
- Είναι απλούστεροι στην υλοποίηση και την αποσφαλμάτωση

## Άσκηση: Δημιουργία διακομιστή stdio

Για να δημιουργήσουμε τον διακομιστή μας, πρέπει να έχουμε υπόψη δύο πράγματα:

- Ο client εκκινεί τον διακομιστή ως υποδιεργασία και επικοινωνεί μαζί του μέσω stdin/και stdout, επομένως δεν χρειάζεται διακομιστής ιστού ή τελικά σημεία HTTP.
- Το stdout προορίζεται αποκλειστικά για μηνύματα JSON-RPC, επομένως όλη η καταγραφή πρέπει να γίνεται στο stderr.

## Εργαστήριο: Δημιουργία απλού διακομιστή MCP stdio

Σε αυτό το εργαστήριο, δημιουργήστε έναν τοπικό διακομιστή stdio με εργαλεία που μπορεί να καλεί ένας client MCP.

### Προαπαιτούμενα

- Python 3.10 ή νεότερη έκδοση
- SDK MCP για Python: `pip install "mcp[cli]>=2.3.0,<3"`
- Βασική κατανόηση του ασύγχρονου προγραμματισμού

## Βασικές διαφορές από την παρωχημένη προσέγγιση SSE

Εδώ, η παρωχημένη προσέγγιση σημαίνει την παλαιού τύπου μεταφορά HTTP+SSE, όχι τη
μορφή απόκρισης SSE που χρησιμοποιεί το Streamable HTTP.

**Μεταφορά Stdio (Τρέχον πρότυπο):**

- Απλό μοντέλο υποδιεργασίας - ο client εκκινεί τον διακομιστή ως θυγατρική διεργασία
- Επικοινωνία μέσω stdin/και stdout με μηνύματα JSON-RPC
- Δεν απαιτείται ρύθμιση διακομιστή HTTP
- Δεν απαιτείται ακροατής δικτύου για την τοπική διεργασία διακομιστή
- Ευκολότερη αποσφαλμάτωση και ανάπτυξη

**Μεταφορά HTTP+SSE** (καταργήθηκε από την έκδοση
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Απαιτούσε διακομιστή HTTP με τελικά σημεία SSE
- Πιο σύνθετη ρύθμιση με υποδομή διακομιστή ιστού
- Πρόσθετες παράμετροι ασφάλειας για τα τελικά σημεία HTTP
- Έχει πλέον αντικατασταθεί από το Streamable HTTP για διαδικτυακά σενάρια

### Δημιουργία διακομιστή με μεταφορά stdio

Για να δημιουργήσουμε τον διακομιστή stdio, πρέπει να:

1. **Εισαγάγουμε τις απαιτούμενες βιβλιοθήκες** - Χρειαζόμαστε τα στοιχεία διακομιστή MCP και τη μεταφορά stdio
2. **Δημιουργήσουμε μια παρουσία διακομιστή** - Ορίστε τον διακομιστή με τις δυνατότητές του
3. **Ορίσουμε εργαλεία** - Προσθέστε τη λειτουργικότητα που θέλουμε να διαθέσουμε
4. **Ρυθμίσουμε τη μεταφορά** - Διαμορφώστε την επικοινωνία stdio
5. **Εκτελέσουμε τον διακομιστή** - Εκκινήστε τον διακομιστή και διαχειριστείτε τα μηνύματα

Ας το υλοποιήσουμε βήμα προς βήμα:

### Βήμα 1: Δημιουργία βασικού διακομιστή stdio

```python
import logging

from mcp.server import MCPServer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the server
server = MCPServer("example-stdio-server")

@server.tool()
def get_greeting(name: str) -> str:
    """Generate a personalized greeting"""
    return f"Hello, {name}! Welcome to MCP stdio server."

if __name__ == "__main__":
    # Run the server over the stdio transport
    server.run(transport="stdio")
```

### Βήμα 2: Προσθήκη περισσότερων εργαλείων

Προσθέστε αυτές τις συναρτήσεις στο `server.py` πριν από το μπλοκ `if __name__ == "__main__"`
. Διαφορετικά, ο διακομιστής ξεκινά πριν καταχωριστούν.

```python
@server.tool()
def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers"""
    return a + b

@server.tool()
def calculate_product(a: int, b: int) -> int:
    """Calculate the product of two numbers"""
    return a * b

@server.tool()
def get_server_info() -> dict:
    """Get information about this MCP server"""
    return {
        "server_name": "example-stdio-server",
        "version": "1.0.0",
        "transport": "stdio",
        "capabilities": ["tools"]
    }
```

### Βήμα 3: Εκτέλεση του διακομιστή

Αποθηκεύστε τον κώδικα ως `server.py` και εκτελέστε τον από τη γραμμή εντολών:

```bash
python server.py
```

Ο διακομιστής θα ξεκινήσει και θα περιμένει είσοδο από το stdin. Επικοινωνεί με μηνύματα JSON-RPC μέσω της μεταφοράς stdio.

### Βήμα 4: Δοκιμή με το Inspector

Μπορείτε να δοκιμάσετε τον διακομιστή σας με το MCP Inspector:

1. Εκκινήστε το Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Επιλέξτε την **σύγχρονη** εποχή πρωτοκόλλου και συνδεθείτε στον διακομιστή σας
3. Δοκιμάστε τα εργαλεία που δημιουργήσατε

## Αποσφαλμάτωση του διακομιστή stdio

### Χρήση του MCP Inspector

Το MCP Inspector είναι ένα πολύτιμο εργαλείο για την αποσφαλμάτωση και τη δοκιμή διακομιστών MCP. Δείτε πώς να το χρησιμοποιήσετε με τον διακομιστή stdio:

1. **Εκτελέστε το Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Επιλέξτε τη λειτουργία σύγχρονου πρωτοκόλλου και συνδεθείτε**, και, στη συνέχεια, δοκιμάστε τον διακομιστή σας:
   - Δείτε τις δυνατότητες του διακομιστή
   - Δοκιμάστε εργαλεία με διαφορετικές παραμέτρους
   - Παρακολουθήστε τα μηνύματα JSON-RPC
   - Αποσφαλματώστε προβλήματα σύνδεσης

Αν το μητρώο npm δεν παρέχει το Inspector 2.18.0, δείτε την
[εναλλακτική λύση δημιουργίας από πηγαίο κώδικα μέσω CLI](../13-mcp-inspector/README.md#installation).

### Χρήση του VS Code

Το Inspector εκκινεί τη δική του διεργασία διακομιστή. Μια ξεχωριστή εκκίνηση αποσφαλμάτωσης του VS Code
ξεκινά διαφορετική διεργασία, επομένως τα σημεία διακοπής της δεν θα παρακολουθούν τον
διακομιστή του Inspector. Χρησιμοποιήστε αρχεία καταγραφής stderr ή συνδέστε ένα πρόγραμμα αποσφαλμάτωσης στη διεργασία που εκκινεί ο
client.

### Συνήθεις συμβουλές αποσφαλμάτωσης

- Χρησιμοποιήστε `stderr` για καταγραφή — μην γράφετε ποτέ στο `stdout` καθώς προορίζεται αποκλειστικά για μηνύματα MCP
- Βεβαιωθείτε ότι όλα τα μηνύματα JSON-RPC οριοθετούνται με αλλαγές γραμμής
- Δοκιμάστε πρώτα απλά εργαλεία, πριν προσθέσετε σύνθετη λειτουργικότητα
- Χρησιμοποιήστε το Inspector για να επαληθεύσετε τις μορφές των μηνυμάτων

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Συνδέστε τον διακομιστή stdio στο Claude Desktop

Αφού δημιουργήσετε τον διακομιστή MCP stdio, μπορείτε να τον συνδέσετε στο Claude Desktop
ως ξεχωριστό host, εφόσον ο client MCP του υποστηρίζει την έκδοση πρωτοκόλλου του διακομιστή.
Για το VS Code με Copilot, ακολουθήστε το
[μάθημα για το VS Code](../04-vscode/README.md) αντί γι' αυτό.

### Ρύθμιση παραμέτρων

1. **Προσθέστε μια καταχώριση διακομιστή MCP** στο `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) ή `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Δημιουργήστε το αρχείο αν δεν υπάρχει και διατηρήστε τις υπάρχουσες καταχωρίσεις.
   Αντικαταστήστε τη διαδρομή του παραδείγματος με την απόλυτη διαδρομή προς τον διακομιστή σας:

   ```json
   {
     "mcpServers": {
       "example-stdio-server": {
         "command": "python",
         "args": ["path/to/your/server.py"]
       }
     }
   }
   ```

   Ορίστε το `command` στην εκτελέσιμη Python του περιβάλλοντος στο οποίο
   εγκαταστήσατε τις εξαρτήσεις του διακομιστή. Σε διαδρομές Windows, κάντε διαφυγή των ανάστροφων καθέτων
   όπως `\\` στο JSON.

2. **Επανεκκινήστε το Claude**: Κλείστε και ανοίξτε ξανά το Claude για να φορτωθεί η νέα ρύθμιση διακομιστή.

3. **Δοκιμάστε τη σύνδεση**: Ξεκινήστε μια συνομιλία με το Claude και δοκιμάστε να χρησιμοποιήσετε τα εργαλεία του διακομιστή σας:
   - «Μπορείς να με χαιρετήσεις χρησιμοποιώντας το εργαλείο χαιρετισμού;»
   - «Υπολόγισε το άθροισμα του 15 και του 27»
   - «Ποιες είναι οι πληροφορίες του διακομιστή;»

### Παράδειγμα διακομιστή TypeScript stdio

Το ενσωματωμένο [παράδειγμα TypeScript](solution/typescript/README.md) υλοποιεί αυτά τα τέσσερα εργαλεία. Το πλήρες σημείο εισόδου του είναι:

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### Παράδειγμα διακομιστή .NET stdio

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);

builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

var app = builder.Build();
await app.RunAsync();

[McpServerToolType]
public class Tools
{
    [McpServerTool, Description("Get a personalized greeting")]
    public string GetGreeting(string name)
    {
        return $"Hello, {name}! Welcome to MCP stdio server.";
    }

    [McpServerTool, Description("Calculate the sum of two numbers")]
    public int CalculateSum(int a, int b)
    {
        return a + b;
    }
}
```

## Σύνοψη

Σε αυτό το ενημερωμένο μάθημα, μάθατε πώς να:

- Δημιουργείτε τοπικούς διακομιστές MCP χρησιμοποιώντας την τρέχουσα **μεταφορά stdio**
- Διακρίνετε την παρωχημένη μεταφορά HTTP+SSE από τις μεταφορές stdio και Streamable HTTP
- Δημιουργείτε εργαλεία που μπορούν να καλούν οι clients MCP
- Αποσφαλματώνετε τον διακομιστή σας με το MCP Inspector
- Ενσωματώνετε τον διακομιστή stdio με το VS Code και το Claude

Το Stdio αποφεύγει το άνοιγμα ακροατή HTTP για μια τοπική θυγατρική διεργασία. Δεν
αντικαθιστά την εξουσιοδότηση, τον ασφαλή σχεδιασμό εργαλείων ή τη σύγχρονη μεταφορά HTTP για
απομακρυσμένες εγκαταστάσεις.


## Άσκηση: Δοκιμή του διακομιστή stdio

Τώρα που δημιουργήσατε τον διακομιστή stdio, ας τον δοκιμάσουμε για να βεβαιωθούμε ότι λειτουργεί σωστά.

### Προαπαιτούμενα

1. Να είναι διαθέσιμα τα Node.js και npm για το Inspector 2.18.0.
2. Αποθηκεύστε τον κώδικα του διακομιστή σας ως `server.py`.

### Δοκιμή με το Inspector

1. **Εκκινήστε το Inspector με τον διακομιστή σας**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Ανοίξτε τη διεπαφή ιστού**, επιλέξτε λειτουργία σύγχρονου πρωτοκόλλου και συνδεθείτε.

3. **Δοκιμάστε τα εργαλεία**: 
   - Δοκιμάστε το εργαλείο `get_greeting` με διαφορετικά ονόματα
   - Δοκιμάστε το εργαλείο `calculate_sum` με διάφορους αριθμούς
   - Καλέστε το εργαλείο `get_server_info` για να δείτε τα μεταδεδομένα του διακομιστή

4. **Παρακολουθήστε την επικοινωνία**: Το Inspector εμφανίζει τα μηνύματα JSON-RPC που ανταλλάσσονται μεταξύ client και διακομιστή.

### Τι θα πρέπει να δείτε

Όταν ο διακομιστής σας ξεκινήσει σωστά, θα πρέπει να δείτε:
- Τις δυνατότητες του διακομιστή καταχωρισμένες στο Inspector
- Τα διαθέσιμα εργαλεία για δοκιμή
- Επιτυχείς ανταλλαγές μηνυμάτων JSON-RPC
- Τις αποκρίσεις των εργαλείων να εμφανίζονται στη διεπαφή

### Συνήθη προβλήματα και λύσεις

**Ο διακομιστής δεν ξεκινά:**
- Ελέγξτε ότι έχουν εγκατασταθεί όλες οι εξαρτήσεις: `pip install "mcp[cli]>=2.3.0,<3"`
- Επαληθεύστε τη σύνταξη Python και την εσοχή
- Αναζητήστε μηνύματα σφάλματος στην κονσόλα

**Δεν εμφανίζονται εργαλεία:**
- Βεβαιωθείτε ότι υπάρχουν οι διακοσμητές `@server.tool()` του εργαλείου
- Ελέγξτε ότι οι συναρτήσεις των εργαλείων έχουν οριστεί πριν από το `main()`
- Επαληθεύστε ότι ο διακομιστής έχει ρυθμιστεί σωστά

**Προβλήματα σύνδεσης:**
- Βεβαιωθείτε ότι ο διακομιστής χρησιμοποιεί σωστά τη μεταφορά stdio
- Ελέγξτε ότι δεν παρεμβάλλονται άλλες διεργασίες
- Επαληθεύστε τη σύνταξη της εντολής Inspector

## Εργασία

Προσθέστε ένα τοπικό εργαλείο στον διακομιστή σας και δοκιμάστε το με διάφορες εισόδους. Αν
επιλέξετε να καλέσετε εξωτερικό API, αποφύγετε να στείλετε ευαίσθητα δεδομένα και αντιμετωπίστε την
απόκρισή του ως μη έμπιστη.
## Λύση

[Λύση](./solution/README.md) Ακολουθεί μια πιθανή λύση με λειτουργικό κώδικα.

## Βασικά συμπεράσματα

Τα βασικά συμπεράσματα από αυτό το κεφάλαιο είναι τα εξής:

- Η μεταφορά stdio είναι ο συνιστώμενος μηχανισμός για τοπικούς διακομιστές MCP.
- Η μεταφορά stdio επιτρέπει την απρόσκοπτη επικοινωνία μεταξύ διακομιστών και clients MCP μέσω τυπικών ροών εισόδου και εξόδου.
- Μπορείτε να χρησιμοποιήσετε τόσο το Inspector όσο και το Visual Studio Code για απευθείας χρήση διακομιστών stdio, διευκολύνοντας την αποσφαλμάτωση και την ενσωμάτωση.

## Ελέγξτε τις γνώσεις σας

Πού πρέπει να γράφει ένας διακομιστής stdio τα διαγνωστικά αρχεία καταγραφής; Στο stderr· το stdout μεταφέρει
μηνύματα MCP στον client.

## Δείγματα 

- [Αριθμομηχανή Java](../samples/java/calculator/README.md)
- [Αριθμομηχανή .NET](../../../../03-GettingStarted/samples/csharp)
- [Αριθμομηχανή JavaScript](../samples/javascript/README.md)
- [Αριθμομηχανή TypeScript](../samples/typescript/README.md)
- [Αριθμομηχανή Python](../../../../03-GettingStarted/samples/python) 

## Τι ακολουθεί

Τώρα που μάθατε πώς να δημιουργείτε διακομιστές MCP με τη μεταφορά stdio, μπορείτε να εξερευνήσετε πιο προχωρημένα θέματα:

- **Επόμενο**: [Ροή HTTP με MCP (Streamable HTTP)](../06-http-streaming/README.md) - Μάθετε για τον άλλο υποστηριζόμενο μηχανισμό μεταφοράς για απομακρυσμένους διακομιστές
- **Για προχωρημένους**: [Βέλτιστες πρακτικές ασφάλειας MCP](../../02-Security/README.md) - Εφαρμόστε μέτρα ασφάλειας στους διακομιστές MCP
- **Παραγωγή**: [Στρατηγικές ανάπτυξης](../09-deployment/README.md) - Αναπτύξτε τους διακομιστές σας για χρήση σε περιβάλλον παραγωγής

## Πρόσθετοι πόροι

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [Προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Τρέχουσα προδιαγραφή
- [Τεκμηρίωση SDK MCP](https://github.com/modelcontextprotocol) - Αναφορές SDK για όλες τις γλώσσες
- [Παραδείγματα κοινότητας](../../06-CommunityContributions/README.md) - Περισσότερα παραδείγματα διακομιστών από την κοινότητα

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->