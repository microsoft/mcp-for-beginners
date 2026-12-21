# C# κάρτα μετεγκατάστασης

> Αυτό το μάθημα αφορά την [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Χρησιμοποιήστε αυτήν την κάρτα για να μεταφέρετε έναν ομότιμο C# MCP από την αναθεώρηση 2025-11-25 στην
2026-07-28 με το επίσημο C# SDK 2.4.1. Καλύπτει την ενημέρωση από την 2.4.0 στην 2.4.1
χωρίς αλλαγή κύριας έκδοσης, το stateless HTTP, τους clients με πρώτα την ανακάλυψη, τα παρωχημένα API και το πού βρίσκεται η
επέκταση Tasks.

## Επιλέξτε τη βιβλιοθήκη

- **Επίσημο SDK.** Χρησιμοποιήστε το C# SDK 2.4.1 με .NET SDK 10.0.404 (χρόνο εκτέλεσης 10.0.15),
  με στόχο `net10.0`. Το C# είναι Tier 1 στη
  [λίστα SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: φιλοξενία, έγχυση εξαρτήσεων και stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: διακομιστές Streamable HTTP
    (`WithHttpTransport` και `MapMcp`).
  - `ModelContextProtocol.Core` Η 2.4.1 περιλαμβάνεται και στα δύο πακέτα.
- **Ένα πακέτο, και οι δύο αναθεωρήσεις.** Σε αντίθεση με την Java, δεν υπάρχει ξεχωριστό «σύγχρονο»
  πακέτο. Επιλέγετε την αναθεώρηση με `ProtocolVersion` στον διακομιστή και με
  τις επιλογές του client.

## Από την 2.4.0 στην 2.4.1

[Η έκδοση 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
κυκλοφόρησε στις 2026-12-04. Είναι μια ενημέρωση σειριοποίησης, όχι αλλαγή πρωτοκόλλου. Η
[προβολή σύγκρισης](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
δεν αγγίζει τον κώδικα ανακάλυψης ή διαπραγμάτευσης του client. Οι τρεις αλλαγές:

- **Περιεχόμενο με σχολιασμούς
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  Στην 2.4.0, το περιεχόμενο με `annotations` και οι σύνδεσμοι πόρων με `icons`
  δεν σειριοποιούνταν σωστά. Ο client λάμβανε `-32603` «Παρουσιάστηκε σφάλμα». Η 2.4.1
  διορθώνει το πρόβλημα.
- **Ιδιότητες με τιμή null
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Οι προεπιλεγμένες επιλογές σειριοποίησης πλέον γράφουν `null` ιδιότητες που ορίζονται από τον χρήστη,
  στο `structuredContent` και στα ορίσματα εργαλείων που στέλνουν οι clients. Οι τύποι πρωτοκόλλου
  εξακολουθούν να παραλείπουν τα μέλη με τιμή null. Ένας διακομιστής Tasks γράφει πλέον πάντα `ttlMs`
  (`null` σημαίνει απεριόριστο), και ένας client Tasks 2.4.0 δεν μπορεί να διαβάσει
  `"ttlMs": null`. Αναβαθμίστε πρώτα τους clients Tasks ή ορίστε πεπερασμένο όριο στο store
  `DefaultTimeToLive`.
- **Μέσα δειγματοληψίας
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Τα δεδομένα εικόνας και ήχου στη δειγματοληψία δεν κωδικοποιούνται πλέον δύο φορές σε base64.

Καμία από αυτές τις αλλαγές δεν επηρεάζει τις κλήσεις που κάνουν τα παραδείγματα του μαθήματος. Κάθε παράδειγμα C# δείγμα
δημιουργήθηκε με `0 Warning(s)` και `0 Error(s)` και πέρασε τη σουίτα του και στις δύο
εκδόσεις. Οι έλεγχοι συμβολαίου στο
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) αποδεικνύουν τις δύο
διορθώσεις. Στην 2.4.0 αποτυγχάνουν για τον αναμενόμενο λόγο:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Διακομιστής: το stateless HTTP είναι η προεπιλογή

`HttpServerTransportOptions.SessionMode` έχει ως προεπιλογή το
`HttpServerSessionMode.Stateless` από τις 2026-07-28 (SEP-2567). `Stateless` είναι
μια βοηθητική ιδιότητα για το `SessionMode`: `Stateless = true` επιλέγει
`HttpServerSessionMode.Stateless`. Τα παραδείγματα του μαθήματος την ορίζουν ρητά, ώστε να είναι εμφανής η
πρόθεση:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | αιτήματα 2026-07-28 | `initialize` clients |
| --- | --- | --- |
| `Stateless` (προεπιλογή) | Εξυπηρετείται ανά αίτημα. Χωρίς `Mcp-Session-Id`· τα GET, DELETE και `/sse` είναι απενεργοποιημένα. | Χωρίς συνεδρία· κάθε αίτημα είναι ανεξάρτητο. |
| `Stateful` | Απορρίπτεται με `-32022`, οπότε ένας client διπλής διαδρομής υποβαθμίζεται σε παλαιότερη έκδοση. | Αποκτά συνεδρία. |
| `StatefulForInitializeClients` | Εξυπηρετείται ανά αίτημα στο ίδιο τελικό σημείο. | Αποκτά συνεδρία. Χρησιμοποιήστε το για σταδιακή μετεγκατάσταση των clients. |

Η λειτουργία χωρίς κατάσταση δεν μπορεί να στείλει αιτήματα από τον διακομιστή προς τον client. Χρησιμοποιήστε αιτήματα
πολλαπλών γύρων (`input_required`) αντί γι' αυτά· δείτε το
[μάθημα 18](../../18-multi-round-trip/README.md). Οι επιλογές που έχουν νόημα μόνο
με συνεδρίες, όπως οι `IdleTimeout`, `MaxIdleSessionCount`και οι
`EventStreamStore`είναι παρωχημένες με το `MCP9006`.

`McpServerOptions.ProtocolVersion` καθορίζει τι αποδέχεται ο διακομιστής:

- `null`: και τις πέντε αναθεωρήσεις. `initialize` οι clients λαμβάνουν την έκδοση που ζητούν
  ή `2025-11-25`. Οι clients ανακάλυψης λαμβάνουν `2026-07-28`.
- `"2026-07-28"`: ο διακομιστής απορρίπτει `initialize`.
- Μια παλαιότερη τιμή: ο διακομιστής απορρίπτει μεταδεδομένα ανά αίτημα 2026-07-28.

## Client: πρώτα ανακάλυψη και μετά εναλλακτική

`McpClientOptions.ProtocolVersion` ελέγχει τη διαπραγμάτευση:

- **`null` (προεπιλογή).** Ο client προτιμά την 2026-07-28 και εκτελεί διερεύνηση με
  `server/discover`. Αν η διερεύνηση αποτύχει με σφάλμα ή λήξει ο χρόνος αναμονής, υποχωρεί στο
  `initialize` χειραψία και υποβαθμίζεται σε έκδοση που προσφέρει ο διακομιστής.
- **`"2026-07-28"`.** Αυτή είναι τόσο η ζητούμενη όσο και η ελάχιστη έκδοση.
  Ο client δεν υποχωρεί ποτέ σε παλαιότερη έκδοση· αντίθετα, προκαλεί `McpException` . Κάθε
  αίτημα περιλαμβάνει `io.modelcontextprotocol/protocolVersion` στο `_meta`.
- **Μια παλαιότερη έκδοση, όπως η `"2025-11-25"`.** Ο client παραλείπει τη διερεύνηση
  και χρησιμοποιεί `initialize`.

Η διερεύνηση περιμένει `DiscoverProbeTimeout`, 5 δευτερόλεπτα από προεπιλογή. Μια διεργασία stdio που ξεκινά ψυχρά, όπως η
φόρτωση μιας DLL σε έναν επιβαρυμένο agent δημιουργίας, μπορεί να μην προλάβει `dotnet` να ολοκληρωθεί.
Τότε ένας client με καρφωμένη έκδοση προκαλεί «Ο διακομιστής δεν υποστηρίζει την ζητούμενη
έκδοση πρωτοκόλλου '2026-07-28'», ενώ ένας client χωρίς καρφωμένη έκδοση υποχωρεί σιωπηρά στην
`initialize`. Αυξήστε το χρονικό όριο για ομότιμους που ξεκινούν ψυχρά:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Αυτό συνέβη κατά την επικύρωση της 2.4.1. Όταν εκτελούνταν ταυτόχρονα αρκετές σουίτες,
οι δοκιμές client stdio του SDK στα μαθήματα 17 και 18 απέτυχαν με αυτό το σφάλμα. Εκτελούμενες
μεμονωμένα, και οι δύο σουίτες πέρασαν δύο φορές.

## Τα παρωχημένα API εμφανίζουν προειδοποιήσεις κατά τη μεταγλώττιση

Τα Roots, sampling και logging μοιράζονται διαγνωστικό `MCP9005`. Κάθε μήνυμα αναφέρει
«Η *λειτουργία* έχει χαρακτηριστεί παρωχημένη από την έκδοση προδιαγραφής 2026-07-28
και ενδέχεται να καταργηθεί σε μελλοντική έκδοση. Για περισσότερες πληροφορίες, ανατρέξτε στο SEP-2577.»
Τα μέλη που επηρεάζονται:

- Roots: `McpClientHandlers.RootsHandler` και `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, και τα δύο `McpServer.SampleAsync`
  overloads, `McpServer.AsSamplingChatClient`, καθώς και
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Αντιμετωπίστε κάθε προειδοποίηση ως εργασία μετεγκατάστασης. Μεταφέρετε τα αιτήματα από τον διακομιστή προς τον client σε
αιτήματα πολλαπλών γύρων, αντί να καταστείλετε την προειδοποίηση. Αν πρέπει
να διατηρήσετε μια κλήση για παλαιότερους ομότιμους, καταστείλετε την `MCP9005` μόνο γύρω από αυτήν την κλήση. Άλλα
παρωχημένα API που πρέπει να αναζητήσετε: `MCP9004` (παλαιού τύπου SSE), `MCP9006` (μόνο για συνεδρίες
επιλογές HTTP), και `MCP9007` (`AuthorizationRedirectDelegate`· χρησιμοποιήστε
`AuthorizationCallbackHandler`). Δείτε τη
[λίστα διαγνωστικών](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Τα παραδείγματα C# σε αυτό το αποθετήριο δημιουργούνται χωρίς προειδοποιήσεις, επομένως κανένα από αυτά δεν
καλεί αυτά τα API.

## Το Tasks είναι ξεχωριστό πακέτο

Η επέκταση Tasks διατίθεται ως
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Το πακέτο της εξαρτάται ακριβώς από την `ModelContextProtocol [2.4.1]`, επομένως αναβαθμίστε και τα δύο
μαζί. Δεν έχει χαρακτηριστεί πειραματική.

- Διακομιστής: `WithTasks(store)` διαφημίζει `io.modelcontextprotocol/tasks` και
  εξυπηρετεί `tasks/get`, `tasks/update`, και `tasks/cancel`.
- Client: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, και
  `CallToolWithPollingAsync`.

Δύο κενά που πρέπει να καλύψετε εσείς:

- `InMemoryMcpTaskStore` δεν συσχετίζει μια εργασία με τον καλούντα.
- Ο `tasks/cancel` χειριστής επιβεβαιώνει το αίτημα ακόμη και όταν το store
  το απορρίπτει. Για να αρνηθεί την ακύρωση, το store πρέπει να προκαλέσει εξαίρεση.

Το [παράδειγμα Tasks του C# Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
δείχνει την ενεργοποίηση κατ' επιλογή, την περιοδική ανάκτηση, την ακύρωση και ένα store που συσχετίζει κάθε εργασία με τον καλούντα.

## Εκτελέστε το

Χρησιμοποιήστε .NET SDK 10.0.404 και Python 3.13.17. Οι δοκιμές Python χρησιμοποιούν μόνο την
τυπική βιβλιοθήκη. Κάθε μπλοκ ξεκινά από τη ρίζα του αποθετηρίου.

Βασικός πυρήνας χωρίς κατάσταση
([μάθημα 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Πολλαπλοί γύροι
([μάθημα 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Δοκιμές καπνού της ενότητας 03 και έλεγχοι συμβολαίου SDK: δημιουργήστε τα επτά έργα που αναφέρονται
στον [οδηγό δοκιμών .NET](../../tests/dotnet/README.md), και έπειτα εκτελέστε:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Αναμένετε τα εξής αποτελέσματα στην 2.4.1:

- **Δημιουργία:** `0 Warning(s)` και `0 Error(s)` για κάθε έργο.
- **Δοκιμή πρωτοκόλλου του μαθήματος 17:** `Ran 5 tests` και `OK`.
- **Δοκιμή απομαγνητοφώνησης του μαθήματος 17:** `Ran 1 test` και `OK`. Η δοκιμή αναπαράγει και τα
  εννέα βήματα της κοινής απομαγνητοφώνησης wire, από το
  `first-request-without-discovery` έως το `missing-envelope`.
- **Δοκιμή πρωτοκόλλου του μαθήματος 18:** `Ran 5 tests` και `OK`.
- **Δοκιμές καπνού:** τρεις `PASS contract` γραμμές (καρφωμένη έκδοση πρωτοκόλλου, έξοδος με δυνατότητα null
  με δομημένη μορφή και περιεχόμενο με σχολιασμούς), και έπειτα
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** πέντε `PASS` ελέγχους, και έπειτα
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Αυτοί οι έλεγχοι καλύπτουν την ανακάλυψη, τον φάκελο ανά αίτημα και τα σφάλματα έκδοσης,
τις υποδείξεις cache, τα handles που συνδέονται με τον καλούντα, τα αιτήματα πολλαπλών γύρων και την
επέκταση Tasks. Δεν καλύπτουν `subscriptions/listen` ή την εξουσιοδότηση.

## Εκτελέστε τη δοκιμή με παλαιότερους ομότιμους

Το [C# αυτοδιαγνωστικό μετεγκατάστασης](../solution/csharp/README.md) εκτελεί τους παγωμένους
ομότιμους Python στον [`solution/python`](../solution/python/README.md) με το SDK
2.4.1. Καταγράφει τα δεδομένα wire και αποδεικνύει ποια αναθεώρηση εκτελέστηκε. Χρειάζεστε Python
3.10 ή νεότερη στο `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Αναμένετε επτά `PASS` ελέγχους, και έπειτα
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Η εκτέλεση επιβεβαιώνει τη συμπεριφορά του client που περιγράφηκε παραπάνω και δείχνει λεπτομέρειες που αυτή η
κάρτα δεν καλύπτει διαφορετικά:

- **Κάθε σφάλμα JSON-RPC κατά τη διερεύνηση οδηγεί σε υποχώρηση,** συμπεριλαμβανομένων των `-32601`,
  `-32602`, `-32000`, καθώς και του σφάλματος δικαιωμάτων `-32010`. Μέσω stdio, ο
  client χωρίς καρφωμένη έκδοση στέλνει `initialize` μετά από `-32010`. Το
  `ConnectAsync` περιτύλιγμα του εργαστηρίου διακόπτει αυτήν την `initialize` ενέργεια πριν φτάσει στο wire.
- **Τα HTTP 401 και 403 δεν οδηγούν σε υποχώρηση.** Εμφανίζονται ως
  `HttpRequestException`, και αποστέλλεται μόνο το `server/discover` . Ένα κενό
  HTTP 400 οδηγεί σε υποχώρηση.
- **Ένα χρονικό όριο διερεύνησης στέλνει `notifications/cancelled`,** και έπειτα `initialize`.
- **Ένας client με καρφωμένη έκδοση εξακολουθεί να εκτελεί διερεύνηση,** και έπειτα προκαλεί `McpException` πριν από
  `initialize`. Μετά από ένα `-32010`, το μήνυμα εξακολουθεί να αναφέρει ότι ο διακομιστής «φαίνεται
  να απαιτεί τη χειραψία initialize», οπότε εξετάστε το ίχνος για την πραγματική αιτία.
- **Ένα κενό `{}` αποτέλεσμα discovery προκαλεί εξαίρεση `JsonException`** αντί να υποχωρήσει
  σε παλαιότερη έκδοση.
- **Ο client δεν επικυρώνει `structuredContent` έναντι του `outputSchema`.**
  Επικυρώστε το εσείς.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->