# Εκτελέστε την ίδια κλήση σε δύο πραγματικά αντίγραφα

> Αυτό το μάθημα απευθύνεται στην [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Αυτό το προαιρετικό μάθημα επεκτείνει το [εργαστήριο 10, στρατηγικές ανάπτυξης](../README.md). Ξεκινάτε
δύο διακομιστές MCP ως ξεχωριστές διεργασίες λειτουργικού συστήματος, τοποθετείτε έναν διακομιστή μεσολάβησης round-robin
μπροστά τους και τους δίνετε έναν κοινό χώρο αποθήκευσης. Έπειτα διακόπτετε σκόπιμα έναν από αυτούς και
ελέγχετε ότι ο καλών σας δεν το αντιλαμβάνεται.

Φανταστείτε ένα βεστιάριο με δύο υπαλλήλους και μία κρεμάστρα. Ο αριθμός του εισιτηρίου σας βρίσκεται
στην κρεμάστρα, όχι στη μνήμη κάποιου υπαλλήλου, οπότε οποιοσδήποτε υπάλληλος μπορεί να πάρει το
παλτό σας. Ο υπάλληλος εξακολουθεί να ελέγχει ότι το εισιτήριο είναι δικό σας. Αν ένας υπάλληλος
κάνει διάλειμμα, ο άλλος συνεχίζει να εργάζεται από την ίδια κρεμάστρα.

Υπολογίστε 45–60 λεπτά για το τοπικό μέρος. Το μέρος του Azure είναι προαιρετικό.

## Τι θα μάθετε

- Γιατί ένας διακομιστής της 2026-07-28 δεν χρειάζεται συνάφεια συνεδρίας και τι την αντικαθιστά.
- Πώς ένα handle που εκδίδει ο διακομιστής παραμένει συνδεδεμένο με τον καλούντα που το δημιούργησε, σε
  κάθε αντίγραφο.
- Πώς να επαναλάβετε με ασφάλεια την προσπάθεια αν ένα αντίγραφο πεθάνει μετά την ολοκλήρωση της δέσμευσης: ένα νέο JSON-RPC
  `id`, το ίδιο κλειδί λειτουργίας της εφαρμογής και χωρίς διπλή παρενέργεια.
- Πώς ένα W3C `traceparent` στο `_meta` σάς επιτρέπει να συνδέετε spans από διαφορετικά
  αντίγραφα.
- Πώς να μετρήσετε την καθυστέρηση ψυχρής και θερμής εκκίνησης, τις κλήσεις ανά αντίγραφο και τις λειτουργίες
  του χώρου αποθήκευσης, και έπειτα να μετατρέψετε τις μετρήσεις σε *εκτίμηση*.
- Γιατί μια μακρά `subscriptions/listen` ροή και τα χρονικά όρια εκτέλεσης χωρίς διακομιστή κινούνται προς
  διαφορετικές κατευθύνσεις.

## Προαπαιτούμενα

- Ολοκληρώστε το [αιτήματα χωρίς κατάσταση και ρητά handles](../../../03-GettingStarted/17-stateless-core/README.md).
  Σε αυτό το εργαστήριο, τα αντίγραφα εντός της διεργασίας μεταφέρονται σε πραγματικές διεργασίες.
- Διαβάστε για τις [συνδρομές και τα συμβάντα αλλαγών](../../../03-GettingStarted/19-subscriptions/README.md)
  για τον πίνακα σύγκρισης που θα δείτε αργότερα σε αυτό το εργαστήριο.
- CPython 3.13.17 (τον στόχο του μαθήματος) και `mcp==2.3.0`. Οι καταγεγραμμένες εκτελέσεις
  παρακάτω χρησιμοποίησαν το CPython 3.13.14 στα Windows.
- Δεν απαιτούνται Docker, λογαριασμός cloud, API μοντέλου ή διαπιστευτήρια για το τοπικό μέρος.

## Πώς συνδέονται τα στοιχεία του περιβάλλοντος δοκιμών

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| Αρχείο | Ρόλος |
| --- | --- |
| `server.py` | Ένα αντίγραφο. Streamable HTTP χωρίς κατάσταση `MCPServer` με αποκρίσεις JSON. Εργαλεία `create_basket`, `add_item`, και `view_basket`. Αντιστοιχίζει ένα bearer token σε έναν principal, προσθέτει `x-replica` και `x-replica-pid` κεφαλίδες απόκρισης και εκθέτει `/healthz`. |
| `balancer.py` | Ένας μικρός αντίστροφος διακομιστής μεσολάβησης round-robin. Δεν καθηλώνει ποτέ έναν καλούντα σε κάποιο αντίγραφο. Αν δεν μπορεί να συνδεθεί, δοκιμάζει το επόμενο αντίγραφο. Αν ένα αντίγραφο πεθάνει αφού σταλεί το αίτημα, επιστρέφει `502` με `x-upstream-error: after-send`, επειδή δεν μπορεί να γνωρίζει αν το εργαλείο ολοκλήρωσε τη δέσμευση. |
| `fleet.py` | Εκκινεί και τα δύο αντίγραφα και τον εξισορροπητή σε εφήμερες θύρες loopback, περιμένει για `/healthz` με χρονικό όριο και τερματίζει ή επανεκκινεί ένα αντίγραφο. |
| `client.py` | Εκτελεί το σενάριο, καταγράφει ποιο αντίγραφο εξυπηρέτησε κάθε αίτημα, επαναλαμβάνει με ασφάλεια την προσπάθεια και εμφανίζει τις μετρήσεις. |
| `cost_estimate.py` | Μετατρέπει τις μετρημένες τιμές σε επισημασμένη εκτίμηση κόστους. |
| `test_two_replicas.py` | Επτά δοκιμές που αποδεικνύουν τις αμετάβλητες ιδιότητες. |
| `Dockerfile`, `../infra/` | Προαιρετική ανάπτυξη στο Azure Container Apps. Δεν εκτελέστηκε από τους συντάκτες του μαθήματος. |

Ο εξισορροπητής είναι ξεχωριστή διεργασία αντί για round robin στην πλευρά του πελάτη. Ένας
βρόχος στην πλευρά του πελάτη θα μπορούσε να επιλέγει μόνος του τα αντίγραφα, αλλά τότε ο πελάτης σας θα γνώριζε
τα αντίγραφα, ακριβώς αυτό που αποκρύπτει ένας πραγματικός εξισορροπητής φορτίου. Με έναν διακομιστή μεσολάβησης,
ο πελάτης βλέπει ένα URL, όπως θα συνέβαινε στο Azure.

## Εκτέλεση

Από τη ρίζα του αποθετηρίου:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

Σε macOS ή Linux, χρησιμοποιήστε το `python3` αν το `python` δεν βρίσκεται στη διαδρομή σας.

### Αναμενόμενη έξοδος

Τα αναγνωριστικά διεργασιών, οι θύρες, τα αναγνωριστικά ιχνηλάτησης και οι χρόνοι διαφέρουν σε κάθε εκτέλεση. Η σειρά των αντιγράφων
μπορεί να ξεκινά με το `B`. Αυτό προέρχεται από μια καταγεγραμμένη εκτέλεση:

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

Κάθε `[A#9:502 -> B#10:200]` ίχνος παραθέτει το αντίγραφο, το JSON-RPC `id`, και
την κατάσταση HTTP για κάθε προσπάθεια. Ο κωδικός εξόδου των Windows για μια διεργασία που τερματίστηκε είναι
`1`. Ο κωδικός εξόδου `70` προέρχεται από το άγκιστρο δοκιμής που προκαλεί τη διακοπή λειτουργίας ενός αντιγράφου αφού
ολοκληρώσει τη δέσμευση.

## Γιατί δεν χρειάζεται συνάφεια συνεδρίας

Η προδιαγραφή ορίζει το MCP ως πρωτόκολλο χωρίς κατάσταση. Στην
[Απουσία κατάστασης](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
οι διακομιστές **ΔΕΝ ΘΑ ΠΡΕΠΕΙ** να απαιτούν από τον πελάτη να επαναχρησιμοποιεί την ίδια σύνδεση ή
διεργασία, ενώ η κατάσταση που εκτείνεται σε πολλά αιτήματα **ΠΡΕΠΕΙ** να αναφέρεται με ένα ρητό
αναγνωριστικό που ο πελάτης περνά σε κάθε αίτημα. Η
[μεταφορά Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
αφαίρεσε τις συνεδρίες σε επίπεδο πρωτοκόλλου, επομένως δεν υπάρχει `Mcp-Session-Id` για δρομολόγηση.

Έτσι, ο κώδικάς σας αναλαμβάνει δύο εργασίες:

1. **Διατηρεί την κατάσταση εκτός της διεργασίας.** Και τα δύο αντίγραφα ανοίγουν το ίδιο αρχείο SQLite.
   Κάθε κλήση εργαλείου ανοίγει τη δική της σύντομη συναλλαγή και οι εγγραφές χρησιμοποιούν
   `BEGIN IMMEDIATE`, ώστε οι δύο διεργασίες να μην παρεμβάλλουν ποτέ η μία στη μέση μιας εγγραφής της άλλης.
2. **Εξουσιοδοτεί κάθε χρήση ενός handle.** `create_basket` επιστρέφει ένα
   μη προβλέψιμο `basket_id`, και ο χώρος αποθήκευσης καταγράφει τον principal που το κατέχει
   . `view_basket` και `add_item` αναζητούν το καλάθι *και* τον κάτοχο. Ο bob
   λαμβάνει την ίδια `Basket unavailable` απάντηση για το καλάθι κάποιου άλλου όπως και για ένα
   καλάθι που δεν υπάρχει, επομένως το σφάλμα δεν επιβεβαιώνει ότι το handle είναι
   έγκυρο.

Επειδή και οι δύο εργασίες υλοποιούνται στον κώδικα και στα δεδομένα, η ρύθμιση του Azure Container Apps για τη
[συνάφεια συνεδρίας](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
παραμένει στην προεπιλεγμένη τιμή της, `none`.

## Ανακυκλώστε ένα αντίγραφο και διατηρήστε την κατάσταση

`fleet.kill("A")` τερματίζει τη διεργασία του αντιγράφου A. Η προσπάθεια σύνδεσης του εξισορροπητή
αποτυγχάνει, οπότε στέλνει το αίτημα στο B, το οποίο διαβάζει το καλάθι από τον χώρο αποθήκευσης.
`fleet.restart("A")` εκκινεί μια νέα διεργασία με νέο αναγνωριστικό διεργασίας και νέα
θύρα, και ο εξισορροπητής ενημερώνεται για τη νέα διεύθυνση. Στη συνέχεια, το επανεκκινημένο A εξυπηρετεί ένα
καλάθι του οποίου τη δημιουργία δεν είδε ποτέ. Αυτή είναι η ιδιότητα οριζόντιας κλιμάκωσης: κανένα αντίγραφο
δεν έχει την κυριότητα οποιουδήποτε στοιχείου.

## Επαναλάβετε την προσπάθεια χωρίς διπλή παρενέργεια

Η επικίνδυνη περίπτωση αποτυχίας είναι ένα αντίγραφο που ολοκληρώνει τη δέσμευση και μετά πεθαίνει προτού
απαντήσει. Το άγκιστρο δοκιμής κάνει ακριβώς αυτό για την κλήση `cheese` :

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

Δύο κανόνες καθιστούν ασφαλή την επανάληψη της προσπάθειας:

- **Ένα νέο JSON-RPC `id` για κάθε προσπάθεια.** Το `id` συσχετίζει απλώς μια απόκριση
  με το αίτημά της. Η προδιαγραφή απαιτεί να διαφέρει από οποιοδήποτε αίτημα
  για το οποίο ο αποστολέας εξακολουθεί να περιμένει απάντηση, και δεν λέει τίποτα για το αν η εργασία
  έχει ήδη εκτελεστεί. Το SDK εκχωρεί ένα νέο `id` σε κάθε προσπάθεια, επομένως μην
  χρησιμοποιείτε το `id` για τον εντοπισμό διπλότυπων.
- **Το ίδιο κλειδί λειτουργίας για την ίδια πρόθεση.** `add_item` και
  `create_basket` απαιτούν ένα `operation_key`. Ο χώρος αποθήκευσης αποθηκεύει κάθε κλειδί ανά
  principal, μαζί με ένα αποτύπωμα των ορισμάτων και του αποτελέσματος, στην ίδια
  συναλλαγή με την αλλαγή. Μια επανάληψη με τα ίδια ορίσματα επιστρέφει το
  αποθηκευμένο αποτέλεσμα με `replayed: true`. Μια επανάληψη με *διαφορετικά* ορίσματα
  απορρίπτεται με `Operation key already used for a different request`.

`client.py` επαναλαμβάνει μόνο εργαλεία μόνο για ανάγνωση ή κλήσεις που περιλαμβάνουν κλειδί λειτουργίας.
Τα κλειδιά και τα καλάθια λήγουν, ώστε ο χώρος αποθήκευσης να παραμένει περιορισμένος.

## Συσχετίστε τα ίχνη μεταξύ των αντιγράφων

Η προδιαγραφή δεσμεύει το `traceparent`, `tracestate`, και τα `baggage` κλειδιά
στο [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
για το W3C Trace Context. `client.py` στέλνει ένα αναγνωριστικό ίχνους για ολόκληρη τη `cheese`
λειτουργία και ένα νέο αναγνωριστικό span για κάθε προσπάθεια:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Ο εξισορροπητής καταγράφει το αναγνωριστικό ίχνους που προώθησε και κάθε αντίγραφο γράφει μια γραμμή καταγραφής JSON
`tool_call` με `trace_id`, `parent_span_id`, `jsonrpc_id`, και
`operation_key`. Στην αναμενόμενη έξοδο, το αντίγραφο A κατέγραψε την προσπάθεια που ολοκλήρωσε τη δέσμευση
και το αντίγραφο B κατέγραψε την επανάληψη, και τα δύο με το ίχνος
`ba68082fee58d280957fa593d06a6a0d`. Αναζητήστε αυτό το αναγνωριστικό και θα βρείτε και τα δύο spans.
Ένα κακοσχηματισμένο `traceparent` αγνοείται και το αντίγραφο ξεκινά νέο ίχνος.

Αυτό το εργαστήριο γράφει γραμμές καταγραφής αντί να εξάγει spans OpenTelemetry, ώστε να
μπορείτε να τις διαβάσετε χωρίς συλλέκτη. Τα ονόματα των πεδίων αντιστοιχούν σε εκείνα που
θα έστελνε ένας εξαγωγέας.

## Μετρήστε την καθυστέρηση, τις κλήσεις και τις λειτουργίες του χώρου αποθήκευσης

Ο πίνακας καθυστέρησης έχει μία γραμμή ανά διεργασία *αντιγράφου*, ώστε ένα αντίγραφο που επανεκκινείται
να λαμβάνει νέα γραμμή:

- **Χρόνος εκκίνησης σε ms**: από τη δημιουργία της διεργασίας έως την υγιή `/healthz`.
- **Χρόνος ψυχρής εκκίνησης σε ms**: το πρώτο αίτημα MCP που εξυπηρέτησε αυτή η διεργασία.
- **Θερμό p50 σε ms**: η διάμεσος των υπολοίπων.
- **Αιτήματα** και **λειτουργίες χώρου αποθήκευσης**: που μετρά ο πελάτης, από κάθε
  διαδρομή `/stats` αντιγράφου και από τις γραμμές καταγραφής. Οι δοκιμές ελέγχουν ότι και οι
  τρεις συμφωνούν.

Πρόκειται για μετρήσεις loopback σε έναν υπολογιστή. Δείχνουν πού δαπανάται ο χρόνος,
όπως στην εκκίνηση του διερμηνέα, αλλά δεν αντιπροσωπεύουν την καθυστέρηση στο cloud. Οι δοκιμές ελέγχουν
αμετάβλητες ιδιότητες, όχι χρονικά όρια: εξυπηρέτησαν και τα δύο αντίγραφα και η κατάσταση διατηρήθηκε.

## Εκτιμήστε το κόστος με βάση τις μετρήσεις σας

`cost_estimate.py` είναι μια **εκτίμηση**, που επισημαίνεται ως πρακτική μηχανικής λογισμικού. Δεν
είναι λογαριασμός, τιμοκατάλογος ή απαίτηση πρωτοκόλλου:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Το μάθημα δεν παρέχει τιμές, επειδή αλλάζουν και εξαρτώνται από την περιοχή και
το νόμισμα. Αντιγράψτε το `prices.example.json` στο `prices.json`, συμπληρώστε τις μοναδιαίες
τιμές από τις συνδεδεμένες σελίδες τιμολόγησης του Azure και εκτελέστε:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

Η εκτίμηση χρησιμοποιεί μεγέθη vCPU και μνήμης που αντιστοιχούν στο `infra/main.bicep`. Δεν
αφαιρεί τη μηνιαία δωρεάν παροχή, επειδή αυτή η παροχή είναι κοινή για κάθε
εφαρμογή στη συνδρομή σας. Η γραμμική κλιμάκωση υπερεκτιμά τον υπολογιστικό φόρτο για μια εφαρμογή με μεγάλη κίνηση και
τον υποεκτιμά όταν το `minReplicas` διατηρεί ενεργά αδρανή αντίγραφα, επομένως συγκρίνετέ την
με πραγματικές τιμές αν κάνετε ανάπτυξη.

## Ροές μεγάλης διάρκειας έναντι ορίων φιλοξενίας

Οι σύντομες κλήσεις εργαλείων λειτουργούν σχεδόν σε κάθε περιβάλλον φιλοξενίας. Μια `subscriptions/listen` ροή
είναι διαφορετική: πρόκειται για ένα αίτημα του οποίου η απόκριση παραμένει ανοιχτή.

| Ερώτηση | `subscriptions/listen` (πρωτόκολλο) | Azure Container Apps | Azure Functions, έναυσμα HTTP |
| --- | --- | --- | --- |
| Πόσο μπορεί να διαρκέσει ένα αίτημα; | Δεν υπάρχει μέγιστο όριο στο πρωτόκολλο. Η ροή παραμένει ανοιχτή μέχρι να την ακυρώσει ο πελάτης, να την τερματίσει ο διακομιστής ή να κλείσει η μεταφορά. | Η εισερχόμενη κίνηση [έχει χρονικό όριο αιτήματος 240 δευτερολέπτων](https://learn.microsoft.com/azure/container-apps/ingress-overview). Η εισερχόμενη κίνηση Premium, που εκτελείται σε ειδικό προφίλ φόρτου εργασίας με χρέωση, προσθέτει ένα [χρονικό όριο αδράνειας αιτήματος 4–30 λεπτών](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (με προεπιλογή τα 4). | Μια συνάρτηση που ενεργοποιείται από HTTP πρέπει να απαντήσει εντός [230 δευτερολέπτων](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) σε κάθε πρόγραμμα. Μετά από αυτό, ο καλών λαμβάνει `502` ενώ η συνάρτηση συνεχίζει να εκτελείται. |
| Ξεχωριστό όριο εκτέλεσης | Κανένα. | Κανένα ανά αίτημα πέρα από την εισερχόμενη κίνηση. Τα αντίγραφα εκτελούνται μέχρι να μειωθεί η κλίμακα. | Χρονικό όριο συνάρτησης: Consumption, προεπιλογή 5 λεπτά και μέγιστο 10. Flex Consumption, Premium και Dedicated: προεπιλογή 30 λεπτά. |
| Τι συμβαίνει όταν η ροή τερματίζεται απροσδόκητα; | Η [μεταφορά κλείνει χωρίς αποτέλεσμα ολοκλήρωσης](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Ο πελάτης μπορεί να επανασυνδεθεί, πρέπει να στείλει ξανά `subscriptions/listen` και θα πρέπει να ανακτήσει την τρέχουσα κατάσταση, επειδή οι ειδοποιήσεις που χάθηκαν δεν αναπαράγονται. | Ισχύουν οι ίδιοι κανόνες πρωτοκόλλου. Η μείωση κλίμακας ή μια νέα αναθεώρηση μπορεί επίσης να τερματίσει ανοιχτές ροές. | Ισχύουν οι ίδιοι κανόνες πρωτοκόλλου, αλλά το όριο επιτυγχάνεται πολύ συχνότερα. |
| Καταλληλότητα για αυτό το εργαστήριο | Δεν χρησιμοποιείται. Τα εργαλεία αυτού του εργαστηρίου είναι σύντομες κλήσεις. | Κατάλληλο για σύντομες κλήσεις. Οι ροές μεγάλης διάρκειας απαιτούν πελάτη που επανασυνδέεται και ανακτά ξανά τα δεδομένα. | Οι σύντομες κλήσεις είναι κατάλληλες. Μια ροή ακρόασης μεγάλης διάρκειας δεν χωρά στο όριο HTTP. |

Τα όρια φιλοξενίας είναι δεδομένα της πλατφόρμας. Το αν θα γίνονται αποδεκτές οι συχνές επανασυνδέσεις είναι
πρακτική μηχανικής λογισμικού, όχι απαίτηση πρωτοκόλλου. Το αν το όριο των 240 δευτερολέπτων του
Container Apps διακόπτει μια ροή που συνεχίζει να στέλνει συμβάντα δεν έχει επαληθευτεί
εδώ. Δοκιμάστε το στη δική σας ανάπτυξη προτού βασιστείτε σε αυτό.

## Προαιρετικά: ανάπτυξη στο Azure Container Apps με περιορισμένο προϋπολογισμό

> [!IMPORTANT]
> **ΜΗ ΕΠΑΛΗΘΕΥΜΕΝΗ ανάπτυξη.** Οι συντάκτες του μαθήματος συνέταξαν και έλεγξαν με lint το
> `infra/main.bicep` με το Bicep CLI 0.49.2, αλλά δεν δημιούργησαν την εικόνα ούτε
> αναπτύξτε το. Τα βήματα δημιουργούν χρεώσιμους πόρους: ένα Basic
> container registry, έναν λογαριασμό αποθήκευσης, έναν χώρο εργασίας Log Analytics και μια
> εφαρμογή κοντέινερ. Ο προϋπολογισμός στέλνει ειδοποιήσεις, αλλά δεν σταματά τις δαπάνες, και τα δεδομένα
> κόστους μπορεί να καθυστερήσουν 8–24 ώρες. Διαγράψτε τα πάντα όταν τελειώσετε.

`infra/main.bicep` διατηρεί την ανάπτυξη μικρή:

- `minReplicas: 0` από προεπιλογή, ώστε η εφαρμογή [κλιμακώνεται στο μηδέν](https://learn.microsoft.com/azure/container-apps/scale-app)
  και δεν έχει χρεώσεις χρήσης όταν είναι ανενεργή.
- `maxReplicas: 2`, το μέγιστο που επιτρέπει το πρότυπο.
- Συνάφεια συνεδρίας `none`, λειτουργία μίας αναθεώρησης και 0,25 vCPU με 0,5 GiB ανά
  αντίγραφο.
- Όριο ημερήσιας πρόσληψης δεδομένων Log Analytics και διατήρηση 30 ημερών.
- Μηνιαίος προϋπολογισμός με ειδοποιήσεις στο 50% και 90% του πραγματικού κόστους και στο 100% του
  προβλεπόμενου κόστους.
- Η εικόνα λαμβάνεται με διαχειριζόμενη ταυτότητα, ενώ τυχαία διακριτικά bearer μεταβιβάζονται ως
  μυστικό. Ο διακομιστής αρνείται να ξεκινήσει εκτός loopback με τα δημόσια δοκιμαστικά
  διακριτικά.

> [!WARNING]
> Το πρότυπο προσαρτά το αρχείο SQLite από ένα κοινόχρηστο στοιχείο Azure Files. Έτσι περιορίζεται
> η άσκηση σε ένα μόνο κινούμενο μέρος, αλλά η χρήση SQLite μέσω συστήματος αρχείων δικτύου είναι
> ασφαλής μόνο με χαμηλό βαθμό ταυτόχρονης πρόσβασης, σύμφωνα με τις
> [οδηγίες του ίδιου του SQLite](https://www.sqlite.org/useovernet.html). Για πραγματική
> κίνηση, χρησιμοποιήστε την ίδια σύμβαση αποθήκευσης σε μια διαχειριζόμενη βάση δεδομένων.

Κάντε ανάπτυξη με PowerShell 7 και το Azure CLI. `az acr build` δημιουργεί την εικόνα στο
Azure, επομένως δεν χρειάζεστε Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Το σενάριο εμφανίζει τη διεύθυνση URL MCP και ορίζει τα `TWO_REPLICAS_TOKEN` και
`TWO_REPLICAS_BOB_TOKEN` στη συνεδρία PowerShell, χωρίς να τα εμφανίζει.

Για να μετρήσετε δύο θερμά αντίγραφα, αυξήστε το ελάχιστο μόνο όσο διαρκούν οι μετρήσεις:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Για να μετρήσετε μια ψυχρή εκκίνηση, περιμένετε ώσπου η εφαρμογή να κλιμακωθεί στο μηδέν. Η μείωση κλίμακας
γίνεται μετά από μια περίοδο αναμονής, γι' αυτό ελέγξτε με
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Έπειτα εκτελέστε ξανά τον πελάτη. Το πρώτο αίτημά του περιλαμβάνει την εκκίνηση του αντιγράφου.

Τα ονόματα των αντιγράφων προέρχονται από τη μεταβλητή περιβάλλοντος `CONTAINER_APP_REPLICA_NAME` .
Οι λειτουργίες αποθήκευσης και η συσχέτιση ιχνών προέρχονται από τα
[αρχεία καταγραφής κονσόλας στο Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

Μετρήστε το πραγματικό κόστος στην πύλη Azure: ανοίξτε την **Διαχείριση κόστους** > **Ανάλυση
κόστους**, , ορίστε ως εύρος την ομάδα πόρων σας, ομαδοποιήστε κατά **Μετρητή**, και χρησιμοποιήστε
ημερήσια λεπτομέρεια. Συγκρίνετέ το με την `cost_estimate.py` έξοδο και προσαρμόστε
τις παραδοχές σας. Αφήστε να περάσει μία ημέρα μέχρι να φτάσουν τα δεδομένα.

Διαγράψτε τα πάντα:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Η δεύτερη εντολή εμφανίζει το `false` όταν ολοκληρωθεί η διαγραφή.

## Επαλήθευση

Εκτελέστε τις δοκιμές από `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Αναμενόμενο αποτέλεσμα: `7 passed`. Κάθε δοκιμή ξεκινά το δικό της ζεύγος αντιγράφων, επομένως η
σουίτα διαρκεί ένα ή δύο λεπτά. Προσθέστε `-s` για να δείτε τον πίνακα καθυστέρησης.

| Κριτήριο | Δοκιμή |
| --- | --- |
| Οι κλήσεις εναλλάσσονται μεταξύ δύο διεργασιών και ένας χειριστής από ένα αντίγραφο λειτουργεί και στο άλλο, χωρίς κεφαλίδα συνεδρίας | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Ένας άλλος κύριος χρήστης απορρίπτεται και στα δύο αντίγραφα, ενώ ένα αίτημα χωρίς διακριτικό λαμβάνει `401` | `test_other_principal_is_denied_on_either_replica` |
| Τερματίστε το αντίγραφο που δημιούργησε έναν χειριστή, συνεχίστε να εργάζεστε στο άλλο, επανεκκινήστε το και διαβάστε την ίδια κατάσταση και στα δύο· ο bob εξακολουθεί να απορρίπτεται | `test_recycling_a_replica_preserves_authorized_state` |
| Μια διακοπή λειτουργίας μετά την επικύρωση επαναλαμβάνεται με νέο JSON-RPC `id` και το ίδιο κλειδί λειτουργίας, χωρίς διπλό στοιχείο· η επαναχρησιμοποίηση του κλειδιού με διαφορετικά ορίσματα απορρίπτεται | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Ένα αναγνωριστικό ίχνους συνδέει τον εξισορροπητή και τα δύο αντίγραφα· ένα κακοσχηματισμένο `traceparent` ξεκινά νέο ίχνος | `test_traceparent_correlates_spans_across_replicas` |
| Μετρώνται η ψυχρή και η θερμή καθυστέρηση, τα αιτήματα ανά αντίγραφο και οι λειτουργίες αποθήκευσης, υπολογίζονται με τρεις τρόπους και τροφοδοτούν μια εκτίμηση με ετικέτα | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Ένα αντίγραφο που είναι δεσμευμένο εκτός loopback αρνείται τα δημόσια δοκιμαστικά διακριτικά | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Ελέγξτε τις γνώσεις σας:

- Γιατί μπορεί ο εξισορροπητής να κάνει failover σε περίπτωση σφάλματος σύνδεσης, αλλά όχι αφού έχει
  στείλει το αίτημα;
- Τι θα πήγαινε στραβά αν η επανάληψη χρησιμοποιούσε ξανά το κλειδί λειτουργίας, αλλά άλλαζε το
  στοιχείο;
- Ποιοι αριθμοί στον πίνακα θα άλλαζαν στο Azure και ποιοι θα παρέμεναν
  ίδιοι;

## Προέλευση πηγών

Προδιαγραφές (2026-07-28):

- [Αποστατικότητα](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  και [`_meta` πλαίσιο ιχνών](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Μεταφορά Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Συνδρομές και ακύρωση](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([έκδοση](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, και `streamable_http_app()` με
  `stateless_http=True` και `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` μεταφέρει το `_meta`, συμπεριλαμβανομένων των
  `traceparent`: `src/mcp/server/mcpserver/context.py` και
  `src/mcp/server/context.py`.
- Ένα νέο JSON-RPC `id` ανά αίτημα: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Ένα `502` από τον εξισορροπητή εμφανίζεται ως `MCPError` με κωδικό `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, στη Microsoft Learn:

- [Επισκόπηση εισερχόμενης κίνησης](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [συνάφεια συνεδρίας](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  και [ρυθμίσεις εισερχόμενης κίνησης περιβάλλοντος](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Κανόνες κλιμάκωσης και όρια αντιγράφων](https://learn.microsoft.com/azure/container-apps/scale-app),
  [ανιχνευτές εύρυθμης λειτουργίας](https://learn.microsoft.com/azure/container-apps/health-probes),
  και [προσαρτήσεις αποθήκευσης Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Χρέωση και δωρεάν πίστωση](https://learn.microsoft.com/azure/container-apps/billing)
  και [ενσωματωμένες μεταβλητές περιβάλλοντος](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Χρονικά όρια Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  και [όρια ενεργοποίησης HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Δημιουργία προϋπολογισμών](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  και [ημερήσιο όριο Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Τιμές: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), και
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Οι συντάκτες του μαθήματος συνέταξαν και έλεγξαν με lint το `infra/main.bicep` (Bicep CLI 0.49.2,
χωρίς προειδοποιήσεις) και το ανέλυσαν `infra/deploy.ps1` χωρίς σφάλματα. Δεν επαληθεύτηκαν: μια
ανάπτυξη του προτύπου, η δημιουργία της εικόνας, η εκτέλεση του σεναρίου ανάπτυξης,
το κλείδωμα SQLite στο Azure Files, η διαγραφή προϋπολογισμών, τα ερωτήματα KQL, το πραγματικό κόστος
και ο τρόπος με τον οποίο τα Container Apps ή τα Functions διαχειρίζονται μια μακρά `subscriptions/listen`
ροή.

## Τι ακολουθεί

Επιστρέψτε στο [εργαστήριο 10, στρατηγικές ανάπτυξης](../README.md), ή διαβάστε για
[την κλιμάκωση μιας αποστατικής εφαρμογής MCP](../../../05-AdvancedTopics/mcp-scaling/README.md)
και μοτίβα παραγωγικού περιβάλλοντος.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->