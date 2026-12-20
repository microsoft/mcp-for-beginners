# Nucleu fără stare cu Java

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aflați despre descoperire, metadate per solicitare, handle-uri explicite și
autorizarea între replici cu SDK-ul oficial MCP Java. Citiți
[lecția și avertismentul privind identitatea doar locală](../../README.md) înainte de a rula modul
HTTP.

Acest port folosește doar API-ul modern al SDK-ului, `io.modelcontextprotocol.modern`. Nu
folosește `io.modelcontextprotocol.server` și nici pachetele
`io.modelcontextprotocol.client` vechi sau Spring. Se comportă la fel ca soluțiile Python,
TypeScript și C# și trece aceleași teste independente de limbaj.

## Cerințe preliminare și configurare

Folosiți Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x și Python 3.13.17 pentru
runner-ele de testare din biblioteca standard. În acest director:

```powershell
mvn -B -ntp clean verify
```

Aceasta se compilează cu `--release 25`, rulează trei teste JUnit și construiește două
fișiere JAR executabile: `target\server.jar` și `target\client.jar`. Compilarea tratează
avertismentele ca erori.

Versiunile fixate sunt:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` plus mapperul JSON Jackson 3
  de).
- `tomcat-embed-core` 11.0.29, containerul de servleturi în care rulează SDK-ul
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, care scrie în stderr pentru ca STDIO să rămână curat.
- JUnit 6.1.3.

SDK-ul însuși aduce `reactor-core` 3.9.0-RC1, care este versiunea
`mcp-core` declarată de 2.2.0. Acest exemplu nu o suprascrie.

Fișierele sursă se află în `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` conține cele două instrumente și depozitul partajat pentru coșuri:
  handle-uri emise de server și asociate apelantului, o expirare după 300 de secunde și o
  limită de 100 de coșuri.
- `StatelessServer.java` rulează un SDK `McpServer` prin STDIO sau, folosind `--http`
  rulează două replici Tomcat în spatele unui gateway.
- `LocalBoundary.java` este un filtru de servleturi cu verificări pentru Origin, Host și
  tokenul didactic. Transmite apelantul către SDK prin contextul
  transportului.
- `Gateway.java` este un gateway HTTP cu distribuire round-robin, care adaugă un antet `X-Replica` de identificare
  la fiecare răspuns.
- `StatelessClient.java` este clientul SDK: descoperire, o sondă pentru versiunea nesuportată, indicii de cache și un handle care continuă pe altă replică.
  este clientul SDK: descoperire, o sondă pentru versiunea nesuportată, indicii de cache și un handle care continuă pe altă replică.

## Rulare

```powershell
java -jar target\client.jar
```

Clientul lansează `target\server.jar` prin STDIO și afișează:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Clientul fixează revizia și efectuează descoperirea reală, fără revenire la API-ul
vechi.

Pentru HTTP, lăsați acest server să ruleze:

```powershell
java -jar target\server.jar --http
```

Afișează `{"url":"http://127.0.0.1:8017/mcp"}`. Folosiți `--port 0` pentru a alege un port
liber. Într-un alt terminal:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Așteptați `Created on A; continued on B` (sau `B` apoi `A`) și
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
  transcrierii wire partajate.
- **Inspectorul:** două instrumente listate, în această ordine: `create_basket` apoi
  `add_document`.

Testele își lansează și opresc propriile servere. Proveniența API-ului și limitele dovezilor
sunt prezentate în [lecție](../../README.md#inspector-and-source-provenance).

## Ce face și ce nu face aici SDK-ul Java

SDK-ul gestionează nucleul protocolului. Acest exemplu se bazează pe el pentru:

- `server/discover` și anvelopa per solicitare `_meta` O solicitare fără
  `_meta` primește eroarea Invalid Params (`-32602`). O versiune nesuportată primește eroarea
  `-32022`, cu versiunile acceptate enumerate în `data.supported`.
- Indicii de cache. `ToolsFeature.ofSync` are valoarea implicită `tools/list` la `ttlMs=0` și
  `cacheScope=private`. Depozitul returnează instrumentele într-o ordine fixă.
- Verificarea faptului că antetele `Mcp-Method` și `Mcp-Name` corespund corpului, cu
  `-32020` în caz de neconcordanță.
- Validarea argumentelor instrumentelor și a rezultatelor structurate conform schemelor de intrare
  și de ieșire ale fiecărui instrument.
- Verificări ale antetului Host prin `DefaultServerTransportSecurityValidator`.
- În HTTP, nu există antet de sesiune. Fiecare solicitare este gestionată independent, astfel încât
  gateway-ul o poate trimite către oricare dintre replici.

Exemplul adaugă unele elemente, iar altele nu sunt implementate:

- **Validarea Origin.** Lecția acceptă doar origin-uri `http` pentru
  `localhost` sau `127.0.0.1`; origin-urile goale și cele care nu sunt loopback primesc răspunsul 403.
- **Identitatea apelantului.** Maparea tokenului bearer la apelant este cod demonstrativ și
  acceptă doar cele două tokenuri didactice locale documentate. SDK-ul furnizează
  `contextExtractor` hook-ul care transmite apelantul instrumentelor. Prin STDIO nu există
  antete, așadar apelantul este `local-process`.
- **Sondă pentru versiunea nesuportată.** Clientul SDK trimite întotdeauna propria versiune de protocol.
  Clientul construiește manual anvelopa `1900-01-01` solicitării și o
  trimite prin metoda `exchange` transportului SDK-ului.
- **Replici și gateway.** Ambele replici rulează într-o singură JVM și partajează depozitul pentru coșuri
  și cheia care sigilează starea solicitării în mai multe schimburi. O flotă de
  procese separate ar necesita o bază de date și o cheie partajată configurată. Gateway-ul
  este cod demonstrativ, nu face parte din SDK.
- **Nefolosit.** Solicitările în mai multe schimburi (`input_required`),
  `subscriptions/listen`, iar resursele sunt acceptate de SDK, dar nu sunt utilizate
  în această lecție, astfel încât testele nu le verifică.
- **Nesuportat.** Extensia Tasks nu este acceptată de Java SDK 2.2.0
  ([server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [client](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Acest exemplu nu pretinde că oferă suport pentru extensii.
- **Stabilitatea API-ului.** API-ul modern se poate schimba în versiunile minore până la 3.0.
- **Directoare temporare.** Tomcat creează directoare temporare goale sub
  `%TEMP%\mcp-for-beginners-17-java`. Le puteți șterge după o rulare.

## Diferențe la migrare

Acestea sunt modificările față de un server Java scris pentru revizia 2025-11-25.
Surse: notele de lansare ale
[Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
și jurnalul de modificări al [specificației](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Pentru modificările API din seria 2.x, consultați
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Alegerea API-ului.** Un server din perioada reviziei 2025-11-25 folosește API-ul vechi
  `io.modelcontextprotocol.server.McpServer`. Acest server folosește
  `io.modelcontextprotocol.modern.server.McpServer`. Protocolul este ales prin
  alegerea pachetului; nimic nu comută automat.
- **Negocierea inițială.** Schimbul de `initialize` și `notifications/initialized` a fost
  eliminat. Serverul modern respinge `initialize` cu o eroare de versiune nesuportată. Clienții apelează
  , sau trimit direct o solicitare. `server/discover`Capabilități și versiune
- **Acestea erau negociate o singură dată per conexiune. Acum.** fiecare solicitare le include în
  , iar `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`Sesiuni
  `clientInfo`).
- **Nu există.** antet și nici stare per sesiune. `Mcp-Session-Id` Serverul nu trimite niciun antet de sesiune. Starea se află în handle-uri emise de server
  și asociate apelantului.
  Antete HTTP
- **Clienții trimit.** și `Mcp-Method` , iar serverul `Mcp-Name`le verifică în raport cu corpul.
  Cataloage
- **Specificațiile înregistrate pe server sunt înlocuite de.** depozite pe care le implementați, precum
  , cu indicii de `McpSyncToolRepository`cache.
  Solicitări de la server către client
- **Eșantionarea, solicitarea de informații, rădăcinile și ping-ul sunt.** înlocuite de
  rezultate. Rădăcinile, eșantionarea și înregistrarea în jurnal sunt `input_required` depreciate.
  Opțiunea fără stare din API-ul vechi

cu (`McpStatelessSyncServer` nu este protocolul 2026-07-28. Acesta folosește în continuare
`HttpServletStatelessServerTransport`) 2025-11-25 și reviziile anterioare. Notele de lansare 2.2.0 spun că pachetul modern
există „pentru a diferenția acest protocol «modern, fără stare» de
implementarea «veche, fără stare»”. Dacă utilizați Spring AI 2.1.0, selectați explicit
modul; valoarea implicită veche nu face ca un server să fie conform cu
`MODERN` 2026-07-28.
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->