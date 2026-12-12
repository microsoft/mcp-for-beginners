# Serviciu MCP pentru calculator de bază

> [!NOTE]
> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Folosește Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 și Java 25 LTS.
> Transportul `MODERN` servește solicitări POST independente la `/mcp`.

Acest serviciu oferă operații de bază ale unui calculator prin intermediul Model Context Protocol (MCP) folosind Spring Boot cu transportul HTTP Streamable WebFlux. Este conceput ca un exemplu simplu pentru începătorii care învață despre implementările MCP.

## Ce vei învăța

Construiți un server HTTP local și descoperiți sau apelați instrumentele sale de calcul.

Pentru mai multe informații, consultați documentația de referință [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html).


## Utilizați serviciul

Serviciul pune la dispoziție următoarele instrumente prin protocolul MCP:

- `add(a, b)`: Adună două numere
- `subtract(a, b)`: Scade al doilea număr din primul
- `multiply(a, b)`: Înmulțește două numere
- `divide(a, b)`: Împarte primul număr la al doilea (cu verificarea împărțirii la zero)
- `power(base, exponent)`: Calculează puterea unui număr
- `squareRoot(number)`: Calculează rădăcina pătrată (cu verificarea numerelor negative)
- `modulus(a, b)`: Calculează restul împărțirii
- `absolute(number)`: Calculează valoarea absolută
- `help()`: Enumeră operațiile disponibile ale calculatorului

## Cerințe preliminare

- Java 25 LTS (JDK), de exemplu [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Wrapperul Maven inclus descarcă Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) pentru `npx`, pentru a testa serverul
  cu MCP Inspector.

Rulați comenzile de mai jos din acest director.

## Dependențe

Proiectul necesită următoarele dependențe majore:

```xml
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

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

Transportul este selectat în `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

Serverul ascultă pe `127.0.0.1`. Validatorul de anteturi al SDK-ului permite doar valori loopback pentru
Host și Origin. Nu necesită o sesiune sau un handshake de
inițializare: fiecare solicitare își transmite versiunea și capabilitățile.
Acest exemplu local nu autentifică apelanții; nu-l expune public.

## Compilați proiectul

Construiți proiectul folosind Maven Wrapper:

```bash
./mvnw clean verify
```

Pe Windows, utilizați `.\mvnw.cmd clean verify`. Testele pornesc pe un port local aleatoriu,
folosesc clientul oficial al SDK-ului pentru a descoperi și a apela toate cele nouă instrumente și verifică
tipurile de rezultate la nivel de protocol, politica de cache, nepotrivirea versiunilor și respingerea antetului Origin.

## Porniți serverul

### Folosește Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Serverul ascultă pe `127.0.0.1:8080`. Lăsați-l să ruleze în timp ce îl testați,
deoarece Inspector se conectează la acesta prin HTTP. Verificați-l folosind
`curl http://127.0.0.1:8080/health`; răspunsul include `"status":"UP"`.

### Folosiți MCP Inspector

MCP Inspector este un instrument util pentru interacțiunea cu serviciile MCP. Pentru a-l folosi cu acest serviciu de calculator:

1. **Instalați și rulați MCP Inspector** într-o fereastră nouă de terminal:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Accesați interfața web** făcând clic pe adresa URL afișată de aplicație (de obicei http://localhost:6274)

3. **Configurați conexiunea**:
   - Setați tipul de transport la „Streamable HTTP”
   - Setați adresa URL la endpointul MCP al serverului care rulează:
     `http://127.0.0.1:8080/mcp`
   - Faceți clic pe „Connect”

4. **Utilizați instrumentele**:
   - Faceți clic pe „List Tools” pentru a vedea operațiile disponibile ale calculatorului
   - Selectați un instrument și faceți clic pe „Run Tool” pentru a executa o operație

Această imagine istorică Inspector 0.10.2 ilustrează un apel de instrument. Ea arată transportul
HTTP+SSE depreciat, nu setările actuale de conexiune de mai sus.

![Inspectorul anterior care afișează valorile de intrare ale împărțirii și un rezultat reușit de 0,50.](../../../../../../translated_images/ro/tool.40e180a7b0d0fe20.webp)

### Utilizați MCP Inspector în modul CLI

Cu serverul pornit, îl poți testa și din linia de comandă:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Rezultatul `add` textului este `5.00 + 3.00 = 8.00`. Alte câmpuri din
ieșirea Inspectorului pot varia.

Transmiteți `--protocol-era modern` explicit: țintele ad-hoc ale Inspectorului, în caz contrar
revin implicit la versiunea mai veche a protocolului. Inspector își normalizează rezultatul CLI;
răspunsul brut al serverului conține și `resultType: "complete"`, lucru verificat de
testele automate de protocol.

## Depanare

Dacă clientul nu se poate conecta, verificați dacă serverul rulează pe portul 8080.
Dacă pachetul Inspector fixat nu se află în registrul npm, folosiți
[instrucțiunile de compilare din sursă](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ca alternativă doar pentru CLI.

## Verifică-ți cunoștințele

De ce să păstrați serverul Java în funcțiune când utilizați Inspector? Inspector se conectează la
endpoint-ul HTTP existent al serverului, în loc să pornească serverul.

## Rezumat

Serverul local expune instrumente de calcul prin Streamable HTTP.

## Ce urmează

Continuă cu [primul tău client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->