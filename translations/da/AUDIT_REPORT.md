# Valideringsrevision af MCP-pensum

> **Historisk baseline, 2. december 2026:** Denne delrapport bevarer
> de oprindelige revisionsøjebliksbilleder og stikprøveresultater; den er ikke en aktuel rapport om migrationsstatus
> eller en sikkerhedsgodkendelse. Se
> [afhjælpningsrapporten](./REMEDIATION_REPORT.md) for efterfølgende ændringer, aktuel
> verifikationsdækning og resterende blokeringer. Den ledsagende rapport
> leveres separat i [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> dens relative link kræver, at denne PR integreres.
>
> **Rettelse, 3. december 2026:** Den koordinerende revisions inspektion af
> den faktiske tilstand for hver post viste, at begge eksportfiler med 185 poster indeholdt
> **184 åbne alarmer** (21 kritiske, 45 høje, 96 mellemstore, 22 lave) og én mellemstor
> alarm, der allerede var rettet den 23. oktober, før denne revision. En uafhængig
> forespørgsel med sideinddeling bekræftede disse tilstande. Push-banneret med 184 var
> korrekt; 185 returnerede poster betød ikke 185 åbne alarmer. Ingen live-lukning
> krediteres de foreslåede programrettelser. De oprindelige tal nedenfor bevares
> som historisk rapportering og ikke som korrigerede totaler for den aktuelle tilstand; se
> [afhjælpningsrapporten](./REMEDIATION_REPORT.md) for den endelige afstemning.
> Afviste Dependabot-
> alarmer, åbne code-scanning-alarmer og repository-advarsler gav alle
> nul; disse tal fastslår ikke scannerdækning. Secret scanning
> returnerede HTTP 404, og sikkerhedsindstillingerne returnerede HTTP 403/404, så disse
> forbliver **IKKE VERIFICERET**. Programrettelser i åbne PR'er er ikke live-lukninger af alarmer.

## Resumé

**Status: delvis; ikke en sikkerhedsgodkendelse.** Denne revision tog udgangspunkt i
`main` den `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` den 2. december 2026.
2026. Genererede oversættelser og oversatte billeder blev udeladt.
Beskrivelser af rettelser henviser til de forberedte pull requests, ikke ændringer, der allerede er
integreret i `main`.

Den aktuelle specifikation er stadig **2026-07-28**. Flere testede eksempler
bruger denne revision; otte testede JavaScript-/TypeScript-servere forhandler stadig
2025-11-25. Det er eksempler på ældre kompatibilitet, ikke implementeringer af den aktuelle protokol.
implementeringer.

Begge GitHub-øjebliksbilleder med sideinddeling indeholder **185 åbne Dependabot-alarmer**.
Ingen alarmer blev afvist, ingen pull requests blev integreret, og ingen hemmelighed blev
roteret. Secret scanning var utilgængelig; et tomt svar på code-scanning-alarmer
fastslår ikke, at CodeQL dækker repository'et.

| Alvorlighed | Aktive før | Aktive efter | Nye uden for det oprindelige versionsinterval lokalt | Allerede ryddet i den reviderede main | Stadig påvirket eller ikke opgraderet lokalt |
|---|---:|---:|---:|---:|---:|
| Kritisk | 21 | 21 | 4 | 2 | 15 |
| Høj | 45 | 45 | 36 | 0 | 9 |
| Mellem | 97 | 97 | 89 | 1 | 7 |
| Lav | 22 | 22 | 20 | 0 | 2 |
| I alt | 185 | 185 | 149 | 3 | 33 |

Dette er **antal alarmforekomster**, ikke unikke sårbarheder. Lokale
sammenligninger af versionsintervaller er ikke det samme som GitHub-løsninger, en ny, omfattende søgning efter sikkerhedsmeddelelser
eller bevis på udnyttelighed. GitHub-tallene forbliver uændrede, indtil
vedligeholderne integrerer relevante ændringer, og GitHub genberegner alarmerne.

Den begrænsede ledsagende rapport indeholder alarmregistret med 185 rækker, oprindelige
og endelige versionssammenligninger, sikkerhedsmeddelelses-id'er, rettelsesgrupper, individuelle
blokeringer og den komplette fortegnelse. Rå, autentificerede alarmafsnit og
redigerede kandidater fra secret scanning er bevidst **ikke indsendt til dette
offentlige repository**, i overensstemmelse med [SECURITY.md](./SECURITY.md).
Den ledsagende rapport og kommandobeviserne opbevares sammen med revisionssessionen.

## Baseline

Officielle kilder blev kontrolleret **2026-12-02 UTC**. En pakkeversion er ikke en
protokolversion, og en udgivelsesmeddelelse beviser ikke, at et eksempel kan bygges.

| Komponent | Senest observerede stabile version | Kilde og forbehold |
|---|---|---|
| MCP-specifikation | 2026-07-28 | [Specifikation](https://modelcontextprotocol.io/specification), [udgivelse](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [ændringslog](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Den komplette udgivelseshistorik med sideinddeling indeholdt ingen nyere udgivelse eller RC; 2026-07-28-RC kom før den endelige udgivelse. |
| Python `mcp` | 2.3.0 | [Officiel udgivelse](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 eller nyere. |
| TypeScript-opdelt SDK | 2.4.0 | [Officiel udgivelse](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core og server-legacy er separate pakker. Node-adapterens udgivelse er 2.1.2. |
| Monolitisk TypeScript `@modelcontextprotocol/sdk` | 1.32.2 | [Officiel udgivelse](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Installer ikke en ikke-eksisterende monolitisk SDK 2.4.0. |
| C# `ModelContextProtocol` | 2.4.0 | [Officiel udgivelse](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Kørsel af runtime er stadig ikke verificeret her. |
| Java SDK | 2.2.0 | [Officiel udgivelse](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Officiel udgivelse](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI og den underliggende Java SDK har forskellige versionsnumre. |
| Rust `rmcp` | 3.12.1 | [Officiel udgivelse](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Findes ikke | Der blev ikke fundet nogen sporede Go-afhængighedsmanifestfiler i de reviderede engelske moduler. |
| MCP Inspector | 2.17.0-udgivelse | [Officiel udgivelse](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Det konfigurerede npm-spejl viste 2.16.0; overensstemmelse mellem udgivelser og kørsel af Inspector 2.17.0 er **IKKE VERIFICERET**. |
| Autorisation | 2026-07-28 | [Officielle autorisationskrav](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Bedste praksis for sikkerhed | 2026-07-28 | [Officiel sikkerhedsvejledning](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Alarmregister

Det begrænsede register har én række for hver live-alarm, herunder kilde,
nummer, GHSA/CVE, alvorlighed og oplyst CVSS-score, pakke, økosystem, manifest,
modul, påvirket interval, rettet version, afhængighedsrelation og omfang,
Dependabot-PR, alder i UTC-dage, baselineversioner, endelige versioner og disposition.
Manglende felter er markeret **IKKE VERIFICERET**, og ikke udledt.

Eksporten omfatter alle sider med åbne og afviste Dependabot-alarmer, åbne
code-scanning-alarmer og repository-advarsler. Begge øjebliksbilleder viste:

| Kilde | Observeret resultat |
|---|---|
| Åbne Dependabot-alarmer | 185: 179 npm, 2 pip, 4 Rust |
| Afviste Dependabot-alarmer | 0 |
| Åbne code-scanning-alarmer | 0; scanneraktivering og sprogdækning ikke verificeret |
| Åbne secret-scanning-alarmer | **IKKE VERIFICERET: HTTP 404**, deaktiveret eller utilgængelig |
| Sikkerhedsadvarsler for repository | 0 |
| Åbne Dependabot-PR'er | 0; ingen Dependabot-PR'er at gennemgå eller integrere |

Tre live-alarmer er forældede i forhold til de reviderede `main` lockfiler. Det
begrænsede bilag dokumenterer de præcise beviser og anbefaler genberegning, før
man overvejer en `inaccurate` afvisning. De krediteres ikke disse rettelser.
De øvrige uafklarede grupper har en navngiven ejerrolle, en eksplicit blokering og
en midlertidig afhjælpning; repository'et har ikke tildelt en individuel ejer.

### Forberedte pull requests

| Omfang | Pull request | Nye adresserede oprindelige alarmforekomster | Begrænsninger |
|---|---|---:|---|
| Modul 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Alle 12 auth-tests består; dette er ikke en påstand om et rent npm-audit. |
| Modul 03 npm og beregningsmoduler | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | To pladsholder-testkommandoer fejler; ren installation af basic-host er blokeret; migrationen fra ældre SDK er ufuldstændig. |
| Modul 10 lab-låsefiler | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | To allerede rettede forældreløse låseposter blev også fjernet; eksterne Git-/desktop-handlinger blev ikke udført. |

Oprindelig opløsning med pakkehåndteringen blev brugt. Eksisterende SHA512-integritetsværdier
blev bevaret for uændrede npm-artefakter. Python-låsefiler bevarer deres oprindelige
offentlige artefakt-URL'er og hashes; deres afhængighedsgrafer stemmer overens med oprindelig `uv`
regenerering. Der blev ikke bevidst indført registers-URL'er, der er specifikke for et spejl.
Modul 04 har ingen nettoændring af afhængigheder: den forsøgte opdatering løste ikke
de resterende alarmer.

## Fortegnelse

Den statiske fortegnelse indeholder **77 mulige eksempellaboratorie-/rødder** og **46
afhængighedsmanifestfiler** på tværs af modul 00 til 12. Nogle rødder er overordnede
lektioner eller laboratorier med indlejret kode; det er ikke en påstand om 77 uafhængigt kørbare
programmer eller en udtømmende opregning af alle kodeblokke.

<!-- audit:inventory-summary -->

| Registreret type | Mulige rødder |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/indlejrede kodestykker | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

Den begrænsede fortegnelse indeholder de ønskede felter pr. rod: modul, sti,
sprog, deklareret runtime, MCP SDK-deklaration og løst version, når
tilgængelig, nævnte og observerede protokolversioner, transportindikatorer, autorisations-
gennemgangsstatus, testregistrering, README-/gennemgangsstatus for kørselsinstruktioner og alarmantal
efter alvorlighed. Søgeordsmatch er udtrykkeligt ikke bevis på korrekt autorisation
eller transportadfærd.

### Versionsbindinger og kompatibilitetsbeslutninger

- De aktuelle modulære TypeScript-pakker i auth-eksemplet løser til SDK 2.4.0;
  dets manifestintervaller er kompatible med den stabile version.
- Testede eksempler med monolitisk SDK 1.x er fortsat ældre eksempler. Behold deres etiketter, indtil
  imports, API'er, manifestfiler, klienter og protokolkontroller migreres samlet; en
  bestået TypeScript-build alene er utilstrækkelig.
- Case study'ets Python- `<2` loft beskytter Chainlit-/Semantic Kernel-
  kompatibiliteten. En ny, begrænset opløsning bestod `pip-audit`. Fjernelse af
  loftet uden at afprøve integrationen er **IKKE VERIFICERET**.
- Rust- `rmcp` deklarationer på 2.1.0 halter efter den stabile 3.12.1. Java-eksempler med Spring
  AI 2.0.2 halter efter 2.1.0. Kompatibilitet og afhjælpning under disse begrænsninger
  kræver de værktøjskæder, der mangler; ingen uprøvet større opgradering blev anvendt.
- C-# deklarationer på 2.4.0 stemmer overens med den observerede SDK-baseline, men pakkegendannelse,
  builds, tests og protokoludførelse er fortsat **IKKE VERIFICERET**.
- Inspector-afhængigheder omfatter ældre SDK-komponenter og komponenter før en endelig udgivelse. Uoverensstemmelsen med
  spejlet gør det umuligt at hævde, at den nyeste Inspector blev installeret.

Det begrænsede bilag indeholder indekset over versionsbindinger pr. kildekodelinje og beslutningerne.
Omtaler i prosa behandles ikke automatisk som håndhævede afhængighedslofter.

## Overensstemmelse med specifikationen

Statusserne nedenfor gælder **det citerede bevismateriale**, ikke enhver forekomst i
repository'et. Korrekt dokumentation er ikke det samme som overensstemmelse ved kørsel.

<!-- audit:conformance -->

| Krav | Vurdering | Fil/linjebevis | Forbehold |
|---|---|---|---|
| Tilstandsløs kerne og anmodningsmetadata | Korrekt i vejledningen; ældre kode er stadig til stede | `01-CoreConcepts/mcp-2026-07-28.md:73` | Syv moderne Python-opdagelseskontroller bestod; otte testede JS-/TS-mål bruger stadig det ældre håndtryk. |
| Opdagelses- og versionsfejl | Korrekt i vejledningen og det testede moderne deludvalg | `01-CoreConcepts/mcp-2026-07-28.md:73` | Syv mål afviste en ikke-understøttet version med -32022. |
| Routing-headere og fjernet GET-/genoptagelse | Korrekt i vejledningen; andre HTTP-eksempler IKKE VERIFICERET | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Auth-HTTP-tests består; ingen påstand om HTTP-overensstemmelse for hele repository'et. |
| MRTR-inputanmodninger og -svar | Forkert eksempel rettet | `01-CoreConcepts/mcp-2026-07-28.md:106` | Eksemplet bruger nu metoden/params og et objektskema; InputRequiredResult valideret mod MCP 2.3.0-typer. |
| Påkrævet resultType | Manglende forklaring tilføjet; testet deludvalg korrekt | `01-CoreConcepts/mcp-2026-07-28.md:135` | Alle observerede vellykkede moderne smoke-testsvar indeholder complete. |
| Fjernet ping og logging-/setLevel | Manglende forklaring tilføjet | `01-CoreConcepts/mcp-2026-07-28.md:151` | Logniveau pr. anmodning er dokumenteret; fraværet af disse metoder blev ikke testet udtømmende. |
| Opgaver og udvidelser | Korrekt i vejledningen; etiketter i studievejledningen rettet | `01-CoreConcepts/mcp-2026-07-28.md:170` | Eksperimentelle Tasks-integrationer blev ikke fuldt afprøvet. |
| Cachefelter og deterministiske lister | Ufuldstændig forklaring rettet; observeret i testet deludvalg | `01-CoreConcepts/mcp-2026-07-28.md:144` | Moderne cachebare smoke-testsvar blev undersøgt; gentagne værktøjslister bevarede rækkefølgen inden for hver proces. |
| Manglende ressource-fejl -32602 | Korrekt i vejledningen; dækning af runtime-fejlen IKKE VERIFICERET | `01-CoreConcepts/mcp-2026-07-28.md:225` | Der hævdes ikke, at den manglende ressource-gren i hver server blev afprøvet. |
| 3.14 Sampling | Korrekt deprecationsmeddelelse og erstatning | `03-GettingStarted/14-sampling/README.md:4` | Erstatningskald med provider-backend er UNVERIFIED uden legitimationsoplysninger. |
| 5.4 Roots | Korrekt deprecationsmeddelelse og erstatning | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Roots er udtrykkeligt ikke en adgangskontrolmekanisme. |
| 5.6 Sampling | Korrekt deprecationsmeddelelse og erstatning | `05-AdvancedTopics/mcp-sampling/README.md:4` | Justering/provider-eksempler er ikke blevet kørt udtømmende. |
| Eksplicitte handles på tværs af kald | Korrekt i vejledningen; præcisering af autorisation tilføjet | `01-CoreConcepts/mcp-2026-07-28.md:93` | Knytning til kaldende, autorisation pr. operation, udløb og tilbagekaldelse er dokumenteret. |
| Host/client/server/modelterminologi | Korrekt i de udvalgte kernedefinitioner; global gennemgang UNVERIFIED | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | En host opretter client-komponenter; modelhensigt udgør ikke i sig selv en MCP-transportimplementering. |

<!-- /audit:conformance -->

Syv Python-mål accepterede discovery den 2026-07-28 og afviste en ikke-understøttet
version med `-32022`; otte JavaScript-/TypeScript-mål forhandlede i stedet den ældre
tilsvarende værdi. Gentagne `tools/list` anmodninger havde stabil rækkefølge inden for
hver testede proces. Dette beviser ikke rækkefølge på tværs af instanser eller alle
scenarier i conformance-suiten.

## Stikprøveresultater

**PASS** nedenfor betyder, at den navngivne kontrol bestod, ikke at alle ønskede
end-to-end-scenarier bestod. **FIXED** angiver en reproduceret og rettet
fejl. **FAIL** betyder, at en udført kontrol fejlede. **BLOCKED** betyder, at påkrævet
dækning er ufuldstændig. Den fulde matrix pr. rod følger.

<!-- audit:sample-results -->

| Rod | Udførte kontroller | Status | Forbehold |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm-pakke PASS | BLOCKED | Bygge-/og installationskontroller bestod; fuld stikprøve-/integrationsdækning er fortsat ufuldstændig |
| `03-GettingStarted/01-first-server/solution/dotnet` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/01-first-server/solution/java` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/01-first-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | Stdio-smoketest bestod; ikke en fuld README-/cloud-/HTTP-validering |
| `03-GettingStarted/01-first-server/solution/rust` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/01-first-server/solution/typescript` | npm-pakke PASS; stdio PASS (2025-11-25) | BLOCKED | Stdio-smoketest bestod; ikke en fuld README-/cloud-/HTTP-validering |
| `03-GettingStarted/02-client` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/02-client/solution/dotnet` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/02-client/solution/java` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/02-client/solution/python` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/02-client/solution/rust` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/02-client/solution/server` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/02-client/solution/typescript` | npm-pakke PASS; stdio PASS (2025-11-25) | BLOCKED | Stdio-smoketest bestod; ikke en fuld README-/cloud-/HTTP-validering |
| `03-GettingStarted/03-llm-client/solution/dotnet` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/03-llm-client/solution/java` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/03-llm-client/solution/python` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/03-llm-client/solution/rust` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm-pakke PASS; stdio PASS (2025-11-25) | BLOCKED | Stdio-smoketest bestod; ikke en fuld README-/cloud-/HTTP-validering |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | Stdio-smoketest bestod; ikke en fuld README-/cloud-/HTTP-validering |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm-pakke PASS; stdio PASS (2025-11-25) | BLOCKED | Stdio-smoketest bestod; ikke en fuld README-/cloud-/HTTP-validering |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/06-http-streaming/solution/python` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/10-advanced/code/python` | stdio PASS (2026-07-28) | BLOCKED | Stdio-smoketest bestod; ikke en fuld README-/cloud-/HTTP-validering |
| `03-GettingStarted/10-advanced/code/typescript` | npm-pakke FAIL | FAIL | Bygning bestod; den erklærede test er en fejlende pladsholder |
| `03-GettingStarted/11-simple-auth/code/basic/python` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm-pakke PASS | BLOCKED | Bygge-/og installationskontroller bestod; fuld stikprøve-/integrationsdækning er fortsat ufuldstændig |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm-pakke PASS | BLOCKED | Bygge-/og installationskontroller bestod; fuld stikprøve-/integrationsdækning er fortsat ufuldstændig |
| `03-GettingStarted/11-simple-auth/solution/python` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm-pakke PASS | BLOCKED | Bygge-/og installationskontroller bestod; fuld stikprøve-/integrationsdækning er fortsat ufuldstændig |
| `03-GettingStarted/14-sampling/code/python` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/14-sampling/solution/python` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm-pakke FAIL | FAIL | Bygning bestod; den erklærede test er en fejlende pladsholder |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm-pakke FAIL | BLOCKED | Ren installation blokeret, fordi et påkrævet spejlingsartefakt ikke var tilgængeligt |
| `03-GettingStarted/samples/csharp/src` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/samples/java/calculator` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/samples/javascript` | npm-pakke PASS; stdio PASS (2025-11-25) | FIXED | Reproduceret fejl i stdout-protokollen rettet; regressionstest for aritmetik og division med nul består |
| `03-GettingStarted/samples/python` | stdio PASS (2026-07-28); 2 pytest-tests og direkte protokol-/funktionskontroller PASS | PASS | Calculator-stdio-kontroller bestod; ikke en generel conformance-certificering |
| `03-GettingStarted/samples/rust` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `03-GettingStarted/samples/typescript` | npm-pakke PASS; stdio PASS (2025-11-25) | FIXED | Reproduceret fejl i stdout-protokollen rettet; regressionstest for aritmetik og division med nul består |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `04-PracticalImplementation/samples/java/containerapp` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `04-PracticalImplementation/samples/javascript` | npm-pakke PASS; stdio PASS (2025-11-25) | BLOCKED | Stdio-smoketest bestod; ikke en fuld README-/cloud-/HTTP-validering |
| `04-PracticalImplementation/samples/python` | stdio PASS (2026-07-28) | BLOCKED | Stdio-smoketest bestod; ikke en fuld README-/cloud-/HTTP-validering |
| `04-PracticalImplementation/samples/typescript` | npm-pakke PASS; stdio PASS (2025-11-25) | BLOCKED | Stdio-smoketest bestod; ikke en fuld README-/cloud-/HTTP-validering |
| `05-AdvancedTopics` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `05-AdvancedTopics/mcp-oauth2-demo` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `05-AdvancedTopics/web-search-mcp` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `08-BestPractices/reliability-sidecars/python` | 6 unittest-cases PASS | PASS | Den dokumenterede lokale pålidelighedstest blev afprøvet; ingen integration med hostede tjenester hævdes |
| `09-CaseStudy/docs-mcp/solution/python` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio PASS (2026-07-28) | BLOCKED | Stdio-smoketest bestod; ikke en fuld README-/cloud-/HTTP-validering |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm-pakke PASS | BLOCKED | Bygge-/og installationskontroller bestod; fuld stikprøve-/integrationsdækning er fortsat ufuldstændig |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOCKED (2026-07-28) | BLOCKED | Discovery/Mock-vejrkontrol bestod; eksterne Git- og VS Code-værktøjer blev bevidst ikke kaldt |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm-pakke PASS | BLOCKED | Bygge-/og installationskontroller bestod; fuld stikprøve-/integrationsdækning er fortsat ufuldstændig |
| `11-MCPServerHandsOnLabs/00-Introduction` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `11-MCPServerHandsOnLabs/01-Architecture` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `11-MCPServerHandsOnLabs/02-Security` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `11-MCPServerHandsOnLabs/03-Setup` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `11-MCPServerHandsOnLabs/04-Database` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | UNVERIFIED under kørsel; kun statisk inventar | BLOCKED | Påkrævet opsætning alene fra README i et rent miljø, kørsels-/værktøjskald eller integrationer ikke fuldt afprøvet |
| `11-MCPServerHandsOnLabs/06-Tools` | IKKE VERIFICERET runtime; kun statisk opgørelse | BLOKERET | Påkrævet ren README-only-opsætning, runtime/værktøjskald eller integrationer er ikke fuldt afprøvet |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | IKKE VERIFICERET runtime; kun statisk opgørelse | BLOKERET | Påkrævet ren README-only-opsætning, runtime/værktøjskald eller integrationer er ikke fuldt afprøvet |
| `11-MCPServerHandsOnLabs/08-Testing` | IKKE VERIFICERET runtime; kun statisk opgørelse | BLOKERET | Påkrævet ren README-only-opsætning, runtime/værktøjskald eller integrationer er ikke fuldt afprøvet |
| `11-MCPServerHandsOnLabs/09-VS-Code` | IKKE VERIFICERET runtime; kun statisk opgørelse | BLOKERET | Påkrævet ren README-only-opsætning, runtime/værktøjskald eller integrationer er ikke fuldt afprøvet |
| `11-MCPServerHandsOnLabs/10-Deployment` | IKKE VERIFICERET runtime; kun statisk opgørelse | BLOKERET | Påkrævet ren README-only-opsætning, runtime/værktøjskald eller integrationer er ikke fuldt afprøvet |
| `11-MCPServerHandsOnLabs/11-Monitoring` | IKKE VERIFICERET runtime; kun statisk opgørelse | BLOKERET | Påkrævet ren README-only-opsætning, runtime/værktøjskald eller integrationer er ikke fuldt afprøvet |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | IKKE VERIFICERET runtime; kun statisk opgørelse | BLOKERET | Påkrævet ren README-only-opsætning, runtime/værktøjskald eller integrationer er ikke fuldt afprøvet |

<!-- /audit:sample-results -->

### Kommandoer og observeret output

| Kontrol | Kommandoer | Observerede beviser |
|---|---|---|
| Kontroller af npm-projekter | I hvert af 17 projekter: `npm ci --ignore-scripts --no-audit --no-fund`, erklæret build, erklærede tests hvor de findes | 14 kommandosamlinger bestod, 3 fejlede. De fleste projekter har ikke tests. Lifecycle-scripts blev bevidst deaktiveret, så dette er ikke en bogstavelig kørsel af alle README-opsætningsprocedurer. |
| Regressionskontrol af lommeregner | JavaScript `npm test`; TypeScript `npm test` builds, hvorefter den fælles test køres | Begge bestod. Før rettelsen fik opstartstekst på stdout JSON-parsningen til at fejle. Alle fire regneværktøjer og division med nul kontrolleres. |
| TypeScript-godkendelse | `npm run build` og `npm test` | Build og 12 tests bestod. Login via ekstern godkendelsesudbyder blev ikke afprøvet. |
| Python-lommeregner | `python -m pytest -q`; eksisterende `test_calculator.py` | To pytest-tests og direkte kontroller af protokol/funktion bestod. |
| Sidecar til pålidelighed | `python -m unittest discover` i eksempelbiblioteket | Seks tests bestod, herunder fejl-/genstart/og samtidighedstilfælde. |
| Stikprøvekontrol af stdio-protokol | Sessionslokale `smoke-stdio.py` starter hver server og sender JSON-RPC | 14 BESTÅET, 1 BLOKERET. Opdagelse eller ældre initialisering, gentagen værktøjsliste, gennemgåede sikre værktøjskald, eksponerede ressourcer/skabeloner og prompts blev afprøvet. Påkrævede moderne `resultType` og cachefelter blev inspiceret. |
| Python-syntaks | Pars alle sporede engelske Python-filer med `ast.parse` | 39 filer blev parset. Dette fastslår ikke korrekt runtime-adfærd. |
| Gendannelse af lab-låsefiler | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Begge endelige kanoniske låsefiler blev gendannet; 38 pakker hver. Stikprøvekontroller brugte præcis disse labmiljøer. |

De avancerede TypeScript- og MCP Apps my-app-projekter bygges, men deres erklærede
test-scripts er fejlslagne pladsholdere. Basic-host kan ikke gennemføre en ren
installation, fordi det konfigurerede spejl returnerer 404 for et påkrævet artefakt.
Fjern ikke disse fejl i det skjulte, og hævd ikke, at eksemplerne er fuldt testet.

Node 24.23.0 og Python 3.13.14 blev brugt i isolerede auditværktøjer. Værten
havde en .NET-runtime, men intet .NET SDK, og ingen Java/Maven- eller Rust/Cargo-værktøjskæde.
Disse builds, tests, native scannere og live-protokolkontroller er **IKKE VERIFICERET**.
Der blev ikke foretaget globale runtimeændringer på den delte maskine.

Kode med cloudafhængigheder, udfasning af modeller/tilgængelighed af deployment, Azure
konfiguration, live OAuth-udbyderflows, database-RLS-isolation, VS Code
interaktion og HTTP-adfærd ud over godkendelsestestene er fortsat **IKKE VERIFICERET**.
Der blev ikke leveret legitimationsoplysninger. Deployment-aliaser må ikke antages at være
kanoniske model-id'er. Ikke alle README-kodestykker blev kompileret eller sammenlignet med
deres implementering, og der blev ikke tilføjet manglende stikprøvetests på tværs af alle labs.

## Sikkerhedsresultater

### Indholdsgennemgang

Den [kildesikkerhedsvejledning](./02-Security/mcp-security-best-practices.md)
dækker allerede validering af token audience, ingen passthrough, caller-bundne handles,
mindste privilegium, inputgrænser, ændringer af værktøjsdefinitioner og proxysamtykke.
Det [godkendelseseksempel](./02-Security/samples/cimd-dcr-auth/README.md) skelner mellem
validering hos ressource-serveren og ansvar hos/autoriseringsserveren,
foretrækker CIMD, dokumenterer PKCE- og SSRF-kontroller og har afprøvet JWT- og
scope-tests. Disse observationer udgør ikke en fuld gennemgang af alle sikkerhedskodestykker.

<!-- audit:security-coverage -->

| Emne | Vurdering | Fil/linjebevis |
|---|---|---|
| OAuth 2.1 / PKCE | Findes i godkendelsesopsætningen; live-udbyderflow IKKE VERIFICERET | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Metadata for beskyttede ressourcer og ressourceindikatorer | Findes i godkendelsesvejledningen; interoperabilitet på tværs af udbydere IKKE VERIFICERET | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Validering af audience / ingen passthrough | Findes; JWT-/scope-tests består i godkendelseseksemplet | `02-Security/mcp-security-best-practices.md:42` |
| Validering af RFC 9207-issuer | Betinget regel for manglende issuer rettet; klientens browserflow IKKE VERIFICERET | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD foretrækkes / DCR udfases | Findes; klassificering af mekanismer er testet | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Forvekslet stedfortræder | Findes; fuldstændig proxyimplementering IKKE VERIFICERET | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Dokumenteret som autoriseringsserverens ansvar; implementeringens omfang IKKE VERIFICERET | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Kapring af sessioner og handles | Findes for handles; alle bevarede ældre sessioner IKKE VERIFICERET | `02-Security/mcp-security-best-practices.md:56` |
| Prompt-injektion, forgiftning og rug pulls | Grænser/kontroller af metadataændringer findes; effektivitet IKKE VERIFICERET | `02-Security/mcp-security-best-practices.md:76` |
| Mindste privilegium og inputvalidering | Findes; beviser ikke, at hvert indlejret eksempel håndhæver dem | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / DNS-rebinding | IKKE VERIFICERET på tværs af alle HTTP-eksempler | `03-GettingStarted/11-simple-auth/README.md:235` |
| Håndtering af hemmeligheder og tokens/PII-logning | Delvis dækning af scanner; historik og alle logningsstier IKKE VERIFICERET | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID og database-RLS | Udvalgt tekst inspiceret; lejerisolering og live-identitetsflow IKKE VERIFICERET | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Den rettede undervisningstekst forklarer betinget afvisning ved manglende`iss` issuer,
integritetsbeskyttet MRTR-tilstand og autorisation ved hver handle-handling.
Databasen, avanceret OAuth, Entra ID og andre store indlejrede eksempler
kræver stadig runtime- og linje-for-linje-semantisk gennemgang. Der hævdes ikke, at
al autorisation, shell-, SQL-, filsti-, Origin-, tokenlogning eller PII-håndtering
er sikker.

### Dækning af kodegennemgang

Hjælpeværktøjet til sikkerhedsgennemgang, der var tilgængeligt i dette miljø, accepterede kun ændrede
filer og afviste gennemgang af baseline, da det indledende diff var tomt. Derfor
er dets svar om tomt diff **ikke** en sårbarhedsvurdering af baseline.
Der hævdes ikke at være uafhængigt bekræftet en ny sårbarhed i kildekoden fra baseline.

| # | Alvorlighed | Fil | Linjer | Sårbarhed | Sikkerhed |
|---|----------|------|-------|---------------|------------|

En tom tabel angiver **ufuldstændig baselinegennemgang**, ikke nul risiko i repositoryet.
Kendte afhængighedsvarsler er fuldt opregnet i det begrænsede Alert Register.
Potentielt følsomme kildekodefund skal følge MSRC, ikke offentlige issues.

### Afhængigheds- og hemmelighedsscannere

| Scanner | Resultat | Begrænsninger i dækningen |
|---|---|---|
| `npm audit --package-lock-only --json` | Forsøgt for alle 17 npm-manifester; i vid udstrækning blokeret af HTTP 429 fra den konfigurerede audit-tjeneste | En senere vellykket audit af auth-projektet rapporterer stadig en uløst kendt advisory. Direkte adgang til registry fejlede på grund af TLS. Fejl er ikke et resultat med nul sårbarheder; dækning af nye advisories er fortsat uverificeret. |
| `pip-audit` | Ingen kendte sårbarheder i alle fem Python-manifesters/gennemgåede resolution targets | Lommeregnerens miljø, avancerede requirements, begrænsede case study-requirements og begge præcise fastlåste labmiljøer. Værktøjets oprindeligt forældede pip blev opgraderet i det isolerede miljø og scannet igen. Dette er nye resolutioner eller kontroller af præcise miljøer som angivet, ikke en scanning af alle historiske låsefiler. |
| NuGet-native scanning | **IKKE VERIFICERET** | `dotnet list package --vulnerable --include-transitive` kræver det manglende SDK. |
| OWASP dependency-check | **IKKE VERIFICERET** | Java-/Maven-værktøjer mangler. |
| `cargo audit` | **IKKE VERIFICERET** | Rust-/Cargo-værktøjer mangler. Fire Rust-advarsler er fortsat dokumenteret. |
| `govulncheck` | Ikke relevant | Ingen Go-manifester fundet. |
| Gitleaks 8.30.1 | Tre redigerede kandidater fra arbejdstræet | Privat triage identificerede én ikke-hemmelig shell-substitution og to udløbne dokumentations-JWT'er. Signaturernes gyldighed og om disse tokens stadig accepteres, er fortsat uverificeret; ingen af dem er bekræftet som en aktiv legitimationsoplysning. Genererede oversættelser, afhængigheder og builds blev udeladt. Git-historikken blev ikke scannet. |

Der blev ikke fastslået nogen bekræftet ny applikationsadvisory ud over det aktive register
ved hjælp af de gennemførte supplerende scanninger. Ufuldstændige native-scanninger betyder, at dette ikke er
bevis for, at GitHub fandt alle problemer. Hvis en kandidat er en reel legitimationsoplysning, skal den behandles
som kompromitteret: ejeren skal straks rotere den og beslutte, om historikken skal
omskrives. Kopiér ikke tokenværdier til issues, PR'er eller denne rapport.

### Repositoryets sikkerhedsindstillinger

Indstillingerne blev kun inspiceret; ingen blev ændret.

| Indstilling | Observation | Anbefalet handling |
|---|---|---|
| Dependabot-advarsler | Fungerende læseadgang til 185 aktive advarsler; indstillingsendepunktet HTTP 404 | En administrator bør bekræfte indstillingerne og tillade genberegning efter merges. |
| Sikkerhedsopdateringer | **IKKE VERIFICERET: HTTP 404** | Administratorbekræftelse påkrævet; ingen åbne Dependabot-PR'er er ikke bevis på, at opdateringer er deaktiveret. |
| Versionsopdateringer | Ingen sporede `.github/dependabot.yml` eller `.yaml` fundet | Tilføj dækning for alle manifestbiblioteker og økosystemer efter vedligeholderens gennemgang. |
| CodeQL-standardopsætning/sprog | **IKKE VERIFICERET: HTTP 403**, administratortilladelse påkrævet; ingen sporet CodeQL-workflow fundet | Bekræft den faktiske konfiguration og dækning af de tilstedeværende sprog. |
| Hemmelighedsscanning/push-beskyttelse | **IKKE VERIFICERET**: advarselsendepunktet 404, repositoryets sikkerhedsindstillinger mangler i svaret | En administrator skal skelne mellem deaktiverede funktioner og utilstrækkelig adgang. |
| Privat rapportering af sårbarheder | API'en returnerede udtrykkeligt `enabled: false` | Bekræft politikken med vedligeholderne; MSRC er den dokumenterede rapporteringsvej. Aktivér ikke en konkurrerende rapporteringsvej uden godkendelse. |

## Dokumentationsproblemer

Linkkontrollen gennemgik **158 engelske Markdown-filer**, og fandt **599 lokale
linkforekomster** samt **601 unikke eksterne mål** før den nye rapport.
Den fandt 583 eksisterende lokale stier og 16 forekomster af manglende stier. Eksterne
resultater var 530 tilgængelige, 34 HTTP 404/410-kandidater bekræftet med GET,
27 uverificerede HTTP-svar, 9 netværksfejl og 1 sprunget eksempel over/med lokal URL.
Et godkendt eller kontekstafhængigt 404-svar angiver ikke nødvendigvis, at en ressource er udfaset.

<!-- audit:links -->

| Kilde | Mål | Fund |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Manglende sti (4 forekomster) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Manglende sti (2 forekomster) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Manglende sti (2 forekomster) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Manglende sti (4 forekomster) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Manglende sti (2 forekomster) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Manglende sti (2 forekomster) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 404; erstatning IKKE VERIFICERET |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 404; erstatning IKKE VERIFICERET |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 404; erstatning IKKE VERIFICERET |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 404; erstatning IKKE VERIFICERET |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 404; erstatning IKKE VERIFICERET |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 404; erstatning IKKE VERIFICERET |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 404; erstatning IKKE VERIFICERET |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 404; erstatning IKKE VERIFICERET |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 404; erstatning IKKE VERIFICERET |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 404; erstatning IKKE VERIFICERET |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 404; erstatning IKKE VERIFICERET |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 404; erstatning IKKE VERIFICERET |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 404; erstatning IKKE VERIFICERET |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 404; erstatning IKKE VERIFICERET |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; erstatning IKKE VERIFICERET |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; erstatning IKKE VERIFICERET |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; erstatning IKKE VERIFICERET |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; erstatning IKKE VERIFICERET |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; erstatning IKKE VERIFICERET |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; erstatning IKKE VERIFICERET |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; erstatning IKKE VERIFICERET |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; erstatning IKKE VERIFICERET |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; erstatning IKKE VERIFICERET |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; erstatning IKKE VERIFICERET |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; erstatning IKKE VERIFICERET |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; erstatning IKKE VERIFICERET |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; erstatning IKKE VERIFICERET |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; erstatning IKKE VERIFICERET |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; erstatning IKKE VERIFICERET |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; erstatning IKKE VERIFICERET |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; erstatning IKKE VERIFICERET |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; erstatning IKKE VERIFICERET |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; erstatning IKKE VERIFICERET |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; erstatning IKKE VERIFICERET |

<!-- /audit:links -->

Rå HTML-links, overskriftsankre, dynamisk genererede URL'er og URL'er inde i
kodeeksempler med hegn blev ikke kontrolleret udtømmende. Det begrænsede evidensmateriale indeholder
alle URL/kildetilknytninger. Ingen erstatnings-URL blev gættet blot for at få en
kontrol til at passere.

Rodens README og studieguide linker nu til denne revision og skelner mellem ældre
eksempler og tilgængelighed i det aktuelle SDK. Ændringsloggen dokumenterer disse rettelser.
De to lommeregner-README-filer dokumenterer deres faktiske ældre protokol, testning og
krav til stderr. Andre kodestykker og den fulde pensumtabel er ikke blevet
afstemt udtømmende mod alle ændrede afhængigheder.

PR #1279 hæver minimumskravene til TypeScript i README-filerne for first-server, client og LLM-client
til Node.js 20, så de svarer til den låste Hono-adapter i stedet for at love
kompatibilitet med Node.js 18. Alle låste Node-versioner i disse projekter
accepterer 20.0.0; dette er en metadatakontrol, ikke kørsel på Node.js 20.

## Prioriterede afhjælpningstiltag

| Prioritet | Handling | Ejerens modul/rolle | Indsats |
|---|---|---|---|
| Kritisk | Gennemgå og flet de tre afgrænsede PR'er, og forespørg derefter på alarmerne igen; antag ikke, at de lukkes automatisk | Vedligeholdere af modul 02, 03 og 10 | M |
| Kritisk | Afhjælp de resterende grupper af sikkerhedsadvarsler, og valider alle berørte forløb; blokeringerne findes i det begrænsede register | Vedligeholdere af modul 03, 04, 10 og Rust-eksemplet | L |
| Høj | Undersøg kandidater til hemmeligheder fortroligt, og utilgængelige alarmer fra hemmelighedsscanning; skift kun legitimationsoplysninger, hvis en reel hemmelighed identificeres | Sikkerhedsansvarlig for repositoriet, ejere af legitimationsoplysninger | M |
| Høj | Gennemfør den grundlæggende kildekodesikkerhedsgennemgang, scanninger af native økosystemer, HTTP-kontroller, cloud-/og databasekontroller samt rene installationer, der kun er beskrevet i README-filer | Alle eksempelansvarlige | L |
| Høj | Migrér ældre SDK-eksempler med regressionstest på protokolniveau; behold tydelige ældre-etiketter, indtil de er verificeret | Modul 03, 04, 09, 10 | L |
| Mellem | Erstat fejlslagne pladsholdertests, og tilføj manglende smoke-tests; færdiggør dokumentation for udførelse af hvert eksempel | Modul 03 og de resterende laboratorieøvelser | L |
| Mellem | Afstem tre forældede alarmer med afhængighedsgrafer fra standardgrenen, før eventuel velbegrundet afvisning | Sikkerhedsadministrator for repositoriet | S |
| Mellem | Bekræft sikkerhedsindstillingerne, og tilføj dækning for versionsopdateringer under vedligeholdernes gennemgang | Administratorer af repositoriet | M |
| Lav | Ret bekræftede lokale links, og verificer erstatninger for eksterne kandidater med 404-fejl | Modul 02 til 12 og navigationen i roden | M |
| Lav | Generér oversættelserne igen, når godkendte ændringer i den engelske kilde er flettet | Ansvarlige for oversættelsesautomatisering | S |

## Beslutninger, der kræver menneskelig stillingtagen

- Tildel ansvarlige ejere til uafklarede alarmgrupper og ufuldstændig udførelse af
  eksempler; ejerrollerne i denne rapport er ikke tildelinger til navngivne personer.
- Beslut, om de ældre lektioner skal bevares, eller om der skal finansieres fuldt validerede SDK-migreringer.
- Gendan adgang til utilgængelige, patchede artefakter, eller vælg understøttede
  erstatninger efter en kompatibilitetsgennemgang. Omgå ikke certifikatkontroller.
- Beslut først, om alarmer skal afvises, efter at de begrænsede oplysninger om anvendelighed er gennemgået
  der blev ikke afvist nogen alarmer her.
- Hvis en kandidat til en hemmelighed er ægte, skal den skiftes, og det skal afgøres, om historikken skal
  omskrives. Der blev ikke forsøgt at skifte legitimationsoplysninger eller udføre destruktive handlinger på historikken.
- Få en administrator til at verificere utilgængelige scannerindstillinger og beslutte, om
  deaktiveret privat rapportering er tilsigtet i henhold til MSRC-politikken.
- Stil godkendte cloud-/og databasetestmiljøer samt legitimationsoplysninger til rådighed via
  sikre kanaler til de resterende livevalideringer.

## Evidens og konklusion

Revisionssessionen indeholder tidsstemplede eksporter af alarmer før/og efter, API-fejl,
officielle versionsmetadata, JSON for inventar og fastlåsninger, npm-kommandologfiler,
`pip-audit` output, præcise resultater af kontroller af standardstrømme, linkresultater og en
redigeret Gitleaks-rapport. Den begrænsede ledsagende rapport henviser til disse artefakter
uden at indføre legitimationsoplysninger eller rå, autentificerede sikkerhedsdata i repositoriet.

**Aktuelt i forhold til den nyeste MCP-specifikation: delvist. Fungerer alle eksempler:
ikke fastslået. Sikkert: ikke fastslået.** Grundlaget er aktuelt, og
konkrete undervisnings- og lommeregnerfejl er rettet, men otte observerede
servere bruger stadig en ældre protokol, og en betydelig del af sikkerhedsdækningen ved kørsel/er ikke
verificeret. Den seneste liveforespørgsel viser stadig **185 åbne Dependabot-alarmer:
21 kritiske, 45 høje, 97 mellemstore og 22 lave**. Tre PR'er flytter nu 149 oprindelige
alarmforekomster uden for deres rapporterede intervaller lokalt; tre andre livealarmer
var allerede afklaret i den reviderede main, og 33 er fortsat berørte eller ikke afhjulpet
lokalt. Antallet af alarmer fra hemmelighedsscanning er ukendt, ikke nul.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->