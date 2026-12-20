# Būsenos neturintis pagrindas su Java

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sužinokite apie aptikimą, kiekvienos užklausos metaduomenis, aiškias rankenas ir kelių replikų
autorizavimą naudojant oficialų MCP Java SDK. Perskaitykite
[pamoką ir įspėjimą dėl tik vietinės tapatybės](../../README.md) prieš paleisdami HTTP
režimą.

Šiame perkėlime naudojama tik šiuolaikinė SDK API, `io.modelcontextprotocol.modern`. Ji
nenaudoja pasenusio `io.modelcontextprotocol.server` ir
`io.modelcontextprotocol.client` paketų ar Spring. Ji veikia kaip Python,
TypeScript ir C# sprendimai ir išlaiko tuos pačius, nuo kalbos nepriklausomus testus.

## Būtinosios sąlygos ir sąranka

Naudokite Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x ir Python 3.13.17
standartinės bibliotekos testų vykdyklėms. Šiame kataloge:

```powershell
mvn -B -ntp clean verify
```

Tai sukompiliuoja projektą naudojant `--release 25`, paleidžia tris JUnit testus ir sukuria du
paleidžiamus JAR failus: `target\server.jar` ir `target\client.jar`. Kompiliuojant
įspėjimai laikomi klaidomis.

Naudojamos šios versijos:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` ir Jackson 3 JSON
  atvaizdavimo priemonė).
- `tomcat-embed-core` 11.0.29 – servletų konteineris, kuriame veikia SDK
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, kuri registruoja žurnalus stderr, kad STDIO liktų švarus.
- JUnit 6.1.3.

Pats SDK įtraukia `reactor-core` 3.9.0-RC1 – būtent šią versiją
`mcp-core` deklaruoja 2.2.0. Šiame pavyzdyje ji neperrašoma.

Šaltinio failai yra `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` yra du įrankiai ir bendra krepšelių saugykla:
  serverio išduodamos rankenos, susietos su skambinančiuoju, 300 sekundžių galiojimo laikas ir
  100 krepšelių limitas.
- `StatelessServer.java` paleidžia vieną SDK `McpServer` per STDIO arba su `--http`
  paleidžia dvi Tomcat replikas už šliuzo.
- `LocalBoundary.java` yra servletų filtras, tikrinantis Origin, Host ir
  mokomuosius žetonus. Jis perduoda skambinantįjį SDK per transporto
  kontekstą.
- `Gateway.java` yra HTTP šliuzas, kuris pagal apkrovą paeiliui parenka serverius ir prideda `X-Replica` antraštę
  prie kiekvieno atsakymo.
- `StatelessClient.java` yra SDK klientas: aptikimas, nepalaikomos versijos
  patikra, podėlio užuominos ir rankena, kurią galima tęsti kitoje replikoje.

## Paleidimas

```powershell
java -jar target\client.jar
```

Klientas paleidžia `target\server.jar` per STDIO ir išveda:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Klientas užfiksuoja protokolo versiją ir atlieka tikrą aptikimą, nenaudodamas jokio pasenusios versijos
atsarginio varianto.

HTTP atveju palikite šį serverį veikiantį:

```powershell
java -jar target\server.jar --http
```

Jis išveda `{"url":"http://127.0.0.1:8017/mcp"}`. Naudokite `--port 0` norėdami pasirinkti
laisvą prievadą. Kitame terminale:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Tikėkitės `Created on A; continued on B` (arba `B` tada `A`) ir
`Documents: guide`. Sustabdykite serverį paspausdami Ctrl+C.

## Patikra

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

Tikėkitės:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **protokolo testas:** penki sėkmingi testai.
- **transkripto testas:** vienas sėkmingas testas, atkuriantis visus devynis
  bendrojo tinklo transkripto veiksmus.
- **inspektorius:** du išvardyti įrankiai tokia tvarka: `create_basket` tada
  `add_document`.

Testai patys paleidžia ir sustabdo serverius. API kilmė ir įrodymų
apribojimai aprašyti [pamokoje](../../README.md#inspector-and-source-provenance).

## Ką Java SDK čia daro ir ko nedaro

SDK tvarko pagrindinį protokolą. Šiame pavyzdyje jis naudojamas šioms funkcijoms:

- `server/discover` ir kiekvienos užklausos `_meta` apvalkalui. Užklausa be
  `_meta` grąžina Invalid Params (`-32602`). Nepalaikomos versijos atveju grąžinama
  `-32022`su palaikomų versijų sąrašu `data.supported`.
- Podėlio užuominos. `ToolsFeature.ofSync` Numatytosios reikšmės `tools/list` yra `ttlMs=0` ir
  `cacheScope=private`. Saugykla grąžina įrankius nustatyta tvarka.
- Tikrinama, ar `Mcp-Method` ir `Mcp-Name` antraštės sutampa su turiniu; nesutapimo atveju grąžinamas
  `-32020` .
- Įrankio argumentų ir struktūrizuotų rezultatų tikrinimas pagal kiekvieno įrankio įvesties
  ir išvesties schemas.
- Host antraštės patikros per `DefaultServerTransportSecurityValidator`.
- Naudojant HTTP, seanso antraštės nėra. Kiekviena užklausa apdorojama atskirai, todėl
  šliuzas gali ją siųsti į bet kurią repliką.

Kai ką pavyzdyje įgyvendiname patys, o kai kurios dalys neįgyvendintos:

- **Origin tikrinimas.** Pamokoje priimami tik `http` Origin, skirti
  `localhost` arba `127.0.0.1`; tušti ir ne ciklinio ryšio Origin gauna 403 atsakymą.
- **Skambinančiojo tapatybė.** Atvaizdavimas iš bearer žetono į skambinantįjį yra pavyzdinis kodas ir
  priima tik du dokumentuotus vietinius mokomuosius žetonus. SDK pateikia
  `contextExtractor` kabliuką, kuris perduoda skambinantįjį įrankiams. Naudojant STDIO nėra
  antraščių, todėl skambinantysis yra `local-process`.
- **Nepalaikomos versijos patikra.** SDK klientas visada siunčia savo protokolo
  versiją. Klientas rankiniu būdu sukuria `1900-01-01` užklausos apvalkalą ir
  perduoda jį SDK transporto `exchange` metodui.
- **Replikos ir šliuzas.** Abi replikos veikia vienoje JVM ir bendrai naudoja krepšelių
  saugyklą bei raktą, kuriuo užantspauduojama kelių užklausų etapų būsena. Atskiruose
  procesuose veikiančiam serverių ūkiui reikėtų duomenų bazės ir sukonfigūruoto bendro rakto. Šis
  šliuzas yra pavyzdinis kodas, o ne SDK dalis.
- **Neišbandyta.** Kelių užklausų etapų užklausas (`input_required`),
  `subscriptions/listen`ir išteklius SDK palaiko, tačiau jie šioje pamokoje nenaudojami,
  todėl testai jų netikrina.
- **Nepalaikoma.** Java SDK 2.2.0 nepalaiko Tasks plėtinio
  ([serveryje](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [kliente](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Šiame pavyzdyje neteigiamas plėtinio palaikymas.
- **API stabilumas.** Iki 3.0 versijos šiuolaikinė API gali keistis mažosios versijos leidimuose.
- **Laikinieji katalogai.** Tomcat sukuria tuščius laikinuosius katalogus po
  `%TEMP%\mcp-for-beginners-17-java`. Juos galite ištrinti paleidę programą.

## Perėjimo skirtumai

Tai yra pakeitimai, palyginti su Java serveriu, parašytu 2025-11-25 versijai.
Šaltiniai:
[Java SDK 2.2.0 leidimo pastabos](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP serveris (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP klientas (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
ir [specifikacijos pakeitimų žurnalas](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Apie API pakeitimus 2.x serijoje skaitykite
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **API pasirinkimas.** 2025-11-25 laikotarpio serveris naudoja pasenusią
  `io.modelcontextprotocol.server.McpServer`. Šis serveris naudoja
  `io.modelcontextprotocol.modern.server.McpServer`. Protokolą pasirenkate
  pasirinkdami paketą; niekas nepersijungia automatiškai.
- **Ryšio užmezgimas.** Buvo `initialize` ir `notifications/initialized` apsikeičiama.
  Šiuolaikinis serveris atmeta `initialize` ir pateikia nepalaikomos versijos
  klaidą. Klientai iškviečia `server/discover`arba siunčia užklausą tiesiogiai.
- **Galimybės ir versija.** Anksčiau jos būdavo suderinamos vieną kartą per ryšį. Dabar
  kiekviena užklausa jas turi `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, ir
  `clientInfo`).
