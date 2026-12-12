# Client Java MCP pentru calculator

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosește SDK-ul oficial MCP pentru Java 2.2.0, gestionat prin Spring AI 2.1.0,
pe Spring Boot 4.1.2.

## Ce veți învăța

- Descoperiți un server și afișați lista instrumentelor sale.
- Apelați fiecare instrument de calculator folosind constructorii de solicitări tipizate ai SDK-ului.
- Trimiteți solicitări HTTP independente, fără sesiune sau negociere inițială.

## Cerințe preliminare

- Java 25 LTS, de exemplu Temurin 25.0.5.1+2.
- Maven 3.9.16 sau wrapperul Maven inclus.
- Serverul [calculatorului din capitolul 1](../../../01-first-server/solution/java/README.md)
  care rulează la `http://127.0.0.1:8080/mcp` cu `spring.ai.mcp.server.protocol=MODERN`.
- Consultați [prima lecție despre client](../../README.md).

## Compilare și testare

Din acest director:

```powershell
.\mvnw.cmd clean verify
```

Pe macOS sau Linux, folosiți `./mvnw clean verify`.

## Rulare

Lăsați serverul calculatorului să ruleze într-un alt terminal:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Clientul afișează rezultatele descoperirii, lista instrumentelor și rezultatele pentru adunare,
scădere, înmulțire, împărțire, ridicare la putere, rădăcină pătrată, modulo,
valoare absolută și ajutor. De exemplu, adunarea returnează `5.00 + 3.00 = 8.00`.
Separatorul zecimal depinde de setările regionale.

## Cum funcționează solicitările

`SDKClient.java` folosește pachetele moderne ale SDK-ului oficial:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Creați un client sincron și descoperiți serverul:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Apelați un instrument:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDK-ul furnizează metadate privind versiunea și capabilitățile pentru fiecare solicitare, precum și antetele
`MCP-Protocol-Version`, `Mcp-Method` și `Mcp-Name` HTTP.
Serverul returnează rezultate cu `resultType: "complete"` și metadate de cache
pentru descoperire și liste.

## Depanare

Dacă conexiunea este refuzată, porniți mai întâi serverul din capitolul 1. Dacă descoperirea
eșuează, asigurați-vă că folosește Spring AI 2.1.0 și `MODERN`, nu un mecanism legacy bazat pe sesiuni de
transport.

## Verificați-vă înțelegerea

De ce să porniți separat serverul calculatorului? Acest client se conectează la
endpointul HTTP Streamable al acestuia, în loc să lanseze un proces de server.

## Rezumat

Clientul descoperă un server HTTP activ și apelează instrumentele sale de calculator.

## Ce urmează

Continuați cu [lecția despre clientul LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->