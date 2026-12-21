# Κάρτα μετεγκατάστασης Java

> Αυτό το μάθημα αφορά την προδιαγραφή [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Χρησιμοποιήστε αυτήν την κάρτα για να μεταφέρετε έναν Java MCP peer από την αναθεώρηση 2025-11-25 στην
2026-07-28. Καλύπτει μόνο ισοτιμία βασικών λειτουργιών και δεν περιλαμβάνει ασκήσεις επεκτάσεων.

## Επιλογή βιβλιοθήκης

- **Επίσημο SDK.** Χρησιμοποιήστε το MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  Το API της 2026-07-28 βρίσκεται στο `io.modelcontextprotocol.modern.server` (σημείο
  εισόδου `McpServer`) και `io.modelcontextprotocol.modern.client` (σημείο εισόδου
  `McpClient`). Το παλαιού τύπου `io.modelcontextprotocol.server` και
  `io.modelcontextprotocol.client` πακέτα παραμένουν αμετάβλητα και εξακολουθούν να υποστηρίζουν τις
  παλαιότερες αναθεωρήσεις. Επιλέγετε το πρωτόκολλο επιλέγοντας το πακέτο. Δείτε τις
  [σημειώσεις έκδοσης 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  και τον
  [σύγχρονο οδηγό διακομιστή](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Επιλέξτε ρητά το σύγχρονο πρωτόκολλο. Χωρίς τη
  ρύθμιση, ένας διακομιστής ή μια σύνδεση παραμένει στο παλαιού τύπου πρωτόκολλο:
  - Διακομιστής: `spring.ai.mcp.server.protocol=MODERN`. Δείτε τους
    [MCP 2026-07-28 («Σύγχρονους») διακομιστές](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Πελάτης: ορίστε `protocol: MODERN` σε κάθε
    `spring.ai.mcp.client.streamable-http.connections.<name>` σημείο εισόδου. Δείτε τις
    [MCP 2026-07-28 («Σύγχρονες») συνδέσεις](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **Το LangChain4j** δεν είναι το επίσημο MCP SDK. Η
  [λίστα SDK](https://modelcontextprotocol.io/docs/sdk) αναφέρει το
  `modelcontextprotocol/java-sdk` για Java. Ένα δείγμα LangChain4j δεν αποδεικνύει συμμόρφωση με την
  2026-07-28.

## Το παλαιού τύπου stateless δεν είναι το stateless του Ιουλίου

Ο παλαιού τύπου stateless διακομιστής του SDK (`McpStatelessSyncServer` με
`HttpServletStatelessServerTransport`) υποστηρίζει την έκδοση 2025-11-25 και παλαιότερες
αναθεωρήσεις. Η εκτέλεσή του χωρίς συνεδρίες δεν τον καθιστά διακομιστή 2026-07-28.
Οι σημειώσεις έκδοσης 2.2.0 τοποθετούν το νέο πρωτόκολλο σε δικό του πακέτο «για να
διακρίνεται αυτό το πρωτόκολλο «modern, stateless» από την υλοποίηση
«legacy, stateless».»

## Τι αλλάζει

- Δεν υπάρχει `initialize` χειραψία. Ο σύγχρονος διακομιστής απορρίπτει `initialize`
  με σφάλμα μη υποστηριζόμενης έκδοσης. Οι πελάτες καλούν `server/discover`ή στέλνουν ένα
  αίτημα απευθείας.
- Κάθε αίτημα περιλαμβάνει την έκδοση του πρωτοκόλλου, τις δυνατότητες του πελάτη και τις πληροφορίες του πελάτη
  στο `_meta`. Ένα περίβλημα που λείπει προκαλεί Invalid Params (`-32602`), ενώ μια
  μη υποστηριζόμενη έκδοση προκαλεί `-32022`.
- Δεν υπάρχει `Mcp-Session-Id` κεφαλίδα. Η κατάσταση βρίσκεται σε λαβές που εκδίδει ο διακομιστής
  και είναι δεσμευμένες στον καλούντα.
- Οι πελάτες HTTP στέλνουν `Mcp-Method` και `Mcp-Name`, και ο διακομιστής τις ελέγχει
  σε σχέση με το σώμα (`-32020` σε περίπτωση ασυμφωνίας).
- Τα αιτήματα που εκκινούνται από τον διακομιστή αντικαθίστανται από αιτήματα πολλαπλών γύρων: ο
  διακομιστής επιστρέφει ένα αποτέλεσμα με `resultType: "input_required"`. Οι ρίζες, η
  δειγματοληψία και η καταγραφή είναι
  [παρωχημένες](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Δείτε το
  [αρχείο αλλαγών](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Επίπεδο και επεκτάσεις

Η Java είναι Επιπέδου 2 στη [λίστα SDK](https://modelcontextprotocol.io/docs/sdk).
Η [σελίδα επιπέδων SDK](https://modelcontextprotocol.io/community/sdk-tiers) αναφέρει ότι
Τα SDK Επιπέδου 2 «συντηρούνται ενεργά και εργάζονται για την πλήρη υποστήριξη της προδιαγραφής».
Ένα επίπεδο δεν εγγυάται ποτέ υποστήριξη επεκτάσεων: η ίδια σελίδα αναφέρει ότι
οι επεκτάσεις πρωτοκόλλου, όπως οι Tasks, «δεν απαιτούνται για κανένα επίπεδο». Το Java SDK
2.2.0 παραθέτει τις Tasks στην ενότητα «Δεν υποστηρίζεται ακόμη» για τον
[διακομιστή](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
και παραθέτει τις «Επεκτάσεις, συμπεριλαμβανομένων των Tasks» για τον
[πελάτη](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Μην ισχυριστείτε ότι η Java υποστηρίζει επεκτάσεις με βάση αυτήν την κάρτα.

## Εκτελέστε τον έλεγχο ισοτιμίας

Η μεταφορά Java του
[μαθήματος βασικού stateless](../../17-stateless-core/solution/java/README.md) εκτελεί
τις ίδιες δοκιμές, ανεξάρτητες από τη γλώσσα, με τις λύσεις Python, TypeScript και C# λύσεις
Χρησιμοποιήστε Temurin JDK 25.0.5.1+2, Maven 3.9.x και Python 3.13.17. Από
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Αναμένετε:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Δοκιμή πρωτοκόλλου:** `Ran 5 tests` και `OK`.
- **Δοκιμή μεταγραφής:** `Ran 1 test` και `OK`. Η δοκιμή αναπαράγει και τα εννέα βήματα
  της κοινόχρηστης καταγραφής επικοινωνίας wire.

Αυτοί οι έλεγχοι καλύπτουν την ανακάλυψη, το περίβλημα ανά αίτημα και τα σφάλματα έκδοσης,
τις υποδείξεις cache με σταθερή σειρά εργαλείων και μια λαβή δεσμευμένη στον καλούντα μεταξύ
δύο αντιγράφων. Δεν καλύπτουν αιτήματα πολλαπλών γύρων,
`subscriptions/listen`, πόρους ή οποιαδήποτε επέκταση.

## Εκτελέστε την άσκηση με τον παλιό peer

Η [άσκηση Java με παλιό peer](../solution/java/README.md) συνδέει τους σύγχρονους και παλαιού τύπου πελάτες του SDK 2.2.0 με τους ίδιους παγωμένους Python peers που χρησιμοποιεί η λύση Python και ελέγχει τα δεδομένα wire. Χρησιμοποιήστε το ίδιο JDK και Maven, καθώς και Python 3.10 ή
μεταγενέστερη, όπως και στη λύση Python, με τους ίδιους παγωμένους Python peers
και ελέγχει την επικοινωνία wire. Χρησιμοποιήστε το ίδιο JDK και Maven, καθώς και Python 3.10 ή
νεότερη έκδοση ως `python`. Από
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Αναμένετε `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Οι δοκιμές
παρατήρησαν τα εξής για το SDK 2.2.0:

- **Δεν υπάρχει αυτόματη εναλλακτική μετάβαση.** Ο σύγχρονος πελάτης δεν στέλνει ποτέ
  `initialize`, ενώ ο παλαιού τύπου πελάτης το στέλνει πάντα. Η επιλογή του πακέτου σημαίνει
  επιλογή εποχής, επομένως η λύση επιστρέφει στον παλαιό τρόπο μόνο αν το επιλέξετε.
- **Ο σύγχρονος πελάτης δεν κάνει διερεύνηση από μόνος του.** Καλέστε `discover()` πρώτα.
  Χωρίς αυτό, ένα `tools/call` προς peer 2025-11-25 ολοκληρώνεται χωρίς σφάλμα,
  επειδή ο πελάτης θεωρεί ότι η απουσία ενός `resultType` σημαίνει ολοκλήρωση. Μόνο ένας έλεγχος
  trace εντοπίζει αυτό το πρόβλημα.
- **Ο σύγχρονος πελάτης δεν επικυρώνει `structuredContent`** σε σχέση με το
  `outputSchema`. Η λύση επικυρώνει με τη χρήση του
  `JsonSchemaValidator`. Ο παλαιού τύπου πελάτης επικυρώνει μόνο όταν καλέσετε
  `enableCallToolSchemaCaching(true)`.
- **Οι HTTP 401 και 403 φτάνουν ως `McpHttpStatusException`** με την κατάσταση,
  τις κεφαλίδες και το σώμα, οπότε η πρόκληση `WWW-Authenticate` διατηρείται. Η
  λύση δεν στέλνει ποτέ `initialize` μετά από αυτές.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->