# Nucleu fără stare cu Java

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aflați despre descoperire, metadate per solicitare, handle-uri explicite și
autorizarea între replici cu SDK-ul oficial MCP pentru Java. Citiți
[lecția și avertismentul privind identitatea disponibilă doar local](../../README.md) înainte de a rula modul HTTP
modul.

Acest port folosește doar API-ul modern al SDK-ului, `io.modelcontextprotocol.modern`. Acesta
nu folosește `io.modelcontextprotocol.server` și
`io.modelcontextprotocol.client` pachetele vechi sau Spring. Se comportă la fel ca soluțiile pentru Python,
TypeScript și C# și trece aceleași teste independente de limbaj.

## Cerințe preliminare și configurare

Folosiți Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x și Python 3.13.17 pentru
rulatoarele de teste din biblioteca standard. În acest director:

```powershell
mvn -B -ntp clean verify
```

Aceasta se compilează cu `--release 25`, rulează trei teste JUnit și creează două
arhive JAR executabile: `target\server.jar` și `target\client.jar`. Compilarea tratează
avertismentele ca erori.

Versiunile fixate sunt:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` plus mapperul JSON Jackson 3
  de).
- `tomcat-embed-core` 11.0.29, containerul de servleturi care rulează SDK-ul
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, care scrie jurnalele în stderr, astfel încât STDIO să rămână curat.
- JUnit 6.1.3.

SDK-ul însuși include `reactor-core` 3.9.0-RC1, care este versiunea
`mcp-core` declarată de 2.2.0. Acest exemplu nu o suprascrie.

Fișierele sursă se află în `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` conține cele două instrumente și depozitul comun pentru coșuri:
  handle-uri emise de server și asociate apelantului, o expirare după 300 de secunde și o
  limită de 100 de coșuri.
- `StatelessServer.java` rulează un SDK `McpServer` prin STDIO sau, cu `--http`
  rulează două replici Tomcat în spatele unui gateway.
- `LocalBoundary.java` este un filtru de servlet cu verificări pentru Origin, Host și
  tokenul didactic. Acesta transmite apelantul către SDK prin contextul
  transportului.
- `Gateway.java` este un gateway HTTP de tip round-robin care adaugă un antet `X-Replica` la
  fiecare răspuns.
- `StatelessClient.java` este clientul SDK: descoperire, o sondă pentru versiuni nesuportate, indicii de cache și un handle care continuă pe altă replică.
  și un handle care continuă pe altă replică.

## Rulare

```powershell
java -jar target\client.jar
```

Clientul pornește `target\server.jar` prin STDIO și afișează:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Clientul fixează revizia și efectuează descoperirea propriu-zisă, fără
fallback vechi.

Pentru HTTP, lăsați acest server să ruleze:

```powershell
java -jar target\server.jar --http
```

Afișează `{"url":"http://127.0.0.1:8017/mcp"}`. Folosiți `--port 0` pentru a alege un
port liber. Într-un alt terminal:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Așteptați-vă la `Created on A; continued on B` (sau `B` apoi `A`) și
`Documents: guide`. Opriți serverul cu Ctrl+C.

## Verificare

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

Așteptați-vă la:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Testul de protocol:** cinci teste reușite.
- **Testul transcrierii:** un test reușit care redă toți cei nouă pași ai
  transcrierii comune de pe fir.
- **Inspectorul:** două instrumente listate, în această ordine: `create_basket` apoi
  `add_document`.

Testele își pornesc și își opresc propriile servere. Proveniența API-ului și limitele dovezilor
sunt descrise în [lecție](../../README.md#inspector-and-source-provenance).

## Ce face și ce nu face aici SDK-ul Java

SDK-ul gestionează nucleul protocolului. În acest exemplu, ne bazăm pe el pentru:

- `server/discover` și anvelopa `_meta` per solicitare. O solicitare fără
  `_meta` primește eroarea Invalid Params (`-32602`). O versiune nesuportată primește
  `-32022`, cu versiunile acceptate listate în `data.supported`.
- Indicii de cache. `ToolsFeature.ofSync` implicit `tools/list` la `ttlMs=0` și
  `cacheScope=private`. Depozitul returnează instrumentele într-o ordine fixă.
- Verificarea faptului că antetele `Mcp-Method` și `Mcp-Name` corespund corpului, cu
  `-32020` în caz de nepotrivire.
- Validarea argumentelor instrumentelor și a rezultatelor structurate în raport cu schemele de intrare
  și de ieșire ale fiecărui instrument.
- Verificările antetului Host prin `DefaultServerTransportSecurityValidator`.
- În HTTP, nu există antet de sesiune. Fiecare solicitare este gestionată separat, astfel încât
  gateway-ul o poate trimite către oricare dintre replici.

Exemplul adaugă unele lucruri pe cont propriu, iar unele părți nu sunt implementate:

- **Validarea Origin.** Lecția acceptă doar `http` Origin pentru
  `localhost` sau `127.0.0.1`; originile goale și cele care nu sunt loopback primesc răspunsul 403.
- **Identitatea apelantului.** Maparea dintre tokenul bearer și apelant este cod specific exemplului și
  acceptă doar cele două tokenuri didactice locale documentate. SDK-ul oferă
  `contextExtractor` cârligul care transmite apelantul instrumentelor. Prin STDIO nu există
  antete, așa că apelantul este `local-process`.
- **Sondă pentru versiuni nesuportate.** Clientul SDK trimite întotdeauna propria versiune de protocol.
  Clientul construiește manual anvelopa `1900-01-01` solicitării și o
  trimite prin metoda `exchange` transportului SDK.
- **Replici și gateway.** Ambele replici rulează în aceeași JVM și partajează depozitul de coșuri
  și cheia care sigilează starea solicitării cu mai multe schimburi dus-întors. O flotă de
  procese separate ar avea nevoie de o bază de date și de o cheie comună configurată. Gateway-ul
  este cod specific exemplului, nu face parte din SDK.
- **Netestat.** Solicitările cu mai multe schimburi dus-întors (`input_required`),
  `subscriptions/listen`și resursele sunt acceptate de SDK, dar nu sunt folosite
  în această lecție, așadar testele nu le verifică.
- **Neacceptat.** Extensia Tasks nu este acceptată de SDK-ul Java 2.2.0
  ([server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [client](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Acest exemplu nu pretinde că acceptă extensia.
- **Stabilitatea API-ului.** API-ul modern se poate schimba în versiunile minore până la 3.0.
- **Directoare temporare.** Tomcat creează directoare temporare goale în
  `%TEMP%\mcp-for-beginners-17-java`. Le puteți șterge după rulare.

## Diferențe față de versiunea anterioară

Acestea sunt modificările față de un server Java scris pentru revizia 2025-11-25.
Surse: notele de lansare pentru
[SDK-ul Java 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
și [jurnalul modificărilor specificației](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Pentru modificările API din seria 2.x, consultați
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Alegerea API-ului.** Un server din perioada reviziei 2025-11-25 folosește API-ul vechi
  `io.modelcontextprotocol.server.McpServer`. Acest server folosește
  `io.modelcontextprotocol.modern.server.McpServer`. Protocolul se alege
  prin alegerea pachetului; nimic nu se comută automat.
- **Negocierea inițială.** Schimbul `initialize` și `notifications/initialized` a dispărut. Serverul modern respinge
  cu o eroare de versiune nesuportată. Clienții apelează `initialize` , sau trimit direct o solicitare.
  Versiunea și capabilitățile `server/discover`Acestea erau negociate o singură dată per conexiune. Acum
- **fiecare solicitare le include în.** , iar
  Sesiuni `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`Nu există antet
  `clientInfo`).
- **și nici stare per sesiune..** Serverul nu trimite niciun antet de sesiune. Starea este păstrată în handle-uri emise de server `Mcp-Session-Id` și asociate apelantului.
  Antete HTTP
  Clienții trimit
- **și.** , iar serverul `Mcp-Method` le verifică în raport cu corpul. `Mcp-Name`Cataloage
  Specificațiile înregistrate pe server sunt înlocuite de
- **depozite pe care le implementați, precum.** , cu indicii de cache
  . `McpSyncToolRepository`Solicitări de la server către client
  Eșantionarea, solicitarea de informații, rădăcinile și ping-ul sunt
- **înlocuite de.** rezultate. Rădăcinile, eșantionarea și jurnalizarea sunt
  învechite. `input_required` Opțiunea veche fără stare
  cu

nu este protocolul din 2026-07-28. Acesta folosește în continuare (`McpStatelessSyncServer` reviziile 2025-11-25 și anterioare. Notele de lansare 2.2.0 spun că pachetul modern
`HttpServletStatelessServerTransport`) există „pentru a diferenția acest protocol «modern, fără stare» de implementarea
«veche, fără stare»”. Dacă folosiți Spring AI 2.1.0, selectați explicit modul
; o valoare implicită veche nu face ca un server să fie conform cu
protocolul
`MODERN` 2026-07-28.
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->