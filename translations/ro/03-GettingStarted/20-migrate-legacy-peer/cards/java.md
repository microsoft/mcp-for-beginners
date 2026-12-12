# Fișă de migrare Java

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți această fișă pentru a migra un partener MCP Java de la revizia 2025-11-25 la
2026-07-28. Acoperă doar paritatea funcționalităților de bază și nu include exerciții despre extensii.

## Alegeți biblioteca

- **SDK-ul oficial.** Folosiți MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  API-ul 2026-07-28 se află în `io.modelcontextprotocol.modern.server` (punctul
  de intrare `McpServer`) și `io.modelcontextprotocol.modern.client` (punctul de intrare
  `McpClient`). Pachetele vechi `io.modelcontextprotocol.server` și
  `io.modelcontextprotocol.client` au rămas neschimbate și folosesc în continuare
  reviziile mai vechi. Alegeți protocolul alegând pachetul. Consultați
  [notele versiunii 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  și
  [ghidul pentru servere moderne](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Selectați explicit protocolul modern. Fără setarea
  , serverul sau conexiunea rămâne la protocolul vechi:
  - Server: `spring.ai.mcp.server.protocol=MODERN`. Consultați
    [MCP 2026-07-28 („Modern”) Servers](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Client: setați `protocol: MODERN` pentru fiecare
    `spring.ai.mcp.client.streamable-http.connections.<name>` . Consultați
    [MCP 2026-07-28 („Modern”) Connections](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** nu este SDK-ul oficial MCP. Lista
  [SDK-urilor](https://modelcontextprotocol.io/docs/sdk) menționează
  `modelcontextprotocol/java-sdk` pentru Java. Un exemplu LangChain4j nu demonstrează conformitatea cu
  2026-07-28.

## Fără stare în modul vechi nu înseamnă fără stare în versiunea din iulie

Serverul fără stare din SDK-ul vechi (`McpStatelessSyncServer` cu
`HttpServletStatelessServerTransport`) folosește versiunea 2025-11-25 și reviziile anterioare
. Faptul că îl rulați fără sesiuni nu îl transformă într-un server 2026-07-28.
Notele versiunii 2.2.0 plasează noul protocol într-un pachet separat „pentru a
diferenția acest protocol «modern, fără stare» de implementarea «veche, fără stare»”.
»

## Ce se schimbă

- Nu există `initialize` negociere de conexiune. Serverul modern respinge `initialize`
  cu o eroare de versiune nesuportată. Clienții apelează `server/discover`sau trimit direct o
  cerere.
- Fiecare cerere include versiunea protocolului, capabilitățile clientului și informațiile despre client
  în `_meta`. Dacă anvelopa lipsește, se returnează Invalid Params (`-32602`), iar o
  versiune nesuportată returnează `-32022`.
- Nu există un antet `Mcp-Session-Id` . Starea este păstrată în identificatori emişi de server
  care sunt asociați apelantului.
- Clienții HTTP trimit `Mcp-Method` și `Mcp-Name`, iar serverul le verifică
  față de corpul cererii (`-32020` în caz de neconcordanță).
- Cererile inițiate de server sunt înlocuite cu cereri cu mai multe schimburi:
  serverul returnează un rezultat cu `resultType: "input_required"`. Rădăcinile,
  eșantionarea și jurnalizarea sunt
  [marcate ca învechite](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Consultați
  [jurnalul modificărilor](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Nivel și extensii

Java este la nivelul 2 în [lista SDK-urilor](https://modelcontextprotocol.io/docs/sdk).
Pagina despre [nivelurile SDK-urilor](https://modelcontextprotocol.io/community/sdk-tiers) precizează
că SDK-urile de nivel 2 „sunt întreținute activ și lucrează pentru a oferi suport complet pentru specificație”. Niciun nivel nu garantează suportul pentru extensii: aceeași pagină precizează că
extensiile de protocol, precum Tasks, „nu sunt obligatorii pentru niciun nivel”. SDK-ul Java
2.2.0 listează Tasks la „Not Yet Supported” pentru
server
[și listează „Extensions, including Tasks” pentru](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
client
[Nu afirmați că Java acceptă extensii pe baza acestei fișe.](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Rulați verificarea parității

## Portarea Java a

lecției de bază fără stare
[rulează](../../17-stateless-core/solution/java/README.md) aceleași teste independente de limbaj ca soluțiile Python, TypeScript și C
Soluții# Folosiți Temurin JDK 25.0.5.1+2, Maven 3.9.x și Python 3.13.17. Din
Așteptați-vă la:
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Maven

- **Test de protocol:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **și:** `Ran 5 tests` Test de transcriere `OK`.
- **și:** `Ran 1 test` . Testul redă toți cei nouă pași `OK`din transcrierea wire comună.
  Aceste verificări acoperă descoperirea, anvelopa per cerere și erorile de versiune,

indiciile de cache cu o ordine fixă a instrumentelor și un identificator asociat apelantului între
două replici. Nu acoperă cererile cu mai multe schimburi,
, resursele sau vreo extensie.
`subscriptions/listen`Rulați exercițiul cu partenerul vechi

## Exercițiul Java cu partener vechi

conectează clienții modern și vechi ai SDK-ului 2.2.0 la aceiași parteneri Python [înghețați ca în soluția Python și verifică traficul wire. Folosiți același JDK și Maven, precum și Python 3.10 sau](../solution/java/README.md) o versiune ulterioară, ca în
. Din
Așteptați-vă
. Testele `python`au observat următoarele despre SDK-ul 2.2.0:
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Nu există revenire automată `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`Clientul modern nu trimite niciodată
, iar clientul vechi îl trimite întotdeauna. Alegerea pachetului înseamnă

- **alegerea versiunii, astfel că soluția revine la cea veche numai dacă activați explicit această opțiune..** Clientul modern nu detectează singur protocolul
  `initialize`Apelați mai întâi
  . În lipsa acestuia, o
- **cerere către un partener 2025-11-25 reușește fără eroare,.** deoarece clientul consideră că absența lui `discover()` înseamnă că operația s-a încheiat. Numai o verificare
  în urma trasării detectează acest lucru. `tools/call` Clientul modern nu validează
  în raport cu `resultType` . Soluția validează folosind
  al SDK-ului. Clientul vechi validează numai când apelați
- **Răspunsurile HTTP 401 și 403 sosesc ca `structuredContent`** împreună cu codul de stare,
  `outputSchema`antetele și corpul, astfel că provocarea
  `JsonSchemaValidator`rămâne disponibilă. Soluția nu trimite niciodată
  `enableCallToolSchemaCaching(true)`.
- **după acestea. `McpHttpStatusException`** cu
  antetele `WWW-Authenticate` astfel că provocarea
  nu trimite niciodată `initialize` după acestea.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->