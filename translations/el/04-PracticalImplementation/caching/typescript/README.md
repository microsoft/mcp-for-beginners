# Προσωρινή αποθήκευση ενός καταλόγου σε TypeScript

> Αυτό το μάθημα βασίζεται στην [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Αυτή η μεταφορά του [μαθήματος για την προσωρινή αποθήκευση](../README.md) εξυπηρετεί τον ίδιο κατάλογο με
το TypeScript SDK. Οι δοκιμές μετρούν τα αιτήματα που φτάνουν στον διακομιστή σε κάθε
σενάριο από τον
[πίνακα καταμέτρησης αιτημάτων](../README.md#count-the-requests-that-reach-the-server),
οπότε ολοκληρώστε πρώτα το μάθημα Python.

## Προαπαιτούμενα και ρύθμιση

Χρησιμοποιήστε το Node.js 26.14.0. Σε αυτόν τον κατάλογο:

```powershell
npm ci
npm run build
```

Τα αρθρωτά πακέτα client, server και core είναι καρφιτσωμένα στην έκδοση 2.4.0, ενώ το Zod στην
4.6.7, `@types/node` 26.0.0 και το TypeScript στην έκδοση 6.0.3.

Το `cross-spawn` override καρφιτσώνει το upstream commit έκδοσης 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, σύμφωνα με τη σύμβαση του αποθετηρίου
για την τροποποιημένη εξάρτηση εκκίνησης διεργασιών των Windows. Το npm επαληθεύει
την ακεραιότητα του αρχείου αρχειοθέτησης στο lockfile· δεν απαιτείται παράκαμψη TLS.

## Εκτελέστε

```powershell
npm run client
```

Ο client εκκινεί τον διακομιστή μέσω stdio και εμφανίζει τι επέστρεψε κάθε ανάγνωση.
Όπως και στο μάθημα Python, αν επαναλαμβάνεται ένας αριθμός απόκρισης, σημαίνει ότι ο client εξυπηρέτησε
αυτή την ανάγνωση από την cache του:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

Η πραγματική έξοδος εκτείνεται σε περισσότερες γραμμές με εσοχή. Κάθε ανάγνωση αναφοράς απαιτεί δύο
αιτήματα: έναν `input_required` γύρο και, στη συνέχεια, μια επανάληψη που περιέχει την απάντηση.
Κανένα από τα δύο δεν αποθηκεύεται στην cache, γι' αυτό παραλείπονται αριθμοί.

`npm start` εξυπηρετεί τον ίδιο κατάλογο μέσω stdio για οποιονδήποτε client MCP.

## Κατανόηση των αρχείων

| Αρχείο | Λειτουργία |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Ο διακομιστής καταλόγου, ένα `RequestLog` για κάθε αίτημα που φτάνει σε αυτόν, καθώς και ένα endpoint Streamable HTTP εντός της διεργασίας, πίσω από διακριτικά bearer για fixtures. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` για ένα πλαίσιο εξουσιοδότησης, `createCatalogClient()`, και `readWithInput()` για τους γύρους MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) και [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Η παραπάνω επίδειξη stdio. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Μία δοκιμή για κάθε σενάριο καταμέτρησης αιτημάτων. |

Ο διακομιστής χρησιμοποιεί το χαμηλού επιπέδου `Server` επειδή ο κατάλογος ελέγχει τις δικές του
σελίδες. Ορίζει την υπόδειξη λίστας σε επίπεδο διακομιστή με `cacheHints` και επιστρέφει
`ttlMs` και `cacheScope` σε κάθε ανάγνωση, όπως ο διακομιστής Python.

`createCatalogClient()` καρφιτσώνει `2026-07-28`, περνά `cachePartition` και ένα
προαιρετικό κοινόχρηστο `responseCacheStore`, και απενεργοποιεί την αυτόματη εκπλήρωση MRTR.
Η επόμενη ενότητα εξηγεί τον λόγο.

## Πώς αποθηκεύει στην cache ο client TypeScript

Ο client TypeScript αποθηκεύει στοιχεία στην cache από προεπιλογή, με ένα ιδιωτικό κατάστημα στη μνήμη για κάθε
client. Διαφέρει από τον client Python με τρόπους που γίνονται εμφανείς στις δοκιμές:

| Συμπεριφορά | Python `mcp` 2.3.0 | Client TypeScript 2.4.0 |
| --- | --- | --- |
| Λίστα χωρίς cursor | Αποθηκεύει στην cache μόνο την πρώτη σελίδα. | Διατρέχει όλες τις σελίδες και αποθηκεύει ένα συγκεντρωτικό αποτέλεσμα στην cache, με κλειδί τις υποδείξεις της πρώτης σελίδας. Μια λίστα χωρίς cache στέλνει εδώ δύο αιτήματα. |
| Λίστα με cursor, συμπεριλαμβανομένου του `""` | Φτάνει πάντα στον διακομιστή. Ένα σφάλμα `-32602` εκκενώνει την cache της πρώτης σελίδας. | Φτάνει πάντα στον διακομιστή. Ένα σφάλμα `-32602` δεν εκκενώνει τίποτα, οπότε το εργαστήριο περνά `cacheMode: 'refresh'` για να ξεκινήσει ξανά. |
| Ιδιωτικό διαμέρισμα | `CacheConfig(partition=...)` | Η `cachePartition` επιλογή. |
| Ρολόι | `CacheConfig(clock=...)` | `Date.now`, το οποίο διαβάζεται κατά τη δημιουργία του client. Οι δοκιμές προσομοιώνουν το `Date` πρώτα. |
| Αλλαγή λίστας ή ενημέρωση πόρου σε μια `subscriptions/listen` ροή | Το SDK εκκενώνει αυτόματα την καταχώριση. | Το SDK εκκενώνει αυτόματα την καταχώριση. |
| Ένα αποτέλεσμα που προέκυψε μέσω `input_required`, ή μιας επανάληψης με αρχικοποιημένα δεδομένα | Δεν αποθηκεύεται ποτέ στην cache. | `readResource()` αποθηκεύει στην cache το τελικό αποτέλεσμα μιας αυτόματα εκπληρωμένης ανταλλαγής, με κλειδί αποκλειστικά το URI, και εξυπηρετεί με αυτή την καταχώριση μια μεταγενέστερη επανάληψη με αρχικοποιημένα δεδομένα. |

Η προδιαγραφή ορίζει ότι τα αποτελέσματα από μια επανάληψη που περιέχει `inputResponses` ή
`requestState` **ΔΕΝ ΠΡΕΠΕΙ** να αποθηκεύονται στην cache. Ορίζει επίσης ότι οι clients **ΔΕΝ ΠΡΕΠΕΙ** να εξυπηρετούν
μια αποθηκευμένη απάντηση για αίτημα του οποίου η μέθοδος ή οι παράμετροι διαφέρουν από το
αίτημα που την παρήγαγε. Η τελευταία γραμμή παραβιάζει και τους δύο κανόνες. Η δοκιμή canary
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` το αποδεικνύει: μια επανάληψη με αρχικοποιημένα δεδομένα `json` λαμβάνει την αποθηκευμένη στην cache `csv` αναφορά.

Έτσι, ο client του εργαστηρίου ορίζει το `inputRequired: { autoFulfill: false }`. Έπειτα,
`readResource()` απορρίπτει ένα αποτέλεσμα `input_required` με
`UNSUPPORTED_RESULT_TYPE`, και `readWithInput()` εκτελεί κάθε γύρο μέσω του
`client.request()`, το οποίο δεν διαβάζει ούτε γράφει στην cache απαντήσεων. Αν η
δοκιμή canary αρχίσει να αποτυγχάνει μετά από αναβάθμιση του SDK, ελέγξτε τις σημειώσεις έκδοσης πριν
αφαιρέσετε αυτή την προστασία.

Η προδιαγραφή περιγράφει κάθε σελίδα ως απάντηση που μπορεί να αποθηκευτεί ανεξάρτητα στην cache.
Το συγκεντρωτικό αποτέλεσμα είναι σχεδιαστική επιλογή του SDK· εδώ παραμένει ασφαλές επειδή ο
διακομιστής εφαρμόζει ένα `cacheScope` σε κάθε σελίδα, όπως απαιτεί η προδιαγραφή
.

## Επαλήθευση

```powershell
npm test
```

Αναμένετε `pass 8` και `fail 0`. Οι δοκιμές εκτελούν τον διακομιστή εντός της διεργασίας μέσω
Streamable HTTP με προσαρμοσμένο `fetch`, οπότε τίποτα δεν ακούει σε κάποια θύρα. Τα
διακριτικά fixture `Bearer local-alice` και `Bearer local-bob` λειτουργούν ως υποκατάστατα
διαπιστευτηρίων που έχουν επικυρωθεί· δεν αποτελούν πραγματικό έλεγχο ταυτότητας.

Ως πρακτική άσκηση, κάντε το `cachePartition()` να επιστρέφει μια σταθερή τιμή και εκτελέστε ξανά τις
δοκιμές. Η δοκιμή εναλλαγής καλούντος αποτυγχάνει, επειδή στον Bob εμφανίζεται το προφίλ του Alice από την cache:
το αποθηκευμένο στην cache προφίλ του Alice:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Επαναφέρετε το hash πριν συνεχίσετε.

## Προέλευση πηγών

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` και
  `ClientResponseCache` στο δημοσιευμένο `dist` πακέτο.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` και `acceptedContent()`.
- [Προδιαγραφή προσωρινής αποθήκευσης](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  και [προδιαγραφή σελιδοποίησης](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->