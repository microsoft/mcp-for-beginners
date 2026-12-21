# Υπηρεσία MCP βασικής αριθμομηχανής

> [!NOTE]
> Αυτό το μάθημα ακολουθεί την [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Χρησιμοποιήστε Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 και LangChain4j 1.24.1.
> Η `MODERN` μεταφορά εξυπηρετεί ανεξάρτητα αιτήματα POST στη διεύθυνση `/mcp`.

Αυτή η υπηρεσία παρέχει βασικές λειτουργίες αριθμομηχανής μέσω του Model Context Protocol (MCP) με χρήση του Spring Boot και της μεταφοράς WebFlux Streamable HTTP. Έχει σχεδιαστεί ως απλό παράδειγμα για αρχάριους που μαθαίνουν για υλοποιήσεις MCP.

Για περισσότερες πληροφορίες, ανατρέξτε στην [τεκμηρίωση αναφοράς του MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) .

## Τι θα μάθετε

Να δημιουργήσετε έναν τοπικό διακομιστή αριθμομηχανής, να ανακαλύψετε τα εργαλεία του και να διακρίνετε μια
δοκιμή πρωτοκόλλου εκτός σύνδεσης από έναν πελάτη που χρησιμοποιεί μοντέλο.

## Προαπαιτούμενα

Μελετήστε το [μάθημα για τον πρώτο διακομιστή](../../../01-first-server/README.md) και
εγκαταστήστε τη Java 25. Το συμπεριλαμβανόμενο Maven wrapper κατεβάζει το Maven όταν χρειάζεται.
Το Inspector απαιτεί Node.js 26.14.0· ο προαιρετικός πελάτης μοντέλου χρειάζεται επίσης
ανάπτυξη Microsoft Foundry και διαπιστευτήρια.

## Επισκόπηση

Η υπηρεσία παρουσιάζει:
- Υποστήριξη της μεταφοράς Streamable HTTP (`/mcp` τελικό σημείο)
- Αυτόματη καταχώριση εργαλείων με χρήση της `@Tool` annotation του Spring AI
- Βασικές λειτουργίες αριθμομηχανής:
  - Πρόσθεση, αφαίρεση, πολλαπλασιασμός, διαίρεση
  - Ύψωση σε δύναμη και τετραγωνική ρίζα
  - Υπόλοιπο διαίρεσης (υπόλοιπο) και απόλυτη τιμή
  - Συνάρτηση βοήθειας για περιγραφές λειτουργιών

## Χρήση της υπηρεσίας

Η υπηρεσία εκθέτει τα ακόλουθα τελικά σημεία API μέσω του πρωτοκόλλου MCP:

- `add(a, b)`: Προσθέτει δύο αριθμούς
- `subtract(a, b)`: Αφαιρεί τον δεύτερο αριθμό από τον πρώτο
- `multiply(a, b)`: Πολλαπλασιάζει δύο αριθμούς
- `divide(a, b)`: Διαιρεί τον πρώτο αριθμό με τον δεύτερο (με έλεγχο για διαίρεση με το μηδέν)
- `power(base, exponent)`: Υπολογίζει τη δύναμη ενός αριθμού
- `squareRoot(number)`: Υπολογίζει την τετραγωνική ρίζα (με έλεγχο για αρνητικό αριθμό)
- `modulus(a, b)`: Υπολογίζει το υπόλοιπο της διαίρεσης
- `absolute(number)`: Υπολογίζει την απόλυτη τιμή
- `help()`: Λαμβάνει πληροφορίες για τις διαθέσιμες λειτουργίες

## Πελάτης δοκιμών

Στο πακέτο περιλαμβάνεται ένας απλός πελάτης δοκιμών `com.microsoft.mcp.sample.client` . Η κλάση `SDKClient` παρουσιάζει τις διαθέσιμες λειτουργίες της υπηρεσίας αριθμομηχανής.

## Χρήση του πελάτη LangChain4j

Το έργο περιλαμβάνει ένα παράδειγμα πελάτη LangChain4j στο
`com.microsoft.mcp.sample.client.LangChain4jClient` που δείχνει πώς να
ενσωματώσετε την υπηρεσία αριθμομηχανής με ένα μοντέλο Microsoft Foundry.

### Προαπαιτούμενα

1. Δημιουργήστε έναν πόρο Microsoft Foundry και αναπτύξτε ένα ενεργό μοντέλο, όπως το
   `gpt-5.1`.
2. Ορίστε το τελικό σημείο του μοντέλου, το κλειδί API και το όνομα ανάπτυξης:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   Στο PowerShell, χρησιμοποιήστε:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Ελέγξτε το
   [χρονοδιάγραμμα απόσυρσης μοντέλων του Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   πριν επιλέξετε μια ανάπτυξη.
4. Βεβαιωθείτε ότι ο διακομιστής αριθμομηχανής εκτελείται στη θύρα `localhost:8080`.

### Εκτέλεση του πελάτη LangChain4j

Αυτό το παράδειγμα παρουσιάζει:
- Σύνδεση με τον διακομιστή MCP της αριθμομηχανής μέσω της μεταφοράς Streamable HTTP (`http://localhost:8080/mcp`)
- Χρήση του LangChain4j για τη δημιουργία ενός chatbot που αξιοποιεί τις λειτουργίες της αριθμομηχανής
- Ενσωμάτωση με ένα αναπτυγμένο μοντέλο Microsoft Foundry

Ο πελάτης στέλνει τα ακόλουθα ενδεικτικά ερωτήματα για να παρουσιάσει τη λειτουργικότητα:
1. Υπολογισμός του αθροίσματος δύο αριθμών
2. Εύρεση της τετραγωνικής ρίζας ενός αριθμού
3. Λήψη πληροφοριών βοήθειας για τις διαθέσιμες λειτουργίες της αριθμομηχανής

Ενώ ο διακομιστής εκτελείται, ανοίξτε ένα δεύτερο τερματικό σε αυτόν τον κατάλογο έργου και
εκτελέστε τον πελάτη. Ο πελάτης βρίσκεται στις πηγές δοκιμών, επομένως χρειάζεται το classpath
των δοκιμών:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

Στο PowerShell, χρησιμοποιήστε:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Ελέγξτε την έξοδο της κονσόλας για να δείτε πώς το μοντέλο χρησιμοποιεί τα εργαλεία της αριθμομηχανής.
Οι απαντήσεις εξαρτώνται από το αναπτυγμένο μοντέλο. Ο πελάτης καταγράφει αιτήματα και
απαντήσεις, επομένως μην κοινοποιείτε αρχεία καταγραφής που περιέχουν ευαίσθητες πληροφορίες.

### Διαμόρφωση μοντέλου Microsoft Foundry

Ο πελάτης LangChain4j χρησιμοποιεί το τελικό σημείο συμβατό με Azure OpenAI v1 που εκθέτει το
Microsoft Foundry:

```java
String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
ChatModel model = OpenAiOfficialChatModel.builder()
   .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
   .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
   .isMicrosoftFoundry(true)
   .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
    .timeout(Duration.ofSeconds(60))
    .build();
```

`AZURE_OPENAI_DEPLOYMENT` πρέπει να αντιστοιχεί στο όνομα που δόθηκε κατά την
ανάπτυξη, το οποίο μπορεί να διαφέρει από το υποκείμενο όνομα μοντέλου.

## Εξαρτήσεις

Το έργο απαιτεί τις ακόλουθες βασικές εξαρτήσεις:

```xml
<!-- Pinned BOMs manage the Spring AI and LangChain4j module versions -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<!-- For MCP Server -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>

<!-- For LangChain4j integration (version managed by the BOM) -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
</dependency>

<!-- For Microsoft Foundry's OpenAI-compatible endpoint -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
</dependency>
```

Ο διακομιστής χρησιμοποιεί τη μεταφορά Streamable HTTP από την `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Δημιουργία του έργου

Δημιουργήστε το έργο με το Maven:
```bash
./mvnw clean verify
```

Στα Windows, εκτελέστε `.\mvnw.cmd clean verify`. Οι δοκιμές ξεκινούν σε μια τυχαία θύρα loopback
και χρησιμοποιούν MCP Java SDK 2.2.0 και LangChain4j 1.24.1 για να εντοπίσουν και να καλέσουν
κάθε εργαλείο της αριθμομηχανής.
Δεν χρειάζονται διαπιστευτήρια cloud. Οι ζωντανές κλήσεις στο Microsoft Foundry αποτελούν
ξεχωριστό βήμα που απαιτεί διαπιστευτήρια.

Ο διακομιστής συνδέεται στη διεύθυνση `127.0.0.1` και επικυρώνει τις κεφαλίδες Host και Origin έναντι λιστών επιτρεπόμενων διευθύνσεων loopback. Κάθε αίτημα μεταφέρει τη δική του έκδοση και δυνατότητες.
Κάθε αίτημα μεταφέρει τη δική του έκδοση και δυνατότητες.

## Εκτέλεση του διακομιστή

### Χρήση της Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Χρήση του MCP Inspector

Το MCP Inspector είναι ένα χρήσιμο εργαλείο για αλληλεπίδραση με υπηρεσίες MCP. Για να το χρησιμοποιήσετε με αυτήν την υπηρεσία αριθμομηχανής:

1. **Εγκαταστήστε και εκτελέστε το MCP Inspector** σε ένα νέο παράθυρο τερματικού:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Ανοίξτε τη διεπαφή ιστού** κάνοντας κλικ στη διεύθυνση URL που εμφανίζει η εφαρμογή (συνήθως http://localhost:6274)

3. **Διαμορφώστε τη σύνδεση**:
   - Ορίστε τον τύπο μεταφοράς σε "Streamable HTTP"
   - Ορίστε τη διεύθυνση URL στο τελικό σημείο MCP του διακομιστή που εκτελείται: `http://127.0.0.1:8080/mcp`
   - Κάντε κλικ στο "Connect"

4. **Χρήση των εργαλείων**:
   - Κάντε κλικ στο "List Tools" για να δείτε τις διαθέσιμες λειτουργίες αριθμομηχανής
   - Επιλέξτε ένα εργαλείο και κάντε κλικ στο "Run Tool" για να εκτελέσετε μια λειτουργία

Το ακόλουθο ιστορικό στιγμιότυπο οθόνης του Inspector v0.10.2 δείχνει μόνο ένα `divide`
αποτέλεσμα. Η μεταφορά SSE και η διεύθυνση URL του `/sse` δεν αντιστοιχούν στην τρέχουσα διαμόρφωση που παρουσιάστηκε παραπάνω.

![Παλιότερο Inspector που δείχνει διαίρεση του 1 με το 2 με επιτυχές αποτέλεσμα 0.50.](../../../../../../translated_images/el/tool.c75a0b2380efcf1a.webp)

Για έναν ντετερμινιστικό έλεγχο CLI με το τρέχον πρωτόκολλο, καθορίστε ρητά την εποχή του πρωτοκόλλου:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Το εργαλείο επιστρέφει `5.00 + 3.00 = 8.00`. Διαφορετικά, οι ad hoc στόχοι του Inspector
χρησιμοποιούν από προεπιλογή την παλαιότερη εποχή πρωτοκόλλου.

### Χρήση του Docker

Το έργο περιλαμβάνει ένα Dockerfile για ανάπτυξη σε κοντέινερ:

1. **Δημιουργήστε την εικόνα Docker**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Εκτελέστε το κοντέινερ Docker**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Αυτό θα:
- Δημιουργήσει μια εικόνα Docker πολλαπλών σταδίων με Maven 3.9.16 και Eclipse Temurin 25
- Δημιουργήσει μια βελτιστοποιημένη εικόνα κοντέινερ
- Εκθέσει την υπηρεσία στη θύρα 8080
- Εκκινήσει την υπηρεσία MCP αριθμομηχανής μέσα στο κοντέινερ

Μπορείτε να αποκτήσετε πρόσβαση στην υπηρεσία στη διεύθυνση `http://localhost:8080` όταν εκτελείται το κοντέινερ.
`SERVER_ADDRESS` επιτρέπει την προώθηση θυρών κοντέινερ· η δημοσιευμένη θύρα κεντρικού υπολογιστή
παραμένει διαθέσιμη μόνο μέσω loopback. Ελέγξτε τις λίστες επιτρεπόμενων διευθύνσεων και την εξουσιοδότηση πριν από οποιαδήποτε
ανάπτυξη εκτός του τοπικού περιβάλλοντος. Η εκτέλεση σε κοντέινερ είναι ξεχωριστή από τις δοκιμές Maven.

## Αντιμετώπιση προβλημάτων

### Συνήθη προβλήματα σύνδεσης με μοντέλο

1. **Σφάλματα ελέγχου ταυτότητας**: Βεβαιωθείτε ότι το `AZURE_OPENAI_API_KEY` ανήκει στον
   πόρο που προσδιορίζεται από το `AZURE_OPENAI_ENDPOINT`.
2. **Δεν βρέθηκε η ανάπτυξη**: Βεβαιωθείτε ότι το `AZURE_OPENAI_DEPLOYMENT` αντιστοιχεί ακριβώς στο
   όνομα ανάπτυξης στο Microsoft Foundry.
3. **Περιορισμός ρυθμού αιτημάτων**: Ελέγξτε το όριο ποσοστώσεων της ανάπτυξης και δοκιμάστε ξανά μετά το χρονικό διάστημα
   που επιστρέφει η υπηρεσία.
4. **Άρνηση σύνδεσης με την αριθμομηχανή**: Βεβαιωθείτε ότι ο διακομιστής εκτελείται στη θύρα
   8080. Ο πελάτης LangChain4j χρησιμοποιεί `localhost`, ενώ ο διακομιστής ακούει στη διεύθυνση
   IPv4 loopback (`127.0.0.1`). Αν το `localhost` επιλύεται σε IPv6 στον
   υπολογιστή σας, διαμορφώστε τη Java ώστε να προτιμά το IPv4 πριν από την εκκίνηση του πελάτη Maven:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   Σε κέλυφος POSIX, χρησιμοποιήστε
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` αντί γι' αυτό.

Για περισσότερη βοήθεια, ανατρέξτε στην
[τεκμηρίωση του LangChain4j](https://github.com/langchain4j/langchain4j) και στην
[τεκμηρίωση του Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## Ελέγξτε την κατανόησή σας

Απαιτείται ζωντανή ανάπτυξη μοντέλου για να περάσει μια τοπική δοκιμή; Όχι. Οι δοκιμές Maven
χρησιμοποιούν τοπικά δεδομένα προσομοίωσης· οι ζωντανές κλήσεις μοντέλου απαιτούν ξεχωριστά διαπιστευτήρια και ανάπτυξη.

## Σύνοψη

Η αριθμομηχανή εκθέτει αριθμητικά εργαλεία μέσω τοπικού Streamable HTTP. Οι δοκιμές
εκτός σύνδεσης ελέγχουν την υπηρεσία MCP ξεχωριστά από τον προαιρετικό πελάτη μοντέλου.

## Επόμενα βήματα

Συνεχίστε με [τον πρώτο σας πελάτη](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->