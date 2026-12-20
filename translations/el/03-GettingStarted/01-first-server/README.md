# Ξεκινώντας με το MCP

Αυτό το μάθημα αφορά την [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Επίπεδο:** Αρχάριοι. **Εκτιμώμενος χρόνος:** 45–90 λεπτά, χωρίς τον χρόνο εγκατάστασης.
**Προαπαιτούμενα:** [Βασικές έννοιες](../../01-CoreConcepts/README.md) και βασικό
προγραμματισμό στη γλώσσα της επιλογής σας.

**Διαδρομή:** [Προηγούμενο: Βασικές έννοιες](../../01-CoreConcepts/README.md) |
[Επόμενο: Δημιουργία πελάτη](../02-client/README.md).

Καλώς ήρθατε στα πρώτα σας βήματα με το Model Context Protocol (MCP)! Είτε είστε καινούργιοι στο MCP είτε θέλετε να εμβαθύνετε τις γνώσεις σας, αυτός ο οδηγός θα σας καθοδηγήσει στη βασική διαδικασία εγκατάστασης και ανάπτυξης. Θα ανακαλύψετε πώς το MCP επιτρέπει την απρόσκοπτη ενσωμάτωση μοντέλων AI με εφαρμογές και θα μάθετε πώς να προετοιμάσετε γρήγορα το περιβάλλον σας για τη δημιουργία και τη δοκιμή λύσεων που αξιοποιούν το MCP.

> Συνοπτικά: Αν δημιουργείτε εφαρμογές AI, γνωρίζετε ότι μπορείτε να προσθέσετε εργαλεία και άλλους πόρους στο LLM σας (μεγάλο γλωσσικό μοντέλο), ώστε να κάνετε το LLM πιο ενημερωμένο. Ωστόσο, αν τοποθετήσετε αυτά τα εργαλεία και τους πόρους σε έναν διακομιστή, οι δυνατότητες της εφαρμογής και του διακομιστή μπορούν να χρησιμοποιηθούν από οποιονδήποτε πελάτη/χωρίς LLM.

## Επισκόπηση

Αυτό το μάθημα σάς καθοδηγεί στη δημιουργία και τη δοκιμή ενός βασικού διακομιστή MCP. Το
επόμενο μάθημα παρουσιάζει έναν πελάτη που συνδέεται με αυτόν.

Το Model Context Protocol (MCP) είναι ένα ανοικτό πρωτόκολλο που τυποποιεί τον τρόπο με τον οποίο οι εφαρμογές παρέχουν περιεχόμενο στα LLM. Σκεφτείτε το MCP ως θύρα USB-C για εφαρμογές AI: παρέχει έναν τυποποιημένο τρόπο σύνδεσης μοντέλων AI με διαφορετικές πηγές δεδομένων και εργαλεία.

## Στόχοι μάθησης

Στο τέλος αυτού του μαθήματος, θα μπορείτε να:

- Ρυθμίσετε περιβάλλοντα ανάπτυξης MCP σε C#, Java, Python, TypeScript και Rust
- Δημιουργήσετε έναν τοπικό διακομιστή MCP με εργαλεία και πόρους ειδικά για τη γλώσσα
- Δοκιμάσετε τον διακομιστή και να αντιμετωπίσετε συνήθη προβλήματα εγκατάστασης

## Ρύθμιση του περιβάλλοντος MCP

Πριν ξεκινήσετε να εργάζεστε με το MCP, είναι σημαντικό να προετοιμάσετε το περιβάλλον ανάπτυξής σας και να κατανοήσετε τη βασική ροή εργασίας. Αυτή η ενότητα θα σας καθοδηγήσει στα αρχικά βήματα ρύθμισης, ώστε να ξεκινήσετε ομαλά με το MCP.

### Προαπαιτούμενα

Πριν ασχοληθείτε με την ανάπτυξη MCP, βεβαιωθείτε ότι διαθέτετε:

- **Περιβάλλον ανάπτυξης**: Για τη γλώσσα που επιλέξατε (C#, Java, Python, TypeScript ή Rust)
- **IDE/Επεξεργαστής**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm ή οποιοδήποτε σύγχρονο πρόγραμμα επεξεργασίας κώδικα
- **Διαχειριστές πακέτων**: NuGet, Maven/Gradle, pip, npm/yarn ή Cargo
- **Κλειδιά API**: Δεν απαιτούνται για τον τοπικό διακομιστή. Παραδείγματα που καλούν μια υπηρεσία AI
  ενδέχεται να απαιτούν κλειδί· μην το συμπεριλάβετε ποτέ στον έλεγχο εκδόσεων του πηγαίου κώδικα.

## Βασική δομή διακομιστή MCP

Ένας διακομιστής MCP περιλαμβάνει συνήθως:

- **Ρύθμιση διακομιστή**: Ρύθμιση θύρας, ελέγχου ταυτότητας και άλλων παραμέτρων
- **Πόρους**: Δεδομένα και περιεχόμενο διαθέσιμα στα LLM
- **Εργαλεία**: Λειτουργίες που μπορούν να επικαλεστούν τα μοντέλα
- **Προτροπές**: Πρότυπα για τη δημιουργία ή τη δόμηση κειμένου

Στην άσκηση, θα δημιουργήσετε έναν διακομιστή, θα καταχωρίσετε ένα εργαλείο και θα τον εκκινήσετε για να
χειρίζεται αιτήματα. Το παράδειγμα TypeScript καταχωρίζει επίσης έναν πόρο χαιρετισμού
και μια προτροπή αναθεώρησης κώδικα.

### Πώς μοιάζουν ένα αίτημα και μια απόκριση

Το SDK δημιουργεί για εσάς το περίβλημα JSON-RPC, αλλά είναι χρήσιμο να το αναγνωρίζετε
όταν διαβάζετε αρχεία καταγραφής ή ίχνη του Inspector. Ακολουθεί ένα `tools/call` αίτημα για το
`add` εργαλείο που θα δημιουργήσετε, ακολουθούμενο από το αποτέλεσμά του. Η μορφή συμφωνεί με το
κοινό [αντίγραφο επικοινωνίας του μαθήματος](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "add",
    "arguments": { "a": 5, "b": 3 },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": { "name": "my-client", "version": "1.0.0" }
    }
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "result": {
    "resultType": "complete",
    "content": [{ "type": "text", "text": "8" }],
    "_meta": {
      "io.modelcontextprotocol/serverInfo": { "name": "Demo", "version": "1.0.0" }
    }
  }
}
```

| Πεδίο | Τι σημαίνει |
| --- | --- |
| `jsonrpc`, `id` | Πλαισίωση JSON-RPC 2.0. Η απόκριση επαναλαμβάνει το `id` του αιτήματος, ώστε ο πελάτης να μπορεί να το αντιστοιχίσει. Σε μια επανάληψη χρησιμοποιείται νέο `id`. |
| `method`, `params.name`, `params.arguments` | Ενέργεια: καλέστε το `add` εργαλείο με αυτά τα ορίσματα. |
| `_meta` › `protocolVersion` | Απαιτείται σε κάθε αίτημα. Ο διακομιστής απαντά `-32022` αν δεν υποστηρίζει την έκδοση. |
| `_meta` › `clientCapabilities` | Απαιτείται σε κάθε αίτημα, ακόμη κι αν είναι κενό. Οι διακομιστές ΔΕΝ ΠΡΕΠΕΙ να συνάγουν δυνατότητες από προηγούμενα αιτήματα. |
| `_meta` › `clientInfo` | Προαιρετικό. Οι πελάτες ΣΥΝΙΣΤΑΤΑΙ να το στέλνουν. Είναι αυτοαναφερόμενο και μη επαληθευμένο, επομένως οι διακομιστές ΔΕΝ ΣΥΝΙΣΤΑΤΑΙ να το χρησιμοποιούν για αποφάσεις ασφαλείας. Τα διαπιστευτήρια μεταφέρονται μέσω του μέσου μεταφοράς, όπως στην κεφαλίδα HTTP `Authorization` , ποτέ εδώ. |
| `result.resultType` | Απαιτείται στα αποτελέσματα της έκδοσης 2026-07-28. `complete` σημαίνει ότι αυτή είναι η τελική απάντηση. |
| `result.content` | Η έξοδος του εργαλείου. Μια αποτυχημένη κλήση εργαλείου εξακολουθεί να αποτελεί αποτέλεσμα, με `isError: true`. |
| `result._meta` › `serverInfo` | Προαιρετικό. Οι διακομιστές ΣΥΝΙΣΤΑΤΑΙ να το στέλνουν· είναι αυτοαναφερόμενο, όπως το `clientInfo`. |

Δεν υπάρχει `initialize` χειραψία πριν από αυτό το αίτημα ούτε αναγνωριστικό συνεδρίας: κάθε
αίτημα περιέχει τη δική του έκδοση και τις δικές του δυνατότητες. Μέσω HTTP, οι ίδιες τιμές
αντικατοπτρίζονται επίσης στις κεφαλίδες `Mcp-Method`, `Mcp-Name`και `MCP-Protocol-Version`
, τις οποίες θα συναντήσετε στην [ροή HTTP](../06-http-streaming/README.md).
Για τον πλήρη κατάλογο των πεδίων ανά αίτημα, δείτε τα
[Γενικά πεδία: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Δοκιμές και εντοπισμός σφαλμάτων

Πριν ξεκινήσετε να δοκιμάζετε τον διακομιστή MCP, είναι σημαντικό να κατανοήσετε τα διαθέσιμα εργαλεία και τις βέλτιστες πρακτικές για τον εντοπισμό σφαλμάτων. Οι αποτελεσματικές δοκιμές διασφαλίζουν ότι ο διακομιστής σας συμπεριφέρεται όπως αναμένεται και σας βοηθούν να εντοπίζετε και να επιλύετε γρήγορα προβλήματα. Η ακόλουθη ενότητα περιγράφει προτεινόμενες προσεγγίσεις για την επικύρωση της υλοποίησής σας του MCP.

Το MCP παρέχει εργαλεία που σας βοηθούν να δοκιμάζετε και να εντοπίζετε σφάλματα στους διακομιστές σας:

- **Εργαλείο Inspector**, αυτή η γραφική διεπαφή σάς επιτρέπει να συνδεθείτε στον διακομιστή σας και να δοκιμάσετε τα εργαλεία, τις προτροπές και τους πόρους του.
- **curl**, Μπορείτε επίσης να συνδεθείτε στον διακομιστή σας χρησιμοποιώντας ένα εργαλείο γραμμής εντολών, όπως το curl, ή άλλους πελάτες που μπορούν να δημιουργούν και να εκτελούν εντολές HTTP.

### Χρήση του MCP Inspector

Το [MCP Inspector](https://github.com/modelcontextprotocol/inspector) είναι ένα εργαλείο οπτικών δοκιμών που σας βοηθά να:

1. **Ανακαλύπτετε τις δυνατότητες του διακομιστή**: Εντοπίζετε αυτόματα τους διαθέσιμους πόρους, τα εργαλεία και τις προτροπές
2. **Δοκιμάζετε την εκτέλεση εργαλείων**: Δοκιμάζετε διαφορετικές παραμέτρους και βλέπετε τις αποκρίσεις σε πραγματικό χρόνο
3. **Προβάλλετε τα μεταδεδομένα του διακομιστή**: Εξετάζετε πληροφορίες, σχήματα και ρυθμίσεις διακομιστή

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Εκτελέστε το από την έκδοση [TypeScript](./solution/typescript/README.md).
Επιλέξτε στο Inspector τη σύγχρονη εποχή του πρωτοκόλλου, έπειτα συνδεθείτε στον διακομιστή και
καταγράψτε τα εργαλεία του. Αν η έκδοση 2.18.0 δεν είναι διαθέσιμη στο μητρώο npm σας, δείτε
το [μάθημα του Inspector](../13-mcp-inspector/README.md#installation) για την
εναλλακτική επίσημης έκδοσης.

Αυτό το παλαιότερο στιγμιότυπο του Inspector 0.8.0 δείχνει έναν συνδεδεμένο διακομιστή stdio:
η πράσινη ένδειξη **Συνδεδεμένο** είναι ορατή. Η διάταξη και οι καρτέλες του δεν αποτελούν
σημείο αναφοράς για το Inspector 2.18.0.

![Το Inspector 0.8.0 εμφανίζει έναν συνδεδεμένο διακομιστή stdio και μια πράσινη ένδειξη «Συνδεδεμένο».](../../../../translated_images/el/connected.73d1e042c24075d3.webp)

## Συνήθη προβλήματα εγκατάστασης και λύσεις

| Πρόβλημα | Πιθανή λύση |
|-------|-------------------|
| Άρνηση σύνδεσης | Ελέγξτε αν εκτελείται ο διακομιστής και αν η θύρα είναι σωστή |
| Σφάλματα εκτέλεσης εργαλείων | Εξετάστε την επικύρωση παραμέτρων και τον χειρισμό σφαλμάτων |
| Αποτυχίες ελέγχου ταυτότητας | Επαληθεύστε τα κλειδιά API και τα δικαιώματα |
| Σφάλματα επικύρωσης σχήματος | Βεβαιωθείτε ότι οι παράμετροι αντιστοιχούν στο καθορισμένο σχήμα |
| Ο διακομιστής δεν εκκινείται | Ελέγξτε για διενέξεις θυρών ή ελλείπουσες εξαρτήσεις |
| Σφάλματα CORS | Ρυθμίστε κατάλληλες κεφαλίδες CORS για αιτήματα μεταξύ διαφορετικών προελεύσεων |
| Προβλήματα ελέγχου ταυτότητας | Επαληθεύστε την εγκυρότητα του διακριτικού και τα δικαιώματα |

## Τοπική ανάπτυξη

Για τοπική ανάπτυξη, ένας πελάτης μπορεί να εκκινήσει έναν διακομιστή ως υποδιεργασία και να
ανταλλάσσει μηνύματα μέσω της τυπικής εισόδου και εξόδου (stdio). Η
[λύση TypeScript](./solution/typescript/README.md) εξηγεί πώς να τον δημιουργήσετε
και να τον εκτελέσετε. Περιμένει μηνύματα MCP στο stdin και δεν ανοίγει θύρα HTTP·
μην προσπαθήσετε να συνδεθείτε σε αυτόν μέσω διεύθυνσης URL του προγράμματος περιήγησης.

## Δημιουργία του πρώτου σας διακομιστή MCP

Καλύψαμε τις [Βασικές έννοιες](../../01-CoreConcepts/README.md) σε προηγούμενο μάθημα· τώρα ήρθε η ώρα να αξιοποιήσετε αυτές τις γνώσεις στην πράξη.

### Τι μπορεί να κάνει ένας διακομιστής

Πριν ξεκινήσουμε να γράφουμε κώδικα, ας θυμηθούμε τι μπορεί να κάνει ένας διακομιστής:

Για παράδειγμα, ένας διακομιστής MCP μπορεί να:

- Έχει πρόσβαση σε τοπικά αρχεία και βάσεις δεδομένων
- Συνδέεται σε απομακρυσμένα API
- Εκτελεί υπολογισμούς
- Ενσωματώνεται με άλλα εργαλεία και υπηρεσίες
- Παρέχει διεπαφή χρήστη για αλληλεπίδραση

Ωραία, τώρα που γνωρίζουμε τι μπορούμε να κάνουμε, ας ξεκινήσουμε τον προγραμματισμό.

## Άσκηση: Δημιουργία διακομιστή

Επιλέξτε μία γλώσσα και ακολουθήστε την αντίστοιχη ενότητα σε κάθε βήμα. Για να δημιουργήσετε έναν διακομιστή:

- Εγκαταστήστε το MCP SDK.
- Δημιουργήστε ένα έργο και ρυθμίστε τη δομή του.
- Γράψτε τον κώδικα του διακομιστή.
- Δοκιμάστε τον διακομιστή.

### -1- Δημιουργία έργου

#### TypeScript

Χρησιμοποιήστε την ήδη καταχωρισμένη [λύση TypeScript](solution/typescript/README.md), ή δημιουργήστε ένα νέο έργο ES module:

```sh
mkdir mcp-server
cd mcp-server
npm init -y
npm pkg set type=module
npm pkg set "scripts.build=tsc" "scripts.start=node build/index.js"
```

#### Python

```sh
# Create project dir
mkdir calculator-server
cd calculator-server
# Open the folder in Visual Studio Code - Skip this if you are using a different IDE
code .
```

#### .NET

```sh
dotnet new console -n McpCalculatorServer --framework net10.0
cd McpCalculatorServer
```

#### Java

Για Java, δημιουργήστε ένα έργο Spring Boot:

```bash
curl https://start.spring.io/starter.zip \
  -d dependencies=web \
  -d javaVersion=25 \
  -d type=maven-project \
  -d groupId=com.example \
  -d artifactId=calculator-server \
  -d name=McpServer \
  -d packageName=com.microsoft.mcp.sample.server \
  -o calculator-server.zip
```

Εξαγάγετε το αρχείο zip:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Προσθέστε την ακόλουθη πλήρη ρύθμιση στο αρχείο *pom.xml* :

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    
    <!-- Spring Boot parent for dependency management -->
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>4.1.2</version>
        <relativePath />
    </parent>

    <!-- Project coordinates -->
    <groupId>com.example</groupId>
    <artifactId>calculator-server</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>Calculator Server</name>
    <description>Basic calculator MCP service for beginners</description>

    <!-- Properties -->
    <properties>
        <java.version>25</java.version>
        <maven.compiler.source>25</maven.compiler.source>
        <maven.compiler.target>25</maven.compiler.target>
    </properties>

    <!-- Spring AI BOM for version management -->
    <dependencyManagement>
        <dependencies>
            <dependency>
                <groupId>org.springframework.ai</groupId>
                <artifactId>spring-ai-bom</artifactId>
                <version>2.1.0</version>
                <type>pom</type>
                <scope>import</scope>
            </dependency>
        </dependencies>
    </dependencyManagement>

    <!-- Dependencies -->
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-actuator</artifactId>
        </dependency>
        <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
    </dependencies>

    <!-- Build configuration -->
    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <configuration>
                    <release>25</release>
                </configuration>
            </plugin>
        </plugins>
    </build>
</project>
```

Το ήδη καταχωρισμένο δείγμα χρησιμοποιεί Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 και Java 25. Δεν χρειάζονται αποθετήρια snapshot ή milestone.

Επιλέξτε το αυτόνομο σύγχρονο πρωτόκολλο, που παρέχεται στη διεύθυνση `/mcp`, στο
*src/main/resources/application.properties*. Μην βασίζεστε σε προεπιλογή μεταφοράς
ούτε να την αντικαταστήσετε με την παλαιότερη λειτουργία Streamable HTTP που βασίζεται σε συνεδρίες:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Για τον τοπικό διακομιστή HTTP, αντιγράψτε το ήδη καταχωρισμένο
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
στην ίδια διαδρομή πακέτου στο έργο σας. Επικυρώνει τις κεφαλίδες Host και Origin
για πρόσβαση μέσω loopback. Ο διακομιστής είναι τοπικό παράδειγμα και όχι ασφαλής
ανάπτυξη.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Προσθήκη εξαρτήσεων

Τώρα που δημιουργήσατε το έργο σας, ας προσθέσουμε τις εξαρτήσεις:

#### TypeScript

Χρησιμοποιήστε το Node.js 26.14.0 LTS. Εγκαταστήστε το διαχωρισμένο SDK, όχι το παλαιότερο μονολιθικό πακέτο:

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### Python

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

Σε macOS ή Linux, ενεργοποιήστε το περιβάλλον με την εντολή `source venv/bin/activate`
αντί γι' αυτό.

#### Java

```bash
./mvnw clean install -DskipTests
```

#### Rust

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### -3- Δημιουργία αρχείων έργου

#### TypeScript

Το πακέτο [λύσης](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) περιλαμβάνει επαναλήψιμο αρχείο κλειδώματος και σενάρια δημιουργίας. Χρησιμοποιήστε τις εντολές `tsconfig.json`, create `src/index.ts`και κάντε build με `npm run build`.

#### Python

Δημιουργήστε ένα αρχείο με όνομα *server.py* στο πρόγραμμα επεξεργασίας σας.

#### .NET

Εγκαταστήστε τα απαιτούμενα πακέτα NuGet (αυτό το μάθημα χρησιμοποιεί το .NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Στα έργα Java Spring Boot, η δομή του έργου δημιουργείται αυτόματα.

#### Rust

Για Rust, ένα αρχείο *src/main.rs* δημιουργείται από προεπιλογή όταν εκτελείτε την εντολή `cargo init`. Ανοίξτε το αρχείο και διαγράψτε τον προεπιλεγμένο κώδικα.

### -4- Δημιουργία κώδικα διακομιστή

#### TypeScript

Εισαγάγετε τον σύγχρονο διακομιστή και το σημείο εισόδου παροχής. Τοποθετήστε τις καταχωρίσεις σε μια factory· το σημείο εισόδου παροχής προσθέτει ανακάλυψη, μεταδεδομένα ανά αίτημα και πεδία αποτελεσμάτων στο πρωτόκολλο.

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" });
  // Add the registrations from the next step here.
  return server;
}
```

#### Python

```python
# server.py

from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")
```

#### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

// add features
```

#### Java

Για Java, δημιουργήστε τα βασικά στοιχεία του διακομιστή. Αρχικά, τροποποιήστε την κύρια κλάση της εφαρμογής:

*src/main/java/com/microsoft/mcp/sample/server/McpServerApplication.java*:

```java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

Δημιουργήστε την υπηρεσία αριθμομηχανής *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

```java
package com.microsoft.mcp.sample.server.service;

import org.springframework.ai.tool.annotation.Tool;
import org.springframework.stereotype.Service;

/**
 * Service for basic calculator operations.
 * This service provides simple calculator functionality through MCP.
 */
@Service
public class CalculatorService {

    /**
     * Add two numbers
     * @param a The first number
     * @param b The second number
     * @return The sum of the two numbers
     */
    @Tool(description = "Add two numbers together")
    public String add(double a, double b) {
        double result = a + b;
        return formatResult(a, "+", b, result);
    }

    /**
     * Subtract one number from another
     * @param a The number to subtract from
     * @param b The number to subtract
     * @return The result of the subtraction
     */
    @Tool(description = "Subtract the second number from the first number")
    public String subtract(double a, double b) {
        double result = a - b;
        return formatResult(a, "-", b, result);
    }

    /**
     * Multiply two numbers
     * @param a The first number
     * @param b The second number
     * @return The product of the two numbers
     */
    @Tool(description = "Multiply two numbers together")
    public String multiply(double a, double b) {
        double result = a * b;
        return formatResult(a, "*", b, result);
    }

    /**
     * Divide one number by another
     * @param a The numerator
     * @param b The denominator
     * @return The result of the division
     */
    @Tool(description = "Divide the first number by the second number")
    public String divide(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a / b;
        return formatResult(a, "/", b, result);
    }

    /**
     * Calculate the power of a number
     * @param base The base number
     * @param exponent The exponent
     * @return The result of raising the base to the exponent
     */
    @Tool(description = "Calculate the power of a number (base raised to an exponent)")
    public String power(double base, double exponent) {
        double result = Math.pow(base, exponent);
        return formatResult(base, "^", exponent, result);
    }

    /**
     * Calculate the square root of a number
     * @param number The number to find the square root of
     * @return The square root of the number
     */
    @Tool(description = "Calculate the square root of a number")
    public String squareRoot(double number) {
        if (number < 0) {
            return "Error: Cannot calculate square root of a negative number";
        }
        double result = Math.sqrt(number);
        return String.format("√%.2f = %.2f", number, result);
    }

    /**
     * Calculate the modulus (remainder) of division
     * @param a The dividend
     * @param b The divisor
     * @return The remainder of the division
     */
    @Tool(description = "Calculate the remainder when one number is divided by another")
    public String modulus(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a % b;
        return formatResult(a, "%", b, result);
    }

    /**
     * Calculate the absolute value of a number
     * @param number The number to find the absolute value of
     * @return The absolute value of the number
     */
    @Tool(description = "Calculate the absolute value of a number")
    public String absolute(double number) {
        double result = Math.abs(number);
        return String.format("|%.2f| = %.2f", number, result);
    }

    /**
     * Get help about available calculator operations
     * @return Information about available operations
     */
    @Tool(description = "Get help about available calculator operations")
    public String help() {
        return "Basic Calculator MCP Service\n\n" +
               "Available operations:\n" +
               "1. add(a, b) - Adds two numbers\n" +
               "2. subtract(a, b) - Subtracts the second number from the first\n" +
               "3. multiply(a, b) - Multiplies two numbers\n" +
               "4. divide(a, b) - Divides the first number by the second\n" +
               "5. power(base, exponent) - Raises a number to a power\n" +
               "6. squareRoot(number) - Calculates the square root\n" + 
               "7. modulus(a, b) - Calculates the remainder of division\n" +
               "8. absolute(number) - Calculates the absolute value\n\n" +
               "Example usage: add(5, 3) will return 5 + 3 = 8";
    }

    /**
     * Format the result of a calculation
     */
    private String formatResult(double a, String operator, double b, double result) {
        return String.format("%.2f %s %.2f = %.2f", a, operator, b, result);
    }
}
```

<details>
<summary>Προαιρετικά διαγνωστικά στοιχεία Java</summary>

Αυτές οι προσθήκες δεν ασφαλίζουν τον διακομιστή
για παραγωγική χρήση· η απομακρυσμένη ανάπτυξη απαιτεί πρόσθετους ελέγχους.

Δημιουργήστε μια ρύθμιση εκκίνησης *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

```java
package com.microsoft.mcp.sample.server.config;

import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class StartupConfig {
    
    @Bean
    public CommandLineRunner startupInfo() {
        return args -> {
            System.out.println("\n" + "=".repeat(60));
            System.out.println("Calculator MCP Server is starting...");
            System.out.println("MCP endpoint (Streamable HTTP): http://localhost:8080/mcp");
            System.out.println("Health check: http://localhost:8080/actuator/health");
            System.out.println("=".repeat(60) + "\n");
        };
    }
}
```

Δημιουργήστε έναν ελεγκτή κατάστασης λειτουργίας *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

```java
package com.microsoft.mcp.sample.server.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.Map;

@RestController
public class HealthController {
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> healthCheck() {
        Map<String, Object> response = new HashMap<>();
        response.put("status", "UP");
        response.put("timestamp", LocalDateTime.now().toString());
        response.put("service", "Calculator MCP Server");
        return ResponseEntity.ok(response);
    }
}
```

Δημιουργήστε έναν χειριστή εξαιρέσεων *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

```java
package com.microsoft.mcp.sample.server.exception;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<ErrorResponse> handleIllegalArgumentException(IllegalArgumentException ex) {
        ErrorResponse error = new ErrorResponse(
            "Invalid_Input", 
            "Invalid input parameter: " + ex.getMessage());
        return new ResponseEntity<>(error, HttpStatus.BAD_REQUEST);
    }

    public static class ErrorResponse {
        private String code;
        private String message;

        public ErrorResponse(String code, String message) {
            this.code = code;
            this.message = message;
        }

        // Getters
        public String getCode() { return code; }
        public String getMessage() { return message; }
    }
}
```

Δημιουργήστε ένα προσαρμοσμένο banner *src/main/resources/banner.txt*:

```text
_____      _            _       _             
 / ____|    | |          | |     | |            
