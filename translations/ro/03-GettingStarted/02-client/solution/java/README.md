# Client Java pentru calculator MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosește SDK-ul oficial MCP pentru Java 2.2.0, gestionat prin Spring AI 2.1.0,
pe Spring Boot 4.1.2.

## Ce vei învăța

- Să descoperi un server și să-i enumeri instrumentele.
- Să apelezi fiecare instrument de calculator folosind constructori de solicitări tipizate din SDK.
- Să trimiți solicitări HTTP independente, fără sesiune sau negociere inițială la pornire.

## Cerințe preliminare

- Java 25 LTS, de exemplu Temurin 25.0.5.1+2.
- Maven 3.9.16 sau wrapperul Maven inclus.
- Serverul [serverul de calculator din capitolul 1](../../../01-first-server/solution/java/README.md)
  care rulează la `http://127.0.0.1:8080/mcp` cu `spring.ai.mcp.server.protocol=MODERN`.
- Consultă [prima lecție despre client](../../README.md).

## Construire și testare

Din acest director:

```powershell
.\mvnw.cmd clean verify
```

Pe macOS sau Linux, folosește `./mvnw clean verify`.

## Executare

Lasă serverul de calculator pornit într-un alt terminal:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Clientul afișează descoperirea, lista de instrumente și rezultatele pentru adunare,
scădere, înmulțire, împărțire, ridicare la putere, rădăcină pătrată, modulo,
valoare absolută și ajutor. De exemplu, adunarea returnează `5.00 + 3.00 = 8.00`.
Separatorul zecimal depinde de setările regionale.

## Cum funcționează solicitările

`SDKClient.java` utilizează pachetele moderne ale SDK-ului oficial:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Creează un client sincron și descoperă serverul:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Apelează un instrument:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDK-ul furnizează metadate privind versiunea și capabilitățile pentru fiecare solicitare, precum și
`MCP-Protocol-Version`, `Mcp-Method` și `Mcp-Name` antetele HTTP.
Serverul returnează rezultate cu `resultType: "complete"` și metadate de cache
pentru descoperire și liste.

## Depanare

Dacă conexiunea este refuzată, pornește mai întâi serverul din capitolul 1. Dacă descoperirea
eșuează, asigură-te că folosește Spring AI 2.1.0 și `MODERN`, nu transportul vechi cu sesiuni de
transport.

## Verifică-ți cunoștințele

De ce trebuie pornit separat serverul de calculator? Acest client se conectează la punctul său final
Streamable HTTP, în loc să lanseze un proces de server.

## Rezumat

Clientul descoperă un server HTTP pornit și apelează instrumentele sale de calculator.

## Ce urmează

Continuă cu [lecția despre clientul LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->