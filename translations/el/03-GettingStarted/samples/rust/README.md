# Δείγμα αριθμομηχανής Rust

Αυτό το μάθημα αφορά την [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Αυτό το προαιρετικό δείγμα συνοδεύει [τον πρώτο σας διακομιστή](../../01-first-server/README.md)
και χρησιμοποιεί το επίσημο SDK Rust `rmcp` 3.12.1.

Χρησιμοποιήστε Rust 1.100.1 (έκδοση 2024).

## Τι θα μάθετε

Εκτελέστε μια τοπική αριθμομηχανή και εντοπίστε πώς αναφέρει μια μη έγκυρη διαίρεση.

## Προαπαιτούμενα

Ανατρέξτε στο παραπάνω μάθημα για τον πρώτο διακομιστή και χρησιμοποιήστε Rust 1.100.1. Το Inspector επίσης
απαιτεί Node.js.

Ακολουθεί το τμήμα της αριθμομηχανής από [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

#[tool_router]
impl Calculator {
    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }

    #[tool(description = "Subtracts b from a")]
    async fn subtract(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a - b).to_string()
    }

    #[tool(description = "Multiply a with b")]
    async fn multiply(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a * b).to_string()
    }

    #[tool(description = "Divides a by b")]
    async fn divide(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> CallToolResult {
        if b == 0.0 {
            CallToolResult::error(vec![ContentBlock::text("Division by zero")])
        } else {
            CallToolResult::success(vec![ContentBlock::text((a / b).to_string())])
        }
    }
}
```

## Εγκατάσταση

Από το `03-GettingStarted/samples/rust`, εκτελέστε:

```bash
cargo build --locked
```

## Εκτέλεση

```bash
cargo run --locked
```

Ο διακομιστής περιμένει έναν πελάτη στην τυπική είσοδο και διατηρεί την τυπική έξοδο για τα μηνύματα πρωτοκόλλου.
Το Stdio είναι η σύνδεση τυπικής εισόδου και τυπικής εξόδου που χρησιμοποιεί ο πελάτης.
Οι πελάτες περιλαμβάνουν την έκδοση πρωτοκόλλου και τις δυνατότητές τους σε κάθε αίτημα,
οπότε δεν απαιτείται χειραψία αρχικοποίησης. Ένας πελάτης μπορεί να καλέσει `server/discover`
πρώτα για να μάθει τι υποστηρίζει ο διακομιστής ή να στείλει ένα συνηθισμένο αίτημα, όπως
`tools/list` πρώτα· και τα δύο είναι έγκυρα.

## Δοκιμή

```bash
cargo test --locked
```

Οι δοκιμές καλύπτουν αριθμητικές πράξεις, διαίρεση με το μηδέν και έναν επίσημο πελάτη SDK που
εντοπίζει τον διακομιστή, εμφανίζει τα εργαλεία με ντετερμινιστική σειρά και καλεί κάθε εργαλείο.
Η διαίρεση με το μηδέν είναι σφάλμα εργαλείου (`isError: true`), όχι επιτυχημένο αποτέλεσμα κειμένου.

Προετοιμάστε το CLI του Inspector 2.18.0, μεταγλωττισμένο από τον πηγαίο κώδικα, χρησιμοποιώντας τις
[οδηγίες για τον πρώτο διακομιστή](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Για να επιθεωρήσετε μια κλήση εργαλείου, εκτελέστε σε σύγχρονη λειτουργία πρωτοκόλλου:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Στο PowerShell, χρησιμοποιήστε `$env:INSPECTOR_CLI` αντί για `"$INSPECTOR_CLI"` και
αντικαταστήστε το τελικό `\` με ένα backtick.
Το αποτέλεσμα της πρόσθεσης θα πρέπει να περιέχει `5`.

## Τι μάθατε

Εκθέστε πολλαπλά εργαλεία με τυποποιημένες παραμέτρους μέσω stdio και αναφέρετε ρητά τα σφάλματα υπολογισμού.

## Ελέγξτε την κατανόησή σας

Τι συμβαίνει όταν ο διαιρέτης είναι μηδέν; Το εργαλείο επιστρέφει ένα αποτέλεσμα σφάλματος.

## Αντιμετώπιση προβλημάτων

Αν ο διακομιστής δεν μεταγλωττίζεται, ελέγξτε ότι είναι εγκατεστημένα τα Rust και Cargo και ότι
εκτελέσατε την εντολή μεταγλώττισης σε αυτόν τον κατάλογο.

## Σύνοψη

Ο τοπικός διακομιστής εκθέτει εργαλεία αριθμητικών πράξεων και απορρίπτει τη διαίρεση με το μηδέν.

## Επόμενα βήματα

Συνεχίστε με [τον πρώτο σας πελάτη](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->