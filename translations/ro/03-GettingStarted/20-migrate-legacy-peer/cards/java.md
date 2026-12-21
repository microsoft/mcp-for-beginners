# Fișă de migrare Java

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți această fișă pentru a migra un peer MCP Java de la revizia 2025-11-25 la
2026-07-28. Acoperă doar paritatea funcționalităților de bază și nu include exerciții despre extensii.

## Alegeți biblioteca

- **SDK oficial.** Folosiți MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  API-ul 2026-07-28 se află în `io.modelcontextprotocol.modern.server` (punctul
  de intrare `McpServer`) și `io.modelcontextprotocol.modern.client` (punctul de intrare
  `McpClient`). Cele vechi `io.modelcontextprotocol.server` și
  `io.modelcontextprotocol.client` pachete au rămas neschimbate și folosesc în continuare
  reviziile mai vechi. Alegeți protocolul alegând pachetul. Consultați
  [notele de lansare ale versiunii 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  și
  [ghidul pentru serverul modern](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Selectați explicit protocolul modern. Fără configurarea
  respective, un server sau o conexiune rămâne la protocolul vechi:
  - Server: `spring.ai.mcp.server.protocol=MODERN`. Consultați
    [MCP 2026-07-28 („Modern”) Servers](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Client: setați `protocol: MODERN` pentru fiecare
    `spring.ai.mcp.client.streamable-http.connections.<name>` punct de intrare. Consultați
    [MCP 2026-07-28 („Modern”) Connections](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** nu este SDK-ul MCP oficial. Lista
  [SDK-urilor](https://modelcontextprotocol.io/docs/sdk) menționează
  `modelcontextprotocol/java-sdk` pentru Java. Un exemplu LangChain4j nu demonstrează conformitatea cu
  2026-07-28.

## Fără stare legacy nu înseamnă fără stare în versiunea din iulie

Serverul fără stare legacy al SDK-ului (`McpStatelessSyncServer` cu
`HttpServletStatelessServerTransport`) folosește revizia 2025-11-25 și reviziile anterioare
. Faptul că îl rulați fără sesiuni nu îl transformă într-un server 2026-07-28.
Notele de lansare ale versiunii 2.2.0 plasează noul protocol într-un pachet separat „pentru a
deosebi acest protocol «modern, fără stare» de implementarea «legacy, fără stare»
”.

## Ce se schimbă

- Nu există `initialize` handshake. Serverul modern respinge `initialize`
  cu o eroare de versiune neacceptată. Clienții apelează `server/discover`sau trimit direct o
  cerere.
- Fiecare cerere include versiunea protocolului, capabilitățile clientului și informațiile
  despre client în `_meta`. Un plic lipsă generează eroarea Invalid Params (`-32602`), iar o versiune
  neacceptată generează `-32022`.
- Nu există un antet `Mcp-Session-Id` . Starea este păstrată în identificatori emiși de server
  care sunt legați de apelant.
- Clienții HTTP trimit `Mcp-Method` și `Mcp-Name`, iar serverul le verifică
  în raport cu corpul cererii (`-32020` în caz de nepotrivire).
- Cererile inițiate de server sunt înlocuite de cereri cu mai multe schimburi: serverul
  returnează un rezultat cu `resultType: "input_required"`. Rădăcinile,
  eșantionarea și jurnalizarea sunt
  [învechite](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Consultați
  [jurnalul modificărilor](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Niveluri și extensii

Java este la nivelul 2 în [lista SDK-urilor](https://modelcontextprotocol.io/docs/sdk).
Pagina despre [nivelurile SDK-urilor](https://modelcontextprotocol.io/community/sdk-tiers) precizează că
SDK-urile de nivelul 2 „sunt întreținute activ și lucrează pentru a oferi suport complet pentru specificație”. Niciun nivel nu garantează suportul pentru extensii: aceeași pagină precizează că
extensiile de protocol, precum Tasks, „nu sunt obligatorii pentru niciun nivel”. SDK-ul Java
2.2.0 menționează Tasks la categoria „Încă nu este acceptat” pentru
server
[și menționează „Extensii, inclusiv Tasks” pentru](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
client
[.](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Nu afirmați că Java acceptă extensii pe baza acestei fișe.

## Rulați verificarea parității

Portarea Java a
[lecției despre nucleul fără stare](../../17-stateless-core/solution/java/README.md) rulează
aceleași teste independente de limbaj ca soluțiile în Python, TypeScript și C# .
Folosiți Temurin JDK 25.0.5.1+2, Maven 3.9.x și Python 3.13.17. Din
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Rezultat așteptat:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Testul de protocol:** `Ran 5 tests` și `OK`.
- **testul de transcriere:** `Ran 1 test` și `OK`. Testul redă toți cei nouă pași
  din transcrierea comună a comunicației.

Aceste verificări acoperă descoperirea, plicul per cerere și erorile de versiune,
indicii de cache cu o ordine fixă a instrumentelor și un identificator legat de apelant între
două replici. Nu acoperă cererile cu mai multe schimburi,
`subscriptions/listen`, resursele sau vreo extensie.

## Rulați exercițiul cu peer-ul vechi

Exercițiul Java cu peer-ul vechi [se conectează](../solution/java/README.md) la aceiași peer-i Python înghețați ca soluția Python, folosind clienții moderni și legacy din SDK 2.2.0, și verifică comunicația. Folosiți același JDK și aceeași versiune de Maven, precum și Python 3.10 sau
o versiune ulterioară, ca în
. Din
Rezultat așteptat `python`. Testele
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

au constatat următoarele despre SDK 2.2.0: `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`Nu există revenire automată
Clientul modern nu trimite niciodată

- **, iar clientul legacy îl trimite întotdeauna. Alegerea pachetului înseamnă.** alegerea epocii, așa că soluția revine la protocolul vechi numai dacă optați explicit.
  `initialize`Clientul modern nu detectează singur protocolul
  Apelați mai întâi
- **. Fără acest pas, o.** cerere `discover()` către un peer 2025-11-25 reușește fără eroare,
  deoarece clientul consideră că absența unui `tools/call` înseamnă că negocierea s-a încheiat. Doar o verificare
  a trasării detectează acest lucru. `resultType` Clientul modern nu validează
  în raport cu
- **. Soluția validează folosind `structuredContent`** al SDK-ului.
  `outputSchema`Clientul legacy validează numai când apelați
  `JsonSchemaValidator`Erorile HTTP 401 și 403 sunt returnate ca
  `enableCallToolSchemaCaching(true)`.
- **cu codul de stare, `McpHttpStatusException`** antetele și corpul, astfel încât provocarea este păstrată. Soluția
  nu trimite niciodată `WWW-Authenticate` după acestea.
  este `initialize` .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->