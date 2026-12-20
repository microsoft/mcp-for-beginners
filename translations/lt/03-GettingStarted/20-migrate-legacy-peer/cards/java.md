# Java migravimo atmintinė

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite šią atmintinę, norėdami perkelti Java MCP lygiavertį komponentą iš 2025-11-25 redakcijos į
2026-07-28. Aptariamas tik pagrindinių funkcijų atitikimas, nėra plėtinių pratimų.

## Pasirinkite biblioteką

- **Oficialus SDK.** Naudokite MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 API yra `io.modelcontextprotocol.modern.server` (įvesties
  taškas `McpServer`) ir `io.modelcontextprotocol.modern.client` (įvesties taškas
  `McpClient`). Senosios `io.modelcontextprotocol.server` ir
  `io.modelcontextprotocol.client` paketai nepakito ir vis dar palaiko
  ankstesnes redakcijas. Protokolą pasirenkate pasirinkdami paketą. Žr.
  [2.2.0 laidos pastabas](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  ir
  [šiuolaikinio serverio vadovą](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Aiškiai pasirinkite šiuolaikinį protokolą. Nenurodžius
  parametro, serveris arba ryšys naudoja senąjį protokolą:
  - Serveris: `spring.ai.mcp.server.protocol=MODERN`. Žr.
    [MCP 2026-07-28 („Šiuolaikiniai“) serveriai](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Klientas: nustatykite `protocol: MODERN` kiekviename
    `spring.ai.mcp.client.streamable-http.connections.<name>` įvesties taške. Žr.
    [MCP 2026-07-28 („Šiuolaikinius“) ryšius](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** nėra oficialus MCP SDK. SDK
  [sąraše](https://modelcontextprotocol.io/docs/sdk) nurodytas
  `modelcontextprotocol/java-sdk` Java skirtas SDK. LangChain4j pavyzdys neįrodo
  atitikties 2026-07-28 specifikacijai.

## Senasis stateless nėra liepos mėnesio stateless

Senasis SDK stateless serveris (`McpStatelessSyncServer` su
`HttpServletStatelessServerTransport`) palaiko 2025-11-25 ir ankstesnes
redakcijas. Paleidus jį be sesijų, jis netampa 2026-07-28 serveriu.
2.2.0 laidos pastabose nurodoma, kad naujasis protokolas įtrauktas į atskirą paketą, „kad būtų
atskirti šis „šiuolaikinis stateless“ protokolas nuo „senojo stateless“
įgyvendinimo“.

## Kas keičiasi

- Nėra `initialize` rankos paspaudimo. Šiuolaikinis serveris atmeta `initialize`
  su nepalaikomos versijos klaida. Klientai iškviečia `server/discover`arba siunčia
  užklausą tiesiogiai.
- Kiekvienoje užklausoje yra protokolo versija, kliento galimybės ir kliento
  informacija, pateikta `_meta`. Jei apvalkalo nėra, grąžinama Invalid Params (`-32602`), o
  nepalaikomos versijos atveju grąžinama `-32022`.
- Nėra `Mcp-Session-Id` antraštės. Būsena saugoma serverio išduodamuose identifikatoriuose,
  susietuose su iškvietėju.
- HTTP klientai siunčia `Mcp-Method` ir `Mcp-Name`, o serveris juos tikrina
  pagal užklausos turinį (`-32020` jei jie nesutampa).
- Serverio inicijuotas užklausas pakeičia kelių apsikeitimų užklausos: serveris
  grąžina rezultatą su `resultType: "input_required"`. Roots,
  ėminių ėmimas ir registravimas yra
  [pasenusios funkcijos](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Žr.
  [pakeitimų žurnalą](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Lygmuo ir plėtiniai

Java SDK sąraše priskirta 2-ajam [lygmeniui](https://modelcontextprotocol.io/docs/sdk).
SDK [lygmenų puslapyje](https://modelcontextprotocol.io/community/sdk-tiers) nurodoma:
„2-ojo lygmens SDK aktyviai prižiūrimi ir siekia visiškai palaikyti specifikaciją“.
Lygmuo niekada negarantuoja plėtinių palaikymo: tame pačiame puslapyje nurodoma,
kad tokie protokolo plėtiniai kaip Tasks „nėra privalomi nė vienam lygmeniui“. Java SDK
2.2.0 skiltyje „Dar nepalaikoma“ nurodo Tasks, skirtą
[serveriui](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
o skiltyje „Plėtiniai, įskaitant Tasks“ –
[klientui](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Nedarykite išvados, kad Java palaiko plėtinius, remdamiesi šia atmintine.

## Atlikite atitikties patikrą

Java versija
[stateless pagrindinės pamokos](../../17-stateless-core/solution/java/README.md) vykdo
tuos pačius nuo programavimo kalbos nepriklausančius testus kaip Python, TypeScript ir C# sprendimai.
Naudokite Temurin JDK 25.0.5.1+2, Maven 3.9.x ir Python 3.13.17. Paleiskite iš
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Tikimasi:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Protokolo testas:** `Ran 5 tests` ir `OK`.
- **Transkripto testas:** `Ran 1 test` ir `OK`. Testas atkuria visus devynis žingsnius
  bendrame laidiniame transkripte.

Šios patikros apima aptikimą, kiekvienos užklausos apvalkalą ir versijų klaidas,
talpyklos užuominas su fiksuota įrankių tvarka ir su iškvietėju susietą identifikatorių per
dvi replikas. Jos neapima kelių apsikeitimų užklausų,
`subscriptions/listen`, išteklių ar jokių plėtinių.

## Atlikite bandymą su senuoju lygiaverčiu komponentu

Šis [Java bandymas su senuoju lygiaverčiu komponentu](../solution/java/README.md) prijungia SDK 2.2.0
šiuolaikinius ir senuosius klientus prie tų pačių užfiksuotų Python lygiaverčių komponentų, kaip ir Python
sprendimas, ir patikrina duomenų perdavimą. Naudokite tą patį JDK ir Maven bei Python 3.10 arba
naujesnę versiją kaip `python`. Paleiskite iš
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Tikimasi `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Testai
parodė štai ką apie SDK 2.2.0:

- **Automatinio grįžimo prie ankstesnio varianto nėra.** Šiuolaikinis klientas niekada nesiunčia
  `initialize`, o senasis klientas siunčia visada. Pasirinkdami paketą
  pasirenkate laikotarpį, todėl sprendimas grįžta prie ankstesnio varianto tik jums tai pasirinkus.
- **Šiuolaikinis klientas pats netikrina palaikymo.** Pirmiausia iškvieskite `discover()` .
  Jei to nepadarysite, užklausa `tools/call` 2025-11-25 lygiaverčiam komponentui pavyksta be klaidos,
  nes klientas nebuvimą `resultType` laiko užbaigtu atsakymu. Tai aptinka tik
  sekimo patikra.
- **Šiuolaikinis klientas netikrina `structuredContent`** pagal
  `outputSchema`. Sprendimas tikrina naudodamas SDK
  `JsonSchemaValidator`. Senasis klientas tikrina tik tada, kai iškviečiate
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 ir 403 pateikiami kaip `McpHttpStatusException`** su būsenos
  antraštėmis ir turiniu, todėl `WWW-Authenticate` iššūkis išlieka. Sprendimas
  niekada nesiunčia `initialize` po jų.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->