# Ποιος εξέδωσε αυτό το διακριτικό και για ποιον προορίζεται;

> Αυτό το μάθημα αφορά την [Προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Κάθε διακριτικό πρόσβασης απαντά σε δύο ερωτήματα: ποιος το εξέδωσε και για ποιον προορίζεται. Σε
αυτό το εργαστήριο εκτελείτε, παράλληλα, τρεις τρόπους λήψης διακριτικού για έναν διακομιστή MCP,
με τοπικά δεδομένα δοκιμών. Έπειτα εξετάζετε τον εκδότη (`iss`)του, το υποκείμενο
(`sub`)και το κοινό (`aud`)του, και παρακολουθείτε τους διακομιστές να απορρίπτουν διακριτικά που
απαντούν λανθασμένα σε ένα από τα δύο ερωτήματα.

Σκεφτείτε ένα κτίριο γραφείων. Ένα **σήμα επισκέπτη** είναι ανάθεση δικαιωμάτων χρήστη: η υποδοχή
το εκδίδει για έναν επισκέπτη και έναν όροφο, αφού ο επισκέπτης συνδεθεί. Ένα **διαβατήριο
οχήματος διανομής** είναι διαπιστευτήρια πελάτη: επιτρέπει την είσοδο ενός οχήματος, αλλά κανένα πρόσωπο δεν βρίσκεται πίσω
του, οπότε δεν μπορεί να ανοίξει το γραφείο κανενός. Ένα **σήμα υπαλλήλου** που εκδίδεται από τα κεντρικά
γραφεία είναι η Εξουσιοδότηση υπό Διαχείριση Επιχείρησης (EMA): τα κεντρικά γραφεία εγγυώνται για τον
υπάλληλο και η τοπική υποδοχή ανταλλάσσει εκείνη την επιστολή με σήμα ορόφου. Κανείς
δεν χρησιμοποιεί την επιστολή των κεντρικών γραφείων για να ανοίξει απευθείας μια πόρτα.

Το εργαστήριο καλύπτει δύο επεκτάσεις εξουσιοδότησης σταθερής κατάστασης, μία αλλαγή στον τρόπο με τον οποίο οι πελάτες
εντοπίζουν μεταδεδομένα και τους ελέγχους που αποτρέπουν την κακή χρήση των διακριτικών:

- [Εξουσιοδότηση υπό Διαχείριση Επιχείρησης](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, σταθερή)
- [Διαπιστευτήρια πελάτη OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, σταθερή)
- [Εντοπισμός διακομιστή εξουσιοδότησης](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  για εκδότες με διαδρομή (SEP-2351)
- [Διακριτικά ανανέωσης](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  που ο διακομιστής εξουσιοδότησης μπορεί να αρνηθεί να εκδώσει (SEP-2207)
- Έλεγχοι εκδότη στην απόκριση εξουσιοδότησης
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), και διαπιστευτήρια
  πελάτη που διατηρούνται ανά εκδότη

> [!IMPORTANT]
> Όλα εδώ είναι εκπαιδευτικά δεδομένα δοκιμών. Ο πάροχος ταυτότητας, οι διακομιστές
> εξουσιοδότησης και οι διακομιστές MCP είναι αντικείμενα Python που υπογράφουν διακριτικά με προσωρινά
> κλειδιά ES256 και σταθερό ρολόι. Τα αιτήματα δεν εγκαταλείπουν ποτέ τη διεργασία. Μην αντιγράψετε τα
> δεδομένα δοκιμών σε περιβάλλον παραγωγής. Χρησιμοποιήστε τον πάροχο ταυτότητάς σας και το MCP SDK.

## Μαθησιακοί στόχοι

- Να σχεδιάζετε τις τρεις ροές: ανάθεση δικαιωμάτων χρήστη με κωδικό εξουσιοδότησης και PKCE,
  επικοινωνία μηχανής με μηχανή (M2M) με την επέκταση διαπιστευτηρίων πελάτη και την
  ανταλλαγή μιας βεβαίωσης ταυτότητας με διακριτικό πρόσβασης.
- Να κατονομάζετε τον εκδότη, το υποκείμενο και το κοινό κάθε διακριτικού σε κάθε ροή και
  να εξηγείτε γιατί το διακριτικό ID, το ID-JAG και το διακριτικό πρόσβασης έχουν τρία
  διαφορετικά κοινά.
- Να συγκρίνετε μια ταυτότητα υπηρεσίας με έναν χρήστη που έχει ανατεθεί μέσω του εταιρικού
  παρόχου ταυτότητας (IdP).
- Να εντοπίζετε πότε ένας διακομιστής εξουσιοδότησης δεν ανακοινώνει μια επέκταση και να επιστρέφετε
  στη βασική ροή ή να αποτυγχάνετε με ομαλό τρόπο.
- Να δημιουργείτε τις διευθύνσεις URL μεταδεδομένων για εκδότη με διαδρομή, με τη σειρά που απαιτεί το MCP.
- Να χειρίζεστε έναν διακομιστή εξουσιοδότησης που αρνείται να εκδώσει διακριτικό ανανέωσης,
  χωρίς να ζητάτε περισσότερη πρόσβαση.
- Να διακρίνετε τους τρεις ελέγχους εκδότη: τον εκδότη μεταδεδομένων, τον εκδότη της απόκρισης εξουσιοδότησης
  και τον εκδότη του διακριτικού πρόσβασης.
- Να διατηρείτε τα διαπιστευτήρια πελάτη με κλειδί τον εκδότη του διακομιστή εξουσιοδότησης και να εγγράφεστε με
  τη συνιστώμενη σειρά.

## Προαπαιτούμενα

Διαβάστε τις ενότητες OAuth της [Ασφάλειας MCP](../../02-Security/README.md). Το
[μάθημα Entra ID](../mcp-security-entra/README.md) και η
[επίδειξη OAuth 2.0](../mcp-oauth2-demo/README.md) παρουσιάζουν έναν πραγματικό μισθωτή και έναν διακομιστή εξουσιοδότησης Spring.
Αυτό το εργαστήριο δεν χρειάζεται κανένα από τα δύο.

| Γλώσσα | Περιβάλλον εκτέλεσης | Καρφιτσωμένο SDK | Οδηγίες |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Λύση Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Κανένα· TypeScript `6.0.3` για τη διαδικασία δόμησης | [Λύση TypeScript](solution/typescript/README.md) |
| HTTP | Οποιοδήποτε πρόγραμμα προβολής Markdown | Κανένα | [Απομαγνητοφωνήσεις](#run-the-lab) |

Δεν απαιτούνται πόροι cloud, λογαριασμοί ή πρόσβαση στο δίκτυο. Η υλοποίηση
TypeScript εκτελεί το βασικό συμβόλαιο με τους ίδιους τοπικούς εκδότες. Δεν επαναλαμβάνει
κάθε δοκιμή Python· δείτε το README της.

Υπολογίστε 60 έως 90 λεπτά.

## Γνωρίστε τα μέρη

| Μέρος | Αναγνωριστικό | Ρόλος |
| --- | --- | --- |
| Εταιρικός IdP | `https://idp.example.com` | Συνδέει χρήστες και εκδίδει διακριτικά ID και ID-JAG |
| Διακομιστής εξουσιοδότησης MCP, μισθωτής 1 | `https://auth.example.com/tenant1` | Εκδίδει διακριτικά πρόσβασης και για τους δύο διακομιστές MCP. Ο εκδότης του έχει διαδρομή. |
| Διακομιστής εξουσιοδότησης MCP, μισθωτής 2 | `https://auth.example.com/tenant2` | Χρησιμοποιείται μόνο όταν μεταφέρεται ο διακομιστής σημειώσεων |
| Διακομιστής MCP A | `https://mcp.example.com/notes` | Εργαλεία σημειώσεων: `list_my_notes`, `create_note`, `index_stats` |
| Διακομιστής MCP B | `https://mcp.example.com/reports` | Εργαλείο αναφορών: `nightly_summary` |
| Χρήστες | `00u-alice` (οικονομικών), `00u-bob` (πωλήσεων) | Η εταιρική πολιτική παρέχει στην ομάδα οικονομικών δικαιώματα ανάγνωσης και εγγραφής, και στην ομάδα πωλήσεων μόνο ανάγνωσης |

Οι πελάτες είναι `notes-desktop` (μια εφαρμογή υπολογιστή στην οποία συνδέεται ένας χρήστης),
`notes-agent` (ένας πράκτορας AI για τον οποίο εγγυάται ο εταιρικός IdP), και δύο υπηρεσίες
χωρίς χρήστη: `notes-indexer` και `nightly-report-bot`.

## Τρεις τρόποι λήψης διακριτικού πρόσβασης

### Ανάθεση δικαιωμάτων χρήστη με κωδικό εξουσιοδότησης και PKCE

Αυτή είναι η βασική ροή MCP. Η Alice χρησιμοποιεί μια εφαρμογή υπολογιστή. Η εφαρμογή στέλνει το πρόγραμμα περιήγησής της
στον διακομιστή εξουσιοδότησης MCP με πρόκληση PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) και μια `resource`
παράμετρο ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) που κατονομάζει τον
διακομιστή MCP. Το διακριτικό πρόσβασης που επιστρέφεται αφορά την Alice και προορίζεται για εκείνον τον συγκεκριμένο
διακομιστή.

```mermaid
sequenceDiagram
    autonumber
    participant U as Alice in a browser
    participant C as notes-desktop
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    C->>RS: tools/call list_my_notes, no token
    RS-->>C: 401 with resource_metadata URL
    C->>RS: GET protected resource metadata (RFC 9728)
    RS-->>C: authorization_servers, scopes_supported
    C->>AS: GET authorization server metadata (SEP-2351 order)
    C->>U: Open /authorize with code_challenge (S256)<br/>and resource=https://mcp.example.com/notes
    U->>AS: Sign in and consent
    AS-->>C: Redirect with code and iss=https://auth.example.com/tenant1
    Note over C: Check iss (RFC 9207) before<br/>sending the code anywhere
    C->>AS: POST /token with code, code_verifier, resource
    AS-->>C: Access token, sub 00u-alice, aud the notes server
    C->>RS: tools/call list_my_notes with Bearer token
    RS-->>C: 200, acting for 00u-alice via notes-desktop
```

Όταν το `create_note` επιστρέψει `403 insufficient_scope`, η εφαρμογή εκτελεί τη ροή
[αναβάθμισης πρόσβασης](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
και ζητά την ένωση όσων ζήτησε προηγουμένως με όσα κατονομάζει η πρόκληση
της (SEP-2350). Δείτε την [απομαγνητοφώνηση 01](transcripts/01-user-delegation.md).

### Μηχανή με μηχανή με την επέκταση διαπιστευτηρίων πελάτη

Μια νυχτερινή εργασία δεν έχει χρήστη. Αποδεικνύει τη δική της ταυτότητα με μια υπογεγραμμένη
βεβαίωση πελάτη ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) και χρησιμοποιεί την
παραχώρηση `client_credentials` . Δεν υπάρχει πρόγραμμα περιήγησης ούτε οθόνη συγκατάθεσης.

```mermaid
sequenceDiagram
    autonumber
    participant B as nightly-report-bot
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/reports
    B->>RS: tools/call nightly_summary, no token
    RS-->>B: 401 with resource_metadata URL
    B->>RS: GET protected resource metadata (RFC 9728)
    B->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>B: grant_types_supported includes client_credentials
    Note over B: Sign a client assertion<br/>iss and sub = nightly-report-bot<br/>aud = the authorization server issuer
    B->>AS: POST /token, grant_type=client_credentials<br/>client_assertion, resource, scope=reports:read
    AS-->>B: Access token, sub nightly-report-bot, no refresh token
    B->>RS: tools/call nightly_summary with Bearer token
    RS-->>B: 200, acting for nobody
```

Δείτε την [απομαγνητοφώνηση 02](transcripts/02-client-credentials.md). Παρουσιάζει επίσης το
`notes-indexer`, μια δεύτερη υπηρεσία που πραγματοποιεί έλεγχο ταυτότητας με μυστικό πελάτη.

### Εξουσιοδότηση υπό διαχείριση επιχείρησης

Η Alice έχει ήδη συνδεθεί σε έναν πράκτορα AI μέσω του IdP της εταιρείας της, οπότε ο πράκτορας
διαθέτει το διακριτικό ID της. Ο πράκτορας ζητά από τον IdP να ανταλλάξει αυτό το διακριτικό ID με μια
Επιχορήγηση JWT βεβαίωσης ταυτότητας (ID-JAG) χρησιμοποιώντας ανταλλαγή διακριτικών
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Στη συνέχεια παρουσιάζει
το ID-JAG στον διακομιστή εξουσιοδότησης MCP με την επιχορήγηση φορέα JWT. Η Alice δεν βλέπει
οθόνη συγκατάθεσης και η πολιτική του IdP καθορίζει τι μπορεί να κάνει ο πράκτορας.

```mermaid
sequenceDiagram
    autonumber
    participant A as notes-agent
    participant IdP as Enterprise IdP<br/>https://idp.example.com
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    Note over A,IdP: Alice signed in to the agent with SSO.<br/>The agent holds her ID token.
    A->>RS: tools/call list_my_notes, no token
    RS-->>A: 401 with resource_metadata URL
    A->>RS: GET protected resource metadata (RFC 9728)
    A->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>A: authorization_grant_profiles_supported includes id-jag
    A->>IdP: POST /token, token exchange (RFC 8693)<br/>subject_token = ID token<br/>audience = https://auth.example.com/tenant1<br/>resource = https://mcp.example.com/notes
    Note over IdP: Enterprise policy: may Alice use<br/>this agent with this server and scope?
    IdP-->>A: ID-JAG, typ oauth-id-jag+jwt
    A->>AS: POST /token, grant_type=jwt-bearer<br/>assertion = ID-JAG
    Note over AS: Check signature, iss, aud,<br/>client_id, resource, expiry
    AS-->>A: Access token, aud the notes server, no refresh token
    A->>RS: tools/call list_my_notes with Bearer token
    RS-->>A: 200, acting for 00u-alice via notes-agent
```

Δείτε την [απομαγνητοφώνηση 03](transcripts/03-enterprise-managed-authorization.md). Το
τελευταίο αίτημά του στέλνει το ID-JAG απευθείας στον διακομιστή MCP, ο οποίος το απορρίπτει.

## Εξετάστε τον εκδότη και το κοινό κάθε διακριτικού

### Εκδότες και κοινά στην ανταλλαγή ID-JAG

Τρία διακριτικά, δύο εκδότες, τρία κοινά. Κάθε διακριτικό είναι έγκυρο μόνο στο
επόμενο βήμα. Οι ετικέτες είναι οι πραγματικές τιμές αξιώσεων από τα δεδομένα δοκιμών και μια δοκιμή
τις συγκρίνει με τα διακριτικά που μεταδίδονται.

```mermaid
flowchart LR
    idp(["Enterprise IdP<br/>https://idp.example.com"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/notes"])
    idt["ID token<br/>typ: jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: notes-agent-sso"]
    jag["ID-JAG<br/>typ: oauth-id-jag+jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: https://auth.example.com/tenant1<br/>resource: https://mcp.example.com/notes"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: 00u-alice<br/>aud: https://mcp.example.com/notes"]
    idp -->|"issues at SSO"| idt
    idt -->|"subject_token in token exchange at the IdP"| jag
    jag -->|"assertion in the JWT bearer grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
    jag -.->|"sent directly: 401 invalid_token"| rs
```

- Το **διακριτικό ID**'έχει ως κοινό τον πελάτη SSO (`notes-agent-sso`). Αποδεικνύει ότι
  η Alice συνδέθηκε στον πράκτορα. Δεν είναι έγκυρο πουθενά αλλού.
- Το **ID-JAG**'έχει ως κοινό τον εκδότη του διακομιστή εξουσιοδότησης MCP. Η προδιαγραφή EMA ορίζει ότι η ανταλλαγή διακριτικών
  πρέπει να έχει ως `audience` "**MUST** εκδότη το
  αναγνωριστικό εκδότη του Resource Authorization Server» και ότι, το `resource`εάν οριστεί,
  "**MUST** πρέπει να είναι το Resource Identifier του MCP Server»
  ([ενότητα 4 της EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Το **διακριτικό πρόσβασης**'έχει ως κοινό τον διακομιστή MCP. Ο διακομιστής εξουσιοδότησης
  "**MUST**" πρέπει να το περιορίζει «στον MCP Server που προσδιορίζεται από την `resource` αξίωση
  στο ID-JAG» (ενότητα 5.1 της EMA).

Ο διακομιστής MCP δέχεται μόνο `at+jwt` διακριτικά
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) από τον δικό του
διακομιστή εξουσιοδότησης, με τον ίδιο ως κοινό. Γι' αυτό δεν δέχεται ποτέ
ID-JAG, παρόλο που η Alice είναι το υποκείμενο και των δύο.

### Εκδότες και κοινά στη σύμβαση διαπιστευτηρίων πελάτη

Στο M2M, ο πελάτης εκδίδει τη δική του βεβαίωση και δεν υπάρχει πουθενά χρήστης.

```mermaid
flowchart LR
    bot(["Service client<br/>nightly-report-bot"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/reports"])
    ca["Client assertion<br/>typ: client-authentication+jwt<br/>iss: nightly-report-bot<br/>sub: nightly-report-bot<br/>aud: https://auth.example.com/tenant1"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: nightly-report-bot<br/>aud: https://mcp.example.com/reports"]
    bot -->|"signs with its own key"| ca
    ca -->|"client_assertion in the client_credentials grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
```

Η επέκταση διαπιστευτηρίων πελάτη ορίζει ότι η βεβαίωση έχει ως `iss` και `sub` τα
αναγνωριστικό πελάτη, και ότι το `aud` της είναι το αναγνωριστικό εκδότη του διακομιστή εξουσιοδότησης «ως
μοναδική τιμή», όχι η διεύθυνση URL του τελικού σημείου διακριτικών
([Διαπιστευτήρια πελάτη OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Τα δεδομένα δοκιμών απορρίπτουν μια βεβαίωση που απευθύνεται στο τελικό σημείο διακριτικών και
απορρίπτουν επίσης μια βεβαίωση που επαναχρησιμοποιείται.

### Κάθε διακριτικό στο εργαστήριο

| Διακριτικό | Εκδότης (`iss`) | Υποκείμενο (`sub`) | Κοινό (`aud`) | Ενεργεί για λογαριασμό | Ελέγχεται από |
| --- | --- | --- | --- | --- | --- |
| Διακριτικό πρόσβασης ανάθεσης δικαιωμάτων χρήστη | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Η Alice, μέσω `notes-desktop` | του διακομιστή MCP A |
| Βεβαίωση πελάτη | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Κανέναν. Αποδεικνύει την ταυτότητα του πελάτη. | Διακομιστής εξουσιοδότησης MCP |
| Διακριτικό πρόσβασης διαπιστευτηρίων πελάτη | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Την ίδια την υπηρεσία | Διακομιστής MCP B |
| Διακριτικό ID | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Η Alice, που συνδέεται στον πράκτορα | Ο πράκτορας |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Η Alice, μέσω `notes-agent` | του διακομιστή εξουσιοδότησης MCP |
| Διακριτικό πρόσβασης EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Η Alice, μέσω `notes-agent` | του διακομιστή MCP A |

Ένα διακριτικό για τον διακομιστή B απορρίπτεται από τον διακομιστή A, όπως και ένα διακριτικό που έχει και τους δύο
διακομιστές στο κοινό του, ένα διακριτικό από τον μισθωτή 2, ένα διακριτικό που κατονομάζει τον ριζικό εκδότη
`https://auth.example.com`και ένα ληγμένο διακριτικό. Όλα απορρίπτονται.
`401 invalid_token`.

## Ταυτότητα υπηρεσίας έναντι ανάθεσης δικαιωμάτων χρήστη

Και οι δύο επεκτάσεις παρακάμπτουν το πρόγραμμα περιήγησης, γι' αυτό είναι εύκολο να τις μπερδέψετε. Η διαφορά είναι
σε ποιον αφορά το διακριτικό. Εδώ, η `notes-indexer` χρησιμοποιεί διαπιστευτήρια πελάτη και η
`notes-agent` χρησιμοποιεί EMA στον ίδιο διακομιστή σημειώσεων.

| Ερώτημα | Διαπιστευτήρια πελάτη (ταυτότητα υπηρεσίας) | Εξουσιοδότηση υπό διαχείριση επιχείρησης (ανάθεση δικαιωμάτων χρήστη) |
| --- | --- | --- |
| Επέκταση | `io.modelcontextprotocol/oauth-client-credentials` (Σταθερή) | `io.modelcontextprotocol/enterprise-managed-authorization` (Σταθερή) |
| Ποιος την ξεκινά | Μια προγραμματισμένη εργασία, χωρίς παρόντα χρήστη | Η Alice, μέσω ενός πράκτορα AI στον οποίο έχει συνδεθεί |
| Ποιος εγγυάται για τον καλούντα | Ο ίδιος ο πελάτης, με μυστικό ή υπογεγραμμένη βεβαίωση | Ο εταιρικός IdP, με ID-JAG που αφορά την Alice |
| Επιχορήγηση στον διακομιστή εξουσιοδότησης MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Ανακατεύθυνση προγράμματος περιήγησης | Καμία | Καμία. Ο πράκτορας δεν επισκέπτεται ποτέ το τελικό σημείο εξουσιοδότησης του διακομιστή MCP. |
| Διακριτικό πρόσβασης `sub` | `notes-indexer`, ο πελάτης | `00u-alice`, ο χρήστης |
| Διακριτικό πρόσβασης `client_id` | `notes-indexer` | `notes-agent` |
| Διακριτικό πρόσβασης `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Ποιος θέτει όρια στα πεδία πρόσβασης | Το επιτρεπόμενο πεδίο του διακομιστή εξουσιοδότησης για αυτόν τον πελάτη (`notes:read`) | Η πολιτική IdP για την ομάδα του χρήστη και, στη συνέχεια, ο διακομιστής εξουσιοδότησης |
| `list_my_notes` (ενεργεί για λογαριασμό χρήστη) | 403 `user_delegation_required` | 200, ενεργεί για λογαριασμό `00u-alice` |
| `index_stats` (Εργαλείο υπηρεσίας) | 200, χωρίς χρήστη: η υπηρεσία ενεργεί με τη δική της ταυτότητα | 200, ενεργώντας εκ μέρους `00u-alice` |
| Διακριτικό ανανέωσης | Κανένα. Ζητήστε νέο διακριτικό με τα ίδια διαπιστευτήρια. | Κανένα. Λάβετε νέο ID-JAG από τον IdP. |

Ένα διακριτικό διαπιστευτηρίων πελάτη έχει `sub` ίσο με `client_id`. Ο διακομιστής σημειώσεων
το αντιμετωπίζει ως «χωρίς χρήστη» και αρνείται εργαλεία που ενεργούν εκ μέρους κάποιου. Αυτή είναι
πολιτική του διακομιστή σε αυτό το εργαστήριο, όχι κανόνας της επέκτασης. Ο διακομιστής σας αποφασίζει ποια
εργαλεία μπορεί να καλεί μια υπηρεσία. Μην επιτρέπετε ποτέ σε ένα αναγνωριστικό πελάτη που απλώς τυχαίνει να ταιριάζει με το αναγνωριστικό
θέματος ενός χρήστη να ενεργεί ως αυτός ο χρήστης· ο διακομιστής εξουσιοδότησης σε αυτό το εργαστήριο αρνείται να
καταχωρίσει έναν τέτοιο πελάτη.

Η πολιτική λειτουργεί με τον ίδιο τρόπο μέσω του EMA. Ο Bob ανήκει στις πωλήσεις, επομένως ο IdP τού δίνει
`notes:read` μόνο. Όταν `create_note` ζητά `notes:write`, ο πράκτορας επιχειρεί
αναβάθμιση, αλλά ο IdP εξακολουθεί να επιτρέπει μόνο ανάγνωση και ο πράκτορας σταματά με
`403 insufficient_scope` αντί να δοκιμάσει ξανά.

## Διαπραγματευτείτε την επέκταση και χρησιμοποιήστε εναλλακτική λύση όταν απουσιάζει

Οι επεκτάσεις είναι προαιρετικές: «Οι επεκτάσεις είναι προαιρετικές και δεν ενεργοποιούνται ποτέ από προεπιλογή»
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Κάθε πλευρά δηλώνει τι υποστηρίζει:

- Ο πελάτης αναφέρει την επέκταση σε κάθε αίτημα, στο
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. Τα
  ίχνη δείχνουν ότι υπάρχει σε κάθε `tools/call`.
- Για το EMA, ο πελάτης ελέγχει τα μεταδεδομένα του διακομιστή εξουσιοδότησης MCP για
  `urn:ietf:params:oauth:grant-profile:id-jag` στην
  `authorization_grant_profiles_supported` (ενότητα 6 του EMA), και τα μεταδεδομένα του IdP για
  μεταδεδομένα για `urn:ietf:params:oauth:token-type:id-jag` στην
  `identity_chaining_requested_token_types_supported`.
- Για διαπιστευτήρια πελάτη, ο διακομιστής εξουσιοδότησης αναφέρει `client_credentials`
  στο `grant_types_supported`. Ένας διακομιστής MCP μπορεί επίσης να ανακοινώσει την επέκταση στα
  δυνατότητές του `server/discover` , κάτι που η επέκταση χαρακτηρίζει προαιρετικό, αλλά
  συνιστώμενο.

Όταν μια πλευρά δεν υποστηρίζει μια επέκταση, «η πλευρά που την υποστηρίζει πρέπει είτε να
επιστρέψει στη συμπεριφορά του βασικού πρωτοκόλλου είτε να απορρίψει το αίτημα με κατάλληλο
σφάλμα, αν η επέκταση είναι υποχρεωτική»
([Ομαλή υποβάθμιση λειτουργίας](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Το εργαστήριο δοκιμάζει και τα δύο αποτελέσματα:

| Περίπτωση | Τι κάνει ο πελάτης | Πρόσβαση που χορηγείται |
| --- | --- | --- |
| Ο διακομιστής εξουσιοδότησης δεν ανακοινώνει το προφίλ ID-JAG και ο πράκτορας διαθέτει εναλλακτική λύση | Χρησιμοποιεί τη βασική ροή κωδικού εξουσιοδότησης. Δεν καλεί ποτέ τον IdP. | Το ίδιο `notes:read` που θα είχε ζητήσει |
| Το ίδιο, αλλά ο πράκτορας απαιτεί EMA | Προκαλεί `ExtensionUnavailable` πριν από την αποστολή οποιουδήποτε αιτήματος διακριτικού | Τίποτα |
| Ο διακομιστής εξουσιοδότησης δεν υποστηρίζει `client_credentials` | Προκαλεί `ExtensionUnavailable`. Δεν αποστέλλονται διαπιστευτήρια. | Τίποτα |
| Ο διακομιστής MCP δεν ανακοινώνει την επέκταση διαπιστευτηρίων πελάτη | Εξακολουθεί να λειτουργεί: τα μεταδεδομένα του διακομιστή εξουσιοδότησης καθορίζουν | `reports:read` μόνο |

Η χρήση εναλλακτικής λύσης δεν σημαίνει ποτέ ότι ζητούνται περισσότερα. Ο εναλλακτικός πελάτης ζητά τα
πεδία εμβέλειας που όρισε ο διακομιστής MCP, όχι οτιδήποτε θα μπορούσε να είχε επιτρέψει η επέκταση. Δείτε το
[ίχνος 04](transcripts/04-extension-not-advertised.md).

## Εντοπίστε τα μεταδεδομένα ενός εκδότη με διαδρομή

Ο εκδότης του tenant 1 έχει διαδρομή: `https://auth.example.com/tenant1`. Υπάρχουν δύο
τρόποι για να τοποθετηθεί ένα `/.well-known/` όνομα σε ένα URL όπως αυτό:

- **Εισαγωγή στη διαδρομή** τοποθετεί το γνωστό όνομα ανάμεσα στον κεντρικό υπολογιστή και τη διαδρομή.
- **Προσθήκη στη διαδρομή** προσθέτει το γνωστό όνομα μετά τη διαδρομή.

Για URL εκδοτών με στοιχεία διαδρομής, «οι πελάτες **ΠΡΕΠΕΙ** να δοκιμάζουν τα τελικά σημεία με την ακόλουθη
σειρά προτεραιότητας»
([Ανακάλυψη διακομιστή εξουσιοδότησης](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Μεταδεδομένα διακομιστή εξουσιοδότησης OAuth 2.0 με εισαγωγή στη διαδρομή:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Ανακάλυψη OpenID Connect με εισαγωγή στη διαδρομή:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Ανακάλυψη OpenID Connect με προσθήκη στη διαδρομή:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Για εκδότη χωρίς διαδρομή, όπως ο IdP, ο πελάτης δοκιμάζει
`/.well-known/oauth-authorization-server` και έπειτα
`/.well-known/openid-configuration` στη ρίζα.

```python
def authorization_server_metadata_urls(issuer: str) -> list[str]:
    origin, path = _split_issuer(issuer)
    if not path:
        return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX]
    return [
        origin + OAUTH_SUFFIX + path,
        origin + OIDC_SUFFIX + path,
        origin + path + OIDC_SUFFIX,
    ]
```

Το fixture μπορεί να παρέχει τα μεταδεδομένα του tenant 1 και στα τρία URL. Παρέχει επίσης
ένα παραπλανητικό έγγραφο στη ρίζα του κεντρικού υπολογιστή, το οποίο δηλώνει ως εκδότη `https://auth.example.com`
και προσφέρει ένα πεδίο εμβέλειας `notes:admin` . Ο πελάτης σταματά στο πρώτο `200`, δεν
ζητά ποτέ το URL της ρίζας και απορρίπτει κάθε έγγραφο του οποίου το `issuer` δεν είναι ακριβώς
ο εκδότης που αναζήτησε. Η προδιαγραφή αναφέρει ότι αν οι εκδότες διαφέρουν,
«ο πελάτης **ΔΕΝ ΠΡΕΠΕΙ** να χρησιμοποιήσει τα μεταδεδομένα». Το MCP Python SDK δημιουργεί την ίδια
λίστα και μια δοκιμή συγκρίνει τις δύο. Δείτε το
[ίχνος 05](transcripts/05-pathful-issuer-discovery.md), όπου τα δύο πρώτα
URL επιστρέφουν `404`.

## Μην βασίζεστε σε διακριτικό ανανέωσης

Οι [κανόνες για τα διακριτικά ανανέωσης](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(του SEP-2207) δίνουν στους πελάτες άδεια, όχι υπόσχεση. Ένας πελάτης "**ΜΠΟΡΕΙ** να προσθέσει
`offline_access` στο `scope` παράμετρο όταν ο διακομιστής εξουσιοδότησης το αναφέρει
στα `scopes_supported`του, και "**ΔΕΝ ΠΡΕΠΕΙ** να θεωρεί δεδομένο ότι θα
εκδοθούν διακριτικά ανανέωσης· ο AS διατηρεί τη διακριτική ευχέρεια». Οι διακομιστές MCP "**ΔΕΝ ΠΡΕΠΕΙ**" να αναφέρουν
`offline_access` στα μεταδεδομένα προστατευμένου πόρου τους.

Το tenant 1 αναφέρει `offline_access` και την `refresh_token` εκχώρηση, αλλά σε αυτό το
σενάριο δεν εκδίδει διακριτικό. Χορηγεί `notes:read` και απορρίπτει
`offline_access`.

```mermaid
flowchart TD
    ask["Request notes:read offline_access"] --> got{"Refresh token in the response?"}
    got -->|"No: granted notes:read only"| use["Use the access token until it expires"]
    use --> again["Authorize again with the same scopes"]
    got -->|"Yes"| refresh["Refresh with the same or fewer scopes"]
    again --> ok["Same access as before, never more"]
    refresh --> ok
```

Ο πελάτης δεν δοκιμάζει ξανά με επιπλέον πεδία εμβέλειας και δεν στέλνει αίτημα ανανέωσης
για το οποίο δεν διαθέτει διακριτικό. Όταν λήξει το διακριτικό πρόσβασης, εξουσιοδοτείται ξανά
με ακριβώς τα πεδία εμβέλειας που ζήτησε την πρώτη φορά. Δείτε το
[ίχνος 06](transcripts/06-refresh-token-declined.md).

Δύο σχετικοί κανόνες ισχύουν παντού στο εργαστήριο:

- Η ανανέωση δεν διευρύνει ποτέ την εμβέλεια. Ένα αίτημα ανανέωσης που ζητά περισσότερα από την
  αρχική χορήγηση απορρίπτεται `invalid_scope`
  ([βάσει της ενότητας 6 του RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  ένα διακριτικό ανανέωσης δεν μπορεί να μεταφερθεί σε άλλο πόρο και κάθε περιστραμμένο διακριτικό ανανέωσης
  χρησιμοποιείται μία φορά. Για μεγαλύτερη εμβέλεια απαιτείται πάντα νέο αίτημα προς τον χρήστη.
- Τα διακριτικά πρόσβασης EMA δεν συνοδεύονται από διακριτικό ανανέωσης. Ο διακομιστής εξουσιοδότησης
  «ΔΕΝ ΘΑ ΕΠΡΕΠΕ να επιστρέφει διακριτικό ανανέωσης» για ένα ID-JAG, και ο πελάτης λαμβάνει νέο
  ID-JAG όταν λήξει το διακριτικό πρόσβασης
  ([ενότητα 4.4.3 του ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Ελέγξτε τρεις διαφορετικούς εκδότες

Ο «εκδότης» εμφανίζεται σε τρεις ξεχωριστούς ελέγχους, καθένας από τους οποίους αποτρέπει διαφορετική
επίθεση:

| Έλεγχος | Σύγκριση | Με | Κανόνας | Σε περίπτωση ασυμφωνίας |
| --- | --- | --- | --- | --- |
| Εκδότης μεταδεδομένων | `issuer` στα μεταδεδομένα του εγγράφου | Ο εκδότης από τον οποίο δημιουργήσατε το URL | [Ενότητα 3.3 του RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Μη χρησιμοποιήσετε τα μεταδεδομένα |
| Εκδότης απόκρισης εξουσιοδότησης | `iss` στην ανακατεύθυνση πίσω στην εφαρμογή σας | Ο εκδότης στον οποίο στείλατε τον χρήστη | [Ενότητα 2.4 του RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Μην εξαργυρώσετε τον κωδικό και μην εμφανίσετε το σφάλμα |
| Εκδότης διακριτικού πρόσβασης | `iss` ισχυρισμός στο διακριτικό | Ο ίδιος ο διακομιστής εξουσιοδότησης του διακομιστή MCP | [Ενότητα 4 του RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Ο δεύτερος έλεγχος αποτρέπει μια επίθεση σύγχυσης, κατά την οποία ένας κακόβουλος διακομιστής εξουσιοδότησης
παραπλανά την εφαρμογή σας ώστε να του στείλει τον κωδικό άλλου διακομιστή. Οι πελάτες MCP "**ΠΡΕΠΕΙ**
να εφαρμόζουν την επικύρωση της ενότητας 2.4 του RFC 9207 πριν μεταδώσουν τον
κωδικό εξουσιοδότησης σε οποιοδήποτε τελικό σημείο διακριτικών» και να συγκρίνουν με απλή σύγκριση συμβολοσειρών,
χωρίς μετατροπή πεζών-κεφαλαίων ή κανονικοποίηση τελικής κάθετου
([Επικύρωση απόκρισης εξουσιοδότησης](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` στην απόκριση | Ενέργεια πελάτη |
| --- | --- | --- |
| `true` | Υπάρχει | Σύγκριση με τον καταγεγραμμένο εκδότη |
| `true` | Απουσιάζει | Απόρριψη της απόκρισης |
| `false` ή απουσιάζει | Υπάρχει | Σύγκριση με τον καταγεγραμμένο εκδότη |
| `false` ή απουσιάζει | Απουσιάζει | Συνέχεια |

Οι δοκιμές του εργαστηρίου εκτελούν κάθε γραμμή αυτού του πίνακα έναντι του
`validate_authorization_response_iss`του MCP Python SDK και ελέγχουν ότι μια ασυμφωνία σταματά τον
πελάτη πριν από οποιοδήποτε αίτημα διακριτικού. Το δείγμα TypeScript στο
[Ασφάλεια MCP](../../02-Security/samples/cimd-dcr-auth/README.md) περιλαμβάνει τους ίδιους
ελέγχους στο
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
«Η ασυμφωνία εκδότη πρέπει να σταματά τη διαδικασία πριν από την ανταλλαγή διακριτικών».

> [!WARNING]
> Το θέμα ενός διακριτικού δεν αποκαλύπτει ποιος το εξέδωσε. Τόσο το ID-JAG όσο και το διακριτικό
> πρόσβασης αφορούν `00u-alice`. Ελέγχετε πάντα `iss`, `aud`, καθώς και `typ`
> ταυτόχρονα, και να εμπιστεύεστε μόνο τους εκδότες που έχετε ρυθμίσει.

## Εγγραφείτε μία φορά ανά διακομιστή εξουσιοδότησης

Οι πελάτες που υποστηρίζουν όλες τις επιλογές "**ΘΑ ΠΡΕΠΕΙ**" να εγγράφονται με την εξής σειρά
([Εγγραφή πελάτη](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Προεγγεγραμμένες πληροφορίες πελάτη για αυτόν τον διακομιστή εξουσιοδότησης.
2. Ένα έγγραφο μεταδεδομένων αναγνωριστικού πελάτη (CIMD), όταν ο διακομιστής εξουσιοδότησης έχει ορίσει
   `client_id_metadata_document_supported`.
3. Δυναμική εγγραφή πελάτη (DCR), η οποία έχει καταργηθεί και διατηρείται για
   συμβατότητα προς τα πίσω.
4. Ρωτήστε τον χρήστη.

Τα διαπιστευτήρια ανήκουν στον διακομιστή εξουσιοδότησης που τα εξέδωσε. Οι πελάτες
"**ΠΡΕΠΕΙ** να συσχετίζουν αυτά τα διαπιστευτήρια με τον συγκεκριμένο διακομιστή εξουσιοδότησης
που τα εξέδωσε, χρησιμοποιώντας ως κλειδί το `issuer` αναγνωριστικό του διακομιστή εξουσιοδότησης», και
"**ΔΕΝ ΠΡΕΠΕΙ** να επαναχρησιμοποιούν διαπιστευτήρια πελάτη από διαφορετικό διακομιστή εξουσιοδότησης»
(ίδια σελίδα, Σύνδεση με διακομιστή εξουσιοδότησης).

Στο [ίχνος 07](transcripts/07-client-registration.md), ο διακομιστής σημειώσεων
μεταβαίνει από το tenant 1 στο tenant 2. Τρεις υπολογιστές-πελάτες διαθέτουν `notes-desktop`,
διαπιστευτήρια που εξέδωσε το tenant 1, επομένως κανένας δεν τα στέλνει στο tenant 2:

- Ο πελάτης CIMD χρησιμοποιεί το αναγνωριστικό πελάτη HTTPS, το οποίο λειτουργεί σε κάθε διακομιστή εξουσιοδότησης
  που υποστηρίζει το CIMD. Δεν καλεί ποτέ το τελικό σημείο εγγραφής.
- Ένας πελάτης DCR που παραλείπει το `application_type` απορρίπτεται, επειδή το OIDC
  το αντιμετωπίζει ως `web` και μια εφαρμογή `web` δεν μπορεί να χρησιμοποιήσει URI ανακατεύθυνσης loopback. Οι πελάτες DCR
  πελάτες "**ΠΡΕΠΕΙ** να καθορίζουν ένα κατάλληλο `application_type`".
- Ένας πελάτης DCR που στέλνει `application_type: "native"` πετυχαίνει και αποθηκεύει το
  νέο αναγνωριστικό πελάτη κάτω από τον εκδότη του tenant 2.

Το DCR δεν μπορεί ούτε να δημιουργήσει ταυτότητα υπηρεσίας. Ο διακομιστής εξουσιοδότησης σε αυτό το
εργαστήριο εγγράφει μόνο δημόσιους πελάτες με τις `authorization_code` και τις
`refresh_token` εκχωρήσεις, ενώ ένα έγγραφο CIMD δεν μπορεί να αυτοχορηγηθεί
`client_credentials`.

## Στείλτε μεταδεδομένα αιτήματος που μπορεί να ελέγξει ο διακομιστής

Κάθε αίτημα MCP στα ίχνη περιλαμβάνει `Mcp-Method` και `Mcp-Name`
κεφαλίδες μαζί με το σώμα JSON-RPC
([HTTP με δυνατότητα ροής](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Ο διακομιστής MCP του fixture ελέγχει το διακριτικό και κατόπιν απορρίπτει ένα αίτημα του οποίου οι κεφαλίδες
διαφωνούν με το σώμα, με HTTP `400` και σφάλμα JSON-RPC `-32020`, πριν
εκτελέσει οποιοδήποτε εργαλείο. Ο
πελάτης στέλνει επίσης την έκδοση πρωτοκόλλου και τις πληροφορίες πελάτη του στο `_meta` σε κάθε
αίτημα, επειδή καμία συνεδρία δεν τις αποθηκεύει.

## Εκτελέστε το εργαστήριο

Ακολουθήστε τη [λύση Python](solution/python/README.md) για τη ρύθμιση και, στη συνέχεια, εκτελέστε την
επίδειξη από το `solution/python`:

```powershell
python -W error demo.py
```

Η επίδειξη εκτελεί οκτώ σενάρια και εκτυπώνει μία αναφορά JSON. Τα δεσμευμένα HTTP
ίχνη δείχνουν τα ίδια αιτήματα κατά τη μετάδοση:

| Ίχνος | Τι να προσέξετε |
| --- | --- |
| [01 Αντιπροσώπευση χρήστη](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` στην ανακατεύθυνση, αναβάθμιση πρόσβασης σε `notes:read notes:write` |
| [02 Διαπιστευτήρια πελάτη](transcripts/02-client-credentials.md) | Ισχυρισμός πελάτη, `sub` ισούται με `client_id`, `403 user_delegation_required` |
| [03 Εξουσιοδότηση διαχειριζόμενη από την επιχείρηση](transcripts/03-enterprise-managed-authorization.md) | Ανταλλαγή διακριτικών `audience`, εκχώρηση JWT bearer, το ID-JAG απορρίπτεται από τον διακομιστή MCP |
| [04 Η επέκταση δεν ανακοινώνεται](transcripts/04-extension-not-advertised.md) | Χωρίς αίτημα προς τον IdP, εναλλακτική χρήση της ροής κωδικού εξουσιοδότησης |
| [05 Ανακάλυψη εκδότη με διαδρομή](transcripts/05-pathful-issuer-discovery.md) | Δύο `404` απαντήσεις και, στη συνέχεια, μεταδεδομένα στο τρίτο URL |
| [06 Απόρριψη διακριτικού ανανέωσης](transcripts/06-refresh-token-declined.md) | `offline_access` ζητήθηκε, `notes:read` χορηγήθηκε, επανεξουσιοδότηση |
| [07 Εγγραφή πελάτη](transcripts/07-client-registration.md) | CIMD, ένα απορριφθέν αίτημα DCR και έπειτα `application_type` `native` |

### Αναμενόμενο αποτέλεσμα

Η αναφορά έχει συντμηθεί εδώ: παραλείπονται ορισμένα κλειδιά και κάθε εμφανιζόμενη τιμή
ταιριάζει ακριβώς με την επίδειξη. Μια δοκιμή ελέγχει αυτό το μπλοκ σε σχέση με `demo.py`.

```json
{
  "user_delegation": {
    "steps": ["authorize:pre-registered", "step-up", "authorize:pre-registered"],
    "granted_scopes": ["notes:read", "notes:write"],
    "create_note": {"status": 200, "acting_for": "00u-alice", "via_client": "notes-desktop"}
  },
  "client_credentials": {
    "reports_server_extensions": ["io.modelcontextprotocol/oauth-client-credentials"],
    "nightly_summary": {"status": 200, "acting_for": null, "via_client": "nightly-report-bot", "audience": "https://mcp.example.com/reports"},
    "list_my_notes": {"status": 403, "error": "user_delegation_required"},
    "refresh_tokens_issued": 0
  },
  "enterprise_managed": {
    "steps": ["token-exchange", "jwt-bearer"],
    "audiences": {
      "id_token": "notes-agent-sso",
      "id_jag": "https://auth.example.com/tenant1",
      "access_token": "https://mcp.example.com/notes"
    },
    "id_jag_presented_to_mcp_server": {"status": 401, "error": "invalid_token"},
    "refresh_tokens_issued": 0
  },
  "enterprise_policy": {
    "alice_scopes": ["notes:read", "notes:write"],
    "bob_create_note": {"status": 403, "error": "insufficient_scope"},
    "bob_scopes": ["notes:read"]
  },
  "extension_not_advertised": {
    "steps": ["fallback:authorization_code"],
    "fallback_steps": ["authorize:pre-registered"],
    "idp_requests": 0
  },
  "pathful_discovery": {
    "metadata_requests": [
      {"url": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1", "status": 404},
      {"url": "https://auth.example.com/.well-known/openid-configuration/tenant1", "status": 404},
      {"url": "https://auth.example.com/tenant1/.well-known/openid-configuration", "status": 200}
    ],
    "root_decoy_requested": false
  },
  "refresh_declined": {
    "requested_scopes": ["notes:read offline_access", "notes:read offline_access"],
    "granted_scopes": ["notes:read", "notes:read"],
    "refresh_token_issued": false,
    "refresh_requests": 0,
    "steps": ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"]
  },
  "client_registration": {
    "cimd": {"steps": ["authorize:cimd"], "client_id": "https://client.example.com/oauth/client-metadata.json"},
    "dcr_native": {"steps": ["authorize:dcr"]},
    "credentials_by_issuer": {
      "https://auth.example.com/tenant1": "notes-desktop (pre-registered)",
      "https://auth.example.com/tenant2": "tenant2-dcr-1 (dcr)"
    },
    "registration_requests": 2
  }
}
```

## Επαλήθευση συμπεριφοράς

Από το `solution/python`, εκτελέστε:

```powershell
python -W error -m pytest -q
```

Αναμένονται 33 επιτυχείς δοκιμές. Κάθε δοκιμή ολοκληρώνεται με έναν έλεγχο καταγραφής που διαβάζει το αρχείο
αιτημάτων, επαληθεύει κάθε διακριτικό που εκδόθηκε ή έγινε αποδεκτό και το ελέγχει σε σχέση με
τα όρια που ορίζονται στη διαμόρφωση: τα πεδία scope που ορίζει κάθε διακομιστής MCP, το όριο κάθε
υπηρεσίας και την πολιτική IdP κάθε ομάδας. Ελέγχεται επίσης η ανανέωση
σε σχέση με την παραχώρηση από την οποία προήλθε. Έτσι, καμία δοκιμή δεν μπορεί να περάσει ενώ κάποια ροή διευρύνει σιωπηρά
την πρόσβαση, και μια μεταδοκιμή αποδεικνύει ότι ο έλεγχος εντοπίζει κάθε είδος διεύρυνσης.

| Κριτήριο | Δοκιμή |
| --- | --- |
| Οι εκδότες και οι ακροατές στο διάγραμμα ανταλλαγής ID-JAG αντιστοιχούν σε πραγματικά διακριτικά | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Οι εκδότες και οι ακροατές στο διάγραμμα σύμβασης διαπιστευτηρίων πελάτη αντιστοιχούν σε πραγματικά διακριτικά | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Ο πίνακας ταυτότητας υπηρεσίας έναντι ανάθεσης χρήστη αντιστοιχεί στα δεδομένα δοκιμών | `test_c2_service_identity_versus_user_delegation_table` |
| Μόνο τοπικά μεταδεδομένα, με απενεργοποιημένες τις υποδοχές | `test_c3_all_metadata_comes_from_local_fixtures` |
| Εκδότης με διαδρομή: εισαγωγή και έπειτα προσθήκη, με τη σειρά του SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Ο διακομιστής εξουσιοδότησης απορρίπτει ένα διακριτικό ανανέωσης και ο πελάτης επανεξουσιοδοτείται με τα ίδια πεδία scope | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Ανάθεση χρήστη με PKCE και `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Τρεις διαφορετικοί ακροατές και ο διακομιστής MCP δεν αποδέχεται ποτέ ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Ένα διακριτικό με λανθασμένο ακροατή απορρίπτεται | `test_wrong_audience_token_rejected` |
| Εναλλακτική λύση όταν δεν διαφημίζεται το EMA | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Δεν υποστηρίζονται διαπιστευτήρια πελάτη | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` η αναντιστοιχία απορρίπτεται πριν από το αίτημα διακριτικού | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Οι τρεις έλεγχοι εκδότη είναι διακριτοί | `test_three_issuer_checks_are_distinct` |
| Η ανανέωση δεν διευρύνει ποτέ το scope | `test_refresh_never_broadens_scope` |
| Το EMA ανανεώνει με νέο ID-JAG, όχι με διακριτικό ανανέωσης | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Ο διακομιστής εξουσιοδότησης απορρίπτει μη έγκυρα ID-JAG: λανθασμένος `aud`, `resource`, `client_id`, `typ`, ή κλειδί υπογραφής, ληγμένο, χωρίς θέμα ή scope πέρα από το ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| Το IdP εφαρμόζει την πολιτική ομάδων και τους κανόνες ακροατή κατά την ανταλλαγή διακριτικών | `test_idp_enforces_policy_on_token_exchange` |
| Τα διαπιστευτήρια πελάτη παραμένουν εντός του ορίου κάθε υπηρεσίας | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Και τα δύο τελικά σημεία διακριτικών απορρίπτουν πολλαπλές μεθόδους ελέγχου ταυτότητας πελάτη με HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` και `Mcp-Name` πρέπει να αντιστοιχεί στο σώμα | `test_mcp_request_headers_must_match_body` |
| Διαπιστευτήρια με κλειδί τον εκδότη | `test_credentials_keyed_by_issuer_after_server_moves` |
| Σειρά εγγραφής, CIMD και DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Οι πάροχοι του MCP Python SDK λειτουργούν με τα δεδομένα δοκιμών | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Ο έλεγχος εντοπίζει τη διεύρυνση | `test_audit_detects_each_kind_of_broadening` |
| Τα απομαγνητοφωνημένα αρχεία και αυτό το README αντιστοιχούν στα δεδομένα δοκιμών | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Η [υλοποίηση TypeScript](solution/typescript/README.md) εκτελεί τις δοκιμές με τον
ίδιο έλεγχο. Από `solution/typescript`, εκτελέστε `npm ci`, `npm run build`, και
`npm test`. Καλύπτουν τους τρεις ακροατές, την απόρριψη λανθασμένου ακροατή, την
εναλλακτική λύση και την ορθή αποτυχία της, την `iss` αναντιστοιχία RFC 9207, το απορριφθέν διακριτικό
ανανέωσης, την ανακάλυψη με διαδρομή και τα διαπιστευτήρια με κλειδί τον εκδότη.

## Δοκιμάστε το με πραγματικό μισθωτή

Για να επαναλάβετε το εργαστήριο με πραγματικό πάροχο ταυτότητας, ελέγξτε πρώτα τα δημοσιευμένα
μεταδεδομένα του. Αναζητήστε `authorization_grant_profiles_supported` στον διακομιστή εξουσιοδότησης MCP και
στο IdP. Αν λείπει κάποιο από τα δύο, ο πάροχος δεν υποστηρίζει EMA και ο `identity_chaining_requested_token_types_supported`
πελάτης σας θα πρέπει να χρησιμοποιήσει την εναλλακτική λύση όπως στο απομαγνητοφωνημένο αρχείο 04. Στη συνέχεια, συγκρίνετε τα αποκωδικοποιημένα διακριτικά
με τον πίνακα στην
Κάθε διακριτικό στο εργαστήριο [Κάθε διακριτικό στο εργαστήριο](#every-token-in-the-lab).

> [!NOTE]
> Αυτό το εργαστήριο δεν έχει εκτελεστεί με Microsoft Entra ID, Okta ή οποιοδήποτε άλλο
> φιλοξενούμενο IdP. Το αν ένας συγκεκριμένος πάροχος εκδίδει ID-JAG και με ποιες αξιώσεις, είναι
> **ΜΗ ΕΠΑΛΗΘΕΥΜΕΝΟ** εδώ. Το [μάθημα για το Entra ID](../mcp-security-entra/README.md)
> παρουσιάζει μια λειτουργική ρύθμιση ανάθεσης χρήστη με πραγματικό μισθωτή.

## Τι δεν επαληθεύει αυτό το εργαστήριο

Αυτά δεν καλύπτονται από τις δοκιμές που εκτελέστηκαν και καθένα επισημαίνεται ως **ΜΗ ΕΠΑΛΗΘΕΥΜΕΝΟ**:

- Η συμπεριφορά πραγματικών παρόχων ταυτότητας, συμπεριλαμβανομένων των Microsoft Entra ID και Okta.
- Πραγματική δικτύωση και TLS. Όλα τα αιτήματα είναι κλήσεις συναρτήσεων εντός της ίδιας διεργασίας.
- Μέρη του εργαστηρίου Python που δεν επαναλαμβάνει η υλοποίηση TypeScript, όπως
  οι δοκιμές παρόχων SDK και η εγγραφή CIMD και DCR. Το README της τα αναφέρει.
- Έλεγχος Markdown και απόδοση Mermaid αυτού του README.
- Πλήρης συμμόρφωση διακομιστή MCP. Ο διακομιστής δεδομένων δοκιμών απαντά `tools/call` μόνο.
  Το αντικείμενο δυνατοτήτων του είναι αυτό που θα περιλάμβανε ένα αποτέλεσμα `server/discover` ,
  αλλά δεν εξυπηρετεί τη μέθοδο `server/discover` .
- Διαβεβαιώσεις SAML ή διακριτικά ανανέωσης IdP ως θέμα της ανταλλαγής διακριτικών.
- Διαχείριση κλειδιών σε περιβάλλον παραγωγής. Τα δεδομένα δοκιμών δημιουργούν προσωρινά κλειδιά κατά την εκκίνηση.

## Πώς σχετίζεται αυτό με άλλα μαθήματα

- [Ασφάλεια MCP](../../02-Security/README.md) εισάγει το OAuth για MCP και περιλαμβάνει
  το δείγμα CIMD και DCR σε TypeScript.
- [Το Entra ID](../mcp-security-entra/README.md) εκδίδει γενικά διακριτικά πρόσβασης Entra
  για ανάθεση χρήστη. Δεν παρουσιάζει την ανταλλαγή ID-JAG.
- [Η επίδειξη OAuth 2.0](../mcp-oauth2-demo/README.md) εκτελεί έναν διακομιστή εξουσιοδότησης Spring
  με `client_credentials`. Προηγείται της σύμβασης επέκτασης
  διαπιστευτηρίων πελάτη, όπως το ακροατήριο της βεβαίωσης πελάτη.

## Προέλευση πηγών

Ελέγχθηκε στις 2026-12-03 με βάση τις δημοσιευμένες σελίδες παρακάτω. Και οι δύο επεκτάσεις
εξουσιοδότησης αναφέρονται ως **Σταθερές** στην
[επισκόπηση επεκτάσεων](https://modelcontextprotocol.io/extensions/overview).

### Κανονιστικές πηγές

| Θέμα | Πηγή | Κατάσταση |
| --- | --- | --- |
| EMA: ανταλλαγή διακριτικών `audience` και `resource` (ΥΠΟΧΡΕΩΤΙΚΟ), ακροατήριο διακριτικού πρόσβασης (ΥΠΟΧΡΕΩΤΙΚΟ), ανακάλυψη μέσω `authorization_grant_profiles_supported` | [Επισκόπηση EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Προδιαγραφή EMA 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) ενότητες 4, 5.1, 6 | SEP-990, Σταθερό |
| Μορφή ID-JAG, `typ` `oauth-id-jag+jwt`, χωρίς διακριτικό ανανέωσης (ΔΕΝ ΣΥΝΙΣΤΑΤΑΙ), μεταδεδομένα IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) ενότητες 4.4.1, 4.4.3, 7 | Προσχέδιο Διαδικτύου IETF |
| Διαπιστευτήρια πελάτη: βεβαίωση `iss`, `sub`, και `aud` (μόνο εκδότης), δυνατότητα πελάτη στο `_meta`, προαιρετική διαφήμιση από τον διακομιστή | [Διαπιστευτήρια πελάτη OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [προδιαγραφή 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, Σταθερό |
| Οι επεκτάσεις είναι προαιρετικές· χρησιμοποιήστε εναλλακτική λύση ή απορρίψτε όταν δεν υποστηρίζονται | [Επισκόπηση επεκτάσεων](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Τρέχουσα |
| Σειρά ανακάλυψης εκδότη με διαδρομή (ΥΠΟΧΡΕΩΤΙΚΟ), ακριβής εκδότης μεταδεδομένων (ΥΠΟΧΡΕΩΤΙΚΟ) | [Ανακάλυψη διακομιστή εξουσιοδότησης](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (ΜΠΟΡΕΙ), χωρίς υπόθεση διακριτικού ανανέωσης (ΔΕΝ ΠΡΕΠΕΙ), όχι στα μεταδεδομένα πόρου (ΔΕΝ ΣΥΝΙΣΤΑΤΑΙ) | [Διακριτικά ανανέωσης](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Το step-up ζητά την ένωση των πεδίων scope | [Ροή εξουσιοδότησης step-up](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Απόκριση εξουσιοδότησης `iss` επικύρωση (ΥΠΟΧΡΕΩΤΙΚΟ), χωρίς κανονικοποίηση (ΔΕΝ ΠΡΕΠΕΙ) | [Επικύρωση απόκρισης εξουσιοδότησης](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Σειρά εγγραφής (ΣΥΝΙΣΤΑΤΑΙ), `application_type` (ΥΠΟΧΡΕΩΤΙΚΟ), διαπιστευτήρια με κλειδί τον εκδότη (ΥΠΟΧΡΕΩΤΙΚΟ) | [Εγγραφή πελάτη](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28· το DCR έχει καταργηθεί |
| Η ανανέωση δεν μπορεί να διευρύνει το scope | [RFC 6749 ενότητα 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Οι διευθύνσεις URL μεταδεδομένων και ο εκδότης αντιστοιχούν | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) ενότητες 3.1 και 3.3 | RFC |
| Διακριτικό πρόσβασης `typ` `at+jwt` και `iss` και `aud` έλεγχοι | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) ενότητα 4 | RFC |
| Ανταλλαγή διακριτικών, παραχώρηση JWT bearer και βεβαιώσεις πελάτη, PKCE, ενδείξεις πόρου, μεταδεδομένα προστατευμένου πόρου | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Πρακτική εργαστηρίου, όχι προδιαγραφή

- Το `user_delegation_required` σφάλμα και ο κανόνας σύμφωνα με τον οποίο τα διακριτικά υπηρεσίας δεν μπορούν να
  καλούν εργαλεία χρήστη αποτελούν πολιτική του διακομιστή αυτού του εργαστηρίου.
- Η πολιτική ομάδων του IdP, τα επιτρεπόμενα πεδία scope ανά υπηρεσία και η
  επιλογή του διακομιστή εξουσιοδότησης να απορρίπτει `offline_access` είναι ρυθμίσεις των δεδομένων δοκιμών.
- Η επανεξουσιοδότηση με τα ίδια πεδία scope μετά την απόρριψη ενός διακριτικού ανανέωσης είναι μια ασφαλής
  πρακτική που απορρέει από το παραπάνω ΔΕΝ ΠΡΕΠΕΙ. Η προδιαγραφή δεν
  ορίζει τι κάνει στη συνέχεια ο πελάτης.
- Η απόρριψη αναγνωριστικού πελάτη που αντιστοιχεί σε θέμα χρήστη, η απόρριψη επαναχρησιμοποιημένων
  βεβαιώσεων και ο περιορισμός της διάρκειας ζωής της βεβαίωσης στα 300 δευτερόλεπτα είναι επιλογές
  ενίσχυσης της ασφάλειας.
- `X-Fixture-User` υποκαθιστά μια συνεδρία προγράμματος περιήγησης. Οι πραγματικοί διακομιστές εξουσιοδότησης
  χρησιμοποιούν cookies και σελίδα σύνδεσης.

Επιστροφή στα [Προχωρημένα θέματα](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->