# Σύντομη αναφορά κενού παραγωγής: έκθεση υλοποίησης

Αυτό το μάθημα στοχεύει στην [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ημερομηνία αναφοράς:** 2026-12-05.
**Σύντομη αναφορά:** «MCP για αρχάριους: πού υστερεί το τρέχον μάθημα σε σχέση με την παραγωγή»,
ελέγχθηκε `063e064` με βάση τη σταθερή αναθεώρηση 2026-07-28.
**Βάση κλάδου:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Εύρος:** Αγγλικές πηγές στις ενότητες 00–12, έγγραφα ρίζας και CI. Δεν τροποποιήθηκε κανένα αρχείο στο
`translations/` ούτε στο `translated_images/` .

> [!NOTE]
> Αυτή η αναφορά αντικαθιστά τις δηλώσεις για τα εκκρεμή κενά στο
> [απογραφή μετάβασης της 2026-07-28](mcp-2026-07-28-migration.md) όπου τα δύο
> διαφωνούν. Η απογραφή διατηρείται αμετάβλητη ως ιστορικό ελέγχου με ημερομηνία.

## Πώς να διαβάσετε τα αποτελέσματα

**Η πύλη διακομιστή/πελάτη έχει πλέον υλοποιηθεί.** Συμφωνία με το σχέδιο
στις 5 Δεκεμβρίου διαπιστώθηκε ότι η αρχική πύλη έλεγχε μόνο διακομιστές. Η συνέχεια
προσθέτει και τα 32 απαιτούμενα σενάρια πελατών upstream και έναν αρνητικό πελάτη, με
διατηρημένα τεκμήρια. Οι 36 γραμμές του πίνακα είναι OK βάσει των/κριτηρίων
του fixture εκμάθησης παρακάτω και δεν αποτελούν πιστοποίηση ετοιμότητας για παραγωγή. Πέντε κανονικές
αστοχίες διακομιστών διορθώθηκαν· **29 παραμένουν ρητά καταγεγραμμένες ως
μη υλοποιημένες στο εύρος του μαθήματος**.

- **Δοκιμασμένο** σημαίνει ότι μια καταχωρισμένη δοκιμή ασκεί τη συμπεριφορά και πέρασε στο
  παρακάτω περιβάλλον.
- **Διδαγμένο** σημαίνει ότι ένα μάθημα εξηγεί τον κανόνα, αλλά κανένα δείγμα του μαθήματος δεν παρέχει
  εκτελέσιμη επιφάνεια για αυτόν. Αναφέρεται ο λόγος.
- **ΜΗ ΕΠΑΛΗΘΕΥΜΕΝΟ** σημαίνει έλεγχο που δεν εκτελέστηκε, μαζί με τον λόγο.
- Η κατάσταση OK στον πίνακα κενών σημαίνει ότι πραγματοποιήθηκε η προτεινόμενη ενέργεια της αναφοράς
  και πέρασε το fixture ή η δοκιμή της. Δεν πιστοποιεί κάθε
  υλοποίηση του μαθήματος.

## Περιβάλλον

| Εργαλείο | Έκδοση που χρησιμοποιήθηκε | Στόχος αποθετηρίου |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (μη διαθέσιμη στον υπολογιστή build· ΜΗ ΕΠΑΛΗΘΕΥΜΕΝΟ στο ακριβές patch) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Συμμόρφωση upstream | `@modelcontextprotocol/conformance@0.2.0-alpha.12` στο `c37eec8` | Δείτε το [καρφίτσωμα συμμόρφωσης](#open-decisions-and-defaults) |

Όλες οι τοπικές εκτελέσεις έγιναν σε Windows 11. Οι επαναφορές πακέτων χρησιμοποίησαν εσωτερικό mirror, επομένως
η επαναφορά από δημόσιο npm ή PyPI είναι ΜΗ ΕΠΑΛΗΘΕΥΜΕΝΗ.

Το παραπάνω τοπικό περιβάλλον διαφέρει από τις
[παρατηρημένες εκτελέσεις του GitHub Actions](#observed-github-actions). Οι
[απομακρυσμένες παρατηρήσεις με ημερομηνία](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
χρησιμοποίησαν τον ίδιο πελάτη Python, χωρίς διαπιστευτήρια ή κλήσεις εργαλείων.

## Αναπαραγωγή ενότητας 10

| Εντολή | Αποτέλεσμα |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 δοκιμές OK, συμπεριλαμβανομένων των/αποδοχής Origin από localhost 127.0.0.1 και απόρριψης εξωτερικού Origin |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 δοκιμές OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 επιτυχείς |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 επιτυχείς |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 επιτυχείς |

Και οι πέντε εντολές επανεκτελέστηκαν στις 5 Δεκεμβρίου μετά τις αλλαγές στις απομακρυσμένες παρατηρήσεις.
Μετά την αλλαγή Origin για loopback, επανεκτελέστηκαν οι δοκιμές πρωτοκόλλου 3.17 και οι δύο εκτελέσεις
διακομιστών upstream: ο διακομιστής του μαθήματος έχει 29 γνωστούς, 0 απρόσμενους και 0 παρωχημένους
ελέγχους βάσης, ενώ το fixture αναφοράς περνά και τα 37 απαιτούμενα σενάρια
χωρίς βάση. Η εκτεταμένη σουίτα μετάβασης πέρασε ξεχωριστά **25 δοκιμές,
21 υποδοκιμές**; · οι πέντε δοκιμές παρατήρησης χρησιμοποιούν μόνο loopback ή παγωμένα πλαίσια.

Η δοκιμή ετοιμότητας HTTP 3.18 δεν λήγει πλέον λόγω υπέρβασης χρόνου στην πρώτη ψυχρή εκτέλεση. Η διόρθωση
βρίσκεται στο [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
καμία βεβαίωση δεν αποδυναμώθηκε.

### Δείγματα CI και σουίτες γλωσσών

Ο εκτελεστής δειγμάτων είναι [`samples_ci.py`](../../../.github/scripts/samples_ci.py), με οδηγό
από [`samples.json`](../../../.github/samples.json). Οι δικές του δοκιμές μονάδας περνούν (55 OK,
συμπεριλαμβανομένης της επιλογής της σουίτας μετάβασης εκτός σύνδεσης όταν αλλάζει μια απομακρυσμένη καταγραφή).
Αυτά είναι αποτελέσματα ανά σουίτα, όχι ποσοστό επιτυχίας για ολόκληρο το μάθημα.

| Οικοσύστημα | Αποτέλεσμα | Δεν εκτελέστηκε και γιατί |
| --- | --- | --- |
| npm (TypeScript) | Επιτυχία | Κανένα |
| pip (Python) | Επιτυχία | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` ΜΗ ΕΠΑΛΗΘΕΥΜΕΝΟ (απαιτεί τον host του AI Toolkit). Η εντολή σουίτας της ενότητας 05 περνά (33 επιτυχίες), αλλά η εγκατάσταση CI είναι ΜΗ ΕΠΑΛΗΘΕΥΜΕΝΗ επειδή το mirror καθυστερεί σε σχέση με `openai==3.61.0`, ένα pin Dependabot upstream |
| NuGet (.NET) | Επιτυχία | Κανένα |
| Maven (Java) | Επιτυχία | Κανένα |
| Cargo (Rust) | Επιτυχία | `03-llm-client` και ο `06-http-streaming` διακομιστής HTTP χρειάζεται μεταγλωττιστή C για το `ring`/`aws-lc-sys`· ΜΗ ΕΠΑΛΗΘΕΥΜΕΝΟ σε αυτόν τον υπολογιστή |
| Συμμόρφωση upstream | Τοπικές εκτελέσεις συνέχειας: περνούν 32 απαιτούμενα σενάρια πελάτη (402 έλεγχοι)· περνούν 37 απαιτούμενα σενάρια διακομιστή fixture· και οι δύο αρνητικοί έλεγχοι αποτυγχάνουν ακριβώς όπως αναμένεται· ο κανονικός διακομιστής έχει 29 γνωστές, 0 απρόσμενες και 0 παρωχημένες αστοχίες | Παλαιότερες εκτελέσεις GitHub Actions στο `def2bac38` κάλυψαν μόνο διακομιστές και 34 κανονικές αστοχίες· δεν πιστοποιούν τη συνέχεια |

Μια απλή `pytest` στο `05-AdvancedTopics` χρησιμοποιούνταν για την αναδρομική συλλογή των φακέλων εργαστηρίων
, όπου τα ονόματα `client.py` και `server.py` συγκρούονται.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) τώρα περιορίζεται σε αυτά
της σουίτας ενοτήτων, σύμφωνα με την εντολή CI. Τα εργαστήρια διατηρούν τις δικές τους
`unittest` εντολές.

### Παρατηρημένες εκτελέσεις GitHub Actions

Η [εκτέλεση συμμόρφωσης](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
ολοκληρώθηκε επιτυχώς στις **2026-12-05 στις 01:58:02 UTC** για το
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Τα αρχεία καταγραφής δείχνουν:

- Κανονικός διακομιστής: 34 γνωστές αστοχίες στη βάση, 0 απρόσμενες, 0 παρωχημένες.
- Διακομιστής fixture: κανένας αποτυχημένος απαιτούμενος έλεγχος.
- Αρνητικό fixture: έξοδος 1 ακριβώς στους τρεις αναμενόμενους ελέγχους έκδοσης.

Η [εκτέλεση CI δειγμάτων](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
για την ίδια αναθεώρηση ολοκληρώθηκε επιτυχώς στις **2026-12-05 στις 02:08:12 UTC**:
και οι **58 εργασίες** ολοκληρώθηκαν επιτυχώς (επιλογή και 57 εργασίες δειγμάτων). Περιλαμβάνονται οι
δοκιμές ελέγχου ταυτότητας TypeScript, οι οδηγοί wire, τα συμβόλαια Python/.NET και οι σουίτες/Rust.
Η ροή εργασιών εκτελέστηκε στο `ubuntu-24.04`· οι πέντε εργασίες γλωσσών του μαθήματος 3.20, συμπεριλαμβανομένων
των νέων δοκιμών απομακρυσμένης παρατήρησης εκτός σύνδεσης, πέρασαν. Αυτά είναι αποτελέσματα
εργασιών ροής εργασιών, όχι ποσοστό επιτυχίας δοκιμών για ολόκληρο το μάθημα.

Αυτές οι εκτελέσεις αντικαθιστούν τα παλαιότερα τεκμήρια στο `da9ffd081`, συμπεριλαμβανομένης της
προηγούμενης επιφύλαξης της αναφοράς περί εκκρεμούς επαλήθευσης Linux. Πιστοποιούν μόνο την αναφερόμενη αναθεώρηση·
ούτε μια εργασία σε αναμονή ούτε η επιτυχία παλαιότερης αναθεώρησης πιστοποιεί νεότερη υποβολή.

### Συνέχεια συμμόρφωσης, 5 Δεκεμβρίου

Η νέα [πύλη πελάτη](../.github/conformance/README.md#sdk-client-and-negative-client)
δεν έχει βάση αστοχιών. Περνούν και τα 32 απαιτούμενα σενάρια, συμπεριλαμβανομένων των
περιπτώσεων αρνητικού issuer, της αναβάθμισης scope, των μεταδεδομένων, της αντιστοίχισης κεφαλίδων και του MRTR.
Επτά επιπλέον πληροφοριακά σενάρια δηλώνονται ρητά ως μη υποστηριζόμενα από αυτόν τον
οδηγό, ενώ οι αποτυχίες upstream διατηρούνται χωριστά.

Ο πελάτης ελλιπών μεταδεδομένων αποτυγχάνει μόνο στο
`request-metadata:sep-2575-client-populates-meta`. Επτά δοκιμές του runner καλύπτουν
ελλείποντα αποτελέσματα, απρόσμενες επιτυχίες και λανθασμένες αποτυχίες. Δύο δοκιμές με πραγματική πύλη
καλύπτουν τη διορθωμένη ροή συνδρομής και τα μεταδεδομένα ταυτότητας. Και οι πέντε
εντολές §10 διατηρούν τους καταγεγραμμένους αριθμούς επιτυχιών τους μετά τις αλλαγές.

Η κανονική βάση μειώθηκε από 34 σε 29 μετά τη διόρθωση των αποθηκευμένων απαντήσεων listen,
την προσθήκη μεταδεδομένων έκδοσης ρεπλίκας και την αποδοχή Origin αποκλειστικά μέσω loopback
στις θύρες HTTP των γλωσσών 3.17.
Κάθε εναπομένουσα εγγραφή επισημαίνεται ως `not implemented in lesson scope`· το
δείγμα καλαθιού δύο εργαλείων δεν εκθέτει αυτές τις δυνατότητες του fixture upstream.
Ξεχωριστά, το πλήρες fixture αναφοράς περνά και τα 37 απαιτούμενα σενάρια διακομιστή
χωρίς βάση. Το αποτέλεσμα αυτού του fixture δεν πιστοποιεί το δείγμα του μαθήματος.

Το καρφιτσωμένο `json-schema-ref-no-deref` mock πελάτη απαιτεί ρητά
επιλεγμένο παλαιότερο κύκλο ζωής. Η επιτυχία του αποδεικνύει ασφαλή `$ref` διαχείριση, όχι υποστήριξη wire του Ιουλίου
. Ο οδηγός καταγράφει αυτήν την εξαίρεση μαζί με τα υπόλοιπα τεκμήρια wire.

## Ενημερωμένος πίνακας κενών

Κάθε γραμμή διατηρεί τη διατύπωση της αναφοράς για την περιοχή. Οι αριθμοί γραμμών στην αναφορά αναφέρονται
στην ελεγμένη υποβολή.

| Περιοχή προδιαγραφής | Πριν | Τώρα | Τεκμήρια | Υπόλοιπο ή εμπόδιο |
| --- | --- | --- | --- | --- |
| Σύγχρονο περίβλημα αιτήματος και σφάλματα έκδοσης | OK | OK | Σχολιασμένο περίβλημα στο [πρώτο διακομιστή](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) έλεγχοι `-32022` με `supported`/`requested` | Κανένα |
| Πρέπει πρώτα να ανακαλύψει ο πελάτης; | ΛΑΝΘΑΣΜΕΝΟ | OK | [Ο Inspector](../03-GettingStarted/13-mcp-inspector/README.md) λέει πλέον «αυτός ο πελάτης κάνει πρώτα ανακάλυψη» και δείχνει δύο έγκυρα πρώτα αιτήματα· [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) στέλνει `tools/list` ως πρώτο σύγχρονο αίτημα σε πέντε γλώσσες | Κανένα |
| Πεδία ταυτότητας έναντι ελέγχου ταυτότητας | ΑΣΥΝΕΠΕΣ | OK | [Ασφάλεια](../02-Security/README.md) και οι [Βασικές έννοιες](../01-CoreConcepts/README.md) συμφωνούν: η ταυτότητα είναι SHOULD και σύμβαση των δειγμάτων. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Κανένα |
| Συμβατότητα stdio και εφεδρική λειτουργία | ΕΠΙΦΑΝΕΙΑΚΟ | OK | Παγωμένοι ομότιμοι στο [μάθημα 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 δοκιμές, συμπεριλαμβανομένων των μέτρων προστασίας απομακρυσμένης παρατήρησης) καθώς και θύρες TypeScript, C#, Rust και Java. Τα σφάλματα δικαιωμάτων διατηρούνται χωριστά από την εφεδρική λειτουργία | Οι απομακρυσμένες παρατηρήσεις δεν πιστοποιούν φιλοξενούμενη υποστήριξη του πρωτοκόλλου του Ιουλίου |
| Χωρίς συνεδρίες· handles που εκδίδει ο διακομιστής | OK | OK | Διατύπωση «εισιτήριο αξίωσης» στο [3.17](../03-GettingStarted/17-stateless-core/README.md)· το handle του καλούντος A απορρίπτεται για τον καλούντα B στο [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Κανένα |
| Απαιτούμενες κεφαλίδες HTTP και παρωχημένο GET | OK | OK | Αρνητικές περιπτώσεις κεφαλίδων που επαναχρησιμοποιούνται στο [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), συμπεριλαμβανομένου του `test_tools_list_without_mcp_name_passes` | Κανένα |
| Αντιστοίχιση προσαρμοσμένων παραμέτρων και πολιτική πύλης | ΕΠΙΦΑΝΕΙΑΚΟ | OK | [Εργαστήριο πύλης](../05-AdvancedTopics/mcp-gateway-policy/README.md): σχολιασμένο, μη απόρρητο `region`, έγκυρες/και μη έγκυρες σχολιασμοί, ασυμφωνία σώματος· Python (44 δοκιμές) και [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Η προαιρετική πολιτική APIM δεν εφαρμόζεται σε ενεργή πύλη (ΜΗ ΕΠΑΛΗΘΕΥΜΕΝΟ· δεν υπάρχουν επί πληρωμή πόροι) |
| Απορριφθείσα απόκριση SSE, επαναλήψεις | ΕΠΙΦΑΝΕΙΑΚΟ | OK | Δοκιμές απορριφθείσας απόκρισης πύλης (ένα νέο αναγνωριστικό αιτήματος δεν επαναλαμβάνει την εγγραφή); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [ίχνη πραγματικού χρόνου](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Τα ίχνη πραγματικού χρόνου χρησιμοποιούν μεταφορές εντός μνήμης |
| Συνδρομές έναντι ειδοποιήσεων αιτημάτων | ΕΠΙΦΑΝΕΙΑΚΟ | OK | [Μάθημα 3.19](../03-GettingStarted/19-subscriptions/README.md): επιβεβαίωση, φίλτρο, αναγνωριστικό συνδρομής, διακοπή και επανασύνδεση ακρόασης, `test_graceful_close_then_relisten_and_refetch`; [καταγραφέας wire](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | μόνο Python |
| Πεδία cache και σταθερή σειρά εργαλείων | OK | OK | Έλεγχοι 3.17· [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Κανένα |
| Ιδιωτική cache, σελιδοποίηση, οικονομικά της cache prompt | ΕΠΙΦΑΝΕΙΑΚΟ | OK | [Εργαστήριο caching](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: ψυχρές/θερμές/και ληγμένες μετρήσεις, διακριτοί δρομείς, αλλαγή καλούντος, μία `listChanged` ακύρωση· το MRTR δεν αποθηκεύεται ποτέ στην cache· η σταθερότητα του προθέματος prompt μετράται χωριστά); [Θύρα TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Η σταθερότητα του προθέματος prompt μετριέται σε bytes, όχι σε επιτυχίες cache παρόχου |
| Σφάλματα πόρων και δεσμευμένα σφάλματα | ΕΝΤΑΞΕΙ | ΕΝΤΑΞΕΙ | Γρήγορη αναφορά σφαλμάτων στο [οδηγό της 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) καλύπτει `-32021`, παλιό διακομιστή `-32002` και το δεσμευμένο εύρος | Κανένα |
| Καταργημένες μέθοδοι και παρωχημένο Logging | ΕΝΤΑΞΕΙ | ΕΝΤΑΞΕΙ | Σημείωση επιπέδου καταγραφής στην κάρτα αναφοράς· `ping` και `logging/setLevel` επιστρέφει `404` με `-32601` στο [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Κανένα |
| Διάδοση ιχνών στην επικοινωνία MCP | ΕΠΙΦΑΝΕΙΑΚΟ | ΕΝΤΑΞΕΙ | W3C `traceparent`/`tracestate`/`baggage` ισχυρισμοί στις δοκιμές της πύλης· συσχετισμένα ίχνη σε δύο διεργασίες στο [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Δεν εκτελείται backend εξαγωγής |
| MRTR και `resultType` | ΕΝΤΑΞΕΙ | ΕΝΤΑΞΕΙ | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) απορρίπτει άγνωστη τιμή και περιορίζει το «η απουσία σημαίνει πλήρες» σε προηγούμενους ομότιμους | Κανένα |
| Επαγωγή σε λειτουργία URL | ΕΠΙΦΑΝΕΙΑΚΟ | ΕΝΤΑΞΕΙ | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): ακριβής προορισμός, συγκατάθεση, χωρίς προφόρτωση, χωρίς μυστικά στα πλαίσια, επανάληψη για το αποτέλεσμα, χωρίς `elicitation/complete`· ισοτιμία Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Δεν εκκινείται πρόγραμμα περιήγησης· ο προορισμός είναι ένα loopback fixture |
| Ρίζες/Δειγματοληψία ως έννοιες συμβατότητας | ΕΝΤΑΞΕΙ | ΕΝΤΑΞΕΙ | [3.14](../03-GettingStarted/14-sampling/README.md) διατηρεί το URL και την ανακατεύθυνσή του· [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) ξεκινά με ρητά ορίσματα· [5.6](../05-AdvancedTopics/mcp-sampling/README.md) είναι «Άμεση κλήση μοντέλου» | Κανένα |
| Γενική διαπραγμάτευση επεκτάσεων | ΕΠΙΦΑΝΕΙΑΚΟ | ΕΝΤΑΞΕΙ | Ίδιο αίτημα με και χωρίς την επέκταση στο [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) και [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py)· η εναλλακτική λύση μη υποστήριξης του EMA | Κανένα |
| Πολιτική κυκλοφορίας επεκτάσεων | ΠΑΡΩΧΗΜΕΝΟ | ΕΝΤΑΞΕΙ | Experimental, Beta και Stable, καθώς και υποστήριξη πακέτου έναντι πρωτοκόλλου wire έναντι host, στο [οδηγό της 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Κανένα |
| Async Tasks | ΕΠΙΦΑΝΕΙΑΚΟ | ΕΝΤΑΞΕΙ | [εργαστήριο Tasks](../05-AdvancedTopics/mcp-tasks/README.md): προαιρετική ενεργοποίηση, άμεση εκτέλεση έναντι εργασίας, επανεκκίνηση, δημοσκόπηση με τυχαία διακύμανση, `tasks/update`, τελικό αποτέλεσμα, πρόθεση ακύρωσης, λανθασμένος καλών· Python (21 δοκιμές) και C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | προδιαγραφή Tasks καθηλωμένη στην `ext-tasks@cc9aaac`· δεν υπάρχει εργαστήριο Tasks για TypeScript ή Rust |
| Εφαρμογές MCP | ΕΝΤΑΞΕΙ | ΕΝΤΑΞΕΙ | Σύγκριση host χωρίς διεπαφή χρήστη στο [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Κανένα |
| Εταιρική διαχειριζόμενη ταυτοποίηση και επέκταση M2M | ΛΕΙΠΕΙ | ΕΝΤΑΞΕΙ | [Προαιρετική εταιρική ενότητα](../05-AdvancedTopics/mcp-enterprise-auth/README.md): επτά μεταγραφές HTTP, Python (33 δοκιμές) και TypeScript (13)· τρία διακριτά κοινά, απόρριψη λανθασμένου κοινού και εναλλακτική λύση μη υποστήριξης | Μόνο τοπικοί εκδότες: πραγματικά Entra και Okta, ισχυρισμοί SAML και το `server/discover` είναι ΜΗ ΕΠΑΛΗΘΕΥΜΕΝΟ |
| Δεξιότητες, κάρτες διακομιστή, συμβάντα | ΛΕΙΠΕΙ | ΕΝΤΑΞΕΙ | [Σελίδα σύγκρισης](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) με στάδιο και ημερομηνία· μία περιορισμένη προαιρετική ενότητα σε [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 δοκιμές)· έλεγχοι καρτών και δεξιοτήτων στο [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Οι δεξιότητες δοκιμάζονται μόνο στην πλευρά του host |
| OAuth, μεταδεδομένα πόρων, CIMD/DCR | ΕΝΤΑΞΕΙ | ΕΝΤΑΞΕΙ | Η σειρά εγγραφής αναφέρεται στην ενότητα [Ασφάλεια](../02-Security/README.md)· η δοκιμή εναλλακτικής λύσης DCR διατηρείται | Κανένα |
| Έλεγχοι σύγχυσης RFC 9207 | ΕΝΤΑΞΕΙ | ΕΝΤΑΞΕΙ | Το μάθημα παραπέμπει στην `flow.test.ts` περίπτωση και κατονομάζει τους τρεις εκδότες | Κανένα |
| Εμβέλειες και step-up | ΕΠΙΦΑΝΕΙΑΚΟ | ΕΝΤΑΞΕΙ | Ένωση εμβελειών, περιορισμένες επαναλήψεις, η άρνηση διατηρεί την υπάρχουσα πρόσβαση: δοκιμές step-up πύλης | Δεν υπάρχει ροή προγράμματος περιήγησης PKCE (ΜΗ ΕΠΑΛΗΘΕΥΜΕΝΟ) |
| Token ανανέωσης και ανακάλυψη εκδότη βάσει διαδρομής | ΕΠΙΦΑΝΕΙΑΚΟ | ΕΝΤΑΞΕΙ | Σειρά ανακάλυψης εκδότη με διαδρομή και απορριφθέν token ανανέωσης στις εταιρικές δοκιμές· κανένα από τα δύο δεν διευρύνει την πρόσβαση | Κανένα |
| Διέλευση token, deputy, SSRF, κλοπή handle | ΕΝΤΑΞΕΙ | ΕΝΤΑΞΕΙ | «Παραβίαση handle κατάστασης» για σύγχρονα endpoints στην ενότητα [Ασφάλεια](../02-Security/README.md) | Κανένα |
| Δηλητηρίαση εργαλείων, εισαγόμενη έξοδος εργαλείου, εφοδιαστική αλυσίδα | ΕΠΙΦΑΝΕΙΑΚΟ | ΕΝΤΑΞΕΙ | Πύλη εκτός σύνδεσης στο [ανακάλυψη έναντι εμπιστοσύνης](../06-CommunityContributions/discover-vs-trust/README.md): η τροποποιημένη περιγραφή απαιτεί νέα έγκριση, η έξοδος παραμένει δεδομένα· έλεγχοι σχεδιασμού εργαλείων | Κανένα |
| Μητρώο/ανακάλυψη/δημοσίευση | ΕΠΙΦΑΝΕΙΑΚΟ | ΕΝΤΑΞΕΙ | Τοπικά `server.json` επικυρωμένο βάσει καθηλωμένου σχήματος· η ταυτότητα πακέτου και ο χώρος ονομάτων συμφωνούν· δεν υπάρχει δημόσια υποβολή | Κανένα |
| Inspector, συμβόλαια και παλινδρόμηση | ΕΠΙΦΑΝΕΙΑΚΟ | ΕΝΤΑΞΕΙ | [`conformance.yml`](../../../.github/workflows/conformance.yml) περιλαμβάνει πλέον 32 απαιτούμενα σενάρια πελάτη SDK και 37 απαιτούμενα σενάρια διακομιστή fixture, διατηρημένες εγγραφές wire και αρνητικούς ελέγχους ακριβούς αποτυχίας και για τους δύο ρόλους· [αποτελέσματα παρακολούθησης](#conformance-follow-up-december-5) | Ο κανονικός διακομιστής διατηρεί 29 ελέγχους με την ετικέτα `not implemented in lesson scope`· το καθαρό αποτέλεσμα του fixture δεν τον πιστοποιεί. Ένα upstream mock πελάτη χαρακτηρίζεται ρητά παλαιού τύπου· επτά ενημερωτικά σενάρια δεν υποστηρίζονται από αυτόν τον driver. Το Inspector 2.17.0 παραμένει ΜΗ ΕΠΑΛΗΘΕΥΜΕΝΟ |
| Οριζόντια κλιμάκωση, serverless και κόστος/καθυστέρηση | ΕΠΙΦΑΝΕΙΑΚΟ | ΕΝΤΑΞΕΙ | [Εργαστήριο δύο ρεπλικών](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): ξεχωριστές διεργασίες, κοινόχρηστη αποθήκευση, ανακυκλωμένο ρεπλίκα, καθυστέρηση και συσχετισμένα ίχνη (7 δοκιμές) | Η ανάπτυξη ACA είναι προαιρετική ενότητα και δεν εκτελείται (ΜΗ ΕΠΑΛΗΘΕΥΜΕΝΟ· επί πληρωμή) |
| Σχεδιασμός εργαλείων και δομημένα αποτελέσματα | ΕΠΙΦΑΝΕΙΑΚΟ | ΕΝΤΑΞΕΙ | [Σχεδιασμός εργαλείων](../08-BestPractices/tool-design/README.md) (37 δοκιμές): έξοδοι πίνακα και βαθμωτών τιμών, αποτυχία σχήματος, περιορισμένη σύνθεση, μόνο τοπικά `$ref` | Η επιλογή εργαλείου μοντέλου χρησιμοποιεί ντετερμινιστικό stub, όχι ζωντανό μοντέλο |
| Κενός δρομέας σελιδοποίησης | ΕΝΤΑΞΕΙ | ΕΝΤΑΞΕΙ | Οι κενοί και οι παραλειπόμενοι δρομείς δοκιμάζονται ξεχωριστά στο [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Κανένα |
| Μετεγκατάσταση μεταξύ γλωσσών | ΑΣΥΝΕΠΕΣ | ΕΝΤΑΞΕΙ | Ένα [κοινόχρηστο απομαγνητοφωνημένο ίχνος wire](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [κάρτες](../../../03-GettingStarted/20-migrate-legacy-peer/cards) ανά γλώσσα· [πίνακας δυνατοτήτων](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) με [στιγμιότυπα Learn με ημερομηνία](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) και αναμενόμενη μη υποστηριζόμενη σύγχρονη διερεύνηση | Τα Go και Ruby είναι μόνο σημειώσεις αναφοράς· οι φιλοξενούμενες αναθεωρήσεις Foundry παραμένουν ΜΗ ΕΠΑΛΗΘΕΥΜΕΝΕΣ |
| Οδηγίες συνεισφοράς και επικαιρότητα τεκμηρίων | ΠΑΡΩΧΗΜΕΝΟ | ΕΝΤΑΞΕΙ | [Το AGENTS.md](../AGENTS.md) χρησιμοποιεί τα 00–12, τη γραμμή C# 2.4.1 και έναν ρητό κανόνα υπερίσχυσης | Κανένα |

## Κάλυψη του κανονιστικού καταλόγου ελέγχου

| Στοιχείο καταλόγου ελέγχου | Μάθημα | Δοκιμή | Αποτέλεσμα |
| --- | --- | --- | --- |
| M1 Δεν υπάρχουν συνεδρίες· τα handles δεν αποτελούν εξουσιοδότηση | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Ασφάλεια](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (Ο καλών B δεν έχει πρόσβαση στο handle του καλούντος A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Ελέγχθηκε |
| M2 Χωρίς initialize· ανά αίτημα `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [πρώτος διακομιστής](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Ελέγχθηκε |
| M3 `server/discover`· κανόνες διερεύνησης stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) και θύρες | Ελέγχθηκε |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Ελέγχθηκε (Python) |
| M5 Χωρίς `ping`/`logging/setLevel`· ανά αίτημα `logLevel` | [οδηγός της 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Ελέγχθηκε |
| M6 Προαιρετική ενεργοποίηση Tasks· λήψη/ενημέρωση/ακύρωση | [εργαστήριο Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Ελέγχθηκε |
| M7 MRTR `input_required`, νέο ID, αδιαφανής δεσμευμένη κατάσταση | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Ελέγχθηκε |
| M8 `resultType`· άγνωστο απορρίπτεται· απουσία μόνο για παλαιότερους ομότιμους | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Ελέγχθηκε |
| M9 Χωρίς επανάληψη SSE· νέο ID· ασφάλεια επανάληψης σε επίπεδο εφαρμογής | [Εργαστήριο πύλης](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecars](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Ελέγχθηκε |
| m1 Διαπραγμάτευση επεκτάσεων | [εργαστήριο Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [Προαιρετική ενότητα Beta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Ελέγχθηκε |
| m2 Κλειδιά ιχνών W3C στο `_meta` | [Εργαστήριο πύλης](../05-AdvancedTopics/mcp-gateway-policy/README.md), [δύο ρεπλίκα](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Ελέγχθηκε |
| m3 Ντετερμινιστική `tools/list` σειρά | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Ελέγχθηκε |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`· όχι διαπιστευτήρια | [Εργαστήριο πύλης](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Ελέγχθηκε |
| m5 `ttlMs`/`cacheScope`· ιδιωτικές κρυφές μνήμες· το TTL δεν είναι δημοσκόπηση | [Εργαστήριο προσωρινής αποθήκευσης](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Ελέγχθηκε |
| m6 Λείπει πόρος `-32602`· αποδοχή παλαιού `-32002` | [οδηγός της 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` δοκιμασμένη· η αποδοχή του `-32002` διδάσκεται (δεν υπάρχει fixture παλιού διακομιστή πόρων) |
| m7 RFC 9207 `iss` | [Ασφάλεια](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`· εταιρικές δοκιμές | Ελέγχθηκε |
| m8 DCR `application_type` | [Ασφάλεια](../02-Security/README.md), [εταιρικό απομαγνητοφωνημένο ίχνος 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` δοκιμή DCR· [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Ελέγχθηκε |
| m9 Διαπιστευτήρια με κλειδί τον εκδότη | [Ασφάλεια](../02-Security/README.md) | `flow.test.ts`· εταιρικές δοκιμές Python και TypeScript | Ελέγχθηκε |
| m10 JSON Schema 2020-12· οποιαδήποτε τιμή JSON· χωρίς δίκτυο `$ref`· σύνθεση με όρια | [Σχεδιασμός εργαλείων](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py)· δοκιμές σχήματος εξόδου 3.20 | Δοκιμάστηκε |
| m11 Όχι `elicitation/complete`· λειτουργία URL για ευαίσθητα δεδομένα εισόδου | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Δοκιμάστηκε |
| m12 Κατανομή σφαλμάτων | [Οδηγός 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` πύλη, `-32021` Εργασίες, `-32022` 3.17 | Δοκιμάστηκε· διδάσκεται «να μην εκπέμπεται ποτέ `-32002` ή `-32042`» |
| D1 Ρίζες, δειγματοληψία, καταγραφή πρωτοκόλλου | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Δοκιμασμένες αντικαταστάσεις: ρητή άρνηση χειρισμού στο `test_advanced.py`· ανά αίτημα `logLevel` στο [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Δοκιμασμένες αντικαταστάσεις· διδάσκεται η ημερομηνία επιλεξιμότητας 2027-07-28, όχι υπόσχεση κατάργησης |
| D2 Παλαιό HTTP+SSE | [Οδηγός 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Παλαιό γυμνό `404` στο `05-AdvancedTopics/tests/conftest.py` | Δοκιμάστηκε |
| D3 Δειγματοληψία `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Κανένα | Διδάσκεται: κανένα τρέχον δείγμα δεν αποστέλλει Sampling |
| D4 Συμβατότητα DCR μόνο | [Ασφάλεια](../02-Security/README.md) | Διατηρήθηκε η δοκιμή εφεδρείας DCR | Δοκιμάστηκε |
| PR 2710 αριθμητικά όρια | [Οδηγός 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Κανένα | Διδάσκεται: διόρθωση στη δημιουργία σχήματος χωρίς επιφάνεια χρόνου εκτέλεσης |
| Κύκλος ζωής SEP-2596, διαδικασία SEP-1850 | [Οδηγός 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Κανένα | Διδάσκεται ως διαδικασία, όχι ως RPC |
| Διακριτικά ανανέωσης SEP-2207 | [Επιλογή για επιχειρήσεις](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Απορρίφθηκε η δοκιμή διακριτικού ανανέωσης | Δοκιμάστηκε |
| Συσσώρευση εμβέλειας SEP-2350 | [Εργαστήριο πύλης](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Δοκιμές κλιμάκωσης πρόσβασης | Δοκιμάστηκε |
| Σειρά μεταδεδομένων AS SEP-2351 | [Επιλογή για επιχειρήσεις](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Δοκιμή εκδότη με διαδρομή | Δοκιμάστηκε |
| PR 2463 λίστα = εξουσιοδοτημένο σύνολο, μπορεί να είναι κενή | [Οδηγός 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [εργαστήριο προσωρινής αποθήκευσης](../04-PracticalImplementation/caching/README.md) | Εναλλαγή καλούντος στο `test_caching.py` | Διδάσκεται· εξετάζονται λίστες ανά καλούντα, όχι όμως κενή εξουσιοδοτημένη λίστα |
| Σελιδοποίηση: κενός δείκτης, ένα εύρος, τυχαία διακύμανση/καθυστέρηση επανάληψης | [Σελιδοποίηση](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Δοκιμάστηκε |
| Ακύρωση και πλαισίωση HTTP | [Δυνατότητες πρωτοκόλλου](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` κενή) | Δοκιμάστηκε |
| Διατήρηση ενεργών συνδέσεων SSE, `X-Accel-Buffering: no` | [Δυνατότητες πρωτοκόλλου](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Δοκιμάστηκε |
| Διάρκεια ζωής stdio, τερματισμός λειτουργίας, μοναδικότητα ID αιτημάτων | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [σε πραγματικό χρόνο](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | δοκιμές κλεισίματος stdin· δοκιμή ID αιτήματος στο [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Δοκιμάστηκε |
| Χωρίς μυστικά σε φόρμες· οι Roots δεν επιβάλλουν περιορισμούς· οι συμπληρώσεις περιορίζονται στις 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Οι δοκιμές μυστικών σε πλαίσια είναι στο `test_url_mode.py` | Οι φόρμες δοκιμάστηκαν· το όριο των 100 διδάσκεται (κανένα δείγμα μαθήματος δεν υλοποιεί συμπλήρωση) |
| Το SEP-2484 είναι πύλη SEP | [README συμμόρφωσης](../.github/conformance/README.md) | Κανένα | Διδάσκεται |
| Επέκταση: Apps (Σταθερό) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Υπάρχον έργο host Apps | Διδάσκεται με σύγκριση host χωρίς διεπαφή χρήστη |
| Επέκταση: EMA, Διαπιστευτήρια πελάτη (Σταθερό) | [Επιλογή για επιχειρήσεις](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Δοκιμάστηκε (τοπικοί εκδότες) |
| Επέκταση: Tasks (Beta) | [Εργαστήριο Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` είναι το ID της εργασίας· η ακύρωση δεν σημαίνει ολοκλήρωση | Δοκιμάστηκε |
| Επέκταση: Skills, Κάρτες διακομιστή, Συμβάντα (Beta) | [Σελίδα σύγκρισης](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Δοκιμάστηκε (επιλογή) |
| Επέκταση: Πειραματικό | [Σελίδα σύγκρισης](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Κανένα | Διδάσκεται: καρφιτσώστε αναθεωρήσεις, μόνο επιλογές |

## Σύνοψη αλλαγών

| Σύντομη ενότητα | Στοιχείο | Τι άλλαξε | Αρχεία | Δοκιμές | Αποτέλεσμα |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Κενό 1: ιδιωτική προσωρινή αποθήκευση | Πελάτης προσωρινής αποθήκευσης με δύο αρχές· μία `listChanged` ακύρωση προσωρινής αποθήκευσης· το MRTR δεν αποθηκεύεται ποτέ στην προσωρινή μνήμη | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Επιτυχία |
| §1, §6.2 | Κενό 2: ακρόαση και ανάκαμψη | Μάθημα 3.19 με δύο καταγεγραμμένες ροές, επανάληψη ακρόασης και κλειδί λειτουργίας | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Επιτυχία |
| §1, §6.3 | Κενό 3: διαρκή Tasks | Εργαστήριο Tasks σε Python και C# (Πακέτο Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Επιτυχία |
| §1, §6.5 | Κενό 4: πύλη | `x-mcp-header` αντικατοπτρισμός, πολιτική με έλεγχο ταυτότητας, κλιμάκωση πρόσβασης και ίχνος W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Επιτυχία |
| §1, §6.7 | Κενό 5: πύλη μετεγκατάστασης | Μάθημα 3.20 με παγωμένους ομότιμους σε πέντε γλώσσες | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25· TypeScript 30· C# 7· Rust 13· Java 19 | Επιτυχία |
| §2 | Κάρτες μετεγκατάστασης SDK | Κάρτες TypeScript, Python, C#, Rust και Java· Go/σημείωση αναφοράς Ruby· σημειώσεις βαθμίδων και εργαλείων | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Σειρές δοκιμών μαθήματος 3.20 | Επιτυχία |
| §2, §4 | C# 2.4.1 | Οι εκδόσεις καρφιτσώματος μετακινήθηκαν από την 2.4.0 μετά τις δοκιμές παλινδρόμησης· προστέθηκε το πακέτο Tasks | `.csproj` αρχεία στις ενότητες 03–05 | Σειρές δοκιμών NuGet | Επιτυχία |
| §3 | Γραμμές πίνακα κενών | Και οι 36 γραμμές είναι πλέον OK με σημειώσεις για τα εναπομένοντα ζητήματα | Βλ. [πίνακα κενών](#updated-gap-matrix) | Όπως αναφέρεται | Επιτυχία |
| §4 | Δοκιμή ετοιμότητας 3.18 | Η δοκιμή περιμένει πραγματική απόκριση· καμία διαβεβαίωση δεν αποδυναμώθηκε | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | εκτέλεση §10 | Επιτυχία |
| §4 | Ισοτιμία Java και Rust | Java 3.17 μόνο με τα βασικά/δεδομένα δοκιμών 3.18 και μεταφορά παλιού ομότιμου Java 3.20· Rust 3.17 με την επιλογή Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Σειρές δοκιμών Maven και Cargo | Επιτυχία |
| §4 | Επιφυλάξεις φιλοξενούμενης υπηρεσίας | Οι σελίδες Foundry αναφέρουν ότι δεν έχει πιστοποιηθεί η αναθεώρηση ενός φιλοξενούμενου endpoint | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Κανένα (κείμενο) | Ολοκληρώθηκε |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Οι παλιές ετικέτες πλοήγησης αποσύρθηκαν, οι διευθύνσεις URL διατηρήθηκαν· οι προτάσεις για τον κύκλο ζωής ξαναγράφτηκαν | README μαθημάτων | Κανένα (κείμενο) | Ολοκληρώθηκε |
| §5 | Πραγματικός χρόνος και sidecars | «Ρώτησε ξανά αργότερα», «πες μου όταν αλλάξει», «πες μου πώς εξελίσσεται» δίπλα-δίπλα, ένα ίχνος αποτυχίας για το καθένα | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Επιτυχία |
| §6.4 | Συγκατάθεση λειτουργίας URL | Λειτουργία φόρμας έναντι URL, ακριβής προορισμός, συγκατάθεση, χωρίς προανάκτηση, επανάληψη για αποτέλεσμα | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Επιτυχία |
| §6.6 | Το Discover δεν συνεπάγεται εμπιστοσύνη | Μητρώο, Κάρτες διακομιστή, `server/discover` και `tools/list` συγκρίθηκαν· τοπικό `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Επιτυχία |
| §6.8 | Επιλογή για επιχειρήσεις | Ανάθεση χρήστη, M2M, EMA ID-JAG, τρία κοινά, εφεδρική επιλογή | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Επιτυχία |
| §6.9 | Δύο αντίγραφα | Ξεχωριστές διεργασίες, κοινόχρηστος χώρος αποθήκευσης, ανακυκλωμένο αντίγραφο, καθυστέρηση και ίχνη | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Επιτυχία· ACA UNVERIFIED |
| §3 | Σχεδιασμός εργαλείων | Δομημένα αποτελέσματα και ασφάλεια σχήματος | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Επιτυχία |
| §3 | Επεκτάσεις Beta | Σύγκριση με ετικέτες σταδίων και μία επιλογή Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Επιτυχία |
| §3, §7 | Πύλη συμμόρφωσης | Καρφιτσωμένες σειρές δοκιμών πελάτη και διακομιστή· αρνητικοί έλεγχοι· ροή/ταυτότητας/διόρθωση προέλευσης στον κανονικό διακομιστή | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [πύλη](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 σενάρια πελάτη, 37 σενάρια διακομιστή δοκιμών, και οι δύο αρνητικοί έλεγχοι και δοκιμές παλινδρόμησης πύλης | Οι δοκιμές με διακομιστή δοκιμών περνούν καθαρά· το δείγμα μαθήματος διατηρεί 29 ρητά οριοθετημένους βασικούς ελέγχους |
| §7 Μελλοντικά | Χρονολογημένες απομακρυσμένες παρατηρήσεις | Καταγράφηκε απορριφθείσα διερεύνηση του Ιουλίου και σύνδεση παλαιού τύπου που επιλέχθηκε ανεξάρτητα και διαπραγματεύτηκε την 2025-06-18· χωρίς διαπιστευτήρια ή κλήσεις εργαλείων | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Πέντε `RemoteObservationTests` στα 25 τεστ της σειράς μετεγκατάστασης· μόνο τοπικοί ομότιμοι και διατηρημένα πλαίσια | Επιτυχία· δεν διατυπώνεται ισχυρισμός για υποστήριξη τον Ιούλιο από απομακρυσμένα συστήματα |
| §8 | Κάλυψη | Κάθε στοιχείο της λίστας ελέγχου αντιστοιχίστηκε | Βλ. [κάλυψη](#coverage-of-the-normative-checklist) | Όπως αναφέρεται | Ολοκληρώθηκε |
| §0.7 | Οδηγίες για συνεισφέροντες | Πεδίο εφαρμογής 00–12, χρονολογημένος πίνακας SDK, κανόνας υπερίσχυσης | [AGENTS.md](../AGENTS.md), [αρχείο αλλαγών](../changelog.md) | Κανένα (κείμενο) | Ολοκληρώθηκε |
| §10 | Διόρθωση συλλογής | Γυμνό `pytest` στο module 05 εκτελεί μόνο τη σειρά δοκιμών του module | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 επιτυχείς | Επιτυχία |

## Ορισμοί ολοκλήρωσης του οδικού χάρτη

| Φάση | Ορισμός ολοκλήρωσης | Κατάσταση |
| --- | --- | --- |
| Τώρα | Καμία καθολική δήλωση για χειραψία ή πρώτη κλήση στη διαδρομή του εκπαιδευόμενου | Επιτεύχθηκε: τα μαθήματα Inspector και client ξαναγράφτηκαν· το κοινόχρηστο απομαγνητοφωνημένο κείμενο αποστέλλει `tools/list` πρώτα |
| Τώρα | Η δοκιμή προσωρινής αποθήκευσης αποτυγχάνει αν τα κλειδιά διαρρεύσουν μεταξύ αρχών | Επιτεύχθηκε: `test_caching.py` δοκιμές διαμερισματοποίησης και εναλλαγής καλούντος |
| Τώρα | Το CI αναφέρει την ακριβή έκδοση upstream, αναθεώρηση και σενάριο· ένα αρνητικό fixture προκαλεί αποτυχία της εργασίας | Επιτεύχθηκε: `conformance.yml` καρφιτσώνει έκδοση, αναθεώρηση και σύνολο απαιτήσεων· `broken_server.py` αποτυγχάνει `sep-2575`. [Τεκμήρια GitHub Actions](#observed-github-actions) στη δηλωμένη αναθεώρηση |
| Τώρα | Αξιολογήθηκε η ενημέρωση κώδικα .NET | Ολοκληρώθηκε: ελέγχθηκε η έκδοση 2.4.1 και ενημερώθηκαν οι σταθερές εκδόσεις |
| Επόμενο | Καταγράφηκαν δύο ξεχωριστές ροές | Ολοκληρώθηκε: καταγραφέας wire 3.19 |
| Επόμενο | Μια εργασία επιβιώνει από την επανεκκίνηση του client· οι εργασίες δεν χρησιμοποιούνται χωρίς ρητή ενεργοποίηση | Ολοκληρώθηκε: `test_tasks.py` |
| Επόμενο | Η κεφαλίδα/η συνέπεια του σώματος και η ταυτότητα επαληθεύτηκαν | Ολοκληρώθηκε: δοκιμές πύλης |
| Επόμενο | Καμία δοκιμή δεν χρειάζεται διαπιστευτήρια παραγωγής | Ολοκληρώθηκε: μόνο τοπικοί εκδότες, peers loopback και παγωμένα δεδομένα |
| Αργότερα | Πίνακας δυνατοτήτων με τεκμήρια ή αιτιολόγηση UNVERIFIED για κάθε κελί | Ολοκληρώθηκε: [πίνακας δυνατοτήτων](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Αργότερα | Χρονοσημασμένες απομακρυσμένες παρατηρήσεις | Ολοκληρώθηκε για το δημόσιο endpoint Learn: [πλαίσια με ημερομηνία UTC και αναπαραγωγή](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) διαχωρίστε την αναμενόμενη μη υποστηριζόμενη δοκιμή του Ιουλίου από έναν κατάλογο της 2025-06-18. Τα Foundry και οι διαδραστικοί hosts παραμένουν UNVERIFIED |
| Αργότερα | Επανελέγξτε τις επεκτάσεις Beta και τον στόχο του Μαρτίου 2027 μετά τη δημοσίευση | Αναβλήθηκε μέχρι να υπάρξει έκδοση stable με ετικέτα, όπως απαιτεί η προδιαγραφή |

### Συμφωνημένη αποδοχή υλοποίησης

Η πύλη smoke test του διακομιστή για τη φάση «Τώρα» δεν κάλυπτε ολόκληρη τη σύσταση της §3. Η
συνέχεια παρέχει το SDK client με επίγνωση σεναρίων, και τα 32 απαιτούμενα σενάρια
client, ξεχωριστή εργασία CI για τον client και διατηρημένα αποτελέσματα. Οι
[περιορισμοί συμμόρφωσης](../.github/conformance/README.md#read-the-results-with-care)
εξακολουθούν να διαχωρίζουν την κάλυψη πλήρους fixture από τον κανονικό διακομιστή
και τα μη υποστηριζόμενα ενημερωτικά σενάρια από τις απαιτούμενες αποτυχίες.

Οι προηγουμένως εκκρεμείς καταχωρίσεις υλοποίησης αντιστοιχίστηκαν εκ νέου με τα commit τους
και τα τεκμήρια εκτέλεσης. Η παρακολούθηση μεταφράσεων εξαιρείται κατόπιν αιτήματος του χρήστη,
καθώς οι μεταφράσεις δημιουργούνται αυτόματα.

## Ανοιχτές αποφάσεις και προεπιλογές

Οι συντηρητές θα πρέπει να επιβεβαιώσουν αυτές τις προεπιλογές.

1. **Απαιτούμενη πύλη διαλειτουργικότητας:** Python και TypeScript. Ο κανονικός
   στόχος συμμόρφωσης είναι ο διακομιστής Python του μαθήματος 3.17.
2. **Εγγυημένες επεκτάσεις:** Οι εφαρμογές (Stable) και οι εργασίες (Beta). Όλα τα υπόλοιπα είναι
   προαιρετικά.
3. **Επί πληρωμή ανάπτυξη στο cloud:** προαιρετική επιλογή, όχι αξιολογούμενο αποτέλεσμα.
4. **Καμία εγγύηση για κάθε κελί:** Οι περιορισμοί επεκτάσεων της Java, οι δύο επιφυλάξεις για φιλοξενούμενα περιβάλλοντα
   και η έλλειψη της μονάδας Go αναφέρονται στον πίνακα δυνατοτήτων.
5. **Σταθερή έκδοση συμμόρφωσης:** η προδιαγραφή ανέφερε την v0.1.16, η οποία προηγείται του συνόλου απαιτήσεων του Ιουλίου. Η πύλη σταθεροποιεί την έκδοση
   στην `0.2.0-alpha.12` με `c37eec8` που
   `--requirements 2026-07-28`. Αντικαταστήστε την με την πρώτη σταθερή έκδοση που
   περιλαμβάνει το σύνολο του Ιουλίου.

### Σημειώσεις συντηρητών

- Τα TypeScript, C# και Rust `Auto` επιστρέφουν στο `initialize` μετά από ένα
  `-32010`. Τα εργαστήρια προφυλάσσουν από αυτή την υποβάθμιση· αυτή η προφύλαξη είναι πρακτική και όχι
  κανόνας προδιαγραφών. Δεν έχει ακόμη κατατεθεί ζήτημα upstream.
- Ο εσωτερικός διακομιστής μεσολάβησης npm εμφανίζεται στα `resolved` URL ορισμένων αρχείων lock.
- Τα παραδείγματα Aspire και Foundry εξακολουθούν να λαμβάνουν παλαιότερα πακέτα MCP ως μεταβατικές εξαρτήσεις.
- `openai==3.61.0` (μια σταθερή έκδοση Dependabot upstream) δεν υπήρχε στον καθρέφτη του μηχανήματος κατασκευής· η εγκατάσταση CI της ενότητας 05
  δεν ήταν δυνατό να αναπαραχθεί τοπικά.
- Το markdownlint (με τους προεπιλεγμένους κανόνες) δεν εμφανίζει νέες παραβάσεις κανόνων σε σύγκριση με το βασικό
  commit, εκτός από το μήκος γραμμής (MD013, το υπάρχον βασικό σύνολο) και ένα MD034 στο
  `08-BestPractices/tool-design/README.md`. Αυτό το απλό email διατηρείται σκόπιμα:
  `test_lesson_readme_lists_every_fixture_request` ελέγχει ότι το README
  περιέχει αυτολεξεί κάθε αίτημα fixture.

## Στοιχεία UNVERIFIED

| Στοιχείο | Αιτιολογία |
| --- | --- |
| Τοπικές εκτελέσεις Windows με Python 3.13.17 | Τοπικά ήταν διαθέσιμη μόνο η 3.13.14· η παρατηρημένη ροή εργασιών Linux έχει ρυθμιστεί για την 3.13.17 |
| Επαναφορές από δημόσια npm και PyPI | Οι επαναφορές χρησιμοποίησαν εσωτερικό mirror |
| Ενημερωτικά σενάρια πύλης client | Επτά μη υλοποιημένες επεκτάσεις/οι περιπτώσεις μετά την έκδοση διατηρούνται ως μη υποστηριζόμενες και δεν βαθμολογούνται για τον Ιούλιο. Τα απαιτούμενα σενάρια εκτελούνται |
| Inspector 2.17.0 | Απαιτεί διαδραστική περίοδο λειτουργίας προγράμματος περιήγησης |
| Πολιτική APIM | Δεν εφαρμόστηκε· θα απαιτούσε επί πληρωμή πύλη |
| Ανάπτυξη ACA με δύο ρεπλίκες | Προαιρετική επί πληρωμή επιλογή |
| Πραγματικά Entra ή Okta, ροή SAML, PKCE μέσω browser | Μόνο τοπικοί εκδότες, εκ σχεδιασμού |
| Τοπικά δείγματα Rust σε Windows που χρειάζονται μεταγλωττιστή C | Δεν υπάρχει μεταγλωττιστής στον τοπικό υπολογιστή· οι αντίστοιχες εργασίες CI των δειγμάτων πέρασαν σε Linux στην αναφερόμενη έκδοση |
| Ενσωμάτωση host AI Toolkit της ενότητας 10 | Η εργασία CI του δείγματός του χωρίς σύνδεση πέρασε· αυτό δεν δοκιμάζει τον πραγματικό host AI Toolkit |
| Φιλοξενούμενες εκδόσεις Foundry και διαλειτουργικότητα με διαδραστικό host | Η χρονοσημασμένη απομακρυσμένη παρατήρηση καλύπτει μόνο το δημόσιο endpoint Learn και τον client SDK Python· δεν χρησιμοποιήθηκε endpoint tenant, πραγματικό διαπιστευτήριο, Inspector ή VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` από πραγματικό peer | Η σουίτα χρησιμοποιεί απευθείας το SDK· κανένα παγωμένο peer δεν στέλνει αυτά τα σφάλματα, επομένως μια μεταφορά stub τα καλύπτει |
| Προδιαγραφή Tasks πέρα από `ext-tasks@cc9aaac` | Η επέκταση Beta μπορεί να αλλάξει |
| Tasks σε TypeScript ή Rust· Rust 3.18· συνδρομές εκτός Python | Εκτός των απαιτούμενων γλωσσών της προδιαγραφής |

## Συνέχεια μεταφράσεων

Εξαιρείται κατόπιν αιτήματος του χρήστη: οι μεταφράσεις δημιουργούνται αυτόματα.
Δεν τροποποιήθηκαν μεταφρασμένα αρχεία ή ρυθμίσεις μετάφρασης.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->