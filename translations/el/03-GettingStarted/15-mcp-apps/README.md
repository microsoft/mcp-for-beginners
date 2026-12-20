# MCP Apps

Αυτό το μάθημα βασίζεται στην [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Επίπεδο:** Για προχωρημένους· προαιρετικό. **Εκτιμώμενος χρόνος:** 60–120 λεπτά, χωρίς να υπολογίζεται η
προετοιμασία. **Προαπαιτούμενο:** Δημιουργία και δοκιμή ενός διακομιστή στη
[βασική μαθησιακή διαδρομή](../README.md#your-learning-path).

**Προαιρετική διαδρομή:** Εξερευνήστε
[την εκμαίευση MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md) ή
επιστρέψτε [στη μαθησιακή διαδρομή](../README.md#your-learning-path).

Το MCP Apps επιτρέπει σε έναν διακομιστή να παρέχει ένα διαδραστικό περιβάλλον εργασίας παράλληλα με το αποτέλεσμα ενός
εργαλείου. Ένας συμβατός host μπορεί να εμφανίσει αυτό το περιβάλλον εργασίας, ώστε ο εκπαιδευόμενος να μπορεί να εργαστεί
με το αποτέλεσμα χωρίς να χρειάζεται να δημιουργήσει ξεχωριστό frontend.

## Επισκόπηση

Αυτό το μάθημα παρουσιάζει την επέκταση MCP Apps και δείχνει πώς να δημιουργήσετε και να
δοκιμάσετε μια απλή εφαρμογή σε έναν συμβατό host.

## Μαθησιακοί στόχοι

Για το πλήρες δείγμα TypeScript στο `code/typescript/my-app`, εκτελέστε
`npm ci` και, στη συνέχεια, `npm test` από αυτόν τον κατάλογο. Η δοκιμή δημιουργεί το περιβάλλον εργασίας
και χρησιμοποιεί έναν επίσημο client SDK μέσω stdio για να καλέσει κάθε εργαλείο και να διαβάσει κάθε
πόρο. Τα δείγματα χρησιμοποιούν αρθρωτό SDK 2.4.0, επέκταση MCP Apps 2.0.4,
και πρωτόκολλο `2026-07-28`.

Στο τέλος αυτού του μαθήματος, θα μπορείτε να:

- Εξηγείτε τι είναι το MCP Apps.
- Γνωρίζετε πότε να χρησιμοποιείτε το MCP Apps.
- Δημιουργείτε και να ενσωματώνετε τις δικές σας εφαρμογές MCP Apps.

## MCP Apps — πώς λειτουργεί

Η ιδέα του MCP Apps είναι να παρέχει μια απόκριση που ουσιαστικά αποτελεί ένα στοιχείο προς απόδοση. Ένα τέτοιο στοιχείο μπορεί να περιλαμβάνει τόσο οπτικά στοιχεία όσο και διαδραστικότητα, π.χ. κλικ σε κουμπιά, εισαγωγή δεδομένων από τον χρήστη και πολλά άλλα. Ας ξεκινήσουμε από την πλευρά του διακομιστή και τον MCP Server μας. Για να δημιουργήσετε ένα στοιχείο MCP App, χρειάζεται να δημιουργήσετε ένα εργαλείο αλλά και τον πόρο της εφαρμογής. Αυτά τα δύο μέρη συνδέονται μέσω ενός resourceUri. 
Τα παρακάτω αποσπάσματα δείχνουν τα επιμέρους κομμάτια· χρησιμοποιήστε το
[πλήρες δείγμα](./code/typescript/README.md) για όλες τις εισαγωγές, τις καταχωρίσεις πόρων
και τις οδηγίες εκκίνησης.

Ακολουθεί ένα παράδειγμα. Ας δούμε οπτικά τι περιλαμβάνεται και τι κάνει κάθε μέρος:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Αυτό το διάγραμμα περιγράφει την αρχιτεκτονική για τη δημιουργία ενός στοιχείου και της λογικής του.

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP Server]
    T["Register tools: registerAppTool()"]
    C["Register component resource: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Parent Web Page]
    H[Host application]
    IFRAME[IFrame container]
    H -->|Inject MCP App UI| IFRAME
  end

  subgraph Frontend[Frontend: MCP App inside IFrame]
    UI["User interface: mcp-app.html"]
    EH["Event handlers: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Click triggers server tool call| T
  T -->|Tool result data| EH
  EH -->|Send message to parent page| H
```

Ας περιγράψουμε στη συνέχεια τις αρμοδιότητες του backend και του frontend αντίστοιχα.

### Το backend

Υπάρχουν δύο πράγματα που πρέπει να κάνουμε εδώ:

- Να καταχωρίσουμε τα εργαλεία με τα οποία θέλουμε να αλληλεπιδρούμε.
- Να ορίσουμε το στοιχείο. 

**Καταχώριση του εργαλείου**

```typescript
registerAppTool(
    server,
    "get-time",
    {
      title: "Get Time",
      description: "Returns the current server time.",
      inputSchema: zod.object({}),
      _meta: { ui: { resourceUri } }, // Links this tool to its UI resource
    },
    async () => {
      const time = new Date().toISOString();
      return { content: [{ type: "text", text: time }] };
    },
  );

```

Ο προηγούμενος κώδικας περιγράφει τη συμπεριφορά και εκθέτει ένα εργαλείο με το όνομα `get-time`. Δεν δέχεται εισόδους, αλλά τελικά παράγει την τρέχουσα ώρα. Έχουμε, ωστόσο, τη δυνατότητα να ορίσουμε ένα `inputSchema` για εργαλεία στα οποία χρειάζεται να μπορούμε να δεχόμαστε εισόδους από τον χρήστη. 

**Καταχώριση του στοιχείου**

Στο ίδιο αρχείο, πρέπει επίσης να καταχωρίσουμε το στοιχείο:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Register the resource, which returns the bundled HTML/JavaScript for the UI.
registerAppResource(
  server,
  resourceUri,
  resourceUri,
  { mimeType: RESOURCE_MIME_TYPE },
  async () => {
    const html = await fs.readFile(path.join(DIST_DIR, "mcp-app.html"), "utf-8");

    return {
    contents: [
        { uri: resourceUri, mimeType: RESOURCE_MIME_TYPE, text: html },
    ],
    };
  },
);
```

Παρατηρήστε ότι αναφέρουμε το `resourceUri` για να συνδέσουμε το στοιχείο με τα εργαλεία του. Αξίζει επίσης να προσέξετε την επανάκληση, όπου φορτώνουμε το αρχείο UI και επιστρέφουμε το στοιχείο.

### Το frontend του στοιχείου

Όπως και στο backend, υπάρχουν δύο μέρη:

- Ένα frontend γραμμένο σε απλή HTML.
- Κώδικας που χειρίζεται συμβάντα και καθορίζει τι πρέπει να γίνει, π.χ. κλήση εργαλείων ή αποστολή μηνυμάτων στο γονικό παράθυρο.

**Διεπαφή χρήστη**

Ας δούμε τη διεπαφή χρήστη.

```html
<!-- mcp-app.html -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>Get Time App</title>
  </head>
  <body>
    <p>
      <strong>Server Time:</strong> <code id="server-time">Loading...</code>
    </p>
    <button id="get-time-btn">Get Server Time</button>
    <script type="module" src="/src/mcp-app.ts"></script>
  </body>
</html>
```

**Σύνδεση συμβάντων**

Το τελευταίο μέρος είναι η σύνδεση συμβάντων. Αυτό σημαίνει ότι εντοπίζουμε ποιο μέρος του UI χρειάζεται χειριστές συμβάντων και τι πρέπει να γίνει όταν προκύψουν συμβάντα:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Get element references
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Create app instance
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Handle tool results from the server. Set before `app.connect()` to avoid
// missing the initial tool result.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Wire up button click
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` lets the UI request fresh data from the server
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Connect to host
app.connect();
```

Όπως βλέπετε παραπάνω, πρόκειται για συνηθισμένο κώδικα που συνδέει στοιχεία DOM με συμβάντα. Αξίζει να επισημανθεί η κλήση στο `callServerTool` που καταλήγει να καλεί ένα εργαλείο στο backend.

## Hosts με και χωρίς υποστήριξη MCP Apps

Το MCP Apps είναι μια προαιρετική, σταθερή επέκταση με το όνομα `io.modelcontextprotocol/ui`.
Ένας host που την υποστηρίζει δηλώνει την επέκταση στο
`io.modelcontextprotocol/clientCapabilities` σε κάθε αίτημα. Η
[επισκόπηση επεκτάσεων](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
ορίζει ότι μια επέκταση που παραλείπεται πρέπει να θεωρείται μη υποστηριζόμενη και ότι ένας διακομιστής που προσφέρει
εργαλεία με ενισχυμένο UI θα πρέπει και πάλι να επιστρέφει ουσιαστικό περιεχόμενο κειμένου για clients που
δεν υποστηρίζουν την επέκταση UI.

| Βήμα | Host που δηλώνει `io.modelcontextprotocol/ui` | Host χωρίς την επέκταση |
| --- | --- | --- |
| Καταχώριση εργαλείων | Διαβάζει τα `_meta.ui.resourceUri` και ενδέχεται να προφορτώσει τον `ui://` πόρο. | Βλέπει ένα συνηθισμένο εργαλείο και δεν μπορεί να αξιοποιήσει τα μεταδεδομένα του UI. |
| Κλήση εργαλείου | Αποδίδει τον πόρο UI, συνήθως σε ένα απομονωμένο iframe που εφαρμόζει το `_meta.ui.csp`, και του μεταβιβάζει το αποτέλεσμα. | Εμφανίζει μόνο το `content`του εργαλείου, όπως τη συμβολοσειρά ώρας από το `get-time`. |
| Ενέργειες συνέχειας | Η εφαρμογή καλεί το `callServerTool()` μέσω του host. | Το μοντέλο ή ο χρήστης καλεί απευθείας τα εργαλεία. |
| Τι μπορεί να υποθέσει ο διακομιστής | Μόνο ότι η επέκταση δηλώθηκε. Ο host μπορεί και πάλι να αποφασίσει να μην την αποδώσει. | Τίποτα σχετικά με την απόδοση. Το αποτέλεσμα κειμένου πρέπει να είναι αυτοτελές. |

Κάθε εργαλείο στο δείγμα αυτού του μαθήματος επιστρέφει αποτέλεσμα κειμένου, επομένως εξακολουθεί να λειτουργεί σε
έναν host που δεν μπορεί να αποδώσει τη διεπαφή. Η
[δοκιμή του διακομιστή](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) χρησιμοποιεί έναν απλό client SDK
που δεν δηλώνει την επέκταση UI, καλεί κάθε εργαλείο και ελέγχει το κείμενο
σε κάθε αποτέλεσμα. Ως καλή πρακτική, μην τοποθετείτε πληροφορίες μόνο στη διεπαφή και
μη θεωρείτε ότι η υποστήριξη του πρωτοκόλλου `2026-07-28` σημαίνει και υποστήριξη του MCP Apps· ελέγξτε την
επέκταση που δηλώθηκε.

## Διαχείριση εισόδων χρήστη

Μέχρι τώρα είδαμε ένα στοιχείο με ένα κουμπί που καλεί ένα εργαλείο όταν πατηθεί. Ας δούμε αν μπορούμε να προσθέσουμε περισσότερα στοιχεία UI, όπως ένα πεδίο εισόδου, και να στείλουμε ορίσματα σε ένα εργαλείο. Ας υλοποιήσουμε μια λειτουργία συχνών ερωτήσεων (FAQ). Δείτε πώς θα πρέπει να λειτουργεί:

- Θα πρέπει να υπάρχει ένα κουμπί και ένα πεδίο εισόδου όπου ο χρήστης πληκτρολογεί μια λέξη-κλειδί για αναζήτηση, για παράδειγμα «Shipping». Αυτό θα πρέπει να καλεί ένα εργαλείο στο backend, το οποίο αναζητά στα δεδομένα FAQ.
- Ένα εργαλείο που υποστηρίζει την αναζήτηση FAQ που περιγράφηκε.

Ας προσθέσουμε πρώτα την απαραίτητη υποστήριξη στο backend:

```typescript
const faq: { [key: string]: string } = {
    "shipping": "Our standard shipping time is 3-5 business days.",
    "return policy": "You can return any item within 30 days of purchase.",
    "warranty": "All products come with a 1-year warranty covering manufacturing defects.",
  }

const faqResourceUri = "ui://get-faq/mcp-faq.html";

registerAppTool(
    server,
    "get-faq",
    {
      title: "Search FAQ",
      description: "Searches the FAQ for relevant answers.",
      inputSchema: zod.object({
        query: zod.string().default("shipping"),
      }),
      _meta: { ui: { resourceUri: faqResourceUri } }, // Links this tool to its UI resource
    },
    async ({ query }) => {
      const answer: string = faq[query.toLowerCase()] || "Sorry, I don't have an answer for that.";
      return { content: [{ type: "text", text: answer }] };
    },
  );
```

Εδώ βλέπουμε πώς συμπληρώνουμε το `inputSchema` και του δίνουμε ένα `zod` σχήμα ως εξής:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

Στο παραπάνω σχήμα δηλώνουμε ότι έχουμε μια παράμετρο εισόδου με όνομα `query` και ότι είναι προαιρετική, με προεπιλεγμένη τιμή «shipping». 

Ωραία, ας προχωρήσουμε στο *mcp-app.html* για να δούμε ποιο UI πρέπει να δημιουργήσουμε:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Η ορατή ετικέτα προσδιορίζει την είσοδο. Στη συνέχεια, συνδέστε τα συμβάντα στο
*mcp-app.ts*:

```typescript
const getFaqBtn = document.getElementById("get-faq-btn")!;
const faqQueryInput = document.getElementById("faq-query") as HTMLInputElement;
const faqResponseEl = document.getElementById("faq-response")!;

getFaqBtn.addEventListener("click", async () => {
  const query = faqQueryInput.value;
  const result = await app.callServerTool({ name: "get-faq", arguments: { query } });
  const faq = result.content?.find((c) => c.type === "text")?.text;
  faqResponseEl.textContent = faq ?? "[ERROR]";
});
```

Στον παραπάνω κώδικα:

- Δημιουργούμε αναφορές στα διαδραστικά στοιχεία UI.
- Χειριζόμαστε το πάτημα ενός κουμπιού για να εξαγάγουμε την τιμή του πεδίου εισόδου και καλούμε επίσης το `app.callServerTool()` με `name` και `arguments` όπου το τελευταίο μεταβιβάζει το `query` ως τιμή. 

Όταν καλείτε το `callServerTool` αποστέλλεται ένα μήνυμα στο γονικό παράθυρο και εκείνο τελικά καλεί τον MCP Server.

### Δοκιμάστε το

Αν το δοκιμάσουμε τώρα, θα πρέπει να δούμε τα εξής:
Αυτές οι εικόνες παρουσιάζουν το παράδειγμα· οι διεπαφές των host μπορεί να διαφέρουν.

![Πεδίο ερωτήματος FAQ με ένδειξη φόρτωσης και κουμπί Get FAQ Response](../../../../translated_images/el/faq.f78abe6b2cc68c83.webp)

και εδώ το δοκιμάζουμε με είσοδο όπως «warranty»

![Ερώτημα για εγγύηση που εμφανίζει απάντηση για εγγύηση ενός έτους και ώρα διακομιστή](../../../../translated_images/el/faq-input.3e276f1c3d7e061e.webp)

Για να εκτελέσετε αυτόν τον κώδικα, μεταβείτε στην [ενότητα κώδικα](./code/README.md)

## Δοκιμή στο Visual Studio Code

Με τον διακομιστή δείγματος σε λειτουργία, επιλέξτε το **Copilot** ως περίοδο λειτουργίας του VS Code
στόχο. Εκτελέστε την εντολή **MCP: Add Server**, επιλέξτε **HTTP**, και εισαγάγετε
`http://127.0.0.1:3001/mcp`. Δώστε όνομα στον διακομιστή και, στη συνέχεια, επιλέξτε **Global** >
**Copilot Global**. Ελέγξτε τυχόν μηνύματα εμπιστοσύνης πριν τα αποδεχτείτε. Δείτε την
[αναφορά ρυθμίσεων](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
για άλλους προορισμούς ρυθμίσεων.

Ζητήστε από τον host να χρησιμοποιήσει το `get-faq` και ελέγξτε τις λεπτομέρειες κλήσης του εργαλείου. Η
επιλογή του μοντέλου και η διεπαφή του host μπορεί να διαφέρουν:

![Το VS Code ζητά άδεια για να εκτελέσει το εργαλείο Search FAQ.](../../../../translated_images/el/vscode-run.16cbab9436499f32.webp)

Για παράδειγμα, ο host μπορεί να αποδώσει τη διεπαφή FAQ:

![Διεπαφή FAQ στο VS Code που εμφανίζει απάντηση για εγγύηση.](../../../../translated_images/el/vscode-ui.f2771dcfce25ca0f.webp)

## Εργασία

Δημιουργήστε ένα παιχνίδι πέτρα, ψαλίδι, χαρτί. Θα πρέπει να περιλαμβάνει τα εξής:

UI:

- μια αναπτυσσόμενη λίστα με επιλογές
- ένα κουμπί για την υποβολή μιας επιλογής
- μια ετικέτα που δείχνει ποιος επέλεξε τι και ποιος κέρδισε

Διακομιστής:

- θα πρέπει να διαθέτει ένα εργαλείο πέτρα, ψαλίδι, χαρτί που δέχεται το «choice» ως είσοδο. Θα πρέπει επίσης να επιλέγει την επιλογή του υπολογιστή και να καθορίζει τον νικητή

## Λύση

[Λύση](./assignment/README.md)

## Σύνοψη

Το MCP Apps επιτρέπει σε έναν διακομιστή να προσφέρει μια διεπαφή μαζί με τα δεδομένα του. Ένας host μπορεί να
εμφανίσει τη διεπαφή σε ένα iframe και να προωθεί τα μηνύματά της στον διακομιστή.
Οι βιβλιοθήκες για JavaScript και React βοηθούν στη διαχείριση αυτής της επικοινωνίας.

## Βασικά συμπεράσματα

Ακολουθούν όσα μάθατε:

- Το MCP Apps είναι ένα νέο πρότυπο που μπορεί να φανεί χρήσιμο όταν θέλετε να προσφέρετε τόσο δεδομένα όσο και δυνατότητες UI.
- Οι hosts μπορούν να απομονώνουν τις διεπαφές εφαρμογών σε iframe. Η απομόνωση από μόνη της δεν
  αντικαθιστά τον έλεγχο της εφαρμογής, των δικαιωμάτων της και των μηχανισμών ασφαλείας του host.

## Ελέγξτε την κατανόησή σας

Αρκεί να τοποθετήσετε μια εφαρμογή σε iframe για να είναι ασφαλής και αξιόπιστη; Όχι. Ελέγξτε επίσης
την εφαρμογή, τα δικαιώματα, τον χειρισμό μηνυμάτων και τους μηχανισμούς ασφαλείας του host.

## Επόμενα βήματα

Επιστρέψτε [στη μαθησιακή διαδρομή](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->