<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Rapport om åtgärder i MCP-läroplanen

## Slutsats och omfattning

**Statusen uppdaterades den 3 december 2026 mot `main` på
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Migrerings-PR:erna som beskrivs nedan
(#1277 till #1302) och PR:erna för nybörjarresan (#1318 till #1332) har
slagits samman i `main`; inga andra PR:er var öppna när statusen kontrollerades. Förstapartsexemplen
riktar in sig på MCP `2026-07-28`, med inbyggda belägg för offlinekörning för
omfattningarna nedan. Detta är **inte ett säkerhetsgodkännande eller en certifiering av varje
SDK, distribution, extern integration eller dokumentationskodsnutt**.

Den ursprungliga granskningen började vid `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. Den
kombinerade källvalideringsrevisionen är
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Beläggen per modul nedan
registrerades mot dessa revisioner före sammanslagningen och är **historiska**; de aktuella
värdbaserade beläggen finns i [CI, uppdateringstäckning och
reproducering](#ci-update-coverage-and-reproduction). Den här rapporten ersätter
påståendena om migreringsstatus i den daterade [historiska granskningen](AUDIT_REPORT.md); den
skriver inte om den granskningens ursprungliga resultat.

Modulerna **00 till 12** omfattas. Genererade `translations/` och
`translated_images/` redigerades inte och räknades inte som förstapartsprogram.
Råa autentiserade säkerhetsexporter, det fullständiga larmregistret, källkodens säkerhetsbelägg
och detaljerade kommandologgar finns kvar i begränsade sessionsartefakter, inte i
detta offentliga arkiv.

## Officiell utgångspunkt

Officiella utgåve-/specifikationskällor kontrollerades den 2–3 december 2026. Den
fullständiga historiken över specifikationsutgåvor innehöll ingen nyare stabil revision eller
nyare RC. Den äldre `2026-07-28-RC` är inte den slutliga revisionen.

| Komponent                            | Observerat mål                                          | Officiella belägg                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, slutlig                                      | [Specifikation][spec], [utgåva][spec-release], [ändringslogg][spec-changelog]                |
| Python SDK                           | `mcp==2.3.0`                                             | [Utgåva][python-release]                                                                  |
| TypeScript SDK                       | Modulär klient/server/kärna `2.4.0`; Node-adapter `2.1.2` | [Utgåva][typescript-release]                                                              |
| Äldre monolitiskt TypeScript-paket | `@modelcontextprotocol/sdk` utgåva `1.32.2`             | [Utgåva][legacy-typescript-release]; inte ett monolitiskt SDK `2.4.0`                         |
| C# SDK                               | `ModelContextProtocol` `2.4.0`                           | [Utgåva][csharp-release]                                                                  |
| Java SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rust SDK                             | `rmcp` `3.12.1`                                          | [Utgåva][rust-release]                                                                    |
| Go                                   | Inte tillämpligt                                           | Ingen spårad Go-källkod eller `go.mod` inom omfattningen                                                  |
| MCP Inspector                        | Officiell källkodsversion `2.17.0`                         | [Utgåva][inspector-release]; körning från källkod, inte en lyckad installation av npm-artefakt |
| Säkerhet / auktorisering             | Revision `2026-07-28`                                    | [Säkerhetsvägledning][security-spec], [auktorisering][authorization-spec]                    |

Testade verktygskedjor var Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
körmiljö `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`och Rust `1.100.1`.
Dessa är **testade versioner**, inte belägg för att varje deklarerad minimiversion av körmiljön
fungerar. Verktyg och miljöer isolerades; inga globala körmiljöer, autentiseringsuppgifter,
säkerhetsinställningar eller certifikatvalideringar ändrades.

## Historisk ögonblicksbild av säkerhetsaviseringar och lokal tillämplighet

> **Historisk ögonblicksbild, inte aktuell aviseringsstatus.** Allt i det här avsnittet
> samlades in den 3 december 2026, ungefär 02:00–02:32 UTC, innan
> migrerings-PR:erna slogs samman. Den aktuella aviseringsstatusen har inte kontrollerats på nytt för den här
> rapporten och görs inte gällande här. De sammanslagna ändringarna visar inte att någon
> GitHub-avisering har stängts. En behörig underhållare bör granska fliken Security
> och köra de paginerade frågorna igen (se [återstående arbete för
> operatören](#documentation-and-remaining-operator-work)).

Den slutliga paginerade API-insamlingen den **3 december 2026, cirka 02:00
UTC**, returnerade först samma **185 post-ID:n** som den ursprungliga
insamlingen. Alla sidor samlades in. Viktigt är att slutpunkten som frågades med
`state=open` innehöll **en post som redan hade markerats som åtgärdad den 23 oktober**. En
oberoende upprepad fråga bekräftade denna avvikelse. Räkning av de faktiska posternas
statusar gav **184 öppna aviseringar**, inte 185. Den historiska exporten behålls
utan att den åtgärdade posten tas bort i tysthet. En slutlig fråga klockan **02:32 UTC**
returnerade **182 öppna poster plus den redan åtgärdade posten**. Direkta individuella
API-avläsningar bekräftade att de två andra kritiska posterna som var inaktuella vid utgångsläget åtgärdades
klockan 02:28 UTC. Ingen stängning tillskrivs migrerings-PR:erna, som fortfarande
inte hade slagits samman då.

| Allvarlighetsgrad  | Tidigare öppna | Slutligt öppna | Lokalt nytillkomna utanför det ursprungliga intervallet | Inaktuella vid utgångsläget, åtgärdade under granskningen | Fortfarande inom det ursprungliga intervallet lokalt |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Kritisk  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Hög      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Medel    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Låg       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Totalt** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Detta är **antal aviseringstillfällen**, inte unika rekommendationer eller bevisade exploaterings-
vägar. Avstämningen jämförde varje rekommendations angivna intervall med de ursprungliga
och incheckade integrationslåsfilernas:

- **75** poster har kvarvarande paket utanför sina ursprungliga intervall.
- **98** poster har paket som saknas i de återskapade beroendeträden.
- **9** poster gäller borttagna, föråldrade pakets beroendemanifest.
- **2 poster som först var öppna** var redan åtgärdade vid utgångsläget och
  markerades som åtgärdade av GitHub under ögonblicksbilden.
- **1 ytterligare åtgärdad post** var också redan åtgärdad vid utgångsläget.

Frånvaro är inte ett testresultat: belägg för ersättningsprogram redovisas
separat. En lokal intervalljämförelse är inte en ny fullständig genomsökning av alla aviseringar, ett avvisande av en avisering
eller en stängning hos GitHub. Antalen i push-bannern överensstämde med motsvarande
faktiska öppna statusar, inte med antalet ofiltrerade returnerade rader.

| Källa eller inställning                  | Observerat resultat ((ögonblicksbild))                   | Återstående åtgärd                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Öppna Dependabot-aviseringar / avvisade        | `182` / `0`; en extra åtgärdad post returnerades | Kör den paginerade frågan igen och granska statusarna nu när PR:erna har slagits samman                  |
| Öppna kodskanningsaviseringar          | `0`                                          | Dra inga slutsatser om fullständig skannerkonfiguration utifrån en tom lista                            |
| Arkivets säkerhetsrekommendationer              | `0`                                          | Inte ett bevis på att inga oupptäckta brister finns                                               |
| Aviseringar från hemlighetsskanning             | **OBEKRÄFTAT**, HTTP `404`                   | Administratören måste skilja mellan otillgänglig åtkomst och inaktiverad skanning                  |
| Öppna PR:er skapade av Dependabot       | `0`                                          | Åtgärds-PR:erna förbereddes manuellt, inte av en bot                                   |
| CodeQL-konfiguration för standardinställningar | **OBEKRÄFTAT**, HTTP `403`                   | Administratören måste granska de inställningar som faktiskt gäller                                             |
| Säkerhetsuppdateringar / aviseringsinställningar | **OBEKRÄFTAT**, HTTP `404`                   | Inga inställningar ändrades                                                                  |
| Privat rapportering                  | API:et returnerade `enabled: false`                | Följ [SECURITY.md](SECURITY.md) och MSRC; aktivera inte ett alternativ utan godkännande |

Det privata **aviseringsregistret med 185 rader** innehåller alla 182 poster som var öppna vid
ögonblicksbilden samt de tre poster som redan var åtgärdade vid utgångsläget. Det omfattar källans/ID,
GHSA/CVE, CVSS, paket-/ekosystem, manifest- och ursprungliga rader, exempel, berörda
intervall, första korrigerade version, beroenderelation, bot-PR-status, ålder i UTC,
utgångsläge/aktuella versioner, GitHub-status, åtgärdsgrupp och hantering. Saknade API-
uppgifter anges uttryckligen som **OBEKRÄFTAT**. De tre posterna som var inaktuella vid utgångsläget
tillskrivs inte dessa ändringar och avvisades inte. Inga aktuella stängningar tillskrivs
detta arbete.

### Grupper för beroendeåtgärder

Alla åtta PR:er nedan slogs samman i `main` den 3 december 2026.

| Omfattning                     | Åtgärdade ursprungliga poster | Säkerhets-PR     | Aktuell migrering |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Modul 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Modul 03, inklusive Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Modul 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Modul 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

Modul 04:s fullständiga migrering (#1301) ersätter den minimala äldre beroende-
uppdateringen (#1282); båda har slagits samman. Antalen avser avstämningen mot de ursprungliga intervallen
som registrerades i ögonblicksbilden ovan, och är inte aktuella aviseringsantal.

## Spårare för migrering och inbyggd körning

Alla PR:er i den här tabellen har slagits samman i `main` (den 3 december 2026). De lokala
beläggen registrerades på varje PR:s källkod före sammanslagningen, inte på `main`; den senare
värdbaserade körningen den `main` beskrivs under [CI, uppdateringstäckning och
reproducering](#ci-update-coverage-and-reproduction). **GODKÄND** betyder att den angivna
lokala kontrollen godkändes på den källkod som registrerades. Leverantörsmockar testar SDK-
integrationen utan att bevisa åtkomst till en aktiv leverantör. Delade testsviter och överlappande
inbyggda/Inspector-kontroller ska inte summeras som oberoende program-
antal.

| Modul | Åtgärd och belägg                                                                                                                                                                                                                   | Sammanslagen PR       | Uttrycklig avgränsning                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Korrigerade värd-/klient-/modellroller, identifiering, MRTR, federation och påståenden om datakontroll; fyra lokala referenser och avgränsad Markdown-lint godkända                                                                                           | [#1293][pr1293] | Tre diagram granskade i källform, inte renderade                                                                                  |
| 01     | Ersatte påhittade/föråldrade API:er för fyra språk; C#/Java-kompilering, Python-/JS-inläsning/syntax godkänd; 36 avgränsade utbyten över verklig tråd; slutliga JSON-schemavalideringar                                                                                | [#1302][pr1302] | Inbäddade exempel testades separat; fullständig uppströms överensstämmelse är inte certifierad                                                    |
| 02     | Aktuella OAuth-/säkerhetslärdomar och skyddat exempel med officiellt SDK; ren npm-installation/bygge, 21 tester, separat skyddad Inspector-lista/två anrop                                                                                      | [#1284][pr1284] | Webbläsar-/leverantörs-/CIMD-/molnintegration och slutlig uppdatering av säkerhetsrekommendationer är fortfarande obekräftade                                          |
| 03     | Alla 14 npm-rötter återställs; 13 byggen plus JS-syntax, sex riktade testsviter och 14 centrala protokollkontroller; sju .NET-byggen/delad rökningstestning; sex Java-rötter/19 tester; sex inbyggda Rust-grupper; 46 Python-kontroller                              | [#1289][pr1289] | En tidsgräns för Python-start av underprocess inträffade; en oförändrad fullständig omkörning godkändes; aktiva modeller/identitet/redigerare/distribution ej verifierad |
| 04     | JS/TS, fyra verkliga protokolltester; Python-/paginering, fem tester och båda dokumenterade klienterna; fristående .NET- och Aspire-hanterade HTTP-rökningstester; tre Java-tester och ren verify; åtta Inspector-operationer                                | [#1301][pr1301] | Slutdata är uttryckligen simulerade; molndistribution och slutlig uppdatering av npm-audit är obekräftade                              |
| 05     | Ersatte äldre bakkanaler med uttryckliga aktuella flöden, leverantörsstyrda anrop och körbara exempel; 31 Python-kontroller, fyra Java-tester, offlinekontroller av notebook och fem Inspector-operationer                                      | [#1285][pr1285] | Aktiv Azure/Foundry/sökning/mäklare/kvalitet och NVD-skanning ej verifierade                                                             |
| 06     | Ersatte påhittade standardbiblioteks-/API:er för bidrag med en avgränsad CSV-server; sex tester, dokumenterad klient och Inspector-lista/filteranrop godkänt                                                                                   | [#1296][pr1296] | Ingen URL- eller/filåtkomst; publicering och andra plattformar ej verifierade                                                                 |
| 07     | Ersatte API:er som inte stöds/statistik/efterlevnadspåståenden med tre syntetiska, källförankrade scenarier; nio tester, klient- och Inspector-lista/anrop med decimalförlust godkänt                                                                  | [#1298][pr1298] | Ingen klinisk validitet eller live-EHR/ekonomi/leverantörsanspråk; stöd för extern serverrevision ej verifierat                          |
| 08     | Ersatte ofullständig pseudokod med aktuell dokumentsökning och klientarbetsflöde; sju nya tester, sex bevarade SQLite-sidofilstester och Inspector-lista/sökanrop godkänt                                                               | [#1297][pr1297] | Sidofilen är en vanlig Python-hjälpare, inte en MCP-endpoint                                                                     |
| 09     | Tog bort Chainlit/Semantic Kernel `mcp<2` blockerare; aktuell lokal stdio/standardinställning för HTTP och CLI för avgränsade studieplaner; 11 unittest-kontroller, kompilering och dokumenterade kommandon godkända                                                           | [#1286][pr1286] | Den offentliga Learn-endpointen avvisade modern upptäckt; valfri, uttrycklig äldre interoperabilitet hanteras separat                        |
| 10     | Samordnade aktuella SDK-labbar och tog bort föråldrade medföljande Inspector-träd; 17 tester i hash-låsta pip- och frysta uv-miljöer; verkliga lyssnare, Chromium, tillfälligt Git och avlyssnad editorstart; bevis för CLI och faktisk Inspector-GUI | [#1290][pr1290] | Liveinferens, autentiserad Toolkit/Copilot-gränssnitt, extern klon och faktisk editor-GUI ej verifierade                             |
| 11     | Lade till en kanonisk databas/RAG-app för de 13 lektionerna; 39 tester godkända, ett hopp över live-databasen; regressionstest för faktisk upptäckt och kontroller av Inspector-verktyg                                                                                 | [#1283][pr1283] | Live-PostgreSQL/RLS, identitet, inbäddningar, driftsättning och belastning ej verifierade                                                     |
| 12     | Korrigerade verktygsinställningar och kompatibilitet/säkerhetsgränser; lokala och externa mål godkända; befintliga kalkylator- och råa modernitetstester godkända                                                                                   | [#1288][pr1288] | Aktuellt appgränssnitt/OAuth/molnsteg har inte körts                                                                                 |

Den begränsade aktuella inventeringen kompletterar de ursprungliga 77 möjliga rotkatalogerna
med nytillkomna delade testsviter och ersättningsexempel. Den redovisar
deklarerade beroenden separat från testade körmiljöer och observerat
beteende på tråden. Dokumentationslektioner, aggregerade rotkataloger, anteckningsböcker, hjälpfunktioner, klienter och
borttagna startpaket redovisas inte som fristående körbara servrar.
Aktuella SDK-deklarationer och låsfiler bevaras för reproducerbarhet i förhållande till
den dokumenterade inbyggda evidensen, inte som permanenta kompatibilitetsgarantier. Den
gamla begränsningen för standardinställningen i modul 09 `mcp<2` togs bort. Ingen bevarad deklaration
hindrar en korrigering av de ursprungliga varningsintervallen; den slutsatsen ersätter inte
blockerade nya rådgivningsskanningar. Den privata inventeringen av pin-beslut
skiljer faktiska SDK-deklarationer från breda sökträffar på projektnamn eller
egenskaper.

## Ändringar av protokoll- och säkerhetsvägledning

| Krav             | Implementerat eller testat                                                                                                             | Begränsning                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Tillståndslös kärna          | Faktisk upptäckt; begäran `_meta`, serveridentitet, fullständiga resultat; ingen äldre handskakning/sessionsheader i testade moderna sökvägar        | Inte en uttömmande konformitetssvit för uppströms-SDK:n                                                            |
| Transport               | Inbyggda stdio- och Streamable HTTP-klienter/servrar; modern HTTP-routning/resultatkontroller                                                  | Produktionsproxy, webbläsare, driftsättning och ursprungspolicyer behöver miljöspecifik validering              |
| MRTR                    | Faktisk lösning av indata som ägs av klienten/leverantörsintegrering, typade svar och skyddat tillstånd i tillämpliga exempel                 | Integritet innebär inte engångskonsumtion eller idempotens för effekter; exakt auktoriserad återuppspelning kan upprepa en effekt |
| Belägg för upptäckt      | Python-klienter skickar uttryckligen en upptäcktsbegäran, validerar `DiscoverResult`, och tar sedan den i bruk                                                   | Enbart tvingat läge `discover()` kan returnera syntetiska cachade data och utgör inte bevis på trådkommunikation                       |
| Resultat/cachebeteende   | Råa kontroller omfattar `resultType`, cachefält, serveridentitet, deterministisk listning och ogiltiga/saknade indata i namngivna testsviter       | Normalisering i Inspector är inte belägg för varje rått fält                                                 |
| Sidnumrering              | Oföränderlig katalog med 12 resurser, sidor om fyra objekt, validering av markörer, läsbara poster och fel för inaktuella/ogiltiga markörer                  | Inget påstående om produktionssemantik för ögonblicksbilder med flera skrivare                                                      |
| Föråldrade funktioner     | Sampling/Roots/Skillnader i loggning, aktuella ersättningar, prenumerationer som aktiveras uttryckligen/märkning av förlopp och Tasks-tillägg                | Inget påstående om att alla valfria tillägg har driftsatts eller testats                                            |
| OAuth och auktorisering | Ansvar för resursserver kontra klient/leverantörsansvar, målgrupp/utfärdare/omfattningskontroller, ingen vidarebefordran av token, CIMD/PKCE/SSRF-vägledning | Interaktiv utfärdar-integration och produktionskontroller för flera klientorganisationer ej verifierade                              |
| Förtroende och sidoeffekter  | Anroparbunden auktorisering, avgränsade indata, minsta möjliga behörighet, ej betrott verktygsinnehåll och vägledning för avstämning                      | Inget generellt påstående om att handles, annoteringar eller innehållsfilter upprätthåller auktorisering                         |

En sökning efter inaktuella mönster i spårade källfiler gav **19** träffar, som klassificerades i stället för att tas bort urskillningslöst: fyra giltiga anrop till C
stdio-builder, sex påståenden om att# sessionsheaders saknas, ett inbäddat påstående om MRTR-samplingmetoden, en initiering av RSA
nyckelgenerator och sju användningar
i tester av SDK:ns/klass. Dessa fastställer inte äldre trådbeteende. Historiska jämförelser, `ClientSession`
uttryckliga externa kompatibilitetslägen, CLI-alias och förklaringar av
föråldrade funktioner är avsiktligt märkta som sådana.
En avgränsad, oberoende statisk granskning av ändrade produktionsgränser för förtroende

rapporterade
inga nya källsårbarheter med hög konfidens inom det granskade **omfånget
Det var ingen baslinjeomfattande bedömning av körning, beroenden, driftsättning eller formell**. säkerhet. Begränsad evidens behåller begränsningar i SDK:s specialfall; inga
känsliga fynd publicerades som en offentlig säkerhetsrådgivning.
Skannerresultat och luckor

## Kontroll

| Aktuell evidens                           | Förbehåll                                                                                                              | Ursprungliga GitHub-varningsintervall                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Alla 185 ursprungliga ID:n stämdes av mot ögonblicksbilden från 3 december: 182 öppna och tre redan åtgärdade i baslinjen; 182 nyss lokalt åtgärdade    | Historiskt, inte aktuellt varningstillstånd; täcker inte nya rådgivningar och arbetet tillgodoräknas inte med live-stängning       | npm-granskningar         |
| Flera avgränsade granskningar godkändes; flera slutliga uppdateringar returnerade HTTP                      | ; direkta TLS-fel mot endpointen bevarades `429`EJ VERIFIERAT            | **där granskningen misslyckades; tidigare säkerhetsgrafer enbart är inte granskningsresultat för modern migrering** NuGet             |
| Tolv projektskanningar rapporterade inga kända sårbarheter i kontrollerna av kompilerade ägare                           | Inte ett bevis för säkerheten i alla applikationer                                           | Cargo                                                                        |
| Sex inbyggda granskningar godkändes efter åtgärder; informativa underhållsvarningar behölls                           | Matchningar mot rådgivningar och antal GitHub-varningsinstanser är olika mått                                       | Java dependency-check                                     |
| NVD-databas           | API-åtkomst ofullständig/EJ VERIFIERAT                                                                                            | **inte en ren skanning**, Python                                                                             |
| Tidigare inbyggd granskningsinformation bevarad; nya låsta miljöer återställer beroenden och godkänns                          | Beroendekonsistens är inte sårbarhetsskanning; tidigare resultat certifierar inte varje slutlig miljö `pip check`                                  | Valfri källkodskompilering av Inspector |
| Modul 10:s uttryckliga åsidosättningar: granskningar av rot, webb och startprogram gav noll resultat; uppdatering av separat CLI-delprojekt misslyckades | TLS `429`/Källkodsversion, npm-publicering, CLI, GUI och granskning av hela trädet är separata påståenden | CodeQL                           |
| PR-kontrollerna för modul 03 godkände fem språkanalyser; körningen                          | på [`main` godkände alla sex `5fea3b7`][main-codeql] lägger till Actions (Observerade körningar är inget bevis för konfigurationen för hela databasen; inställningarna för standardkonfigurationen är)   | EJ VERIFIERADE **Secrets**       |
| Slutlig skanning av den redigerade arbetskopian hittade en oförändrad, utgången labb-JWT; inga bekräftade aktiva autentiseringsuppgifter; API otillgängligt                         | Inte en kontroll av giltigheten hos aktiva autentiseringsuppgifter eller en fullständig historikskanning; ingen rotation eller omskrivning av historiken         | Inspector CLI-kontroller använde den officiella källkods-committen                      |

. Version
`2069a1a4d8c777360621f4c90c04017012bd5fae`körning fastställdes från den källkoden. Paritet med npm-publiceringen kunde inte fastställas. `2.17.0` Modul 10 dokumenterar snäva, reproducerbara åsidosättningar för valfria verktyg och separat
GUI-bevis; resultaten certifierar inte den oförändrade CLI-trädkatalog som används på andra ställen.
CI, uppdateringstäckning och reproduktion
PR

## lade till inbyggd validering med sökvägsfilter, manifestupptäckt,

[beroendekanter för delade testsviter och Dependabot-täckning. Den har slagits samman till #1281][pr1281] Aktuella belägg från värdmiljön den
Vid
`main`.

### commit `main`

, som omfattar alla `main` migrerings- och nybörjarflödes-PR:er: `5fea3b7f8d0919dd089a52c916daa0c89d44602c`Körningen för
exempelvalidering

- push-händelse; [arbetsflödes-][main-ci] (definition [lyckades: 29 av 29 jobb
  godkända](.github/workflows/samples-ci.yml)) **Dessa omfattar urvalsjobbet samt
  28 inbyggda körningsenheter**. 6 Cargo, 8 Maven, 3 npm, 2 NuGet och 9 pip **. Inget hoppades över.**
  (Körningen för)CodeQL
- godkände alla [sex][main-codeql] analysjobb: Rust, **Actions, Python, JavaScript** TypeScript, Java
  Kotlin och C/. GitHub rapporterade/att händelsen var#; den effektiva konfigurationen för standardinställningarna är fortfarande
  EJ VERIFIERAD `dynamic`se
  **inställningstabellen** (En lokal omkörning med samma commit godkände [infrastrukturregressioner](#historical-security-alert-snapshot-and-local-applicability)).
- den tidigare ögonblicksbilden nedan registrerade 49 **50** . Den fullständiga urvalsrapporten
  (upptäckte åter)ekosystemets
  katalogposter, omfattande **71** spårade/manifest- och låsfiler, **99** körbara enheter och
  medlemmar som täcks **28** av en delad testsvit. **43** De senare nybörjarflödes-PR:erna är mestadels dokumentation, men fyra av dem
  1329 och

ändrade också anteckningsböcker, kod eller tester, och
(#1323, #1325, #PR #1332) 1332 ändrade exempelregistret. Dessa ändringar tillkom efter modulens
spårningsverktygs evidens före sammanslagningen; den lyckade värdkörningen den #täcker dem.
Den körningen fastställer inte åtkomst till aktiva leverantörer, beteende hos grafiska verktyg eller `main` hjälpmedelsteknik, sekretess för Windows-tokenfiler eller varje inbäddat
dokumentationsexempel.
Modul 00, 01 och 12 har ingen värdkörningsenhet; deras evidens utgörs av de
tidigare lokala kontrollerna och kontrollerna inbäddade i innehållet som redovisas ovan, inte av värdmatrisen.
Historisk evidens före sammanslagningen
Vid den tidigare integrerade källkodsögonblicksbilden

### har de ursprungliga granskningskandidaterna uttryckliga klassificeringar.

upptäckta ekosystemets (`a76d99d1…`):

- **77** katalogposter omfattar
- **71** spårade manifest/och låsfiler. **99** inbyggda körningsenheter täcker sig själva och
  medlemmar i delade
- **28** testsviter; ingen av dessa 71 poster har utelämnats i tysthet. **43** infrastrukturregressioner godkändes, bland annat faktisk täckning av Dependabot-YAML
  , fristående klient
- **49** sidnumrering
  routning av hjälpfunktioner och spårade lösnings/sökvägar./Den återskapade statiska inventeringen hittade
  beroendedeklarationer och
- tolkade **72** Python-filer. Syntaxparsning är inte programkörning.
  Antalen använder olika, uttryckliga nämnare. En delad testsvit upprepas inte **96** för varje produktionsprojekt. Alla inbäddade Markdown-exempel körs inte av

arbetsflödet; modul 01:s separata evidens för fyra språk ska inte
redovisas som täckning av värdmatrisen.
Exakta argumentlistor för installation
bygge

och tester per enhet hanteras i/exempelregistret/och förklaras i
[kördokumentationen](../../.github/samples.json) . Saknade kommandon, avslut med felstatus
[och tom testupptäckt leder till fel i stället för att hoppas över.](.github/scripts/README.md)Kommandot ovan skapar en lokal urvalsrapport; genererade loggar
eller autentiserade exporter ska inte checkas in. Python-syntaxkompilering är inte ett paketbygge,

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

och en lyckad väljare innebär inte en lyckad applikationsmatris.
Den
första integrationskörningen

misslyckades på grund av en felaktig sökväg till lösningen i modul 04 [och saknade tidigare manifest för modul 08][initial-ci] 10. De senare tillhandahölls genom
sina migreringar. En andra körning bekräftade felet i sökvägen till lösningen. Det/korrigerades i PR
1281, med en regression som misslyckas före korrigeringen. Den
andra körningen godkände de övriga 28 jobben, inklusive ersättningarna för modul 08 #10.
Den/korrigerade körningen med kombinerade källor
validerade revisionen före sammanslagningen [LYCKADES, 29 av 29 jobb godkända][final-ci] Dessa omfattade upptäckts-
`a76d99d1…`: **och infrastrukturjobbet samt alla**. 28 inbyggda körningsenheter
Inget jobb var **väntande, avbrutet, misslyckat eller överhoppat när slutresultatet lästes av. Dokumenterade**. överhoppade testfall, som fallet med live-databasen, gäller fortfarande; lyckade jobb
fastställer inte täckning av live-integrering eller alla inbäddade dokumentationsexempel.
Integrationshistorik
Modulernas PR:er förbereddes som inbyggda stackar och oberoende PR:er och slogs sedan samman

### till

den 3 december 2026. Den tidigare granskningsordningen behålls som
referens: `main` Inbyggd stack
sedan

- Inbyggd stack **1287**: [#1278][pr1278] , sedan [#1284][pr1284].
- Modul 04:s .NET-svit använder modul 03:s hjälpfunktion. **1299**: [#1279][pr1279], [#1289][pr1289]Inbyggd stack [#1301][pr1301];
  sedan
- De återstående modul-PR:erna var oberoende. Uppdateringar av rotkatalogens historiska dokumentation **1300**: [#1277][pr1277] finns i [#1290][pr1290].
- ; den här rapporten och CI-infrastrukturen finns i
  Bas för stack [#1280][pr1280]ordning
  [#1281][pr1281].

kontroller för head-kö utfördes före registreringen och exakta/eftervillkor verifierades därefter. Registrering av stacken/gjorde inte/i sig att PR:er slogs samman, aktiverade automatisk sammanslagning, avfärdade varningar, ombaserade andra ägares grenar eller ändrade
dem **själva** PR:er, aktiverade automatisk sammanslagning, avfärdade varningar, ombaserade andra ägares grenar eller ändrade
något annat
inställningar. De efterföljande sammanslagningarna finns dokumenterade i PR-historiken.

## Dokumentation och återstående arbete för operatörer

De ursprungligen bekräftade saknade lokala referenserna och inaktuella målen
reparerades eller togs bort via PR:erna för respektive modul. Ersättningslänkarna
kontrollerades, inte gissades. Åtkomstbegränsade/villkorliga mål förblir
uttryckligen overifierade. Belägg från avgränsad lintning innebär inte att hela kodförrådet är felfritt
påstående: kvarstående formateringsproblem, särskilt långa rader i modulerna 01/02/04 och
visst avancerat material, redovisas i de enskilda PR:erna. En fullständig kontroll av Markdown-länkar före sammanslagningen verifierade
lokala referenser **i** dokument **174
Av**. externa mål **gav positiva resultat; åtta är fortfarande**, **441** overifierade på grund av nekade
villkorliga svar, nätverkstimeouter eller två/GitHub-sidor för social navigering som returnerade anonym HTTP 404. Ankare, rå HTML,
körnings-URL:er och beteende i inloggat gränssnitt har inte certifierats. En separat lokal kontroll
av de engelska dokumenten vid den här uppdateringen
utanför (och `translations/` hittade
`translated_images/`) lokala filreferenser **i** dokument **och inga mål som faktiskt saknas; det enda flaggade objektet är ett falskt positivt fynd från en kodblocksstängare**
i
. Den använde en annan `03-GettingStarted/10-advanced/README.md`räknemetod än de historiska siffrorna ovan, så de två uppsättningarna är inte
jämförbara, och externa länkar kontrollerades inte på nytt; de är fortfarande
OVERIFIERADE **för det sammanslagna läget.**
Varje ändrad engelsk Markdown-källfil måste översättas på nytt efter granskning. Varje

PR för en modul och nybörjarresan listar de exakta källsökvägarna; den begränsade
slutliga
ger den samlade listan för migrerings-PR:erna. Den här `retranslation-paths.json` uppdateringen ändrar också
och `README.md`, `changelog.md` Redigera inte genererade översättningar för hand. Vid `REMEDIATION_REPORT.md`.
commiten `main` , har ingen commit `5fea3b7`ändrat
sedan den 2 december 2026, så översatta kopior släpar efter `translations/` de sammanslagna engelska ändringarna. Endast
spåras under `samples-ci.yml` ; översättningsarbetsflödet som
`.github/workflows/`refererar till `AGENTS.md` finns inte i den här checkouten. Underhållsansvariga måste bekräfta den underhållna
Co-op Translator-processen i stället för att anta att genereringen kördes.
Återstående åtgärder kräver en behörig underhållsansvarig eller en godkänd miljö:

Nu när PR:erna har slagits samman kör du om alla paginerade varningsexporter och nya

1. inbyggda rådgivningsskanningar och jämför dem med den historiska ögonblicksbilden ovan.
   Betrakta inte sammanslagna korrigeringar som stängda varningar. Stäm av de tre
   poster som var inaktuella redan i baslinjen innan du avfärdar några varningar.
   Bekräfta inställningarna för hemlighetsskanning, push protection och säkerhetsuppdateringar samt
2. den faktiska CodeQL-täckningen. Följ MSRC vid rapportering av känsliga ärenden.
   Slutför kontroller av aktiv utfärdare
3. PKCE/CIMD, databas/RLS, modell, moln/proxy, gränssnitt och/distribution med godkända resurser och inloggningsuppgifter. Betrakta inte mockar
   eller loopback-fixturer som dessa integrationer.
   Granska begränsningarna i SDK:erna uppströms och beläggen från blockerade skannrar, och verifiera den
4. fullständiga konformitetstestsviten innan du hävdar full konformitet.
   Generera översättningarna på nytt via den underhållna processen och bekräfta att den
5. kördes, eftersom de sammanslagna engelska ändringarna ännu inte återspeglas.
   Sammanfattning

**migrerings- och nybörjarresans ändringar har slagits samman till:** . Vid
`main`, lyckades den värdbaserade Sample-valideringen med `5fea3b7`29 av 29 jobb (och CodeQL:s) sex av sex analyser
(körningar, förstapartsundervisningsexemplen har aktuella) fungerande offlinealternativ och återstående brister har dokumenterats. Det aktuella
läget på fliken Security har inte kontrollerats på nytt för den här rapporten: de 182 öppna varningarna
i den historiska ögonblicksbilden är från tiden före sammanslagningarna och utgör inte ett aktuellt antal.
Fullständig certifiering av distribution, skanning och protokoll
är inte fastställd. **är inte fastställd.**.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[spec-release]:
  https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28
[spec-changelog]:
  https://modelcontextprotocol.io/specification/2026-07-28/changelog
[python-release]:
  https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0
[typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0
[legacy-typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2
[csharp-release]:
  https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0
[java-release]:
  https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0
[spring-release]:
  https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0
[rust-release]:
  https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1
[inspector-release]:
  https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0
[security-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[authorization-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[initial-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47016674150
[final-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47019905957
[main-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840
[main-codeql]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357
[pr1277]: https://github.com/microsoft/mcp-for-beginners/pull/1277
[pr1278]: https://github.com/microsoft/mcp-for-beginners/pull/1278
[pr1279]: https://github.com/microsoft/mcp-for-beginners/pull/1279
[pr1280]: https://github.com/microsoft/mcp-for-beginners/pull/1280
[pr1281]: https://github.com/microsoft/mcp-for-beginners/pull/1281
[pr1282]: https://github.com/microsoft/mcp-for-beginners/pull/1282
[pr1283]: https://github.com/microsoft/mcp-for-beginners/pull/1283
[pr1284]: https://github.com/microsoft/mcp-for-beginners/pull/1284
[pr1285]: https://github.com/microsoft/mcp-for-beginners/pull/1285
[pr1286]: https://github.com/microsoft/mcp-for-beginners/pull/1286
[pr1288]: https://github.com/microsoft/mcp-for-beginners/pull/1288
[pr1289]: https://github.com/microsoft/mcp-for-beginners/pull/1289
[pr1290]: https://github.com/microsoft/mcp-for-beginners/pull/1290
[pr1293]: https://github.com/microsoft/mcp-for-beginners/pull/1293
[pr1296]: https://github.com/microsoft/mcp-for-beginners/pull/1296
[pr1297]: https://github.com/microsoft/mcp-for-beginners/pull/1297
[pr1298]: https://github.com/microsoft/mcp-for-beginners/pull/1298
[pr1301]: https://github.com/microsoft/mcp-for-beginners/pull/1301
[pr1302]: https://github.com/microsoft/mcp-for-beginners/pull/1302

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->