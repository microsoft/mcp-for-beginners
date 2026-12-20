# Είσοδος πολλαπλών γύρων με επιστροφή στο Python

Αυτό το μάθημα στοχεύει στην [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Μάθετε να επιστρέφετε `input_required`, να προστατεύετε την κατάσταση, να ζητάτε απόφαση από τον χρήστη και να
επαναλαμβάνετε την προσπάθεια με ακριβή αναπαραγωγή της κατάστασης. Διαβάστε τα
[όρια ταυτότητας και επανάληψης του μαθήματος](../../README.md#protect-continuation-state).

## Προαπαιτούμενα και ρύθμιση

Χρησιμοποιήστε Python 3.13.17. Σε αυτόν τον κατάλογο:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Σε macOS/Linux, ενεργοποιήστε με `source .venv/bin/activate` αντί γι' αυτό.
Οι εκδόσεις είναι MCP SDK 2.3.0, Uvicorn 0.54.0 και httpx2 2.17.0.
Η ελάχιστη υποστηριζόμενη έκδοση του SDK είναι η 2.0.0· αυτό το δείγμα χρησιμοποιεί τον νεότερο στόχο του αποθετηρίου.

## Εκτέλεση

```powershell
python -W error client.py
```

Αναμένετε `input_required: original request has ended`. Πληκτρολογήστε `brief` όταν
σας ζητηθεί και, στη συνέχεια, αναμένετε `complete: brief note about MCP`. Επαναλάβετε με `decline`
ή `cancel`· δεν αναμένεται καμία σημείωση. Ο πελάτης δεν παρέχει ποτέ αυτόματα συγκατάθεση.

Για HTTP, αφήστε αυτόν τον διακομιστή σε λειτουργία:

```powershell
python -W error server.py --http
```

Σε ένα άλλο τερματικό με το ίδιο περιβάλλον:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Η αλληλεπίδραση είναι η ίδια. Διακόψτε τον διακομιστή με Ctrl+C.

## Εκτελέστε το εργαστήριο λειτουργίας URL

`url_server.py` εκθέτει `demo_forecast`, το οποίο συλλέγει ένα επινοημένο κλειδί API στη
δική του σελίδα loopback. `url_client.py` εμφανίζει το ακριβές URL, ζητά επιβεβαίωση πριν το
ανοίξει σε πρόγραμμα περιήγησης, δεν ανακτά ποτέ το ίδιο το URL και επαναλαμβάνει την αρχική κλήση
για το αποτέλεσμα. Διαβάστε πρώτα την
[αναλυτική παρουσίαση του μαθήματος](../../README.md#ask-in-the-browser-without-exposing-credentials)
.

```powershell
python -W error url_client.py
```

Πληκτρολογήστε `open`, συνδεθείτε στη σελίδα ως `local-process`, εισαγάγετε ένα κλειδί όπως
`demo-key-12345`, και μετά πατήστε Enter στο τερματικό. Αναμένετε
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Πληκτρολογήστε `decline` αντί γι' αυτό, για να δείτε
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Προσθέστε `--no-browser` για να εμφανίζεται το URL αντί να ανοίγει πρόγραμμα περιήγησης.

Για HTTP, αφήστε το `python -W error url_server.py --http` σε λειτουργία και, στη συνέχεια, εκτελέστε:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Συνδεθείτε στη σελίδα ως `local-alice`, την ταυτότητα που στέλνει αυτός ο πελάτης.

Και οι δύο πελάτες απορρίπτουν ένα `resultType` που δεν αναγνωρίζουν, αντί να το θεωρούν ολοκληρωμένο· δείτε την
ενότητα
[Ελέγξτε το resultType πριν ενεργήσετε](../../README.md#check-resulttype-before-you-act).

## Επαλήθευση

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Αναμένετε να περάσουν πέντε δοκιμές πρωτοκόλλου, `Ran 27 tests` με `OK` για τη λειτουργία URL
και `resultType` τις δοκιμές, καθώς και το `preview_note` εργαλείο. Οι δοκιμές εκκινούν και τερματίζουν
τους δικούς τους διακομιστές και περιμένουν να απαντήσει κάθε διακομιστής HTTP πριν ξεκινήσουν.
Το Inspector ελέγχει την ανακάλυψη· οι δοκιμές πελάτη SDK ελέγχουν την πλήρη διαδρομή μετάβασης.
Δείτε τις [πηγές API και τα τεκμήρια](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->