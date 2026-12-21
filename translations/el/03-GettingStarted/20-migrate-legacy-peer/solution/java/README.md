# Άσκηση με παλιό peer σε Java

> Αυτό το μάθημα στοχεύει στην [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Αυτή είναι η έκδοση Java της άσκησης με παλιό peer και/άσκησης με σύγχρονο peer. Συνδέετε
τον επίσημο
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
στους ίδιους παγωμένους peers που χρησιμοποιεί η [λύση Python](../python/README.md) και
έπειτα αποδεικνύετε από το wire ποια αναθεώρηση πρωτοκόλλου εκτελέστηκε. Καλύπτει μόνο βασικές λειτουργίες
Δεν υπάρχουν ασκήσεις επέκτασης για την Java.

Το Java SDK 2.2.0 δεν διαθέτει αυτόματη εφεδρική μετάβαση. Ο σύγχρονος client του
(`io.modelcontextprotocol.modern.client`) υποστηρίζει μόνο την 2026-07-28 και δεν
στέλνει ποτέ `initialize`. Ο παλιός client του (`io.modelcontextprotocol.client`)
υποστηρίζει τις αναθεωρήσεις του 2025 και ξεκινά πάντα με `initialize`. Κανένας από τους δύο δεν
μεταβαίνει στον άλλο. Επομένως, αυτή η λύση καθιστά την υποβάθμιση ρητή,
προαιρετική επιλογή, και οι δοκιμές δείχνουν ότι ένας client που απαιτεί την 2026-07-28
αποτυγχάνει ξεκάθαρα με έναν παλιό peer, αντί να εκτελεί σιωπηρά την 2025-11-25.

Διαβάστε πρώτα το [μάθημα](../../README.md) και την
[κάρτα μετάβασης Java](../../cards/java.md) πρώτα. Εξηγούν τους κανόνες που ελέγχει αυτή η
σειρά δοκιμών.

## Προαπαιτούμενα

- Temurin JDK 25 (ελεγμένο με την 25.0.5.1+2) και Maven 3.9.x (ελεγμένο με την
  3.9.11).
- Python 3.10 ή νεότερη έκδοση στον υπολογιστή σας `PATH` ως `python`. Οι peers χρησιμοποιούν μόνο την
  τυπική βιβλιοθήκη της Python, επομένως δεν χρειάζεται να εγκαταστήσετε τίποτα γι’ αυτούς. Αν ο
  διερμηνευτής σας έχει άλλο όνομα, ορίστε τη `PYTHON` μεταβλητή περιβάλλοντος, για
  παράδειγμα `$env:PYTHON = "python3"`.

Το έργο ορίζει σταθερά την έκδοση `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 για τα αρχεία καταγραφής και την JUnit 6.1.3.

## Εκτέλεση των δοκιμών

Από αυτόν τον φάκελο:

```powershell
mvn -B -ntp verify
```

Αναμένετε `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` και
`BUILD SUCCESS` σε περίπου 20 δευτερόλεπτα. Κάθε δοκιμή εκκινεί τη δική της διεργασία peer
και τη σταματά όταν ολοκληρώνεται η δοκιμή. Για να εκτελέσετε μία κλάση, προσθέστε
`-Dtest=SilentDowngradeTest`.

Η εκτέλεση εμφανίζει επίσης σκόπιμα ορισμένες γραμμές καταγραφής του SDK. Είναι αναμενόμενες:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: ένας παλιός peer απάντησε στη διερεύνηση με `{}`.
- `Ignoring a malformed message from the server` και
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  ο peer με τα άχρηστα δεδομένα, όπως τον είδαν πρώτα η σύγχρονη και μετά η παλιά μεταφορά.
- `Tool call result validation failed`: ο παλιός client απορρίπτει
  `--bad-output`.
- `MCP server process failed with code 1`: τα Windows αναφέρουν αυτόν τον κωδικό εξόδου
  όταν ο παλιός client σταματά έναν peer.

## Πώς λειτουργεί η σειρά δοκιμών

Η σειρά δοκιμών δεν περιλαμβάνει διακομιστή MCP. Οι δοκιμές εκκινούν τους Python peers
από `../python` με `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | Περιγραφή |
| --- | --- |
| `auth_error_peer.py` | Ένας αυστηρός διακομιστής stdio 2026-07-28. `get_forecast` απαιτεί `WEATHER_TOKEN=let-me-in`, αλλιώς επιστρέφει `-32010`. Απαντά `initialize` με `-32022`. Με το token, είναι ο σύγχρονος peer. |
| `legacy_peer.py` | Ένας παγωμένος διακομιστής stdio 2025-11-25. `--discover-error` επιλέγει πώς θα απαντήσει `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, ή δεν απαντά καθόλου. |
| `broken_peer.py` | Ένας ανενεργός peer που δεν απαντά ή γράφει άχρηστα δεδομένα. |
| `http_peer.py` | Ένας παγωμένος διακομιστής Streamable HTTP 2025-11-25 που απαντά `server/discover` με 400, 401 ή 403. |
<!-- markdownlint-enable MD013 -->

Οι κλάσεις στο `src/main/java/com/microsoft/mcp/sample/migration` αναλαμβάνουν τη δουλειά του
εργαστηρίου:

- `Negotiator` είναι η πολιτική σύνδεσης. Διερευνά μέσω `server/discover`
  του σύγχρονου client και προσδιορίζει την εποχή από την απάντηση. Μεταβαίνει
  στον παλιό client μόνο όταν η `Options.allowLegacy()` είναι true.
  `Options.strict()` Δεν μεταβαίνει ποτέ στον παλιό client.
- `RecordingTransport` και `RecordingLegacyTransport` περιβάλλουν τις ίδιες τις
  μεταφορές του SDK και καταγράφουν κάθε μήνυμα JSON-RPC σε ένα `WireTrace`.
- `RevisionProof.prove()` καθορίζει μόνο από το ίχνος ποια αναθεώρηση εκτελέστηκε.
  `requireModern()` προκαλεί εξαίρεση `SilentDowngrade` εκτός αν το ίχνος δείχνει μια
  επιτυχημένη `server/discover` και ότι κάθε επόμενο αίτημα περιείχε `2026-07-28`
  στο `_meta`. Χρησιμοποιήστε το ως έλεγχο CI.
- `Exercise.tryTool()` και `tryResources()` επιστρέφουν ένα `Outcome`:
  `unsupported` όταν ο peer δεν διαφημίζει κάποια δυνατότητα ή δεν παραθέτει κάποιο εργαλείο
  (δεν αποστέλλεται τίποτα), `failed` όταν στάλθηκε ένα αίτημα και απέτυχε, ή `ok`.
- `NegotiationException` έχει μία υποκλάση για κάθε έκβαση της πολιτικής:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, και `SilentDowngrade`. Οι δοκιμές ελέγχουν τον τύπο και όχι απλώς
  ότι συνέβη κάποια αποτυχία.

### Πώς καταγράφεται η επικοινωνία στο wire

Και οι δύο client του SDK δέχονται μια μεταφορά που δημιουργείτε και τους περνάτε. Ο σύγχρονος
`McpClientTransport` έχει μία μέθοδο, `exchange()`, επομένως το `RecordingTransport`
καταγράφει κάθε αίτημα πριν το παραδώσει στην πραγματική μεταφορά, και
καταγράφει κάθε μήνυμα που επιστρέφει. `RecordingLegacyTransport` κάνει το
ίδιο για τον παλιό `sendMessage()` και τις `connect()` μεθόδους.

Κάθε μήνυμα που στέλνει ένας client περνά από το wrapper, οπότε η λίστα των απεσταλμένων
μεθόδων είναι πλήρης. Όταν μια δοκιμή επιβεβαιώνει ότι ο client έστειλε ακριβώς τις
`server/discover`, `tools/list`, και `tools/call`, αυτό αποδεικνύει ότι δεν στάλθηκε κανένα
`initialize` . Δεν χρειάζεται να συνεργαστεί ο peer.

## Τι αποδεικνύει κάθε δοκιμή

Τα ονόματα των δοκιμών εμφανίζονται ως `Class.method`. Κάθε κλάση αντικατοπτρίζει την αντίστοιχη κλάση Python
στο [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) της οποίας το όνομα τελειώνει σε
`Tests` αντί για `Test`. Για παράδειγμα, η `StdioCompatibilityTest` αντιστοιχεί στην
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Δοκιμή | Τι αποδεικνύει | Κανόνας |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Με τον σύγχρονο peer, ένας αυστηρός client διαπραγματεύεται την `2026-07-28`. Ο client στέλνει ακριβώς τις `server/discover`, `tools/list`, `tools/call`, επομένως δεν υπάρχει κανένα `initialize`. `structuredContent` που να αντιστοιχεί στο `outputSchema`, και η `requireModern()` περνά. | Ένας client που υποστηρίζει και τις δύο εποχές "**ΠΡΕΠΕΙ** να διερευνήσει με `server/discover` πριν στείλει οποιοδήποτε άλλο αίτημα" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Ένα `-32022` που παραθέτει την `2026-07-28` κάνει το SDK να επαναλάβει το αίτημα `server/discover` μία φορά. Το αποτέλεσμα είναι σύγχρονο, χωρίς εφεδρική μετάβαση, ακόμη κι όταν επιτρέπεται η παλιά λειτουργία. Χρησιμοποιεί ένα stub transport. | "Ο client **ΠΡΕΠΕΙ** να επιλέξει μια αμοιβαία υποστηριζόμενη έκδοση από τη `supported` λίστα και να επαναλάβει το αίτημα" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Ένα `-32022` που παραθέτει μόνο την `2099-01-01` προκαλεί εξαίρεση `NoMutualVersion`, ακόμη κι όταν επιτρέπεται η παλιά λειτουργία. Χρησιμοποιεί ένα stub. | Versioning: "ή να εμφανίσει σφάλμα στον χρήστη αν δεν υπάρχει συμβατή έκδοση"· stdio: "Μην **μεταβείτε** στην `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` και `-32021` προκαλέστε εξαίρεση `ModernPeer`. Χρησιμοποιεί ένα stub. | "ένα αναγνωρισμένο σύγχρονο σφάλμα JSON-RPC ... υποδεικνύει έναν σύγχρονο διακομιστή" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, και `{}` όλα μεταβαίνουν στην `initialize` στην `2025-11-25` όταν επιτρέπεται η παλιά λειτουργία. Το ίχνος είναι `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, και `requireModern()` το απορρίπτει ως `legacy`. | "Η εφεδρική μετάβαση **ΔΕΝ ΠΡΕΠΕΙ** να βασίζεται σε έναν συγκεκριμένο κωδικό σφάλματος" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Αν δεν ληφθεί απάντηση μέσα στο χρονικό όριο διερεύνησης του 1 δευτερολέπτου, γίνεται εφεδρική μετάβαση όταν αυτό επιτρέπεται. Ένας αυστηρός client προκαλεί εξαίρεση `DowngradeRefused` ("καμία απάντηση στην ανακάλυψη διακομιστή εντός 1 δευτ."/"δεν υπάρχει απάντηση στην ανακάλυψη διακομιστή εντός 1 δευτ.") αντί γι’ αυτό. | "δεν αποκρίνεται μέσα σε εύλογο χρονικό όριο: ο διακομιστής είναι παλιός" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Ένας peer που δεν αποκρίνεται ή στέλνει άχρηστα δεδομένα προκαλεί εξαίρεση `PeerUnavailable` εντός 7 δευτερολέπτων, ακόμη και μετά από εφεδρική μετάβαση. Το ίχνος παραμένει `unproven`. | Πρακτική: ορίστε χρονικό όριο σε κάθε αναμονή |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Ένας αυστηρός client με `legacy_peer` (`-32601` και `-32000`) προκαλεί εξαίρεση `DowngradeRefused` με το μήνυμα "server discover failed with -32601/Method not found (Η μέθοδος δεν βρέθηκε). Ο peer μπορεί να είναι διακομιστής 2025-11-25, αλλά αυτός ο client απαιτεί την 2026-07-28 και δεν θα μεταβεί στην initialize." Απεστάλη μόνο το `server/discover` . | Σύγχρονος client με παλιό διακομιστή: "Στο stdio, οι client **ΠΡΕΠΕΙ** να στέλνουν πρώτα το `server/discover` ώστε να αποτυγχάνουν με προβλέψιμο τρόπο· έπειτα ο client εμφανίζει στον χρήστη ένα εφαρμόσιμο μήνυμα σφάλματος" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Ένας απλός σύγχρονος client, χωρίς διερεύνηση, στέλνει το `tools/call` στο `legacy_peer`. Ο peer το εκτελεί σύμφωνα με τους κανόνες του 2025 και το SDK επιστρέφει την πρόγνωση χωρίς σφάλμα. Μόνο το `requireModern()` εντοπίζει: "το ίχνος δείχνει unproven: τα αιτήματα απαντήθηκαν, αλλά δεν ολοκληρώθηκε επιτυχώς καμία χειραψία ή ανακάλυψη". | "η διερεύνηση εξακολουθεί να **ΣΥΝΙΣΤΑΤΑΙ**: ορισμένοι παλιοί διακομιστές ... θα επεξεργάζονταν μια αμφίσημη ως προς την εποχή μέθοδο (όπως η `tools/call`) με παλιά σημασιολογία" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Ο παλιός client του SDK στέλνει το `initialize` και το `notifications/initialized` και λαμβάνει `2025-11-25`. Λαμβάνετε αποτέλεσμα 2025 μόνο αν επιλέξετε αυτό το πακέτο. `requireModern()` εξακολουθεί να απορρίπτει το ίχνος ως `legacy`. | Πρακτική: κάντε την υποβάθμιση εμφανή επιλογή |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Ένα ίχνος στο οποίο και τα δύο `server/discover` και `initialize` ολοκληρώθηκαν επιτυχώς αποδεικνύει `conflict`, και το `requireModern()` το απορρίπτει. | Πρακτική: ο φρουρός ιχνών του εργαστηρίου |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` στη διερεύνηση (`--guard-discover`) προκαλεί εξαίρεση `PermissionDenied`, ακόμη κι όταν επιτρέπεται η παλιά λειτουργία. | Η σκόπιμη απόκλιση του εργαστηρίου από την ακριβή διατύπωση της προδιαγραφής· δείτε [Αποφασίστε πότε θα γίνει εφεδρική μετάβαση](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Χωρίς το token, η εποχή παραμένει σύγχρονη και το `get_forecast` είναι `failed` με "JSON-RPC error -32010: Permission denied: set WEATHER_TOKEN". `requireModern()` εξακολουθεί να περνά. | Πρακτική: διορθώστε τα διαπιστευτήρια, μην κάνετε ποτέ υποβάθμιση |
| `PermissionTest.http401And403NeverTriggerDowngrade` | Οι κωδικοί HTTP 401 και 403 κατά τη διερεύνηση προκαλούν εξαίρεση `PermissionDenied`, και στάλθηκε μόνο το `server/discover` . Το `McpHttpStatusException` του SDK διατηρεί την `WWW-Authenticate` πρόκληση ελέγχου ταυτότητας (`resource_metadata=` ή `insufficient_scope`). | Πρακτική: τα 401 και 403 προκύπτουν από την [εξουσιοδότηση](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), όχι από την έκδοση πρωτοκόλλου |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Ένα κενό 400 κάνει τον αυστηρό client να προκαλέσει εξαίρεση `DowngradeRefused`. Όταν επιτρέπεται η παλαιότερη λειτουργία, ο παλαιός HTTP client κάνει fallback στο ίδιο URL και `get_forecast` λειτουργεί χωρίς καθόλου διαπιστευτήρια. Γι’ αυτό το fallback ενεργοποιείται προαιρετικά. | «Στο `400 Bad Request`, ο client **ΠΡΕΠΕΙ** να εξετάζει το σώμα της απόκρισης πριν κάνει fallback»· «Αν το σώμα είναι κενό ή δεν είναι αναγνωρισμένο σύγχρονο σφάλμα JSON-RPC, να κάνει fallback στο `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Έγκυρο `structuredContent` είναι `ok` και στις δύο εποχές. | «Οι διακομιστές **ΠΡΕΠΕΙ** να παρέχουν δομημένα αποτελέσματα που συμμορφώνονται με αυτό το σχήμα» ([εργαλεία](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Με `--bad-output`, ο σύγχρονος client επιστρέφει το εσφαλμένο περιεχόμενο χωρίς να το ελέγξει, οπότε `Exercise` το επικυρώνει και αναφέρει `failed` («Μη έγκυρο δομημένο περιεχόμενο: ...»). Ο παλαιός client το απορρίπτει ο ίδιος («Η επικύρωση του αποτελέσματος κλήσης εργαλείου απέτυχε»). Το εσφαλμένο περιεχόμενο μεταδόθηκε, άρα το εργαλείο εκτελέστηκε. | «Οι clients **ΠΡΕΠΕΙ** να επικυρώνουν τα δομημένα αποτελέσματα σύμφωνα με αυτό το σχήμα» (εργαλεία) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | Και στις δύο εποχές, `resources` και το `get_alerts` εργαλείο είναι `unsupported`. Μετά τη σύνδεση, το μόνο αίτημα που αποστέλλεται είναι `tools/list`· ούτε το `resources/list` ούτε το `tools/call` αποστέλλεται. | Πρακτικά: η μη υποστήριξη και η αποτυχία απαιτούν διαφορετικές διορθώσεις· δείτε το [Η μη υποστήριξη δεν είναι αποτυχία](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Το Java trace guard συμφωνεί με το αντίστοιχο της Python στα απομαγνητοφωνημένα ίχνη του `../python/traces`: `before` είναι `legacy` στο `2025-11-25`, `after` περνά `requireModern()` χωρίς `initialize`και `fallback` είναι `legacy` μετά από μια `-32601` απάντηση probe. | Πρακτικά: ελέγξτε κάθε γλώσσα με βάση ένα κοινό απομαγνητοφωνημένο ίχνος |
<!-- markdownlint-enable MD013 -->

## Παρατηρημένη συμπεριφορά SDK

Αυτά προκύπτουν από δοκιμαστικές εκτελέσεις στις 2026-12-05 με Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 και Python 3.13.14 σε Windows.

- **Δεν γίνεται αυτόματο fallback.** Ο σύγχρονος client δεν στέλνει ποτέ `initialize`, και
  δεν μπορείτε να αλλάξετε τη λίστα εκδόσεών του: η μέθοδος `protocolVersions()` του builder
  είναι package-private (`McpClient.java` L165), και η λίστα έχει ως προεπιλογή το
  `[2026-07-28]` (L91). Ο παλαιός client στέλνει πάντα `initialize`. Για να
  υποστηρίξετε και τις δύο εποχές, ο κώδικάς σας επιλέγει τον client, όπως κάνει και το `Negotiator` .
- **Δεν γίνεται αυτόματος έλεγχος.** Ο σύγχρονος client καλεί το `server/discover` μόνο όταν
  το καλείτε εσείς `discover()`. Χωρίς αυτό, μια κλήση σε παλιό ομότιμο σύστημα μπορεί να πετύχει
  σιωπηρά, όπως δείχνει το `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` .
- **Η απουσία ενός `resultType` λογίζεται ως `complete`.** Η απόκριση του 2025 δεν περιέχει
  `resultType`, και ο σύγχρονος client την αποδέχεται. Το
  [README της Java για το μάθημα 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  περιγράφει το ίδιο κενό.
- **Μια απόκριση `{}` αποκωδικοποιείται ως `DiscoverResult`.** Το SDK συμπληρώνει τις προεπιλεγμένες τιμές
  και καταγράφει μια προειδοποίηση. `Negotiator` ελέγχει την ακατέργαστη απόκριση για
  `supportedVersions`, οπότε `{}` λογίζεται ως παλαιού τύπου.
- **Ο σύγχρονος client δεν ελέγχει `outputSchema`.** `Exercise` επικυρώνει
  `structuredContent` με το ίδιο το SDK `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Ο παλαιός client ελέγχει `outputSchema`** όταν ενεργοποιείτε το
  `enableCallToolSchemaCaching(true)`. Στη συνέχεια προκαλεί
  `IllegalArgumentException` («Η επικύρωση του αποτελέσματος κλήσης εργαλείου απέτυχε»). Με
  ενεργοποιημένη την προσωρινή αποθήκευση, στέλνει επίσης `tools/list` μέσα στο `initialize()`, γι’ αυτό
  το ίχνος fallback τελειώνει με `tools/list`.
- **`-32022` δοκιμάζεται ξανά μία φορά** με την πρώτη από τις εκδόσεις του client που
  περιέχει η λίστα του σφάλματος. Διαφορετικά, ο client προκαλεί `supported` εξαίρεση
  `McpException`. `-32021` φτάνει ως `McpMissingClientCapabilityException`,
  υποκλάση του `McpException`.
- **Τα σφάλματα HTTP διατηρούν τις λεπτομέρειές τους.** `McpHttpStatusException` περιέχει
  `statusCode()`, `headers()`, και `body()`, ώστε να μπορείτε να διαβάσετε την
  `WWW-Authenticate` πρόκληση ελέγχου ταυτότητας και να ξεκινήσετε τη ροή ελέγχου ταυτότητας.
- **Η σύγχρονη μεταφορά stdio απορρίπτει γραμμές που δεν είναι JSON-RPC**, οπότε ένας
  ελαττωματικός ομότιμος μοιάζει με σιωπηλό: το probe τελειώνει με
  `McpTimeoutException`.
- **Το fallback stdio επανεκκινεί τον ομότιμο.** Οι δύο clients δεν μοιράζονται μια
  μεταφορά, οπότε ο παλαιός client ξεκινά μια νέα διεργασία. Μέσω HTTP,
  χρησιμοποιεί ξανά το URL.

## Αναμενόμενες μη υποστηριζόμενες δυνατότητες

Αυτές είναι δυνατότητες που δεν παρέχει το Java SDK 2.2.0. Οι δοκιμές τις θεωρούν
αναμενόμενες, όχι αποτυχίες:

- **Μια αυτόματη λειτουργία διπλής εποχής.** Το `mode="auto"` της Python και το
  `versionNegotiation: { mode: 'auto' }` της TypeScript δεν έχουν αντίστοιχο στη Java· τα
  τεκμήρια βρίσκονται στο [Παρατηρημένη συμπεριφορά SDK](#observed-sdk-behavior). Συνεπώς, το
  της Python `test_sdk_auto_mode_downgrades_on_a_bare_401` δεν έχει αντίστοιχο στη Java
  : δεν υπάρχει αυτόματη λειτουργία υποβάθμισης.
- **Επιλογή έκδοσης πρωτοκόλλου στον σύγχρονο client.**
- **Επικύρωση σχήματος εξόδου στον σύγχρονο client.** `Exercise` το κάνει.
- **Απόρριψη μιας απόντος `resultType`.** Το αποκωδικοποιημένο αποτέλεσμα δεν δηλώνει
  αν το πεδίο απουσίαζε, επομένως το trace guard είναι ο μόνος έλεγχος.
- **Επεκτάσεις, συμπεριλαμβανομένων των Tasks.** Δείτε την
  [κάρτα](../../cards/java.md#tier-and-extensions).

## Το επίσημο SDK, όχι το LangChain4j

Αυτή η σουίτα χρησιμοποιεί το `io.modelcontextprotocol.sdk:mcp`, το επίσημο Java SDK στο
τον [κατάλογο SDK](https://modelcontextprotocol.io/docs/sdk). Το LangChain4j δεν είναι
το επίσημο MCP SDK, και ένα δείγμα LangChain4j δεν αποδεικνύει συμμόρφωση στις 2026-07-28
Το Spring AI 2.1.0 βασίζεται στο επίσημο SDK, αλλά παραμένει στο
παλαιότερο πρωτόκολλο, εκτός αν ορίσετε το `protocol: MODERN`· δείτε την
[κάρτα](../../cards/java.md#choose-the-library).

## ΜΗ ΕΠΑΛΗΘΕΥΜΕΝΟ

- **Δείγμα CI.** Ο φάκελος είναι καταχωρισμένος στο `.github/samples.json`, και
  `python .github/scripts/samples_ci.py --run` πέρασε τοπικά (19 δοκιμές).
  Δεν έχει εκτελεστεί ακόμη στο GitHub Actions. Η εργασία Maven χρειάζεται Python στον
  runner για να ξεκινήσει τους ομότιμους.
- **macOS και Linux.** Εκτελέστηκε μόνο σε Windows. Οι ομότιμοι και τα χρονικά όρια δεν
  εξαρτώνται από το λειτουργικό σύστημα, αλλά οι γραμμές καταγραφής μπορεί να διαφέρουν.
- **Spring AI `protocol: MODERN`.** Η σουίτα χρησιμοποιεί απευθείας το SDK.
- **`-32022`, `-32020`, και `-32021` από πραγματικό ομότιμο.** Κανένας προσομοιωμένος ομότιμος δεν στέλνει
  αυτά, γι’ αυτό οι δοκιμές χρησιμοποιούν μια μεταφορά stub.
- **HTTP 5xx, 405, 3xx και χρονικά όρια HTTP.** `Negotiator` τα αντιμετωπίζει ως
  διακοπή λειτουργίας (`PeerUnavailable`), αλλά κανένας προσομοιωμένος ομότιμος δεν τα στέλνει, επομένως καμία δοκιμή δεν
  τα καλύπτει.
- **Η ελαττωματική γραμμή στο ίχνος.** Η σύγχρονη μεταφορά stdio την απορρίπτει
  πριν `RecordingTransport` τη δει, επομένως το ίχνος δεν μπορεί να την εμφανίσει.
- **`modern_peer.py`.** Απαιτεί το Python SDK. Αυτή η σουίτα χρησιμοποιεί το
  standard-library `auth_error_peer.py` με το token ως σύγχρονο ομότιμο, επομένως
  δεν χρειάζεται να εγκαταστήσετε τίποτα για την Python.
- **Οι υπόλοιποι έλεγχοι της Python.** `RegistrationTests` ελέγχουν την εγγραφή ενός διακομιστή Python
  `x-mcp-header` και
  `test_fresh_captures_match_the_committed_traces` καταγράφουν ξανά τα απομαγνητοφωνημένα ίχνη
  με το Python SDK. Αυτή η σουίτα αφορά μόνο τον client και δεν περιλαμβάνει κανένα από τα δύο.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->