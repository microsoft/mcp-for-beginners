# Transmiteți prin HTTP progresul calculelor MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rulați un server și un client Java care transmit progresul calculelor prin HTTP.

## Cerințe preliminare

Folosiți Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 și MCP Java SDK 2.2.0.
Parcurgeți mai întâi [lecția despre Streamable HTTP](../../README.md) .

## Ce veți învăța

- Expuneți operații aritmetice ca instrument MCP propriu-zis prin Streamable HTTP.
- Trimiteți notificări de progres înainte de finalizarea unui calcul.
- Consumați progresul transmis în flux și rezultatul final cu SDK-ul oficial.
- Returnați erori explicite ale instrumentului pentru operații nevalide.

**Notă despre versiunea veche:** Demonstrația ad-hoc anterioară `GET /calculate` demonstrația are
fost înlocuită de `POST /mcp`. SSE continuă să încadreze un răspuns POST transmis în flux; nu este
un transport vechi separat și nici o conexiune GET care poate fi reluată.

## Configurare

În directorul `calculator-server` :

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

Serverul se leagă la `127.0.0.1:8080` și acceptă numai antete Host și Origin de tip loopback
. Nu necesită o sesiune sau o negociere de inițializare.
Acest exemplu local nu are autentificare; nu îl expuneți public.

Într-un alt terminal, din `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Pe macOS și Linux, folosiți `/` în căile către fișierele JAR.

## Cum funcționează transmiterea în flux

`CalculatorController.calculate` este o metodă `@McpTool` . Parametrul său îi indică Spring AI să transmită răspunsul în flux.
`McpSyncNotifier` emite notificări de progres înainte ca instrumentul să returneze un
`notifier.progress` rezultat MCP final. SDK-ul gestionează încadrarea HTTP și metadatele solicitării.
Clientul descoperă serverul și apelează:

Veți vedea

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

și un rezultat final `Calculating: 7.0 mul 5.0`, `Calculation complete`al instrumentului, care conține
. Fiecare rezultat include `35.0`. `resultType`.

## Operații și erori

Instrumentul `calculate` necesită o valoare numerică pentru `a`, una numerică pentru `b`și un șir de caractere pentru `op` :
`add`, `sub`, `mul`, sau `div`. Împărțirea la zero și operațiile necunoscute generează
erori ale instrumentului în locul unui rezultat `NaN`.

## Teste

`mvn clean verify` din server pornește un port local aleatoriu și rulează un client cu SDK-ul oficial. Acesta verifică
descoperirea, lista de instrumente, toate cele patru operații,
evenimentele de progres în ordine, cazurile de eroare și listele goale de resurse/și de prompturi.
Nu sunt necesare acreditări sau servicii externe.

Cu serverul în funcțiune, inspectați instrumentul din linia de comandă:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

Folosirea explicită a versiunii protocolului evită valoarea implicită mai veche din Inspector pentru țintele ad-hoc
. Conținutul final al instrumentului este `35.0`.

Clientul folosește `127.0.0.1:8080` drept punct final fix. Dacă portul 8080 este
ocupat, opriți celălalt serviciu dacă vă aparține, apoi porniți serverul. Opriți
aplicațiile apăsând Ctrl+C în terminalele în care rulează.

## Depanare

Dacă clientul nu se poate conecta, verificați dacă serverul rulează pe
`127.0.0.1:8080`. Dacă comenzile Maven nu sunt găsite, instalați Maven 3.9.16 și
verificați dacă se află în calea de căutare.

## Verificați ce ați înțeles

Când primește clientul notificările de progres? În timpul solicitării,
înainte de rezultatul final al instrumentului.

## Rezumat

Serverul transmite notificări de progres înainte de a returna un rezultat al instrumentului.

## Ce urmează

Continuați cu [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->