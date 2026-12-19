# Valideringsrevisjon av MCP-læreplanen

> **Historisk grunnlinje, 2. desember 2026:** Denne delrapporten bevarer
> de opprinnelige revisjonsøyeblikksbildene og eksempelresultatene; den er ikke en aktuell migrerings
> statusrapport eller en sikkerhetsklarering. Se
> [utbedringsrapporten](./REMEDIATION_REPORT.md) for senere endringer, aktuell
> verifikasjonsdekning og gjenværende hindringer. Den tilhørende rapporten blir
> levert separat i [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> den relative lenken krever at denne PR-en integreres.
>
> **Korrigering, 3. desember 2026:** Den koordinerende revisjonens inspeksjon av
> den faktiske tilstanden for hver post viste at begge eksportene med 185 poster inneholdt
> **184 åpne varsler** (21 kritiske, 45 høye, 96 middels, 22 lave) og ett middels
> varsel som allerede var rettet 23. oktober, før denne revisjonen. En uavhengig
> paginert spørring bekreftet disse tilstandene. Push-banneret med 184 varsler var
> korrekt; 185 returnerte poster betydde ikke 185 åpne varsler. Ingen aktive lukkinger
> tilskrives de foreslåtte oppdateringene. De opprinnelige tallene nedenfor beholdes
> som historisk rapportering, ikke som korrigerte tall for nåværende tilstand; se
> [utbedringsrapporten](./REMEDIATION_REPORT.md) for den endelige avstemmingen.
> Avviste Dependabot-
> varsler, åpne varsler fra kodeskanning og varsler om sikkerhetsproblemer i repositoriet ga alle
> null; disse tallene fastslår ikke skannerdekning. Skanning etter hemmeligheter
> returnerte HTTP 404, og sikkerhetsinnstillinger returnerte HTTP 403/404, så disse
> forblir **IKKE VERIFISERT**. Oppdateringer i åpne PR-er er ikke aktive lukkinger av varsler.

## Sammendrag

**Status: delvis; ikke en sikkerhetsklarering.** Denne revisjonen tok utgangspunkt i
`main` på `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` 2. desember,
2026. Genererte oversettelser og oversatte bilder ble utelatt.
Beskrivelsene av rettinger viser til de klargjorte pull requestene, ikke endringer som allerede er
slått sammen til `main`.

Den gjeldende spesifikasjonen er fortsatt **2026-07-28**. Flere testede eksempler
bruker denne revisjonen; åtte testede JavaScript-/TypeScript-servere forhandler fortsatt om
2025-11-25. Dette er eksempler på eldre kompatibilitet, ikke implementasjoner av den gjeldende protokollen.
implementasjoner.

Begge paginerte GitHub-øyeblikksbildene inneholder **185 åpne Dependabot-varsler**.
Ingen varsler ble avvist, ingen pull requests ble slått sammen, og ingen hemmelighet ble
rotert. Skanning etter hemmeligheter var utilgjengelig; et tomt svar for varsler fra kodeskanning
fastslår ikke at CodeQL dekker repositoriet.

| Alvorlighetsgrad | Aktive før | Aktive etter | Nye utenfor opprinnelig intervall lokalt | Allerede løst i den reviderte hovedgrenen | Fortsatt berørt eller ikke oppgradert lokalt |
|---|---:|---:|---:|---:|---:|
| Kritisk | 21 | 21 | 4 | 2 | 15 |
| Høy | 45 | 45 | 36 | 0 | 9 |
| Middels | 97 | 97 | 89 | 1 | 7 |
| Lav | 22 | 22 | 20 | 0 | 2 |
| Totalt | 185 | 185 | 149 | 3 | 33 |

Dette er **antall varselinstanser**, ikke unike sårbarheter. Lokale
sammenligninger av intervaller er ikke det samme som GitHub-løsninger, en ny, omfattende skanning etter sikkerhetsvarsler
eller bevis på utnyttbarhet. GitHub-tallene forblir uendret frem til
vedlikeholderne slår sammen gjeldende endringer og GitHub beregner varslene på nytt.

Den begrensede tilhørende rapporten inneholder varselregisteret med 185 rader, opprinnelige
og endelige versjonssammenligninger, identifikatorer for sikkerhetsvarsler, grupper av rettinger, individuelle
hindringer og den fullstendige oversikten. Rå, autentiserte eksporter av varsler og
redigerte kandidater fra skanning etter hemmeligheter er med vilje **ikke lagt inn i dette
offentlige repositoriet**, i samsvar med [SECURITY.md](./SECURITY.md).
Den tilhørende rapporten og kommandoresultatene oppbevares sammen med revisjonsøkten.

## Grunnlinje

Offisielle kilder ble kontrollert **2026-12-02 UTC**. En pakkeversjon er ikke en
protokollversjon, og en kunngjøring om en utgivelse beviser ikke at et eksempel kan bygges.

| Komponent | Siste observerte stabile versjon | Kilde og forbehold |
|---|---|---|
| MCP-spesifikasjon | 2026-07-28 | [Spesifikasjon](https://modelcontextprotocol.io/specification), [utgivelses-](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [endringslogg](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Den fullstendige, paginerte utgivelseshistorikken inneholdt ingen nyere utgivelse eller RC; 2026-07-28-RC kom før den endelige utgivelsen. |
| Python `mcp` | 2.3.0 | [Offisiell utgivelse](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 eller nyere. |
| TypeScript-SDK med separate pakker | 2.4.0 | [Offisiell utgivelse](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core og server-legacy er separate pakker. Node-adapterens utgivelse er 2.1.2. |
| Monolittisk TypeScript-SDK `@modelcontextprotocol/sdk` | 1.32.2 | [Offisiell utgivelse](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Ikke installer en monolittisk SDK 2.4.0 som ikke finnes. |
| C# `ModelContextProtocol` | 2.4.0 | [Offisiell utgivelse](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Kjøring i kjøretidsmiljøet er fortsatt ikke verifisert her. |
| Java-SDK | 2.2.0 | [Offisiell utgivelse](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Offisiell utgivelse](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI og den underliggende Java-SDK-en har ulike versjonsnumre. |
| Rust `rmcp` | 3.12.1 | [Offisiell utgivelse](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Finnes ikke | Fant ingen sporede Go-avhengighetsmanifest i de reviderte engelske modulene. |
| MCP Inspector | 2.17.0-utgivelse | [Offisiell utgivelse](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Det konfigurerte npm-speilet rapporterte 2.16.0; samsvar mellom publiseringer og kjøring av Inspector 2.17.0 er **IKKE VERIFISERT**. |
| Autorisasjon | 2026-07-28 | [Offisielle autorisasjonskrav](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Beste praksis for sikkerhet | 2026-07-28 | [Offisiell sikkerhetsveiledning](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Varselregister

Det begrensede registeret har én rad for hvert aktive varsel, inkludert kilde,
nummer, GHSA/CVE, alvorlighetsgrad og oppgitt CVSS-poengsum, pakke, økosystem, manifest,
modul, berørt intervall, rettet versjon, avhengighetsforhold og omfang,
Dependabot-PR, alder i UTC-dager, grunnlinjeversjoner, endelige versjoner og håndtering.
Manglende felt er merket **IKKE VERIFISERT**, og er ikke utledet.

Eksporten inkluderer alle sider med åpne og avviste Dependabot-varsler, åpne
varsler fra kodeskanning og sikkerhetsvarsler for repositoriet. Begge øyeblikksbildene returnerte:

| Kilde | Observert resultat |
|---|---|
| Åpne Dependabot-varsler | 185: 179 npm, 2 pip, 4 Rust |
| Avviste Dependabot-varsler | 0 |
| Åpne varsler fra kodeskanning | 0; aktivering av skanner og språkdekning ikke verifisert |
| Åpne varsler fra skanning etter hemmeligheter | **IKKE VERIFISERT: HTTP 404**, deaktivert eller utilgjengelig |
| Sikkerhetsvarsler for repositoriet | 0 |
| Åpne Dependabot-PR-er | 0; ingen Dependabot-PR-er å gjennomgå eller slå sammen |

Tre aktive varsler er utdaterte sammenlignet med de reviderte `main` låsefilene. Det
begrensede vedlegget dokumenterer nøyaktige bevis og anbefaler ny beregning før
man vurderer å `inaccurate` avvise dem. De tilskrives ikke disse rettingene.
De andre uløste gruppene har en angitt eierrolle, en tydelig hindring og
et midlertidig risikoreduserende tiltak; repositoriet har ikke tildelt noen enkeltperson som eier.

### Klargjorte pull requests

| Omfang | Pull request | Opprinnelige varselinstanser som nylig ble håndtert | Begrensninger |
|---|---|---:|---|
| Modul 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Alle 12 autentiseringstester består; dette er ikke en påstand om et rent npm-audit-resultat. |
| Modul 03 npm og kalkulatorer | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | To plassholderkommandoer for tester mislykkes; ren installasjon av basic-host er blokkert; migreringen fra den eldre SDK-en er ufullstendig. |
| Lab-låsefiler for modul 10 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | To foreldreløse oppføringer i låsefilen som allerede var rettet, ble også fjernet; eksterne Git-/skrivebordshandlinger ble ikke utført. |

Opprinnelig pakkebehandling ble brukt til å løse avhengigheter. Eksisterende SHA512-integritetsverdier
ble beholdt for uendrede npm-artefakter. Python-låsefiler bevarer sine opprinnelige
offentlige artefakt-URL-er og hasher; avhengighetsgrafene samsvarer med opprinnelig `uv`
generering. Ingen registers-URL-er som er spesifikke for et speil, ble tilsiktet innført.
Modul 04 har ingen netto endring i avhengigheter: det forsøkte ikke å løse
de gjenværende varslene.

## Oversikt

Den statiske oversikten inneholder **77 mulige eksempellab-/røtter** og **46
avhengighetsmanifest** på tvers av modulene 00 til 12. Noen røtter er samle-
leksjoner eller laber med innebygd kode; dette er ikke en påstand om at 77 uavhengig kjørbare
applikasjoner eller alle kodeblokker er uttømmende opplistet.

<!-- audit:inventory-summary -->

| Registrert type | Mulige røtter |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/innebygde kodebiter | 16 |
| Notatbok | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

Den begrensede oversikten inneholder de forespurte feltene per rot: modul, sti,
språk, oppgitt kjøretidsmiljø, deklarasjon av MCP-SDK og løst versjon når
tilgjengelig, nevnte og observerte protokollversjoner, transportindikatorer, status for gjennomgang av
autorisasjon, registrering av tester, gjennomgangsstatus for README-/kjøreinstruksjoner og antall varsler
etter alvorlighetsgrad. Treff på nøkkelord er uttrykkelig ikke bevis på korrekt autorisasjon
eller transportatferd.

### Versjonslåser og kompatibilitetsbeslutninger

- Gjeldende TypeScript-pakker med modulær struktur i autentiseringseksempelet løses til SDK 2.4.0;
  manifestintervallene er kompatible med denne stabile versjonslinjen.
- Testede eksempler med monolittisk SDK 1.x er fortsatt eldre varianter. Behold merkelappene deres frem til
  importer, API-er, manifest, klienter og protokollkontroller migreres samlet; et
  bestått TypeScript-bygg alene er ikke tilstrekkelig.
- Eksempelets Python- `<2` versjonsgrense beskytter kompatibiliteten med Chainlit og/Semantic Kernel
  . En ny, begrenset avhengighetsløsning besto `pip-audit`. Fjerning av
  grensen uten å teste integrasjonen er **IKKE VERIFISERT**.
- Rust- `rmcp` deklarasjonene i versjon 2.1.0 ligger etter den stabile 3.12.1. Java-eksempler som bruker Spring
  AI 2.0.2 ligger etter 2.1.0. Kompatibilitet og utbedring med disse begrensningene
  krever verktøykjedene som mangler; ingen uprøvd større oppgradering ble utført.
- C-# deklarasjoner på 2.4.0 samsvarer med den observerte SDK-grunnlinjen, men pakkerestaurering,
  bygg, tester og protokollkjøring er fortsatt **IKKE VERIFISERT**.
- Inspector-avhengighetene omfatter eldre SDK-komponenter og forhåndsutgivelser. Avviket i
  speilet gjør at vi ikke kan hevde at den nyeste Inspector ble installert.

Det begrensede vedlegget inneholder oversikten over versjonslåser i kildekodelinjene og beslutningene.
Omtaler i løpende tekst behandles ikke automatisk som håndhevede avhengighetsgrenser.

## Samsvar med spesifikasjonen

Statusene nedenfor gjelder for de **oppgitte bevisene**, ikke alle forekomster i
repositoriet. Korrekt dokumentasjon er noe annet enn samsvar i kjøretid.

<!-- audit:conformance -->

| Krav | Vurdering | Fil/linjebevis | Forbehold |
|---|---|---|---|
| Tilstandsløs kjerne og forespørselsmetadata | Korrekt i veiledningen; eldre kode gjenstår | `01-CoreConcepts/mcp-2026-07-28.md:73` | Sju moderne kontroller av Python-oppdagelse besto; åtte testede JS-/TS-mål bruker fortsatt den eldre håndtrykkprosessen. |
| Oppdagelses- og versjonsfeil | Korrekt i veiledningen og testet moderne delsett | `01-CoreConcepts/mcp-2026-07-28.md:73` | Sju mål avviste en versjon som ikke støttes, med -32022. |
| Rutingoverskrifter og fjernet GET-/gjenopptakbarhet | Korrekt i veiledningen; andre HTTP-eksempler IKKE VERIFISERT | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | HTTP-tester for autentisering består; ingen samsvarspåstand for HTTP i hele repositoriet. |
| MRTR-inndataforespørsler og -svar | Feilaktig eksempel rettet | `01-CoreConcepts/mcp-2026-07-28.md:106` | Eksempelet bruker nå metoden/params og et objektskjema; InputRequiredResult validert mot MCP 2.3.0-typer. |
| Obligatorisk resultType | Manglende forklaring lagt til; testet delsett er korrekt | `01-CoreConcepts/mcp-2026-07-28.md:135` | Alle observerte vellykkede moderne svar fra røyktester inneholder complete. |
| Fjernet ping og logging/setLevel | Manglende forklaring lagt til | `01-CoreConcepts/mcp-2026-07-28.md:151` | Loggnivå per forespørsel er dokumentert; fraværet av disse metodene ble ikke testet uttømmende. |
| Oppgaver og utvidelser | Korrekt i veiledningen; merkelapper i studiehåndboken korrigert | `01-CoreConcepts/mcp-2026-07-28.md:170` | Eksperimentelle Tasks-integrasjoner ble ikke kjørt fullt ut. |
| Bufferfelter og deterministiske lister | Ufullstendig forklaring korrigert; observert i testet delsett | `01-CoreConcepts/mcp-2026-07-28.md:144` | Moderne cachebare røyksvar ble undersøkt; gjentatte verktøylister beholdt rekkefølgen innenfor hver prosess. |
| Feil for manglende ressurs -32602 | Korrekt i veiledningen; dekning av kjøretidsfeil IKKE VERIFISERT | `01-CoreConcepts/mcp-2026-07-28.md:225` | Det hevdes ikke at grenen for manglende ressurs ble testet på hver server. |
| 3.14 Prøvetaking | Korrekt avviklingsvarsel og erstatning | `03-GettingStarted/14-sampling/README.md:4` | Erstatningskall med leverandørstøtte er UVERIFISERT uten legitimasjon. |
| 5.4 Røtter | Korrekt avviklingsvarsel og erstatning | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Røtter er uttrykkelig ikke en mekanisme for tilgangskontroll. |
| 5.6 Prøvetaking | Korrekt avviklingsvarsel og erstatning | `05-AdvancedTopics/mcp-sampling/README.md:4` | Justering/leverandøreksempler er ikke uttømmende testet. |
| Eksplisitte håndtak på tvers av kall | Korrekt i veiledningen; presisering av autorisasjon lagt til | `01-CoreConcepts/mcp-2026-07-28.md:93` | Tilknytning til kalleren, autorisasjon per operasjon, utløp og tilbakekalling er dokumentert. |
| Vert/klient/server/modellterminologi | Korrekt i utvalgte kjernedefinisjoner; global gjennomgang er UVERIFISERT | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | En vert oppretter klientkomponenter; modellens hensikt utgjør ikke i seg selv en MCP-transportimplementering. |

<!-- /audit:conformance -->

Sju Python-mål godtok oppdagelse den 2026-07-28 og avviste en ustøttet
versjon med `-32022`; åtte JavaScript-/TypeScript-mål forhandlet fram den eldre
tilsvarende varianten i stedet. Gjentatte `tools/list` forespørsler hadde stabil rekkefølge innenfor
hver testede prosess. Dette beviser ikke rekkefølge på tvers av instanser eller alle
scenarioene i samsvarstestsuiten.

## Eksempelresultater

**BESTÅTT** nedenfor betyr at den navngitte kontrollen besto, ikke at alle forespurte
ende-til-ende-scenarioer besto. **RETTET** angir en gjenskapt og korrigert
feil. **IKKE BESTÅTT** betyr at en utført kontroll mislyktes. **BLOKKERT** betyr at nødvendig
dekning er ufullstendig. Den fullstendige matrisen per rot følger.

<!-- audit:sample-results -->

| Rot | Utførte kontroller | Status | Forbehold |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm-pakke BESTÅTT | BLOKKERT | Bygging/installasjonskontrollene bestått; fullstendig eksempeldekning/for integrasjon er fortsatt ufullstendig |
| `03-GettingStarted/01-first-server/solution/dotnet` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/01-first-server/solution/java` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/01-first-server/solution/python` | stdio BESTÅTT (2026-07-28) | BLOKKERT | Stdio-røyktest bestått; ikke en fullstendig README-/skybasert/HTTP-validering |
| `03-GettingStarted/01-first-server/solution/rust` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/01-first-server/solution/typescript` | npm-pakke BESTÅTT; stdio BESTÅTT (2025-11-25) | BLOKKERT | Stdio-røyktest bestått; ikke en fullstendig README-/skybasert/HTTP-validering |
| `03-GettingStarted/02-client` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/02-client/solution/dotnet` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/02-client/solution/java` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/02-client/solution/python` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/02-client/solution/rust` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/02-client/solution/server` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/02-client/solution/typescript` | npm-pakke BESTÅTT; stdio BESTÅTT (2025-11-25) | BLOKKERT | Stdio-røyktest bestått; ikke en fullstendig README-/skybasert/HTTP-validering |
| `03-GettingStarted/03-llm-client/solution/dotnet` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/03-llm-client/solution/java` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/03-llm-client/solution/python` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/03-llm-client/solution/rust` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm-pakke BESTÅTT; stdio BESTÅTT (2025-11-25) | BLOKKERT | Stdio-røyktest bestått; ikke en fullstendig README-/skybasert/HTTP-validering |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio BESTÅTT (2026-07-28) | BLOKKERT | Stdio-røyktest bestått; ikke en fullstendig README-/skybasert/HTTP-validering |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm-pakke BESTÅTT; stdio BESTÅTT (2025-11-25) | BLOKKERT | Stdio-røyktest bestått; ikke en fullstendig README-/skybasert/HTTP-validering |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/06-http-streaming/solution/python` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/10-advanced/code/python` | stdio BESTÅTT (2026-07-28) | BLOKKERT | Stdio-røyktest bestått; ikke en fullstendig README-/skybasert/HTTP-validering |
| `03-GettingStarted/10-advanced/code/typescript` | npm-pakke IKKE BESTÅTT | IKKE BESTÅTT | Byggingen besto; den angitte testen er en feilende plassholder |
| `03-GettingStarted/11-simple-auth/code/basic/python` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm-pakke BESTÅTT | BLOKKERT | Byggingen/installasjonskontrollene bestått; fullstendig eksempeldekning/for integrasjon er fortsatt ufullstendig |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm-pakke BESTÅTT | BLOKKERT | Byggingen/installasjonskontrollene bestått; fullstendig eksempeldekning/for integrasjon er fortsatt ufullstendig |
| `03-GettingStarted/11-simple-auth/solution/python` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm-pakke BESTÅTT | BLOKKERT | Byggingen/installasjonskontrollene bestått; fullstendig eksempeldekning/for integrasjon er fortsatt ufullstendig |
| `03-GettingStarted/14-sampling/code/python` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/14-sampling/solution/python` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm-pakke IKKE BESTÅTT | IKKE BESTÅTT | Byggingen besto; den angitte testen er en feilende plassholder |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm-pakke IKKE BESTÅTT | BLOKKERT | Ren installasjon blokkert fordi nødvendig artefakt fra speilet ikke var tilgjengelig |
| `03-GettingStarted/samples/csharp/src` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/samples/java/calculator` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/samples/javascript` | npm-pakke BESTÅTT; stdio BESTÅTT (2025-11-25) | RETTET | Gjenskapt feil i stdout-protokollen korrigert; regresjonstester for aritmetikk og divisjon med null består |
| `03-GettingStarted/samples/python` | stdio BESTÅTT (2026-07-28); 2 pytest-tester og direkte protokoll-/funksjonskontroller BESTÅTT | BESTÅTT | Stdio-kontrollene for kalkulatoren besto; dette er ikke en generell samsvarssertifisering |
| `03-GettingStarted/samples/rust` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `03-GettingStarted/samples/typescript` | npm-pakke BESTÅTT; stdio BESTÅTT (2025-11-25) | RETTET | Gjenskapt feil i stdout-protokollen korrigert; regresjonstester for aritmetikk og divisjon med null består |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `04-PracticalImplementation/samples/java/containerapp` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `04-PracticalImplementation/samples/javascript` | npm-pakke BESTÅTT; stdio BESTÅTT (2025-11-25) | BLOKKERT | Stdio-røyktest bestått; ikke en fullstendig README-/skybasert/HTTP-validering |
| `04-PracticalImplementation/samples/python` | stdio BESTÅTT (2026-07-28) | BLOKKERT | Stdio-røyktest bestått; ikke en fullstendig README-/skybasert/HTTP-validering |
| `04-PracticalImplementation/samples/typescript` | npm-pakke BESTÅTT; stdio BESTÅTT (2025-11-25) | BLOKKERT | Stdio-røyktest bestått; ikke en fullstendig README-/skybasert/HTTP-validering |
| `05-AdvancedTopics` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `05-AdvancedTopics/mcp-oauth2-demo` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `05-AdvancedTopics/web-search-mcp` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `08-BestPractices/reliability-sidecars/python` | 6 unittest-tester BESTÅTT | BESTÅTT | Dokumentert lokal pålitelighetsøvelse testet; ingen integrasjon med vertstjeneste hevdes |
| `09-CaseStudy/docs-mcp/solution/python` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio BESTÅTT (2026-07-28) | BLOKKERT | Stdio-røyktest bestått; ikke en fullstendig README-/skybasert/HTTP-validering |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm-pakke BESTÅTT | BLOKKERT | Byggingen/installasjonskontrollene bestått; fullstendig eksempeldekning/for integrasjon er fortsatt ufullstendig |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOKKERT (2026-07-28) | BLOKKERT | Oppdagelse/værmock bestått; eksterne Git- og VS Code-verktøy ble med hensikt ikke kjørt |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm-pakke BESTÅTT | BLOKKERT | Byggingen/installasjonskontrollene bestått; fullstendig eksempeldekning/for integrasjon er fortsatt ufullstendig |
| `11-MCPServerHandsOnLabs/00-Introduction` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `11-MCPServerHandsOnLabs/01-Architecture` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `11-MCPServerHandsOnLabs/02-Security` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `11-MCPServerHandsOnLabs/03-Setup` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `11-MCPServerHandsOnLabs/04-Database` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | UVERIFISERT kjøretid; kun statisk oversikt | BLOKKERT | Nødvendig rent oppsett basert kun på README, kjøretid,/verktøykall eller integrasjoner er ikke fullstendig testet |
| `11-MCPServerHandsOnLabs/06-Tools` | IKKE VERIFISERT kjøretid; kun statisk inventar | BLOKKERT | Påkrevd rent oppsett kun fra README, kjøretids-/verktøykall eller integrasjoner ikke fullstendig utprøvd |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | IKKE VERIFISERT kjøretid; kun statisk inventar | BLOKKERT | Påkrevd rent oppsett kun fra README, kjøretids-/verktøykall eller integrasjoner ikke fullstendig utprøvd |
| `11-MCPServerHandsOnLabs/08-Testing` | IKKE VERIFISERT kjøretid; kun statisk inventar | BLOKKERT | Påkrevd rent oppsett kun fra README, kjøretids-/verktøykall eller integrasjoner ikke fullstendig utprøvd |
| `11-MCPServerHandsOnLabs/09-VS-Code` | IKKE VERIFISERT kjøretid; kun statisk inventar | BLOKKERT | Påkrevd rent oppsett kun fra README, kjøretids-/verktøykall eller integrasjoner ikke fullstendig utprøvd |
| `11-MCPServerHandsOnLabs/10-Deployment` | IKKE VERIFISERT kjøretid; kun statisk inventar | BLOKKERT | Påkrevd rent oppsett kun fra README, kjøretids-/verktøykall eller integrasjoner ikke fullstendig utprøvd |
| `11-MCPServerHandsOnLabs/11-Monitoring` | IKKE VERIFISERT kjøretid; kun statisk inventar | BLOKKERT | Påkrevd rent oppsett kun fra README, kjøretids-/verktøykall eller integrasjoner ikke fullstendig utprøvd |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | IKKE VERIFISERT kjøretid; kun statisk inventar | BLOKKERT | Påkrevd rent oppsett kun fra README, kjøretids-/verktøykall eller integrasjoner ikke fullstendig utprøvd |

<!-- /audit:sample-results -->

### Kommandoer og observert resultat

| Kontroll | Kommandoer | Observert bevismateriale |
|---|---|---|
| Kontroller av npm-prosjekter | I hvert av de 17 prosjektene: `npm ci --ignore-scripts --no-audit --no-fund`, deklarert bygging, deklarerte tester der de finnes | 14 kommandopakker bestått, 3 feilet. De fleste prosjektene har ikke tester. Livssyklusskript ble med vilje deaktivert, så dette er ikke bokstavelig kjøring av alle oppsettsprosedyrene i README. |
| Regresjonstest for kalkulator | JavaScript `npm test`; TypeScript `npm test` bygger og kjører deretter den delte testen | Begge bestod. Før rettingen førte oppstartstekst på stdout til at JSON-parsingen feilet. Alle fire aritmetiske verktøyene og divisjon med null kontrolleres. |
| TypeScript-autentisering | `npm run build` og `npm test` | Bygging og 12 tester bestod. Pålogging med ekstern autorisasjonsleverandør ble ikke prøvd. |
| Python-kalkulator | `python -m pytest -q`; eksisterende `test_calculator.py` | To pytest-tester og direkte kontroller av protokoll-/funksjonene bestod. |
| Sidevogn for pålitelighet | `python -m unittest discover` i eksempelbiblioteket | Seks tester bestod, inkludert tilfeller med feil-/omstart/og samtidighet. |
| Røyketest av Stdio-protokollen | Sesjonslokal `smoke-stdio.py` starter hver server og sender JSON-RPC | 14 BESTÅTT, 1 BLOKKERT. Oppdagelse eller eldre initialisering, gjentatt verktøyoppføring, gjennomgåtte trygge verktøykall, eksponerte ressurser/maler og ledetekster ble prøvd. Påkrevde moderne `resultType` felt og cache-felter ble inspisert. |
| Python-syntaks | Analyser alle sporede engelske Python-filer med `ast.parse` | 39 filer ble analysert. Dette fastslår ikke at kjøretiden er korrekt. |
| Gjenoppretting av laboratorielås | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Begge endelige kanoniske låsefiler ble gjenopprettet; 38 pakker hver. Røykontrollene brukte nøyaktig disse laboratoriemiljøene. |

De avanserte TypeScript- og MCP Apps my-app-prosjektene bygger, men de deklarerte
testskriptene er plassholdere som feiler. Basic-host kan ikke fullføre en ren
installasjon fordi det konfigurerte speilet returnerer 404 for en nødvendig artefakt.
Ikke fjern disse feilene i stillhet eller kall eksemplene fullstendig testet.

Node 24.23.0 og Python 3.13.14 ble brukt i isolerte revisjonsverktøy. Vertsmaskinen
hadde en .NET-kjøretid, men ikke .NET SDK, og ingen Java-/Maven- eller Rust-/Cargo-verktøykjede.
Disse byggene, testene, innebygde skannerne og aktive protokollkontrollene er **IKKE VERIFISERT**.
Ingen globale endringer i kjøretidsmiljøet ble gjort på den delte maskinen.

Skybasert kode, avvikling av modeller,/tilgjengelighet for distribusjon, Azure-
konfigurasjon, aktive OAuth-leverandørflyter, database-RLS-isolasjon, VS Code-
samhandling og HTTP-atferd utenfor autentiseringstestene er fortsatt **IKKE VERIFISERT**.
Ingen legitimasjon ble oppgitt. Distribusjonsaliaser må ikke antas å være
kanoniske modell-ID-er. Ikke alle README-kodebiter ble kompilert eller sammenlignet med
implementasjonen, og manglende røyketester ble ikke lagt til i alle laboratorier.

## Sikkerhetsfunn

### Innholdsgjennomgang

Den [kildesikkerhetsveiledningen](./02-Security/mcp-security-best-practices.md)
dekker allerede validering av tokenmålgruppe, ingen gjennomslusing, håndtak bundet til kalleren,
minste privilegium, inndatagrenseverdier, endringer i verktøydefinisjoner og samtykke til proxy.
Eksemplet for [autentisering](./02-Security/samples/cimd-dcr-auth/README.md) skiller mellom
validering hos ressursserveren og ansvar hos/autorisasjonsserveren,
foretrekker CIMD, dokumenterer PKCE- og SSRF-kontroller og har tester for JWT og
omfang. Disse observasjonene utgjør ikke en fullstendig gjennomgang av alle sikkerhetskodebiter.

<!-- audit:security-coverage -->

| Emne | Vurdering | Fil/linjebevis |
|---|---|---|
| OAuth 2.1 / PKCE | Finnes i autentiseringsoppsettet; aktiv leverandørflyt IKKE VERIFISERT | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Metadata for beskyttede ressurser og ressursindikatorer | Finnes i autentiseringsveiledningen; samvirke mellom leverandører IKKE VERIFISERT | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Validering av målgruppe / ingen gjennomslusing | Finnes; JWT-/omfangstester består i autentiseringseksemplet | `02-Security/mcp-security-best-practices.md:42` |
| RFC 9207-validering av utsteder | Regelen for manglende utsteder ved vilkår er rettet; klientens nettleserflyt IKKE VERIFISERT | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD foretrukket / DCR frarådet | Finnes; klassifisering av mekanisme testet | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Forvirret stedfortreder | Finnes; fullstendig proxyimplementering IKKE VERIFISERT | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Dokumentert som autorisasjonsserverens ansvar; implementeringsomfang IKKE VERIFISERT | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Kapring av økt og håndtak | Finnes for håndtak; alle bevarte eldre økter IKKE VERIFISERT | `02-Security/mcp-security-best-practices.md:56` |
| Injeksjon i ledetekster, forgiftning og rug pulls | Grenseverdier/kontroller for endring av metadata finnes; effektivitet IKKE VERIFISERT | `02-Security/mcp-security-best-practices.md:76` |
| Minste privilegium og validering av inndata | Finnes; beviser ikke at alle innebygde eksempler håndhever dem | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / DNS-rebinding | IKKE VERIFISERT på tvers av alle HTTP-eksempler | `03-GettingStarted/11-simple-auth/README.md:235` |
| Håndtering av hemmeligheter og token-/PII-logging | Delvis skannerdekning; historikk og alle loggingsbaner IKKE VERIFISERT | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID og database-RLS | Utvalgt tekst inspisert; leietakerisolasjon og aktiv identitetsflyt IKKE VERIFISERT | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Korrigert opplæringstekst forklarer betinget avvisning ved manglende`iss` utsteder,
integritetsbeskyttet MRTR-tilstand og autorisasjon ved hver operasjon på håndtak.
Databasen, avansert OAuth, Entra ID og andre omfattende innebygde eksempler
trenger fortsatt kjøretidstesting og semantisk gjennomgang linje for linje. Det hevdes ikke at
all autorisasjon, shell, SQL, filbaner, Origin, tokenlogging eller håndtering av PII
er sikker.

### Dekning av kodegjennomgang

Hjelpeverktøyet for sikkerhetsgjennomgang som var tilgjengelig i dette miljøet, godtok bare endrede
filer og avslo gjennomgang av grunnlinjen da den opprinnelige diffen var tom. Derfor
er svaret for tom diff **ikke** en sårbarhetsvurdering av grunnlinjen.
Det hevdes ikke at noen ny sårbarhet i grunnlinjekilden er bekreftet uavhengig her.

| # | Alvorlighetsgrad | Fil | Linjer | Sårbarhet | Sikkerhet |
|---|----------|------|-------|---------------|------------|

En tom tabell angir **ufullstendig gjennomgang av grunnlinjen,**, ikke null risiko i repositoriet.
Kjente varsler om avhengigheter er fullstendig oppført i det begrensede varselregisteret.
Potensielt sensitive kildefunn må håndteres via MSRC, ikke offentlige saker.

### Skannere for avhengigheter og hemmeligheter

| Skanner | Resultat | Begrensninger i dekningen |
|---|---|---|
| `npm audit --package-lock-only --json` | Forsøkt for alle 17 npm-manifester; i stor grad blokkert av HTTP 429 fra den konfigurerte revisjonstjenesten | En senere vellykket revisjon av autentiseringsprosjektet rapporterer fortsatt et uløst, kjent varsel. Direkte tilgang til registeret feilet med TLS. Feil betyr ikke at det ikke finnes sårbarheter; dekning av nye varsler er fortsatt ikke verifisert. |
| `pip-audit` | Ingen kjente sårbarheter i alle fem Python-manifestenes/gjennomgåtte løsningsmål | Kalkulatormiljøet, avanserte krav, kravene for det begrensede casestudiet og begge nøyaktige fastlåste laboratoriemiljøer. pip i verktøymiljøet, som først var utdatert, ble oppgradert i det isolerte miljøet og skannet på nytt. Dette er nye oppløsninger eller kontroller av nøyaktige miljøer som angitt, ikke en skanning av alle historiske låsefiler. |
| NuGet innebygd skanning | **IKKE VERIFISERT** | `dotnet list package --vulnerable --include-transitive` krever SDK-en som mangler. |
| OWASP dependency-check | **IKKE VERIFISERT** | Java-/Maven-verktøy mangler. |
| `cargo audit` | **IKKE VERIFISERT** | Rust-/Cargo-verktøy mangler. Fire Rust-varsler er fortsatt dokumentert. |
| `govulncheck` | Ikke relevant | Ingen Go-manifester funnet. |
| Gitleaks 8.30.1 | Tre redigerte kandidater fra arbeidstreet | Privat triage identifiserte én shell-substitusjon som ikke er en hemmelighet, og to utløpte JWT-er i dokumentasjonen. Signaturenes gyldighet og om tokenene fortsatt godtas, er ikke verifisert; ingen av dem er bekreftet som en aktiv legitimasjon. Genererte oversettelser, avhengigheter og bygg ble utelatt. Git-historikken ble ikke skannet. |

Ingen nye applikasjonsvarsler ble bekreftet utover det aktive registeret
av de fullførte tilleggsskanningene. Ufullstendige innebygde skanninger betyr at dette ikke er
bevis for at GitHub fant alle problemer. Hvis en kandidat er en reell legitimasjon, må den behandles
som kompromittert: eieren må rotere den umiddelbart og avgjøre om historikken skal
skrives om. Ikke kopier tokenverdier inn i saker, PR-er eller denne rapporten.

### Sikkerhetsinnstillinger for repositoriet

Innstillingene ble kun inspisert; ingen ble endret.

| Innstilling | Observasjon | Anbefalt handling |
|---|---|---|
| Dependabot-varsler | Fungerende lesetilgang til 185 aktive varsler; endepunktet for innstillinger returnerte HTTP 404 | En administrator bør bekrefte innstillingene og tillate ny beregning etter sammenslåinger. |
| Sikkerhetsoppdateringer | **IKKE VERIFISERT: HTTP 404** | Administrator må bekrefte; ingen åpne Dependabot-PR-er er ikke bevis på at oppdateringer er deaktivert. |
| Versjonsoppdateringer | Ingen sporede `.github/dependabot.yml` eller `.yaml` funnet | Legg til dekning for alle manifestkataloger og økosystemer etter gjennomgang fra vedlikeholderne. |
| Standardoppsett for CodeQL/språk | **IKKE VERIFISERT: HTTP 403**, administratortilgang kreves; ingen sporet CodeQL-arbeidsflyt funnet | Bekreft faktisk konfigurasjon og dekning for språkene som finnes. |
| Skanning etter hemmeligheter/push-beskyttelse | **IKKE VERIFISERT**: varselendepunktet returnerte 404, sikkerhetsinnstillinger for repositoriet mangler i svaret | Administrator må skille mellom deaktiverte funksjoner og utilstrekkelig tilgang. |
| Privat rapportering av sårbarheter | API-et returnerte uttrykkelig `enabled: false` | Bekreft retningslinjene med vedlikeholderne; MSRC er den dokumenterte rapporteringskanalen. Ikke aktiver en konkurrerende rapporteringskanal uten godkjenning. |

## Dokumentasjonsproblemer

Lenkekontrollen analyserte **158 engelske Markdown-filer**, og fant **599 lokale
lenkeforekomster** og **601 unike eksterne mål** før den nye rapporten.
Den fant 583 eksisterende lokale stier og 16 forekomster av manglende stier. Eksterne
resultater var 530 tilgjengelige, 34 HTTP 404-/kandidater bekreftet med GET,
27 uverifiserte HTTP-svar, 9 nettverksfeil og 1 utelatt eksempel på en/lokal URL.
En autentisert 404 eller en 404 som avhenger av kontekst, betyr ikke nødvendigvis at ressursen er avviklet.

<!-- audit:links -->

| Kilde | Mål | Funn |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Manglende sti (4 forekomster) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Manglende sti (2 forekomster) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Manglende sti (2 forekomster) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Manglende sti (4 forekomster) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Manglende sti (2 forekomster) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Manglende sti (2 forekomster) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 404; erstatning IKKE VERIFISERT |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 404; erstatning IKKE VERIFISERT |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 404; erstatning IKKE VERIFISERT |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 404; erstatning IKKE VERIFISERT |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 404; erstatning IKKE VERIFISERT |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 404; erstatning IKKE VERIFISERT |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 404; erstatning IKKE VERIFISERT |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 404; erstatning IKKE VERIFISERT |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 404; erstatning IKKE VERIFISERT |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 404; erstatning IKKE VERIFISERT |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 404; erstatning IKKE VERIFISERT |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 404; erstatning IKKE VERIFISERT |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 404; erstatning IKKE VERIFISERT |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 404; erstatning IKKE VERIFISERT |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; erstatning IKKE VERIFISERT |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; erstatning IKKE VERIFISERT |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; erstatning IKKE VERIFISERT |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; erstatning IKKE VERIFISERT |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; erstatning IKKE VERIFISERT |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; erstatning IKKE VERIFISERT |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; erstatning IKKE VERIFISERT |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; erstatning IKKE VERIFISERT |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; erstatning IKKE VERIFISERT |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; erstatning IKKE VERIFISERT |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; erstatning IKKE VERIFISERT |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; erstatning IKKE VERIFISERT |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; erstatning IKKE VERIFISERT |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; erstatning IKKE VERIFISERT |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; erstatning IKKE VERIFISERT |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; erstatning IKKE VERIFISERT |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; erstatning IKKE VERIFISERT |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; erstatning IKKE VERIFISERT |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; erstatning IKKE VERIFISERT |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; erstatning IKKE VERIFISERT |

<!-- /audit:links -->

Rå HTML-lenker, ankerlenker til overskrifter, dynamisk genererte URL-er og URL-er inne i
gjerde-eksempler ble ikke kontrollert uttømmende. Det begrensede evidensgrunnlaget beholder
alle URL/kildetilordninger. Ingen erstatnings-URL ble gjettet bare for å stilne en
kontroll.

Rotens README og studieguide lenker nå til denne revisjonen og skiller mellom eldre
eksempler og tilgjengelighet i gjeldende SDK. Endringsloggen dokumenterer disse rettelsene.
De to kalkulator-README-filene dokumenterer den faktiske eldre protokollen, testingen og
kravene til stderr. Andre kodebiter og hele læreplantabellen er ikke
grundig kontrollert mot hver eneste endrede avhengighet.

PR #1279 hever minimumskravene i README-filene for first-server, client og LLM-client for TypeScript
til Node.js 20, i samsvar med den låste Hono-adapteren, i stedet for å love
kompatibilitet med Node.js 18. Alle låste Node-motorversjoner i disse prosjektene
godtar 20.0.0; dette er en metadata-kontroll, ikke kjøring på Node.js 20.

## Prioriterte utbedringer

| Prioritet | Tiltak | Eiermodul/rolle | Arbeidsmengde |
|---|---|---|---|
| Kritisk | Gjennomgå og slå sammen de tre avgrensede PR-ene, og spør deretter etter varsler på nytt; ikke anta at de lukkes automatisk | Vedlikeholdere for modul 02, 03 og 10 | M |
| Kritisk | Løs de gjenværende varselgruppene og valider alle berørte baner; hindringene finnes i det begrensede registeret | Vedlikeholdere for modul 03, 04 og 10 samt Rust-eksempler | L |
| Høy | Vurder mulige hemmeligheter konfidensielt, og utilgjengelige varsler fra hemmelighetsskanning; roter bare dersom en reell legitimasjon blir identifisert | Sikkerhetsansvarlig for repositoriet, eiere av legitimasjon | M |
| Høy | Fullfør grunnleggende gjennomgang av kildekodesikkerheten, skanninger av opprinnelige økosystemer, HTTP-kontroller, skykontroller/av databaser og rene installasjoner basert kun på README-filene | Alle eksempeleiere | L |
| Høy | Migrer eldre SDK-eksempler med regresjonstester på protokollnivå; behold tydelige merker for eldre versjoner til dette er verifisert | Modul 03, 04, 09 og 10 | L |
| Middels | Erstatt tester med mislykkede plassholdere og legg til manglende røykprøver; fullfør dokumentasjon av kjøring for hvert eksempel | Modul 03 og gjenværende laboratorieoppgaver | L |
| Middels | Avstem tre utdaterte varsler mot avhengighetsgrafer for standardgrenen før eventuell begrunnet avvisning | Sikkerhetsadministrator for repositoriet | S |
| Middels | Bekreft sikkerhetsinnstillingene og legg til dekning for versjonsoppdateringer under gjennomgang av vedlikeholder | Administratorer for repositoriet | M |
| Lav | Reparer bekreftede lokale lenker og verifiser erstatninger for eksterne URL-er som gir 404 | Modul 02 til og med 12 og rotens navigasjon | M |
| Lav | Generer oversettelsene på nytt etter at godkjente endringer i den engelske kilden er slått sammen | Ansvarlige for oversettelsesautomatisering | S |

## Avgjørelser som må tas av mennesker

- Utpek ansvarlige eiere for uløste varselgrupper og ufullstendig kjøring av eksempler;
  eierrollene i denne rapporten er ikke tildelinger til navngitte personer.
- Avgjør om eldre leksjoner skal beholdes, eller om det skal bevilges midler til fullstendig validerte SDK-migreringer.
- Gjenopprett tilgang til utilgjengelige, oppdaterte artefakter, eller velg støttede
  erstatninger etter en kompatibilitetsgjennomgang. Ikke omgå sertifikatkontroller.
- Avgjør om varsler skal avvises først etter at du har undersøkt det begrensede evidensgrunnlaget for relevans;
  ingen varsler ble avvist her.
- Hvis en mulig hemmelighet er ekte, roter den og avgjør om historikken må
  skrives om. Ingen legitimasjon ble rotert, og ingen destruktiv operasjon på historikken ble forsøkt.
- Be en administrator kontrollere utilgjengelige skannerinnstillinger og avgjøre om
  deaktivert privat rapportering er tilsiktet i henhold til MSRC-policyen.
- Skaff godkjente miljøer for testing av sky/og databaser, samt legitimasjon, gjennom
  sikre kanaler for de gjenværende live-valideringene.

## Evidensgrunnlag og konklusjon

Revisjonsøkten beholder tidsstemplede eksporter av varsler før/og etter, API-feil,
offisielle utgivelsesmetadata, beholdning og pin-JSON, npm-kommandologger,
`pip-audit` utdata, nøyaktige resultater av kontroller av standard inn/ut-data, lenkeresultater og en
redigert Gitleaks-rapport. Den begrensede tilleggsrapporten viser til disse artefaktene
uten å lagre legitimasjon eller rå, autentiserte sikkerhetsopplysninger i repositoriet.

**Oppdatert i henhold til den nyeste MCP-spesifikasjonen: delvis. Det er ikke fastslått at alle eksemplene fungerer:
ikke fastslått. Sikker: ikke fastslått.** Grunnlaget er oppdatert, og
konkrete feil i undervisningsmaterialet og kalkulatorene er rettet, men åtte observerte
servere bruker fortsatt en eldre protokoll, og betydelig dekning av kjøring og/sikkerhet
er ikke verifisert. Den siste direkte forespørselen viser fortsatt **185 åpne Dependabot-varsler:
21 kritiske, 45 høye, 97 middels og 22 lave**. Tre PR-er flytter nå 149 opprinnelige
varselinstanser utenfor de rapporterte versjonsområdene lokalt; tre andre aktive varsler
var allerede avklart i den reviderte hovedgrenen, og 33 er fortsatt berørt eller ikke utbedret
lokalt. Antallet varsler fra hemmelighetsskanning er ukjent, ikke null.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->