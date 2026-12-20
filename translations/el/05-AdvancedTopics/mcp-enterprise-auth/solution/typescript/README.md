# Εργαστήριο ελέγχου ταυτότητας Enterprise: υλοποίηση σε TypeScript

> Αυτό το μάθημα στοχεύει στην [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Αυτή η μεταφορά εκτελεί τον βασικό έλεγχο συμβολαίου του εργαστηρίου εντός της ίδιας διεργασίας, με τους ίδιους τοπικούς εκδότες,
κοινά-στόχους και αναγνωριστικά πελατών όπως η [λύση Python](../python/README.md). Δεν
απαιτεί SDK MCP, επειδή καλύπτει την έκδοση και τους ελέγχους διακριτικών αντί για μεταφορά
MCP. Κάθε εκτέλεση δημιουργεί τα δικά της κλειδιά υπογραφής, επομένως το αποθετήριο δεν περιέχει
κλειδιά.

## Προαπαιτούμενα

- Node.js 26.14.0
- Δεν απαιτούνται πόροι cloud, λογαριασμοί ή πρόσβαση στο δίκτυο

## Εκτέλεση

Από αυτόν τον φάκελο, εκτελέστε:

```powershell
npm ci
npm run build
npm test
```

Αναμένετε `tests 13`, `pass 13`, και `fail 0`. Για να εμφανίσετε τη σύνοψη κάθε σεναρίου χωρίς
διακριτικά, εκτελέστε `npm start`.

## Τι αποδεικνύουν οι δοκιμές

Κάθε δοκιμή ολοκληρώνεται με έναν έλεγχο καταγραφής σε `src/audit.ts`που επαληθεύει κάθε διακριτικό
που εκδόθηκε ή έγινε αποδεκτό και αποτυγχάνει αν οποιαδήποτε ροή διεύρυνε την πρόσβαση. Μια ροή που πρέπει
να σταματήσει δεν έχει επίσης ούτε απόκριση διακριτικού ούτε αποτέλεσμα εργαλείου.

| Κριτήριο | Δοκιμή |
| --- | --- |
| Τρία διακριτά κοινά στην ανταλλαγή ID-JAG, και ο διακομιστής MCP απορρίπτει ένα διακριτικό ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Ένα διακριτικό διαπιστευτηρίων πελάτη δεν έχει θέμα χρήστη και δεν μπορεί να καλέσει εργαλείο με ανάθεση σε χρήστη | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Ένα διακριτικό με λανθασμένο κοινό απορρίπτεται, ενώ γίνεται δεκτό ένα διακριτικό ελέγχου με σωστό κοινό | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Εφεδρική μετάβαση σε ανάθεση χρήστη όταν δεν διαφημίζεται το EMA | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Καθαρή αποτυχία όταν απαιτείται EMA ή δεν υπάρχει εφεδρική επιλογή | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Μια ασυμφωνία RFC 9207 `iss` σταματά τον πελάτη πριν από οποιοδήποτε αίτημα διακριτικού | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Ένα απορριφθέν διακριτικό ανανέωσης οδηγεί σε νέα εξουσιοδότηση με τα ίδια πεδία πρόσβασης | `handles a declined refresh token by re-authorizing with the same scopes` |
| Καμία `offline_access` αίτηση όταν ο AS δεν το αναφέρει | `doesn't ask for offline_access when the AS doesn't list it` |
| Μια ανανέωση δεν προσθέτει ποτέ πεδία πρόσβασης | `never lets a refresh add scopes` |
| URL μεταδεδομένων με διαδρομές, κατά σειρά SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Τα διαπιστευτήρια συσχετίζονται με βάση τον εκδότη | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Ανάθεση χρήστη με PKCE, `resource`και αναβάθμιση επιπέδου πρόσβασης | `user delegation steps up to notes:write and acts for Alice` |

Αν αφαιρέσετε τη `iss` σύγκριση από `checkAuthorizationResponse` στο
`src/client.ts`, οι δύο δοκιμές RFC 9207 αποτυγχάνουν.

## Τι δεν καλύπτει αυτή η μεταφορά

Το εργαστήριο Python καλύπτει επίσης τα εξής, τα οποία δεν περιλαμβάνονται σε αυτήν τη μεταφορά:

- Οι πάροχοι ελέγχου ταυτότητας του MCP Python SDK έναντι των δοκιμαστικών δεδομένων
- Εγγραφή CIMD και DCR μετά τη μετακίνηση του διακομιστή, καθώς και DCR `application_type`
- Οι πίνακες παραβιάσεων ισχυρισμών ID-JAG και πολιτικής ομάδων IdP
- Μια δοκιμή που στέλνει ασύμβατες `Mcp-Method` ή `Mcp-Name` κεφαλίδες. Ο
  διακομιστής πόρων τις ελέγχει, αλλά καμία δοκιμή σε αυτήν τη μεταφορά δεν στέλνει ασυμφωνία.
- Οι έλεγχοι συνέπειας της απομαγνητοφώνησης και του README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->