| |     __ _| | ___ _   _| | __ _| |_ ___  _ __ 
| |    / _` | |/ __| | | | |/ _` | __/ _ \| '__|
| |___| (_| | | (__| |_| | | (_| | || (_) | |   
 \_____\__,_|_|\___|\__,_|_|\__,_|\__\___/|_|   
                                                
Calculator MCP Server v1.0
Spring Boot MCP Application
```

</details>

#### Rust

Προσθέστε τον ακόλουθο κώδικα στην αρχή του *src/main.rs* αρχείου. Αυτό εισάγει τις απαραίτητες βιβλιοθήκες και μονάδες για τον διακομιστή MCP.

```rust
use rmcp::{
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
    ServerHandler, ServiceExt,
};
use std::error::Error;
```

Ο διακομιστής αριθμομηχανής θα είναι απλός και θα μπορεί να προσθέτει δύο αριθμούς. Ας δημιουργήσουμε μια δομή που θα αναπαριστά το αίτημα προς την αριθμομηχανή.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Στη συνέχεια, δημιουργήστε μια δομή που θα αναπαριστά τον διακομιστή αριθμομηχανής. Αυτή η δομή θα περιέχει τον δρομολογητή εργαλείων, ο οποίος χρησιμοποιείται για την καταχώριση εργαλείων.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Τώρα, μπορούμε να υλοποιήσουμε τη `Calculator` δομή για να δημιουργήσουμε μια νέα παρουσία του διακομιστή και να υλοποιήσουμε τον χειριστή του διακομιστή, ώστε να παρέχει πληροφορίες για τον διακομιστή.

```rust
#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}
```

Τέλος, πρέπει να υλοποιήσουμε την κύρια συνάρτηση για την εκκίνηση του διακομιστή. Αυτή η συνάρτηση θα δημιουργήσει μια παρουσία της `Calculator` δομής και θα την εξυπηρετεί μέσω της τυπικής εισόδου/και εξόδου.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Ο διακομιστής είναι πλέον έτοιμος να παρέχει βασικές πληροφορίες για τον εαυτό του. Στη συνέχεια, θα προσθέσουμε ένα εργαλείο για την εκτέλεση προσθέσεων.

### -5- Προσθήκη εργαλείου και πόρου

Προσθέστε ένα εργαλείο και έναν πόρο προσθέτοντας τον ακόλουθο κώδικα:

#### TypeScript

Μέσα στο factory, καταχωρίστε ένα εργαλείο με πλήρες σχήμα και ένα πρότυπο πόρου:

```typescript
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);
```

Τα αποτελέσματα των εργαλείων περιέχουν `content`· τα αποτελέσματα των πόρων περιέχουν `contents`. Το SDK προσθέτει `resultType: "complete"` στο όριο του πρωτοκόλλου.

#### Python

```python
# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"
```

Στον προηγούμενο κώδικα:

- Ορίσαμε ένα εργαλείο `add` που δέχεται παραμέτρους `a` και `b`, και οι δύο ακέραιοι.
- Δημιουργήσαμε έναν πόρο με το όνομα `greeting` που δέχεται την παράμετρο `name`.

#### .

Προσθέστε τα παρακάτω στο αρχείο Program.cs:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Τα εργαλεία έχουν ήδη δημιουργηθεί στο προηγούμενο βήμα.

#### Rust

Προσθέστε ένα νέο εργαλείο μέσα στο μπλοκ `impl Calculator` :

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Τελικός κώδικας

Ας προσθέσουμε τον τελευταίο κώδικα που χρειαζόμαστε για να ξεκινήσει ο διακομιστής:

#### TypeScript

Εξυπηρετήστε το factory αντί να συνδέσετε χειροκίνητα μια παλαιού τύπου σύνδεση. Ολοκληρώστε το `src/index.ts`:

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

#### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


# Main execution block - this is required to run the server
if __name__ == "__main__":
    mcp.run()
```

#### .NET

Δημιουργήστε ένα αρχείο Program.cs με το ακόλουθο περιεχόμενο:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Η πλήρης κύρια κλάση της εφαρμογής σας θα πρέπει να μοιάζει ως εξής:

```java
// McpServerApplication.java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

#### Rust

Ο τελικός κώδικας για τον διακομιστή Rust θα πρέπει να μοιάζει ως εξής:

```rust
use rmcp::{
    ServerHandler, ServiceExt,
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
};
use std::error::Error;

#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}

#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

impl Default for Calculator {
    fn default() -> Self {
        Self::new()
    }
}

#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }

    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

### -7- Δοκιμή του διακομιστή

Εκκινήστε τον διακομιστή με την ακόλουθη εντολή:

#### TypeScript

Κάντε build πριν συνδέσετε έναν client:

```sh
npm run build
```

`npm start` περιμένει μηνύματα JSON-RPC στην τυπική είσοδο. Συνήθως, ο client ή το Inspector εκκινεί αυτήν τη διεργασία αυτόματα.

#### Python

```sh
mcp run server.py
```

Ο διακομιστής περιμένει έναν client μέσω stdio. Διακόψτε τον με Ctrl+C πριν εκκινήσετε το
Inspector, το οποίο εκκινεί τη δική του διεργασία διακομιστή.

#### .NET

Από τον κατάλογο του έργου:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Εκτελέστε τις ακόλουθες εντολές για να μορφοποιήσετε και να εκτελέσετε τον διακομιστή:

```sh
cargo fmt
cargo run
```

### -8- Εκτέλεση με το Inspector

Το Inspector είναι ένα εξαιρετικό εργαλείο που μπορεί να εκκινήσει τον διακομιστή σας και να σας επιτρέψει να αλληλεπιδράσετε μαζί του, ώστε να δοκιμάσετε αν λειτουργεί. Ας το εκκινήσουμε:

> [!NOTE]
> ενδέχεται να εμφανίζεται διαφορετικά στο πεδίο «command», καθώς περιέχει την εντολή εκτέλεσης ενός διακομιστή με το συγκεκριμένο runtime σας/

#### TypeScript

Εκτελέστε το Inspector 2.18.0 με ενεργοποιημένο τον σύγχρονο εντοπισμό:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Επιλέξτε την εποχή πρωτοκόλλου **modern** και στο περιβάλλον χρήστη του Inspector. Ο client πρέπει να ορίσει ρητά το `2026-07-28`· η προεπιλογή του client του SDK είναι legacy.

#### Python

Από τον κατάλογο που περιέχει το `server.py`, εκκινήστε το Inspector με κλειδωμένη έκδοση:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Αν χρησιμοποιείτε κάποιο εργαλείο ή IDE που σας επιτρέπει να διαμορφώνετε εντολές και ορίσματα για την εκτέλεση σεναρίων, 
φροντίστε να ορίσετε το `python` στο πεδίο `Command` και το `server.py` ως `Arguments`. Έτσι διασφαλίζεται ότι το σενάριο εκτελείται σωστά.

#### .NET

Από τον κατάλογο του έργου:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Βεβαιωθείτε ότι ο διακομιστής αριθμομηχανής εκτελείται και, στη συνέχεια, εκκινήστε το Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Στη διεπαφή ιστού του Inspector:

1. Επιλέξτε «Streamable HTTP» ως τύπο μεταφοράς
2. Ορίστε τη διεύθυνση URL σε: `http://127.0.0.1:8080/mcp`
3. Κάντε κλικ στο «Connect»

Το ακόλουθο παλαιότερο στιγμιότυπο οθόνης του Inspector 0.10.2 δείχνει ένα αποτέλεσμα εργαλείου. Δείχνει
τη μη συνιστώμενη πλέον μεταφορά HTTP+SSE, όχι την τρέχουσα ρύθμιση Java παραπάνω.

![Το Inspector 0.10.2 εμφανίζει αποτέλεσμα διαίρεσης μέσω της παλαιού τύπου μεταφοράς HTTP+SSE.](../../../../translated_images/el/tool.163d33e3ee307e20.webp)

Στη συνέχεια, αλληλεπιδράστε με τον διακομιστή.

Τα επόμενα δύο στιγμιότυπα οθόνης δείχνουν το Inspector 0.8.0 με έναν διαφορετικό διακομιστή stdio.
Δείχνουν μόνο την κατάσταση σύνδεσης, όχι τη ρύθμιση Java ή τη
τρέχουσα διάταξη του Inspector.

![Το Inspector 0.8.0 εμφανίζει έναν αποσυνδεδεμένο διακομιστή stdio και ένα κουμπί Connect.](../../../../translated_images/el/connect.141db0b2bd05f096.webp)

1. Συνδεθείτε στον διακομιστή. Το παλαιότερο στιγμιότυπο οθόνης παρακάτω δείχνει την πράσινη ένδειξη
   **Connected** .

   ![Το Inspector 0.8.0 εμφανίζει έναν συνδεδεμένο διακομιστή stdio και μια πράσινη ένδειξη Connected.](../../../../translated_images/el/connected.73d1e042c24075d3.webp)

1. Επιλέξτε **Εργαλεία**, για να εμφανιστεί η λίστα των εργαλείων, επιλέξτε το `add`και συμπληρώστε τις τιμές των παραμέτρων.

   Το παλαιότερο στιγμιότυπο οθόνης stdio παρακάτω δείχνει ένα αποτέλεσμα `add` :

   ![Το Inspector 0.8.0 εμφανίζει τις τιμές εισόδου 7 και 9 για την πρόσθεση και το αποτέλεσμα 16.](../../../../translated_images/el/ran-tool.a5a6ee878c1369ec.webp)

Συγχαρητήρια, δημιουργήσατε και εκτελέσατε με επιτυχία τον πρώτο σας διακομιστή!

#### Rust

Για να εκτελέσετε τον διακομιστή Rust με το MCP Inspector CLI, χρησιμοποιήστε την ακόλουθη εντολή:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Επίσημα SDK

Το MCP παρέχει επίσημα SDK για πολλές γλώσσες:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Συντηρείται σε συνεργασία με τη Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Συντηρείται σε συνεργασία με το Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - Η επίσημη υλοποίηση TypeScript
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - Η επίσημη υλοποίηση Python
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - Η επίσημη υλοποίηση Kotlin
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Συντηρείται σε συνεργασία με την Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - Η επίσημη υλοποίηση Rust

## Βασικά συμπεράσματα

- Η ρύθμιση ενός περιβάλλοντος ανάπτυξης MCP είναι απλή με SDK ειδικά για κάθε γλώσσα
- Η δημιουργία διακομιστών MCP περιλαμβάνει τη δημιουργία και την καταχώριση εργαλείων με σαφή σχήματα
- Οι δοκιμές και ο εντοπισμός σφαλμάτων είναι απαραίτητα για αξιόπιστες υλοποιήσεις MCP

## Ελέγξτε την κατανόησή σας

Τι συμβαίνει όταν ένας client καλεί ένα εργαλείο του διακομιστή; Ο διακομιστής εκτελεί τον
χειριστή του εργαλείου και επιστρέφει το αποτέλεσμά του στον client. Ένας ασφαλής χειριστής πρέπει να επικυρώνει
τις εισόδους του.

## Παραδείγματα

- [Αριθμομηχανή Java](../samples/java/calculator/README.md)
- [Αριθμομηχανή .NET](../../../../03-GettingStarted/samples/csharp)
- [Αριθμομηχανή JavaScript](../samples/javascript/README.md)
- [Αριθμομηχανή TypeScript](../samples/typescript/README.md)
- [Αριθμομηχανή Python](../../../../03-GettingStarted/samples/python)
- [Αριθμομηχανή Rust](../../../../03-GettingStarted/samples/rust)

## Εργασία

Δημιουργήστε έναν απλό διακομιστή MCP με ένα εργαλείο της επιλογής σας:

1. Υλοποιήστε το εργαλείο στη γλώσσα της προτίμησής σας (.NET, Java, Python, TypeScript ή Rust).
2. Ορίστε παραμέτρους εισόδου και τιμές επιστροφής.
3. Εκτελέστε το εργαλείο Inspector για να βεβαιωθείτε ότι ο διακομιστής λειτουργεί όπως προβλέπεται.
4. Δοκιμάστε την υλοποίηση με διάφορες εισόδους.

## Λύση

[Λύση](./solution/README.md)

## Πρόσθετοι πόροι

- [Δημιουργία πρακτόρων με χρήση του Model Context Protocol στο Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Τι ακολουθεί

Επόμενο: [Ξεκινώντας με clients MCP](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->