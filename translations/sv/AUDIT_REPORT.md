# Granskningsrapport för validering av MCP-kursplan

> **Historisk baslinje, 2 december 2026:** Den här delrapporten bevarar
> de ursprungliga granskningsögonblicksbilderna och exempelutfallen; den är inte en aktuell migrerings-
> statusrapport eller ett säkerhetsgodkännande. Se
> [åtgärdsrapporten](./REMEDIATION_REPORT.md) för efterföljande ändringar, aktuell
> verifieringstäckning och återstående hinder. Den kompletterande rapporten levereras
> separat i [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> dess relativa länk kräver att PR:en integreras.
>
> **Rättelse, 3 december 2026:** Samordningsgranskningens inspektion av
> den faktiska statusen för varje post visade att båda exporter med 185 poster innehöll
> **184 öppna aviseringar** (21 kritiska, 45 höga, 96 medelhöga, 22 låga) och en medelhög
> avisering som redan hade åtgärdats den 23 oktober, före den här granskningen. En oberoende
> paginera­d fråga bekräftade dessa statusar. Push-bannern med 184 aviseringar var
> korrekt; 185 returnerade poster innebar inte 185 öppna aviseringar. Ingen aktiv stängning
> tillskrivs de föreslagna korrigeringarna. De ursprungliga antalen nedan behålls
> som historisk rapportering, inte som korrigerade totaler för aktuellt läge; se
> [åtgärdsrapporten](./REMEDIATION_REPORT.md) för den slutliga avstämningen.
> Avfärdade Dependabot-aviseringar,
> öppna kodskanningsaviseringar och säkerhetsråd för arkivet returnerade alla
> noll; dessa antal fastställer inte skannertäckning. Hemlighetsgranskning
> returnerade HTTP 404 och säkerhetsinställningarna returnerade HTTP 403/404, så dessa
> förblir **EJ VERIFIERADE**. Korrigeringar i öppna PR:er innebär inte att aviseringar har stängts aktivt.

## Sammanfattning

**Status: delvis genomförd; inget säkerhetsgodkännande.** Den här granskningen utgick från
`main` vid `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` den 2 december
2026. Genererade översättningar och översatta bilder undantogs.
Beskrivningarna av korrigeringarna avser de förberedda pull-begärandena, inte ändringar som redan har
slagits samman till `main`.

Den aktuella specifikationen är fortfarande **2026-07-28**. Flera testade exempel
använder den versionen; åtta testade JavaScript-/och TypeScript-servrar förhandlar fortfarande om
2025-11-25. Det är exempel på äldre kompatibilitet, inte implementationer av det aktuella protokollet.
implementationer.

Båda paginerade GitHub-ögonblicksbilderna innehåller **185 öppna Dependabot-aviseringar**.
Inga aviseringar avfärdades, inga pull-begäranden slogs samman och inga hemligheter
roterades. Hemlighetsgranskning var inte åtkomlig; ett tomt svar från kodskanningsaviseringar
fastställer inte att CodeQL täcker arkivet.

| Allvarlighetsgrad | Aktiva före | Aktiva efter | Nya aviseringar utanför ursprungligt intervall lokalt | Redan åtgärdade i den granskade huvudgrenen | Fortfarande berörda eller inte uppgraderade lokalt |
|---|---:|---:|---:|---:|---:|
| Kritiska | 21 | 21 | 4 | 2 | 15 |
| Höga | 45 | 45 | 36 | 0 | 9 |
| Medelhöga | 97 | 97 | 89 | 1 | 7 |
| Låga | 22 | 22 | 20 | 0 | 2 |
| Totalt | 185 | 185 | 149 | 3 | 33 |

Det här är **antal aviseringstillfällen,**, inte unika sårbarheter. Lokala
jämförelser av versionsintervall är inte likvärdiga med GitHub-lösningar, en ny, omfattande genomsökning av säkerhetsråd
eller bevis på exploaterbarhet. GitHub-antalet förblir oförändrat tills
underhållare slår samman tillämpliga ändringar och GitHub räknar om aviseringarna.

Den begränsade kompletterande rapporten innehåller ett register med 185 rader över aviseringar, ursprungliga
och slutliga versionsjämförelser, identifierare för säkerhetsråd, korrigeringsgrupper, enskilda
hinder och den fullständiga inventeringen. Råa autentiserade exporter av aviseringar och
redigerade kandidater från hemlighetsskanningen **publiceras inte i det här
offentliga arkivet**, i enlighet med [SECURITY.md](./SECURITY.md).
Den kompletterande rapporten och kommandobevisen sparas tillsammans med granskningssessionen.

## Baslinje

Officiella källor kontrollerades den **2026-12-02 UTC**. En paketversion är inte en
protokollversion, och ett versionsmeddelande bevisar inte att ett exempel kan byggas.

| Komponent | Senaste observerade stabila version | Källa och förbehåll |
|---|---|---|
| MCP-specifikation | 2026-07-28 | [Specifikations-](https://modelcontextprotocol.io/specification), [version](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [ändringslogg](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Den fullständiga paginerade versionshistoriken innehöll ingen nyare version eller RC; 2026-07-28-RC föregår den slutliga versionen. |
| Python `mcp` | 2.3.0 | [Officiell version](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 eller senare. |
| TypeScript-SDK, uppdelat | 2.4.0 | [Officiell version](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); klient, server, core och server-legacy är separata paket. Node-adapterns version är 2.1.2. |
| Monolitiskt TypeScript `@modelcontextprotocol/sdk` | 1.32.2 | [Officiell version](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Installera inte ett icke-existerande monolitiskt SDK 2.4.0. |
| C# `ModelContextProtocol` | 2.4.0 | [Officiell version](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Körning är fortfarande inte verifierad här. |
| Java-SDK | 2.2.0 | [Officiell version](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Officiell version](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI och det underliggande Java-SDK:t har olika versionsnummer. |
| Rust `rmcp` | 3.12.1 | [Officiell version](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Saknas | Inga spårade Go-beroendemanifest hittades i de granskade engelskspråkiga modulerna. |
| MCP Inspector | version 2.17.0 | [Officiell version](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Den konfigurerade npm-spegeln rapporterade 2.16.0; publiceringsparitet och körning av Inspector 2.17.0 är **EJ VERIFIERADE**. |
| Auktorisering | 2026-07-28 | [Officiella auktoriseringskrav](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Säkerhetsrutiner | 2026-07-28 | [Officiell säkerhetsvägledning](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Aviseringsregister

Det begränsade registret har en rad för varje aktiv avisering, inklusive källa,
nummer, GHSA,/CVE, allvarlighetsgrad och angiven CVSS-poäng, paket, ekosystem, manifest,
modul, berört intervall, korrigerad version, beroenderelation och omfattning,
Dependabot-PR, ålder i UTC-dagar, baslinjeversioner, slutversioner och åtgärdsstatus.
Saknade fält är markerade som **EJ VERIFIERADE**, och har inte härletts.

Exporten omfattar alla sidor med öppna och avfärdade Dependabot-aviseringar, öppna
kodskanningsaviseringar och säkerhetsråd för arkivet. Båda ögonblicksbilderna returnerade:

| Källa | Observerat resultat |
|---|---|
| Öppna Dependabot-aviseringar | 185: 179 npm, 2 pip, 4 Rust |
| Avfärdade Dependabot-aviseringar | 0 |
| Öppna kodskanningsaviseringar | 0; skanneraktivering och språkbevakning ej verifierade |
| Öppna aviseringar från hemlighetsskanning | **EJ VERIFIERAT: HTTP 404**, inaktiverat eller inte åtkomligt |
| Säkerhetsråd för arkivet | 0 |
| Öppna Dependabot-PR:er | 0; inga Dependabot-PR:er att granska eller slå samman |

Tre aktiva aviseringar är inaktuella i förhållande till de granskade `main` låsfilernas innehåll. Det
begränsade appendixet dokumenterar exakta belägg och rekommenderar omräkning innan
ett `inaccurate` avfärdande övervägs. De räknas inte som åtgärdade genom dessa korrigeringar.
De övriga olösta grupperna har en namngiven ägarroll, ett uttryckligt hinder och
en tillfällig riskreducerande åtgärd; arkivet har inte tilldelat någon enskild ägare.

### Förberedda pull-begäranden

| Omfattning | Pull-begäran | Antal ursprungliga aviseringar som åtgärdats | Begränsningar |
|---|---|---:|---|
| Modul 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Alla 12 autentiseringstester godkänns; detta är inte ett påstående om att npm audit är utan anmärkningar. |
| Modul 03 npm och kalkylatorer | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Två platshållarkommandon för tester misslyckas; ren installation av basic-host blockeras; migreringen från äldre SDK är ofullständig. |
| Lås för labb i modul 10 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Två redan korrigerade överblivna låsposter togs också bort; externa Git-/åtgärder i desktop utfördes inte. |

Inbyggd beroendeupplösning via pakethanteraren användes. Befintliga SHA512-integritetsvärden
behölls för oförändrade npm-artefakter. Python-låsningarna bevarar de ursprungliga
offentliga artefakt-URL:erna och hasharna; beroendegraferna stämmer med den inbyggda `uv`
återskapningen. Inga registersökvägar som är specifika för speglar infördes avsiktligt.
Modul 04 har ingen nettoändring av beroenden: det försökta uppdateringssteget löste inte
de återstående aviseringarna.

## Inventering

Den statiska inventeringen innehåller **77 kandidatrotkataloger för/exempellabbar** och **46
beroendemanifest** i modulerna 00 till och med 12. Vissa rötter är övergripande
lektioner eller labbar med inbäddad kod; detta innebär inte att 77 program kan köras oberoende
eller att varje kodblock har inventerats uttömmande.

<!-- audit:inventory-summary -->

| Identifierad typ | Kandidatrotkataloger |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/inbäddade kodavsnitt | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

Den begränsade inventeringen innehåller de efterfrågade fälten per rotkatalog: modul, sökväg,
språk, deklarerad körmiljö, MCP-SDK-deklaration och löst versionstal när
det finns tillgängligt, nämnda och observerade protokollversioner, transportindikatorer, granskningsstatus för
autentisering, testdetektering, granskning av README-/körningssteg samt antal aviseringar
per allvarlighetsgrad. Nyckelordsträffar bevisar uttryckligen inte korrekt auktorisering
eller transportbeteende.

### Versionslåsningar och kompatibilitetsbeslut

- Aktuella modulära TypeScript-paket i autentiseringsexemplet löser till SDK 2.4.0;
  dess manifestintervall är kompatibla med den stabila versionen.
- Testade exempel med monolitiskt SDK 1.x är fortsatt äldre exempel. Behåll deras etiketter tills
  importer, API:er, manifest, klienter och protokollkontroller migreras tillsammans; en
  godkänd TypeScript-version räcker inte.
- Fallstudiens Python- `<2` versionsbegränsning skyddar Chainlit-/kompatibiliteten med Semantic Kernel.
  En ny, begränsad upplösning godkändes `pip-audit`. Att ta bort
  begränsningen utan att testa integrationen är **EJ VERIFIERAT**.
- Rust- `rmcp` deklarationer för 2.1.0 ligger efter den stabila versionen 3.12.1. Java-exempel som använder Spring
  AI 2.0.2 ligger efter 2.1.0. Kompatibilitet och korrigering med dessa begränsningar
  kräver verktygskedjor som saknas; ingen större uppgradering som inte testats genomfördes.
- C-# deklarationer för 2.4.0 överensstämmer med den observerade SDK-baslinjen, men paketåterställning,
  byggen, tester och protokollkörning är fortfarande **EJ VERIFIERADE**.
- Inspector-beroenden innehåller äldre SDK-komponenter och förhandsversioner. Avvikelsen hos
  speglingen gör att vi inte kan hävda att den senaste Inspector installerades.

Det begränsade appendixet innehåller indexet över versionslåsningar i källkodsraderna och besluten.
Omnämnanden i löptext behandlas inte automatiskt som tvingande beroendebegränsningar.

## Specifikationsöverensstämmelse

Statusarna nedan gäller för de **angivna beläggen,**, inte varje förekomst i
arkivet. Korrekt dokumentation är inte detsamma som överensstämmelse vid körning.

<!-- audit:conformance -->

| Krav | Bedömning | Fil-/och radbelägg | Förbehåll |
|---|---|---|---|
| Tillståndslös kärna och metadata för begäranden | Korrekt i vägledningen; äldre kod finns kvar | `01-CoreConcepts/mcp-2026-07-28.md:73` | Sju moderna Python-kontroller för upptäckt godkändes; åtta testade JS-/och TS-mål använder fortfarande den äldre handskakningen. |
| Upptäckt och versionsfel | Korrekt i vägledningen och den testade moderna delmängden | `01-CoreConcepts/mcp-2026-07-28.md:73` | Sju mål avvisade en version som inte stöds med -32022. |
| Routningsrubriker och borttagen GET-/återupptagning | Korrekt i vägledningen; andra HTTP-exempel EJ VERIFIERADE | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | HTTP-autentiseringstesterna godkänns; ingen kontroll av HTTP-överensstämmelse för hela arkivet. |
| MRTR-begäranden och svar för indata | Felaktigt exempel korrigerat | `01-CoreConcepts/mcp-2026-07-28.md:106` | Exemplet använder nu metoden/params och ett objektschema; InputRequiredResult validerades mot MCP 2.3.0-typerna. |
| Obligatoriskt resultType | Förklaring tillagd; den testade delmängden är korrekt | `01-CoreConcepts/mcp-2026-07-28.md:135` | Alla observerade lyckade moderna smoke-test-svar innehåller complete. |
| Borttagna ping- och loggningsmetoder/setLevel | Förklaring tillagd | `01-CoreConcepts/mcp-2026-07-28.md:151` | Loggnivå per begäran dokumenterad; frånvaron av dessa metoder testades inte uttömmande. |
| Uppgifter och tillägg | Korrekt i vägledningen; etiketter i studiehandledningen korrigerade | `01-CoreConcepts/mcp-2026-07-28.md:170` | Experimentella Tasks-integreringar kördes inte fullständigt. |
| Cachefält och deterministiska listor | Ofullständig förklaring korrigerad; den testade delmängden observerad | `01-CoreConcepts/mcp-2026-07-28.md:144` | Moderna cachebara smoke-test-svar granskades; upprepade verktygslistor behöll ordningen inom varje process. |
| Felet -32602 för saknad resurs | Korrekt i vägledningen; körningens felhantering EJ VERIFIERAD | `01-CoreConcepts/mcp-2026-07-28.md:225` | Inget påstående om att grenen för saknad resurs testades för varje server. |
| 3.14 Sampling | Korrekt avvecklingsmeddelande och ersättning | `03-GettingStarted/14-sampling/README.md:4` | Anrop till den leverantörsbaserade ersättningen är OVERIFIERADE utan autentiseringsuppgifter. |
| 5.4 Roots | Korrekt avvecklingsmeddelande och ersättning | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Roots är uttryckligen inte en mekanism för åtkomstkontroll. |
| 5.6 Sampling | Korrekt avvecklingsmeddelande och ersättning | `05-AdvancedTopics/mcp-sampling/README.md:4` | Justering/leverantörsexemplen har inte körts uttömmande. |
| Explicita handtag mellan anrop | Korrekt i guiden; förtydligande om auktorisering har lagts till | `01-CoreConcepts/mcp-2026-07-28.md:93` | Bindning till anropare, auktorisering per åtgärd, förfall och återkallelse har dokumenterats. |
| Värd/klient/server/modellterminologi | Korrekt i de centrala definitioner som granskats; global granskning är OVERIFIERAD | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | En värd skapar klientkomponenter; modellens avsikt utgör inte i sig en MCP-transportimplementering. |

<!-- /audit:conformance -->

Sju Python-mål accepterade identifieringen den 2026-07-28 och avvisade en version som inte stöds
version med `-32022`; åtta JavaScript-/TypeScript-mål förhandlade i stället fram den äldre
motsvarigheten. Upprepade `tools/list` förfrågningar hade stabil ordning inom
varje testad process. Detta bevisar inte ordning mellan instanser eller alla scenarier i
konformitetssviten.

## Exempelresultat

**GODKÄND** nedan betyder att den angivna kontrollen godkändes, inte att alla begärda
scenarier från början till slut godkändes. **ÅTGÄRDAD** anger en reproducerad och korrigerad
defekt. **UNDERKÄND** betyder att en utförd kontroll misslyckades. **BLOCKERAD** betyder att nödvändig
testtäckning är ofullständig. Den fullständiga matrisen per rot följer.

<!-- audit:sample-results -->

| Rot | Utförda kontroller | Status | Förbehåll |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm-paket GODKÄNT | BLOCKERAD | Bygg- och/installationskontroller godkändes; den fullständiga exempel-/integrationen har fortfarande ofullständig testtäckning |
| `03-GettingStarted/01-first-server/solution/dotnet` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/01-first-server/solution/java` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/01-first-server/solution/python` | stdio GODKÄND (2026-07-28) | BLOCKERAD | Stdio-röktestet godkändes; inte en fullständig validering av README-/moln-/HTTP |
| `03-GettingStarted/01-first-server/solution/rust` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/01-first-server/solution/typescript` | npm-paket GODKÄNT; stdio GODKÄND (2025-11-25) | BLOCKERAD | Stdio-röktestet godkändes; inte en fullständig validering av README-/moln-/HTTP |
| `03-GettingStarted/02-client` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/02-client/solution/dotnet` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/02-client/solution/java` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/02-client/solution/python` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/02-client/solution/rust` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/02-client/solution/server` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/02-client/solution/typescript` | npm-paket GODKÄNT; stdio GODKÄND (2025-11-25) | BLOCKERAD | Stdio-röktestet godkändes; inte en fullständig validering av README-/moln-/HTTP |
| `03-GettingStarted/03-llm-client/solution/dotnet` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/03-llm-client/solution/java` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/03-llm-client/solution/python` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/03-llm-client/solution/rust` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm-paket GODKÄNT; stdio GODKÄND (2025-11-25) | BLOCKERAD | Stdio-röktestet godkändes; inte en fullständig validering av README-/moln-/HTTP |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio GODKÄND (2026-07-28) | BLOCKERAD | Stdio-röktestet godkändes; inte en fullständig validering av README-/moln-/HTTP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm-paket GODKÄNT; stdio GODKÄND (2025-11-25) | BLOCKERAD | Stdio-röktestet godkändes; inte en fullständig validering av README-/moln-/HTTP |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/06-http-streaming/solution/python` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/10-advanced/code/python` | stdio GODKÄND (2026-07-28) | BLOCKERAD | Stdio-röktestet godkändes; inte en fullständig validering av README-/moln-/HTTP |
| `03-GettingStarted/10-advanced/code/typescript` | npm-paket UNDERKÄNT | UNDERKÄND | Bygget godkändes; det deklarerade testet är en misslyckad platshållare |
| `03-GettingStarted/11-simple-auth/code/basic/python` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm-paket GODKÄNT | BLOCKERAD | Bygg- och/installationskontroller godkändes; den fullständiga exempel-/integrationen har fortfarande ofullständig testtäckning |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm-paket GODKÄNT | BLOCKERAD | Bygg- och/installationskontroller godkändes; den fullständiga exempel-/integrationen har fortfarande ofullständig testtäckning |
| `03-GettingStarted/11-simple-auth/solution/python` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm-paket GODKÄNT | BLOCKERAD | Bygg- och/installationskontroller godkändes; den fullständiga exempel-/integrationen har fortfarande ofullständig testtäckning |
| `03-GettingStarted/14-sampling/code/python` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/14-sampling/solution/python` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm-paket UNDERKÄNT | UNDERKÄND | Bygget godkändes; det deklarerade testet är en misslyckad platshållare |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm-paket UNDERKÄNT | BLOCKERAD | Ren installation blockerades eftersom en nödvändig artefakt inte var tillgänglig i spegeln |
| `03-GettingStarted/samples/csharp/src` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/samples/java/calculator` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/samples/javascript` | npm-paket GODKÄNT; stdio GODKÄND (2025-11-25) | ÅTGÄRDAD | Reproducerat fel i stdout-protokollet korrigerades; regressionstest för aritmetik och division med noll godkändes |
| `03-GettingStarted/samples/python` | stdio GODKÄND (2026-07-28); 2 pytest-tester och direkta kontroller av protokoll-/funktionen GODKÄNDA | GODKÄND | Calcultatorns stdio-kontroller godkändes; ingen allmän konformitetscertifiering |
| `03-GettingStarted/samples/rust` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `03-GettingStarted/samples/typescript` | npm-paket GODKÄNT; stdio GODKÄND (2025-11-25) | ÅTGÄRDAD | Reproducerat fel i stdout-protokollet korrigerades; regressionstest för aritmetik och division med noll godkändes |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `04-PracticalImplementation/samples/java/containerapp` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `04-PracticalImplementation/samples/javascript` | npm-paket GODKÄNT; stdio GODKÄND (2025-11-25) | BLOCKERAD | Stdio-röktestet godkändes; inte en fullständig validering av README-/moln-/HTTP |
| `04-PracticalImplementation/samples/python` | stdio GODKÄND (2026-07-28) | BLOCKERAD | Stdio-röktestet godkändes; inte en fullständig validering av README-/moln-/HTTP |
| `04-PracticalImplementation/samples/typescript` | npm-paket GODKÄNT; stdio GODKÄND (2025-11-25) | BLOCKERAD | Stdio-röktestet godkändes; inte en fullständig validering av README-/moln-/HTTP |
| `05-AdvancedTopics` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `05-AdvancedTopics/mcp-oauth2-demo` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `05-AdvancedTopics/web-search-mcp` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `08-BestPractices/reliability-sidecars/python` | 6 unittest-fall GODKÄNDA | GODKÄND | Den dokumenterade tillförlitlighetsövningen lokalt testades; ingen integration med värdtjänst påstås |
| `09-CaseStudy/docs-mcp/solution/python` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio GODKÄND (2026-07-28) | BLOCKERAD | Stdio-röktestet godkändes; inte en fullständig validering av README-/moln-/HTTP |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm-paket GODKÄNT | BLOCKERAD | Bygg- och/installationskontroller godkändes; den fullständiga exempel-/integrationen har fortfarande ofullständig testtäckning |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOCKERAD (2026-07-28) | BLOCKERAD | Identifiering och/vädermock godkändes; externa Git- och VS Code-verktyg anropades avsiktligt inte |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm-paket GODKÄNT | BLOCKERAD | Bygg- och/installationskontroller godkändes; den fullständiga exempel-/integrationen har fortfarande ofullständig testtäckning |
| `11-MCPServerHandsOnLabs/00-Introduction` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `11-MCPServerHandsOnLabs/01-Architecture` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `11-MCPServerHandsOnLabs/02-Security` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `11-MCPServerHandsOnLabs/03-Setup` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `11-MCPServerHandsOnLabs/04-Database` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | KÖRNINGSTID OVERIFIERAD; endast statisk inventering | BLOCKERAD | Nödvändig ren installation enbart enligt README, körningstid,/verktygsanrop eller integrationer har inte testats fullständigt |
| `11-MCPServerHandsOnLabs/06-Tools` | EJ VERIFIERAD körning; endast statisk inventering | BLOCKERAD | Krävd ren installation enbart enligt README, körning/av verktygsanrop eller integrationer har inte testats fullständigt |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | EJ VERIFIERAD körning; endast statisk inventering | BLOCKERAD | Krävd ren installation enbart enligt README, körning/av verktygsanrop eller integrationer har inte testats fullständigt |
| `11-MCPServerHandsOnLabs/08-Testing` | EJ VERIFIERAD körning; endast statisk inventering | BLOCKERAD | Krävd ren installation enbart enligt README, körning/av verktygsanrop eller integrationer har inte testats fullständigt |
| `11-MCPServerHandsOnLabs/09-VS-Code` | EJ VERIFIERAD körning; endast statisk inventering | BLOCKERAD | Krävd ren installation enbart enligt README, körning/av verktygsanrop eller integrationer har inte testats fullständigt |
| `11-MCPServerHandsOnLabs/10-Deployment` | EJ VERIFIERAD körning; endast statisk inventering | BLOCKERAD | Krävd ren installation enbart enligt README, körning/av verktygsanrop eller integrationer har inte testats fullständigt |
| `11-MCPServerHandsOnLabs/11-Monitoring` | EJ VERIFIERAD körning; endast statisk inventering | BLOCKERAD | Krävd ren installation enbart enligt README, körning/av verktygsanrop eller integrationer har inte testats fullständigt |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | EJ VERIFIERAD körning; endast statisk inventering | BLOCKERAD | Krävd ren installation enbart enligt README, körning/av verktygsanrop eller integrationer har inte testats fullständigt |

<!-- /audit:sample-results -->

### Kommandon och observerade resultat

| Kontroll | Kommandon | Observerade belägg |
|---|---|---|
| Kontroller av npm-projekt | I vart och ett av 17 projekt: `npm ci --ignore-scripts --no-audit --no-fund`, deklarerade byggen och deklarerade tester där sådana finns | 14 kommandopaket godkändes, 3 misslyckades. De flesta projekt har inga tester. Livscykelskript inaktiverades avsiktligt, så detta innebär inte att varje installationsprocedur i README faktiskt kördes. |
| Regressionstest för räknare | JavaScript `npm test`; TypeScript `npm test` bygger och kör sedan det gemensamma testet | Båda godkändes. Före korrigeringen gjorde starttext på stdout att JSON-tolkningen misslyckades. Alla fyra aritmetikverktyg och division med noll kontrolleras. |
| TypeScript-autentisering | `npm run build` och `npm test` | Bygget och 12 tester godkändes. Inloggning via extern auktoriseringsleverantör testades inte. |
| Python-räknare | `python -m pytest -q`; befintliga `test_calculator.py` | Två pytest-tester och direkta protokoll-/funktionskontroller godkändes. |
| Tillförlitlighetssidevagn | `python -m unittest discover` i dess exempelkatalog | Sex tester godkändes, inklusive fall för omstart/efter fel/och samtidighet. |
| Röktest av stdio-protokollet | Sessionslokala `smoke-stdio.py` startar varje server och skickar JSON-RPC | 14 GODKÄNDA, 1 BLOCKERAD. Upptäckt eller äldre initiering, upprepad listning av verktyg, granskade säkra verktygsanrop, exponerade resurser/mallar och promptar testades. Obligatoriska moderna `resultType` fält och cachefält inspekterades. |
| Python-syntax | Parsa alla spårade engelska Python-filer med `ast.parse` | 39 filer parsades. Detta fastställer inte att körningen är korrekt. |
| Återställning av labblåsning | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Båda slutliga kanoniska låsfilerna återställdes; 38 paket vardera. Röktesterna använde exakt dessa labbmiljöer. |

De avancerade TypeScript- och MCP Apps-my-app-projekten bygger, men deras deklarerade
testskript är felaktiga platshållare. Basic-host kan inte slutföra en ren
installation eftersom den konfigurerade spegeln returnerar 404 för en obligatorisk artefakt.
Dölj inte dessa fel i tysthet och hävda inte att exemplen har testats fullständigt.

Node 24.23.0 och Python 3.13.14 användes i isolerade granskningsverktyg. Värddatorn
hade en .NET-körmiljö men inget .NET SDK, och saknade Java-/Maven- eller Rust-/Cargo-verktygskedja.
Dessa byggen, tester, inbyggda skannrar och kontroller av liveprotokoll är **EJ VERIFIERADE**.
Inga globala ändringar av körmiljö gjordes på den delade datorn.

Molnbaserad kod, avveckling av modeller/tillgänglighet för distribution, Azure-
konfiguration, liveflöden för OAuth-leverantörer, isolering med databas-RLS, interaktion med VS Code
och HTTP-beteende utanför autentiseringstesterna är fortfarande **EJ VERIFIERADE**.
Inga autentiseringsuppgifter tillhandahölls. Det får inte antas att distributionsalias är
kanoniska modell-ID:n. Alla utdrag i README kompilerades eller jämfördes inte med
sin implementation, och saknade röktester lades inte till i alla labb.

## Säkerhetsresultat

### Innehållsgranskning

Den [säkerhetsguiden i källmaterialet](./02-Security/mcp-security-best-practices.md)
omfattar redan validering av tokenmålgrupp, ingen vidarebefordran, anropsbundna handtag,
principen om minsta privilegium, indatagränser, ändringar av verktygsdefinitioner och samtycke till proxyanvändning.
Autentiserings- [exemplet](./02-Security/samples/cimd-dcr-auth/README.md) skiljer mellan
validering hos resursservern och klientens/ansvar för auktoriseringsservern,
föredrar CIMD, dokumenterar PKCE- och SSRF-kontroller samt har testade JWT- och
omfattningstester. Dessa observationer utgör inte en fullständig granskning av alla säkerhetsutdrag.

<!-- audit:security-coverage -->

| Ämne | Bedömning | Fil/radbelägg |
|---|---|---|
| OAuth 2.1 / PKCE | Finns i autentiseringskonfigurationen; liveflöde med leverantör EJ VERIFIERAT | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Metadata för skyddade resurser och resursindikatorer | Finns i autentiseringsvägledningen; samverkan mellan leverantörer EJ VERIFIERAD | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Validering av målgrupp / ingen vidarebefordran | Finns; JWT-/och omfattningstester godkänns i autentiseringsexemplet | `02-Security/mcp-security-best-practices.md:42` |
| Validering av utfärdare enligt RFC 9207 | Villkorsregeln för saknad utfärdare korrigerad; klientens webbläsarflöde EJ VERIFIERAT | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD föredras / DCR föråldrat | Finns; mekanismklassificering testad | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Förväxlad ställföreträdare | Finns; fullständig proxyimplementation EJ VERIFIERAD | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Dokumenteras som auktoriseringsserverns ansvar; implementeringens omfattning EJ VERIFIERAD | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Kapning av sessioner och handtag | Finns för handtag; alla bevarade äldre sessioner EJ VERIFIERADE | `02-Security/mcp-security-best-practices.md:56` |
| Promptinjektion, förgiftning och rug pulls | Gränser/kontroller för metadatändringar finns; effektivitet EJ VERIFIERAD | `02-Security/mcp-security-best-practices.md:76` |
| Minsta privilegium och indatavalidering | Finns; bevisar inte att varje inbäddat exempel tillämpar dem | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / DNS-ombindning | EJ VERIFIERAT för alla HTTP-exempel | `03-GettingStarted/11-simple-auth/README.md:235` |
| Hantering av hemligheter och token/PII-loggning | Delvis skannertäckning; historik och alla loggningsvägar EJ VERIFIERADE | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID och databas-RLS | Utvald text inspekterad; klientisolering och liveflöde för identitet EJ VERIFIERADE | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Den korrigerade vägledningstexten förklarar villkorad avvisning vid saknad`iss` utfärdare,
integritetsskyddat MRTR-tillstånd och auktorisering vid varje hantering av handtag.
Databasen, avancerad OAuth, Entra ID och andra omfattande inbäddade exempel
behöver fortfarande körningstester och semantisk granskning rad för rad. Inget påstående görs om att
all auktorisering, hantering av skal, SQL, filsökvägar, Origin, tokenloggning eller PII
är säker.

### Täckning av kodgranskning

Hjälpverktyget för säkerhetsgranskning som fanns tillgängligt i den här miljön accepterade endast ändrade
filer och avböjde granskning av baslinjen när den ursprungliga diffen var tom. Därför är
dess svar om tom diff **inte** en sårbarhetsbedömning av baslinjen.
Inga nya sårbarheter i källkoden i baslinjen har bekräftats oberoende här.

| # | Allvarlighetsgrad | Fil | Rader | Sårbarhet | Säkerhet |
|---|----------|------|-------|---------------|------------|

En tom tabell visar **ofullständig granskning av baslinjen**, inte att risken i kodförrådet är noll.
Kända beroendeaviseringar listas fullständigt i det begränsade varningsregistret.
Potentiellt känsliga källkodsfynd ska hanteras enligt MSRC, inte via offentliga ärenden.

### Skannrar för beroenden och hemligheter

| Skanner | Resultat | Begränsningar i täckningen |
|---|---|---|
| `npm audit --package-lock-only --json` | Försökt för alla 17 npm-manifest; i stor utsträckning blockerat av HTTP 429 från den konfigurerade granskningstjänsten | En senare granskning av autentiseringsprojektet som lyckades rapporterar fortfarande en olöst känd säkerhetsrådgivning. Direkt åtkomst till registret misslyckades med TLS. Ett misslyckande innebär inte att det saknas sårbarheter; täckningen av nya aviseringar är fortfarande ej verifierad. |
| `pip-audit` | Inga kända sårbarheter i alla fem Python-manifestens/granskade lösningsmål | Räknarmiljön, avancerade krav, begränsade krav för fallstudien och båda exakta frysta labbmiljöerna. Verktygets föråldrade pip uppgraderades först i den isolerade miljön och granskades på nytt. Detta är nya beroendelösningar eller kontroller av exakta miljöer enligt beskrivningen, inte en skanning av alla historiska låsfiler. |
| Inbyggd NuGet-skanning | **EJ VERIFIERAD** | `dotnet list package --vulnerable --include-transitive` kräver det SDK som saknas. |
| OWASP dependency-check | **EJ VERIFIERAD** | Java-/Maven-verktyg saknas. |
| `cargo audit` | **EJ VERIFIERAD** | Rust-/Cargo-verktyg saknas. Fyra Rust-aviseringar är fortfarande dokumenterade. |
| `govulncheck` | Ej tillämpligt | Inga Go-manifest upptäcktes. |
| Gitleaks 8.30.1 | Tre redigerade kandidater från arbetskopian | Privat triage identifierade en shell-substitution som inte innehöll någon hemlighet och två utgångna dokumentations-JWT:er. Giltigheten för signaturerna och om dessa token fortfarande accepteras är inte verifierat; ingen av dem har bekräftats vara en aktiv autentiseringsuppgift. Genererade översättningar, beroenden och byggen undantogs. Git-historiken skannades inte. |

Inga nya bekräftade säkerhetsrådgivningar för applikationen fastställdes utöver det aktiva registret
genom de slutförda kompletterande skanningarna. Ofullständiga inbyggda skanningar innebär att detta inte är
ett bevis för att GitHub hittade alla problem. Om en kandidat är en verklig autentiseringsuppgift ska den behandlas
som komprometterad: ägaren måste omedelbart rotera den och besluta om historiken ska
skrivas om. Kopiera inte tokenvärden till ärenden, PR:er eller den här rapporten.

### Säkerhetsinställningar för kodförrådet

Inställningarna inspekterades enbart; inga ändringar gjordes.

| Inställning | Observation | Rekommenderad åtgärd |
|---|---|---|
| Dependabot-aviseringar | Läsåtkomst till 185 aktiva aviseringar fungerade; inställnings-API:et returnerade HTTP 404 | En administratör bör bekräfta inställningarna och tillåta omberäkning efter sammanslagningar. |
| Säkerhetsuppdateringar | **EJ VERIFIERAT: HTTP 404** | Administratör måste verifiera; att det inte finns några öppna Dependabot-PR:er är inget bevis för att uppdateringar är inaktiverade. |
| Versionsuppdateringar | Inga spårade `.github/dependabot.yml` eller `.yaml` hittades | Lägg till täckning för alla manifestkataloger och ekosystem efter granskning av underhållsansvarig. |
| CodeQL-standardkonfiguration/språk | **EJ VERIFIERAT: HTTP 403**, administratörsbehörighet krävs; inget spårat CodeQL-arbetsflöde hittades | Bekräfta den faktiska konfigurationen och täckningen för de språk som finns. |
| Skanning efter hemligheter/skydd mot push | **EJ VERIFIERAT**: aviseringens API returnerade 404; svar saknade inställningar för kodförrådets säkerhet | Administratören måste skilja mellan inaktiverade funktioner och otillräcklig åtkomst. |
| Privat rapportering av sårbarheter | API:et returnerade uttryckligen `enabled: false` | Bekräfta policyn med de underhållsansvariga; MSRC är den dokumenterade rapporteringsvägen. Aktivera inte en konkurrerande rapporteringsväg utan godkännande. |

## Dokumentationsproblem

Länkkontrollen parsade **158 engelska Markdown-filer**, och hittade **599 lokala
länkförekomster** och **601 unika externa mål** före den nya rapporten.
Den hittade 583 befintliga lokala sökvägar och 16 förekomster av saknade sökvägar. Externa
resultat var 530 nåbara, 34 HTTP 404-/och 410-kandidater bekräftade med GET,
27 overifierade HTTP-svar, 9 nätverksfel och 1 överhoppat exempel på/lokal URL.
En autentiserad 404 eller en 404 som beror på sammanhanget behöver inte innebära att resursen har tagits bort.

<!-- audit:links -->

| Källa | Mål | Resultat |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Sökväg saknas (4 förekomster) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Sökväg saknas (2 förekomster) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Sökväg saknas (2 förekomster) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Sökväg saknas (4 förekomster) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Sökväg saknas (2 förekomster) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Sökväg saknas (2 förekomster) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 404; ersättning EJ VERIFIERAD |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 404; ersättning EJ VERIFIERAD |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 404; ersättning EJ VERIFIERAD |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 404; ersättning EJ VERIFIERAD |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 404; ersättning EJ VERIFIERAD |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 404; ersättning EJ VERIFIERAD |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 404; ersättning EJ VERIFIERAD |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 404; ersättning EJ VERIFIERAD |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 404; ersättning EJ VERIFIERAD |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 404; ersättning EJ VERIFIERAD |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 404; ersättning EJ VERIFIERAD |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 404; ersättning EJ VERIFIERAD |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 404; ersättning EJ VERIFIERAD |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 404; ersättning EJ VERIFIERAD |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; ersättning EJ VERIFIERAD |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; ersättning EJ VERIFIERAD |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; ersättning EJ VERIFIERAD |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; ersättning EJ VERIFIERAD |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; ersättning EJ VERIFIERAD |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; ersättning EJ VERIFIERAD |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; ersättning EJ VERIFIERAD |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; ersättning EJ VERIFIERAD |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; ersättning EJ VERIFIERAD |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; ersättning EJ VERIFIERAD |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; ersättning EJ VERIFIERAD |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; ersättning EJ VERIFIERAD |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; ersättning EJ VERIFIERAD |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; ersättning EJ VERIFIERAD |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; ersättning EJ VERIFIERAD |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; ersättning EJ VERIFIERAD |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; ersättning EJ VERIFIERAD |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; ersättning EJ VERIFIERAD |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; ersättning EJ VERIFIERAD |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; ersättning EJ VERIFIERAD |

<!-- /audit:links -->

Råa HTML-länkar, ankare till rubriker, dynamiskt genererade URL:er och URL:er i
inhägnade exempel kontrollerades inte uttömmande. Det begränsade underlaget innehåller
alla URL-/källmappningar. Ingen ersättnings-URL gissades enbart för att tysta en
kontroll.

Root-README-filen och studiehandledningen länkar nu till granskningen och skiljer mellan äldre
exempel och aktuell SDK-tillgänglighet. Ändringsloggen dokumenterar dessa korrigeringar.
De två kalkylatorernas README-filer beskriver deras faktiska äldre protokoll, testning och
stderr-krav. Övriga kodexempel och hela läroplanstabellen har inte
stämts av uttömmande mot varje ändrad beroendekomponent.

PR #1279 höjer minimiversionerna i README-filerna för first-server, klienten och LLM-klienten i TypeScript
till Node.js 20, i linje med den låsta Hono-adaptern, i stället för att utlovar
kompatibilitet med Node.js 18. Alla låsta Node-motorintervall i dessa projekt
accepterar 20.0.0; detta är en metadata-kontroll, inte körning på Node.js 20.

## Prioriterad åtgärdsplan

| Prioritet | Åtgärd | Ansvarig modul/roll | Insats |
|---|---|---|---|
| Kritisk | Granska och slå samman de tre avgränsade PR:erna och kontrollera sedan aviseringarna igen; utgå inte från att de stängs automatiskt | Underhållare för modulerna 02, 03 och 10 | M |
| Kritisk | Åtgärda återstående grupper av säkerhetsråd och validera varje berörd sökväg; hindren finns i det begränsade registret | Underhållare för modulerna 03, 04 och 10 samt Rust-exemplet | L |
| Hög | Gör en privat triagering av möjliga hemligheter och otillgängliga aviseringar från hemlighetsskanning; rotera endast om en verklig autentiseringsuppgift identifieras | Säkerhetsansvarig för arkivet, ansvariga för autentiseringsuppgifter | M |
| Hög | Slutför grundläggande granskning av källkodssäkerhet, skanningar av inbyggda ekosystem, HTTP-kontroller och moln-/databaskontroller samt rena installationer som endast omfattar README-filer | Alla exempelansvariga | L |
| Hög | Migrera äldre SDK-exempel med regressionstester på protokollnivå; behåll tydliga äldre-beteckningar tills de har verifierats | Modulerna 03, 04, 09 och 10 | L |
| Medel | Ersätt testplatshållare som misslyckas och lägg till saknade röktester; komplettera körningsunderlag för varje exempel | Modul 03 och återstående laborationer | L |
| Medel | Stäm av tre inaktuella aviseringar mot beroendegraferna för standardgrenen innan någon motiverad avskrivning | Säkerhetsadministratör för arkivet | S |
| Medel | Bekräfta säkerhetsinställningarna och lägg till täckning för versionsuppdateringar under granskning av underhållare | Arkivadministratörer | M |
| Låg | Åtgärda bekräftade lokala länkar och verifiera ersättningar för externa URL:er som kan ge 404 | Modulerna 02 till 12 och rotnavigeringen | M |
| Låg | Generera om översättningarna när godkända ändringar i den engelska källtexten har slagits samman | Ansvariga för automatisering av översättningar | S |

## Beslut som kräver mänsklig bedömning

- Utse ansvariga för olösta grupper av aviseringar och ofullständig körning av exempel;
  ansvarsrollerna i den här rapporten tilldelas inte namngivna personer.
- Besluta om äldre lektioner ska behållas eller om fullständigt validerade SDK-migreringar ska finansieras.
- Återställ åtkomsten till otillgängliga korrigerade artefakter eller välj understödda
  ersättningar efter en kompatibilitetsgranskning. Kringgå inte certifikatkontroller.
- Besluta om aviseringar ska avskrivas först efter att ha granskat det begränsade underlaget om tillämplighet;
  inga aviseringar avskrevs här.
- Om någon misstänkt hemlighet är äkta ska den roteras, och det ska beslutas om historiken behöver
  skrivas om. Ingen autentiseringsuppgift roterades och ingen destruktiv historikåtgärd utfördes.
- Be en administratör verifiera otillgängliga skannerinställningar och avgöra om
  inaktiverad privat rapportering är avsiktlig enligt MSRC-principen.
- Tillhandahåll godkända moln-/databastestmiljöer och autentiseringsuppgifter via
  säkra kanaler för återstående livevalideringar.

## Underlag och bedömning

Granskningssessionen innehåller tidsstämplade före-/och efterexporter av aviseringar, API-fel,
officiella versionsmetadata, inventerings- och pin-JSON, npm-kommandologgar,
`pip-audit` utdata, exakta resultat från stdio-begärandekontroller, länkresultat och en
redigerad Gitleaks-rapport. Det begränsade kompletterande underlaget hänvisar till dessa artefakter
utan att checka in autentiseringsuppgifter eller råa, autentiserade säkerhetsposter.

**Aktuell enligt den senaste MCP-specifikationen: delvis. Fungerar alla exempel:
inte fastställt. Säker: inte fastställt.** Utgångsläget är aktuellt och
specifika brister i undervisnings- och kalkylatorexemplen har åtgärdats, men åtta observerade
servrar använder fortfarande ett äldre protokoll och en betydande del av körnings-/och säkerhetstäckningen
är overifierad. Den senaste livekontrollen visar fortfarande **185 öppna Dependabot-aviseringar:
21 kritiska, 45 höga, 97 medelhöga och 22 låga**. Tre PR:er flyttar nu 149 ursprungliga
aviseringstillfällen utanför sina rapporterade intervall lokalt; tre andra aktiva aviseringar
var redan åtgärdade i den granskade huvudgrenen, och 33 är fortfarande berörda eller oåtgärdade
lokalt. Antalet aviseringar från hemlighetsskanning är okänt, inte noll.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->