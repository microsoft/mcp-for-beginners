# Μεταφέρετε έναν peer της έκδοσης Νοεμβρίου με το C# SDK

> Αυτό το μάθημα αφορά την [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Εκτελέστε τους ίδιους παγωμένους παλιούς και νέους MCP peers με τη
[λύση Python](../python/README.md) χρησιμοποιώντας το επίσημο C# SDK,
`ModelContextProtocol` 2.4.1, και αποδείξτε από το wire ποια αναθεώρηση εκτελέστηκε. Διαβάστε πρώτα
την [επισκόπηση του μαθήματος](../../README.md) και την [κάρτα# C](../../cards/csharp.md)
.

Ο αυτοέλεγχος απαντά στα ίδια ερωτήματα για τη C# στα οποία απαντούν οι δοκιμές Python
για την Python:

- Μπορεί ο client να φτάσει στην 2026-07-28 χωρίς `initialize` χειραψία;
- Επιστρέφει στην 2025-11-25 μόνο όταν το επιτρέπετε;
- Αποτυγχάνει εμφανώς μια σιωπηλή υποβάθμιση;
- Διατηρούνται χωριστά οι καταστάσεις «μη υποστηριζόμενο» και «αποτυχημένο»;

## Προαπαιτούμενα

- **.NET SDK 10.0.404.** Το έργο στοχεύει στην `net10.0`.
- **Python 3.10 ή νεότερη** στο `PATH` σας `python`. Το CI χρησιμοποιεί την 3.13.17. Οι
  peers χρησιμοποιούν μόνο την τυπική βιβλιοθήκη της Python, οπότε δεν χρειάζεται να εγκαταστήσετε τίποτα
  με pip. Για να χρησιμοποιήσετε άλλον διερμηνευτή, ορίστε τη `PYTHON` μεταβλητή περιβάλλοντος,
  για παράδειγμα `$env:PYTHON = "py"`.

Το μοναδικό πακέτο NuGet είναι το `ModelContextProtocol` 2.4.1. Μετά `dotnet restore`,
τον αυτοέλεγχο δεν χρειάζεται δίκτυο: κάθε peer εκτελείται στον υπολογιστή σας και ο HTTP
peer ακούει στη θύρα `127.0.0.1`.

## Περιεχόμενα αυτού του φακέλου

| Αρχείο | Ρόλος |
| --- | --- |
| `MigrationLab.csproj` | Εφαρμογή κονσόλας. Αντιμετωπίζει τις προειδοποιήσεις ως σφάλματα. |
| `Program.cs` | Σημείο εισόδου. Εκτελεί τον αυτοέλεγχο. `--trace-dir <folder>` γράφει επίσης ένα ίχνος JSON Lines για κάθε σενάριο. |
| `SelfTest.cs` | Οι επτά έλεγχοι. Εκτυπώνει `PASS` ή `FAIL` για καθέναν και τερματίζει με κωδικό 1 αν αποτύχει οποιοσδήποτε έλεγχος. |
| `LabPolicy.cs` | Οι κανόνες του εργαστηρίου πάνω από το SDK: `ProveRevision`, ο έλεγχος ίχνους, `RequireModern` και `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`, καθώς και ένας μικρός `outputSchema` ελεγκτής. |
| `Wire.cs` | Οι καταγραφείς και οι εκκινητές των peers. |

Οι peers δεν αντιγράφονται. Ο αυτοέλεγχος εκκινεί τους παγωμένους peers μέσα από το
[`../python`](../python/README.md) με το `python`, ώστε κάθε γλώσσα να επικοινωνεί με
τα ίδια bytes:

| Peer | Χρήση ως |
| --- | --- |
| `auth_error_peer.py` | Ο σύγχρονος peer: αυστηρός διακομιστής 2026-07-28. Με το `WEATHER_TOKEN=let-me-in`, `get_forecast` λειτουργεί. Χωρίς αυτό, η κλήση αποτυγχάνει με `-32010`. `--guard-discover` αρνείται επίσης τη διερεύνηση. |
| `legacy_peer.py` | Παγωμένος διακομιστής 2025-11-25. `--discover-error` επιλέγει τον τρόπο απάντησής του `server/discover`. |
| `broken_peer.py` | Ένας ανενεργός peer που δεν απαντά ποτέ (`--mode silent`) ούτε γράφει μη-JSON (`--mode garbage`). |
| `http_peer.py` | Ένας παγωμένος διακομιστής Streamable HTTP 2025-11-25 που απαντά `server/discover` με 400, 401 ή 403. |

## Εκτέλεση

Από τη ρίζα του αποθετηρίου:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Αναμενόμενη έξοδος. Η πρώτη γραμμή εμφανίζει την πλήρη διαδρομή στον υπολογιστή σας, ενώ οι
χρόνοι διαφέρουν:

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

Η εκτέλεση διαρκεί περίπου 10 δευτερόλεπτα, κυρίως λόγω της εκκίνησης διεργασιών Python. Κάθε αναμονή
έχει χρονικό όριο: οι σιωπηλοί peers έχουν χρονικό όριο διερεύνησης 0,5 δευτερολέπτου, οι ανενεργοί peers αποτυγχάνουν
εντός 6 δευτερολέπτων και κάθε σενάριο έχει προθεσμία 30 δευτερολέπτων.

Για να διατηρήσετε τα ίχνη επικοινωνίας, δώστε έναν φάκελο:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Κάθε αρχείο περιέχει ένα αντικείμενο JSON ανά μήνυμα, με `seq`, `dir`
(`client->server` ή `server->client`), την κατάσταση HTTP για σενάρια HTTP,
και το JSON-RPC `message`. Τα ίχνη C# δεν υποβάλλονται στο αποθετήριο, επειδή κάθε εκτέλεση
ελέγχει τα ίδια δεδομένα. Διαγράψτε τον φάκελο όταν τελειώσετε.

## Πώς καταγράφεται η επικοινωνία

Το SDK δεν καταγράφει την επικοινωνία για λογαριασμό σας, γι' αυτό το εργαστήριο την καταγράφει κάτω από τον client:

- **stdio.** `RecordingClientTransport` περιτυλίγει το `StdioClientTransport`. Καταγράφει
  κάθε `JsonRpcMessage` που στέλνει ο client και κάθε μήνυμα που
  διαβάζει το SDK.
- **HTTP.** `RecordingHandler`, ένα `DelegatingHandler` στο `HttpClient` που
  `HttpClientTransport` χρησιμοποιεί, καταγράφει κάθε σώμα αιτήματος και την κατάσταση
  και το σώμα της απόκρισης.

`ProveRevision` Στη συνέχεια αποφασίζει την εποχή αποκλειστικά από αυτά τα μηνύματα. Μια επιτυχής
`initialize` αποδεικνύει τη χρήση παλαιού πρωτοκόλλου. Μια επιτυχής `server/discover`, ακολουθούμενη μόνο από
αιτήματα που περιλαμβάνουν `io.modelcontextprotocol/protocolVersion` στο `_meta`,
αποδεικνύει τη χρήση σύγχρονου πρωτοκόλλου. Οτιδήποτε άλλο δεν αποδεικνύει τίποτα.

Το ίχνος του σύγχρονου πρωτοκόλλου, σε συντομευμένη μορφή. Δεν αποστέλλεται `initialize` και κάθε αίτημα
περιλαμβάνει την έκδοση:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Το ίχνος εναλλακτικής μετάβασης προς τα πίσω με `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Τι αποδεικνύει κάθε έλεγχος

Οι κανόνες με **έντονα γράμματα** παραθέτουν την προδιαγραφή. Οι γραμμές με την ένδειξη *πρακτική* είναι επιλογές μηχανικής του
εργαστηρίου και όχι απαιτήσεις της προδιαγραφής.

| Έλεγχος | Τι αποδεικνύει | Κανόνας |
| --- | --- | --- |
| 1. Σύγχρονος peer, χωρίς `initialize` | Με το `ProtocolVersion` να έχει παραμείνει `null`, ο client διαπραγματεύεται την 2026-07-28 με το `auth_error_peer.py`. Η επικοινωνία είναι ακριβώς `server/discover`, `tools/list`, `tools/call`. Κάθε αίτημα περιλαμβάνει την έκδοση στο `_meta`. `structuredContent` ταιριάζει με το `outputSchema`και το `RequireModern` περνά. | Ένας client που υποστηρίζει και τις δύο εποχές **ΘΑ ΠΡΕΠΕΙ** να διερευνά με `server/discover` πριν από οποιοδήποτε άλλο αίτημα ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Ο παλιός peer ενεργοποιεί εναλλακτική μετάβαση | `-32601`, `-32602`, και `-32000` στη διερεύνηση οδηγούν και τα δύο σε `initialize`. `NegotiatedProtocolVersion` εξακολουθεί `2025-11-25`, `get_forecast` να λειτουργεί, `ProveRevision` δηλώνει ότι χρησιμοποιείται το παλιό πρωτόκολλο και `RequireModern` προκαλεί `SilentDowngradeException`. Ένα κενό `{}` αποτέλεσμα διερεύνησης προκαλεί `JsonException` και δεν αποστέλλει `initialize`. | Η εναλλακτική μετάβαση **ΔΕΝ ΠΡΕΠΕΙ** να βασίζεται σε έναν συγκεκριμένο κωδικό σφάλματος ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. Ο client με καρφωμένη έκδοση αρνείται την υποβάθμιση | Με το `ProtocolVersion = "2026-07-28"`, ο client προκαλεί `McpException` («δεν υποστηρίζει την ζητούμενη έκδοση πρωτοκόλλου '2026-07-28'») μετά τη διερεύνηση και πριν από το `initialize`. Η επικοινωνία περιέχει μόνο `server/discover`, και το αποδεικτικό στοιχείο είναι ανεπαρκές. | Ένας client που υποστηρίζει μόνο το σύγχρονο πρωτόκολλο **ΘΑ ΠΡΕΠΕΙ** να διερευνά πρώτα, ώστε να αποτυγχάνει με προβλέψιμο τρόπο και να «εμφανίζει στον χρήστη ένα σφάλμα που επιτρέπει την ανάληψη δράσης» ([εκδόσεων](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. Η σιωπή και οι ανενεργοί peers έχουν χρονικά όρια | Ένας peer που αγνοεί τη διερεύνηση λαμβάνει `notifications/cancelled` μετά το χρονικό όριο των 0,5 δευτερολέπτων `DiscoverProbeTimeout`, έπειτα `initialize`, και καταλήγει στην 2025-11-25. Με καρφωμένη έκδοση, ο ίδιος peer αποτυγχάνει με `McpException`. Ένας ανενεργός peer, είτε σιωπά είτε γράφει άκυρα δεδομένα, αποτυγχάνει με `TimeoutException` εντός 6 δευτερολέπτων και το ίχνος του παραμένει μη αποδεικτικό. | Οι παλιοί διακομιστές απαντούν με «σφάλματα που ορίζονται από την υλοποίηση, (συνήθως `-32601` ή `-32602`) ή καθόλου» ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Το όριο των 6 δευτερολέπτων είναι *πρακτική*. |
| 5. Ο έλεγχος ταυτότητας δεν επιλέγει εποχή | Μέσω HTTP, οι αποκρίσεις 401 και 403 στη διερεύνηση προκαλούν `HttpRequestException`, και αποστέλλεται μόνο `server/discover` . Ένα κενό 400 ενεργοποιεί εναλλακτική μετάβαση στην 2025-11-25, ενώ ένας client με καρφωμένη έκδοση την αρνείται. Μέσω stdio, το SDK απαντά σε μια `-32010` διερεύνηση στέλνοντας `initialize`. `LabPolicy.ConnectAsync` εμποδίζει την αποστολή του `initialize` μέχρι να φτάσει στο wire, ενώ εξακολουθεί να επιτρέπει σε έναν `-32601` peer να μεταβεί στο παλιό πρωτόκολλο. | Ένας client διπλής εποχής **ΜΠΟΡΕΙ** να δοκιμάσει πρώτα ένα σύγχρονο αίτημα και, σε περίπτωση `400 Bad Request` του, **ΘΑ ΠΡΕΠΕΙ** να ελέγξει το σώμα ([του Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). Οι αποκρίσεις 401 και 403 προέρχονται από την [εξουσιοδότηση](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), όχι από την έκδοση. Η άρνηση της εναλλακτικής μετάβασης μετά από `-32010` είναι *πρακτική*: και σκόπιμη απόκλιση του εργαστηρίου από την κατά γράμμα διατύπωση της προδιαγραφής. |
| 6. Το μη υποστηριζόμενο δεν σημαίνει αποτυχημένο | Με τον παλιό peer, το `resources` δεν υποστηρίζεται, επειδή το `ServerCapabilities.Resources` είναι `null`, και δεν αποστέλλεται `resources/list` . `get_alerts` δεν υποστηρίζεται, επειδή δεν περιλαμβάνει το `tools/list` , και δεν αποστέλλεται `tools/call` . Μια `get_forecast` κλήση χωρίς το διακριτικό αποτυγχάνει με `-32010`, και ο client παραμένει στην 2026-07-28 χωρίς `initialize`. | *Πρακτική.* Μη υποστηριζόμενο σημαίνει ότι επιλέγουμε άλλη διαδρομή. Αποτυχημένο σημαίνει ότι πρέπει να διερευνήσουμε το πρόβλημα. |
| 7. Αρνητική περίπτωση σχήματος εξόδου | Με το `--bad-output`, και οι δύο peers επιστρέφουν `"temperature_c": "warm"` και δεν επιστρέφουν `conditions`. `CallToolAsync` επιστρέφει αυτό το αποτέλεσμα χωρίς σφάλμα και στις δύο εποχές. `TryToolAsync` το ελέγχει σε σχέση με το `outputSchema` και αναφέρει `failed`. | Οι διακομιστές **ΠΡΕΠΕΙ** να επιστρέφουν δομημένα αποτελέσματα που συμμορφώνονται με το σχήμα εξόδου, ενώ οι clients **ΘΑ ΠΡΕΠΕΙ** να τα επικυρώνουν ([εργαλεία](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Κάθε έλεγχος αποτυγχάνει για τον σωστό λόγο. Όταν απενεργοποιήθηκαν ο έλεγχος δικαιωμάτων στο
`RefusePermissionDowngrade` και ο έλεγχος σχήματος, οι έλεγχοι 5 και 7
απέτυχαν και η εκτέλεση τερματίστηκε με κωδικό 1:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Τι κάνει το SDK 2.4.1

Αυτές οι συμπεριφορές προκύπτουν από τις παραπάνω εκτελέσεις και από το
[`McpClientImpl.cs` στην έκδοση v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
Ο αυτοέλεγχος επαληθεύει καθεμία, επομένως οποιαδήποτε αλλαγή στο SDK που τις μεταβάλλει προκαλεί αποτυχία της
εκτέλεσης.

- **Οποιοδήποτε σφάλμα JSON-RPC στη διερεύνηση ενεργοποιεί εναλλακτική μετάβαση,** εκτός από τα `-32020`, `-32021`,
  και `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Αυτό περιλαμβάνει το `-32010`. Το SDK δεν αντιμετωπίζει ειδικά ένα σφάλμα δικαιωμάτων,
  γι' αυτό το εργαστήριο περιτυλίγει το `ConnectAsync`.
- **Οι HTTP 400 και 404 ενεργοποιούν εναλλακτική μετάβαση. Οι άλλες καταστάσεις δεν**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  Μια 401 ή 403 εμφανίζεται ως `HttpRequestException`, επομένως μέσω HTTP το SDK
  αρνείται ήδη να εκλάβει ένα σφάλμα δικαιωμάτων ως ένδειξη εποχής.
- **Ένα χρονικό όριο διερεύνησης ενεργοποιεί εναλλακτική μετάβαση**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Ο client στέλνει επίσης `notifications/cancelled` για τη διερεύνηση.
- **Ένας client με καρφωμένη έκδοση εξακολουθεί να διερευνά,** και μετά προκαλεί `McpException` πριν από το
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Το μήνυμα λέει ότι ο διακομιστής «φαίνεται να απαιτεί τη χειραψία initialize»,
  ακόμη κι όταν η διερεύνηση απορρίφθηκε με `-32010`. Ελέγξτε το ίχνος για να βρείτε την
  πραγματική αιτία.
- **Ένα κενό αποτέλεσμα discover δεν αποτελεί ένδειξη εναλλακτικής μετάβασης.** `{}` προκαλεί
  `JsonException` επειδή λείπουν τα απαιτούμενα `DiscoverResult` μέλη. Ο πίνακας
  του μαθήματος για το stdio θεωρεί «ένα αποτέλεσμα που δεν είναι `DiscoverResult`» ως
  παλιό πρωτόκολλο, και το εργαστήριο Python πραγματοποιεί εναλλακτική μετάβαση. Ο client C# αντίθετα αποτυγχάνει εμφανώς.
- **Ο client δεν επικυρώνει `structuredContent`.** `CallToolAsync`
  επιστρέφει περιεχόμενο που παραβιάζει το `outputSchema` χωρίς σφάλμα. Επικυρώστε το
  μόνοι σας, όπως `TryToolAsync` κάνει.
- **Ο αναγνώστης stdio απορρίπτει γραμμές που δεν είναι JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Ένας ομότιμος κόμβος που γράφει άχρηστα δεδομένα μοιάζει με έναν σιωπηλό, και ο καταγραφέας
  δεν μπορεί να δει αυτές τις γραμμές επειδή βρίσκεται πάνω από τον αναλυτή.

`SchemaCheck` στο `LabPolicy.cs` καλύπτει μόνο τις λέξεις-κλειδιά που χρησιμοποιούν τα σχήματα του lab:
`type`, `enum`, `required`, `properties`, `items`, και το `false` σχήμα. Στην
παραγωγή, χρησιμοποιήστε έναν πλήρη επικυρωτή JSON Schema 2020-12.

## ΜΗ ΕΠΑΛΗΘΕΥΜΕΝΟ

Αυτές οι περιπτώσεις δεν δοκιμάζονται, επομένως αυτό το README δεν διατυπώνει κανέναν ισχυρισμό γι’ αυτές πέρα από
όσα αναφέρει ο πηγαίος κώδικας του SDK:

- **`-32022` με κοινή έκδοση ή χωρίς κοινή έκδοση.** Οι παγωμένοι
  ομότιμοι κόμβοι υποστηρίζουν μόνο μία σύγχρονη έκδοση, επομένως δεν μπορούν να ενεργοποιήσουν τη
  διαδρομή επανάληψης του SDK
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` και `-32021` στο probe.** Κανένας παγωμένος ομότιμος κόμβος δεν τα στέλνει. Ο
  πηγαίος κώδικας επαναφέρει και τα δύο χωρίς εναλλακτική
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, ανακατευθύνσεις και χρονικά όρια HTTP.** `http_peer.py` μόνο
  απαντά με 400, 401 και 403.
- **Linux και macOS.** Ο αυτοέλεγχος πέρασε μόνο στα Windows. Το CI εκτελείται σε
  `ubuntu-24.04`, κάτι που δεν έχει παρατηρηθεί ακόμη για αυτό το έργο.
- **Ψυχρές εκκινήσεις.** Οι ομότιμοι κόμβοι που απαντούν έχουν χρονικό όριο 10 δευτερολέπτων
  `DiscoverProbeTimeout`όπως υποδεικνύει η [C# κάρτα](../../cards/csharp.md) υποδεικνύει.
  Ο αυτοέλεγχος δεν έχει μετρηθεί σε φορτωμένο build agent.
- **OAuth και `subscriptions/listen`.** Το lab δεν καλύπτει κανένα από τα δύο.

Επιστροφή στην [επισκόπηση του μαθήματος](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->