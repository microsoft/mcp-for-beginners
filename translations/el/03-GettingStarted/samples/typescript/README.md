# Παράδειγμα αριθμομηχανής TypeScript

Αυτό το μάθημα βασίζεται στην [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Τι θα μάθετε

Εκτελέστε και δοκιμάστε μια τοπική αριθμομηχανή που παρέχει αριθμητικά εργαλεία μέσω stdio.

## Προαπαιτούμενα

Αυτή η αριθμομηχανή χρησιμοποιεί το αρθρωτό SDK 2.4.0 και το σύγχρονο stdio ανά αίτημα. Τα μηνύματα εκκίνησης
εμφανίζονται στο stderr· το stdout προορίζεται αποκλειστικά για μηνύματα MCP JSON-RPC. Χρησιμοποιήστε
το Node.js 26.14.0 LTS.

Αυτό το προαιρετικό δείγμα συνοδεύει [τον πρώτο σας διακομιστή](../../01-first-server/README.md).
Παρέχει αριθμητικά εργαλεία σε έναν τοπικό πελάτη MCP χωρίς υπηρεσία AI ή κλειδί API.
Stdio σημαίνει τυπική είσοδος και έξοδος· ο διακομιστής λαμβάνει αιτήματα από έναν
τοπικό πελάτη μέσω αυτών των ροών.

Ακολουθεί η υλοποίηση της αριθμομηχανής σε [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## Εγκατάσταση

Από τον `03-GettingStarted/samples/typescript`, εκτελέστε:

```bash
npm install
```

## Εκτέλεση

```bash
npm start
```

Ο διακομιστής περιμένει μηνύματα MCP στην τυπική είσοδο· δεν είναι διακομιστής ιστού.
Πατήστε Ctrl+C για να τον σταματήσετε. Ένας συμβατός κεντρικός υπολογιστής MCP πρέπει να τον εκκινήσει ως υποδιεργασία.

## Δημιουργία και δοκιμή

Δημιουργήστε το δείγμα χωρίς να εκκινήσετε έναν διακομιστή που εκτελείται για μεγάλο χρονικό διάστημα:

```bash
npm run build
```

Εκτελέστε τον τοπικό έλεγχο smoke μέσω stdio, ο οποίος δημιουργεί το δείγμα, εμφανίζει και καλεί κάθε
εργαλείο αριθμομηχανής και ελέγχει τη διαίρεση με το μηδέν:

```bash
npm test
```

Η δοκιμή ελέγχει την ανακάλυψη, τις τέσσερις αριθμητικές πράξεις και ένα σφάλμα
διαίρεσης με το μηδέν. Αν λείπουν εξαρτήσεις, εκτελέστε το βήμα εγκατάστασης σε αυτόν τον κατάλογο·
αν αποτύχει η δημιουργία, βεβαιωθείτε ότι έχει επιλεγεί το Node.js 26.14.0.

## Ελέγξτε την κατανόησή σας

Γιατί το `npm start` δεν ανοίγει ιστοσελίδα; Αυτός ο διακομιστής περιμένει μηνύματα MCP
μέσω stdio από έναν πελάτη.

## Σύνοψη

Αυτή η προαιρετική αριθμομηχανή παρέχει αριθμητικά εργαλεία σε έναν τοπικό πελάτη stdio.

## Επόμενα βήματα

Συνεχίστε με [τον πρώτο σας πελάτη](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->