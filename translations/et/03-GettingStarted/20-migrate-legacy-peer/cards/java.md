# Java migreerimiskaart

> See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasuta seda kaarti Java MCP partneri üleviimiseks redaktsioonilt 2025-11-25 redaktsioonile
2026-07-28. See hõlmab ainult põhifunktsioonide pariteeti ega sisalda laienduste harjutusi.

## Teegi valimine

- **Ametlik SDK.** Kasuta MCP Java SDK-d 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 API asub `io.modelcontextprotocol.modern.server` (sisend
  punktis `McpServer`) ja `io.modelcontextprotocol.modern.client` (sisendpunktis
  `McpClient`). Pärand- `io.modelcontextprotocol.server` ja
  `io.modelcontextprotocol.client` paketid on muutmata ning kasutavad endiselt
  varasemaid redaktsioone. Protokolli valid paketi valimisega. Vaata
  [versiooni 2.2.0 väljalaskemärkmeid](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  ja
  [modernse serveri juhendit](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Vali modernne protokoll selgesõnaliselt. Ilma
  seadistuseta jääb server või ühendus pärandprotokollile:
  - Server: `spring.ai.mcp.server.protocol=MODERN`. Vaata
    [MCP 2026-07-28 („Modern“) servereid](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Klient: määra `protocol: MODERN` igal
    `spring.ai.mcp.client.streamable-http.connections.<name>` sisendpunktil. Vaata
    [MCP 2026-07-28 („Modern“) ühendusi](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** ei ole ametlik MCP SDK. SDK
  [loend](https://modelcontextprotocol.io/docs/sdk) nimetab
  `modelcontextprotocol/java-sdk` Java jaoks. LangChain4j näidis ei tõenda
  vastavust 2026-07-28 spetsifikatsioonile.

## Pärandprotokolli olekuta režiim ei ole juuli olekuta režiim

SDK pärandprotokolli olekuta server (`McpStatelessSyncServer` koos
`HttpServletStatelessServerTransport`) kasutab redaktsiooni 2025-11-25 ja varasemaid
redaktsioone. Ilma seanssideta käitamine ei muuda seda 2026-07-28 serveriks.
Versiooni 2.2.0 väljalaskemärkmetes öeldakse, et uus protokoll paigutati omaette paketti, „et
eristada seda „modernse, olekuta“ protokolli „pärandprotokolli olekuta“
teostusest“.

## Mis muutub

- Puudub `initialize` käepigistus. Modernne server lükkab tagasi `initialize`
  toetamata versiooni veaga. Kliendid kutsuvad `server/discover`või saadavad
  päringu otse.
- Iga päring kannab protokolli versiooni, kliendi võimalusi ja kliendi
  teavet `_meta`. Puuduva ümbrise korral tagastatakse Invalid Params (`-32602`)ning
  toetamata versiooni korral tagastatakse `-32022`.
- Puudub `Mcp-Session-Id` päis. Olek talletatakse serveri väljastatud käepidemetes,
  mis seotakse helistajaga.
- HTTP-kliendid saadavad `Mcp-Method` ja `Mcp-Name`ning server kontrollib neid
  päringu sisu suhtes (`-32020` mittevastavuse korral).
- Serveri algatatud päringud asendatakse mitme edasi-tagasi vooruga päringutega:
  server tagastab tulemuse koos `resultType: "input_required"`ga. Juured,
  diskreetimine ja logimine on
  [aegunud](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Vaata
  [muudatuste logi](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Tase ja laiendused

Java on SDK loendis tasemel 2 [SDK loendis](https://modelcontextprotocol.io/docs/sdk).
SDK [tasemete leht](https://modelcontextprotocol.io/community/sdk-tiers) ütleb, et
2. taseme SDK-sid „hooldatakse aktiivselt ning nendega töötatakse täieliku spetsifikatsioonitoe saavutamise nimel“.
Tase ei taga kunagi laienduste tuge: samal lehel öeldakse, et
protokollilaiendused, nagu Tasks, „ei ole ühegi taseme puhul nõutavad“. Java SDK
2.2.0 loetleb Tasksi jaotises „Veel toetamata“
[serveri](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
ja loetleb „Laiendused, sealhulgas Tasks“
[kliendi](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
jaoks. Ära väida selle kaardi põhjal, et Java toetab laiendusi.

## Pariteedikontrolli käivitamine

Java port
[olekuta režiimi põhiõppetunnist](../../17-stateless-core/solution/java/README.md) käivitab
samad keelest sõltumatud testid nagu Pythoni, TypeScripti ja C# lahendused.
Kasuta Temurin JDK 25.0.5.1+2, Maven 3.9.x-i ja Python 3.13.17. Käivita
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Oodatav tulemus:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Protokollitest:** `Ran 5 tests` ja `OK`.
- **transkripti test:** `Ran 1 test` ja `OK`. Test taasesitab kõik üheksa sammu
  ühises juhtmeprotokolli transkriptis.

Need kontrollid hõlmavad avastamist, päringupõhist ümbrist ja versioonivigu,
fikseeritud tööriistajärjestusega vahemäluvihjeid ning helistajaga seotud käepidet, mis püsib
kahe koopia vahel. Need ei hõlma mitme edasi-tagasi vooruga päringuid,
`subscriptions/listen`ressursse ega ühtegi laiendust.

## Vana partneri harjutuse käivitamine

Java [vana partneri harjutus](../solution/java/README.md) ühendab SDK 2.2.0
modernse ja pärandprotokolli kliendid samade külmutatud Pythoni partneritega nagu Pythoni
lahendus ning kontrollib juhtmeprotokolli. Kasuta sama JDK-d ja Mavenit ning Pythonit 3.10 või
uuemat kui `python`. Käivita
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Oodatav tulemus `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Testid
täheldasid SDK 2.2.0 kohta järgmist:

- **Automaatset varuvariandile üleminekut ei toimu.** Modernne klient ei saada kunagi
  `initialize`ning pärandklient saadab alati. Paketi valimine tähendab
  ajastu valimist, seega läheb lahendus varuvariandile üle ainult siis, kui selle lubad.
- **Modernne klient ei tuvasta seda automaatselt.** Kutsu esmalt `discover()` välja.
  Ilma selleta `tools/call` 2025-11-25 partnerile õnnestub veatult,
  sest klient käsitleb puuduva `resultType` olemasolu täielikuna. Selle tabab vaid jälje
  kontroll.
- **Modernne klient ei valideeri `structuredContent`** väärtust
  `outputSchema`vastu. Lahendus valideerib selle SDK
  `JsonSchemaValidator`abil. Pärandklient valideerib ainult siis, kui kutsud
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 ja 403 tagastatakse `McpHttpStatusException`** koos olekukoodi,
  päiste ja sisuga, nii et `WWW-Authenticate` väljakutse säilib. Lahendus
  ei saada pärast neid `initialize` kunagi

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->