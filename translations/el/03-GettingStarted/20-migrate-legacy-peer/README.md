# Μετεγκαταστήστε έναν ομότιμο κόμβο του Νοεμβρίου και αποδείξτε ποιο πρωτόκολλο εκτελέστηκε

> Αυτό το μάθημα αφορά την [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Η αναβάθμιση ενός SDK δεν σας λέει ποιο πρωτόκολλο χρησιμοποιεί η σύνδεσή σας. Ένας
πελάτης που έχει δημιουργηθεί για την έκδοση 2026-07-28 μπορεί και πάλι να επικοινωνεί με την έκδοση 2025-11-25 σε έναν παλιό
διακομιστή, χωρίς να προκύψει κανένα σφάλμα. Σε αυτό το εργαστήριο, ελέγχετε παλιούς και νέους ομότιμους κόμβους, κάνετε υποβάθμιση
στην αναθεώρηση του Νοεμβρίου μόνο όταν την έχετε επιτρέψει και καταγράφετε ένα ίχνος στο καλώδιο
που αποδεικνύει ποια αναθεώρηση εκτελέστηκε.

Σκεφτείτε το σαν ένα τηλεφώνημα που ξεκινά ρωτώντας: «Μιλάτε τη νέα
διάλεκτο;» Αν απαντήσουν σε αυτήν, συνεχίζετε. Αν πουν «Ναι, αλλά μόνο
αυτές τις εκδόσεις», επιλέγετε μία από αυτές και συνεχίζετε στη νέα διάλεκτο. Αν
μπερδευτούν ή δεν απαντήσουν, μεταβαίνετε στην παλιά διάλεκτο, αλλά μόνο αν
έχετε άδεια. Και αν πουν «Δεν επιτρέπεται να καλέσετε αυτόν τον αριθμό», δεν
αλλάζετε διάλεκτο. Πηγαίνετε και ζητάτε άδεια.

## Στόχοι μάθησης

- Συγκρίνετε στο καλώδιο μια σύνδεση 2025-11-25 με μια σύνδεση 2026-07-28.
- Διερευνήστε με `server/discover` και χειριστείτε κάθε έκβαση που ορίζει η προδιαγραφή.
- Δημιουργήστε έναν πελάτη που απαιτεί την έκδοση 2026-07-28 και αποτυγχάνει εμφανώς αντί να κάνει υποβάθμιση.
- Κρατήστε τα σφάλματα δικαιωμάτων εκτός της λογικής υποβάθμισης.
- Αναφέρετε μια μη υποστηριζόμενη δυνατότητα διαφορετικά από μια αποτυχημένη.
- Βρείτε τις διαφορές μετεγκατάστασης για Python, TypeScript, C#, Java και Rust και
  ελέγξτε καθεμία με βάση ένα κοινό απομαγνητοφωνημένο ίχνος επικοινωνίας.

## Προαπαιτούμενα

Ολοκληρώστε πρώτα το [αιτήματα χωρίς κατάσταση και ρητά αναγνωριστικά χειρισμού](../17-stateless-core/README.md)
. Εισάγει τα `server/discover`, ανά αίτημα `_meta`και το κοινό
απομαγνητοφωνημένο ίχνος επικοινωνίας που επαναχρησιμοποιεί αυτό το εργαστήριο.

| Γλώσσα | Περιβάλλον εκτέλεσης | Καρφιτσωμένη έκδοση SDK | Οδηγίες |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Λύση Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Λύση TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [Λύση C# λύση](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Λύση Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Λύση Java](solution/java/README.md) |

Το εργαστήριο λειτουργεί εκτός σύνδεσης. Κάθε ομότιμος κόμβος είναι μια τοπική διεργασία, και δεν απαιτούνται πόροι cloud ή
διαπιστευτήρια. Η κύρια διαδρομή είναι η Python, ενώ οι παγωμένοι ομότιμοι κόμβοι Python
στο [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) εξυπηρετούν όλες τις γλώσσες. Οι λύσεις TypeScript,
C#, Rust και Java οδηγούν τους ίδιους ομότιμους κόμβους με το δικό τους SDK και
καταγράφουν το δικό τους ίχνος. Το Java SDK 2.2.0 δεν διαθέτει αυτόματη εναλλακτική υποχώρηση, επομένως η λύση Java
κάνει την υποβάθμιση ρητή επιλογή. Κάθε γλώσσα έχει επίσης μια
[κάρτα μετεγκατάστασης](#language-deltas). Η Go είναι μόνο σημείωση αναφοράς.

## Τι άλλαξε μεταξύ των αναθεωρήσεων

Το [αρχείο αλλαγών 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
καταργεί την `initialize` χειραψία και τις συνεδρίες (SEP-2575, SEP-2567). Αυτές οι
γραμμές είναι οι αλλαγές που μπορείτε να δείτε στο καλώδιο:

| | 2025-11-25 (πριν) | 2026-07-28 (μετά) |
| --- | --- | --- |
| Έναρξη | `initialize`, έπειτα `notifications/initialized` | Προαιρετική `server/discover` διερεύνηση |
| Πού βρίσκεται η έκδοση | Στη χειραψία, μία φορά ανά σύνδεση | Στο `_meta` σε κάθε αίτημα |
| Ταυτότητα διακομιστή | `serverInfo` στο `initialize` αποτέλεσμα | `io.modelcontextprotocol/serverInfo` στο αποτέλεσμα `_meta` |
| Κατάσταση | Μία συνεδρία ανά σύνδεση (`Mcp-Session-Id` στο HTTP) | Καμία· κάθε αίτημα είναι ανεξάρτητο ([κύκλος ζωής](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Αποτελέσματα | Απλά αντικείμενα αποτελεσμάτων | Περιλαμβάνει `resultType`, όπως το `"complete"` (SEP-2322)· τα αποτελέσματα λίστας περιλαμβάνουν επίσης `ttlMs` και το `cacheScope` (SEP-2549) |
| Ασυμφωνία έκδοσης | Ο διακομιστής επιλέγει μια έκδοση στην απάντησή του | `-32022` `UnsupportedProtocolVersionError` με `data.supported` ([έκδοση](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Στην Python, η αλλαγή του διακομιστή είναι μικρή. `MCPServer` αντικαθιστά το `FastMCP`, και η
ίδια διεργασία εξακολουθεί να δέχεται τη χειραψία ενός παλιού πελάτη. Γι' αυτό ένας διακομιστής,
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), παρήγαγε και τα ίχνη πριν
και μετά παρακάτω:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Η αλλαγή του πελάτη είναι το σημείο όπου κρύβονται οι υποβαθμίσεις. Τα επίπεδα που κατασκευάζονται χειροκίνητα εξακολουθούν να μιλούν
2025-11-25 στο SDK 2.3.0. `Client` διερευνά από προεπιλογή:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Η [κάρτα Python](cards/python.md) περιλαμβάνει το πλήρες πριν και μετά, μαζί με τον
πίνακα λειτουργιών και τα καταγεγραμμένα ίχνη.

## Διαβάστε το καλώδιο: πριν, μετά και εναλλακτική υποχώρηση

Αυτό είναι το σχολιασμένο απομαγνητοφωνημένο ίχνος του εργαστηρίου. Έχει δημιουργηθεί από τα τρία καταγεγραμμένα
ίχνη στο [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Κάθε `→` ή `←`
γραμμή είναι ένα μήνυμα JSON-RPC, σε συμπτυγμένη μορφή, με `…` όπου έχουν περικοπεί πεδία.
`→` δηλώνει πελάτη προς διακομιστή και `←` δηλώνει διακομιστή προς πελάτη.

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

Τα αρχεία ιχνών περιέχουν επίσης `event` εγγραφές όπως `probe` και `negotiated`.
Αυτές είναι σημειώσεις του πελάτη, όχι μηνύματα στο καλώδιο. `prove_revision()` τις αγνοεί
και αποφασίζει την εποχή αποκλειστικά από τα μηνύματα.

> [!TIP]
> Αυτό το απομαγνητοφωνημένο ίχνος προορίζεται για ανάγνωση. Η έκδοση που ελέγχεται από μηχανή είναι
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) στο
> βασικό μάθημα για λειτουργία χωρίς κατάσταση. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> το αναπαράγει στον διακομιστή οποιασδήποτε γλώσσας, όπως φαίνεται στο
> [Ελέγξτε κάθε γλώσσα με βάση ένα απομαγνητοφωνημένο ίχνος](#check-every-language-against-one-transcript).

## Αποφασίστε πότε θα κάνετε εναλλακτική υποχώρηση

Οι [κανόνες συμβατότητας προς τα πίσω του stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
ορίζουν ότι ένας πελάτης που υποστηρίζει και τις δύο εποχές **ΠΡΕΠΕΙ ΚΑΤΑ ΠΡΟΤΙΜΗΣΗ** να διερευνά με `server/discover`
πριν από οποιοδήποτε άλλο αίτημα. Η έκβαση καθορίζει την εποχή:

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

Η εναλλακτική υποχώρηση **ΔΕΝ ΠΡΕΠΕΙ** να εξαρτάται από έναν συγκεκριμένο κωδικό σφάλματος, επειδή οι παλαιοί
διακομιστές απαντούν σε ένα άγνωστο αίτημα πριν από το`initialize` με «σφάλματα που καθορίζονται από την υλοποίηση,
συχνά (ή `-32601` ή καθόλου» `-32602`) stdio
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Εκβάσεις stdio

| Έκβαση διερεύνησης | Απόφαση προδιαγραφής | Το `negotiate()` | SDK 2.3.0 αυτού του εργαστηρίου `mode="auto"` | Δοκιμή |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Σύγχρονος. Επιλέξτε μια έκδοση από το `supportedVersions`. | Σύγχρονος | Σύγχρονος | `test_discover_success_runs_modern` |
| (b) `-32022` με αμοιβαία υποστηριζόμενη έκδοση | Σύγχρονος. Χρησιμοποιήστε μια καταχωρισμένη έκδοση· μην κάνετε εναλλακτική υποχώρηση. | Επαναλαμβάνει μία φορά σε αυτήν την έκδοση | Επαναλαμβάνει μία φορά | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, χωρίς αμοιβαία υποστηριζόμενη έκδοση | Σύγχρονος. Μην κάνετε εναλλακτική υποχώρηση. | `NoMutualVersionError` | Προκαλεί εξαίρεση αν το `supported` περιλαμβάνει μόνο σύγχρονες εκδόσεις· διαφορετικά κάνει εναλλακτική υποχώρηση | `test_no_mutual_version_never_falls_back` |
| `-32020` ή `-32021` | Τα αναγνωρισμένα σύγχρονα σφάλματα υποδεικνύουν σύγχρονο διακομιστή | `ModernPeerError` | Κάνει εναλλακτική υποχώρηση | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, άλλο σφάλμα ή αποτέλεσμα που δεν είναι `DiscoverResult` | Παλαιός. Κάντε εναλλακτική υποχώρηση. | Κάνει εναλλακτική υποχώρηση μόνο αν επιτρέπεται | Κάνει εναλλακτική υποχώρηση | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Καμία απάντηση εντός του χρονικού ορίου | Παλαιός. Κάντε εναλλακτική υποχώρηση. | Κάνει εναλλακτική υποχώρηση μόνο αν επιτρέπεται· το χρονικό όριο μπορεί να οριστεί με έγχυση | Κάνει εναλλακτική υποχώρηση μετά από 10 δευτερόλεπτα | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Σφάλμα δικαιωμάτων (`-32010`, ένας κωδικός που καθορίζεται από την υλοποίηση και χρησιμοποιεί αυτό το εργαστήριο) | Κατά γράμμα, «οποιοδήποτε άλλο σφάλμα», άρα παλαιός | `PermissionDeniedError`· δεν κάνει ποτέ εναλλακτική υποχώρηση | Κάνει εναλλακτική υποχώρηση | `test_permission_error_on_the_probe_never_falls_back` |

Η στήλη του SDK προέρχεται από το `negotiate_auto` στο
`mcp/client/_probe.py` (L52-114). Το SDK επαναλαμβάνει το αίτημα σε περίπτωση αμοιβαία υποστηριζόμενης `-32022` (L72-77)
και στέλνει `initialize` για κάθε άλλο σφάλμα JSON-RPC (L80-81). Το χρονικό όριο της διερεύνησής του
είναι `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Η γραμμή των δικαιωμάτων είναι η μία σκόπιμη απόκλιση του εργαστηρίου από το γράμμα της
προδιαγραφής. Η σελίδα
[για την έκδοση](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
αναφέρει ότι οτιδήποτε άλλο εκτός από αναγνωρισμένο σύγχρονο σφάλμα «υποδεικνύει παλαιό
διακομιστή». Το εργαστήριο αντιμετωπίζει ένα σφάλμα δικαιωμάτων ως μη αποδεικτικό στοιχείο και
σταματά. Αυτό είναι πάντοτε επιλογή του πελάτη: ένας πελάτης μόνο για σύγχρονη έκδοση αποτυγχάνει εδώ
ούτως ή άλλως, και ένα `initialize` που αποστέλλεται χωρίς άδεια δεν λύνει το
πρόβλημα δικαιωμάτων.

### Εκβάσεις Streamable HTTP

Στο HTTP, ένας πελάτης και για τις δύο εποχές **ΜΠΟΡΕΙ** να δοκιμάσει πρώτα ένα σύγχρονο αίτημα. Σε περίπτωση
`400 Bad Request`, **ΠΡΕΠΕΙ ΚΑΤΑ ΠΡΟΤΙΜΗΣΗ** να ελέγξει το σώμα: ένα αναγνωρισμένο σύγχρονο σφάλμα
σημαίνει επανάληψη ή διόρθωση του αιτήματος, ενώ ένα κενό ή μη αναγνωρισμένο σώμα σημαίνει
εναλλακτική υποχώρηση
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Απάντηση | Αυτό το εργαστήριο | Δοκιμή |
| --- | --- | --- |
| 400 με κενό σώμα | Υποψήφιο για παλαιά έκδοση. Κάνει εναλλακτική υποχώρηση μόνο αν επιτρέπεται. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 ή 403 | `PermissionDeniedError`, ακόμη κι όταν επιτρέπεται η παλαιά έκδοση | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx ή χρονικό όριο | `PeerUnavailableError`. Μια διακοπή λειτουργίας δεν αποτελεί ένδειξη εποχής. | Καλύπτεται από τον κώδικα πολιτικής· δεν υπάρχει παγωμένος ομότιμος κόμβος |

Ο κανόνας HTTP αφορά τα `400` σώματα. Ένα `401` ή `403` προέρχεται από
[εξουσιοδότηση](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
και όχι από την έκδοση, επομένως το εργαστήριο δεν το εκλαμβάνει ποτέ ως ένδειξη εποχής. Η
πολιτική διερεύνησης του TypeScript SDK καταλήγει στο ίδιο συμπέρασμα. Το `mode="auto"` SDK 2.3.0 δεν το κάνει: μέσω HTTP,
ένα γυμνό 401 μετατρέπεται σε σφάλμα JSON-RPC και ο πελάτης κάνει υποβάθμιση.
`test_sdk_auto_mode_downgrades_on_a_bare_401` καταγράφει αυτήν τη συμπεριφορά, ώστε να
δείτε γιατί το εργαστήριο την περικλείει.

> [!IMPORTANT]
> Μια υποβάθμιση που προκαλείται από ένα διακριτικό που λείπει αποκρύπτει το πραγματικό πρόβλημα. Ο πελάτης
> συνδέεται στην έκδοση 2025-11-25 και μετά αποτυγχάνει, ή λειτουργεί με λιγότερες δυνατότητες, και
> κανείς δεν ελέγχει τα διαπιστευτήρια. Αναφέρετε τα σφάλματα δικαιωμάτων πριν εξετάσετε
> την εποχή.

## Κάντε μια σιωπηρή υποβάθμιση να αποτυγχάνει

Ο πίνακας συμβατότητας της προδιαγραφής ορίζει ότι ένας πελάτης μόνο για σύγχρονη έκδοση απέναντι σε παλαιό
διακομιστή αποτυγχάνει, και ο πελάτης **ΠΡΕΠΕΙ ΚΑΤΑ ΠΡΟΤΙΜΗΣΗ** να διερευνήσει πρώτα, ώστε να αποτύχει
ντετερμινιστικά και να «εμφανίσει στον χρήστη ένα σφάλμα με σαφείς οδηγίες για την αντιμετώπισή του»
([για την έκδοση](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Το εργαστήριο το επιβάλλει με δύο τρόπους:

1. **Κατά τη σύνδεση.** `negotiate(allow_legacy=False)` προκαλεί εξαίρεση
   `DowngradeRefusedError` όταν η διερεύνηση υποδεικνύει παλαιά έκδοση.
2. **Από το ίχνος.** `require_modern(records)` προκαλεί εξαίρεση `SilentDowngradeError`
   εκτός αν το καλώδιο δείχνει επιτυχημένο `server/discover` και κάθε μεταγενέστερο
   αίτημα περιλάμβανε `2026-07-28` στο `_meta`. Χρησιμοποιήστε το ως δικλίδα CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` καλύπτει και τα δύο.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` δείχνει
γιατί έχει σημασία η δεύτερη δικλίδα: `Client(mode="2026-07-28")` δεν στέλνει διερεύνηση, επομένως
ο παλιός ομότιμος κόμβος εκτελεί το `tools/call` πριν το SDK απορρίψει την απάντηση. Το ίχνος
δείχνει ότι η κλήση εκτελέστηκε, και το `require_modern` το επισημαίνει.

## Μη υποστηριζόμενο δεν σημαίνει αποτυχημένο

Όταν ένας ομότιμος κόμβος δεν διαφημίζει μια δυνατότητα ή δεν παραθέτει ένα εργαλείο, το εργαστήριο
αναφέρει `unsupported` και δεν στέλνει τίποτα. Ένα `failed` αποτέλεσμα σημαίνει ότι το αίτημα
στάλθηκε και κάτι πήγε στραβά: ένα σφάλμα JSON-RPC, `isError`ή ένα αποτέλεσμα που
παραβιάζει τη `outputSchema`του εργαλείου. Για τα δύο απαιτούνται διαφορετικές διορθώσεις. Το μη υποστηριζόμενο
σημαίνει ότι επιλέγετε άλλη διαδρομή. Το αποτυχημένο σημαίνει ότι διερευνάτε το πρόβλημα.

Η [προδιαγραφή εργαλείων](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
ορίζει ότι οι διακομιστές **ΠΡΕΠΕΙ** να επιστρέφουν δομημένα αποτελέσματα που συμμορφώνονται με το σχήμα εξόδου
και ότι οι πελάτες **ΣΥΝΙΣΤΑΤΑΙ** να τα επικυρώνουν. Το SDK 2.3.0 επικυρώνει στο
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) και εμφανίζει το σφάλμα «Invalid structured content returned by tool» (L1154). Το
εργαστήριο το αναφέρει ως `failed`, και στις δύο περιόδους.

| Περίπτωση | Αποτέλεσμα | Δοκιμή |
| --- | --- | --- |
| `structuredContent` ταιριάζει `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` παραβιάζει `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Παλαιός ομότιμος χωρίς τη δυνατότητα resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Διαφορές γλωσσών

Κάθε SDK διατηρεί κάπου ως προεπιλογή την έκδοση 2025-11-25, επομένως μια αναβάθμιση από μόνη της μπορεί να
σας αφήσει στην παλιά έκδοση. Αυτός ο πίνακας δείχνει τι πρέπει να αλλάξετε. Κάθε κάρτα περιλαμβάνει
τις λεπτομέρειες και τις γραμμές πηγαίου κώδικα.

| Γλώσσα | Πριν (μορφή 2025-11-25) | Μετά (2026-07-28) | Παγίδα υποβάθμισης | Πηγή | Κάρτα |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` με `mode="auto"` ή `mode="2026-07-28"` | Μέσω HTTP, `mode="auto"` γίνεται υποβάθμιση με ένα απλό 401· η καρφίτσωμα έκδοσης δεν στέλνει διερευνητικό αίτημα | [Μετεγκατάσταση στην v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x· `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server και core 2.4.0 συν `@modelcontextprotocol/node` 2.1.2; `serveStdio()` ή `createMcpHandler()` με `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Μια προεπιλογή `connect()` εξακολουθεί να είναι η χειραψία του 2025 | [Υποστήριξη 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP με κατάσταση· `ProtocolVersion` παρέμεινε σε παλαιότερη έκδοση | `ProtocolVersion = "2026-07-28"` στις επιλογές διακομιστή και πελάτη· `WithHttpTransport(o => o.Stateless = true)` | Ένας πελάτης χωρίς καρφίτσωμα έκδοσης επιστρέφει στην προηγούμενη μετά από 5 δευτερόλεπτα `DiscoverProbeTimeout`, κάτι που μπορεί να μην προλάβει μια ψυχρή εκκίνηση | [Έκδοση v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` και `.client`, συμπεριλαμβανομένου του παλαιού διακομιστή χωρίς κατάσταση | `io.modelcontextprotocol.modern.server.McpServer` και `.modern.client.McpClient`· το Spring AI `protocol=MODERN` | Η παλαιού τύπου λειτουργία χωρίς κατάσταση δεν είναι 2026-07-28· το Spring AI παραμένει παλαιού τύπου αν δεν οριστεί η ρύθμιση | [Έκδοση v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` με `ClientLifecycleMode::Discover` ή `Auto`; `with_legacy_session_mode(false)` | `serve()` εξακολουθεί να εκτελείται `initialize` | [Έκδοση rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Τα Go και Ruby δεν αποτελούν ενότητες αυτού του μαθήματος. Οι
[σημειώσεις αναφοράς για Go και Ruby](cards/reference-go-ruby.md) καλύπτουν το
`StreamableHTTPOptions.Stateless` και το subscription bus της Ruby 1.13.0.

> [!NOTE]
> Οι γραμμές διαφορών προέρχονται από τις σημειώσεις εκδόσεων με ετικέτα κάθε SDK και από τον πηγαίο κώδικα. Το
> κοινό transcript παρακάτω εκτελέστηκε σε κάθε γλώσσα στις 2026-12-04. Κάθε κάρτα
> αναφέρει ποια από τα άλλα αποσπάσματα εκτέλεσε ο συντάκτης της.

### Ελέγξτε κάθε γλώσσα με ένα transcript

Ο βασικός διακομιστής χωρίς κατάσταση κάθε γλώσσας επαναλαμβάνει τα ίδια εννέα βήματα
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) με
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Εκτελέστε το καθένα από
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Γλώσσα | Φάκελος | Μεταγλώττιση | Δοκιμή transcript | Εκτέλεση εδώ |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Ναι: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` έπειτα `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Ναι, με παράκαμψη για stdio (δείτε παρακάτω) |
| C# | `dotnet` | `dotnet restore` έπειτα `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Ναι: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Ναι: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Ναι: `Ran 1 test`, `OK` |

Οι εντολές χρησιμοποιούν διαδρομές Windows. Σε macOS ή Linux, χρησιμοποιήστε κάθετους χαρακτήρες.
Το δείγμα CI εκτελεί το ίδιο transcript και για τις πέντε γλώσσες.

Το transcript εντόπισε μία απόκλιση SDK. Το `serveStdio`
του TypeScript SDK 2.4.0
σταματά να ελέγχει την έκδοση του πρωτοκόλλου μετά το πρώτο σύγχρονο αίτημα, επομένως μια `-32022`μη υποστηριζόμενη έκδοση έφτασε στον διακομιστή αντί να επιστραφεί
. Η
[λύση TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
το εξηγεί.

Ο [πίνακας δυνατοτήτων](capability-matrix.md) παραθέτει, για κάθε δυνατότητα και
γλώσσα, τη δοκιμή που την αποδεικνύει, τις περιπτώσεις που αναμένεται να μην
υποστηρίζονται και τον λόγο για τον οποίο ένα κελί είναι UNVERIFIED.

Η προαιρετική [χρονολογημένη απομακρυσμένη παρατήρηση](remote-observations/README.md) δείχνει
γιατί έχει σημασία αυτή η διάκριση: στις 5 Δεκεμβρίου, το Microsoft Learn αρνήθηκε τη σύγχρονη
ανακάλυψη, ενώ μια σύνδεση παλαιού τύπου που επιλέχθηκε ξεχωριστά διαπραγματεύτηκε την έκδοση 2025-06-18.
Οι καταγραφές δεν αλλάζουν τον στόχο του μαθήματος για τον Ιούλιο. Το συνηθισμένο εργαστήριο παραμένει εκτός σύνδεσης.

## Οι βαθμίδες και τα εργαλεία απαντούν σε διαφορετικά ερωτήματα

- **Βαθμίδες SDK.** Στη [λίστα SDK](https://modelcontextprotocol.io/docs/sdk),
  τα Rust και Ruby είναι Tier 1 και η Java είναι Tier 2. Μια βαθμίδα δεν εγγυάται
  υποστήριξη επεκτάσεων: η [σελίδα βαθμίδων SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  αναφέρει ότι επεκτάσεις όπως το Tasks «δεν απαιτούνται για καμία βαθμίδα».
- **Τρεις έλεγχοι, τρία ερωτήματα.** Η επαναφορά πακέτων απαντά στο ερώτημα «Επιλύονται οι καρφιτσωμένες
  εκδόσεις;». Μια [επιτυχία του Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  απαντά στο ερώτημα «Απάντησε αυτός ο διακομιστής σε αυτόν τον συγκεκριμένο πελάτη;». Ένα επιτυχές
  [σενάριο συμμόρφωσης upstream](https://github.com/modelcontextprotocol/conformance)
  απαντά στο ερώτημα «Συμπεριφέρεται ο διακομιστής όπως αναμένει αυτό το σενάριο;»
  Το Conformance v0.1.16 δημοσιεύτηκε στις 2026-03-27, πριν από την έκδοση
  2026-07-28, οπότε ελέγξτε αν κάποιο σενάριο καλύπτει την έκδοση-στόχο σας. Κανένας από
  τους τρεις ελέγχους δεν σας λέει ποια έκδοση χρησιμοποίησε μια συγκεκριμένη σύνδεση. Αυτό το δείχνει
  το ίχνος.

## Εκτέλεση του εργαστηρίου

Από [`solution/python`](solution/python/README.md), εγκαταστήστε το SDK της καρφιτσωμένης έκδοσης
και δοκιμάστε πρώτα έναν σύγχρονο ομότιμο και μετά έναν παλαιού τύπου:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Αναμενόμενη έξοδος:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

Η δεύτερη εντολή τερματίζεται με κωδικό 1, σκόπιμα. Η
[λύση Python](solution/python/README.md) παραθέτει τους άλλους ομότιμους: έναν σιωπηλό
, έναν με άκυρα δεδομένα και έναν που αρνείται τη σύνδεση με σφάλμα δικαιωμάτων.

## Επαλήθευση

Από `solution/python`, εκτελέστε:

```powershell
python -W error -m unittest -v test_migration
```

Αναμείνετε `Ran 25 tests` και `OK`. Η σουίτα δεν χρειάζεται δίκτυο και οι δοκιμές
που περιμένουν σε έναν σιωπηλό ομότιμο ολοκληρώνονται μετά από χρονικό όριο 0,5 δευτερολέπτων αντί να περιμένουν. Επίσης
ελέγχει ότι:

- Τα δεσμευμένα ίχνη πριν, μετά και εναλλακτικής υποβάθμισης αποδεικνύουν τις εκδόσεις 2025-11-25,
  2026-07-28 και μια σκόπιμη υποβάθμιση, ενώ μια νέα καταγραφή συμφωνεί με αυτά
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- Το SDK 2.3.0 απορρίπτει μια `x-mcp-header` annotation σε μια `float` παράμετρο όταν
  καταχωρίζετε το εργαλείο (`test_x_mcp_header_is_validated_at_registration`).
  Η [προδιαγραφή εργαλείων](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  επιτρέπει την annotation μόνο σε παραμέτρους ακέραιου, συμβολοσειράς και λογικής τιμής.

Το [README της λύσης Python](solution/python/README.md#verify) αντιστοιχίζει και τις 25
δοκιμές σε όσα αποδεικνύουν.

## Προέλευση πηγών

- Προδιαγραφή 2026-07-28:
  [συμβατότητα προς τα πίσω του stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [συμβατότητα προς τα πίσω του Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [εκδόσεις](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [κύκλος ζωής](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [εργαλεία](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  και το [αρχείο αλλαγών](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, καθώς και
  `src/mcp/server/mcpserver/tools/base.py`. Οι
  [σημειώσεις έκδοσης v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  περιγράφουν την επικύρωση `x-mcp-header` κατά την καταχώριση (#3620).
- Οι πηγαίοι κώδικες TypeScript, C#, Java, Rust, Go και Ruby παρατίθενται σε κάθε
  [κάρτα](#language-deltas).
- Οι παγωμένοι ομότιμοι στο `solution/python` χρησιμοποιούν μόνο την τυπική βιβλιοθήκη για
  τα bytes της καλωδιακής μορφής τους, επομένως μια αναβάθμιση SDK δεν μπορεί να αλλάξει όσα στέλνουν.

Επιστροφή στη [διαδρομή εκμάθησης της ενότητας](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->