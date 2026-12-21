# Client LLM pentru calculator

> [!NOTE]
> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Folosește LangChain4j 1.24.1 și Spring Boot 4.1.2. Clientul selectează explicit
> `2026-07-28`, așa că nu revine niciodată în mod silențios la un handshake vechi.
> Porniți serverul din capitolul 1, cu transportul `MODERN` din Spring AI 2.1.0.

O aplicație Java care demonstrează cum să folosiți LangChain4j pentru conectarea la un server MCP (Model Context Protocol) pentru calculator, prin API-ul compatibil cu OpenAI de la MiniMax.
Un LLM este un model lingvistic de mari dimensiuni. O definiție a unui instrument îi spune modelului ce
operațiuni sunt disponibile și ce argumente acceptă.

## Ce veți învăța

Conectați un model la un server de calculator și analizați răspunsurile acestuia.

## Cerințe preliminare

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (sau folosiți wrapperul Maven inclus)
- O cheie API MiniMax
- Serverul [de calculator](../../../01-first-server/solution/java/README.md)
  în funcțiune la `http://127.0.0.1:8080/mcp`

Executați comenzile din acest director. Solicitările către furnizor pot genera costuri.
Prompturile și definițiile instrumentelor din exemplu sunt trimise către MiniMax; folosiți
exemple care nu conțin date sensibile dacă le modificați.

Pentru fiecare apel de instrument sugerat de model, verificați numele și argumentele afișate.
Introduceți `y` pentru a aproba apelul; orice alt răspuns sau executarea fără o consolă interactivă
refuză apelul. Aprobarea nu înseamnă că instrumentul este sigur.

## Obțineți o cheie API

Această aplicație folosește API-ul compatibil cu OpenAI de la MiniMax. Urmați acești pași pentru a obține cheia și adresa endpointului:

### 1. Alegeți un endpoint
1. Folosiți `https://api.minimax.io/v1` pentru endpointul global
2. Folosiți `https://api.minimaxi.com/v1` pentru endpointul din China

### 2. Creați o cheie API
1. Creați o cheie API MiniMax din contul dvs. MiniMax
2. Păstrați cheia într-un loc sigur

### 3. Setați variabilele de mediu

#### Pe Windows (Linie de comandă):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### Pe Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### Pe macOS/Linux:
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
   Pe macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   Sau dacă aveți Maven instalat la nivel global:
   ```cmd
   mvn clean install
   ```

3. **Configurați variabilele de mediu** (consultați secțiunea „Obținerea cheii API” de mai sus)

4. **Porniți serviciul MCP pentru calculator**:
   Porniți serverul de calculator asociat înaintea clientului. Endpointul său HTTP Streamable
   este `http://127.0.0.1:8080/mcp`.

## Rulați aplicația

Pe Windows:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Pe macOS/Linux:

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

La rularea cu succes, ar trebui să vedeți un rezultat asemănător cu:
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
   - Asigurați-vă că serviciul MCP pentru calculator rulează pe portul 8080
   - Verificați dacă un alt serviciu folosește portul 8080

3. **"Autentificarea a eșuat"**
   - Verificați dacă cheia API este validă
   - Verificați dacă `OPENAI_BASE_URL` corespunde endpointului pe care intenționați să îl utilizați

4. **Erori la compilarea Maven**
   - Asigurați-vă că utilizați Java 25 LTS: `java -version`
   - Încercați să curățați compilarea: `mvnw clean`

### Depanare

Pentru a activa înregistrarea detaliată în jurnal, adăugați următorul argument JVM la rulare:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Jurnalele pot conține date din solicitări; folosiți exemple care nu conțin date sensibile și verificați-le
înainte de a le partaja.

## Configurare

Aplicația este configurată să:

- Folosească `MiniMax-M3.1-Flash` în mod implicit; setați `MINIMAX_MODEL_ID=MiniMax-M3` pentru
  celălalt model actual
- Păstreze valorile legacy sau personalizate `MINIMAX_MODEL_ID` configurate explicit;
  disponibilitatea depinde de endpointul dvs.
- Se conecteze la `OPENAI_BASE_URL` atunci când este setat; în caz contrar, să folosească `https://api.minimaxi.com/v1` când `MINIMAX_REGION=cn_zh`sau `https://api.minimax.io/v1` în mod implicit
- Se conecteze la serviciul MCP la `http://127.0.0.1:8080/mcp` (HTTP Streamable)
- Folosească un timeout de 60 de secunde pentru solicitări

## Dependențe

Dependențele principale folosite în acest proiect:
- **LangChain4j**: Pentru integrarea AI și gestionarea instrumentelor
- **LangChain4j MCP**: Pentru compatibilitatea cu Model Context Protocol
- **LangChain4j OpenAI oficial**: Pentru integrarea cu API-ul compatibil cu OpenAI de la MiniMax
- **Spring Boot**: Pentru cadrul aplicației și injectarea dependențelor

## Testare fără acreditări pentru servicii cloud

Rulați `mvn clean verify` pentru a executa testele solicitărilor către model folosind simulări locale,
precum și un test cu un dispozitiv MCP compatibil cu protocolul actual, care verifică fabrica de clienți
folosită în producție. Nu se efectuează solicitări către MiniMax sau Azure. Apelurile live către model necesită propriile
acreditări și nu sunt validate de suita offline.

## Licență

Consultați [licența](../../../../../../LICENSE) din depozit pentru detalii.

## Verificați-vă cunoștințele

Testul offline demonstrează că acreditările dvs. pentru furnizor funcționează? Nu. Apelurile live
necesită propriile acreditări și o implementare disponibilă.

## Rezumat

Clientul conectează un model la instrumentele de calculator oferite de serverul MCP.

## Ce urmează

Continuați cu [folosirea unui server în VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->