# Πρωτόκολλο περιβάλλοντος μοντέλου (MCP) για αρχάριους

![MCP-for-beginners](../../translated_images/el/mcp-beginners.2ce2b317996369ff.webp) 

[![Συνεισφέροντες στο GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Ζητήματα GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Αιτήματα έλξης GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Καλώς ήρθαν τα PR](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Κορυφαία MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Παρατηρητές GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Διακλαδώσεις GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Αστέρια GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord του Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Αυτό το πρόγραμμα σπουδών ανοιχτού κώδικα εισάγει τις βασικές αρχές του Πρωτοκόλλου περιβάλλοντος μοντέλου (MCP) μέσα από πρακτικά παραδείγματα σε πολλές γλώσσες, σε .NET (C#), Java, TypeScript, JavaScript, Rust και Python. Είναι σχεδιασμένο για προγραμματιστές και εστιάζει σε πρακτικές τεχνικές για τη δημιουργία αρθρωτών, κλιμακώσιμων και ασφαλών ροών εργασίας ΤΝ, από τον πρώτο διακομιστή που βασίζεται σε αιτήματα έως τον εντοπισμό, την εξουσιοδότηση, τις δοκιμές, την ανάπτυξη, τη δρομολόγηση και την κλιμάκωση.

## Τι θα μάθετε

- Να εξηγείτε τους κεντρικούς υπολογιστές, τους πελάτες, τους διακομιστές MCP και τις δυνατότητές τους.
- Να εξηγείτε πώς λειτουργεί το μοντέλο MCP χωρίς κατάσταση, που βασίζεται σε αιτήματα: δεν χρειάζεται να ρυθμίσετε συνεδρία, οι διακομιστές περιγράφουν τον εαυτό τους με `server/discover`, και κάθε αίτημα περιλαμβάνει τα δικά του μεταδεδομένα.
- Να δημιουργείτε και να δοκιμάζετε έναν διακομιστή MCP και να συνδέετε έναν πελάτη.
- Να εφαρμόζετε πρακτικές ασφάλειας σε εφαρμογές MCP.
- Να χρησιμοποιείτε το MCP σε πρακτικά έργα και να εξερευνάτε προηγμένα μοτίβα.

## Γρήγορη εκκίνηση

Θα χρειαστείτε βασικές γνώσεις προγραμματισμού, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/), και [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), το οποίο περιλαμβάνει το npm.

1. Κλωνοποιήστε το αποθετήριο και ανοίξτε το στο VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Για λήψη χωρίς μεταφράσεις, χρησιμοποιήστε τις οδηγίες sparse-checkout στο [Υποστήριξη πολλών γλωσσών](#multi-language-support).
2. Εγκαταστήστε και δημιουργήστε το [δείγμα πρώτου διακομιστή TypeScript](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Εκτελέστε `npm run inspector` όπως περιγράφεται στο δείγμα. Χρησιμοποιήστε την ενημερωμένη έκδοση Inspector 2.18.0, επιλέξτε το σύγχρονο πρωτόκολλο, συνδεθείτε και καλέστε `add` με `1` και `2`· το αποτέλεσμα θα πρέπει να είναι `3`. Ο [οδηγός Inspector](./03-GettingStarted/13-mcp-inspector/README.md) εξηγεί το εργαλείο και τη συμβουλευτική ασφαλείας 2.17.0.

   Αν το πακέτο Inspector δεν είναι διαθέσιμο από το μητρώο σας, ακολουθήστε τις [οδηγίες δημιουργίας από τον πηγαίο κώδικα](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), και έπειτα εκτελέστε αυτήν την εντολή από τον κατάλογο του δείγματος, αντικαθιστώντας το `<inspector-cli-path>` με τη διαδρομή του CLI που δημιουργήθηκε:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Συνεχίστε με το μάθημα [πρώτου διακομιστή](./03-GettingStarted/01-first-server/README.md) και τη [μαθησιακή διαδρομή](#your-learning-journey). Για να χρησιμοποιήσετε άλλη γλώσσα, επιλέξτε ένα [δείγμα αριθμομηχανής](#basic-mcp-calculator-samples), όπως την [αριθμομηχανή Python](./03-GettingStarted/samples/python/README.md).

## Έκδοση MCP

Αυτό το πρόγραμμα σπουδών στοχεύει στην [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). Το MCP χρησιμοποιεί εκδόσεις πρωτοκόλλου βάσει ημερομηνίας· ανατρέξτε στην [διαχείριση εκδόσεων προδιαγραφών](https://modelcontextprotocol.io/specification/versioning) και στο [Τι άλλαξε στο MCP](./01-CoreConcepts/mcp-2026-07-28.md) για λεπτομέρειες.

Η έκδοση `2026-07-28` καταργεί την `initialize` χειραψία και τη `Mcp-Session-Id` συνεδρία πρωτοκόλλου. Δεν ανοίγετε συνεδρία πριν καλέσετε ένα εργαλείο: κάθε αίτημα περιλαμβάνει την έκδοση πρωτοκόλλου και τις δυνατότητες του πελάτη, και ο πελάτης μπορεί πρώτα να καλέσει το `server/discover` για να μάθει τι υποστηρίζει ένας διακομιστής. Οι εφαρμογές μπορούν και πάλι να διατηρούν τη δική τους κατάσταση· το MCP απλώς δεν απαιτεί να τη μεταφέρει το πρωτόκολλο. Τα μαθήματα που διατηρούν σκόπιμα παλαιότερη συμπεριφορά τη χαρακτηρίζουν ως παλαιού τύπου.

## Τρέχουσα κατάσταση

Στις 4 Δεκεμβρίου 2026, τα μαθήματα και τα δείγματα πρώτου μέρους στις ενότητες 00-12 στοχεύουν στο MCP `2026-07-28`. Οι εξωτερικοί διακομιστές, κεντρικοί υπολογιστές και πάροχοι που αναφέρονται στα μαθήματα ενδέχεται να υποστηρίζουν άλλες αναθεωρήσεις.

- **Αυτοματοποιημένοι έλεγχοι:** Η [ροή εργασίας επικύρωσης δειγμάτων](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([ορισμού](../../.github/workflows/samples-ci.yml)) ολοκλήρωσε επιτυχώς 60 εργασίες στις `main` στη δέσμευση `7977ad14`· παραλείφθηκε μία εργασία υπό προϋποθέσεις. Περιλαμβάνει Rust, Java, JavaScript και TypeScript, .NET και Python. Ορισμένες εργασίες είναι κοινόχρηστες σουίτες δοκιμών που καλύπτουν πολλά δείγματα. Οι μεταγενέστερες αλλαγές επικυρώνονται στα δικά τους αιτήματα έλξης.
- **Τι δεν αποδεικνύουν οι έλεγχοι:** Εκτελούν εκτός σύνδεσης δοκιμές δημιουργίας και ελέγχους. Δεν εκτελούν κάθε απόσπασμα κώδικα των μαθημάτων και δεν δοκιμάζουν ζωντανά μοντέλα ή παρόχους cloud, ροές σύνδεσης ή γραφικά εργαλεία. Ελέγξτε τις προϋποθέσεις κάθε μαθήματος για βήματα που απαιτούν δικούς σας λογαριασμούς ή πόρους.
- **Λεπτομέρειες και ιστορικό:** Το [αρχείο αλλαγών](./changelog.md) καταγράφει τις αλλαγές του προγράμματος σπουδών ανά ημερομηνία. Η [αναφορά αποκατάστασης](./REMEDIATION_REPORT.md) καταγράφει το πεδίο επαλήθευσης και τις εναπομένουσες ελλείψεις, ενώ η [αναφορά ελέγχου](./AUDIT_REPORT.md) είναι η ιστορική βάση αναφοράς της 2ας Δεκεμβρίου.
- **Μεταφράσεις:** Μόνο τα αγγλικά αρχεία ενημερώνονται χειροκίνητα. Τα μεταφρασμένα αντίγραφα δημιουργούνται αυτόματα και ενδέχεται να μην περιλαμβάνουν πρόσφατες αλλαγές στα αγγλικά.

## Η μαθησιακή σας διαδρομή

Ακολουθήστε αυτά τα στάδια με τη σειρά ή χρησιμοποιήστε τον πίνακα προγράμματος σπουδών για να επιλέξετε θέμα.

1. **Κατανόηση:** Ξεκινήστε με την [εισαγωγή](./00-Introduction/README.md) και τις [βασικές έννοιες](./01-CoreConcepts/README.md).
2. **Δημιουργία:** Δημιουργήστε έναν [πρώτο διακομιστή](./03-GettingStarted/01-first-server/README.md), [πελάτη](./03-GettingStarted/02-client/README.md), και [πελάτη LLM](./03-GettingStarted/03-llm-client/README.md). Έπειτα εξερευνήστε το [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md), και το [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). Προαιρετικά, δοκιμάστε το [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) και άλλους [κεντρικούς υπολογιστές MCP](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Ασφάλεια:** Μελετήστε την [ασφάλεια](./02-Security/README.md), [απλή εξουσιοδότηση](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md), και το [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Εφαρμογή:** Εξερευνήστε τις [δοκιμές](./03-GettingStarted/08-testing/README.md), [ανάπτυξη](./03-GettingStarted/09-deployment/README.md), [πρακτική υλοποίηση](./04-PracticalImplementation/README.md), [βέλτιστες πρακτικές](./08-BestPractices/README.md), και [μελέτες περιπτώσεων](./09-CaseStudy/README.md).
5. **Περαιτέρω εξερεύνηση:** Επιλέξτε από τα υπόλοιπα [προηγμένα θέματα](./05-AdvancedTopics/README.md), [συνεισφορές της κοινότητας](./06-CommunityContributions/README.md), [μαθήματα πρώιμης υιοθέτησης](./07-LessonsfromEarlyAdoption/README.md), [εργαστήριο](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [εργαστήρια βάσεων δεδομένων](./11-MCPServerHandsOnLabs/README.md), και [εργαλεία](./12-tooling/README.md). Προαιρετικά, εξερευνήστε την [προηγμένη χρήση διακομιστών](./03-GettingStarted/10-advanced/README.md), [πρόκληση elicitation MRTR](./05-AdvancedTopics/mcp-protocol-features/README.md), και τις [εφαρμογές MCP](./03-GettingStarted/15-mcp-apps/README.md).

## Πλήρες πρόγραμμα σπουδών

Οι χρόνοι είναι κατά προσέγγιση εκτιμήσεις προγραμματισμού, όχι μετρημένες διάρκειες, και δεν περιλαμβάνουν εγκατάσταση, λήψεις και παροχή πόρων cloud. Οι δείκτες είναι για πλοήγηση, όχι πρόσθετα μαθήματα με εκτιμώμενη διάρκεια. **Αρχάριοι** δεν απαιτείται εμπειρία MCP· το **ενδιάμεσο επίπεδο** προϋποθέτει ότι μπορείτε να δημιουργήσετε ένα τοπικό εργαλείο· το **προχωρημένο επίπεδο** προϋποθέτει ότι μπορείτε να ασφαλίσετε και να δοκιμάσετε ένα. Κάθε μάθημα μέσω συνδέσμου αναφέρει τις δικές του προϋποθέσεις.

| Ενότητα | Θέμα | Περιγραφή | Σύνδεσμος | Επίπεδο | Εκτιμώμενος χρόνος |
|--------|-------|-------------|------|-------|----------------|
| 00 | Εισαγωγή στο MCP | Επισκόπηση του Πρωτοκόλλου περιβάλλοντος μοντέλου και της σημασίας του στις διοχετεύσεις ΤΝ | [Μάθετε περισσότερα](./00-Introduction/README.md) | Αρχάριοι | 20–40 λεπτά |
| 0.1 | Γλωσσάρι MCP | Ορισμοί σε απλή γλώσσα για κεντρικούς υπολογιστές, πελάτες, διακομιστές, εντοπισμό, εξουσιοδότηση και άλλους βασικούς όρους | [Γλωσσάρι](./00-Introduction/glossary.md) | Αρχάριοι | Αναφορά |
| 01 | Επεξήγηση βασικών εννοιών | Αναλυτική διερεύνηση των βασικών εννοιών του MCP | [Μάθετε περισσότερα](./01-CoreConcepts/README.md) | Αρχάριοι | 20–40 λεπτά |
| 1.1 | Τι άλλαξε στο MCP (2026-07-28) | Πρωτόκολλο χωρίς κατάσταση, πλαίσιο επεκτάσεων και αποσύρσεις δυνατοτήτων στην τρέχουσα προδιαγραφή | [Οδηγός](./01-CoreConcepts/mcp-2026-07-28.md) | Αρχάριοι | 20–40 λεπτά |
| 02 | Ασφάλεια στο MCP | Απειλές ασφαλείας και βέλτιστες πρακτικές· οι λίστες ελέγχου για επιχειρήσεις είναι προαιρετικές | [Μάθετε περισσότερα](./02-Security/README.md) | Αρχάριοι | 20–40 λεπτά |
| 2.1 | Εξουσιοδότηση CIMD και DCR | Συγκρίνετε την προτιμώμενη εγγραφή CIMD με την εφεδρική επιλογή DCR που έχει καταργηθεί, χρησιμοποιώντας έναν προστατευμένο διακομιστή MCP | [Δείγμα](./02-Security/samples/cimd-dcr-auth/README.md) | Προχωρημένοι | 60–120 λεπτά |
| 03 | Ξεκινώντας με το MCP | Ρύθμιση περιβάλλοντος, βασικοί διακομιστές/πελάτες, ενσωμάτωση | [Μάθετε περισσότερα](./03-GettingStarted/README.md) | Αρχάριοι | Πλοήγηση |
| 3.1 | Πρώτος διακομιστής | Δημιουργήστε τον πρώτο σας διακομιστή MCP | [Οδηγός](./03-GettingStarted/01-first-server/README.md) | Αρχάριοι | 45–90 λεπτά |
| 3.2 | Πρώτος πελάτης | Αναπτύξτε έναν βασικό πελάτη MCP | [Οδηγός](./03-GettingStarted/02-client/README.md) | Αρχάριοι | 45–90 λεπτά |
| 3.3 | Πελάτης με LLM | Ενσωματώστε μεγάλα γλωσσικά μοντέλα | [Οδηγός](./03-GettingStarted/03-llm-client/README.md) | Αρχάριοι | 45–90 λεπτά |
| 3.4 | Ενσωμάτωση με το VS Code | Χρησιμοποιήστε διακομιστές MCP στο VS Code | [Οδηγός](./03-GettingStarted/04-vscode/README.md) | Αρχάριοι | 45–90 λεπτά |
| 3.5 | Διακομιστής stdio | Δημιουργήστε διακομιστές με μεταφορά stdio | [Οδηγός](./03-GettingStarted/05-stdio-server/README.md) | Αρχάριοι | 45–90 λεπτά |
| 3.6 | Ροή HTTP | Υλοποιήστε ροή HTTP στο MCP | [Οδηγός](./03-GettingStarted/06-http-streaming/README.md) | Αρχάριοι | 45–90 λεπτά |
| 3.7 | Microsoft Foundry Toolkit | Χρησιμοποιήστε το Microsoft Foundry Toolkit με το MCP | [Οδηγός](./03-GettingStarted/07-aitk/README.md) | Αρχάριοι | 45–90 λεπτά |
| 3.8 | Δοκιμές | Δοκιμάστε την υλοποίηση του διακομιστή MCP σας | [Οδηγός](./03-GettingStarted/08-testing/README.md) | Ενδιάμεσοι | 45–90 λεπτά |
| 3.9 | Ανάπτυξη | Αναπτύξτε διακομιστές MCP σε περιβάλλον παραγωγής | [Οδηγός](./03-GettingStarted/09-deployment/README.md) | Ενδιάμεσοι | 60–120 λεπτά |
| 3.10 | Προηγμένη χρήση διακομιστών | Χρησιμοποιήστε προηγμένους διακομιστές για προηγμένες δυνατότητες και βελτιωμένη αρχιτεκτονική | [Οδηγός](./03-GettingStarted/10-advanced/README.md) | Προχωρημένοι | 60–120 λεπτά |
| 3.11 | Απλή εξουσιοδότηση | Κεφάλαιο που παρουσιάζει την εξουσιοδότηση από την αρχή και το RBAC | [Οδηγός](./03-GettingStarted/11-simple-auth/README.md) | Ενδιάμεσοι | 60–120 λεπτά |
| 3.12 | Κεντρικοί υπολογιστές MCP | Ρυθμίστε το Claude Desktop, το Cursor, το Cline και άλλους κεντρικούς υπολογιστές MCP | [Οδηγός](./03-GettingStarted/12-mcp-hosts/README.md) | Αρχάριοι | 45–90 λεπτά |
| 3.13 | MCP Inspector | Εντοπίστε σφάλματα και δοκιμάστε διακομιστές MCP με το εργαλείο Inspector | [Οδηγός](./03-GettingStarted/13-mcp-inspector/README.md) | Αρχάριοι | 30–45 λεπτά |
| 3.14 | Ρωτήστε έναν χρήστη ή ένα μοντέλο (μετακινήθηκε) | Διατηρήθηκε για παλιούς σελιδοδείκτες: ρωτήστε έναν χρήστη στην ενότητα 3.18, ρωτήστε ένα μοντέλο στην 5.6 ή 3.3 | [Πού να συνεχίσετε](./03-GettingStarted/14-sampling/README.md) | Αναφορά | 5 λεπτά |
| 3.15 | Εφαρμογές MCP | Δημιουργήστε εφαρμογές MCP | [Οδηγός](./03-GettingStarted/15-mcp-apps/README.md) | Προχωρημένοι | 60–120 λεπτά |
| 3.16 | Τι είναι το Foundry Toolbox; | **Προαιρετικό – απαιτείται cloud.** Καταγράψτε τα εργαλεία σε ένα Microsoft Foundry toolbox με το MCP Inspector και την Python· απαιτούνται επί πληρωμή πόροι Azure (επί πληρωμή πόρους) | [Οδηγός](./03-GettingStarted/16-foundry-toolbox/README.md) | Ενδιάμεσοι | 30–45 λεπτά |
| 3.17 | Αιτήματα χωρίς κατάσταση και ρητά handles | Ανακάλυψη, μεταδεδομένα, καλάθια δεσμευμένα στον καλούντα και δύο αντίγραφα πίσω από δρομολόγηση round-robin· Python, TypeScript, C#, καθώς και μεταφορές του βασικού exchange για Java και Rust | [Οδηγός](./03-GettingStarted/17-stateless-core/README.md) | Μεσαίο | 45–60 λεπτά |
| 3.18 | Είσοδος χρήστη σε πολλαπλούς κύκλους | Elicitation, ρητή συγκατάθεση, προστατευμένη κατάσταση συνέχισης και ασφαλείς επαναλήψεις· η λειτουργία URL ζητά στοιχεία στο πρόγραμμα περιήγησης χωρίς να εκθέτει διαπιστευτήρια· Python, TypeScript, C#, καθώς και πρόγραμμα-πελάτης ισοτιμίας λειτουργίας URL σε Java | [Οδηγός](./03-GettingStarted/18-multi-round-trip/README.md) | Μεσαίο | 45–60 λεπτά |
| 3.19 | Συνδρομές και συμβάντα αλλαγών | Ακούστε για αλλαγές, επιβεβαιώστε τις, φιλτράρετε, εγγραφείτε ξανά μετά από διακοπή της ροής και εξαλείψτε διπλότυπα επαναλήψεων με ένα κλειδί λειτουργίας· Python | [Οδηγός](./03-GettingStarted/19-subscriptions/README.md) | Μεσαίο | 30–45 λεπτά |
| 3.20 | Μετεγκαταστήστε έναν ομότιμο Νοεμβρίου | Ελέγξτε παλιούς και νέους ομότιμους, κάντε εναλλακτική μετάβαση μόνο όταν επιτρέπεται και ποτέ σε περίπτωση σφάλματος εξουσιοδότησης, και αποδείξτε ποια αναθεώρηση εκτελέστηκε με ένα ίχνος wire· εργαστήριο Python με κάρτες μετεγκατάστασης για Python, TypeScript, C#, Java και Rust | [Οδηγός](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Για προχωρημένους | 60–75 λεπτά |
| 04 | Πρακτική υλοποίηση | SDK, εντοπισμός σφαλμάτων, δοκιμές, επαναχρησιμοποιήσιμα πρότυπα προτροπών | [Μάθετε περισσότερα](./04-PracticalImplementation/README.md) | Μεσαίο | 60–120 λεπτά |
| 4.1 | Σελιδοποίηση | Διαχειριστείτε μεγάλα σύνολα αποτελεσμάτων με σελιδοποίηση βάσει δρομέα | [Οδηγός](./04-PracticalImplementation/pagination/README.md) | Μεσαίο | 45–90 λεπτά |
| 4.2 | Προσωρινή αποθήκευση | Αποθηκεύστε προσωρινά έναν κατάλογο χωρίς να μοιράζεστε τα δεδομένα ενός μισθωτή: `ttlMs`, `cacheScope`, ιδιωτικές κρυφές μνήμες ανά πλαίσιο εξουσιοδότησης και ακύρωση κατά την αλλαγή | [Οδηγός](./04-PracticalImplementation/caching/README.md) | Μεσαίο | 30–45 λεπτά |
| 05 | Προχωρημένα θέματα στο MCP | Πολυτροπική AI, κλιμάκωση, εταιρική χρήση | [Μάθετε περισσότερα](./05-AdvancedTopics/README.md) | Για προχωρημένους | Πλοήγηση |
| 5.1 | Ενοποίηση με το Azure | Ενοποίηση MCP με το Azure | [Οδηγός](./05-AdvancedTopics/mcp-integration/README.md) | Για προχωρημένους | 60–120 λεπτά |
| 5.2 | Πολυτροπικότητα | Εργασία με πολλαπλές τροπικότητες | [Οδηγός](./05-AdvancedTopics/mcp-multi-modality/README.md) | Για προχωρημένους | 60–120 λεπτά |
| 5.3 | Επίδειξη OAuth2 | Υλοποίηση ελέγχου ταυτότητας OAuth2 | [Οδηγός](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Μεσαίο | 60–120 λεπτά |
| 5.4 | Ρητό περιβάλλον | Χρησιμοποιήστε ορίσματα, URI πόρων και handles που δημιουργούνται από τον διακομιστή· τα παλαιού τύπου Roots έχουν καταργηθεί στο MCP `2026-07-28` | [Οδηγός](./05-AdvancedTopics/mcp-root-contexts/README.md) | Για προχωρημένους | 60–120 λεπτά |
| 5.5 | Δρομολόγηση | Στρατηγικές δρομολόγησης MCP | [Οδηγός](./05-AdvancedTopics/mcp-routing/README.md) | Για προχωρημένους | 60–120 λεπτά |
| 5.6 | Άμεση κλήση μοντέλου | Δημιουργήστε περιεχόμενο απευθείας με έναν πάροχο μοντέλου, με όρια κόστους και ξεχωριστή συγκατάθεση· το παλαιού τύπου Sampling έχει καταργηθεί στο MCP `2026-07-28` | [Οδηγός](./05-AdvancedTopics/mcp-sampling/README.md) | Για προχωρημένους | 60–120 λεπτά |
| 5.7 | Κλιμάκωση | Κλιμακώστε τις υλοποιήσεις MCP | [Οδηγός](./05-AdvancedTopics/mcp-scaling/README.md) | Για προχωρημένους | 60–120 λεπτά |
| 5.8 | Ασφάλεια | Προχωρημένες ζητήματα ασφάλειας | [Οδηγός](./05-AdvancedTopics/mcp-security/README.md) | Για προχωρημένους | 60–120 λεπτά |
| 5.9 | Αναζήτηση στον ιστό | Υλοποίηση δυνατοτήτων αναζήτησης στον ιστό | [Οδηγός](./05-AdvancedTopics/web-search-mcp/README.md) | Για προχωρημένους | 60–120 λεπτά |
| 5.10 | Ροή δεδομένων σε πραγματικό χρόνο | Δημιουργία λειτουργιών ροής δεδομένων σε πραγματικό χρόνο | [Οδηγός](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Για προχωρημένους | 60–120 λεπτά |
| 5.11 | Αναζήτηση σε πραγματικό χρόνο | Υλοποίηση αναζήτησης σε πραγματικό χρόνο | [Οδηγός](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Για προχωρημένους | 60–120 λεπτά |
| 5.12 | Έλεγχος ταυτότητας Entra ID | Έλεγχος ταυτότητας με Microsoft Entra ID | [Οδηγός](./05-AdvancedTopics/mcp-security-entra/README.md) | Μεσαίο | 60–120 λεπτά |
| 5.13 | Ενοποίηση με το Foundry | Ενοποίηση με το Microsoft Foundry | [Οδηγός](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Για προχωρημένους | 60–120 λεπτά |
| 5.14 | Μηχανική περιβάλλοντος | Τεχνικές για αποτελεσματική μηχανική περιβάλλοντος | [Οδηγός](./05-AdvancedTopics/mcp-contextengineering/README.md) | Για προχωρημένους | 60–120 λεπτά |
| 5.15 | Προσαρμοσμένη μεταφορά MCP | Υλοποιήσεις προσαρμοσμένων μεταφορών | [Οδηγός](./05-AdvancedTopics/mcp-transport/README.md) | Για προχωρημένους | 60–120 λεπτά |
| 5.16 | Λειτουργίες πρωτοκόλλου | Ειδοποιήσεις προόδου, ακύρωση, πρότυπα πόρων | [Οδηγός](./05-AdvancedTopics/mcp-protocol-features/README.md) | Για προχωρημένους | 60–120 λεπτά |
| 5.17 | Αντιπαραθετικός συλλογισμός πολλών πρακτόρων | Δύο πράκτορες επιχειρηματολογούν υπέρ αντίθετων πλευρών χρησιμοποιώντας κοινά εργαλεία MCP και αξιολογούνται από έναν πράκτορα-κριτή | [Οδηγός](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Για προχωρημένους | 60–120 λεπτά |
| 5.18 | Φιλοξενούμενος πράκτορας με Foundry Toolbox | **Προαιρετικό – απαιτείται cloud.** Φιλοξενούμενος πράκτορας Python ή .NET που χρησιμοποιεί ένα Foundry toolbox, με έλεγχο έγκρισης από την πλευρά του καλούντος, σταθερή έκδοση και αναζήτηση εργαλείων· απαιτείται Azure (επί πληρωμή πόροι) | [Οδηγός](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Για προχωρημένους | 60–90 λεπτά |
| 5.19 | Επεκτάσεις beta | **Επιλογή.** Συγκρίνετε τα Skills, τις Server Cards και τα Events ανά στάδιο κύκλου ζωής· εκτελέστε ένα τοπικό fixture Events σε λειτουργία polling | [Οδηγός](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Για προχωρημένους | 45–60 λεπτά |
| 5.20 | Επέκταση Tasks | Επιστρέψτε μια εργασία, όχι μια υπόσχεση: δηλώστε συμμετοχή, κάντε polling, δώστε είσοδο, ακυρώστε και συνεχίστε μετά από επανεκκίνηση (Επέκταση beta)· Python, C# | [Οδηγός](./05-AdvancedTopics/mcp-tasks/README.md) | Για προχωρημένους | 60–75 λεπτά |
| 5.21 | Πολιτική πύλης | Εξουσιοδοτήστε το αίτημα που πράγματι προωθεί μια πύλη: ελέγξτε τη δρομολόγηση και τις `Mcp-Param-*` κεφαλίδες σε σχέση με το σώμα, εξουσιοδοτήστε βάσει του διακριτικού, αναβαθμίστε τα scopes, μεταδώστε το πλαίσιο ιχνηλάτησης W3C και επαναλάβετε με ασφάλεια τις χαμένες εγγραφές· Python, TypeScript· προαιρετική πολιτική APIM | [Οδηγός](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Για προχωρημένους | 75–90 λεπτά |
| 5.22 | Εταιρικός έλεγχος ταυτότητας (επιλογή) | Ποιος εξέδωσε αυτό το διακριτικό και για ποιον; Συγκρίνετε την ανάθεση χρήστη, τα διαπιστευτήρια προγράμματος-πελάτη (M2M) και την ανταλλαγή Enterprise-Managed Authorization ID-JAG ανά εκδότη και κοινό, μόνο με τοπικούς εκδότες· Python, TypeScript | [Οδηγός](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Για προχωρημένους | 60–90 λεπτά |
| 06 | Συνεισφορές της κοινότητας | Πώς να συνεισφέρετε στο οικοσύστημα MCP | [Οδηγός](./06-CommunityContributions/README.md) | Μεσαίο | 20–40 λεπτά |
| 6.1 | Η ανακάλυψη δεν ισοδυναμεί με εμπιστοσύνη | Επικυρώστε μια καταχώριση μητρώου, ορίστε σταθερές εκδόσεις για τους ορισμούς εργαλείων και διατηρήστε την ανακάλυψη ξεχωριστά από τα δικαιώματα | [Οδηγός](./06-CommunityContributions/discover-vs-trust/README.md) | Μεσαίο | 45–60 λεπτά |
| 07 | Εμπειρίες από την πρώιμη υιοθέτηση | Ιστορίες υλοποίησης από τον πραγματικό κόσμο | [Οδηγός](./07-LessonsfromEarlyAdoption/README.md) | Μεσαίο | 20–40 λεπτά |
| 7.1 | Διακομιστές MCP της Microsoft | Εξερευνήστε παραδείγματα διακομιστών MCP της Microsoft | [Οδηγός](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Μεσαίο | 20–40 λεπτά |
| 08 | Βέλτιστες πρακτικές για το MCP | Απόδοση, ανοχή σε σφάλματα, ανθεκτικότητα | [Οδηγός](./08-BestPractices/README.md) | Μεσαίο | 20–40 λεπτά |
| 8.1 | Sidecar αξιοπιστίας | Εξερευνήστε μοτίβα αξιοπιστίας | [Οδηγός](./08-BestPractices/reliability-sidecars/README.md) | Μεσαίο | 60–120 λεπτά |
| 8.2 | Σχεδιασμός εργαλείων | Σχεδιάστε εργαλεία που μπορεί να επιλέξει ένα μοντέλο και να εμπιστευτεί ένα πρόγραμμα-πελάτης: δομημένα αποτελέσματα, όρια σχήματος, ορισμοί με σταθερές εκδόσεις | [Οδηγός](./08-BestPractices/tool-design/README.md) | Μεσαίο | 60–90 λεπτά |
| 09 | Μελέτες περιπτώσεων MCP | Παραδείγματα πρακτικής υλοποίησης | [Οδηγός](./09-CaseStudy/README.md) | Μεσαίο | 20–40 λεπτά |
| 9.1 | Μελέτη περίπτωσης MCP για τεκμηρίωση | Εξερευνήστε ένα σενάριο διακομιστή τεκμηρίωσης | [Οδηγός](./09-CaseStudy/docs-mcp/README.md) | Μεσαίο | 45–90 λεπτά |
| 10 | Πρακτικό εργαστήριο | Δημιουργία διακομιστή MCP με το Microsoft Foundry Toolkit | [Εργαστήριο](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Μεσαίο | Πλοήγηση |
| 10.1 | Μοντέλα και πράκτορες | Εξερευνήστε μοντέλα και πράκτορες | [Εργαστήριο 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Μεσαίο | 45–90 λεπτά |
| 10.2 | Πράκτορας προγράμματος περιήγησης | Συνδέστε έναν πράκτορα προγράμματος περιήγησης | [Εργαστήριο 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Μεσαίο | 45–90 λεπτά |
| 10.3 | Διακομιστής καιρού | Δημιουργήστε έναν διακομιστή καιρού | [Εργαστήριο 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Μεσαίο | 45–90 λεπτά |
| 10.4 | Ροή εργασίας ανάπτυξης | Αυτοματοποιήστε μια ροή εργασίας Git και επεξεργαστή | [Εργαστήριο 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Μεσαίο | 45–90 λεπτά |
| 11 | Ενοποίηση διακομιστή MCP με βάση δεδομένων | Ολοκληρωμένη μαθησιακή διαδρομή 13 πρακτικών εργαστηρίων για ενοποίηση με PostgreSQL | [Εργαστήρια](./11-MCPServerHandsOnLabs/README.md) | Για προχωρημένους | Πλοήγηση |
| 11.1 | Εισαγωγή | Επισκόπηση του MCP με ενοποίηση βάσης δεδομένων και περίπτωση χρήσης αναλυτικών στοιχείων λιανικής | [Εργαστήριο 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Για προχωρημένους | 45–90 λεπτά το καθένα |
| 11.2 | Βασική αρχιτεκτονική | Κατανόηση της αρχιτεκτονικής διακομιστή MCP, των επιπέδων βάσης δεδομένων και των μοτίβων ασφάλειας | [Εργαστήριο 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Για προχωρημένους | 45–90 λεπτά το καθένα |
| 11.3 | Ασφάλεια και πολυμίσθωση | Ασφάλεια σε επίπεδο γραμμής, έλεγχος ταυτότητας και πρόσβαση σε δεδομένα πολλών μισθωτών | [Εργαστήριο 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Για προχωρημένους | 45–90 λεπτά το καθένα |
| 11.4 | Ρύθμιση περιβάλλοντος | Ρύθμιση περιβάλλοντος ανάπτυξης, Docker και πόρων Azure | [Εργαστήριο 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Για προχωρημένους | 45–90 λεπτά το καθένα |
| 11.5 | Σχεδιασμός βάσης δεδομένων | Ρύθμιση PostgreSQL, σχεδιασμός σχήματος λιανικής και δείγματα δεδομένων | [Εργαστήριο 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Για προχωρημένους | 45–90 λεπτά το καθένα |
| 11.6 | Υλοποίηση διακομιστή MCP | Δημιουργία διακομιστή με ενοποίηση βάσης δεδομένων | [Εργαστήριο 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Για προχωρημένους | 45–90 λεπτά το καθένα |
| 11.7 | Ανάπτυξη εργαλείων | Δημιουργία εργαλείων ερωτημάτων βάσης δεδομένων και ενδοσκόπησης σχήματος | [Εργαστήριο 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Για προχωρημένους | 45–90 λεπτά το καθένα |
| 11.8 | Σημασιολογική αναζήτηση | Υλοποίηση ενσωματώσεων διανυσμάτων με Azure OpenAI και pgvector | [Εργαστήριο 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Για προχωρημένους | 45–90 λεπτά το καθένα |
| 11.9 | Δοκιμές και εντοπισμός σφαλμάτων | Στρατηγικές δοκιμών, εργαλεία εντοπισμού σφαλμάτων και προσεγγίσεις επικύρωσης | [Εργαστήριο 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Για προχωρημένους | 45–90 λεπτά το καθένα |
| 11.10 | Ενοποίηση με το VS Code | Ρύθμιση της ενοποίησης MCP του VS Code και χρήση του AI Chat | [Εργαστήριο 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Για προχωρημένους | 45–90 λεπτά το καθένα |
| 11.11 | Στρατηγικές ανάπτυξης | Ανάπτυξη Docker, Azure Container Apps και ζητήματα κλιμάκωσης | [Εργαστήριο 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Για προχωρημένους | 45–90 λεπτά το καθένα |
| 11.11a | Δύο πραγματικά αντίγραφα | **Επιλογή.** Εκτελέστε την ίδια κλήση σε δύο διεργασίες αντιγράφων με κοινό χώρο αποθήκευσης, επανεκκινήστε τη μία, επαναλάβετε με ασφάλεια και συσχετίστε τα ίχνη· προαιρετικό πρότυπο Azure με ανώτατο όριο προϋπολογισμού | [Οδηγός](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Για προχωρημένους | 45–60 λεπτά |
| 11.12 | Παρακολούθηση | Application Insights, καταγραφή συμβάντων, παρακολούθηση απόδοσης | [Εργαστήριο 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Για προχωρημένους | 45–90 λεπτά το καθένα |
| 11.13 | Βέλτιστες πρακτικές | Βελτιστοποίηση απόδοσης, ενίσχυση ασφάλειας και συμβουλές για παραγωγικά περιβάλλοντα | [Εργαστήριο 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Για προχωρημένους | 45–90 λεπτά το καθένα |
| 12 | Εργαλεία | Συνδέστε διακομιστές MCP με εφαρμογές υποδοχής | [Οδηγός](./12-tooling/README.md) | Μεσαίο | 20–40 λεπτά |
| 12.1 | Εφαρμογή Copilot | Χρησιμοποιήστε διακομιστές MCP στην εφαρμογή Copilot | [Οδηγός](./12-tooling/01-copilot-app/README.md) | Μεσαίο | 45–90 λεπτά |

## Έργα δείγματος κώδικα

Επιλέξτε ένα δείγμα αριθμομηχανής για να ξεκινήσετε και, στη συνέχεια, εξερευνήστε τις πρακτικές υλοποιήσεις.

### Βασικά δείγματα αριθμομηχανής MCP

| Γλώσσα | Περιγραφή | Σύνδεσμος |
|----------|-------------|------|
| C# | Παράδειγμα διακομιστή MCP | [Προβολή κώδικα](./03-GettingStarted/samples/csharp/README.md) |
| Java | Αριθμομηχανή MCP | [Προβολή κώδικα](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | Επίδειξη MCP | [Προβολή κώδικα](./03-GettingStarted/samples/javascript/README.md) |
| Python | Διακομιστής MCP | [Προβολή κώδικα](./03-GettingStarted/samples/python/README.md) |
| TypeScript | Παράδειγμα MCP | [Προβολή κώδικα](./03-GettingStarted/samples/typescript/README.md) |
| Rust | Παράδειγμα MCP | [Προβολή κώδικα](./03-GettingStarted/samples/rust/README.md) |

### Προηγμένες υλοποιήσεις MCP

| Γλώσσα | Περιγραφή | Σύνδεσμος |
|----------|-------------|------|
| C# | Προηγμένο δείγμα | [Προβολή κώδικα](./04-PracticalImplementation/samples/csharp/README.md) |
| Java με Spring | Παράδειγμα εφαρμογής κοντέινερ | [Προβολή κώδικα](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Προηγμένο δείγμα | [Προβολή κώδικα](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Σύνθετη υλοποίηση | [Προβολή κώδικα](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Δείγμα κοντέινερ | [Προβολή κώδικα](./04-PracticalImplementation/samples/typescript/README.md) |

## Βασικές γνώσεις

Το MCP είναι ένα πρωτόκολλο: ένα κοινό σύνολο κανόνων για την ανταλλαγή πληροφοριών. Ένας **κεντρικός υπολογιστής** είναι μια εφαρμογή που διαχειρίζεται τις αλληλεπιδράσεις με ένα μοντέλο και δημιουργεί έναν **πελάτη** για κάθε διακομιστή MCP **διακομιστή** με τον οποίο συνδέεται. Κάθε πελάτης επικοινωνεί με έναν μόνο διακομιστή. Οι διακομιστές παρέχουν δυνατότητες, όπως εργαλεία, πόρους και προτροπές. Το ίδιο το μοντέλο δεν είναι ο πελάτης MCP.

## Βοήθεια και πόροι

- Χρησιμοποιήστε τον [οδηγό μελέτης](./study_guide.md) για έναν οπτικό χάρτη και προτεινόμενες διαδρομές μάθησης, το [γλωσσάρι](./00-Introduction/glossary.md) για άγνωστους όρους και το [αρχείο αλλαγών](./changelog.md) για ενημερώσεις του προγράμματος σπουδών.
- Εγγραφείτε στο [Discord του Microsoft Foundry](https://discord.gg/nTYy5BXMWG) για να συζητήσετε για το MCP ή επισκεφθείτε το [Φόρουμ προγραμματιστών Microsoft Foundry](https://aka.ms/foundry/forum) για σχόλια σχετικά με το προϊόν και αναφορά σφαλμάτων.
- Εξερευνήστε την [τεκμηρίωση MCP](https://modelcontextprotocol.io/) και την [κοινότητα MCP](https://modelcontextprotocol.io/community/communication).

### Υποστήριξη πολλών γλωσσών

#### Μεταφράσεις που συντηρούνται με το [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Αραβικά](../ar/README.md) | [Βεγγαλικά](../bn/README.md) | [Βουλγαρικά](../bg/README.md) | [Βιρμανικά (Μιανμάρ)](../my/README.md) | [Κινεζικά (Απλοποιημένα)](../zh-CN/README.md) | [Κινεζικά (Παραδοσιακά, Χονγκ Κονγκ)](../zh-HK/README.md) | [Κινεζικά (Παραδοσιακά, Μακάο)](../zh-MO/README.md) | [Κινεζικά (Παραδοσιακά, Ταϊβάν)](../zh-TW/README.md) | [Κροατικά](../hr/README.md) | [Τσεχικά](../cs/README.md) | [Δανικά](../da/README.md) | [Ολλανδικά](../nl/README.md) | [Εσθονικά](../et/README.md) | [Φινλανδικά](../fi/README.md) | [Γαλλικά](../fr/README.md) | [Γερμανικά](../de/README.md) | [Ελληνικά](./README.md) | [Εβραϊκά](../he/README.md) | [Χίντι](../hi/README.md) | [Ουγγρικά](../hu/README.md) | [Ινδονησιακά](../id/README.md) | [Ιταλικά](../it/README.md) | [Ιαπωνικά](../ja/README.md) | [Κανάντα](../kn/README.md) | [Χμερ](../km/README.md) | [Κορεατικά](../ko/README.md) | [Λιθουανικά](../lt/README.md) | [Μαλαισιανά](../ms/README.md) | [Μαλαγιαλάμ](../ml/README.md) | [Μαράθι](../mr/README.md) | [Νεπαλικά](../ne/README.md) | [Νιγηριανά πίντζιν](../pcm/README.md) | [Νορβηγικά](../no/README.md) | [Περσικά (Φαρσί)](../fa/README.md) | [Πολωνικά](../pl/README.md) | [Πορτογαλικά (Βραζιλία)](../pt-BR/README.md) | [Πορτογαλικά (Πορτογαλία)](../pt-PT/README.md) | [Παντζάμπι (Γκουρμουκί)](../pa/README.md) | [Ρουμανικά](../ro/README.md) | [Ρωσικά](../ru/README.md) | [Σερβικά (Κυριλλικό)](../sr/README.md) | [Σλοβακικά](../sk/README.md) | [Σλοβενικά](../sl/README.md) | [Ισπανικά](../es/README.md) | [Σουαχίλι](../sw/README.md) | [Σουηδικά](../sv/README.md) | [Ταγκαλόγκ (Φιλιππινέζικα)](../tl/README.md) | [Ταμίλ](../ta/README.md) | [Τελούγκου](../te/README.md) | [Ταϊλανδικά](../th/README.md) | [Τουρκικά](../tr/README.md) | [Ουκρανικά](../uk/README.md) | [Ούρντου](../ur/README.md) | [Βιετναμικά](../vi/README.md)

> **Προτιμάτε να κλωνοποιήσετε το αποθετήριο τοπικά;?**
>
> Αυτό το αποθετήριο περιλαμβάνει μεταφράσεις σε περισσότερες από 50 γλώσσες, γεγονός που αυξάνει σημαντικά το μέγεθος λήψης. Για να κλωνοποιήσετε το αποθετήριο χωρίς τις μεταφράσεις, χρησιμοποιήστε μερικό checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Έτσι θα έχετε όλα όσα χρειάζεστε για να ολοκληρώσετε το μάθημα, με πολύ ταχύτερη λήψη.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Συνεισφορά στην κοινότητα μάθησης

Αυτό το πρόγραμμα σπουδών γίνεται καλύτερο χάρη στις συνεισφορές μαθητών όπως εσείς! Είτε διορθώνετε ένα τυπογραφικό λάθος, προτείνετε μια σαφέστερη εξήγηση είτε προσθέτετε ένα νέο παράδειγμα, οι συνεισφορές σας βοηθούν άλλους αρχάριους να πετύχουν.

Ευχαριστούμε τον Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) για τη συνεισφορά δειγμάτων κώδικα.

Η διαδικασία συνεισφοράς έχει σχεδιαστεί ώστε να είναι φιλόξενη και υποστηρικτική. Για τις περισσότερες συνεισφορές απαιτείται μια Συμφωνία Άδειας Συνεισφέροντος (CLA), αλλά τα αυτοματοποιημένα εργαλεία θα σας καθοδηγήσουν ομαλά στη διαδικασία.

## 📜 Μάθηση ανοιχτού κώδικα

Ολόκληρο αυτό το πρόγραμμα σπουδών διατίθεται με την άδεια MIT [ΑΔΕΙΑ](../../LICENSE), πράγμα που σημαίνει ότι μπορείτε να το χρησιμοποιείτε, να το τροποποιείτε και να το κοινοποιείτε ελεύθερα. Αυτό υποστηρίζει την αποστολή μας να κάνουμε τη γνώση γύρω από το MCP προσβάσιμη σε προγραμματιστές παντού.
## 🤝 Οδηγίες συνεισφοράς

Αυτό το έργο καλωσορίζει συνεισφορές και προτάσεις. Για τις περισσότερες συνεισφορές απαιτείται να συμφωνήσετε με μια
Συμφωνία Άδειας Συνεισφέροντος (CLA) δηλώνοντας ότι έχετε το δικαίωμα να μας παραχωρήσετε και πράγματι μας παραχωρείτε
τα δικαιώματα χρήσης της συνεισφοράς σας. Για λεπτομέρειες, επισκεφθείτε <https://cla.opensource.microsoft.com>.

Όταν υποβάλετε ένα αίτημα έλξης, ένα bot CLA θα καθορίσει αυτόματα αν χρειάζεται να υποβάλετε
μια CLA και θα επισημάνει κατάλληλα το αίτημα έλξης (π.χ. έλεγχος κατάστασης, σχόλιο). Απλώς ακολουθήστε τις οδηγίες
που θα σας δώσει το bot. Θα χρειαστεί να το κάνετε μόνο μία φορά για όλα τα αποθετήρια που χρησιμοποιούν τη CLA μας.

Αυτό το έργο έχει υιοθετήσει τον [Κώδικα Δεοντολογίας Ανοιχτού Κώδικα της Microsoft](https://opensource.microsoft.com/codeofconduct/).
Για περισσότερες πληροφορίες, δείτε τις [Συνήθεις ερωτήσεις για τον Κώδικα Δεοντολογίας](https://opensource.microsoft.com/codeofconduct/faq/) ή
επικοινωνήστε με [opencode@microsoft.com](mailto:opencode@microsoft.com) για οποιεσδήποτε άλλες ερωτήσεις ή σχόλια.

---

*Είστε έτοιμοι να ξεκινήσετε το ταξίδι σας στο MCP; Ξεκινήστε με την [Ενότητα 00 - Εισαγωγή στο MCP](./00-Introduction/README.md) και κάντε τα πρώτα σας βήματα στον κόσμο της ανάπτυξης με το Model Context Protocol!*



## 🎒 Άλλα μαθήματα
Η ομάδα μας δημιουργεί και άλλα μαθήματα! Δείτε:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j για αρχάριους](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js για αρχάριους](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain για αρχάριους](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Πράκτορες
[![AZD για αρχάριους](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI για αρχάριους](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP για αρχάριους](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Πράκτορες AI για αρχάριους](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Σειρά Παραγωγικής AI
[![Παραγωγική AI για αρχάριους](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Παραγωγική AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Παραγωγική AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Παραγωγική AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Βασική μάθηση
[![Μηχανική μάθηση για αρχάριους](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Επιστήμη δεδομένων για αρχάριους](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI για αρχάριους](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Κυβερνοασφάλεια για αρχάριους](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Ανάπτυξη ιστού για αρχάριους](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT για αρχάριους](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Ανάπτυξη XR για αρχάριους](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Σειρά Copilot
[![Copilot για προγραμματισμό με τη βοήθεια AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot για C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Περιπέτεια με το Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->