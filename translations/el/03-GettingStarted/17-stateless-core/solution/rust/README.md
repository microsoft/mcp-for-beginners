# Πυρήνας χωρίς κατάσταση σε Rust

> Αυτό το μάθημα στοχεύει στην [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Μάθετε την ανακάλυψη, τα μεταδεδομένα ανά κλήση, τους ρητούς χειριστές και την εξουσιοδότηση μεταξύ αντιγράφων
με το επίσημο SDK Rust (`rmcp`). Διαβάστε το
[μάθημα και την προειδοποίηση για ταυτότητα μόνο τοπικής εμβέλειας](../../README.md) πριν εκτελέσετε τη λειτουργία HTTP
λειτουργία. Αυτή η υλοποίηση έχει τα ίδια εργαλεία, συμπεριφορά στο wire και δοκιμές με τις εκδόσεις Python,
TypeScript και C# λύσεις.

## Προαπαιτούμενα και ρύθμιση

Χρησιμοποιήστε Rust 1.100.1 (έκδοση 2024, `rust-version = "1.100"`). Το crate κλειδώνει την έκδοση
`rmcp = "=3.12.1"`; `Cargo.lock` είναι δεσμευμένο στο αποθετήριο, γι’ αυτό να περνάτε πάντα το `--locked`. Σε
αυτόν τον κατάλογο:

```powershell
cargo build --locked
```

Κάντε build πριν εκτελέσετε τον πελάτη: εκκινεί το αδελφό `server` δυαδικό αρχείο από
τον ίδιο `target` φάκελο. Η Python 3.13.17 με `mcp==2.3.0` χρειάζεται μόνο για
τις κοινόχρηστες δοκιμές πρωτοκόλλου στο [Επαλήθευση](#verify).

## Εκτέλεση

```powershell
cargo run --locked --quiet --bin client
```

Αναμενόμενη έξοδος:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Για HTTP, αφήστε αυτόν τον διακομιστή σε λειτουργία. Εκτυπώνει
`{"url":"http://127.0.0.1:8017/mcp"}`· περάστε `--port 0` για μια εφήμερη θύρα.

```powershell
cargo run --locked --quiet --bin server -- --http
```

Σε άλλο τερματικό:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Αναμένετε τις ίδιες γραμμές, εκτός από το ότι `Created on A; continued on B` (η σειρά μπορεί να είναι
αντίστροφη). Διακόψτε τον διακομιστή με Ctrl+C.

## Επαλήθευση

Εκτελέστε τα παρακάτω από αυτόν τον φάκελο αφού `cargo build --locked`. Σε macOS ή Linux,
χρησιμοποιήστε `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

Αναμένετε `4 passed` (δοκιμές μονάδας) και `2 passed` (`tests/wire.rs`) από το Cargo, πέντε
επιτυχείς δοκιμές πρωτοκόλλου, μία επιτυχή δοκιμή μεταγραφής (εννέα βήματα wire), και δύο
καταχωρισμένα εργαλεία. Το `tools/call` αποτέλεσμα περιέχει ένα `basket_id` και
`"replica": "stdio"`.

Ορίστε τα harness Python να χρησιμοποιούν το δυαδικό αρχείο που δημιουργήθηκε, όχι το `cargo run`. Κάθε harness
περιμένει 15 δευτερόλεπτα για κάθε απάντηση, και μια ψυχρή `cargo run` μεταγλώττιση συνυπολογίζεται σε
αυτό το χρονικό όριο.

## Τι κάνει και τι δεν κάνει εδώ το rmcp

Το rmcp 3.12.1 παρέχει, χωρίς πρόσθετο κώδικα σε αυτό το δείγμα:

- `server/discover` και ελέγχους `_meta` ανά αίτημα. Μια μη υποστηριζόμενη έκδοση
  επιστρέφει `-32022`· αν λείπουν μεταδεδομένα, επιστρέφονται `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`πεδία cache-hint και `Mcp-Method`/`Mcp-Name`
  επικύρωση κεφαλίδων (`-32020`).
- τον κύκλο ζωής του πελάτη, τα μεταδεδομένα ανά αίτημα, τους γύρους MRTR στο
  `RunningService::call_tool`και τις τυπικές κεφαλίδες HTTP.
- Το Loopback `Host` και οι `Origin` έλεγχοι· γίνονται δεκτές μόνο `localhost` οι `127.0.0.1` προελεύσεις
  που χρησιμοποιούν HTTP.

Αυτό το δείγμα υλοποιεί:

- **Σειρά εργαλείων.** `ToolRouter::list_all()` ταξινομεί τα εργαλεία κατά όνομα
  (`handler/server/router/tool.rs`), επομένως το `list_tools` γράφεται χειροκίνητα ώστε να διατηρείται το
  `create_basket` πριν από το `add_document`. Ορίζει τα `ttlMs: 0` και
  `cacheScope: "private"`.
- **Το σκόπιμο `1900-01-01` probe.** Μέσω STDIO, ο πελάτης παρακάμπτει το
  `_meta` για ένα αίτημα με το `PeerRequestOptions::with_meta`. Μέσω HTTP,
  στέλνει ένα ακατέργαστο POST: το transport του SDK προσθέτει `Mcp-Method` μόνο για
  το 2026-07-28 ή νεότερη έκδοση (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Ταυτότητα, αντίγραφα και η πύλη.** Το middleware axum επιβάλλει τα
  διακριτικά εκμάθησης και δέχεται μόνο προελεύσεις loopback. Το rmcp αντιγράφει το αίτημα HTTP
  `Parts` στο περιβάλλον του αιτήματος, μέσω του οποίου ο χειριστής διαβάζει τον καλούντα.
  Τα δύο αντίγραφα και η πύλη round-robin χρησιμοποιούν axum, όχι rmcp.
- **Χειριστές.** Το store, οι τυχαίοι χειριστές των 24 byte, η λήξη μετά από πέντε λεπτά και το
  όριο των 100 καλαθιών βρίσκονται στο `Store`και είναι κοινόχρηστα μέσω ενός `Arc`.

Αυτό το δείγμα δεν εκθέτει πόρους, επομένως δεν ελέγχει αν το `resources/read`
επιστρέφει `-32602` για πόρο που λείπει. Επίσης, δεν δοκιμάζει αποτελέσματα
`input_required` MRTR, `subscriptions/listen`την επέκταση Tasks ή το
έχει τύπους για όλα αυτά, αλλά το μάθημα δεν τα επαληθεύει.

### Σημειώσεις για την αλυσίδα εργαλείων Windows GNU

Επικυρώσαμε με `x86_64-pc-windows-gnu`, επειδή η αλυσίδα εργαλείων MSVC απαιτεί τα
Visual Studio Build Tools. Με την αλυσίδα εργαλείων GNU:

- Η `windows-link` εξάρτηση απαιτεί `dlltool`, το οποίο απαιτεί έναν assembler
  (`as.exe`) που δεν περιλαμβάνεται στην αλυσίδα εργαλείων GNU του Rust. Το
  `dlltool` της αλυσίδας εργαλείων εκτελείται `as` από τον δικό του φάκελο, όχι από το `PATH`, γι’ αυτό αντιγράψτε τα
  binutils του MinGW-w64 `as.exe` (και τα DLL δίπλα του) στο
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Σε μια νέα εκτέλεση
  που τοποθέτησε `as.exe` μόνο στο `PATH` απέτυχε με `CreateProcess`.
- Το MinGW `dlltool` αποτυγχάνει σε διαδρομές με μήκος πάνω από 260 χαρακτήρες. Αν το build
  αναφέρει `Can't open def file`, ορίστε ένα σύντομο `CARGO_TARGET_DIR`, όπως
  `C:\t`. Τα δυαδικά αρχεία βρίσκονται τότε εκεί αντί για το `target\debug`.

Αυτά τα βήματα ισχύουν μόνο για την αλυσίδα εργαλείων Windows GNU. Τα build για Linux, macOS και MSVC
δεν εκτελέστηκαν για αυτό το δείγμα.

## Διαφορές μετάβασης

Αυτές είναι οι αλλαγές από έναν διακομιστή και πελάτη rmcp 2.x της εποχής 2025-11-25 σε αυτό το δείγμα
2026-07-28. Το rmcp 3.0.0 ήταν η πρώτη έκδοση με υποστήριξη για το 2026-07-28.

- **Εκκίνηση πελάτη.** Στο rmcp 2.x, το `client_config.serve(transport)` εκτελείται
  `initialize`, και έπειτα `notifications/initialized`. Αυτός ο πελάτης καλεί το
  `serve_with_lifecycle` με
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Στέλνει το `server/discover` και επιλέγει την πρώτη προτιμώμενη έκδοση που αναφέρει ο
  διακομιστής.
- **Χειραψία.** Μια συνεδρία 2025-11-25 διαπραγματεύεται μία φορά. Το 2026-07-28 δεν έχει
  χειραψία. Αυτός ο διακομιστής αναφέρει μόνο το 2026-07-28, επομένως το rmcp απορρίπτει ένα παλαιού τύπου
  `initialize` με `-32022`.
- **Μεταδεδομένα αιτήματος.** Στο 2025-11-25, η συνεδρία μεταφέρει την έκδοση και τις
  δυνατότητες. Τώρα κάθε αίτημα μεταφέρει `_meta` μαζί με την έκδοση πρωτοκόλλου, τα
  στοιχεία του πελάτη και τις δυνατότητές του. Ο διακομιστής απορρίπτει μια μη υποστηριζόμενη
  έκδοση (`-32022`) ή πεδία που λείπουν (`-32602`).
- **HTTP.** Οι διακομιστές 2025-11-25 χρησιμοποιούν το `Mcp-Session-Id`, μια ροή GET και το
  `with_stateful_mode`. Αυτός ο διακομιστής δεν στέλνει κεφαλίδα συνεδρίας. Χρησιμοποιεί το
  `with_legacy_session_mode(false)` (μετονομασμένο από το `with_stateful_mode`) και το
  `with_stateless_protocol_metadata_required(true)`.
- **Κατάσταση διακομιστή.** Η κατάσταση του χειριστή διατηρούνταν παλαιότερα για μία συνεδρία. Μέσω HTTP, το rmcp
  δημιουργεί πλέον έναν νέο χειριστή για κάθε αίτημα, επομένως το store καλαθιών βρίσκεται εκτός
  του.
- **Αποτελέσματα εργαλείων.** `call_tool` παλαιότερα επέστρεφαν `CallToolResult`. Τώρα
  επιστρέφει το αποτέλεσμα με υποστήριξη MRTR `CallToolResponse`; `.into()` μετατρέπει ένα
  `CallToolResult`.
- **Πολιτική έκδοσης.** Η έκδοση παλαιότερα ήταν έμμεση. Τώρα τα
  `supported_protocol_versions()` και `get_info().with_protocol_version(...)`
  δηλώνουν το 2026-07-28. Ο πελάτης χρησιμοποιεί το `Discover`, όχι το `Auto`, επομένως ένας παλαιού τύπου ομότιμος
  προκαλεί σφάλμα, όχι σιωπηρή υποβάθμιση.

Για το πώς τα `Discover` και τα `Auto` επιλέγουν πρωτόκολλο, δείτε την
[κάρτα μετάβασης Rust](../../../20-migrate-legacy-peer/cards/rust.md). Για να
συγκρίνετε μόνοι σας τις λειτουργίες, εκτελέστε το `lifecycle` παράδειγμα με έναν ομότιμο:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Αναμένετε `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Οι
λειτουργίες είναι `initialize`, `discover`, `auto`, και `auto-pinned`. Για έναν ομότιμο HTTP,
περάστε το `http <url>` αντί για μια εντολή.

Πηγές:

- [σημειώσεις έκδοσης rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  και τον [οδηγό μετάβασης RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [έκδοση rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  και το [αρχείο αλλαγών](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- της προδιαγραφής [αρχείο αλλαγών](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [κύκλου ζωής](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  και [transport Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->