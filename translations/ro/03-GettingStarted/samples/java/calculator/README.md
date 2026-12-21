# Serviciu MCP pentru calculator de bază

> [!NOTE]
> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Utilizați Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 și LangChain4j 1.24.1.
> Transportul `MODERN` gestionează cereri POST independente la `/mcp`.

Acest serviciu oferă operații de bază pentru calculator prin Model Context Protocol (MCP) folosind Spring Boot cu transportul WebFlux Streamable HTTP. Este conceput ca un exemplu simplu pentru începătorii care învață despre implementările MCP.

Pentru mai multe informații, consultați [documentația de referință](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) pentru MCP Server Boot Starter.

## Ce veți învăța

Să creați un server local pentru calculator, să-i descoperiți instrumentele și să deosebiți un
test de protocol offline de un client bazat pe un model.

## Cerințe preliminare

Consultați lecția [primului server](../../../01-first-server/README.md) și
instalați Java 25. Wrapperul Maven inclus descarcă Maven când este necesar.
Inspector necesită Node.js 26.14.0; clientul opțional bazat pe model necesită și o
implementare Microsoft Foundry și acreditări.

## Prezentare generală

Serviciul demonstrează:
- Suport pentru transportul Streamable HTTP (`/mcp` endpoint)
- Înregistrarea automată a instrumentelor folosind `@Tool` adnotările Spring AI
- Funcții de bază pentru calculator:
  - Adunare, scădere, înmulțire, împărțire
  - Calculul puterii și rădăcinii pătrate
  - Modul (rest) și valoare absolută
  - Funcție de ajutor pentru descrierea operațiilor

## Utilizarea serviciului

Serviciul expune următoarele endpointuri API prin protocolul MCP:

- `add(a, b)`: Adună două numere
- `subtract(a, b)`: Scade al doilea număr din primul
- `multiply(a, b)`: Înmulțește două numere
- `divide(a, b)`: Împarte primul număr la al doilea (cu verificarea împărțirii la zero)
- `power(base, exponent)`: Calculează puterea unui număr
- `squareRoot(number)`: Calculează rădăcina pătrată (cu verificarea numerelor negative)
- `modulus(a, b)`: Calculează restul împărțirii
- `absolute(number)`: Calculează valoarea absolută
- `help()`: Obține informații despre operațiile disponibile

## Client de testare

Un client simplu de testare este inclus în `com.microsoft.mcp.sample.client` pachet. Clasa `SDKClient` demonstrează operațiile disponibile ale serviciului de calculator.

## Utilizarea clientului LangChain4j

Proiectul include un client exemplu LangChain4j în
`com.microsoft.mcp.sample.client.LangChain4jClient` care demonstrează cum să
integrați serviciul de calculator cu un model Microsoft Foundry.

### Cerințe preliminare

1. Creați o resursă Microsoft Foundry și implementați un model activ, cum ar fi
   `gpt-5.1`.
