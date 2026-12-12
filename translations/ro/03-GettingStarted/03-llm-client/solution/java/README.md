# Client LLM Calculator

> [!NOTE]
> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Folosește LangChain4j 1.24.1 și Spring Boot 4.1.2. Clientul selectează explicit
> `2026-07-28`, astfel încât să nu revină niciodată în mod silențios la o negociere de protocol veche.
> Porniți serverul din capitolul 1, care folosește Spring AI 2.1.0, cu `MODERN` transportul.

O aplicație Java care demonstrează cum se poate folosi LangChain4j pentru a vă conecta la un serviciu MCP (Protocolul Model Context) de calculatoare prin API-ul MiniMax compatibil cu OpenAI.
Un LLM este un model lingvistic de mari dimensiuni. O definiție a unui instrument îi spune modelului ce
operațiuni sunt disponibile și ce argumente acceptă.

## Ce veți învăța

Conectați un model la un server de calculator și examinați răspunsurile acestuia.

## Cerințe preliminare

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (sau folosiți wrapperul Maven inclus)
- O cheie API MiniMax
- Serverul [de calculator](../../../01-first-server/solution/java/README.md)
  care rulează la `http://127.0.0.1:8080/mcp`

Executați comenzile din acest director. Solicitările către furnizor pot genera costuri.
Exemplele de solicitări și definițiile instrumentelor sunt trimise către MiniMax; folosiți
exemple care nu conțin informații sensibile dacă le modificați.

Pentru fiecare apel de instrument sugerat de model, verificați numele și argumentele afișate.
Introduceți `y` pentru a aproba apelul; orice alt răspuns sau rularea fără o consolă interactivă îl va respinge. Aprobarea nu garantează că instrumentul este sigur.
console, îl respinge. Aprobarea nu garantează că instrumentul este sigur.

## Obțineți o cheie API

Această aplicație folosește API-ul MiniMax compatibil cu OpenAI. Urmați acești pași pentru a obține cheia și endpointul:

### 1. Alegeți un endpoint
1. Folosiți `https://api.minimax.io/v1` pentru endpointul global
2. Folosiți `https://api.minimaxi.com/v1` pentru endpointul din China

### 2. Creați o cheie API
1. Creați o cheie API MiniMax din contul dvs. MiniMax
2. Păstrați cheia într-un loc sigur

### 3. Setați variabilele de mediu

#### În Windows (Command Prompt):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### În Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### În macOS/Linux:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Configurare și instalare

1. **Clonați proiectul sau navigați la directorul acestuia**

2. **Instalați dependențele**:
   ```cmd
   mvnw clean install
   ```
   În macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   Sau, dacă Maven este instalat global:
   ```cmd
   mvn clean install
   ```

3. **Configurați variabilele de mediu** (consultați secțiunea „Obținerea cheii API” de mai sus)

4. **Porniți serviciul MCP Calculator**:
   Porniți serverul de calculator asociat înaintea clientului. Endpointul său Streamable HTTP
   este `http://127.0.0.1:8080/mcp`.

## Rulați aplicația

În Windows:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

În macOS/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Ce face aplicația

Aplicația demonstrează trei interacțiuni principale cu serviciul de calculator:

1. **Adunare**: Calculează suma dintre 24.5 și 17.3
2. **Rădăcină pătrată**: Calculează rădăcina pătrată a lui 144
3. **Ajutor**: Afișează funcțiile de calculator disponibile

## Rezultatul așteptat

La rularea cu succes, ar trebui să vedeți un rezultat similar cu acesta:
Formularea modelului și alegerile de instrumente pot varia.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Depanare

### Probleme frecvente

1. **"OPENAI_API_KEY variabila de mediu nu este setată"**
   - Setați `OPENAI_API_KEY` în același terminal în care rulați aplicația.
   - Dacă deschideți un terminal nou, setați-o din nou înainte de a rula aplicația.

2. **Conexiunea a fost refuzată la `127.0.0.1:8080`**
   - Asigurați-vă că serviciul MCP de calculator rulează pe portul 8080
   - Verificați dacă un alt serviciu folosește portul 8080

3. **"Autentificarea a eșuat"**
   - Verificați dacă cheia API este validă
   - Verificați dacă `OPENAI_BASE_URL` corespunde endpointului pe care intenționați să îl utilizați

4. **Erori la compilarea Maven**
   - Asigurați-vă că folosiți Java 25 LTS: `java -version`
   - Încercați să curățați compilarea: `mvnw clean`

### Depanare

Pentru a activa jurnalizarea de depanare, adăugați următorul argument JVM la rulare:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Jurnalele pot conține date despre solicitări; folosiți exemple care nu conțin informații sensibile și examinați-le
înainte de a le partaja.

## Configurare

Aplicația este configurată astfel:

- Folosește `MiniMax-M3.1-Flash` în mod implicit; setați `MINIMAX_MODEL_ID=MiniMax-M3` pentru celălalt model actual
  celălalt model actual
- Păstrează valorile vechi sau personalizate `MINIMAX_MODEL_ID` configurate explicit;
  disponibilitatea depinde de endpointul dvs.
- Se conectează la `OPENAI_BASE_URL` dacă este setat; în caz contrar folosește `https://api.minimaxi.com/v1` când `MINIMAX_REGION=cn_zh`, sau `https://api.minimax.io/v1` în mod implicit
- Se conectează la serviciul MCP la `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- Folosește un timeout de 60 de secunde pentru solicitări

## Dependențe

Dependențe cheie folosite în acest proiect:
- **LangChain4j**: Pentru integrarea AI și gestionarea instrumentelor
- **LangChain4j MCP**: Pentru compatibilitatea cu Model Context Protocol
- **LangChain4j OpenAI official**: Pentru integrarea API-ului MiniMax compatibil cu OpenAI
- **Spring Boot**: Pentru cadrul aplicației și injectarea dependențelor

## Testare fără acreditări cloud

Rulați `mvn clean verify` pentru a executa testele de solicitări către model folosind mock-uri locale,
precum și un test cu un dispozitiv MCP de testare pentru protocolul actual, care verifică fabrica de clienți folosită în producție. Nu se trimit solicitări către MiniMax sau Azure. Apelurile live către modele necesită propriile
acreditări și nu sunt verificate de suita offline.
propriile acreditări și nu sunt verificate de suita offline.

## Licență

Consultați [licența](../../../../../../LICENSE) din depozit pentru detalii.

## Verificați-vă cunoștințele

Demonstrează testul offline că acreditările furnizorului funcționează? Nu. Apelurile live
necesită propriile acreditări și o implementare disponibilă.

## Rezumat

Clientul conectează un model la instrumentele de calculator expuse de serverul MCP.

## Ce urmează

Continuați cu [folosirea unui server în VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->