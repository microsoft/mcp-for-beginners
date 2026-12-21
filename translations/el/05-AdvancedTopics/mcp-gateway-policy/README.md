# Πολιτική πύλης: εξουσιοδότηση του αιτήματος που πράγματι προωθεί η πύλη

> Αυτό το μάθημα αφορά την [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Πολλές εγκαταστάσεις MCP τοποθετούν μια πύλη μπροστά από τον διακομιστή. Η πύλη δρομολογεί,
περιορίζει τον ρυθμό και εξουσιοδοτεί την κίνηση, συχνά χωρίς να αναλύει JSON. Από την
έκδοση 2026-07-28, οι πελάτες HTTP αντιγράφουν τη μέθοδο JSON-RPC, το όνομα του εργαλείου ή του πόρου
και επιλεγμένα ορίσματα εργαλείων σε κεφαλίδες HTTP, ώστε οι πύλες να μπορούν να το κάνουν αυτό
με μικρό κόστος. Οι κεφαλίδες αυτές είναι ισχυρισμοί του πελάτη, όχι γεγονότα. Σε αυτό το εργαστήριο,
δημιουργείτε μια πύλη που επιβεβαιώνει ότι οι κεφαλίδες συμφωνούν με το σώμα, πιστοποιεί την αυθεντικότητα του
διακριτικού και κατόπιν εξουσιοδοτεί βάσει του διακριτικού και του σώματος που προωθεί, ποτέ βάσει
μιας κεφαλίδας και μόνο.

Σκεφτείτε την υποδοχή ενός κτιρίου γραφείων. Το αυτοκόλλητο επισκέπτη σας γράφει «3ος όροφος,
συνάντηση με τον Sam». Ο φύλακας ελέγχει ότι το αυτοκόλλητο συμφωνεί με την κράτηση στο
βιβλίο επισκεπτών, ελέγχει την ταυτότητά σας και αποφασίζει βάσει της κράτησης και της
ταυτότητας. Αν το αυτοκόλλητο διαφωνεί με την κράτηση, σας στέλνει πίσω στην υποδοχή,
ενώ ένα αυτοκόλλητο από μόνο του δεν ανοίγει ποτέ μια πόρτα.

## Μαθησιακοί στόχοι

- Ελέγξτε τα `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, και `Mcp-Param-*`
  σε σχέση με το σώμα JSON-RPC και απορρίψτε τυχόν ασυμφωνία με HTTP 400 και `-32020`.
- Προσθέστε επισήμανση σε ένα μη απόρρητο όρισμα εργαλείου με `x-mcp-header`και αναγνωρίστε τις
  επισημάνσεις που απαγορεύει η προδιαγραφή.
- Διαχωρίστε την πιστοποίηση αυθεντικότητας (υπογραφή, εκδότης, κοινό, λήξη) από την
  εξουσιοδότηση (πεδία πρόσβασης)και αποδείξτε ότι οι προβαλλόμενες κεφαλίδες δεν παρέχουν ποτέ πρόσβαση.
- Επιστρέψτε μια πρόκληση `403 insufficient_scope` και έπειτα εκτελέστε μια διαδικασία κλιμάκωσης με όριο που
  ζητά την ένωση των πεδίων πρόσβασης και χειρίζεται την άρνηση του χρήστη.
- Μεταφέρετε τα W3C `traceparent`, `tracestate`και `baggage` μέσω του άλματος MCP σε έναν
  πάροχο κατάντη, αφαιρώντας ενδιάμεσα τα ευαίσθητα δεδομένα baggage.
- Επαναλάβετε μια εγγραφή της οποίας η απόκριση χάθηκε, με νέο αναγνωριστικό αιτήματος και το ίδιο
  κλειδί λειτουργίας, ώστε η εγγραφή να γίνει μόνο μία φορά.

## Προαπαιτούμενα

Ολοκληρώστε τα [Χαιρετισμός MCP προστατευμένος με OAuth](../mcp-oauth2-demo/README.md),
[Δρομολόγηση αιτημάτων εργαλείων MCP](../mcp-routing/README.md)και
[Αιτήματα χωρίς κατάσταση και ρητές λαβές](../../03-GettingStarted/17-stateless-core/README.md).
Το [δείγμα εξουσιοδότησης CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
παρουσιάζει τους ελέγχους κεφαλίδων και RFC 9207 στους οποίους βασίζεται αυτό το εργαστήριο.

| Γλώσσα | Περιβάλλον εκτέλεσης | SDK με σταθερή έκδοση | Οδηγίες |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Λύση Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` και `@modelcontextprotocol/client` 2.4.0 | [Λύση TypeScript](solution/typescript/README.md) |

Δεν χρειάζεστε συνδρομή cloud, πραγματικό πάροχο ταυτότητας ή διαπιστευτήρια
παραγωγής. Όλα εκτελούνται στο `127.0.0.1` με έναν τοπικό εκδότη του οποίου το κλειδί
υπογραφής είναι σκόπιμα δημόσιο, επομένως μην το επαναχρησιμοποιήσετε ποτέ. Η πολιτική Azure API Management
στο τέλος αυτού του μαθήματος είναι μια προαιρετική, μη δοκιμασμένη επιλογή.

## Πώς ρέει το αίτημα

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

Κάθε λύση έχει τα ίδια τέσσερα μέρη:

| Μέρος | Python | TypeScript | Τι κάνει |
| --- | --- | --- | --- |
| Πύλη | `gateway.py` | `src/gateway.ts` | Επικυρώνει, πιστοποιεί την αυθεντικότητα, εξουσιοδοτεί, καταγράφει ένα span και προωθεί ακριβώς τα byte που έλεγξε. |
| Διακομιστής MCP | `server.py` | `src/server.ts` | Εκθέτει τα `get_forecast(region)` και `book_slot(operation_key, region, slot)`, επανελέγχει τα πεδία πρόσβασης και καλεί τον πάροχο. |
| Πελάτης υποδοχής | `client.py` | `src/client.ts` | Αντιγράφει τις κεφαλίδες, κλιμακώνει τα πεδία πρόσβασης, διαδίδει το πλαίσιο ιχνηλάτησης και επαναλαμβάνει με ασφάλεια τις χαμένες αποκρίσεις. |
| Εκδότης εργαστηρίου | `tokens.py` | `src/tokens.ts` | Εκδίδει και επαληθεύει διακριτικά HS256 και εκτελεί μια εικονική διαδικασία συγκατάθεσης και ανταλλαγής κωδικού. |

## Εκτέλεση του εργαστηρίου

Από το [`solution/python`](solution/python/README.md), εγκαταστήστε το SDK με τη σταθερή έκδοση και
εκτελέστε τον πελάτη υποδοχής. Αυτός εκκινεί τον πάροχο, τον διακομιστή MCP και την πύλη
σε ελεύθερες θύρες loopback.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Αναμενόμενη έξοδος:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Έξοδος | Τι δείχνει |
| --- | --- |
| `tools/list` | Κανένα από τα δύο εργαλεία δεν αποκλείεται, οπότε και οι δύο επισημάνσεις `x-mcp-header` είναι έγκυρες. |
| `same_trace` | Το span του διακομιστή μοιράζεται το αναγνωριστικό ίχνους του υπολογιστή υποδοχής. |
| `provider hop` | Ο πελάτης υποδοχής έστειλε `tenant=contoso,user.email=alice@example.com`. Μόνο το μέλος `tenant` που περιλαμβάνεται στη λίστα επιτρεπόμενων έφτασε στον πάροχο. |
| `step-up consent` | Το διακριτικό είχε `forecast:read`. Η πρόκληση `book_slot` ζήτησε `slots:book`και ο πελάτης ζήτησε την ένωση και των δύο. |
| `book_slot` | Η πύλη απέρριψε την πρώτη απόκριση αφού οριστικοποιήθηκε η κράτηση. Η επανάληψη χρησιμοποίησε νέο αναγνωριστικό αιτήματος και το ίδιο κλειδί λειτουργίας, οπότε ο χώρος αποθήκευσης επέστρεψε ξανά την κράτηση αντί να δημιουργήσει δεύτερη. |

Η λύση TypeScript περιέχει μόνο δοκιμές. Από το
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Ελέγξτε τις κεφαλίδες δρομολόγησης σε σχέση με το σώμα

Ένας πελάτης Streamable HTTP στέλνει αυτές τις κεφαλίδες σε κάθε POST. Μια πύλη μπορεί να
τις διαβάσει χωρίς ανάλυση JSON, οπότε πρέπει πρώτα να επιβεβαιώσει ότι είναι αληθείς.

| Κεφαλίδα | Πηγή στο σώμα | Απαιτείται σε |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Κάθε αίτημα |
| `Mcp-Method` | `method` | Κάθε αίτημα |
| `Mcp-Name` | `params.name` | `tools/call` και `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Μια μέθοδος που δεν κατονομάζει τίποτα, όπως `tools/list` ή `server/discover`, δεν έχει
`Mcp-Name`και η πύλη την αποδέχεται:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Αν ξεκινήσετε από ένα έγκυρο αίτημα και αλλάξετε ένα στοιχείο, η πύλη το απορρίπτει
πριν προωθήσει οτιδήποτε. Πρόκειται για τις ίδιες αρνητικές περιπτώσεις που το
[δείγμα ασφαλείας 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
στέλνει στον διακομιστή του:

| Αλλαγή σε έγκυρο αίτημα | Αποτέλεσμα | Δοκιμή Python |
| --- | --- | --- |
| Αφαιρέστε το `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Στείλτε `Mcp-Method: tools/list` με σώμα `tools/call` τύπου | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Στείλτε `tools/call` χωρίς `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Στείλτε `resources/read` με `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Αφαιρέστε το `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Στείλτε `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` με `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Το παραπάνω έγκυρο αίτημα `tools/list` , χωρίς `Mcp-Name`, είναι
`test_tools_list_without_mcp_name_passes`.

Για το `resources/read`, `Mcp-Name` μεταφέρει το URI, για παράδειγμα
`Mcp-Name: forecast://regions`. Μια τιμή που δεν μπορεί να μεταφερθεί ως απλό ASCII χρησιμοποιεί
την τιμή-δείκτη `=?base64?...?=` και η πύλη την αποκωδικοποιεί πριν από τη σύγκριση.

Η πύλη εκτελεί τους ελέγχους της με σταθερή σειρά και κάθε αποτυχία σταματά το
αίτημα πριν προωθηθεί οτιδήποτε:

1. Απόρριψη ενός `Origin` (403)από πρόγραμμα περιήγησης (403), ενός σώματος που δεν είναι JSON (415)ή ενός σώματος άνω των
   64 KB (413).
2. Πιστοποίηση της αυθεντικότητας του διακριτικού bearer (401).
3. Ανάλυση ενός αιτήματος JSON-RPC (`-32700` ή `-32600`).
4. Απόρριψη επαναλαμβανόμενης κεφαλίδας δρομολόγησης, ελλείποντος `MCP-Protocol-Version`
   (`-32020`)ή έκδοσης που δεν υποστηρίζει η πύλη (`-32022`).
5. Έλεγχος των `Mcp-Method` και `Mcp-Name` σε σχέση με το σώμα (`-32020`).
6. Αναζήτηση του εργαλείου ή της μεθόδου στην πολιτική της πύλης. Οτιδήποτε δεν αναφέρεται λαμβάνει
   403 `access_denied`.
7. Έλεγχος κάθε κεφαλίδας `Mcp-Param-*` σε σχέση με τα ορίσματα του εργαλείου (`-32020`).
8. Έλεγχος πεδίων πρόσβασης (403 `insufficient_scope`).
9. Καταγραφή ενός span πύλης και προώθηση των επικυρωμένων byte.

Μια κεφαλίδα που διαφωνεί με το σώμα λαμβάνει HTTP 400 και σφάλμα JSON-RPC,
για παράδειγμα:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Αντιγραφή μη απόρρητου ορίσματος με `Mcp-Param-Region`

Ένας διακομιστής μπορεί να ζητήσει από τους πελάτες να αντιγράψουν ένα όρισμα εργαλείου σε μια `Mcp-Param-{Name}`
κεφαλίδα. Η περιοχή πρόγνωσης δεν είναι απόρρητη, οπότε ο διακομιστής Python την επισημαίνει:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` επιστρέφει τότε αυτό το σχήμα ιδιότητας και ο πελάτης στέλνει
`Mcp-Param-Region: north` σε κάθε κλήση:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Η προδιαγραφή καθιστά μια επισήμανση άκυρη όταν η τιμή της είναι κενή, δεν είναι
διακριτικό RFC 9110 ή επαναλαμβάνει άλλη επισήμανση χωρίς διάκριση πεζών-κεφαλαίων. Είναι
επίσης άκυρη σε παράμετρο `number`, `object`, ή `array` ή σε ιδιότητα
στην οποία η πρόσβαση γίνεται μέσω `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
ή `$ref`. Οι πελάτες πρέπει να αφαιρούν ένα εργαλείο με άκυρη επισήμανση από τη
λίστα εργαλείων τους. Το SDK της Python προχωρά περισσότερο και αρνείται να καταχωρίσει το εργαλείο.

> [!IMPORTANT]
> Οι διακομιστές μεσολάβησης, οι εξισορροπητές φορτίου και τα αρχεία καταγραφής μπορούν να δουν τις τιμές των κεφαλίδων. Μην επισημαίνετε ποτέ
> κωδικό πρόσβασης, κλειδί API, διακριτικό ή προσωπικά δεδομένα. Η προδιαγραφή ορίζει ότι οι διακομιστές
> **ΔΕΝ ΘΑ ΠΡΕΠΕΙ** να το κάνουν αυτό.

Η πύλη προωθεί επίσης μια κεφαλίδα `Mcp-Param-*` που δεν αναγνωρίζει, όπως απαιτεί η
προδιαγραφή, αλλά αυτή η κεφαλίδα δεν αλλάζει ποτέ μια απόφαση πολιτικής.

## Πιστοποιήστε πρώτα την αυθεντικότητα και έπειτα εξουσιοδοτήστε βάσει του σώματος

Η πύλη εκτελεί δύο ξεχωριστούς ελέγχους και μια δοκιμή καλύπτει κάθε αποτυχία
ξεχωριστά.

**Πιστοποίηση αυθεντικότητας** απαντά στην ερώτηση «Ποιος καλεί;». Η πύλη επαληθεύει την
υπογραφή, τα `iss`, `aud`και `exp`. Ένα διακριτικό από άλλον εκδότη αποτυγχάνει ακόμη
κι όταν περιέχει κάθε πεδίο πρόσβασης, ενώ ένα διακριτικό που εκδόθηκε για άλλον πόρο αποτυγχάνει
επειδή το κοινό πρέπει να είναι το URL αυτής της πύλης. Και τα δύο λαμβάνουν 401 `invalid_token`.
Ένα αίτημα χωρίς διακριτικό λαμβάνει 401 χωρίς κωδικό σφάλματος, καθώς και `scope` και
`resource_metadata` ώστε ο πελάτης να γνωρίζει από πού να ξεκινήσει:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Εξουσιοδότηση** απαντά στην ερώτηση «Μπορεί αυτός ο καλών να κάνει ό,τι ζητά το σώμα;». Η πύλη
διαβάζει το όνομα του εργαλείου από το σώμα (αφού επιβεβαιώσει ότι οι κεφαλίδες συμφωνούν με αυτό) και
αναζητά το απαιτούμενο πεδίο πρόσβασης. Το `slots:admin` συνεπάγεται το `slots:book`, επειδή οι
διακομιστές πρέπει να λαμβάνουν υπόψη τις ιεραρχίες πεδίων πρόσβασης. Ένα πεδίο που λείπει προκαλεί μία
πρόκληση που παραθέτει όλα τα πεδία πρόσβασης που χρειάζεται η λειτουργία:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Οι προβαλλόμενες κεφαλίδες δεν εξουσιοδοτούν ποτέ. Ένα αίτημα του οποίου οι κεφαλίδες κατονομάζουν το
`get_forecast` ενώ το σώμα καλεί το `book_slot` αποτυγχάνει στον έλεγχο κεφαλίδων πριν
εκτελεστεί οποιαδήποτε λογική πεδίων πρόσβασης. Η ταυτότητα του καλούντος προέρχεται μόνο από τον ισχυρισμό `sub`
του διακριτικού. Η πύλη αγνοεί το `clientInfo` και προωθεί μόνο μια λίστα επιτρεπόμενων
κεφαλίδων, οπότε μια κεφαλίδα όπως η `X-User: admin` δεν φτάνει ποτέ στον διακομιστή.

Ο διακομιστής MCP επανεπικυρώνει το ίδιο διακριτικό και επανελέγχει τα πεδία πρόσβασης, οπότε ένα αίτημα
που παρακάμπτει την πύλη εξακολουθεί να μην μπορεί να κάνει περισσότερα από όσα επιτρέπει το διακριτικό του. Όταν ο
διακομιστής καλεί τον πάροχο, χρησιμοποιεί τα δικά του διαπιστευτήρια, ποτέ το διακριτικό του χρήστη.

## Κλιμάκωση όταν λείπει ένα πεδίο πρόσβασης

Όταν ο πελάτης υποδοχής λαμβάνει `403 insufficient_scope`, κάνει τα εξής:

1. Διαβάζει το `scope` από την πρόκληση.
2. Ζητά την ένωση των πεδίων πρόσβασης που ζήτησε νωρίτερα και των πεδίων
   της πρόκλησης. Στην Python, το `union_scopes()` από το `mcp.client.auth.utils` το κάνει αυτό.
3. Εκτελεί τη διαδικασία συγκατάθεσης. Ο εκδότης του εργαστηρίου καλεί μια συνάρτηση επανάκλησης συγκατάθεσης που μια δοκιμή μπορεί να ρυθμίσει
   ώστε να εγκρίνει, να αρνείται ή να παραχωρεί μόνο ορισμένα πεδία πρόσβασης.
4. Επικυρώνει `iss` στην απόκριση εξουσιοδότησης σε σύγκριση με τον καταγεγραμμένο εκδότη
   πριν εξαργυρώσει τον κωδικό (RFC 9207).
5. Επαναλαμβάνει μία φορά το αρχικό αίτημα με το νέο διακριτικό και ένα νέο αναγνωριστικό αιτήματος.

Ο πελάτης επιτρέπει μία αναβάθμιση εξουσιοδότησης για κάθε διακομιστή και λειτουργία. Αν ο χρήστης
αρνηθεί, ο πελάτης εμφανίζει `StepUpDeclined`, διατηρεί το υπάρχον διακριτικό του και
δεν ζητά ξανά εξουσιοδότηση για αυτήν τη λειτουργία. Οι κλήσεις που είχε ήδη επιτρέψει το παλιό διακριτικό
συνεχίζουν να λειτουργούν. Αν ο εκδότης εκχωρήσει μόνο ορισμένα από τα πεδία εφαρμογής, η επανάληψη
αποτυγχάνει ξανά και ο πελάτης σταματά αντί να συνεχίσει σε βρόχο.

> [!NOTE]
> Ο εκδότης του εργαστηρίου δεν διαθέτει ανακατεύθυνση προγράμματος περιήγησης, PKCE, εντοπισμό ή εγγραφή πελάτη.
> Εμφανίζει μόνο τη συγκατάθεση, την ένωση `iss`και τη λογική επανάληψης. Χρησιμοποιήστε
> το [παράδειγμα εξουσιοδότησης CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> ή έναν πραγματικό πάροχο ταυτότητας για την πλήρη ροή κώδικα εξουσιοδότησης.

## Μεταφέρετε ένα ίχνος σε όλη τη διαδρομή MCP

Ο κεντρικός υπολογιστής τοποθετεί το πλαίσιο ιχνηλάτησης W3C στο `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Κάθε άλμα ξεκινά ένα θυγατρικό εύρος με το ίδιο αναγνωριστικό ίχνους και νέο αναγνωριστικό εύρους:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Τα εύρη του πυλωρού και του διακομιστή είναι αδέλφια, επειδή ο πυλωρός προωθεί το
σώμα χωρίς αλλαγές, επομένως το `_meta.traceparent` εξακολουθεί να ονομάζει το εύρος του κεντρικού υπολογιστή. Για να γίνει ο
πυλωρός γονέας του διακομιστή, θα έπρεπε να ξαναγράψει το σώμα που μόλις
επικύρωσε.

Στο άλμα προς τον πάροχο, ο διακομιστής στέλνει το ίχνος σε τυπικές κεφαλίδες HTTP. Προωθεί
το `tracestate` μόνο όταν είναι `traceparent` αναλυμένο και διατηρεί μόνο
κλειδιά baggage που περιλαμβάνονται στη λίστα επιτρεπόμενων. Αφαιρεί τις ιδιότητες μελών που χωρίζονται με ελληνικά ερωτηματικά,
επειδή η λίστα επιτρεπόμενων κλειδιών δεν εξουσιοδοτεί αυτές τις ιδιότητες. Αυτό απορρίπτει
`user.email` και ως ξεχωριστό μέλος και ως ιδιότητα του `tenant`. Ένα κακοσχηματισμένο
`traceparent` δεν προκαλεί αποτυχία της κλήσης. Ο διακομιστής ξεκινά ένα νέο ίχνος και απορρίπτει
`tracestate`, όπως απαιτεί το W3C Trace Context.

## Επαναλάβετε ένα αίτημα που έχασε την απόκρισή του χωρίς δεύτερη παρενέργεια

Στις 2026-07-28, μια κατεστραμμένη ροή απόκρισης χάνει το αίτημα που βρίσκεται σε εξέλιξη. Δεν υπάρχει
επανάληψη `Last-Event-ID` αποστολής. Ο πελάτης πρέπει να στείλει ξανά το αίτημα με νέο
αναγνωριστικό αιτήματος, επομένως η εφαρμογή σας πρέπει να καθιστά ασφαλή την επανάληψη.

Ο δοκιμαστικός πυλωρός προωθεί μια κλήση `book_slot` και αφήνει την κράτηση να ολοκληρωθεί,
και έπειτα επιστρέφει μια κενή ροή συμβάντων. Ο πελάτης δεν βλέπει απόκριση και εμφανίζει
`ResponseLost`. Στη συνέχεια στέλνει τα ίδια ορίσματα, συμπεριλαμβανομένου του ίδιου
`operation_key`, με νέο αναγνωριστικό JSON-RPC. Το κατάστημα κρατήσεων χρησιμοποιεί ως κλειδί τον καλούντα
και το κλειδί λειτουργίας, οπότε επιστρέφει την πρώτη κράτηση με `replayed: true`
αντί να κάνει νέα κράτηση. Μια αντίστοιχη δοκιμή δείχνει ότι ένα νέο κλειδί θα έκανε
δύο κρατήσεις, ενώ μια άλλη δείχνει ότι η επαναχρησιμοποίηση κλειδιού με διαφορετικά ορίσματα αποτυγχάνει.

> [!TIP]
> Δημιουργήστε το κλειδί λειτουργίας μία φορά για κάθε πρόθεση χρήστη, πριν από την πρώτη
> προσπάθεια, και επαναχρησιμοποιήστε το σε κάθε επανάληψη αυτής της πρόθεσης.

## Κανονιστικές απαιτήσεις και πρακτική εργαστηρίου

| Κανόνας | Επίπεδο | Πηγή | Τεκμήρια εργαστηρίου |
| --- | --- | --- | --- |
| Στέλνετε `Mcp-Method` σε κάθε αίτημα και `Mcp-Name` σε `tools/call`, `resources/read`, καθώς και `prompts/get` | ΥΠΟΧΡΕΩΤΙΚΟ | [Τυπικές κεφαλίδες αιτήματος](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Δοκιμές δρομολόγησης |
| Απορρίψτε με 400 μια κεφαλίδα δρομολόγησης που λείπει ή δεν ταιριάζει και `-32020` | ΠΡΕΠΕΙ | [Επικύρωση από τον διακομιστή](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Δοκιμές δρομολόγησης |
| Ένας ενδιάμεσος που βασίζεται σε αντικατοπτρισμένες κεφαλίδες απορρίπτει την απουσία ή μια παλαιότερη έκδοση | ΣΥΝΙΣΤΑΤΑΙ | [Επικύρωση από τον διακομιστή](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Δοκιμές εκδόσεων |
| Οι διακομιστές μπορούν να προσθέτουν σχολιασμούς σε παραμέτρους· οι πελάτες τους αντικατοπτρίζουν και απορρίπτουν εργαλεία με μη έγκυρους σχολιασμούς | ΕΠΙΤΡΕΠΕΤΑΙ / ΠΡΕΠΕΙ | [Προσαρμοσμένες κεφαλίδες από παραμέτρους εργαλείων](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` δοκιμές |
| Μην προσθέτετε σχολιασμούς σε ευαίσθητες παραμέτρους | ΔΕΝ ΣΥΝΙΣΤΑΤΑΙ | [Εργαλεία: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` είναι η μόνη τιμή με σχολιασμό |
| Επικυρώνετε τις τιμές κεφαλίδων σε σύγκριση με το σώμα· προωθείτε μη αναγνωρισμένες `Mcp-Param-*` κεφαλίδες | ΠΡΕΠΕΙ | [Συμπεριφορά διακομιστή για προσαρμοσμένες κεφαλίδες](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` δοκιμές |
| Επικυρώστε την κεφαλίδα `Origin` και απορρίψτε μια μη έγκυρη με 403 | ΠΡΕΠΕΙ | [Ασφάλεια και τελικό σημείο](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Δοκιμή Origin |
| Επικυρώστε το κοινό του διακριτικού· επιστρέψτε 401 για μη έγκυρο ή ληγμένο διακριτικό | ΠΡΕΠΕΙ | [Χειρισμός διακριτικού](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Δοκιμές ελέγχου ταυτότητας |
| Μην προωθείτε το διακριτικό του πελάτη σε API ανάντη | ΔΕΝ ΠΡΕΠΕΙ | [Ζητήματα ασφάλειας](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Δοκιμή διαπιστευτηρίων παρόχου |
| Επιστρέψτε 403 με `insufficient_scope`, `scope`και `resource_metadata`, αναφέροντας όλα τα απαιτούμενα πεδία εφαρμογής σε μία πρόκληση | ΣΥΝΙΣΤΑΤΑΙ | [Σφάλματα ανεπαρκούς πεδίου εφαρμογής κατά τον χρόνο εκτέλεσης](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Δοκιμές πεδίων εφαρμογής |
| Λάβετε υπόψη τις ιεραρχίες πεδίων εφαρμογής | ΠΡΕΠΕΙ | [Ροή αναβάθμισης εξουσιοδότησης](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` δοκιμή |
| Ζητήστε την ένωση των πεδίων εφαρμογής, επαναλάβετε το πολύ λίγες φορές και παρακολουθείτε τις προσπάθειες | ΣΥΝΙΣΤΑΤΑΙ | [Ροή αναβάθμισης εξουσιοδότησης](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Δοκιμές αναβάθμισης |
| Επικυρώστε το παρόν `iss` πριν εξαργυρώσετε τον κωδικό | ΠΡΕΠΕΙ | [Επικύρωση απόκρισης εξουσιοδότησης](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Δοκιμές RFC 9207 |
| Όταν υπάρχει, `traceparent`, `tracestate`και `baggage` ακολουθούν τις μορφές W3C | ΠΡΕΠΕΙ | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Δοκιμές ιχνών |
| Εκδώστε ξανά ένα αίτημα από κατεστραμμένη ροή με νέο αναγνωριστικό αιτήματος | ΠΡΕΠΕΙ | [Στοιχείο αρχείου αλλαγών 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Δοκιμές απωλεσθεισών αποκρίσεων |
| Απαγορεύστε άγνωστα εργαλεία, επιτρέψτε μόνο επιτρεπόμενες προωθούμενες κεφαλίδες, φιλτράρετε το baggage, χρησιμοποιήστε κλειδί λειτουργίας | Πρακτική | Αυτό το εργαστήριο | Όλες οι ομάδες δοκιμών |

## Αντιστοίχιση των ελέγχων στο Azure API Management (προαιρετικό)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) παρουσιάζει σχηματικά τους ίδιους ελέγχους ως πολιτική Azure API
Management, σύμφωνα με το
[Ρύθμιση του ορίου APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Χρησιμοποιεί `validate-jwt` για έλεγχο ταυτότητας, αναλύει το σώμα με
`preserveContent: true`, συγκρίνει `Mcp-Method`, `Mcp-Name`και
`Mcp-Param-Region` με το σώμα, ελέγχει τα πεδία εφαρμογής από το επικυρωμένο διακριτικό και
προωθεί το αίτημα με `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` είναι μια μη δοκιμασμένη προαιρετική άσκηση. Δεν αναπτύχθηκε ούτε εκτελέστηκε. Δοκιμάστε
> την σε μια μη παραγωγική παρουσία του API Management πριν βασιστείτε σε αυτήν. Οι
> δοκιμές Python και TypeScript αποτελούν τη συμπεριφορά αναφοράς.

## Διαφορές SDK που θα παρατηρήσετε

- **Μη έγκυροι σχολιασμοί:** Η Python εμφανίζει `InvalidSignature` κατά την εγγραφή
  του εργαλείου. Η TypeScript 2.4.0 καταγράφει μια προειδοποίηση και το εγγράφει ούτως ή άλλως, επομένως η
  δοκιμή TypeScript ελέγχει τον ίδιο τον σαρωτή σχολιασμών του πυλωρού.
- **Έλεγχοι δρομολόγησης:** Η `classify_inbound_request()` της Python ελέγχει `Mcp-Name`.
  Το SDK της TypeScript διατηρεί τους ελέγχους παρουσίας και ονόματος εσωτερικούς, επομένως ο
  `src/gateway.ts` τους εκτελεί μόνος του.
- **Πρόκληση για απόν διακριτικό:** Και οι δύο πυλωροί του εργαστηρίου δεν στέλνουν κωδικό σφάλματος όταν λείπει το
  διακριτικό, όπως συνιστά η ενότητα 3.1 του RFC 6750. Το ίδιο το SDK TypeScript
  προσθέτει `requireBearerAuth` το `invalid_token`.
- **Τοπολογία:** Η Python εκτελεί τον πυλωρό, τον διακομιστή και τον πάροχο ως τρεις
  ακροατές loopback. Η TypeScript εκτελεί μόνο τον πυλωρό σε loopback και καλεί
  τον διακομιστή και τον πάροχο εντός διεργασίας.

## Επαλήθευση της συμπεριφοράς

Η Python έχει 44 δοκιμές στο `test_gateway.py`και η TypeScript έχει 27 δοκιμές στο
`test/gateway.test.ts`. Εκτελούνται χωρίς σύνδεση και χρησιμοποιούν προσωρινές θύρες loopback.

| Κριτήριο | Δοκιμή Python | Δοκιμή TypeScript |
| --- | --- | --- |
| Ένα έγκυρο αίτημα χωρίς `Mcp-Name` περνά | `test_tools_list_without_mcp_name_passes` | «Η tools/λίστα χωρίς Mcp-Name περνά» |
| `Mcp-Name` είναι το URI στο `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Δεν μεταφέρθηκε |
| Απουσία ή ασυμφωνία του `Mcp-Method` επιστρέφει 400 και `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | «Η απουσία του Mcp-Method απορρίπτεται με 400 και -32020», «Το Mcp-Method που διαφωνεί με το σώμα απορρίπτεται» |
| Απουσία ή ασυμφωνία του `Mcp-Name` απορρίπτεται και δεν προωθείται | `test_missing_mcp_name_on_tools_call_rejected` | «Το Mcp-Name που διαφωνεί με το σώμα απορρίπτεται και δεν προωθείται», «Μια κλήση tools/χωρίς Mcp-Name απορρίπτεται και δεν προωθείται» |
| Ελέγχεται η έκδοση πρωτοκόλλου | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | «Η απουσία έκδοσης πρωτοκόλλου δίνει -32020 και μια παλαιότερη έκδοση δίνει -32022» |
| Επαναλαμβανόμενες κεφαλίδες, `Origin`και GET απορρίπτονται | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | «Μια επαναλαμβανόμενη κεφαλίδα δρομολόγησης απορρίπτεται» |
| Ένας έγκυρος `Mcp-Param-Region` σχολιασμός αντικατοπτρίζεται και επικυρώνεται | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | «Το παρατιθέμενο σχήμα περιλαμβάνει x-mcp-header και ο πελάτης SDK το αντικατοπτρίζει» |
| Ένας μη έγκυρος σχολιασμός απορρίπτεται | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | «Έγκυροι και μη έγκυροι σχολιασμοί x-mcp-header» |
| Μια κεφαλίδα/ασυμφωνία με το σώμα ή απουσία της `Mcp-Param` κεφαλίδας απορρίπτεται | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | «Μια κεφαλίδα Region που διαφωνεί με το σώμα απορρίπτεται και δεν προωθείται», «Μια κεφαλίδα Region που λείπει απορρίπτεται» |
| Μια μη αναγνωρισμένη `Mcp-Param` κεφαλίδα προωθείται και δεν παρέχει καμία εξουσιοδότηση | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Δεν μεταφέρθηκε |
| Έλεγχος ταυτότητας: απόν διακριτικό, εκδότης, κοινό, λήξη, υπογραφή | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | «Ένα απόν διακριτικό λαμβάνει 401 με μεταδεδομένα πόρου και χωρίς κωδικό σφάλματος», «Ένα διακριτικό από λάθος εκδότη λαμβάνει 401 ακόμη και με όλα τα πεδία εφαρμογής», «Ένα διακριτικό για άλλο πόρο λαμβάνει 401», «Ένα ληγμένο διακριτικό λαμβάνει 401» |
| Εξουσιοδότηση: πεδία εφαρμογής, ανεξάρτητα από τον εκδότη | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | «Ένα απόν πεδίο εφαρμογής λαμβάνει 403 insufficient_scope με το πεδίο εφαρμογής προς αίτηση» |
| Οι προβαλλόμενες κεφαλίδες και το `clientInfo` δεν παρέχουν εξουσιοδότηση | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | «Οι προβαλλόμενες κεφαλίδες δεν παρέχουν εξουσιοδότηση: οι κεφαλίδες ονομάζουν ένα επιτρεπόμενο εργαλείο, ενώ το σώμα ονομάζει άλλο», «Η ταυτότητα προκύπτει από το διακριτικό, όχι από το clientInfo ή μια κεφαλίδα» |
| Ο διακομιστής επανελέγχει τα πεδία εφαρμογής | `test_server_rechecks_scope_when_gateway_bypassed` | «Ο διακομιστής επανελέγχει τα πεδία εφαρμογής όταν παρακάμπτεται ο πυλωρός» |
| Αναβάθμιση: πρόκληση, συγκατάθεση, ένωση, μία επανάληψη | `test_step_up_challenge_consent_union_and_single_retry` | «Πρόκληση, συγκατάθεση, ένωση πεδίων εφαρμογής και μία επανάληψη» |
| Η άρνηση αναβάθμισης διατηρεί την υπάρχουσα πρόσβαση και δεν προκαλεί βρόχο | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | «Η άρνηση διατηρεί την υπάρχουσα πρόσβαση και δεν προκαλεί βρόχο» |
| Οι επαναλήψεις αναβάθμισης είναι περιορισμένες | `test_step_up_bounded_when_issuer_grants_subset` | «Οι επαναλήψεις είναι περιορισμένες όταν ο εκδότης εκχωρεί μόνο ένα υποσύνολο» |
| RFC 9207 `iss` ελέγχεται πριν από την ανταλλαγή κωδικού | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | «RFC 9207: λάθος ή απόν iss σταματά τη διαδικασία πριν από την ανταλλαγή διακριτικού» |
| Ίδιο αναγνωριστικό ίχνους και σωστές γονικές συνδέσεις προς τον πάροχο | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | «Ίδιο αναγνωριστικό ίχνους, νέα αναγνωριστικά εύρους, διατήρηση του tracestate, απόρριψη ευαίσθητου baggage» |
| `tracestate` διατηρείται, απορρίπτεται το ευαίσθητο baggage, δεν προωθείται το διακριτικό χρήστη | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | «Ίδιο αναγνωριστικό ίχνους, νέα αναγνωριστικά εύρους, διατήρηση του tracestate, απόρριψη ευαίσθητου baggage» |
| Ένα κακοσχηματισμένο `traceparent` ξεκινά ένα νέο ίχνος | `test_malformed_traceparent_starts_new_trace_not_rejected` | «Ένα κακοσχηματισμένο traceparent ξεκινά νέο ίχνος αντί να προκαλεί αποτυχία της κλήσης» |
| Απώλεια απόκρισης: νέο αναγνωριστικό, ίδιο κλειδί, μία παρενέργεια, χωρίς `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | «Νέο αναγνωριστικό αιτήματος, ίδιο κλειδί λειτουργίας, μία κράτηση» |
| Μια χαμένη απόκριση χωρίς να απομένουν προσπάθειες επανάληψης προκαλεί `ResponseLost` | `test_fresh_key_retry_would_double_book` | «Μια χαμένη απόκριση εμφανίζεται ως ResponseLost όταν εξαντληθούν οι προσπάθειες επανάληψης» |
| Ένα νέο κλειδί καταχωρίζει δύο φορές, ενώ η επαναχρησιμοποίηση ενός κλειδιού με νέα ορίσματα αποτυγχάνει | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Δεν έχει μεταφερθεί |
| Το τεκμηριωμένο αποτέλεσμα επίδειξης αντιστοιχεί | `test_documented_demo_output` | Δεν εφαρμόζεται |

## Τι δεν καλύπτει αυτό το εργαστήριο

- Έναν πραγματικό πάροχο ταυτότητας, ανακατευθύνσεις προγράμματος περιήγησης, PKCE, ανακάλυψη
  διακομιστή εξουσιοδότησης, εγγραφή πελάτη και διακριτικά ανανέωσης.
- Ένα SDK και έναν εξαγωγέα OpenTelemetry. Το εργαστήριο καταγράφει τα spans στη μνήμη, ώστε οι δοκιμές
  να μπορούν να τα ελέγξουν.
- Προσωρινή αποθήκευση αποκρίσεων στην πύλη. Ελέγξτε την `cacheScope` πριν ένας
  κοινόχρηστος ενδιάμεσος διακομιστής την αποθηκεύσει στην κρυφή μνήμη.
- Την επέκταση Tasks, τον περιορισμό ρυθμού και τη διαχείριση κλειδιών σε περιβάλλον παραγωγής.

## Προέλευση πηγών

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, και
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (απορρίπτει ένα μη έγκυρο `x-mcp-header` κατά την εγγραφή) και
  `src/mcp/client/auth/utils.py` (`union_scopes` και
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) και
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Τα μοτίβα του εργαστηρίου ακολουθούν `02-Security/samples/cimd-dcr-auth` σε αυτό το
  αποθετήριο, χωρίς να το τροποποιούν.
- [Μεταφορά Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Εξουσιοδότηση](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  και το [αρχείο αλλαγών της 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), και
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Επιστροφή στα [μαθήματα για τα προχωρημένα θέματα](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->