2. Setați endpointul modelului, cheia API și numele implementării:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   În PowerShell, utilizați:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Verificați
   [programul de retragere a modelelor Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   înainte de a selecta o implementare.
4. Asigurați-vă că serverul calculatorului rulează pe `localhost:8080`.

### Rularea clientului LangChain4j

Acest exemplu demonstrează:
- Conectarea la serverul MCP pentru calculator prin transportul Streamable HTTP (`http://localhost:8080/mcp`)
- Utilizarea LangChain4j pentru a crea un chatbot care folosește operațiile calculatorului
- Integrarea cu un model Microsoft Foundry implementat

Clientul trimite următoarele interogări exemplu pentru a demonstra funcționalitatea:
1. Calcularea sumei a două numere
2. Găsirea rădăcinii pătrate a unui număr
3. Obținerea informațiilor de ajutor despre operațiile disponibile ale calculatorului

Cu serverul pornit, deschideți un al doilea terminal în acest director de proiect și
rulați clientul. Clientul se află în sursele de testare, așadar are nevoie de
classpath-ul de testare:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

În PowerShell, utilizați:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Verificați rezultatul din consolă pentru a vedea cum folosește modelul instrumentele calculatorului.
Răspunsurile depind de modelul implementat. Clientul înregistrează cererile și
răspunsurile, așadar nu partajați jurnale care conțin informații sensibile.

### Configurarea modelului Microsoft Foundry

Clientul LangChain4j folosește endpointul compatibil cu Azure OpenAI v1, expus de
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

`AZURE_OPENAI_DEPLOYMENT` trebuie să corespundă numelui atribuit la implementarea modelului,
care poate fi diferit de numele modelului subiacent.

## Dependențe

Proiectul necesită următoarele dependențe principale:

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

Serverul trece la transportul Streamable HTTP în `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Construirea proiectului

Construiți proiectul folosind Maven:
```bash
./mvnw clean verify
```

În Windows, rulați `.\mvnw.cmd clean verify`. Testele pornesc un port de loopback aleatoriu
și folosesc MCP Java SDK 2.2.0 și LangChain4j 1.24.1 pentru a descoperi și apela
fiecare instrument al calculatorului.
Nu sunt necesare acreditări pentru cloud. Apelurile live către Microsoft Foundry rămân un
pas separat, care necesită acreditări.

Serverul se leagă la `127.0.0.1` și validează antetele Host și Origin în raport cu listele de permisiuni
pentru loopback. Fiecare cerere include propria versiune și propriile capabilități.

## Pornirea serverului

### Utilizarea Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Utilizarea MCP Inspector

MCP Inspector este un instrument util pentru interacțiunea cu serviciile MCP. Pentru a-l utiliza cu acest serviciu de calculator:

1. **Instalați și porniți MCP Inspector** într-o fereastră nouă de terminal:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Accesați interfața web** făcând clic pe adresa URL afișată de aplicație (de obicei http://localhost:6274)

3. **Configurați conexiunea**:
   - Setați tipul de transport la „Streamable HTTP”
   - Setați adresa URL la endpointul MCP al serverului pornit: `http://127.0.0.1:8080/mcp`
   - Faceți clic pe „Connect”

4. **Utilizați instrumentele**:
   - Faceți clic pe „List Tools” pentru a vedea operațiile disponibile ale calculatorului
   - Selectați un instrument și faceți clic pe „Run Tool” pentru a executa o operație

Următoarea captură de ecran istorică din Inspector v0.10.2 ilustrează doar un `divide`
rezultat. Transportul SSE și adresa `/sse` URL nu fac parte din configurarea curentă de mai sus.

![Versiune mai veche a Inspector, care arată împărțirea lui 1 la 2 cu rezultatul reușit 0.50.](../../../../../../translated_images/ro/tool.c75a0b2380efcf1a.webp)

Pentru o verificare CLI deterministă, folosind protocolul curent, specificați explicit perioada protocolului:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Instrumentul returnează `5.00 + 3.00 = 8.00`. În caz contrar, țintele Inspector adăugate ad-hoc
folosesc implicit perioada mai veche a protocolului.

### Utilizarea Docker

Proiectul include un Dockerfile pentru implementarea în containere:

1. **Construiți imaginea Docker**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Rulați containerul Docker**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Acest lucru va:
- Construi o imagine Docker în mai multe etape cu Maven 3.9.16 și Eclipse Temurin 25
- Crea o imagine de container optimizată
- Expune serviciul pe portul 8080
- Porni serviciul MCP pentru calculator în container

Puteți accesa serviciul la `http://localhost:8080` după pornirea containerului.
`SERVER_ADDRESS` permite redirecționarea portului containerului; portul publicat pe gazdă
rămâne limitat la loopback. Înainte de orice implementare nonlocală, verificați listele de permisiuni și autorizarea.
Executarea în container este separată de testele Maven.

## Depanare

### Probleme frecvente de conectare la model

1. **Erori de autentificare**: Confirmați că `AZURE_OPENAI_API_KEY` aparține resursei
   identificate de `AZURE_OPENAI_ENDPOINT`.
2. **Implementarea nu a fost găsită**: Confirmați că `AZURE_OPENAI_DEPLOYMENT` corespunde exact cu
   numele implementării din Microsoft Foundry.
3. **Limitarea ratei**: Verificați cota implementării și reîncercați după intervalul
   indicat de serviciu.
4. **Conexiunea la calculator a fost refuzată**: Confirmați că serverul rulează pe portul
   8080. Clientul LangChain4j folosește `localhost`, în timp ce serverul ascultă pe
   loopback IPv4 (`127.0.0.1`). Dacă `localhost` se rezolvă la IPv6 pe
   mașina dvs., configurați Java să prefere IPv4 înainte de a porni clientul Maven:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   Într-un shell POSIX, utilizați
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` în schimb.

Pentru mai mult ajutor, consultați
[documentația LangChain4j](https://github.com/langchain4j/langchain4j) și
[documentația Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## Verificați-vă înțelegerea

Este necesară o implementare live a unui model pentru ca un test local să treacă? Nu. Testele Maven
folosesc configurații locale; apelurile live către modele necesită acreditări și o implementare separate.

## Rezumat

Calculatorul expune instrumente aritmetice prin Streamable HTTP local. Testele
offline verifică serviciul MCP separat de clientul opțional bazat pe model.

## Ce urmează

Continuați cu [primul dvs. client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->