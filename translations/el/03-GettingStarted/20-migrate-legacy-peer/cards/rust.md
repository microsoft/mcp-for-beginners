# Κάρτα μετάβασης Rust

> Αυτό το μάθημα αφορά την [Προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Χρησιμοποιήστε αυτήν την κάρτα για να μεταφέρετε έναν ομότιμο Rust MCP από την αναθεώρηση 2025-11-25 στην
2026-07-28 με το επίσημο SDK, `rmcp` 3.12.1. Καλύπτει τον τρόπο με τον οποίο ένας πελάτης
επιλέγει μια αναθεώρηση, τους τύπους αποκρίσεων που λαμβάνουν υπόψη το MRTR και το πού βρίσκεται η κατάσταση του διακομιστή.
Δεν περιλαμβάνει ασκήσεις επεκτάσεων.

Οι σύνδεσμοι πηγαίου κώδικα οδηγούν στην
[`rmcp-v3.12.1` ετικέτα](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Οι διαδρομές είναι σχετικές με `crates/rmcp/src`.

## Επιλογή σημείου εισόδου

- **Πελάτης.** `ServiceExt::serve` εξακολουθεί να εκτελεί το παλαιό `initialize`
  χειραψίας (`service/client.rs`, γραμμή 746). Για να χρησιμοποιήσετε την έκδοση 2026-07-28, καλέστε
  `ClientServiceExt::serve_with_lifecycle` (γραμμή 768) με ένα
  `ClientLifecycleMode` (γραμμές 749–762). Οι
  [σημειώσεις έκδοσης rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  αναφέρουν ότι οι πελάτες «επιλέγουν ρητά αυτόν τον κύκλο ζωής με `serve_with_lifecycle` και
  `ClientLifecycleMode::Discover` ή `Auto`".
- **Διακομιστής.** Επιστρέψτε τις εκδόσεις που υποστηρίζετε από
  `ServerHandler::supported_protocol_versions`. Αν η λίστα δεν περιέχει έκδοση
  στη χειραψία, το rmcp απορρίπτει `initialize` με `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, γραμμές 478–505). Μέσω
  HTTP, χρησιμοποιήστε `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (μετονομάστηκε από `with_stateful_mode` στο
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Πώς τα Discover και Auto επιλέγουν αναθεώρηση

Και οι δύο λειτουργίες στέλνουν πρώτα το `server/discover` μέσω του `discover_startup`
(`service/client.rs`, γραμμές 1070–1190):

- Το `_meta` του αιτήματος ονομάζει κάθε καταχώριση του `preferred_versions` διαδοχικά.
  Η έκδοση στο `ClientConfig::with_protocol_version` δεν χρησιμοποιείται εδώ.
- Σε ένα `DiscoverResult`, το rmcp επιλέγει την πρώτη προτιμώμενη έκδοση που αναφέρει ο
  διακομιστής (`select_protocol_version`, γραμμή 326). Αν δεν υπάρχει αντιστοιχία,
  επιστρέφει `NoCompatibleProtocolVersion` (γραμμή 1126). Ένα κενό
  `preferred_versions` επιστρέφει `NoPreferredProtocolVersion` (γραμμή 1083).
- Σε `-32022`, το rmcp δοκιμάζει ξανά με την επόμενη προτιμώμενη έκδοση που αναφέρει το
  `data.supported` σφάλμα ή επιστρέφει `NoCompatibleProtocolVersion`
  (γραμμή 1169).
- Μια επιτυχία που δεν είναι `DiscoverResult`, όπως το `{}`, επιστρέφει
  `ExpectedInitResult` (γραμμή 1143). Καμία από τις δύο λειτουργίες δεν κάνει υποχώρηση σε παλαιότερη έκδοση.
- Οποιοδήποτε άλλο συσχετισμένο σφάλμα JSON-RPC χαρακτηρίζει τον ομότιμο ως παλαιού τύπου (γραμμή 1187),
  εκτός από τα `-32021` και `-32020`, που αποτελούν σύγχρονες απορρίψεις
  (`is_modern_rejection_code`, γραμμή 973). Τα σφάλματα μεταφοράς επιστρέφονται και δεν
  αντιμετωπίζονται ως παλαιού τύπου.
- Μέσω Streamable HTTP, μια απάντηση 4xx στο `server/discover` μετατρέπεται σε συσχετισμένο
  σφάλμα JSON-RPC. Το rmcp διατηρεί το ίδιο το σφάλμα του διακομιστή ή δημιουργεί `-32600`
  για κενό σώμα ή σώμα απλού κειμένου. Οι κωδικοί 401 και 403 παραμένουν σφάλματα μεταφοράς
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  γραμμές 412–454).

Οι λειτουργίες διαφέρουν μόνο ως προς το τι συμβαίνει στη συνέχεια (`service/client.rs`,
γραμμές 886–964):

- **`Initialize`** δεν στέλνει ποτέ `server/discover`. Εκτελεί τη `initialize`
  χειραψία με την `ClientConfig` έκδοση.
- **`Discover { preferred_versions }`** επιστρέφει το σφάλμα ενός ομότιμου παλαιού τύπου:
  «Η λειτουργία Discover δεν κάνει υποχώρηση σε παλαιότερη έκδοση» (γραμμή 902). Δεν έχει ενσωματωμένο χρονικό όριο,
  οπότε συνεχίζει να περιμένει αν ο ομότιμος δεν απαντήσει.
- **`Auto { preferred_versions, legacy_version }`** εκτελείται `initialize` μετά από μια
  απάντηση παλαιού τύπου. Αν αποτύχει, επιστρέφει `LegacyFallbackFailed` και τα δύο
  σφάλματα (γραμμές 924–937). Επίσης κάνει υποχώρηση αν ο ομότιμος δεν απαντήσει εντός
  10 δευτερολέπτων (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, γραμμή 764), και στη συνέχεια αγνοεί μια
  καθυστερημένη απάντηση Discover (γραμμές 939–951). Η υποχώρηση `initialize` χρησιμοποιεί
  `legacy_version` αν είναι `Some`, αλλιώς την `ClientConfig` έκδοση
  (γραμμές 926–928 και 941–943).

Η `ClientConfig` έκδοση έχει ως προεπιλογή την `ProtocolVersion::LATEST`, η οποία είναι
2026-07-28 (`model.rs`, γραμμές 156–159 και 176). Αυτή η αναθεώρηση δεν διαθέτει
χειραψία, επομένως μια μη καρφιτσωμένη `Auto` υποχώρηση στέλνει `initialize` με
`"protocolVersion": "2026-07-28"`. Καρφιτσώστε την με
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, γραμμή 201). Το χρονικό όριο των 10 δευτερολέπτων δεν μπορεί να ρυθμιστεί μέσω του
`serve_with_lifecycle` (γραμμή 862).

### Μέτρηση επιλογής

Εκτελέσαμε κάθε λειτουργία έναντι των παγωμένων ομότιμων του μαθήματος, χρησιμοποιώντας το `lifecycle`
παράδειγμα στην
[λύση του πυρήνα Rust χωρίς κατάσταση](../../17-stateless-core/solution/rust/README.md).
Οι πρώτες πέντε γραμμές χρησιμοποιούν `legacy_peer.py --discover-error <reply>`. Οι γραμμές HTTP
χρησιμοποιούν `http_peer.py --discover-status <status>`. Μια ημερομηνία είναι η αναθεώρηση που
αναφέρθηκε· οτιδήποτε άλλο είναι το σφάλμα `peer_info().protocol_version` εκκίνησης.
έδωσε το ίδιο αποτέλεσμα με και χωρίς καρφιτσωμένο `Auto` ομότιμο.
`legacy_version`.

| Απάντηση ομότιμου | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | Κανένα αποτέλεσμα μετά από 20 s | 2025-11-25 μετά από 10 s |
| HTTP 400, κενό σώμα | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| διακομιστής Rust 17 | `-32022` | 2026-07-28 | 2026-07-28 |

Το καρφίτσωμα έχει σημασία στην επικοινωνία, όχι σε αυτόν τον πίνακα. Κατά την υποχώρηση, το μη καρφιτσωμένο `Auto`
στέλνει `initialize` με `"protocolVersion": "2026-07-28"`, ενώ το καρφιτσωμένο `Auto`
στέλνει 2025-11-25.

Τι σημαίνει αυτό για τον πελάτη σας:

- `Auto` υποβαθμίζει την έκδοση με οποιοδήποτε σφάλμα που μοιάζει παλαιού τύπου, συμπεριλαμβανομένων των `-32602` και
  `-32000`, καθώς και όταν ο ομότιμος καθυστερεί. Μετά την εκκίνηση, ελέγξτε το
  `peer_info().protocol_version` και καταγράψτε ή απορρίψτε την υποβάθμιση.
- `Auto` δεν υποβαθμίζει την έκδοση σε HTTP 401 ή 403, επομένως μια πύλη ελέγχου ταυτότητας δεν μπορεί να το αναγκάσει
  να χρησιμοποιήσει την παλαιού τύπου χειραψία.
- `Discover` δεν υποβαθμίζει ποτέ την έκδοση, αλλά δεν διακόπτει την αναμονή αν ο ομότιμος δεν απαντήσει.
  Τυλίξτε το `serve_with_lifecycle` σε `tokio::time::timeout`.
- Ένας `Initialize` πελάτης δεν μπορεί να συνδεθεί σε διακομιστή που υποστηρίζει μόνο την έκδοση 2026-07-28.

## Ο υπάρχων πελάτης HTTP Rust χρησιμοποιεί Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
στο μάθημα 06 καλεί `serve_with_lifecycle` με
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
μέσω `StreamableHttpClientTransport` (γραμμές 20–27). Εκτυπώνει την επιλεγμένη
αναθεώρηση από το `peer_info()` (γραμμές 32 και 40). Η κλήση του
`with_protocol_version(V_2026_07_28)` δεν (γραμμές 14–18) επηρεάζει την επιλογή Discover.
Επειδή δεν διαθέτει εναλλακτική υποχώρηση, αποτυγχάνει με κάθε ομότιμο παλαιού τύπου. Με το

εμφανίζεται
`http_peer.py`και τερματίζει με `-32600` για κενό 400, `AuthRequired` για
401 και `InsufficientScope` για 403. Η δοκιμή smoke ελέγχει ότι τα αιτήματα
είναι `server/discover`, `tools/list`και στη συνέχεια `tools/call`, με
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, ανά αίτημα `_meta`, και χωρίς
`Mcp-Session-Id`.

## Τύποι αποκρίσεων που λαμβάνουν υπόψη το MRTR

- **Διακομιστής.** `ServerHandler::call_tool` επιστρέφει `CallToolResponse`, όχι
  `CallToolResult` (`handler/server.rs`, γραμμή 639). `get_prompt` και
  `read_resource` επιστρέφουν `GetPromptResponse` και `ReadResourceResponse`
  (γραμμές 511 και 553). `CallToolResponse` είναι `Complete`, `InputRequired`, ή
  `Task` (`model/mrtr.rs`, γραμμές 105–113), και `CallToolResult` μετατρέπει με
  `.into()` (γραμμή 115). Το rmcp στέλνει `input_required` μόνο σε ομότιμους 2026-07-28
  (`handler/server.rs`, γραμμές 86–113).
- **Πελάτης.** `RunningService::call_tool` απαντά σε `input_required` γύρους
  μέσω του `ClientHandler`, έως `DEFAULT_MRTR_MAX_ROUNDS` (10), και
  επιστρέφει ένα τελικό `CallToolResult` (`service/client.rs`, γραμμή 2417·
  `model/mrtr.rs`, γραμμή 53). `Peer::call_tool` στέλνει έναν γύρο και αντιμετωπίζει μια απόκριση
  MRTR ή εργασίας ως μη αναμενόμενη (γραμμή 1832). Για να εξετάσετε την ακατέργαστη απάντηση, χρησιμοποιήστε
  `call_tool_once` (γραμμή 1583).

Ο διακομιστής του μαθήματος 17 επιστρέφει μόνο `Complete` αποτελέσματα. Δεν ασκεί τα
`InputRequired` ή `Task`.

## Διατηρήστε την κατάσταση έξω από τον χειριστή ανά αίτημα

Οι σημειώσεις έκδοσης rmcp-v3.0.0 αναφέρουν: «Το RMCP δημιουργεί νέο χειριστή για κάθε
αίτημα, επομένως η μόνιμη κατάσταση πρέπει να βρίσκεται εκτός του χειριστή». Τα
`StreamableHttpServerConfig` έγγραφα προσθέτουν ότι τα αιτήματα 2026-07-28 «εξυπηρετούνται πάντοτε
χωρίς κατάσταση», ανεξάρτητα από τη ρύθμιση παλαιού τύπου της συνεδρίας
(`transport/streamable_http_server/tower.rs`, γραμμές 227–230).

Ο διακομιστής του μαθήματος 17 αποθηκεύει τα καλάθια του σε ένα `Store` (και ένα
`Arc<Mutex<HashMap>>`) και το αντιγράφει σε κάθε χειριστή στο εργοστάσιο υπηρεσιών
(`replica_app` στο
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Κάθε χειριστής είναι δεσμευμένος στον καλούντα που τον δημιούργησε, επομένως ένας πελάτης που μετακινείται
μεταξύ αντιγράφων διατηρεί το καλάθι του και οι άλλοι καλούντες δεν μπορούν να το χρησιμοποιήσουν.

## Επίπεδο και επεκτάσεις

Το Rust είναι Tier 1 στη [λίστα SDK](https://modelcontextprotocol.io/docs/sdk).
Η [σελίδα επιπέδων SDK](https://modelcontextprotocol.io/community/sdk-tiers)
αναφέρει ότι τα SDK Tier 1 «υλοποιούν κάθε μη πειραματική δυνατότητα» και ότι οι
«επεκτάσεις πρωτοκόλλου (όπως τα Tasks και MCP Apps) δεν απαιτούνται για κανένα
επίπεδο». Το rmcp 3.12.1 διαθέτει τύπους για την `io.modelcontextprotocol/tasks`
επέκταση, αλλά αυτό το μάθημα δεν τις δοκιμάζει. Μην ισχυρίζεστε ότι το Rust υποστηρίζει επεκτάσεις
με βάση αυτήν την κάρτα.

## Εκτέλεση της άσκησης με παλαιό ομότιμο

Η [άσκηση Rust με παλαιό ομότιμο](../solution/rust/README.md) εκτελεί τις δοκιμές του μαθήματος για
παλαιό ομότιμο/και σύγχρονο ομότιμο έναντι των παγωμένων ομότιμων Python. Από
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`, εκτελέστε το
`cargo test --locked` και αναμένετε 13 επιτυχείς δοκιμές σε τέσσερα δυαδικά αρχεία.

Οι δοκιμές επιβεβαιώνουν τον μετρημένο πίνακα επιλογής και προσθέτουν ότι:

- **`Discover`** επιστρέφει το σφάλμα του ομότιμου παλαιού τύπου αφού στείλει μόνο
  `server/discover`, επομένως δεν υποβαθμίζει ποτέ σιωπηρά την έκδοση.
- **`Auto`** στέλνει `initialize` και επιλέγει την 2025-11-25 για `-32601`,
  `-32602`, `-32000`, ένα κενό HTTP 400 και 10 δευτερόλεπτα σιωπής. Επίσης
  επιστρέφει ως εφεδρική επιλογή στο `-32010` από τη διερεύνηση. Απέναντι σε έναν αυστηρό σύγχρονο ομότιμο, αυτό
  καταλήγει σε `LegacyFallbackFailed` με και τα δύο σφάλματα.
- Αφού `Auto` επιστρέψει σε εφεδρική λειτουργία, `initialize` δεν έχει χρονικό όριο, οπότε περικλείστε την εκκίνηση σε
  `tokio::time::timeout` και στις δύο λειτουργίες.
- το rmcp δεν επικυρώνει `structuredContent` σε σχέση με `outputSchema` στο
  πελάτη, επομένως η `try_tool` άσκηση το κάνει.

## Εκτελέστε τον έλεγχο ισοτιμίας

Χρησιμοποιήστε τα Rust 1.100.1 και Python 3.13.17 με `mcp==2.3.0`. Από
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Αναμένεται:

- **Cargo:** `4 passed` (δοκιμές μονάδας) και `2 passed` (`tests/wire.rs`).
- **Δοκιμή πρωτοκόλλου:** `Ran 5 tests` και `OK`.
- **Δοκιμή καταγραφής:** `Ran 1 test` και `OK`. Η δοκιμή αναπαράγει και τα εννέα βήματα
  της κοινής καταγραφής επικοινωνίας.

Για να αναπαραγάγετε μια γραμμή του πίνακα επιλογών, εκτελέστε το `lifecycle` παράδειγμα με μια
λειτουργία (`initialize`, `discover`, `auto`, ή `auto-pinned`) και έναν ομότιμο:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Αναμένεται `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Με
`discover`, αναμένετε `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` και κωδικό εξόδου 1. Οι χρόνοι διαφέρουν.

Για έναν ομότιμο HTTP, εκκινήστε `http_peer.py` σε ένα τερματικό. Εκτυπώνει
`Serving http://127.0.0.1:<port>/mcp`. Σε ένα δεύτερο τερματικό, δώστε αυτό το URL:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Για να εκτελέσετε τη δοκιμή καπνού του client του μαθήματος 06, από
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Αναμένεται `1 passed` από `tests/smoke.rs`.

Αυτοί οι έλεγχοι καλύπτουν την ανακάλυψη, το περίβλημα κάθε αιτήματος και τα σφάλματα έκδοσης,
υποδείξεις προσωρινής αποθήκευσης με σταθερή σειρά εργαλείων, μια λαβή συνδεδεμένη με τον καλούντα σε δύο
αντίγραφα και την επιλογή κύκλου ζωής έναντι παγωμένων ομότιμων. Δεν καλύπτουν
MRTR `input_required` γύρους, `subscriptions/listen`, πόρους ή οποιαδήποτε
επέκταση.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->