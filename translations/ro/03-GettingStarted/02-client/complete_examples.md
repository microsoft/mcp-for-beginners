# Exemple de clienți MCP autonomi

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aceste exemple autonome completează [tutorialul pentru client](./README.md).
Alegeți un limbaj pentru a vedea cum descoperă un client un server și apelează instrumentele acestuia.
Exemplele nu oferă toate aceleași operațiuni.

## Ce veți învăța

Identificați transportul, porniți un client și examinați rezultatele instrumentelor.

## Cerințe preliminare

Parcurgeți lecțiile [primul server](../01-first-server/README.md) și
[primul client](./README.md) . Instalați mediul de execuție al limbajului și
dependențele listate pentru exemplul ales. Java se conectează la un server deja
în execuție; celelalte exemple își pornesc serverul prin intrarea și ieșirea
standard (stdio).

## Clienți disponibili

### 1. Client Java (`client_example_java.java`)

- **Transport**: HTTP cu flux de date
- **Serverul vizat**: `http://127.0.0.1:8080/mcp`
- **Funcționalități**:
  - Descoperire modernă și capabilități ale serverului
  - Listarea instrumentelor
  - Operații de calculator (adunare, scădere, înmulțire, împărțire, ajutor)
  - Afișează rezultatele instrumentelor

**Pentru a rula:**

Fișierul declară `SDKClient` și utilizează SDK-ul Java modern oficial 2.2.0.
Porniți primul server Java, apoi compilați această copie autonomă cu Java 25
și Maven 3.9.16 din acest director. Acest exemplu PowerShell folosește un director
temporar pentru rezultate, fără a înlocui codul sursă al soluției:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Eliminați acel director temporar după ce ați terminat.
Rezultatul include instrumentele disponibile și rezultatele operațiilor
calculatorului, precum și instrumentul de ajutor.

### 2. Client C# # (`client_example_csharp.cs`)

- **Transport**: stdio (Intrare standardă/Ieșire)
- **Serverul vizat**: Primul server .NET compilat, pornit cu `dotnet`
- **Funcționalități**:
  - Pornirea automată a serverului prin transportul stdio
  - Listarea instrumentelor
  - Instrumentul `add` instrument (SDK-ul C# publică metoda `Add` ca `add`)
  - Extragerea rezultatelor textuale din `CallToolResult`

**Pentru a rula:** utilizați .NET SDK 10.0.404. Din acest director, compilați serverul,
apoi creați un proiect de consolă lângă exemplu:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Lista instrumentelor și `Add 5 + 3 = Sum 8` apar în rezultat.
Alegeți un director nou `csharp-example` ca să nu suprascrieți fișierele existente.

### 3. Client TypeScript (`client_example_typescript.ts`)

- **Transport**: stdio (Intrare standardă/Ieșire)
- **Serverul vizat**: Serverul TypeScript din `01-first-server/solution/typescript`
- **Funcționalități**:
  - Listarea instrumentelor și a instrumentului `add` instrument
  - Listarea și citirea șabloanelor de resurse `greeting://World`
  - Listarea prompturilor și a promptului `review-code` prompt
  - Închide conexiunea, astfel încât procesul să se încheie

**Pentru a rula:** cu Node.js 26.14.0, clientul pornește serverul cu
`node build/index.js`, așa că rulați-l din proiectul TypeScript first-server.
Verificați dacă `src/client_example_typescript.ts` nu există înainte de copiere:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

Rezultatul include `Add 5 + 3 = 8`, o resursă de salut și promptul de revizuire.
Copia rămâne în directorul `src` proiectului first-server.

### 4. Client Python (`client_example_python.py`)

- **Transport**: stdio (Intrare standardă/Ieșire)  
- **Serverul vizat**: Serverul Python din `01-first-server/solution/python`
- **Funcționalități**:
  - Model asincron/await pentru operațiuni
  - Descoperirea instrumentelor și instrumentele `add` și `subtract` instrumente
  - Listarea și citirea șabloanelor de resurse `greeting://World`

**Pentru a rula:** din acest director, utilizați CPython 3.13.17 și un mediu virtual
cu SDK-ul MCP Python instalat. Consultați ghidul
[primului server Python](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

Rezultatul enumeră instrumentele, rezultatele adunării și scăderii, precum și un salut.
Reprezentarea exactă a rezultatelor structurate depinde de SDK.

## Diferențe cheie între implementări

| Limbaj | Transport | Pornirea serverului | Execuție | SDK |
| --- | --- | --- | --- | --- |
| Java | HTTP cu flux de date | Externă | Sincronă | Java MCP SDK |
| C# | stdio | Automată | Asincronă/await | .NET MCP SDK |
| TypeScript | stdio | Automată | Asincronă/await | Node MCP SDK |
| Python | stdio | Automată | AsyncIO | Python MCP SDK |

## Verificați-vă înțelegerea

Care exemplu necesită pornirea separată a unui server? Clientul Java; clienții
stdio își pornesc serverele.

## Rezumat

Acești clienți demonstrează descoperirea și apelarea instrumentelor prin HTTP sau stdio.

## Ce urmează

Continuați cu [lecția despre clienții LLM](../03-llm-client/README.md).

## Depanare

### Probleme frecvente

1. **Conexiune refuzată**: Pentru Java, verificați serverul și punctul final.
2. **Modul negăsit**: Instalați SDK-ul MCP necesar pentru limbajul dvs.
3. **Acces refuzat**: Verificați permisiunile fișierelor pentru transportul stdio
4. **Instrument negăsit**: Verificați dacă serverul implementează instrumentele așteptate

### Sfaturi pentru depanare

1. **Activați jurnalizarea detaliată** în SDK-ul MCP
2. **Verificați jurnalele serverului** pentru mesaje de eroare
3. **Verificați dacă numele și semnăturile instrumentelor** corespund între client și server
4. **Testați mai întâi cu MCP Inspector** pentru a valida funcționalitatea serverului

## Documentație asociată

- [Tutorialul principal despre client](./README.md)
- [Exemple de servere MCP](../01-first-server/README.md)
- [MCP cu integrare LLM](../03-llm-client/README.md)
- [Documentația oficială MCP](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->