# Κάρτα μετεγκατάστασης TypeScript

> Αυτό το μάθημα στοχεύει στην [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Χρησιμοποιήστε αυτή την κάρτα για να μεταφέρετε έναν διακομιστή και πελάτη MCP σε TypeScript από το v1
`@modelcontextprotocol/sdk` πακέτο (και παλαιότερες) στα
αρθρωτά πακέτα (2026-07-28). Κάθε όνομα API εδώ ελέγχθηκε με βάση το
[tag v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
του πηγαίου κώδικα του SDK.

> [!IMPORTANT]
> Το βήμα 5 εκτελέστηκε με Node.js 26.14.0 και Python 3.13.14 (2026-12-04). Τα
> άλλα αποσπάσματα δεν εκτελέστηκαν ξεχωριστά. Τα ονόματα API και η περιγραφόμενη συμπεριφορά
> προέρχονται από τον κώδικα της συγκεκριμένης έκδοσης και τα έγγραφα που συνδέονται σε κάθε ενότητα.

Οι δύο επίσημοι οδηγοί είναι:

- [Αναβάθμιση από v1.x σε v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  τη μετακίνηση των πακέτων.
- [Υποστήριξη της αναθεώρησης 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  τη μετακίνηση του πρωτοκόλλου. Οι αριθμοί γραμμών παρακάτω αναφέρονται σε αυτό το αρχείο, εκτός αν σημειώνεται διαφορετικά.

## Βήμα 1: Εγκαταλείψτε το μονολιθικό v1

Το v1 περιλάμβανε τα πάντα στο `@modelcontextprotocol/sdk`. Το v2 τα διαχωρίζει:

| Πακέτο | Έκδοση | Τι εισάγετε από αυτό |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Το Stdio βρίσκεται στο υπομονοπάτι `./stdio` υπομονοπάτι: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Το Stdio βρίσκεται στο υπομονοπάτι `./stdio` υπομονοπάτι: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` σταθερές. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Ο προσαρμογέας Node έχει τη δική του ακολουθία εκδόσεων. |

Εκτελέστε το codemod στη ρίζα του πακέτου, όχι στο `./src`, επειδή ξαναγράφει επίσης το
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Το codemod χειρίζεται τις περισσότερες μετονομασίες. Αυτές που θα προσέξετε:

- **Οι εισαγωγές Stdio μετακινούνται σε υπομονοπάτι**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` γίνεται
  `@modelcontextprotocol/client/stdio`.
- **Το μεταβλητό πλήθος ορισμάτων του `server.tool()` καταργείται**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Χρησιμοποιήστε το `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` είναι πλέον `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Τα τοπικά σφάλματα είναι `SdkError`, ενώ τα σφάλματα HTTP είναι
  `SdkHttpError` με τυποποιημένο `.status`.

## Βήμα 2: Η αναβάθμιση από μόνη της εξακολουθεί να μιλά το 2025-11-25

Η μετακίνηση των πακέτων δεν αλλάζει τη σύνδεση. Ο οδηγός αναβάθμισης το αναφέρει στο βήμα 7
(`SKILL.md` L38-44): ένας διακομιστής που εξακολουθεί να καλεί το
`server.connect(new StdioServerTransport())` εξυπηρετεί μόνο πελάτες της εποχής του 2025, και
«ένας πελάτης που είναι κλειδωμένος στο 2026-07-28 δεν μπορεί να συνδεθεί με αυτόν». Από την πλευρά του πελάτη,
«Από προεπιλογή, το `Client.connect()` εκτελεί την ίδια διαπραγμάτευση `initialize` χειραψίας
με το v1.x, byte προς byte» (L43-44).

Επομένως, ένας προεπιλεγμένος πελάτης που κατασκευάστηκε χειροκίνητα παραμένει πελάτης παλαιού τύπου:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Βήμα 3: Ενεργοποιήστε τη δυνατότητα στον πελάτη

Προσθέστε το `versionNegotiation` στις επιλογές του πελάτη (L47-58·
`packages/client/src/client/client.ts` L234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` είναι `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
και `getNegotiatedProtocolVersion()` βρίσκονται στα `client.ts` L1397 και L1386.

| `mode` | Τι συμβαίνει με έναν ομότιμο κόμβο που υποστηρίζει μόνο το 2025 |
| --- | --- |
| απόν ή `'legacy'` (προεπιλεγμένο) | Δεν γίνεται δοκιμή. `initialize`, όπως στο v1. |
| `'auto'` | Γίνεται δοκιμή `server/discover`, έπειτα γίνεται υποχώρηση σε `initialize`. `getProtocolEra()` επιστρέφει `'legacy'`. |
| `{ pin: '2026-07-28' }` | Δεν γίνεται υποχώρηση. `connect()` απορρίπτει με `SdkError(EraNegotiationFailed)` (L57-58· «χωρίς υποχώρηση στη λειτουργία pin» στο `versionNegotiation.ts` L528-530). |

Η γραμμή pin είναι ο κανόνας αυτού του εργαστηρίου «η σιωπηρή υποβάθμιση αποτυγχάνει», ενσωματωμένος στο SDK.

### Τι `'auto'` θεωρεί ένδειξη εποχής

Η πολιτική δοκιμής του οδηγού (L68-89) αντιστοιχεί στους κανόνες συμβατότητας προς τα πίσω της προδιαγραφής για
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
και
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
, και είναι αυστηρότερη από την Python SDK 2.3.0 ως προς τον έλεγχο ταυτότητας:

- **Ο έλεγχος ταυτότητας δεν επιλέγει ποτέ εποχή.** «Ένα HTTP `401` ή `403` που απορρίπτει τη δοκιμή δεν αποτελεί
  ποτέ ένδειξη εποχής». `connect()` απορρίπτει με ένα `SdkHttpError` του οποίου ο κωδικός είναι
  `ClientHttpAuthentication` ή `ClientHttpForbidden`, και δεν κάνει υποχώρηση
  (L75-82). Στον πηγαίο κώδικα, η δοκιμή το ταξινομεί ως `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Ούτε ένα 5xx αποτελεί ένδειξη εποχής.** Απορρίπτει με
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Τα χρονικά όρια εξαρτώνται από τη μεταφορά.** Στο stdio, η απουσία απάντησης εντός `timeoutMs`
  σημαίνει παλαιό τύπο, οπότε ο πελάτης κάνει υποχώρηση. Στο HTTP, απορρίπτει με
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` βρίσκεται στο
  `versionNegotiation.ts` L53.
- **Η δοκιμή stdio εκτελείται σε ξεχωριστή διεργασία.** Στο `StdioClientTransport`, το
  SDK εκτελεί τις δοκιμές από μια δεύτερη, βραχύβια διεργασία. Η ίδια η διεργασία της συνεδρίας σας
  δεν βλέπει ποτέ το `server/discover` (L91-98). Η αιτιολόγηση του οδηγού: οι διακομιστές rmcp τερματίζονται
  σε κάθε αίτημα που φτάνει πριν από το `initialize`. Επομένως, μια καταγραφή της επικοινωνίας μέσω καλωδίου σε TypeScript
  δεν θα εμφανίσει τη δοκιμή με τον τρόπο που εμφανίζεται στο ίχνος Python αυτού του εργαστηρίου
  . Καταγράψτε τη δεύτερη διεργασία ή ελέγξτε το `getProtocolEra()`.

Ο οδηγός αναφέρει επίσης ποιοι δεν θα πρέπει να έχουν ως προεπιλογή το `'auto'`: CLI που δημιουργούν νέα διεργασία για κάθε κλήση
και εργαλεία αποσφαλμάτωσης, επειδή η δοκιμή αλλάζει τις καταγεγραμμένες απομαγνητοφωνήσεις (L118-123).

## Βήμα 4: Εξυπηρετήστε και τις δύο εποχές στον διακομιστή

Ένας διακομιστής που δημιουργείται με το `McpServer` δεν αλλάζει. Αλλάζει το σημείο εισόδου του.

**Stdio.** Αντικαταστήστε το `await server.connect(new StdioServerTransport())` με
`serveStdio(() => buildServer())` από το `@modelcontextprotocol/server/stdio`
(L197-213). Περάστε το `{ legacy: 'reject' }` για να απορρίπτονται συνδέσεις της εποχής του 2025. Η επιλογή
δηλώνεται ως `legacy?: 'serve' | 'reject'` στο
`packages/server/src/server/serveStdio.ts` L98, και το `serveStdio` βρίσκεται στο L375.

```typescript
// Before: v1 stdio entry point
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
await server.connect(new StdioServerTransport());

// After: one factory, both eras (or legacy: 'reject' for 2026-07-28 only)
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
await serveStdio(() => buildServer());
```

**HTTP.** Χρησιμοποιήστε το `createMcpHandler(factory)` από το `@modelcontextprotocol/server`
(L138-155· `createMcpHandler.ts` L682). Η προεπιλεγμένη συμπεριφορά του `legacy: 'stateless'`
εξυπηρετεί αιτήματα της εποχής του 2025 χωρίς συνεδρίες, και `'reject'` τα απορρίπτει
(`createMcpHandler.ts` L168). Στο Node, τυλίξτε το μία φορά με το `toNodeHandler(handler)`
από το `@modelcontextprotocol/node` (L176· `packages/middleware/node/src/toNodeHandler.ts`
L129). Αν έχετε διακομιστή HTTP v1 με συνεδρίες, δρομολογήστε σε αυτόν την κίνηση του 2025 με το
`isLegacyRequest(request)` μπροστά από έναν χειριστή `{ legacy: 'reject' }` χειριστή
(L157-174).

Το ίδιο το SDK
[παράδειγμα διπλής εποχής](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
δείχνει και τα δύο: `serveStdio(buildServer)` (`server.ts` L47) και
`createMcpHandler(buildServer)` (`server.ts` L50), με έναν πελάτη που συνδέεται
μία φορά με `mode: 'legacy'` και μία φορά με `mode: 'auto'` (`client.ts` L24-43).

## Βήμα 5: Εκτελέστε την κοινόχρηστη απομαγνητοφώνηση

Η [λύση TypeScript του μαθήματος για τον πυρήνα χωρίς κατάσταση](../../17-stateless-core/solution/typescript/README.md)
χρησιμοποιεί ήδη τα `serveStdio(..., { legacy: 'reject' })` και
`createMcpHandler(..., { legacy: 'reject' })` με τα πακέτα κλειδωμένα στην έκδοση 2.4.0
και τον προσαρμογέα Node στην έκδοση 2.1.2. Χρησιμοποιήστε Node.js 26.14.0 και Python 3.13.17. Από το
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Αναμένετε ότι τα `Ran 1 test` και `OK`. `npm test` εκτελούν αυτή την απομαγνητοφώνηση μετά το δικό τους
του μαθήματος `test_protocol.py`, και τα δείγματα CI εκτελούν `npm test`. Η δοκιμή
αναπαράγει την κοινόχρηστη
[απομαγνητοφώνηση της επικοινωνίας μέσω καλωδίου](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), την ίδια που
αναπαράγουν όλες οι άλλες γλώσσες.

### Γνωστό πρόβλημα: οι έλεγχοι stdio του SDK 2.4.0 ελέγχουν την έκδοση μόνο κατά το άνοιγμα

Η προδιαγραφή ορίζει ότι αν ένας διακομιστής δεν υλοποιεί την έκδοση που ζητήθηκε,
**ΠΡΕΠΕΙ** να απαντήσει με `UnsupportedProtocolVersionError`, και ότι «ο διακομιστής
αποδέχεται ή απορρίπτει κάθε αίτημα ανεξάρτητα»
([Διαπραγμάτευση έκδοσης πρωτοκόλλου](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

Στο SDK 2.4.0, το `serveStdio` ταξινομεί μόνο τα αρχικά μηνύματα. Μετά το
πρώτο σύγχρονο αίτημα που δεν είναι `server/discover`, η σύνδεση κλειδώνεται
και τα επόμενα αιτήματα προωθούνται απευθείας στον διακομιστή χωρίς έλεγχο έκδοσης. Το
βήμα `unsupported-version` της απομαγνητοφώνησης εντόπισε αυτό το πρόβλημα: μετά το `tools/list` στο
`2026-07-28`, ένα `tools/list` που ισχυριζόταν ότι χρησιμοποιεί `1900-01-01` επέστρεψε αποτέλεσμα αντί για
. Ο χειριστής HTTP δεν επηρεάζεται, επειδή ελέγχει κάθε αίτημα. `-32022`Ο χειριστής HTTP δεν επηρεάζεται, επειδή ελέγχει κάθε αίτημα.

Ο διακομιστής του μαθήματος παρακάμπτει αυτό το πρόβλημα με μια μικρή `VersionCheckedStdio`
μεταφορά, η οποία περνά μέσω της επιλογής `serveStdio`του `transport` Η μεταφορά
απαντά σε κάθε αίτημα που δηλώνει μη υποστηριζόμενη έκδοση με `-32022` και τις τιμές
`supported` και `requested` , και προωθεί όλα τα υπόλοιπα. Αφαιρέστε
την όταν μια έκδοση του SDK ελέγχει κάθε αίτημα stdio. **ΜΗ ΕΠΑΛΗΘΕΥΜΕΝΟ:** αν μια
μεταγενέστερη έκδοση του SDK διορθώνει αυτό το πρόβλημα. Δεν έχει κατατεθεί ζήτημα στο upstream από αυτό το
μάθημα.

## Βήμα 6: Εκτελέστε την άσκηση με παλιό ομότιμο κόμβο

Η [λύση TypeScript για παλιό ομότιμο κόμβο](../solution/typescript/README.md) εκτελεί το
`@modelcontextprotocol/client` 2.4.0 έναντι των ίδιων παγωμένων ομότιμων κόμβων Python με τη λύση Python
και καταγράφει κάθε μήνυμα στο καλώδιο. Χρησιμοποιήστε Node.js
26.14.0 και Python 3.10 ή νεότερη. Από το
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Αναμένετε ότι τα `tests 30` και `pass 30`επιβεβαιώνουν τον πίνακα λειτουργιών του βήματος 3: το
`'auto'` παραμένει σύγχρονο απέναντι σε ομότιμο κόμβο 2026-07-28, κάνει υποχώρηση σε `initialize`
για κάθε απάντηση παλαιού τύπου στη δοκιμή, και `{ pin: '2026-07-28' }` απορρίπτει με
`EraNegotiationFailed` πριν από το `initialize`. Επίσης παρατήρησαν τις εξής λεπτομέρειες,
που δεν αναφέρονται στα σημεία του βήματος 3:

- **Η δεύτερη διεργασία αποκρύπτει την εποχή από το δικό σας ίχνος.** Με το
  `StdioClientTransport`, το ίχνος της συνεδρίας δεν έχει `server/discover`, επομένως
  δεν μπορεί να αποδείξει `2026-07-28` ούτε το ένα ούτε το άλλο. Μια κενή υποκλάση του
  `StdioClientTransport` εκτελεί τη δοκιμή στην ίδια τη διεργασία της συνεδρίας, όπου μπορείτε να
  την καταγράψετε.
- **Ένα 403 μπορεί να διαφύγει ως `InsufficientScopeError`.** Ένα απλό 403 δίνει
  `SdkHttpError(ClientHttpForbidden)`, αλλά ένα 403 με
  `error="insufficient_scope"` και χωρίς πάροχο OAuth δίνει
  `InsufficientScopeError`, που δεν είναι `SdkError`. Κανένα από τα δύο δεν στέλνει
  `initialize`.
- **Στο stdio, ένα σφάλμα δικαιωμάτων στο probe επιλέγει πράγματι μια εποχή.** Αν το
  probe λάβει `-32010`, `'auto'` το αντιμετωπίζει ως παλαιού τύπου και στέλνει `initialize`.
  Χρησιμοποιήστε τη λειτουργία pin ή αρνηθείτε μόνοι σας την εναλλακτική λύση, όπως κάνει η λύση
  `refusePermissionFallback()` σας. Αυτή η δικλείδα είναι πρακτική αυτού του εργαστηρίου, όχι
  κανόνας προδιαγραφής.
- **Η επικύρωση εξόδου απαιτεί `listTools()` πρώτα.** `callTool()` απορρίπτει
  δομημένο περιεχόμενο που παραβιάζει το `outputSchema`, και στις δύο εποχές, αλλά
  μόνο όταν ένα προηγούμενο `listTools()` αποθήκευσε προσωρινά το σχήμα.

Επιστροφή στην [επισκόπηση του μαθήματος](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->