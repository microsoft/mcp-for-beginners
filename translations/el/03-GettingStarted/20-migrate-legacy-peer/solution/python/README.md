# Μεταφέρετε έναν peer του Νοεμβρίου στην Python

> Αυτό το μάθημα αφορά [την προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Διερευνήστε παγωμένους παλιούς και νέους peers MCP, κάντε υποχώρηση στην 2025-11-25 μόνο όταν το επιτρέπετε
και αποδείξτε από τη ροή στο δίκτυο ποια αναθεώρηση χρησιμοποιήθηκε. Διαβάστε πρώτα
[την επισκόπηση του μαθήματος](../../README.md) .

## Προαπαιτούμενα και ρύθμιση

Χρησιμοποιήστε Python 3.13.17. Σε αυτόν τον κατάλογο:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Σε macOS/Linux, ενεργοποιήστε το περιβάλλον με `source .venv/bin/activate` αντί γι' αυτό. Η μόνη
καρφίτσα έκδοσης είναι το MCP SDK 2.3.0. Οι δοκιμές χρησιμοποιούν επίσης το `jsonschema`, από το οποίο εξαρτάται ήδη το SDK
. Για να τις εκτελέσετε με pytest, εγκαταστήστε και το `"pytest>=9.2.0,<10"` .

## Τι περιέχει αυτός ο φάκελος

| Αρχείο | Ρόλος |
| --- | --- |
| `modern_peer.py` | Ο μεταφερμένος διακομιστής. `MCPServer` από το SDK 2.3.0 εξυπηρετεί την 2026-07-28 και εξακολουθεί να δέχεται μια `initialize` χειραψία. |
| `legacy_peer.py` | Ένας παγωμένος διακομιστής 2025-11-25. `--discover-error` επιλέγει πώς απαντά `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, ή `silent`. |
| `broken_peer.py` | Ένας peer που δεν απαντά ποτέ (`--mode silent`) ούτε γράφει μη JSON (`--mode garbage`). |
| `auth_error_peer.py` | Ένας αυστηρός peer 2026-07-28 που απορρίπτει κλήσεις με -32010 εκτός αν έχει οριστεί το `WEATHER_TOKEN=let-me-in` . `--guard-discover` απορρίπτει επίσης τη διερεύνηση. |
| `http_peer.py` | Ένας τοπικός peer Streamable HTTP που απαντά στη διερεύνηση με 401, 403 ή ένα κενό 400. Μόνο για δοκιμές. |
| `frozen_wire.py` | Βοηθητικές συναρτήσεις JSON-RPC της τυπικής βιβλιοθήκης για τους παγωμένους peers. Δεν εισάγουν το SDK, επομένως μια αναβάθμιση δεν μπορεί να αλλάξει τα bytes τους. |
| `probe_client.py` | Ο client: μια καταγραφή transport, η πολιτική υποχώρησης και το `prove_revision`. |
| `observe_learn.py` | Προαιρετική, ρητή `--live` παρατήρηση του δημόσιου endpoint Learn: ανακάλυψη ή ανεξάρτητα επιλεγμένη καταχώριση παλαιού καταλόγου, ποτέ κλήση εργαλείου. |
| `traces/*.jsonl` | Καταγεγραμμένα ίχνη πριν, μετά και κατά την υποχώρηση. |
| `test_migration.py` | 25 δοκιμές εκτός σύνδεσης, συμπεριλαμβανομένης της ερμηνείας χρονολογημένων απομακρυσμένων στοιχείων. |

## Εκτέλεση

Δοκιμάστε κάθε peer. Το προεπιλεγμένο χρονικό όριο της διερεύνησης είναι 10 δευτερόλεπτα, επειδή μια ψυχρή
`MCPServer` εκκίνηση μπορεί να διαρκέσει λίγα δευτερόλεπτα.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Αναμενόμενη έξοδος, με τη σειρά:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)

PermissionDeniedError: server/discover was refused with -32010: Permission denied: set WEATHER_TOKEN
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (no reply to server/discover within 1s)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

Η δεύτερη και η τέταρτη εντολή τερματίζονται με κωδικό 1. Προσθέστε το `--trace my-run.jsonl` σε
οποιαδήποτε εντολή για να διατηρήσετε το ίχνος JSON Lines.

Για να ξαναγράψετε τα καταγεγραμμένα ίχνη, εκτελέστε `python -W error probe_client.py --record-traces`.
Η έξοδος είναι σταθερή σε επίπεδο byte, επομένως το `git diff traces` παραμένει κενό εκτός αν αλλάξει το SDK ή κάποιος
peer αλλάξει τα δεδομένα που μεταδίδονται στο δίκτυο.

Η προαιρετική [απομακρυσμένη παρατήρηση](../../remote-observations/README.md) αντιπαραβάλλει
τους παγωμένους peers με ένα χρονολογημένο δημόσιο endpoint. Οι εντολές δικτύου του απαιτούν
`--live`· καμία από τις παρακάτω δοκιμές δεν επικοινωνεί με αυτή την υπηρεσία.

## Επαλήθευση

```powershell
python -W error -m unittest -v test_migration
```

Ή, αν έχει εγκατασταθεί το pytest, `python -m pytest -q`. Αναμένετε
`Ran 25 tests` και `OK`. Η
σουίτα διαρκεί περίπου 20–60 δευτερόλεπτα, κυρίως λόγω της εκκίνησης των διεργασιών peer. Κάθε peer
εκτελείται τοπικά, επομένως δεν χρειάζεται δίκτυο. Οι δοκιμές που περιμένουν έναν σιωπηλό peer χρησιμοποιούν
όριο 0,5 δευτερολέπτων που περνά η δοκιμή, και δεν υπάρχει αναμονή με sleep.

| Δοκιμή | Τι αποδεικνύει |
| --- | --- |
| `test_discover_success_runs_modern` | (α) Ένα `DiscoverResult` επιλέγει την 2026-07-28, και το μόνο αίτημα πριν από τη χρήση εργαλείου είναι το `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (β) Ένα αναγνωρισμένο `-32022` με `data.supported` δοκιμάζει ξανά μία φορά με μια κοινή έκδοση και δεν στέλνει ποτέ το `initialize`. Εκτελείται με τον peer SDK και τον αυστηρό peer. |
| `test_no_mutual_version_never_falls_back` | (β) Ένα `-32022` χωρίς κοινή έκδοση προκαλεί `NoMutualVersionError`, όχι υποχώρηση. |
| `test_other_modern_errors_never_fall_back` | `-32020` και `-32021` αποδεικνύουν ότι ο peer είναι σύγχρονος, επομένως δεν ενεργοποιούν ποτέ υποχώρηση. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (γ) -32601, -32602, -32000 και αποτέλεσμα μη ανακάλυψης οδηγούν όλα σε υποχώρηση, επομένως η υποχώρηση δεν εξαρτάται από έναν μόνο κωδικό σφάλματος. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (δ) Αν δεν υπάρξει απάντηση εντός του παρεχόμενου χρονικού ορίου, γίνεται υποχώρηση όταν επιτρέπεται και διαφορετικά απορρίπτεται. |
| `test_dead_peer_fails_within_the_bound` | Ένας peer που δεν απαντά ούτε στη διερεύνηση ούτε στο `initialize` αποτυγχάνει εντός του ορίου, και το ίχνος παραμένει μη αποδεδειγμένο. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Μια σιωπηλή υποβάθμιση αποτυγχάνει: ένας client που απαιτεί την 2026-07-28 προκαλεί `DowngradeRefusedError`, και το `require_modern` προκαλεί `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` δεν στέλνει διερεύνηση. Ο παλιός peer εκτελεί το `tools/call`, το SDK απορρίπτει έπειτα την απάντηση και ο έλεγχος του ίχνους επισημαίνει το πρόβλημα. |
| `test_permission_error_on_the_probe_never_falls_back` | Ένα σφάλμα δικαιωμάτων -32010 στη διερεύνηση δεν ενεργοποιεί ποτέ το `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Μια κλήση που απορρίφθηκε είναι αποτυχία στη σύγχρονη εποχή, όχι λόγος υποβάθμισης. Με το token, η ίδια κλήση πετυχαίνει. |
| `test_http_401_and_403_never_trigger_downgrade` | Τα HTTP 401 και 403 στη διερεύνηση προκαλούν `PermissionDeniedError` ακόμη κι όταν επιτρέπεται η παλαιότερη έκδοση. |
| `test_http_empty_400_falls_back_only_when_allowed` | Ένα κενό HTTP 400 αποτελεί ένδειξη παλαιότερης έκδοσης, επομένως γίνεται υποχώρηση μόνο όταν επιτρέπεται. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Τεκμηριώνει γιατί η πολιτική του εργαστηρίου είναι αυστηρότερη: το SDK 2.3.0 `mode="auto"` υποβαθμίζει με ένα σκέτο 401. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` επικυρώνεται με βάση το διαφημιζόμενο `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Αρνητική περίπτωση. Περιεχόμενο που παραβιάζει το σχήμα απορρίπτεται και στις δύο εποχές. |
| `test_unsupported_feature_is_reported_not_failed` | Μια δυνατότητα ή ένα εργαλείο που λείπει αναφέρεται ως `unsupported` και δεν αποστέλλεται τίποτα. |
| `test_committed_traces_prove_old_and_new` | Τα καταγεγραμμένα ίχνη αποδεικνύουν την 2025-11-25 (πριν), 2026-07-28 (μετά), καθώς και μια σκόπιμη υποχώρηση. |
| `test_fresh_captures_match_the_committed_traces` | Μια νέα καταγραφή είναι ίδια με το καταγεγραμμένο ίχνος, επομένως μια σιωπηλή αλλαγή στη ροή αποτυγχάνει στο CI. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` σε ένα `float` παράμετρο προκαλεί `InvalidSignature` κατά την καταχώριση του εργαλείου. |
| `test_observer_refuses_legacy_without_sending_initialize` | Μια αποτυχημένη σύγχρονη παρατήρηση δεν ξεκινά ποτέ σιωπηρά χειραψία παλαιότερης έκδοσης. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Μια ξεχωριστή, ρητή επιλογή παλαιότερης έκδοσης καταγράφει τη διαπραγματευμένη αναθεώρηση και παραθέτει μία σελίδα καταλόγου χωρίς εκτέλεση εργαλείων. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | Τα HTTP 401 και 403 παραμένουν σφάλματα, όχι επιτυχημένες παρατηρήσεις συμβατότητας. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Η παράλειψη του `--live` αποτυγχάνει πριν από οποιαδήποτε σύνδεση δικτύου ή αρχείο εξόδου. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Οι χρονολογημένες καταγραφές Learn δεν μπορούν να περάσουν τον έλεγχο αποδεικτικών στοιχείων της ροής Ιουλίου. |

Για να ελέγξετε τη μεταγλώττιση του φακέλου, εκτελέστε `python -m compileall -q .`.

Επιστροφή στην [επισκόπηση του μαθήματος](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->