- **Seansai.** Nebėra `Mcp-Session-Id` antraštės ir seanso būsenos.
  Serveris nesiunčia seanso antraštės. Būsena saugoma serverio išduodamose rankenose,
  susietose su skambinančiuoju.
- **HTTP antraštės.** Klientai siunčia `Mcp-Method` ir `Mcp-Name`, o serveris
  tikrina, ar jos sutampa su turiniu.
- **Katalogai.** Serveryje registruotas specifikacijas pakeičia
  jūsų įgyvendinamos saugyklos, pavyzdžiui, `McpSyncToolRepository`, su podėlio
  užuominomis.
- **Serverio užklausos klientui.** Atranką, duomenų išgavimą, šaknis ir ping
  pakeičia `input_required` rezultatai. Šaknys, atranka ir registravimas yra
  nebenaudojami.

Pasenęs būsenos neturintis režimas (`McpStatelessSyncServer` su
`HttpServletStatelessServerTransport`) nėra 2026-07-28 protokolas. Jis vis dar
naudoja 2025-11-25 ir ankstesnes versijas. 2.2.0 leidimo pastabose teigiama, kad šiuolaikinis
paketas sukurtas „siekiant atskirti šį „šiuolaikinį, būsenos neturintį“ protokolą nuo
„pasenusio, būsenos neturinčio“ įgyvendinimo“. Jei naudojate Spring AI 2.1.0, aiškiai pasirinkite
`MODERN` režimą; numatytasis pasenęs režimas nereiškia, kad serveris atitinka reikalavimus
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->