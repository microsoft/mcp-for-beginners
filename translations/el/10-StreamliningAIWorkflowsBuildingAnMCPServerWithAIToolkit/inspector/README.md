# Επιθεώρηση των διακομιστών του εργαστηρίου

Αυτό το μάθημα αφορά την [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Το MCP Inspector είναι ένας προαιρετικός πελάτης για την καταγραφή και την κλήση των
δυνατοτήτων ενός διακομιστή. Χρησιμοποιήστε το με τα [Labs 2–4](../README.md#learning-path) αφού
εγκαταστήσετε το περιβάλλον Python της ενότητας. Χρειάζεστε το Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git και πρόσβαση στο αποθετήριο πηγαίου κώδικα και στο npm.
Διατηρήστε το Inspector χωριστά από τις εξαρτήσεις χρόνου εκτέλεσης των διακομιστών Python.
Αυτή η διαδικασία χρησιμοποιεί την επίσημη πηγή στην αμετάβλητη αναθεώρηση
`20660ba5501e9a2637f46301782fdb4c595cad7e`, με ετικέτα `2.18.0`.

Αυτή η κατασκευή από τον πηγαίο κώδικα αποφεύγει την εξάρτηση από τη διαθεσιμότητα στο μητρώο του αντίστοιχου
πακέτου Inspector. Αν αποτύχει ο έλεγχος εξαρτήσεων ή η εγκατάσταση, επιλύστε αυτό το
πρόβλημα πριν συνεχίσετε, αντί να χρησιμοποιήσετε παλαιότερο Inspector.

## Κατασκευή του επίσημου CLI

Εκτελέστε τις εντολές από τον κατάλογο Module 10 στο PowerShell. Αν το checkout σας στα Windows
πλησιάζει το όριο μέγιστου μήκους διαδρομής, χρησιμοποιήστε μια σύντομη διαδρομή checkout:

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

Αναμένεται `2.18.0`. Η αναθεώρηση του πηγαίου κώδικα παραμένει σταθερή. Οι ρητές τοπικές
παρακάμψεις εξαρτήσεων διατηρούν την αμετάβλητη επίσημη πηγή στην οποία έχει καθηλωθεί το cross-spawn
7.1.1 του εργαστηρίου και την καθηλωμένη έκδοση του shell-quote, και ενημερώνουν το minimatch. Η περιορισμένου πεδίου
ενημέρωση του lock καταγράφει την ακεραιότητα των τεχνουργημάτων τους πριν από το `npm ci`· διατηρήστε το
τοπικό lockfile που προκύπτει. Οι εγκαταστάσεις καταστέλλουν τα scripts κύκλου ζωής· η κατασκευή είναι
ένα ρητό, ελεγμένο βήμα. Μην εκτελείτε το `npm audit fix` και μην χαλαρώνετε τους ελέγχους ακεραιότητας
για να ολοκληρωθεί η εγκατάσταση. Ένας αποτυχημένος ή μη διαθέσιμος έλεγχος απαιτεί εξέταση και δεν επιτρέπει να ισχυριστείτε
ότι το αποτέλεσμα είναι καθαρό. Χρησιμοποιήστε ένα εγκεκριμένο μητρώο npm αν το επίσημο μητρώο δεν είναι
προσβάσιμο.

## Δοκιμή και των τριών εργαστηρίων μέσω stdio

Ορίστε το `$python` στο [περιβάλλον επικύρωσης της ενότητας](../README.md#install-and-test-the-complete-module).
Εκτελέστε τις εντολές από το Module 10, όχι από αυτόν τον `inspector` κατάλογο τεκμηρίωσης:

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

Η σύγχρονη εποχή χρησιμοποιεί το `server/discover`, όχι το `initialize`. Αναμένεται το αποτέλεσμα του browser
να περιλαμβάνει το `MCP browser lesson`, και το αποτέλεσμα του καιρού να αναφέρει
συνθετικά δεδομένα καιρού για το Seattle. Το Inspector κανονικοποιεί τα αποτελέσματα CLI και μπορεί να παραλείψει από το περίβλημα του μηνύματος το
`resultType: "complete"`· τα τεστ real-SDK επαληθεύουν αυτό το ακατέργαστο πεδίο. Το
Git/παράδειγμα επεξεργαστή
εμφανίζει σκόπιμα τα εργαλεία χωρίς να επιτρέπει παρενέργειες. Τα
[απομονωμένα τεστ](../lab4/code/github_mcp_server/README.md#debug-and-test)
δοκιμάζουν την πραγματική κλωνοποίηση ενός προσωρινού fixture και καταγράφουν την εκκίνηση του επεξεργαστή.

## Δοκιμή του Streamable HTTP

Εκκινήστε έναν διακομιστή κάθε φορά χρησιμοποιώντας την τεκμηριωμένη `http` εντολή του. Σε ένα άλλο
τερματικό, επιστρέψτε στο Module 10 και ορίστε ξανά τα `$inspector` και `$modern` , έπειτα
εκτελέστε:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Επαναλάβετε για τους διακομιστές browser, weather και Git/επεξεργαστή. Σταματήστε κάθε listener
πριν επαναχρησιμοποιήσετε τη θύρα του. Εξετάστε τις κεφαλίδες δρομολόγησης και τα μεταδεδομένα στα
[τεστ HTTP του real-SDK](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py)· μια απόκριση HTTP 200 από μόνη της
δεν τεκμηριώνει συμμόρφωση με το πρωτόκολλο.

## Προαιρετικό web UI και οπτική αποσφαλμάτωση

Η παραπάνω κατασκευή μόνο για CLI δεν περιλαμβάνει το web UI ή τον launcher. Για να τα κατασκευάσετε
από την ίδια επαληθευμένη πηγή, εγκαταστήστε τα υποέργα τους και εκτελέστε τα upstream
scripts κατασκευής:

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

Ανοίξτε το πλήρες τοπικό URL που εμφανίζει το Inspector, μαζί με τυχόν token. Κρατήστε το
token και τον proxy ιδιωτικά, συνδεθείτε στο
endpoint loopback, εμφανίστε τις δυνατότητες και καλέστε το εργαλείο fixture. Μην απενεργοποιείτε τον
έλεγχο ταυτότητας του Inspector και μην εκθέτετε δημόσια τον proxy.

Οι παρακάμψεις του web είναι ανεξάρτητες από τις παρακάμψεις της ρίζας, επειδή το npm αντιμετωπίζει
αυτόν τον κατάλογο ως ξεχωριστό έργο. Αν το προαιρετικό UI δεν είναι διαθέσιμο,
χρησιμοποιήστε τις παραπάνω εντολές CLI. Σταματήστε τον launcher και τον διακομιστή όταν τελειώσετε.

## Αντιμετώπιση προβλημάτων

- Αν η αναθεώρηση του πηγαίου κώδικα διαφέρει, σταματήστε και ελέγξτε την ετικέτα και την πηγή δικτύου.
- Αν αποτύχει μια εγκατάσταση ή ένας έλεγχος, εξετάστε το αναφερόμενο σφάλμα εξάρτησης ή μητρώου
  · μην παρακάμπτετε τους ελέγχους.
- Αν ο πελάτης δεν μπορεί να συνδεθεί μέσω HTTP, βεβαιωθείτε ότι ο διακομιστής εκτελείται στο
  URL που εμφανίζεται και ότι καμία άλλη διεργασία δεν χρησιμοποιεί τη θύρα.

Επιστρέψτε στο [Lab 2](../lab2/README.md), [Lab 3](../lab3/README.md), ή στο
[Lab 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->