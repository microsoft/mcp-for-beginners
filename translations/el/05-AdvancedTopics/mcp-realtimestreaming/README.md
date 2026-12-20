# Επεξεργασία δεδομένων σε πραγματικό χρόνο μέσω MCP

> Αυτό το μάθημα αφορά την προδιαγραφή [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Τα εκτελέσιμα παραδείγματα χρησιμοποιούν Python **3.13.17** και `mcp` **2.3.0** από το
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Στάδιο 5 · Προχωρημένο · Εκτιμώμενη διάρκεια 60–120 λεπτά**, χωρίς να υπολογίζονται η ρύθμιση, οι λήψεις
και η παροχή πόρων cloud. Ολοκληρώστε το [Module 09](../../09-CaseStudy/README.md)
και προετοιμάστε το [τοπικό περιβάλλον δοκιμών](../README.md#run-and-validate).
Ένας broker είναι μια υπηρεσία που λαμβάνει και διανέμει συμβάντα μεταξύ εφαρμογών.
Μια συνδρομή Pulsar ορίζει τον τρόπο με τον οποίο οι καταναλωτές μοιράζονται και επιβεβαιώνουν μηνύματα.
Τα συμβάντα που αποστέλλονται από τον διακομιστή (SSE) είναι ένας τρόπος με τον οποίο ένας διακομιστής στέλνει συμβάντα μέσω HTTP.

## Μαθησιακοί στόχοι

- Διακρίνετε τη ροή δεδομένων broker από τη ροή αποκρίσεων MCP.
- Επεξεργαστείτε μια περιορισμένη δέσμη συμβάντων με πρόοδο που αφορά το συγκεκριμένο αίτημα.
- Εφαρμόστε πολιτικές ελέγχου ροής, ακύρωσης, διάταξης και επανάληψης.
- Επιλέξτε μεταξύ ενός χειριστηρίου εργασίας, μιας συνδρομής και της προόδου αιτήματος και
  ανακτήστε την κατάσταση μετά από κάθε αντίστοιχη αποτυχία.
- Σχεδιάστε μια ενσωμάτωση Kafka/Pulsar πίσω από ένα διαλειτουργικό τελικό σημείο MCP.

## Εκτέλεση του παραδείγματος

Ξεκινήστε με το `stream_observations` στο
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Επεξεργάζεται 1–10
συνθετικές παρατηρήσεις, αναφέρει την πρόοδο μετά από καθεμία και επιστρέφει ένα τελικό
δομημένο αποτέλεσμα. Οι συνθετικές τιμές είναι ρητά δεδομένα δοκιμών, όχι
εφεδρική λύση παραγωγής σε περίπτωση αποτυχίας broker.

Από το `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Η δοκιμή καλεί μέσω του επίσημου SDK, επαληθεύει τη σειρά των παρατηρήσεων και τις
τρεις ενημερώσεις προόδου, και ελέγχει το τελικό `resultType: "complete"`.
Στην έξοδο του προγράμματος-πελάτη, αναζητήστε ένα αποτέλεσμα που περιέχει τρεις παρατηρήσεις με
τιμές ακολουθίας `0`, `1`, και `2`. Αν αποτύχει η εισαγωγή Python, ενεργοποιήστε το
περιβάλλον από τη ρύθμιση του [module](../README.md#run-and-validate).
Ο [προσαρμογέας ουράς](../../../../05-AdvancedTopics/samples/queue_transport.py) παρουσιάζει ουρές
ενός μηνύματος με περιορισμένο μέγεθος και ντετερμινιστικό καθαρισμό μεταφοράς.

## Τρεις διαφορετικές ροές

| Ροή | Σκοπός | Διάρκεια ζωής |
| --- | --- | --- |
| Θέμα broker | Μόνιμα συμβάντα και σημεία ελέγχου | Ανεξάρτητη από το MCP |
| Απόκριση εργαλείου/προόδου | Αναφορά εργασίας για μία λειτουργία | Το συγκεκριμένο αίτημα |
| `subscriptions/listen` | Ειδοποιήσεις αλλαγών με ρητή συμμετοχή | Μία ροή POST |

Μην αποστέλλετε αυθαίρετα δεδομένα τηλεμετρίας ως ειδοποιήσεις αλλαγών πόρων MCP ούτε αφήνετε
ένα αίτημα εργαλείου ανοιχτό επ' αόριστον ως γενική συνδρομή broker. Εκθέστε περιορισμένα
ερωτήματα, στιγμιότυπα ή χειριστήρια δρομέα που εκδίδει ο διακομιστής, κατάλληλα για την
εφαρμογή. Τα χειριστήρια πρέπει να λήγουν, να μπορούν να ανακληθούν και να ελέγχεται η εξουσιοδότηση σε κάθε χρήση.

Το MCP δεν έχει αρχικοποίηση σε επίπεδο σύνδεσης ούτε συνεδρία πρωτοκόλλου. Μια διακοπείσα
ροή απόκρισης χάνει το αίτημα που βρίσκεται σε εξέλιξη· το τρέχον Streamable HTTP δεν
συνεχίζεται μέσω αναγνωριστικών συμβάντων SSE ή του `Last-Event-ID`. Ένας δρομέας εφαρμογής μπορεί να
υποστηρίξει σκόπιμη επανάληψη, αλλά αυτό δεν σημαίνει ότι η μεταφορά μπορεί να συνεχιστεί.

## Ρώτα ξανά αργότερα, πες μου όταν αλλάξει ή ενημέρωσέ με για την πρόοδό του

Όταν ένα πρόγραμμα-πελάτης δεν μπορεί απλώς να περιμένει απάντηση, θέτει μία από τρεις
ερωτήσεις. Το MCP 2026-07-28 απαντά σε καθεμία με διαφορετικό μηχανισμό και καθένας
αποτυγχάνει με διαφορετικό τρόπο. Επιλέξτε με βάση την ερώτηση που θέτετε, όχι με βάση τη λέξη
«ροή»:

| Μοτίβο | Μηχανισμός MCP | Ροή που χρησιμοποιείται | Ποιος την ξεκινά | Τι συμβαίνει σε περίπτωση αποτυχίας | Τι κάνει στη συνέχεια το πρόγραμμα-πελάτης | Εργαστήριο |
| --- | --- | --- | --- | --- | --- | --- |
| **Ρώτα ξανά αργότερα** | Η επέκταση Tasks, `io.modelcontextprotocol/tasks`. Είναι επέκταση Beta που ενεργοποιείτε προαιρετικά, όχι μέρος του βασικού πρωτοκόλλου. Μια κλήση επιστρέφει ένα χειριστήριο εργασίας· στη συνέχεια χρησιμοποιείτε τα `tasks/get`, `tasks/update`, και `tasks/cancel`. | Δεν διατηρείται καμία ροή ανοιχτή. Κάθε έλεγχος κατάστασης είναι ένα σύντομο αίτημα με τη δική του απόκριση. | Το πρόγραμμα-πελάτης δηλώνει την επέκταση. Ο διακομιστής αποφασίζει, ανά αίτημα, αν θα επιστρέψει χειριστήριο. | Η εργασία κάποιου άλλου `tasks/get` λαμβάνει `-32602`. Ένα `tasks/cancel` επιβεβαιώνεται ενώ η εργασία εξακολουθεί να `working`. | Διατηρήστε το αναγνωριστικό εργασίας σε μόνιμη αποθήκευση και ελέγχετε την κατάστασή της ανά `pollIntervalMs` μέχρι να φτάσει σε τελική κατάσταση. | [Εργαστήριο Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Πες μου όταν αλλάξει ο κατάλογος** | Βασικό `subscriptions/listen`, με φίλτρα όπως `toolsListChanged` ή `resourceSubscriptions`, επιβεβαίωση και ειδοποιήσεις με ετικέτα το αναγνωριστικό συνδρομής. | Η δική του μακρόβια ροή απόκρισης του αιτήματος ακρόασης. | Το πρόγραμμα-πελάτης, δηλώνοντας τους τύπους ειδοποιήσεων που θέλει. | Η ροή τερματίζεται χωρίς `subscriptions/listen` αποτέλεσμα. Μια αλλαγή που έγινε όσο ήταν εκτός σύνδεσης δεν επαναλαμβάνεται. | Ξεκινήστε ξανά την ακρόαση με νέο αναγνωριστικό αιτήματος, περιμένετε τη νέα επιβεβαίωση και, στη συνέχεια, διαβάστε ξανά όσα χρειάζεστε. | [Εργαστήριο συνδρομών](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Πες μου πώς εξελίσσεται αυτό το αίτημα** | Βασικό `notifications/progress`, αντιστοιχισμένο με το `progressToken` που έστειλε το αίτημα στο `_meta`. | Τη ροή απόκρισης του συγκεκριμένου αιτήματος. | Το πρόγραμμα-πελάτης, στέλνοντας ένα `progressToken`. Ο διακομιστής επιλέγει αν θα αναφέρει την πρόοδο. | Η απάντηση χάνεται αφού η πρόοδος φτάσει στο 2 από 2. Τίποτα δεν συνεχίζει τη ροή ή επαναπαραδίδει την απάντηση. | Διαβάστε ξανά για να μάθετε το αποτέλεσμα ή στείλτε νέο αίτημα με νέο αναγνωριστικό αιτήματος. Για μια εγγραφή, στείλτε ένα κλειδί λειτουργίας. | [Εργαστήριο συνδρομών, ροή κλήσης](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Μπορείτε να τα χρησιμοποιήσετε μαζί. Το εργαστήριο συνδρομών διατηρεί ανοιχτή μια ροή ακρόασης
ενώ καλεί ένα εργαλείο που αναφέρει πρόοδο, και το πρόγραμμα-πελάτης διακρίνει τα δύο
με βάση τα `subscriptionId` και `progressToken`.

### Καταγραφή και έλεγχος των ιχνών

Κάθε ίχνος αποτυχίας παρακάτω προέρχεται από πραγματική εκτέλεση του κώδικα διακομιστή των ίδιων των εργαστηρίων,
όχι από χειρόγραφο παράδειγμα. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) εκτελεί
κάθε σενάριο σε ξεχωριστή διεργασία Python, καταγράφει κάθε μήνυμα και εισάγει
μία αποτυχία. Από το `05-AdvancedTopics/mcp-realtimestreaming/traces`, εκτελέστε:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` εκτελεί ξανά και τα δύο εργαστήρια και συγκρίνει μια νέα καταγραφή με τα αποθηκευμένα
δεδομένα δοκιμών. Εκτυπώνει `Checked 3 fixtures: a fresh capture of each lab matches.`
Εκτελέστε το σενάριο χωρίς `--check` για να ξαναγράψετε τα δεδομένα δοκιμών μετά από αλλαγή εργαστηρίου.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) διαβάζει μόνο τα αποθηκευμένα δεδομένα δοκιμών, επομένως
δεν χρειάζεται δίκτυο. Τερματίζει με `Ran 19 tests` και `OK`, και κάθε δοκιμή
ονομάζεται σύμφωνα με τον ισχυρισμό που ελέγχει, όπως το
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Κάθε απόσπασμα συμπτύσσεται σε μία γραμμή ανά μήνυμα:

- `->` είναι από το πρόγραμμα-πελάτη προς τον διακομιστή, `<-` είναι από τον διακομιστή προς το πρόγραμμα-πελάτη και `XX` είναι μήνυμα διακομιστή
  που απέκρυψε το ρελέ δοκιμών.
- `#` Οι γραμμές δείχνουν τι είδε η εφαρμογή-πελάτης ή ένα βήμα που εκτέλεσε το εργαστήριο.
- Τα αποσπάσματα παραλείπουν `jsonrpc`, την έκδοση πρωτοκόλλου ανά αίτημα, `_meta` (τις πληροφορίες προγράμματος-πελάτη και τις δυνατότητες
  του προγράμματος-πελάτη), τις υποδείξεις cache, τους χρόνους TTL, τις χρονικές σημάνσεις εργασιών,
  `isError: false`το περιεχόμενο `type`και ένα πόρου `uri` και `mimeType` στα
  αποτελέσματα ανάγνωσης. Παραλείπουν επίσης τις `server/discover` και `tools/list`
  ανταλλαγές. Διατηρούν τα `progressToken` και το αναγνωριστικό συνδρομής. Τα δεδομένα δοκιμών
  περιέχουν όλα τα μηνύματα και το `test_readme_excerpts_come_from_the_fixtures`
  ελέγχει κάθε γραμμή αποσπάσματος σε σχέση με αυτά.

### Ίχνος αποτυχίας: Ρώτα ξανά αργότερα

Πηγή: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
που καταγράφηκε από το [εργαστήριο Tasks της Python](../mcp-tasks/solution/python/README.md)
μέσω Streamable HTTP στη μνήμη. Κάθε ζεύγος `->` και `<-` είναι ένα POST και η απόκριση HTTP του. Η Alice και ο Bob είναι ξεχωριστοί πελάτες με δικά τους διακριτικά bearer,
οπότε ο καθένας ξεκινά από το αναγνωριστικό αιτήματος 1 με
αντικαθιστά το τυχαίο αναγνωριστικό εργασίας και το αρχείο δεδομένων δοκιμών δεν καταγράφει ποτέ την `server/discover`. `<taskId>`
κεφαλίδα. `Authorization`
Τι δείχνει

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**ένα χειριστήριο εργασίας δεν είναι διαπιστευτήριο και η επιβεβαίωση ακύρωσης:** δεν σημαίνει ότι ολοκληρώθηκε η εργασία. Το αίτημα του Bob απορρίπτεται και η εργασία της Alice
παραμένει σε κατάσταση
μέχρι ένας μεταγενέστερος έλεγχος κατάστασης να δείξει `working` Σε μια απόκριση `cancelled`.

το `tasks/get` περιγράφει την ίδια την απόκριση, `resultType: "complete"` και το
περιγράφει την εργασία. Αυτοί οι κανόνες προέρχονται από την `status` Προδιαγραφή Tasks
[Ακύρωση εργασίας](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [«Σε περίπτωση επιτυχίας, ο διακομιστής](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  ΠΡΕΠΕΙ **να επιβεβαιώσει το αίτημα με κενό** αποτέλεσμα». Η παρατηρήσιμη κατάσταση της εργασίας
  ΜΠΟΡΕΙ "**να παραμείνει** ή να είναι κάποια `working` (άλλη μη τελική κατάσταση
  μετά την επιβεβαίωση». «Η ακύρωση είναι) συνεργατική
  **Το αίτημα δηλώνει την πρόθεση και ο διακομιστής αποφασίζει αν**: και πότε θα την ικανοποιήσει.»
  Ζητήματα ασφάλειας
- [«Οι διακομιστές](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  ΠΡΕΠΕΙ **να διενεργούν ελέγχους ταυτοποίησης και εξουσιοδότησης σε κάθε** αίτημα που σχετίζεται με εργασία, ώστε να διασφαλίζουν ότι ο πελάτης έχει άδεια πρόσβασης σε μια
  εργασία.»
  Έλεγχος κατάστασης εργασίας
- [«Οι πελάτες](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  ΣΥΝΙΣΤΑΤΑΙ **να αποθηκεύουν τα αναγνωριστικά εργασιών σε μόνιμη αποθήκευση, ώστε ο έλεγχος κατάστασης να μπορεί να** συνεχιστεί μετά από κατάρρευση ή επανεκκίνηση.»
  Για ένα «Μη έγκυρο ή ανύπαρκτο

», τα σφάλματα του πρωτοκόλλου `taskId`αναφέρουν ότι «Οι διακομιστές
[ΠΡΕΠΕΙ](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
να επιστρέφουν αυτό το σφάλμα για **», δηλαδή** . Η `tasks/get`προδιαγραφή δεν ορίζει σφάλμα για εργασία άλλου καλούντος. Η επιστροφή του ίδιου `-32602`σφάλματος
είναι η πρακτική του εργαστηρίου
`-32602` , ώστε ο καλών να μην μπορεί να
[μάθει αν υπάρχει εργασία κάποιου άλλου. Η προδιαγραφή επιτρέπει επίσης σε έναν πελάτη να σταματήσει](../mcp-tasks/README.md#practice-in-this-lab)τον έλεγχο κατάστασης μόλις καλέσει το
. Αν το αποτέλεσμα είναι σημαντικό για εσάς, συνεχίστε τον
έλεγχο κατάστασης: η εργασία μπορεί ακόμη να ολοκληρωθεί ως `tasks/cancel`Ίχνος αποτυχίας: Πες μου όταν αλλάξει ο κατάλογος
Πηγή: `completed`.

### subscriptions-catalog-changes.json

που καταγράφηκε από το
[εργαστήριο συνδρομών](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
μέσω των ροών εντός μνήμης του επίσημου SDK, οι οποίες μεταφέρουν τα ίδια μηνύματα με το [stdio.](../../03-GettingStarted/19-subscriptions/README.md)
, και
είναι τρεις συνδέσεις πελατών σε έναν διακομιστή και `A`, `writer`έναν πίνακα. Τα αναγνωριστικά αιτημάτων είναι αυτά του SDK και τίποτα δεν έχει αποκρυφτεί. `B` Τι δείχνει
η νέα ροή ακρόασης λαμβάνει νέο αναγνωριστικό και νέα

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**επιβεβαίωση, αλλά όχι την αλλαγή που έχασε. Ο πελάτης μαθαίνει για την αλλαγή:** μόνο διαβάζοντας ξανά τον πίνακα, ο οποίος μεταβλήθηκε από
αναθεώρηση 0 σε αναθεώρηση 1.
`Missed during disconnect` Αυτοί οι κανόνες προέρχονται από τη σελίδα
Συνδρομές

:
[Επιβεβαίωση](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
«Ο διακομιστής

- [ΠΡΕΠΕΙ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  να στείλει **ως το** πρώτο μήνυμα που φέρει το αναγνωριστικό συνδρομής στο `notifications/subscriptions/acknowledged` υπό
  Ομαλός τερματισμός `_meta` μια μεταφορά που κλείνει χωρίς το αποτέλεσμα ολοκλήρωσης «υποδηλώνει απροσδόκητη
  `io.modelcontextprotocol/subscriptionId`".
- [αποσύνδεση, την οποία ο πελάτης](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  ΜΠΟΡΕΙ
  να θεωρήσει αφορμή για **επανασύνδεση». Στο stdio, «ο πελάτης** ΠΡΕΠΕΙ
  να επαναστείλει **για να** αποκαταστήσει τις συνδρομές του — ο διακομιστής δεν διατηρεί κατάσταση συνδρομών `subscriptions/listen` μεταξύ επανασυνδέσεων.»
  Τίποτα στη νέα ροή δεν επαναπαραδίδει την αλλαγή που χάθηκε, επομένως η εκ νέου ανάγνωση μετά
  τη νέα επιβεβαίωση είναι ο τρόπος με τον οποίο ο πελάτης ενημερώνεται. Το εργαστήριο εγγράφεται στις ενημερώσεις ενός

πόρου. Τα
, και τα φίλτρα
χρησιμοποιούν την ίδια ροή ακρόασης, επιβεβαίωση και `toolsListChanged`, `promptsListChanged`ανάκτηση, αλλά αυτό το ίχνος δεν τις δοκιμάζει.
`resourcesListChanged` Ίχνος αποτυχίας: Πες μου πώς εξελίσσεται αυτό το αίτημα
Πηγή:

### progress-request-status.json

που καταγράφηκε από το [εργαλείο](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
και το `import_tasks` του εργαστηρίου συνδρομών μέσω `add_task` των ίδιων ροών εντός μνήμης. Η σύνδεση
έχει ήδη ανοιχτή τη ροή ακρόασης `C` . Το ρελέ απορρίπτει δύο απαντήσεις: το
`listen-1` αποτέλεσμα μετά `import_tasks` και τις δύο ειδοποιήσεις προόδου, καθώς και την απάντηση σε ένα αίτημα με κλειδί
. Το χρονικό όριο του SDK, διάρκειας ενός `add_task`δευτερολέπτου, αναφέρει στη συνέχεια
Τι δείχνει `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**η πρόοδος έφτασε στο 2 από 2, αλλά η απάντηση δεν έφτασε ποτέ, επομένως:** }}
Η πρόοδος έλεγε στον client ότι η εργασία εκτελούνταν, όχι πώς ολοκληρώθηκε. Ο client
μαθαίνει το αποτέλεσμα της εισαγωγής διαβάζοντας και επαναλαμβάνει την εγγραφή ως νέο αίτημα
(με ID 4, όχι 3) με το ίδιο κλειδί λειτουργίας, το οποίο ο server δεν εφαρμόζει
δύο φορές.

Αυτοί οι κανόνες προέρχονται από την προδιαγραφή:

- [Αρχείο αλλαγών, σημαντική αλλαγή 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «Οι ειδοποιήσεις που αφορούν συγκεκριμένο αίτημα, όπως οι `notifications/progress` και οι
  `notifications/message` συνεχίζουν να μεταδίδονται στη ροή απόκρισης του
  αιτήματος με το οποίο σχετίζονται, όχι στη `subscriptions/listen` ροή».
- [Αρχείο αλλαγών, σημαντική αλλαγή 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «Μια διακοπή της ροής απόκρισης ακυρώνει το αίτημα που βρίσκεται σε εξέλιξη· οι clients **ΠΡΕΠΕΙ**
  να το υποβάλουν ξανά ως νέο αίτημα με νέο ID αιτήματος».
- [Πρόοδος](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  «Οι ειδοποιήσεις προόδου **ΠΡΕΠΕΙ** να σταματούν μετά την ολοκλήρωση».
- [Ακύρωση](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  στο stdio, «Ο client **ΠΡΕΠΕΙ** να στείλει μια `notifications/cancelled`
  ειδοποίηση που αναφέρεται στο ID του αιτήματος». Στο Streamable HTTP, «Το κλείσιμο της
  ροής απόκρισης SSE αποτελεί το σήμα ακύρωσης».

Σε αυτές τις ροές εντός μνήμης, όπως και στο stdio, η ενημέρωση ακρόασης και οι ενημερώσεις προόδου
χρησιμοποιούν το ίδιο κανάλι· `subscriptionId` και `progressToken` τις διατηρούν χωριστές. Στο
Streamable HTTP, η πρόοδος θα μεταδιδόταν στη δική της ροή SSE του `tools/call` POST
της απόκρισης. `-32001` είναι ο κώδικας χρονικού ορίου του Python SDK, όχι σφάλμα της προδιαγραφής:
το αρχείο αλλαγών αφήνει `-32000` να `-32019` καθορίζεται από την υλοποίηση. Το όρισμα
`operation_key` είναι πρακτική μηχανικής του εργαστηρίου, όχι χαρακτηριστικό του πρωτοκόλλου· δείτε τα
συμπληρωματικά στοιχεία αξιοπιστίας [αξιοπιστίας](../../08-BestPractices/reliability-sidecars/README.md).

## Συνδέστε το Kafka ή το Pulsar πίσω από ένα εργαλείο

Διατηρήστε τον τυπικό MCP server ως δημόσια διεπαφή και χρησιμοποιήστε έναν broker
consumer εσωτερικά. Για το Kafka, ορίστε εξουσιοδότηση για τα topic/και τα partition,
την ιδιοκτησία των consumer group, τις δεσμεύσεις offset και τον χειρισμό διπλοτύπων. Για το Pulsar,
ορίστε τον τύπο subscription, τις επιβεβαιώσεις, τις αρνητικές επιβεβαιώσεις και την πολιτική
επαναπαράδοσης. Μην επιτρέπετε σε topic ή subscription που παρέχει το μοντέλο να παρακάμπτει
μια λίστα επιτρεπόμενων τιμών.

Περιορίστε τις εσωτερικές ουρές και χρησιμοποιήστε έλεγχο ροής αντί για απεριόριστη χρήση μνήμης.
Μεταφέρετε τις προθεσμίες και τις ακυρώσεις και κλείνετε τους consumers κατά τον καθαρισμό του κύκλου ζωής.
Διαχωρίστε την επιβεβαίωση παραλαβής από την επιτυχή επεξεργασία.
Καταγράψτε ένα ασφαλές checkpoint μόνο αφού ικανοποιηθεί η αμετάβλητη συνθήκη της εφαρμογής σας.
Ούτε το MCP ούτε ένας broker εγγυώνται αυτόματα εκτέλεση παρενέργειας ακριβώς μία φορά.

Για το IoT, χρησιμοποιήστε τον χρόνο συμβάντος και ανεχθείτε καθυστερημένες μετρήσεις. Για αποφάσεις οικονομικού ή λειτουργικού χαρακτήρα,
μην ταυτίζετε τη χαμηλή καθυστέρηση με την ορθότητα· ορίστε πολιτικές για παρωχημένα δεδομένα και
συμβάντα εκτός σειράς. Για την ανάλυση, διαχωρίστε τους φόρτους επανάληψης/και αναπλήρωσης δεδομένων από
τα διαδραστικά αιτήματα και προστατεύστε τις κοινόχρηστες ποσοστώσεις.

## Έλεγχος ορίων και τεκμηρίωση

Αντικαταστήστε τον παραγωγό συνθετικών παρατηρήσεων με έναν broker που ελέγχετε, διατηρώντας
τη διεπαφή εργαλείου με όρια. Δοκιμάστε διπλότυπα και συμβάντα εκτός σειράς, αστοχία consumer,
έναν cursor που έχει λήξει, ακύρωση και μια γεμάτη εσωτερική ουρά. Μετρήστε
τόσο την ηλικία του συμβάντος από άκρο σε άκρο όσο και την καθυστέρηση του αιτήματος.

Το τοπικό παράδειγμα ελέγχει το όριο του MCP· δεν αποδεικνύει ζωντανή
συνδεσιμότητα με Kafka/ή Pulsar, ανθεκτική επανάληψη, ανάπτυξη στο cloud, ρυθμαπόδοση ή μια
πλήρη πλατφόρμα επεξεργασίας συμβάντων. Δοκιμάστε τα με κατάλληλα διαμορφωμένους brokers.

Τα ίχνη αστοχίας χρησιμοποιούν μεταφορές εντός μνήμης και ένα εικονικό ρολόι. Δεν δείχνουν
πραγματική απώλεια δικτύου, διακοπή ροής απόκρισης Streamable HTTP στη μέση
της προόδου ή το C# Tasks lab.

## Έλεγχος και ανακεφαλαίωση

Είναι η ροή προόδου από μία κλήση εργαλείου μια μόνιμη συνδρομή σε broker;
Όχι. Ανήκει σε εκείνο το αίτημα· η μόνιμη επανάληψη και τα checkpoints είναι ξεχωριστά
ζητήματα της εφαρμογής και του broker. Το τοπικό παράδειγμα επεξεργάζεται μια περιορισμένη
συνθετική δέσμη, όχι ζωντανά συμβάντα.

Ένας server επιβεβαίωσε το `tasks/cancel`σας. Έχει σταματήσει η εργασία; Όχι
απαραίτητα. Η ακύρωση είναι συνεργατική, οπότε συνεχίστε να ελέγχετε αν έχει σημασία το αποτέλεσμα.
Και αν διακοπεί η ροή ακρόασης, ξεκινήστε ξανά την ακρόαση και διαβάστε ξανά: η νέα
ροή δεν θα αναπαράγει όσα χάσατε.

## Τι ακολουθεί

**Προηγούμενο:** [αναζήτηση στον ιστό](../web-search-mcp/README.md) ·
**Επόμενο:** [αναζήτηση στον ιστό σε πραγματικό χρόνο](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->