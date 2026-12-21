<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Rapport om utbedring av MCP-læreplanen

## Konklusjon og omfang

**Status oppdatert 3. desember 2026, basert på `main` i
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Migrerings-PR-ene beskrevet nedenfor
(#1277 til #1302) og PR-ene for nybegynnerløpet (#1318 til #1332) er
slått sammen i `main`; ingen andre PR-er var åpne da denne statusen ble kontrollert. Førsteparts
eksempler retter seg mot MCP `2026-07-28`, med dokumentasjon på innebygd frakoblet kjøring for
omfangene nedenfor. Dette er **ikke en sikkerhetsgodkjenning eller sertifisering av alle
SDK-er, distribusjoner, eksterne integrasjoner eller dokumentasjonsutdrag**.

Den opprinnelige revisjonen startet ved `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. Den
kombinerte revisjonen av kildevalideringen er
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Dokumentasjonen per modul nedenfor ble
registrert mot disse revisjonene før sammenslåing og er **historisk**; den gjeldende
vertsbaserte dokumentasjonen finnes i [CI, oppdateringsdekning og
reproduksjon](#ci-update-coverage-and-reproduction). Denne rapporten erstatter
påstandene om migreringsstatus i den daterte [historiske revisjonen](AUDIT_REPORT.md); den
skriver ikke om de opprinnelige resultatene i revisjonen.

Modulene **00 til 12** er dekket. Generert `translations/` og
`translated_images/` ble verken redigert eller regnet som førstepartsprogrammer.
Rå, autentiserte sikkerhetseksporter, det fullstendige varslingsregisteret, kildebasert sikkerhets
dokumentasjon og detaljerte kommandologger finnes fortsatt i begrensede sesjonsartefakter, ikke i
dette offentlige repositoriet.

## Offisielt grunnlag

Offisielle utgivelses-/spesifikasjonskilder ble kontrollert 2.–3. desember 2026. Den
fullstendige historikken for spesifikasjonsutgivelser inneholdt ingen nyere stabil revisjon eller
nyere RC. Den eldre `2026-07-28-RC` er ikke den endelige revisjonen.

| Komponent                            | Observert mål                                          | Offisiell dokumentasjon                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, endelig                                      | [Spesifikasjon][spec], [utgivelse][spec-release], [endringslogg][spec-changelog]                |
| Python SDK                           | `mcp==2.3.0`                                             | [Utgivelse][python-release]                                                                  |
| TypeScript SDK                       | Modulær klient/server/kjerne `2.4.0`; Node-adapter `2.1.2` | [Utgivelse][typescript-release]                                                              |
| Eldre monolittisk TypeScript-pakke | `@modelcontextprotocol/sdk` utgivelse `1.32.2`             | [Utgivelse][legacy-typescript-release]; ikke en monolittisk SDK `2.4.0`                         |
| C# SDK                               | `ModelContextProtocol` `2.4.0`                           | [Utgivelse][csharp-release]                                                                  |
| Java SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rust SDK                             | `rmcp` `3.12.1`                                          | [Utgivelse][rust-release]                                                                    |
| Go                                   | Ikke relevant                                           | Ingen sporet Go-kildekode eller `go.mod` innenfor omfanget                                                  |
| MCP Inspector                        | Offisiell kildeutgivelse `2.17.0`                         | [Utgivelse][inspector-release]; kjøring fra kildekode, ikke en vellykket installasjon av npm-artefakt |
| Sikkerhet / autorisasjon             | Revisjon `2026-07-28`                                    | [Sikkerhetsveiledning][security-spec], [autorisasjon][authorization-spec]                    |

Testede verktøykjeder var Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`og Rust `1.100.1`.
Dette er **testede versjoner**, ikke dokumentasjon på at alle oppgitte minimumsversjoner av kjøremiljøet
fungerer. Verktøy og miljøer var isolert; ingen globale kjøremiljøer, legitimasjon,
sikkerhetsinnstillinger eller sertifikatvalidering ble endret.

## Historisk øyeblikksbilde av sikkerhetsvarsler og lokal relevans

> **Historisk øyeblikksbilde, ikke gjeldende varslingsstatus.** Alt i denne delen
> ble samlet inn 3. desember 2026, omtrent fra kl. 02.00 til 02.32 UTC, før
> migrerings-PR-ene ble slått sammen. Gjeldende varslingsstatus er ikke kontrollert på nytt for denne
> rapporten og hevdes ikke her. De sammenslåtte endringene beviser ikke at noen
> GitHub-varsler er lukket. En autorisert vedlikeholder bør kontrollere Sikkerhet
> og kjøre de paginerte spørringene på nytt (se [gjenstående arbeid for operatøren
> arbeid](#documentation-and-remaining-operator-work)).

Den endelige paginerte API-innsamlingen den **3. desember 2026, omtrent kl. 02.00
UTC**, returnerte først de samme **185 post-ID-ene** som den opprinnelige
innsamlingen. Alle sider ble samlet inn. Viktig nok inneholdt endepunktet som ble spurt med
`state=open` inkludert **én post som allerede var merket som rettet 23. oktober**. En
uavhengig gjentatt spørring bekreftet dette avviket. Opptelling av de faktiske poststatusene
viste **184 åpne varsler**, ikke 185. Den historiske eksporten beholdes
uten å slette den rettede posten i det stille. En siste spørring kl. **02.32 UTC**
returnerte **182 åpne poster pluss den posten som allerede var rettet**. Direkte individuelle
API-oppslag bekreftet at de to andre kritiske postene som var utdaterte ved utgangspunktet, ble rettet
kl. 02.28 UTC. Ingen lukking tilskrives migrerings-PR-ene, som fortsatt ikke var
slått sammen på det tidspunktet.

| Alvorlighetsgrad  | Tidligere åpne | Endelig åpne | Nylig utenfor det opprinnelige intervallet lokalt | Utdaterte ved utgangspunktet, rettet under revisjonen | Fortsatt innenfor det opprinnelige intervallet lokalt |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Kritisk  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Høy      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Middels    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Lav       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Totalt** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Dette er **antall varslingsforekomster**, ikke unike sikkerhetsråd eller dokumenterte utnyttelses-
veier. Avstemmingen sammenlignet hvert sikkerhetsråds oppgitte intervall med de opprinnelige
og innsendte integrasjonslåsefilene:

- **75** forekomster hadde beholdte pakker utenfor de opprinnelige intervallene sine.
- **98** forekomster hadde pakker som manglet i de genererte avhengighetstrærne.
- **9** forekomster gjaldt fjernede, utdaterte avhengighetsmanifest som var buntet med.
- **2 poster som først var åpne** var allerede avklart ved utgangspunktet og ble
  merket som rettet av GitHub i løpet av øyeblikksbildet.
- **1 ytterligere rettet post** var også allerede avklart ved utgangspunktet.

Fravær er ikke et testresultat: dokumentasjon for erstatningsprogrammet er registrert
separat. En lokal sammenligning av intervaller er ikke et nytt søk gjennom alle sikkerhetsråd, en varslings-
avvisning eller lukking i GitHub. Antall varsler i push-banneret stemte med de respektive
faktiske åpne statusene, ikke antall returnerte rader uten filtrering.

| Kilde eller innstilling                  | Observert resultat (øyeblikksbilde)                   | Gjenstående handling                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Åpne Dependabot-varsler / avvist        | `182` / `0`; én ekstra rettet post ble returnert | Kjør den paginerte spørringen på nytt og kontroller statusene nå som PR-ene er slått sammen                  |
| Åpne varsler fra kodeskanning          | `0`                                          | Ikke trekk slutninger om fullstendig skannerkonfigurasjon fra en tom liste                            |
| Rådgivninger i repositoriet              | `0`                                          | Beviser ikke at det ikke finnes uoppdagede feil                                               |
| Varsler fra hemmelighetsskanning             | **IKKE VERIFISERT**, HTTP `404`                   | Administrator må skille mellom utilgjengelig tilgang og deaktivert skanning                  |
| Åpne PR-er opprettet av Dependabot       | `0`                                          | Utbedrings-PR-ene ble klargjort manuelt, ikke av en bot                                   |
| CodeQL-konfigurasjon for standardoppsett | **IKKE VERIFISERT**, HTTP `403`                   | Administrator må kontrollere gjeldende innstillinger                                             |
| Sikkerhetsoppdateringer / varslingsinnstillinger | **IKKE VERIFISERT**, HTTP `404`                   | Ingen innstillinger ble endret                                                                  |
| Privat rapportering                  | API-et returnerte `enabled: false`                | Følg [SECURITY.md](SECURITY.md) og MSRC; ikke aktiver et alternativ uten godkjenning |

Det private **varslingsregisteret med 185 rader** beholder alle 182 postene som var åpne i
øyeblikksbildet, samt de tre postene som var rettet og utdaterte ved utgangspunktet. Det inneholder kilde-/ID,
GHSA/CVE, CVSS, pakke-/økosystem, manifest- og utgangspunktlinjer, eksempel, berørt
intervall, første rettede versjon, avhengighetsforhold, status for bot-PR, alder i UTC,
versjoner ved utgangspunktet/og nåværende versjoner, GitHub-status, utbedringsgruppe og håndtering. Manglende API-
data er uttrykkelig merket **IKKE VERIFISERT**. De tre postene som var utdaterte ved utgangspunktet, tilskrives ikke
disse endringene og ble ikke avvist. Ingen løpende lukking tilskrives
dette arbeidet.

### Grupper for utbedring av avhengigheter

Alle de åtte PR-ene nedenfor ble slått sammen i `main` 3. desember 2026.

| Omfang                     | Nylig håndterte forekomster fra det opprinnelige intervallet | Sikkerhets-PR     | Gjeldende migrering |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Modul 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Modul 03, inkludert Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Modul 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Modul 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

Den fullstendige migreringen av modul 04 (#1301) erstatter den minimale eldre avhengighets-
oppdateringen (#1282); begge ble slått sammen. Forekomsttallene er avstemmingen mot det opprinnelige intervallet
som ble registrert i øyeblikksbildet ovenfor, og er ikke et gjeldende varslingstall.

## Sporing av migrering og innebygd kjøring

Alle PR-ene i denne tabellen er slått sammen i `main` (3. desember 2026). Den lokale
dokumentasjonen ble registrert for koden i hver PR før sammenslåing, ikke på `main`; den senere
vertsbaserte kjøringen den `main` er beskrevet under [CI, oppdateringsdekning og
reproduksjon](#ci-update-coverage-and-reproduction). **BESTÅTT** betyr at den navngitte
lokale kontrollen besto på den registrerte koden. Leverandørmocker tester SDK-
integrasjon uten å bevise tilgang til leverandører i sanntid. Delte suiter og overlappende
innebygde/Inspector-kontroller må ikke summeres som uavhengige antall for applikasjonen
.

| Modul | Handling og dokumentasjon                                                                                                                                                                                                                   | Slått sammen PR       | Uttrykkelig avgrensning                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Korrigerte vertens/klient-/modellroller, oppdagelse, MRTR, føderering og påstander om datakontroll; fire lokale referanser og avgrenset Markdown-lint besto                                                                                           | [#1293][pr1293] | Tre diagrammer ble gjennomgått i kildekode, ikke gjengitt                                                                                  |
| 01     | Erstattet oppdiktede/utdaterte API-er for fire språk; C#/Java-kompilering, Python/JS-innlasting/syntakskontroll besto; 36 avgrensede utvekslinger over ekte ledning; endelige JSON-skemakontroller                                                                                | [#1302][pr1302] | Innebygde eksempler ble testet separat; full samsvar med oppstrømsstandarden er ikke sertifisert                                                    |
| 02     | Gjeldende OAuth-/sikkerhetslærdommer og beskyttet eksempel med offisiell SDK; ren npm-installasjon/bygg, 21 tester, separat beskyttet Inspector-/liste med to kall                                                                                      | [#1284][pr1284] | Nettleser-/leverandør-/CIMD-/skyintegrasjon og endelig oppdatering av sikkerhetsråd er fortsatt ikke verifisert                                          |
| 03     | Alle 14 npm-røtter ble gjenopprettet; 13 bygg pluss JS-syntaks, seks fokuserte suiter og 14 sentrale protokollkontroller; sju .NET-bygg/felles røyketest; seks Java-røtter/19 tester; seks innebygde Rust-grupper; 46 Python-kontroller                              | [#1289][pr1289] | En tidsavbruddsfeil oppsto ved oppstart av et Python-underelement; en fullstendig ny kjøring uten endringer besto; modeller i sanntid/identitet/redigeringsprogram/distribusjon ikke verifisert |
| 04     | JS/TS fire ekte protokolltester; Python-/paginering fem tester og begge dokumenterte klienter; frittstående .NET- og Aspire-administrert HTTP-røyketest; Java tre tester og ren verifisering; åtte Inspector-operasjoner                                | [#1301][pr1301] | Fullføringsdata er uttrykkelig simulert; skydistribusjon og endelig oppdatering av npm-revisjonen er ikke verifisert                              |
| 05     | Erstattet eldre bakkanaler med eksplisitte gjeldende flyter, leverandørstyrte kall og kjørbare eksempler; 31 Python-kontroller, fire Java-tester, frakoblede notatbokskontroller og fem Inspector-operasjoner                                      | [#1285][pr1285] | Direkte Azure-/Foundry-/søk/meglere/kvalitet og NVD-skanning ikke verifisert                                                             |
| 06     | Erstattet oppdiktede standardbibliotek-/bidrags-API-er med en avgrenset, ekte CSV-server; seks tester, dokumentert klient og Inspector-liste/filterkall bestått                                                                                   | [#1296][pr1296] | Ingen URL-/filtilgang; publisering og andre plattformer ikke verifisert                                                                 |
| 07     | Erstattet API&#45;er som ikke støttes/statistikk/påstander om samsvar med tre syntetiske, kildebaserte scenarioer; ni tester, klient&#45; og Inspector&#45;liste/kall for desimaltap består                                                                  | [#1298][pr1298] | Ingen klinisk validitet eller live EHR/finans/krav fra leverandør; støtte for ekstern serverrevisjon er ikke verifisert                          |
| 08     | Erstattet ufullstendig pseudokode med gjeldende dokumentoppslag og klientarbeidsflyt; sju nye tester, seks beholdte SQLite&#45;sidecar&#45;tester og Inspector&#45;liste/oppslagskall består                                                               | [#1297][pr1297] | Sidecar er en vanlig Python&#45;hjelper, ikke et MCP&#45;endepunkt                                                                     |
| 09     | Fjernet Chainlit/Semantic Kernel `mcp<2` hindring; gjeldende lokal stdio/HTTP&#45;standard og CLI for avgrensede studieplaner; 11 unittest&#45;kontroller, kompilering og dokumenterte kommandoer består                                                           | [#1286][pr1286] | Det offentlige Learn&#45;endepunktet avviste moderne discovery; valgfri eksplisitt eldre interoperabilitet er separat                        |
| 10     | Samlet gjeldende SDK&#45;laber og fjernet utdaterte, medfølgende Inspector&#45;trær; 17 tester i hash&#45;låste pip&#45; og frosne uv&#45;miljøer; faktiske lyttere, Chromium, midlertidig Git og innfanget editoroppstart; CLI og faktisk Inspector&#45;GUI&#45;bevis | [#1290][pr1290] | Live&#45;inferens, autentisert Toolkit/Copilot&#45;grensesnitt, ekstern kloning og faktisk editor&#45;GUI er ikke verifisert                             |
| 11     | La til én kanonisk database/RAG&#45;app for de 13 leksjonene; 39 tester består, én utelatt test med live&#45;database; regresjonstest for faktisk discovery og Inspector&#45;verktøykontroller                                                                                 | [#1283][pr1283] | Live PostgreSQL/RLS, identitet, embeddings, utrulling og belastning er ikke verifisert                                                     |
| 12     | Korrigerte verktøyoppsett og kompatibilitet/sikkerhetsgrenser; lokale og eksterne mål består; eksisterende kalkulator&#45; og rå moderne kontroller består                                                                                   | [#1288][pr1288] | Gjeldende app&#45;grensesnitt/OAuth/skysteg ikke utført                                                                                 |

Den begrensede, gjeldende beholdningen supplerer de opprinnelige 77 kandidatrotmappene
med nylig innførte delte testserier og erstatningseksempler&#46; Den registrerer
deklarerte avhengigheter separat fra testede kjøretidsmiljøer og observert wire&#45;
atferd&#46; Dokumentasjonsleksjoner, samlede rotmapper, notatbøker, hjelpere, klienter og
fjernede oppstartspakker rapporteres ikke som uavhengig kjørende servere&#46;
Gjeldende SDK&#45;deklarasjoner og låsefiler er beholdt for reproduserbarhet opp mot
den registrerte native dokumentasjonen, ikke som permanente garantier for kompatibilitet&#46; Den
gamle begrensningen for standarden i modul 09 `mcp<2` ble fjernet&#46; Ingen beholdt deklarasjon
hindrer en rettelse for de opprinnelige varslingsintervallene; denne konklusjonen erstatter ikke
blokkerte, nye rådgivningsskanninger&#46; Den private beholdningen av pin&#45;beslutninger
skiller faktiske SDK&#45;deklarasjoner fra brede søketreff på prosjektnavn eller
egenskaper&#46;

## Endringer i protokoll&#45; og sikkerhetsveiledning

| Krav             | Implementert eller utprøvd                                                                                                             | Begrensning                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Tilstandsløs kjerne          | Faktisk discovery; forespørsel `_meta`, serveridentitet, fullstendige resultater; ingen eldre håndtrykk/sesjonsheader i testede moderne baner        | Ikke en uttømmende samsvarstestserie for oppstrøms SDK                                                            |
| Transport               | Native stdio&#45; og Streamable HTTP&#45;klienter/servere; moderne HTTP&#45;ruting/resultatkontroller                                                  | Produksjonsproxy, nettleser, utrulling og opprinnelsespolicyer må valideres for det aktuelle miljøet              |
| MRTR                    | Faktisk oppløsning av inndata eid av klienten/leverandørintegrasjon, typede svar og beskyttet tilstand i relevante eksempler                 | Integritet er ikke det samme som engangsbruk eller idempotens for effekter; nøyaktig autorisert gjentakelse kan gjenta en effekt |
| Discovery&#45;bevis      | Python&#45;klienter sender eksplisitt discovery, validerer `DiscoverResult`, og tar den deretter i bruk                                                   | Bare tvungen modus `discover()` kan returnere syntetiske bufrede data og er ikke bevis fra wire&#45;trafikk                       |
| Resultat/bufringsatferd   | Råkontroller dekker `resultType`, bufferfelt, serveridentitet, deterministisk oppføring og ugyldige/manglende inndata i navngitte testserier       | Normalisering i Inspector er ikke bevis for hvert råfelt                                                 |
| Sideinndeling              | Uforanderlig katalog med 12 ressurser, sider med fire elementer, markørvalidering, lesbare oppføringer og foreldede/feil for ugyldige markører                  | Ingen påstand om snapshot&#45;semantikk for flere skrivere i produksjon                                                      |
| Avviklede funksjoner     | Sampling/Roots/Skiller mellom logging, gjeldende erstatninger og valgfrie abonnementer/merking av fremdrift og Tasks&#45;utvidelsen                | Ingen påstand om at alle valgfrie utvidelser ble distribuert eller utprøvd                                            |
| OAuth og autorisering | Ansvar for ressursserver kontra klient/leverandøransvar, audience/issuer/scope&#45;kontroller, ingen videreformidling av token, CIMD/PKCE/SSRF&#45;veiledning | Interaktiv integrasjon av issuer og kontroller for flere leietakere i produksjon er ikke verifisert                              |
| Tillitsforhold og bivirkninger  | Autorisasjon knyttet til kalleren, avgrensede inndata, minste privilegium, innhold fra ikke&#45;betrodd verktøy og veiledning om avstemming                      | Ingen generell påstand om at handles, merknader eller innholdsfiltre håndhever autorisering                         |

Et søk etter foreldede mønstre i sporet kildekode ga **19** treff, som ble klassifisert i stedet for
å bli fjernet ukritisk&#58; fire gyldige kall til C# stdio&#45;builder, seks påstander om at
sesjonsheadere mangler, én innebygd påstand om MRTR&#45;samplingmetoden, én initialisering av RSA
nøkkelgeneratoren og sju bruk/tester av SDK&#45;ens klasse&#46; Disse fastslår ikke eldre wire&#45;atferd&#46; Historiske sammenligninger, `ClientSession`
eksplisitte eksterne kompatibilitetsmoduser, CLI&#45;aliaser og forklaringer av
avviklede funksjoner er fortsatt tydelig merket med hensikt&#46;
En avgrenset, uavhengig statisk gjennomgang av endrede tillitsgrenser i produksjonskode

rapporterte
ingen nye kildekodesårbarheter med høy konfidens innenfor den gjennomgåtte **avgrensningen
Det var ikke en vurdering av hele grunnlinjen, kjøretid, avhengigheter, utrulling eller formell**. sikkerhet&#46; Begrenset dokumentasjon beholder begrensningene ved SDK&#45;grensetilfeller; ingen
sensitivt funn ble publisert som et offentlig sikkerhetsvarsel&#46;
Skannerbevis og mangler

## Kontroll

| Gjeldende dokumentasjon                           | Forbehold                                                                                                              | Opprinnelige GitHub&#45;varslingsintervaller                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Alle 185 opprinnelige ID&#45;er avstemt mot øyeblikksbildet fra 3&#46; desember&#58; 182 åpne og tre foreldet løst i grunnlinjen; 182 nye lokalt avklart    | Historisk, ikke gjeldende varslingsstatus; ikke dekning av nye varsler eller live&#45;lukking som tilskrives dette arbeidet       | npm&#45;revisjoner         |
| Flere avgrensede revisjoner bestod; flere avsluttende oppdateringer returnerte HTTP                      | ; TLS&#45;feil mot direkte endepunkter ble bevart `429`IKKE VERIFISERT            | **der feil oppstod; tidligere sikkerhetsgrafer alene er ikke revisjonsresultater for moderne migrering** NuGet             |
| Tolv prosjektskanninger rapporterte ingen kjente sårbarheter i kontrollene av kompilerte eiere                           | Ikke bevis på sikkerheten til alle applikasjoner                                           | Cargo                                                                        |
| Seks native revisjoner bestod etter utbedring; informasjonsadvarsler om vedlikehold ble beholdt                           | Samsvar med sikkerhetsråd og antall GitHub&#45;varslingsinstanser er ulike målinger                                       | Java dependency&#45;check                                     |
| Tilgang til NVD&#45;databasen           | API&#45;et var ufullstendig/IKKE VERIFISERT                                                                                            | **ikke en ren skanning**, Python                                                                             |
| Tidligere bevis fra native revisjoner er beholdt; nye låste miljøer gjenopprettes og består                          | Samsvar mellom avhengigheter er ikke sårbarhetsskanning; tidligere resultater sertifiserer ikke alle endelige miljøer `pip check`                                  | Valgfritt kildekodebygg av Inspector |
| Modul 10s eksplisitte overstyringer&#58; revisjoner av rotmappe, web og oppstarter ga null treff; oppdatering av separat CLI&#45;delprosjekt feilet | TLS `429`/Kildekodeutgivelse, npm&#45;publisering, CLI, GUI og revisjon av hele treet er separate påstander | CodeQL                           |
| PR&#45;kontrollene for modul 03 bestod fem språkanalyser; kjøringen                          | på [`main` bestod alle seks `5fea3b7`][main-codeql] legger til Actions (Observerte kjøringer beviser ikke konfigurasjon for hele repositoriet; innstillinger for standardoppsett er)   | IKKE VERIFISERT **Hemmeligheter**       |
| Endelig skanning av den redigerte arbeidstreet fant én uendret, utløpt lab&#45;JWT; ingen bekreftet aktiv legitimasjon; API utilgjengelig                         | Ikke en kontroll av gyldigheten til aktive legitimasjoner eller en fullstendig historikkskanning; ingen rotasjon eller omskriving av historikken         | Inspector CLI&#45;kontroller brukte den offisielle kildekode&#45;committen                      |

&#46; Kjøring av versjon
`2069a1a4d8c777360621f4c90c04017012bd5fae`ble `2.17.0` fastslått fra denne kildekoden&#46; Samsvar med npm&#45;publiseringen forble utilgjengelig&#46;
Modul 10 dokumenterer smale, reproduserbare overstyringer av valgfrie verktøy og separat
GUI&#45;bevis; disse resultatene sertifiserer ikke det urørte CLI&#45;treet som brukes andre steder&#46;
CI, oppdateringsdekning og reproduksjon

## PR

[la til native validering med banefiltrering, manifestoppdagelse, #1281][pr1281] avhengighetskanter for delte testserier og Dependabot&#45;dekning&#46; Den er slått sammen med
Gjeldende dokumentasjon fra vertsmiljøet per
`main`.

### På `main`

commit `main` , som omfatter alle `5fea3b7f8d0919dd089a52c916daa0c89d44602c`migrerings&#45; og nybegynnerreise&#45;PR&#45;er&#58;
Den

- eksempelvalideringskjøringen [push&#45;hendelse;][main-ci] (arbeidsflyt [definisjon
  lyktes&#58; 29 av 29 jobber](.github/workflows/samples-ci.yml)) **bestod
  Disse omfatter utvalgsjobben pluss**. 28 native kjøringsenheter **6 Cargo, 8 Maven, 3 npm, 2 NuGet og 9 pip**
  (&#46; Ingen ble hoppet over&#46;)CodeQL&#45;kjøringen
- bestod alle [seks][main-codeql] analysejobber&#58; Rust, **Actions, Python, JavaScript** TypeScript, Java
  Kotlin og C/&#46; GitHub rapporterte/hendelsen som#; den effektive konfigurasjonen for standardoppsett er fortsatt
  IKKE VERIFISERT `dynamic`se
  **tabellen med innstillinger** (En lokal omkjøring på samme commit bestod [regresjoner i infrastrukturen](#historical-security-alert-snapshot-and-local-applicability)).
- det tidligere øyeblikksbildet nedenfor registrerte 49 **50** &#46; Den fullstendige utvalgsrapporten
  (oppdaget på nytt)økosystem
  oppføringer i mapper som dekker **71** sporede/manifest&#45; og låsefiler, **99** kjørbare enheter og
  medlemmer dekket **28** av en delt testserie&#46; **43** De senere PR&#45;ene for nybegynnerreisen er for det meste dokumentasjon, men fire av dem
  1329 og

endret også notatbøker, kode eller tester, og
(#1323, #1325, #PR #1332) 1332 endret eksempelregisteret&#46; Disse endringene kom etter bevisene i modulens
sporer før sammenslåing; den vellykkede vertsbaserte kjøringen på #dekker dem&#46;
Kjøringen fastslår ikke tilgang til aktive leverandører, oppførsel i grafiske verktøy eller `main` hjelpeteknologi, personvern for tokenfiler i Windows eller alle innebygde
dokumentasjonseksempler&#46;
Modul 00, 01 og 12 har ingen vertsbasert kjøringsenhet; dokumentasjonen for dem er
de tidligere lokale kontrollene og kontrollene innebygd i teksten som er registrert ovenfor, ikke den vertsbaserte matrisen&#46;
Historisk dokumentasjon før sammenslåing
Ved det tidligere integrerte kildekodeøyeblikksbildet

### beholder opprinnelige revisjonskandidater eksplisitte klassifiseringer&#46;

oppdagede økosystem (`a76d99d1…`):

- **77** oppføringer i mapper dekker
- **71** sporede manifest&#45;/og låsefiler&#46; **99** native kjøringsenheter dekker seg selv og
  medlemmer i delte
- **28** testserier; ingen av disse 71 oppføringene er utelatt i stillhet&#46; **43** regresjoner i infrastrukturen bestod, inkludert faktisk dekning av Dependabot&#45;YAML
  for selvstendige klienter,
- **49** sideinndeling,
  ruting av hjelpere og sporede løsnings/baner&#46;/Den regenererte statiske beholdningen fant
  avhengighetsdeklarasjoner og
- analyserte **72** Python&#45;filer&#46; Syntaksanalyse er ikke programkjøring&#46;
  Tallene bruker ulike, eksplisitte nevnere&#46; En delt testserie telles ikke på nytt **96** for hvert produksjonsprosjekt&#46; Innebygde Markdown&#45;eksempler kjøres ikke alle av

arbeidsflyten; den separate dokumentasjonen med fire språk for modul 01 må ikke
presenteres som dekning i den vertsbaserte matrisen&#46;
Nøyaktige argumentlister for installasjon
bygging

og testing for hver enhet vedlikeholdes i/eksempelregisteret/og forklares i
[dokumentasjonen for kjøreren](../../.github/samples.json) &#46; Manglende kommandoer, avslutningskoder som ikke er null
[og tomt testfunn gjør at kjøringen feiler, ikke at tester hoppes over&#46;](.github/scripts/README.md)Kommandoen ovenfor oppretter en lokal utvalgsrapport; ikke legg inn genererte logger
eller autentiserte eksporter&#46; Kompilering av Python&#45;syntaks er ikke et pakkebygg,

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

og en vellykket utvelger betyr ikke at applikasjonsmatrisen lyktes&#46;
Den
første integrasjonskjøringen

feilet på grunn av en feilaktig løsningsbane i modul 04 [og manglende tidligere manifestfiler for modul 08][initial-ci] 10&#46; Sistnevnte ble tilføyd i
migreringene deres&#46; En andre kjøring bekreftet feilen i løsningsbanen&#46; Den ble/korrigert i PR
1281, med en regresjonstest som feiler før rettelsen&#46; Den
andre kjøringen bestod de øvrige 28 jobbene, inkludert erstatningene for modul 08 #10&#46;
Den/korrigerte kjøringen med kombinert kildekode
validerte revisjonen før sammenslåing [VELLYKKET, 29 av 29 jobber bestod][final-ci] Disse omfattet discovery&#45;
`a76d99d1…`: **og infrastrukturjobben pluss alle**. 28 native kjøringsenheter
Ingen jobb var **ventende, avbrutt, mislykket eller hoppet over da det endelige resultatet ble lest&#46; Dokumenterte**. utelatte testtilfeller, som tilfellet med live&#45;database, gjelder fortsatt; vellykkede jobber
fastslår ikke dekning av live&#45;integrasjon eller alle innebygde dokumentasjonseksempler&#46;
Integrasjonshistorikk
Modul&#45;PR&#45;ene ble utarbeidet som native stabler og uavhengige PR&#45;er, og deretter slått sammen

### med

3&#46; desember 2026&#46; Den tidligere rekkefølgen for gjennomgang er beholdt som
referanse&#58; `main` Native stabel
deretter

- Native stabel **1287**: [#1278][pr1278] , deretter [#1284][pr1284].
- Modul 04s &#46;NET&#45;testserie bruker hjelperen fra modul 03&#46; **1299**: [#1279][pr1279], [#1289][pr1289]Native stabel [#1301][pr1301];
  deretter
- De gjenværende modul&#45;PR&#45;ene var uavhengige&#46; Oppdateringer av historiske dokumenter i rotmappen **1300**: [#1277][pr1277] finnes i [#1290][pr1290].
- ; denne rapporten og CI&#45;infrastrukturen finnes i
  Stabelgrunnlag [#1280][pr1280]rekkefølge
  [#1281][pr1281].

hode/køkontroller ble utført før registrering, og nøyaktige/etterbetingelser ble verifisert etterpå&#46; Stabelregistreringen/slo ikke
sammen **PR&#45;er, aktiverte automatisk sammenslåing, avviste varsler, rebased andre eieres greiner eller endret** grener
ei heller endret
innstillinger. De påfølgende sammenslåingene er dokumentert i PR-historikken.

## Dokumentasjon og gjenværende arbeid for operatører

De opprinnelig bekreftede manglende lokale referansene og utgåtte målene ble
rettet eller fjernet gjennom PR-ene til modulene de tilhører. Erstatningslenkene ble
kontrollert, ikke gjettet. Tilgangsbegrensede/betingede mål forblir
uttrykkelig ubekreftet. Dokumentasjon fra avgrenset lint-kjøring er ikke en påstand om at hele repositoriet er uten feil:
formateringsfunn som er beholdt, særlig lange linjer i modul 01/02/04 og
noe avansert materiale, er oppgitt i de enkelte PR-ene. En fullstendig
Markdown-kontroll av lenker før sammenslåing fant **818 lokale referanser** i **174
dokumenter**. Av **449 eksterne mål**, **441** ga 441 et vellykket resultat; åtte forblir
ubekreftet på grunn av avviste/betingede svar, tidsavbrudd for nettverket eller to
GitHub-sider for sosial navigering som returnerte anonym HTTP 404. Ankere, rå HTML,
URL-er ved kjøretid og atferd i brukergrensesnittet etter innlogging ble ikke bekreftet. En separat lokal
kontroll av de engelske dokumentene ved denne oppdateringen (utenfor `translations/` og
`translated_images/`) fant **1 520 lokale filreferanser** i **175 dokumenter**
og ingen faktisk manglende mål; det ene flaggede elementet er et falskt positivt funn fra en kodeblokk
i `03-GettingStarted/10-advanced/README.md`. Den brukte en annen
tellemetode enn de historiske tallene ovenfor, så de to settene er ikke
sammenlignbare, og den kontrollerte ikke eksterne lenker på nytt. Disse forblir **UBEKREFTET**
for den sammenslåtte tilstanden.

Alle endrede engelske Markdown-kilder må oversettes på nytt etter gjennomgang. Hver
PR for en modul og for nybegynnerreisen lister opp de nøyaktige kildebanene; den begrensede
endelige `retranslation-paths.json` gir samlet oversikt for migrerings-PR-ene. Denne
oppdateringen endrer også `README.md`, `changelog.md` og `REMEDIATION_REPORT.md`.
Ikke rediger genererte oversettelser manuelt. Ved `main` innsjekkingen `5fea3b7`, har ingen innsjekking
berørt `translations/` siden 2. desember 2026, så oversatte kopier henger etter
de sammenslåtte engelske endringene. Bare `samples-ci.yml` følges opp under
`.github/workflows/`; oversettelsesarbeidsflyten som `AGENTS.md` refererer til
finnes ikke i denne utsjekkingen. Vedlikeholderne må bekrefte hvilken Co-op Translator-prosess som er i bruk, i stedet for å anta at genereringen ble kjørt.
de må følge.

Gjenstående tiltak krever en autorisert vedlikeholder eller et godkjent miljø:

1. Nå som PR-ene er slått sammen, kjør alle paginerte varslingseksporter på nytt og gjennomfør nye
   native rådgivende skanninger, og sammenlign resultatene med det historiske øyeblikksbildet ovenfor.
   Ikke betrakt sammenslåtte rettelser som lukkede varsler. Avstem de tre
   foreldede grunnlinjeregistreringene før noen avvises.
2. Bekreft hemmelighetsskanning, push-beskyttelse, innstillinger for sikkerhetsoppdateringer og
   den faktiske CodeQL-dekningen. Følg MSRC ved rapportering av sensitive forhold.
3. Fullfør kontroller av aktive/PKCE-/CIMD- og database-/RLS-, modell- og sky-/proxy-, brukergrensesnitt- og
   distribusjoner med godkjente ressurser og legitimasjon. Ikke betrakt mocker
   eller loopback-fixtures som slike integrasjoner.
4. Undersøk begrensningene i oppstrøms SDK-er og blokkert skannerbevis, og bekreft
   hele samsvarstestsuiten før det hevdes at fullstendig samsvar er oppnådd.
5. Generer oversettelsene på nytt gjennom den vedlikeholdte prosessen, og bekreft at den
   ble kjørt, siden de sammenslåtte engelske endringene ennå ikke gjenspeiles.

**Kort sagt:** migrerings- og nybegynnerreiseendringene er slått sammen i
`main`. Ved `5fea3b7`valideringen av Sample på vertstjenesten (29 av 29 jobber) og CodeQL
(seks av seks analyser) kjøringer lyktes, førsteparts undervisningseksempler har oppdaterte
fungerende erstatninger uten nett, og gjenværende mangler er dokumentert. Den nåværende
tilstanden i Sikkerhet-fanen er ikke kontrollert på nytt for denne rapporten: de 182 åpne varslene
i det historiske øyeblikksbildet er eldre enn sammenslåingene og er ikke et aktuelt antall.
Fullstendig sertifisering av distribusjon, skannere og protokoller er **ikke fastslått**.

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
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->