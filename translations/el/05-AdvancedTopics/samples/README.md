# Εκτελέσιμα προηγμένα παραδείγματα MCP

Αυτά τα δείγματα στοχεύουν στην [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Χρησιμοποιήστε Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, και
`azure-ai-ml` **1.35.2**, με τις πλήρεις δεσμεύσεις εκδόσεων στο
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Οι δοκιμές χρησιμοποιούν `pytest` **9.2.0**.
Αιτήματα πολλαπλών γύρων (MRTR) επιτρέπουν σε έναν διακομιστή να ζητήσει δεδομένα εισόδου πριν ένας πελάτης
επαναλάβει μια λειτουργία με την απάντηση.

Ακολουθήστε τις [οδηγίες ρύθμισης της ενότητας](../README.md#run-and-validate) για να δημιουργήσετε και να ενεργοποιήσετε
ένα εικονικό περιβάλλον. Από `05-AdvancedTopics`, εκτελέστε:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Πηγή | Μάθημα | Εξωτερική υπηρεσία |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) και [πελάτης](../../../../05-AdvancedTopics/samples/advanced_client.py) | Λαβές περιβάλλοντος, δρομολόγηση, πολυμέσα, πρόοδος, πόροι, προτροπές, MRTR | Καμία· δημόσια συνθετικά δεδομένα δοκιμών |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Άνευ κατάστασης Streamable HTTP, έλεγχοι/Host και Origin | Καμία· μόνο αριθμητικοί υπολογισμοί, τοπικά και χωρίς έλεγχο ταυτότητας |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Περιορισμένος προσαρμογέας ροής και εκκαθάριση | Καμία· ουρές SDK εντός διεργασίας |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Άμεση αντικατάσταση παρόχου για το Sampling | Ρυθμισμένη ανάπτυξη μοντέλου Foundry |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Ελεγμένο εργαλείο εργασίας Azure ML και καταχωρημένου μοντέλου | Ρυθμισμένος χώρος εργασίας, εργασία και μοντέλο |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Δύο αντίπαλοι πράκτορες και ένας κριτής που αξιοποιούν κοινά στοιχεία MCP | Εγχυμένος πελάτης παρόχου |
| [Διακομιστής αναζήτησης](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Τέσσερα εργαλεία SerpAPI | Κλειδί SerpAPI για ζωντανή εκτέλεση |
| [Γέφυρα Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Εγκεκριμένες κλήσεις συναρτήσεων πράκτορα μέσω του σύγχρονου MCP | Ρυθμισμένο έργο Foundry |

Οι δοκιμές προσομοιώνουν τους επί πληρωμή/παρόχους νέφους στο όριο ενσωμάτωσής τους, ποτέ ως εφεδρική λύση παραγωγής
εφεδρική λύση. Οι τοπικές δοκιμές δεν ασκούν ζωντανά το Azure/Foundry, SerpAPI ή
κατανεμημένους μεσολαβητές· αυτά απαιτούν δεσμευμένους πόρους και διαπιστευτήρια. Καμία
επιτυχής τοπική δοκιμή δεν συνιστά δήλωση εξουσιοδότησης ή χωρητικότητας στο νέφος.

Η σύνδεση ταυτότητας του διακομιστή περιβάλλοντος είναι ο χρήστης του λειτουργικού συστήματος που τον εκκινεί, κάτι κατάλληλο
μόνο για τοπικό stdio. Μην τον εκθέτετε ως κοινόχρηστη υπηρεσία HTTP. Χρησιμοποιήστε το
[παράδειγμα OAuth](../mcp-oauth2-demo/README.md) και
[τις οδηγίες ασφαλείας](../mcp-security/README.md) για προστατευμένους απομακρυσμένους πόρους.

Για τα υποκείμενα API του SDK, δείτε το
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[κλήσεις συναρτήσεων Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
και το [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Επιστρέψτε στο [ευρετήριο ενοτήτων](../README.md) για να επιλέξετε ένα μάθημα και την άσκησή του.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->