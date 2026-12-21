# Audit van de validatie van het MCP-curriculum

> **Historische baseline, 2 december 2026:** Dit gedeeltelijke rapport bewaart de
> oorspronkelijke auditsnapshots en voorbeeldresultaten; het is geen actueel migratie-
> statusrapport of beveiligingsgoedkeuring. Zie het
> [herstelrapport](./REMEDIATION_REPORT.md) voor latere wijzigingen, de huidige
> verificatie-dekking en resterende blokkades. Dat begeleidende rapport wordt
> afzonderlijk aangeleverd in [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> de relatieve link werkt pas nadat die PR is geïntegreerd.
>
> **Correctie, 3 december 2026:** Bij inspectie door de coördinerende audit van
> de daadwerkelijke status van elk record bleek dat beide exports met 185 records
> **184 open meldingen bevatten** (21 kritiek, 45 hoog, 96 gemiddeld, 22 laag) en één gemiddelde
> melding die al op 23 oktober was verholpen, vóór deze audit. Een onafhankelijke
> gepagineerde query bevestigde deze statussen. De pushbanner met 184 meldingen was
> correct; 185 geretourneerde records betekenden niet dat er 185 meldingen openstonden. Er wordt geen live sluiting
> toegekend aan de voorgestelde patches. De oorspronkelijke aantallen hieronder blijven behouden
> als historische rapportage, niet als gecorrigeerde totalen van de huidige status; zie het
> [herstelrapport](./REMEDIATION_REPORT.md) voor de definitieve afstemming.
> Afgewezen Dependabot-
> meldingen, open meldingen voor codescanning en repositoryadviezen leverden elk
> nul op; deze aantallen tonen niet aan dat scanners dekking bieden. Secret scanning
> leverde HTTP 404 op, en beveiligingsinstellingen HTTP 403/404, dus deze zaken
> blijven **NIET GEVERIFIEERD**. Patches in open PR's zijn geen live gesloten meldingen.

## Samenvatting

**Status: gedeeltelijk; geen beveiligingsgoedkeuring.** Deze audit begon met
`main` op `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` op 2 december 2026,
2026. Gegenereerde vertalingen en vertaalde afbeeldingen zijn uitgesloten.
Beschrijvingen van oplossingen verwijzen naar de voorbereide pull requests, niet naar wijzigingen die al zijn
samengevoegd in `main`.

De huidige specificatie is nog steeds **2026-07-28**. Verschillende geteste voorbeelden
gebruiken die revisie; acht geteste JavaScript-/TypeScript-servers onderhandelen nog over
2025-11-25. Dit zijn voorbeelden van verouderde compatibiliteit, geen implementaties van het huidige protocol.
implementaties.

Beide gepagineerde GitHub-snapshots bevatten **185 open Dependabot-meldingen**.
Er zijn geen meldingen afgewezen, geen pull requests samengevoegd en geen geheimen
geroteerd. Secret scanning was niet toegankelijk; een lege reactie voor meldingen van codescanning
bewijst niet dat CodeQL de repository dekt.

| Ernst | Live vóór | Live na | Lokaal nieuw buiten het oorspronkelijke bereik | Al opgelost in de geaudite main | Lokaal nog getroffen of niet bijgewerkt |
|---|---:|---:|---:|---:|---:|
| Kritiek | 21 | 21 | 4 | 2 | 15 |
| Hoog | 45 | 45 | 36 | 0 | 9 |
| Gemiddeld | 97 | 97 | 89 | 1 | 7 |
| Laag | 22 | 22 | 20 | 0 | 2 |
| Totaal | 185 | 185 | 149 | 3 | 33 |

Dit zijn **aantallen meldingsinstanties**, geen unieke kwetsbaarheden. Lokale
vergelijkingen van bereiken zijn geen oplossingen in GitHub, geen nieuwe uitgebreide scan van adviezen
en geen bewijs van misbruikbaarheid. De GitHub-aantallen blijven ongewijzigd totdat
onderhouders toepasselijke wijzigingen samenvoegen en GitHub de meldingen opnieuw berekent.

Het beperkte begeleidende rapport bevat het meldingenregister met 185 rijen, oorspronkelijke
en definitieve versievergelijkingen, advies-ID's, oplossingsgroepen, afzonderlijke
blokkades en de volledige inventaris. Ruwe geauthenticeerde exports van meldingen en
geredigeerde kandidaten uit secret scanning zijn bewust niet **toegevoegd aan deze
openbare repository**, in overeenstemming met [SECURITY.md](./SECURITY.md).
Het begeleidende rapport en het bewijs van opdrachten zijn bewaard bij de auditsessie.

## Baseline

Officiële bronnen zijn gecontroleerd op **2026-12-02 UTC**. Een pakketversie is geen
protocolversie, en een releaseaankondiging bewijst niet dat een voorbeeld kan worden gebouwd.

| Component | Nieuwste waargenomen stabiele versie | Bron en toelichting |
|---|---|---|
| MCP-specificatie | 2026-07-28 | [Specificatie](https://modelcontextprotocol.io/specification), [release](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [wijzigingslog](https://modelcontextprotocol.io/specification/2026-07-28/changelog). De volledige gepagineerde releasegeschiedenis bevatte geen nieuwere release of RC; 2026-07-28-RC dateert van vóór de definitieve release. |
| Python `mcp` | 2.3.0 | [Officiële release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 of hoger. |
| TypeScript-split-SDK | 2.4.0 | [Officiële release](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core en server-legacy zijn afzonderlijke pakketten. De Node-adapterrelease is 2.1.2. |
| TypeScript-monolithisch `@modelcontextprotocol/sdk` | 1.32.2 | [Officiële release](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Installeer geen niet-bestaande monolithische SDK 2.4.0. |
| C# `ModelContextProtocol` | 2.4.0 | [Officiële release](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Uitvoering tijdens runtime is hier niet geverifieerd. |
| Java-SDK | 2.2.0 | [Officiële release](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Officiële release](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI en de onderliggende Java-SDK hebben verschillende versienummers. |
| Rust `rmcp` | 3.12.1 | [Officiële release](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Niet aanwezig | Geen bijgehouden Go-afhankelijkheidsmanifesten aangetroffen in de geaudite Engelstalige modules. |
| MCP Inspector | release 2.17.0 | [Officiële release](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). De geconfigureerde npm-mirror rapporteerde 2.16.0; gelijkwaardigheid van publicaties en uitvoering van Inspector 2.17.0 zijn **NIET GEVERIFIEERD**. |
| Autorisatie | 2026-07-28 | [Officiële autorisatievereisten](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Beveiligingsaanbevelingen | 2026-07-28 | [Officiële beveiligingsrichtlijnen](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Meldingenregister

Het beperkte register bevat één rij voor elke live melding, met bron,
nummer, GHSA-/CVE, ernst en opgegeven CVSS-score, pakket, ecosysteem, manifest,
module, getroffen bereik, gepatchte versie, afhankelijkheidsrelatie en scope,
Dependabot-PR, leeftijd in dagen volgens UTC, baselineversies, definitieve versies en afhandeling.
Ontbrekende velden zijn gemarkeerd als **NIET GEVERIFIEERD**, en niet afgeleid.

De export bevat alle pagina's met open en afgewezen Dependabot-meldingen, open
meldingen voor codescanning en repositoryadviezen. Beide snapshots leverden het volgende op:

| Bron | Waargenomen resultaat |
|---|---|
| Open Dependabot-meldingen | 185: 179 npm, 2 pip, 4 Rust |
| Afgewezen Dependabot-meldingen | 0 |
| Open meldingen voor codescanning | 0; inschakeling van scanners en taaldekking niet geverifieerd |
| Open meldingen voor secret scanning | **NIET GEVERIFIEERD: HTTP 404**, uitgeschakeld of niet toegankelijk |
| Repositorybeveiligingsadviezen | 0 |
| Open Dependabot-PR's | 0; geen Dependabot-PR's om te beoordelen of samen te voegen |

Drie live meldingen zijn verouderd ten opzichte van de geaudite `main` lockfiles. De
beperkte bijlage documenteert het exacte bewijs en beveelt herberekening aan voordat
afwijzing wordt overwogen. Ze worden niet toegerekend aan deze `inaccurate` oplossingen.
De overige onopgeloste groepen hebben een benoemde eigenaarsrol, een expliciete blokkade en
een tijdelijke risicobeperking; de repository heeft geen individuele eigenaar toegewezen.

### Voorbereide pull requests

| Scope | Pull request | Oorspronkelijke meldingsinstanties die nieuw zijn verholpen | Beperkingen |
|---|---|---:|---|
| Module 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Alle 12 authenticatietests slagen; dit is geen bewering dat npm audit schoon is. |
| Module 03 npm en rekenmachines | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Twee tijdelijke testopdrachten mislukken; een schone installatie van basic-host wordt geblokkeerd; migratie van de verouderde SDK is onvolledig. |
| Vergrendelingsbestanden van module 10 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Ook zijn twee verweesde lock-vermeldingen verwijderd die al gepatcht waren; externe Git-/desktopacties zijn niet uitgevoerd. |

Er is gebruikgemaakt van native pakketbeheerderresolutie. Bestaande SHA512-integriteitswaarden
zijn behouden voor ongewijzigde npm-artefacten. Python-lockbestanden behouden hun oorspronkelijke
openbare artefact-URL's en hashes; de afhankelijkheidsgrafieken komen overeen met native `uv`
regeneratie. Er zijn niet bewust registry-URL's van specifieke mirrors toegevoegd.
Module 04 heeft geen netto wijziging in afhankelijkheden: de poging tot bijwerken heeft
de resterende meldingen niet verholpen.

## Inventaris

De statische inventaris bevat **77 kandidaat-hoofdmappen van voorbeeld-/labs** en **46
afhankelijkheidsmanifesten** in modules 00 tot en met 12. Sommige hoofdmappen zijn overkoepelende
lessen of labs met ingebedde code; dit betekent niet dat er 77 onafhankelijk uitvoerbare
applicaties zijn of dat elk codefragment tussen backticks volledig is geïnventariseerd.

<!-- audit:inventory-summary -->

| Gedetecteerd type | Kandidaathoofdmappen |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/ingebedde codefragmenten | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

De beperkte inventaris bevat de gevraagde velden per hoofdmap: module, pad,
taal, gedeclareerde runtime, MCP-SDK-declaratie en opgeloste versie indien
beschikbaar, vermelde en waargenomen protocolversies, transportsignalen, beoordeling van
authenticatie, detectie van tests, beoordeling van uitvoerstappen in de README/en aantallen meldingen per ernst. Trefwoordovereenkomsten bewijzen nadrukkelijk niet
dat autorisatie of transportgedrag correct is.
of transportgedrag correct is.

### Vastgezette versies en compatibiliteitskeuzes

- De huidige modulaire TypeScript-pakketten in het authenticatievoorbeeld lossen op naar SDK 2.4.0;
  de bereiken in het manifest zijn compatibel met die stabiele versie.
- Geteste voorbeelden met de monolithische SDK 1.x blijven verouderd. Behoud hun labels totdat
  imports, API's, manifesten, clients en protocolcontroles gezamenlijk zijn gemigreerd; alleen een
  geslaagde TypeScript-build is onvoldoende.
- De Python- `<2` limiet in de casestudy beschermt de compatibiliteit van Chainlit met/Semantic Kernel
  Een nieuwe beperkte resolutie is geslaagd `pip-audit`. Het verwijderen van
  de limiet zonder de integratie te testen is **NIET GEVERIFIEERD**.
- Rust- `rmcp` declaraties van 2.1.0 lopen achter op stabiele versie 3.12.1. Java-voorbeelden met Spring
  AI 2.0.2 lopen achter op 2.1.0. Compatibiliteit en herstel onder die beperkingen
  vereisen de ontbrekende toolchains; er is geen niet-geteste grote upgrade toegepast.
- C-# declaraties op 2.4.0 komen overeen met de waargenomen SDK-baseline, maar pakketherstel,
  builds, tests en protocoluitvoering blijven **NIET GEVERIFIEERD**.
- De afhankelijkheden van Inspector bevatten oudere SDK-componenten en prereleases. De
  afwijking tussen mirrors verhindert de bewering dat de nieuwste Inspector is geïnstalleerd.

De beperkte bijlage bevat de index van vastgezette versies per bronregel en de gemaakte keuzes.
Vermeldingen in proza worden niet automatisch beschouwd als afgedwongen afhankelijkheidslimieten.

## Conformiteit met de specificatie

De onderstaande statussen gelden voor het **aangehaalde bewijs**, en niet voor elke vindplaats in de
repository. Correcte documentatie is iets anders dan conformiteit tijdens runtime.

<!-- audit:conformance -->

| Vereiste | Beoordeling | Bestand/bewijs op regelniveau | Toelichting |
|---|---|---|---|
| Stateless core en requestmetadata | Correct in de gids; verouderde code blijft bestaan | `01-CoreConcepts/mcp-2026-07-28.md:73` | Zeven moderne Python-discoverycontroles zijn geslaagd; acht geteste JS-/TS-doelen gebruiken nog steeds de verouderde handshake. |
| Discovery- en versie-fouten | Correct in de gids en de geteste moderne subset | `01-CoreConcepts/mcp-2026-07-28.md:73` | Zeven doelen wezen een niet-ondersteunde versie af met -32022. |
| Routeringsheaders en verwijderde GET-/hervatbaarheid | Correct in de gids; andere HTTP-voorbeelden NIET GEVERIFIEERD | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | HTTP-authenticatietests slagen; er is geen repositorybrede bewering over HTTP-conformiteit. |
| MRTR-invoeraanvragen en -antwoorden | Onjuist voorbeeld gecorrigeerd | `01-CoreConcepts/mcp-2026-07-28.md:106` | Het voorbeeld gebruikt nu de methode/params en een objectschema; InputRequiredResult is gevalideerd aan de hand van MCP 2.3.0-typen. |
| Vereiste resultType | Ontbrekende uitleg toegevoegd; geteste subset correct | `01-CoreConcepts/mcp-2026-07-28.md:135` | Alle waargenomen geslaagde moderne rooktestantwoorden bevatten complete. |
| Verwijderde ping- en logging-/setLevel | Ontbrekende uitleg toegevoegd | `01-CoreConcepts/mcp-2026-07-28.md:151` | Logniveau per aanvraag gedocumenteerd; het ontbreken van deze methoden is niet uitputtend getest. |
| Tasks en uitbreidingen | Correct in de gids; labels in de studiegids gecorrigeerd | `01-CoreConcepts/mcp-2026-07-28.md:170` | Experimentele integraties van Tasks zijn niet volledig uitgevoerd. |
| Cachevelden en deterministische lijsten | Onvolledige uitleg gecorrigeerd; waargenomen in geteste subset | `01-CoreConcepts/mcp-2026-07-28.md:144` | Moderne cachebare rooktestantwoorden zijn geïnspecteerd; herhaalde tool-lijsten behielden hun volgorde binnen elk proces. |
| Fout -32602 voor ontbrekende resource | Correct in de gids; dekking van runtimefouten NIET GEVERIFIEERD | `01-CoreConcepts/mcp-2026-07-28.md:225` | Er wordt niet beweerd dat de tak voor ontbrekende resources van elke server is getest. |
| 3.14 Sampling | Correcte verouderingsmelding en vervanging | `03-GettingStarted/14-sampling/README.md:4` | Vervangende aanroepen via de provider zijn NIET GEVERIFIEERD zonder inloggegevens. |
| 5.4 Roots | Correcte verouderingsmelding en vervanging | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Roots zijn uitdrukkelijk geen mechanisme voor toegangscontrole. |
| 5.6 Sampling | Correcte verouderingsmelding en vervanging | `05-AdvancedTopics/mcp-sampling/README.md:4` | Afstemming/provider-voorbeelden zijn niet volledig uitgevoerd. |
| Expliciete handles voor aanroepen onderling | Correct in de handleiding; verduidelijking over autorisatie toegevoegd | `01-CoreConcepts/mcp-2026-07-28.md:93` | Binding aan de aanroeper, autorisatie per bewerking, vervaldatum en intrekking zijn gedocumenteerd. |
| Host/client/server/modelterminologie | Correct in de bemonsterde kerndefinities; algemene beoordeling NIET GEVERIFIEERD | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Een host maakt clientcomponenten aan; modelintentie vormt op zichzelf geen MCP-transportimplementatie. |

<!-- /audit:conformance -->

Zeven Python-doelen accepteerden de discovery van 2026-07-28 en verwierpen een niet-ondersteunde
versie met `-32022`; acht JavaScript-/TypeScript-doelen onderhandelden in plaats daarvan over de oudere
gelijkwaardige variant. Herhaalde `tools/list` verzoeken hadden een stabiele volgorde binnen
elk getest proces. Dit bewijst geen volgorde tussen instanties of dat alle
scenario's van de conformiteitssuite zijn getest.

## Voorbeeldresultaten

**GESLAAGD** hieronder betekent dat de genoemde controle is geslaagd, niet dat elk gevraagd
end-to-endscenario is geslaagd. **GECORRIGEERD** duidt op een gereproduceerd en gecorrigeerd
defect. **MISLUKT** betekent dat een uitgevoerde controle is mislukt. **GEBLOKKEERD** betekent dat de vereiste
dekking onvolledig is. Hieronder volgt de volledige matrix per root.

<!-- audit:sample-results -->

| Root | Uitgevoerde controles | Status | Toelichting |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm-bundel GESLAAGD | GEBLOKKEERD | Build- en/installatiecontroles geslaagd; volledige voorbeeld-/integratiedekking blijft onvolledig |
| `03-GettingStarted/01-first-server/solution/dotnet` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/01-first-server/solution/java` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/01-first-server/solution/python` | stdio GESLAAGD (2026-07-28) | GEBLOKKEERD | stdio-smoketest geslaagd; geen volledige README-/cloud-/HTTP-validatie |
| `03-GettingStarted/01-first-server/solution/rust` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/01-first-server/solution/typescript` | npm-bundel GESLAAGD; stdio GESLAAGD (2025-11-25) | GEBLOKKEERD | stdio-smoketest geslaagd; geen volledige README-/cloud-/HTTP-validatie |
| `03-GettingStarted/02-client` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/02-client/solution/dotnet` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/02-client/solution/java` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/02-client/solution/python` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/02-client/solution/rust` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/02-client/solution/server` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/02-client/solution/typescript` | npm-bundel GESLAAGD; stdio GESLAAGD (2025-11-25) | GEBLOKKEERD | stdio-smoketest geslaagd; geen volledige README-/cloud-/HTTP-validatie |
| `03-GettingStarted/03-llm-client/solution/dotnet` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/03-llm-client/solution/java` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/03-llm-client/solution/python` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/03-llm-client/solution/rust` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm-bundel GESLAAGD; stdio GESLAAGD (2025-11-25) | GEBLOKKEERD | stdio-smoketest geslaagd; geen volledige README-/cloud-/HTTP-validatie |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio GESLAAGD (2026-07-28) | GEBLOKKEERD | stdio-smoketest geslaagd; geen volledige README-/cloud-/HTTP-validatie |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm-bundel GESLAAGD; stdio GESLAAGD (2025-11-25) | GEBLOKKEERD | stdio-smoketest geslaagd; geen volledige README-/cloud-/HTTP-validatie |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/06-http-streaming/solution/python` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/10-advanced/code/python` | stdio GESLAAGD (2026-07-28) | GEBLOKKEERD | stdio-smoketest geslaagd; geen volledige README-/cloud-/HTTP-validatie |
| `03-GettingStarted/10-advanced/code/typescript` | npm-bundel MISLUKT | MISLUKT | Build geslaagd; de gedeclareerde test is een mislukte placeholder |
| `03-GettingStarted/11-simple-auth/code/basic/python` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm-bundel GESLAAGD | GEBLOKKEERD | Build- en/installatiecontroles geslaagd; volledige voorbeeld-/integratiedekking blijft onvolledig |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm-bundel GESLAAGD | GEBLOKKEERD | Build- en/installatiecontroles geslaagd; volledige voorbeeld-/integratiedekking blijft onvolledig |
| `03-GettingStarted/11-simple-auth/solution/python` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm-bundel GESLAAGD | GEBLOKKEERD | Build- en/installatiecontroles geslaagd; volledige voorbeeld-/integratiedekking blijft onvolledig |
| `03-GettingStarted/14-sampling/code/python` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/14-sampling/solution/python` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm-bundel MISLUKT | MISLUKT | Build geslaagd; de gedeclareerde test is een mislukte placeholder |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm-bundel MISLUKT | GEBLOKKEERD | Schone installatie geblokkeerd doordat het vereiste artefact niet beschikbaar was op de mirror |
| `03-GettingStarted/samples/csharp/src` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/samples/java/calculator` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/samples/javascript` | npm-bundel GESLAAGD; stdio GESLAAGD (2025-11-25) | GECORRIGEERD | Gereproduceerde fout in het stdout-protocol gecorrigeerd; regressietests voor rekenkundige bewerkingen en delen door nul slagen |
| `03-GettingStarted/samples/python` | stdio GESLAAGD (2026-07-28); 2 pytest-tests en directe controles van de protocol-/functie GESLAAGD | GESLAAGD | Calculator-stdio-controles geslaagd; geen algemene conformiteitscertificering |
| `03-GettingStarted/samples/rust` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `03-GettingStarted/samples/typescript` | npm-bundel GESLAAGD; stdio GESLAAGD (2025-11-25) | GECORRIGEERD | Gereproduceerde fout in het stdout-protocol gecorrigeerd; regressietests voor rekenkundige bewerkingen en delen door nul slagen |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `04-PracticalImplementation/samples/java/containerapp` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `04-PracticalImplementation/samples/javascript` | npm-bundel GESLAAGD; stdio GESLAAGD (2025-11-25) | GEBLOKKEERD | stdio-smoketest geslaagd; geen volledige README-/cloud-/HTTP-validatie |
| `04-PracticalImplementation/samples/python` | stdio GESLAAGD (2026-07-28) | GEBLOKKEERD | stdio-smoketest geslaagd; geen volledige README-/cloud-/HTTP-validatie |
| `04-PracticalImplementation/samples/typescript` | npm-bundel GESLAAGD; stdio GESLAAGD (2025-11-25) | GEBLOKKEERD | stdio-smoketest geslaagd; geen volledige README-/cloud-/HTTP-validatie |
| `05-AdvancedTopics` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `05-AdvancedTopics/mcp-oauth2-demo` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `05-AdvancedTopics/web-search-mcp` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `08-BestPractices/reliability-sidecars/python` | 6 unittest-tests GESLAAGD | GESLAAGD | De gedocumenteerde betrouwbaarheidstest voor lokaal gebruik is uitgevoerd; er wordt geen integratie met gehoste services geclaimd |
| `09-CaseStudy/docs-mcp/solution/python` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio GESLAAGD (2026-07-28) | GEBLOKKEERD | stdio-smoketest geslaagd; geen volledige README-/cloud-/HTTP-validatie |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm-bundel GESLAAGD | GEBLOKKEERD | Build- en/installatiecontroles geslaagd; volledige voorbeeld-/integratiedekking blijft onvolledig |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio GEBLOKKEERD (2026-07-28) | GEBLOKKEERD | Discovery en/mockweercontrole geslaagd; externe Git- en VS Code-tools zijn bewust niet aangeroepen |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm-bundel GESLAAGD | GEBLOKKEERD | Build- en/installatiecontroles geslaagd; volledige voorbeeld-/integratiedekking blijft onvolledig |
| `11-MCPServerHandsOnLabs/00-Introduction` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `11-MCPServerHandsOnLabs/01-Architecture` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `11-MCPServerHandsOnLabs/02-Security` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `11-MCPServerHandsOnLabs/03-Setup` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `11-MCPServerHandsOnLabs/04-Database` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | Runtime NIET GEVERIFIEERD; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend op basis van README, runtime-/toolaanroepen of integraties niet volledig getest |
| `11-MCPServerHandsOnLabs/06-Tools` | NIET GEVERIFIEERD tijdens runtime; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend volgens de README, runtime-/toolaanroepen of integraties niet volledig getest |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | NIET GEVERIFIEERD tijdens runtime; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend volgens de README, runtime-/toolaanroepen of integraties niet volledig getest |
| `11-MCPServerHandsOnLabs/08-Testing` | NIET GEVERIFIEERD tijdens runtime; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend volgens de README, runtime-/toolaanroepen of integraties niet volledig getest |
| `11-MCPServerHandsOnLabs/09-VS-Code` | NIET GEVERIFIEERD tijdens runtime; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend volgens de README, runtime-/toolaanroepen of integraties niet volledig getest |
| `11-MCPServerHandsOnLabs/10-Deployment` | NIET GEVERIFIEERD tijdens runtime; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend volgens de README, runtime-/toolaanroepen of integraties niet volledig getest |
| `11-MCPServerHandsOnLabs/11-Monitoring` | NIET GEVERIFIEERD tijdens runtime; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend volgens de README, runtime-/toolaanroepen of integraties niet volledig getest |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | NIET GEVERIFIEERD tijdens runtime; alleen statische inventarisatie | GEBLOKKEERD | Vereiste schone installatie uitsluitend volgens de README, runtime-/toolaanroepen of integraties niet volledig getest |

<!-- /audit:sample-results -->

### Opdrachten en waargenomen uitvoer

| Controle | Opdrachten | Waargenomen bewijs |
|---|---|---|
| Controles van npm-projecten | In elk van de 17 projecten: `npm ci --ignore-scripts --no-audit --no-fund`, gedeclareerde build, gedeclareerde tests indien aanwezig | 14 opdrachtbundels geslaagd, 3 mislukt. De meeste projecten hebben geen tests. Levenscycluscripts zijn bewust uitgeschakeld, dus dit is geen letterlijke uitvoering van elke installatieprocedure uit de README. |
| Calculatorregressie | JavaScript `npm test`; TypeScript `npm test` builds en voert daarna de gedeelde test uit | Beide geslaagd. Vóór de fix zorgde opstarttekst op stdout ervoor dat het parsen van JSON mislukte. Alle vier rekenkundige tools en delen door nul worden gecontroleerd. |
| TypeScript-authenticatie | `npm run build` en `npm test` | Build en 12 tests geslaagd. Aanmelden via een externe autorisatieprovider is niet getest. |
| Python-calculator | `python -m pytest -q`; bestaande `test_calculator.py` | Twee pytest-tests en directe controles van de protocol/functie geslaagd. |
| Betrouwbaarheids-sidecar | `python -m unittest discover` in de voorbeeldmap | Zes tests geslaagd, waaronder gevallen met mislukte/herstarts/en gelijktijdigheid. |
| Stdio-protocolrooktest | Sessielokale `smoke-stdio.py` start elke server en verstuurt JSON-RPC | 14 GESLAAGD, 1 GEBLOKKEERD. Detectie of verouderde initialisatie, herhaalde toolvermeldingen, beoordeelde veilige toolaanroepen, beschikbare resources/sjablonen en prompts zijn getest. De vereiste moderne `resultType` en cachevelden zijn geïnspecteerd. |
| Python-syntaxis | Alle bijgehouden Engelstalige Python-bestanden parsen met `ast.parse` | 39 bestanden geparset. Dit toont geen correctheid tijdens runtime aan. |
| Herstel van lab-vergrendelingsbestanden | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Beide definitieve canonieke vergrendelingsbestanden hersteld; elk met 38 pakketten. Rooktests gebruikten exact deze labomgevingen. |

De geavanceerde TypeScript- en MCP Apps-my-app-projecten bouwen, maar hun gedeclareerde
testscripts zijn mislukte placeholders. Basic-host kan de schone
installatie niet voltooien omdat de geconfigureerde mirror voor een vereist artefact 404 retourneert.
Verwijder deze mislukkingen niet stilzwijgend en noem de voorbeelden niet volledig getest.

Node 24.23.0 en Python 3.13.14 zijn gebruikt in geïsoleerde audittools. De host
had een .NET-runtime, maar geen .NET SDK, en geen Java-/Maven- of Rust-/Cargo-toolchain.
Die builds, tests, systeemeigen scanners en live protocolcontroles zijn **NIET GEVERIFIEERD**.
Er zijn geen globale runtimewijzigingen aangebracht op de gedeelde machine.

Cloudafhankelijke code, uitfasering van modellen,/beschikbaarheid van implementaties, Azure-
configuratie, live OAuth-providerstromen, database-RLS-isolatie, VS Code-
interacties en HTTP-gedrag buiten de authenticatietests blijven **NIET GEVERIFIEERD**.
Er zijn geen inloggegevens verstrekt. Er mag niet worden aangenomen dat implementatiealiassen
canonieke model-ID's zijn. Niet elk README-codefragment is gecompileerd of vergeleken met
de implementatie ervan, en ontbrekende rooktests zijn niet aan alle labs toegevoegd.

## Beveiligingsbevindingen

### Inhoudsbeoordeling

De [beveiligingsgids van de broncode](./02-Security/mcp-security-best-practices.md)
behandelt al token-audiencevalidatie, geen passthrough, aan de aanroeper gebonden handles,
minimale bevoegdheden, invoergrenzen, wijzigingen in tooldefinities en toestemming voor proxy's.
Het [authenticatievoorbeeld](./02-Security/samples/cimd-dcr-auth/README.md) maakt onderscheid tussen
validatie door de resource-server en verantwoordelijkheden van de/autorisatieserver,
geeft de voorkeur aan CIMD, documenteert PKCE- en SSRF-beveiligingen en bevat geteste JWT- en
scopetests. Deze waarnemingen vormen geen volledige beoordeling van elk beveiligingscodefragment.

<!-- audit:security-coverage -->

| Onderwerp | Beoordeling | Bestand/bewijs van regelnummers |
|---|---|---|
| OAuth 2.1 / PKCE | Aanwezig in de authenticatieconfiguratie; live providerstroom NIET GEVERIFIEERD | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Metadata van beveiligde resources en resource-indicatoren | Aanwezig in de authenticatierichtlijnen; interoperabiliteit tussen providers NIET GEVERIFIEERD | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Audiencevalidatie / geen passthrough | Aanwezig; JWT-/scopetests slagen in het authenticatievoorbeeld | `02-Security/mcp-security-best-practices.md:42` |
| RFC 9207-validatie van de issuer | Regel voor ontbrekende issuer onder voorwaarden gecorrigeerd; browserstroom van de client NIET GEVERIFIEERD | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD aanbevolen / DCR verouderd | Aanwezig; classificatie van mechanismen getest | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Verwarde tussenpersoon | Aanwezig; volledige proxy-implementatie NIET GEVERIFIEERD | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Gedocumenteerd als verantwoordelijkheid van de autorisatieserver; reikwijdte van de implementatie NIET GEVERIFIEERD | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Kaping van sessies en handles | Aanwezig voor handles; alle behouden verouderde sessies NIET GEVERIFIEERD | `02-Security/mcp-security-best-practices.md:56` |
| Promptinjectie, vergiftiging en rug pulls | Grenzen/controles op wijzigingen van metadata aanwezig; doeltreffendheid NIET GEVERIFIEERD | `02-Security/mcp-security-best-practices.md:76` |
| Minimale bevoegdheden en invoervalidatie | Aanwezig; bewijst niet dat elk ingebed voorbeeld deze afdwingt | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / DNS-rebinding | NIET GEVERIFIEERD voor alle HTTP-voorbeelden | `03-GettingStarted/11-simple-auth/README.md:235` |
| Omgang met geheimen en token-/PII-logging | Gedeeltelijke scannerdekking; geschiedenis en alle logboekroutes NIET GEVERIFIEERD | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID en database-RLS | Geselecteerde tekst geïnspecteerd; tenantisolatie en live identiteitsstroom NIET GEVERIFIEERD | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

De gecorrigeerde instructietekst legt de afwijzing uit van ontbrekende`iss` issuer onder voorwaarden,
door integriteitsbeveiliging beschermde MRTR-status en autorisatie bij elke handle-bewerking.
De database-, geavanceerde OAuth-, Entra ID- en andere grote ingebedde voorbeelden
vereisen nog runtimecontroles en een semantische beoordeling regel voor regel. Er wordt niet beweerd dat
alle autorisatie-, shell-, SQL-, bestandspad-, Origin-, tokenlogging- of PII-verwerking
veilig is.

### Dekking van codebeoordeling

De helper voor beveiligingsbeoordeling die in deze omgeving beschikbaar was, accepteerde alleen gewijzigde
bestanden en weigerde een nulmeting te beoordelen toen de initiële diff leeg was. Daarom is
de reactie op de lege diff **geen** beoordeling van kwetsbaarheden in de nulmeting.
Hier wordt geen onafhankelijk bevestigde nieuwe kwetsbaarheid in de broncode van de nulmeting gemeld.

| # | Ernst | Bestand | Regels | Kwetsbaarheid | Betrouwbaarheid |
|---|----------|------|-------|---------------|------------|

Een lege tabel duidt op een **onvolledige beoordeling van de nulmeting,**, niet op nul risico in de repository.
Bekende meldingen over afhankelijkheden zijn volledig opgenomen in het beperkte waarschuwingsregister.
Mogelijk gevoelige bevindingen in de broncode moeten via MSRC worden gemeld, niet via openbare issues.

### Scanners voor afhankelijkheden en geheimen

| Scanner | Resultaat | Dekkingsbeperkingen |
|---|---|---|
| `npm audit --package-lock-only --json` | Geprobeerd voor alle 17 npm-manifesten; grotendeels geblokkeerd door HTTP 429 bij de geconfigureerde auditservice | Een latere geslaagde audit van het auth-project meldt nog steeds een onopgeloste bekende waarschuwing. Directe toegang tot het register mislukte door TLS. Een mislukking betekent niet dat er geen kwetsbaarheden zijn; dekking van nieuwe adviezen blijft ongeverifieerd. |
| `pip-audit` | Geen bekende kwetsbaarheden in alle vijf Python-manifesten/beoordeelde oplossingsdoelen | Calculatoromgeving, geavanceerde vereisten, vereisten voor de beperkte casestudy en beide exact vastgezette labomgevingen. De aanvankelijk verouderde pip van de tooling is binnen de geïsoleerde omgeving bijgewerkt en opnieuw gecontroleerd. Dit zijn nieuwe oplossingen of controles van exacte omgevingen zoals aangegeven, geen scan van alle historische vergrendelingsbestanden. |
| Systeemeigen NuGet-scan | **NIET GEVERIFIEERD** | `dotnet list package --vulnerable --include-transitive` vereist de ontbrekende SDK. |
| OWASP dependency-check | **NIET GEVERIFIEERD** | Java-/Maven-tooling ontbreekt. |
| `cargo audit` | **NIET GEVERIFIEERD** | Rust-/Cargo-tooling ontbreekt. Vier Rust-waarschuwingen blijven gedocumenteerd. |
| `govulncheck` | Niet van toepassing | Geen Go-manifesten gevonden. |
| Gitleaks 8.30.1 | Drie geredigeerde kandidaten uit de werkboom | Uit vertrouwelijke triage bleek dat het ging om één shellsubstitutie die geen geheim bevatte en twee verlopen documentatie-JWT's. De geldigheid van de handtekeningen en de huidige acceptatie van die tokens blijven ongeverifieerd; geen ervan is bevestigd als een actieve inloggegeven. Gegenereerde vertalingen, afhankelijkheden en builds zijn uitgesloten. De Git-geschiedenis is niet gescand. |

Buiten het actuele register is geen nieuwe applicatiewaarschuwing bevestigd
door de voltooide aanvullende scans. Onvolledige systeemeigen scans betekenen dat dit geen
bewijs is dat GitHub elk probleem heeft gevonden. Als een kandidaat een echt inloggegeven is, behandel
het dan als gecompromitteerd: de eigenaar moet het onmiddellijk vervangen en beslissen over het herschrijven
van de geschiedenis. Kopieer geen tokenwaarden naar issues, PR's of dit rapport.

### Beveiligingsinstellingen van de repository

Instellingen zijn alleen geïnspecteerd; er is niets gewijzigd.

| Instelling | Waarneming | Aanbevolen actie |
|---|---|---|
| Dependabot-waarschuwingen | Werkende leestoegang tot 185 actuele waarschuwingen; instellingenendpoint HTTP 404 | Een beheerder moet de instellingen controleren en na merges herberekening toestaan. |
| Beveiligingsupdates | **NIET GEVERIFIEERD: HTTP 404** | Controle door een beheerder vereist; het ontbreken van open Dependabot-PR's bewijst niet dat updates zijn uitgeschakeld. |
| Versie-updates | Geen bijgehouden `.github/dependabot.yml` of `.yaml` gevonden | Voeg na beoordeling door de beheerders dekking toe voor elke manifestmap en elk ecosysteem. |
| Standaardconfiguratie van CodeQL/talen | **NIET GEVERIFIEERD: HTTP 403**, beheerdersmachtiging vereist; geen bijgehouden CodeQL-workflow gevonden | Bevestig de daadwerkelijke configuratie en dekking voor de aanwezige talen. |
| Scannen op geheimen/pushbeveiliging | **NIET GEVERIFIEERD**: waarschuwingsendpoint 404, beveiligingsinstellingen van de repository ontbreken in de respons | Een beheerder moet onderscheid maken tussen uitgeschakelde functies en onvoldoende toegang. |
| Privé melden van kwetsbaarheden | API gaf expliciet terug `enabled: false` | Bevestig het beleid met de beheerders; MSRC is de gedocumenteerde meldingsroute. Schakel zonder goedkeuring geen concurrerende meldingsroute in. |

## Documentatieproblemen

De linkchecker heeft **158 Engelstalige Markdown-bestanden**, gevonden met **599 lokale
linkvermeldingen** en **601 unieke externe doelen** vóór het nieuwe rapport.
De checker vond 583 bestaande lokale paden en 16 vermeldingen van ontbrekende paden. De externe
resultaten waren: 530 bereikbaar, 34 HTTP 404-/kandidaten bevestigd met GET,
27 ongeverifieerde HTTP-responsen, 9 netwerkfouten en 1 overgeslagen voorbeeld/van een lokale URL.
Een 404 waarvoor authenticatie nodig is of die van de context afhangt, duidt mogelijk niet op een ingetrokken resource.

<!-- audit:links -->

| Bron | Doel | Bevinding |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Ontbrekend pad (4 vermeldingen) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Ontbrekend pad (2 vermeldingen) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Ontbrekend pad (2 vermeldingen) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Ontbrekend pad (4 vermeldingen) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Ontbrekend pad (2 vermeldingen) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Ontbrekend pad (2 vermeldingen) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 404; vervanging NIET GEVERIFIEERD |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 404; vervanging NIET GEVERIFIEERD |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 404; vervanging NIET GEVERIFIEERD |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 404; vervanging NIET GEVERIFIEERD |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 404; vervanging NIET GEVERIFIEERD |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 404; vervanging NIET GEVERIFIEERD |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 404; vervanging NIET GEVERIFIEERD |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 404; vervanging NIET GEVERIFIEERD |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 404; vervanging NIET GEVERIFIEERD |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 404; vervanging NIET GEVERIFIEERD |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 404; vervanging NIET GEVERIFIEERD |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 404; vervanging NIET GEVERIFIEERD |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 404; vervanging NIET GEVERIFIEERD |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 404; vervanging NIET GEVERIFIEERD |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; vervanging NIET GEVERIFIEERD |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; vervanging NIET GEVERIFIEERD |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; vervanging NIET GEVERIFIEERD |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; vervanging NIET GEVERIFIEERD |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; vervanging NIET GEVERIFIEERD |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; vervanging NIET GEVERIFIEERD |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; vervanging NIET GEVERIFIEERD |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; vervanging NIET GEVERIFIEERD |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; vervanging NIET GEVERIFIEERD |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; vervanging NIET GEVERIFIEERD |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; vervanging NIET GEVERIFIEERD |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; vervanging NIET GEVERIFIEERD |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; vervanging NIET GEVERIFIEERD |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; vervanging NIET GEVERIFIEERD |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; vervanging NIET GEVERIFIEERD |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; vervanging NIET GEVERIFIEERD |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; vervanging NIET GEVERIFIEERD |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; vervanging NIET GEVERIFIEERD |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; vervanging NIET GEVERIFIEERD |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; vervanging NIET GEVERIFIEERD |

<!-- /audit:links -->

Ruwe HTML-links, ankers in koppen, dynamisch gegenereerde URL's en URL's in
afgeschermde voorbeelden zijn niet uitputtend gecontroleerd. Het beperkte bewijsmateriaal behoudt
alle URL-/bronverwijzingen. Er is geen vervangende URL geraden, alleen om een
controle te laten slagen.

De root-README en studiegids verwijzen nu naar deze audit en maken onderscheid tussen verouderde
voorbeelden en de beschikbaarheid van de huidige SDK. Het changelog beschrijft deze correcties.
De README's van de twee rekenmachines documenteren hun daadwerkelijke verouderde protocol, testvereisten en
stderr-vereisten. Andere snippets en de volledige curriculumtabel zijn niet
uitputtend vergeleken met elke gewijzigde afhankelijkheid.

PR #1279 verhoogt de minimale TypeScript-versies in de README's van first-server, client en LLM-client
naar Node.js 20, overeenkomstig de vastgezette Hono-adapter, in plaats van compatibiliteit met
Node.js 18 te beloven. Alle vastgezette Node-engineversiebereiken in die projecten
accepteren 20.0.0; dit is een controle van metadata, geen uitvoering op Node.js 20.

## Geprioriteerde herstelmaatregelen

| Prioriteit | Actie | Verantwoordelijke module/rol | Inspanning |
|---|---|---|---|
| Kritiek | Beoordeel en merge de drie afgebakende PR's en controleer daarna de meldingen opnieuw; ga niet uit van automatische sluiting | Onderhouders van modules 02, 03 en 10 | M |
| Kritiek | Los de resterende groepen adviezen op en valideer elk getroffen pad; de blokkades staan in het afgeschermde register | Onderhouders van modules 03, 04 en 10 en het Rust-voorbeeld | L |
| Hoog | Beoordeel kandidaten voor geheimen en ontoegankelijke meldingen van secretscanning vertrouwelijk; roteer alleen als een echt inloggegeven is vastgesteld | Beveiligingsverantwoordelijke van de repository, eigenaren van inloggegevens | M |
| Hoog | Voer een volledige basisbeoordeling van broncodebeveiliging, scans van native ecosystemen, HTTP-controles en cloud-/databasecontroles uit, evenals schone installaties die alleen de README volgen | Alle eigenaren van voorbeelden | L |
| Hoog | Migreer verouderde SDK-voorbeelden met regressietests op protocolniveau; behoud expliciete labels voor verouderde voorbeelden totdat ze zijn geverifieerd | Modules 03, 04, 09, 10 | L |
| Gemiddeld | Vervang falende placeholdertests en voeg ontbrekende rooktests toe; voltooi uitvoeringsbewijs per voorbeeld | Module 03 en overige labs | L |
| Gemiddeld | Vergelijk drie verouderde meldingen met afhankelijkheidsgrafieken van de standaardbranch voordat je ze eventueel gemotiveerd afwijst | Beveiligingsbeheerder van de repository | S |
| Gemiddeld | Controleer de beveiligingsinstellingen en voeg dekking voor versie-updates toe, onder toezicht van onderhouders | Repositorybeheerders | M |
| Laag | Herstel bevestigde lokale links en controleer vervangingen voor externe 404-kandidaten | Modules 02 tot en met 12 en hoofdnavigatie | M |
| Laag | Genereer vertalingen opnieuw nadat goedgekeurde wijzigingen in de Engelse bron zijn gemerged | Eigenaren van vertaalautomatisering | S |

## Beslissingen waarvoor mensen nodig zijn

- Wijs verantwoordelijke eigenaren toe aan onopgeloste groepen meldingen en onvolledige uitvoering van
  voorbeelden; de rollen van eigenaren in dit rapport zijn geen toewijzingen aan met naam genoemde personen.
- Beslis of verouderde lessen behouden blijven of dat volledig gevalideerde SDK-migraties worden gefinancierd.
- Herstel de toegang tot niet-beschikbare gepatchte artefacten of kies ondersteunde
  vervangingen na een compatibiliteitsbeoordeling. Omzeil geen certificaatcontroles.
- Beslis pas over het afwijzen van meldingen na bestudering van het afgeschermde bewijs voor
  toepasselijkheid; hier is geen enkele melding afgewezen.
- Als een kandidaat voor een geheim echt is, roteer het dan en beslis of de geschiedenis moet worden
  herschreven. Er is niet geprobeerd inloggegevens te roteren of de geschiedenis destructief te wijzigen.
- Laat een beheerder ontoegankelijke scannerinstellingen controleren en beslissen of
  uitgeschakelde privérapportage volgens het MSRC-beleid opzettelijk is.
- Zorg voor goedgekeurde testomgevingen voor cloud-/databases en inloggegevens via
  beveiligde kanalen voor de resterende livevalidaties.

## Bewijsmateriaal en conclusie

De auditsessie bewaart tijdgestempelde exports van meldingen van vóór en/na, API-fouten,
officiële releasegegevens, JSON voor inventaris en vastgezette versies, npm-opdrachtlogs,
`pip-audit` uitvoer, exacte resultaten van controles op stdio-aanvragen, linkresultaten en een
geredigeerd Gitleaks-rapport. Het beperkte bijbehorende document verwijst naar deze artefacten
zonder inloggegevens of ruwe, geauthenticeerde beveiligingsgegevens vast te leggen in de repository.

**Actueel volgens de nieuwste MCP-specificatie: gedeeltelijk. Werken alle voorbeelden:
niet vastgesteld. Veilig: niet vastgesteld.** De basis is actueel en
specifieke tekortkomingen in lesmateriaal en rekenmachines zijn verholpen, maar acht waargenomen
servers gebruiken nog een verouderd protocol en een groot deel van de uitvoerings- en/beveiligingsdekking
is niet geverifieerd. De laatste livecontrole toont nog steeds **185 open Dependabot-meldingen:
21 kritiek, 45 hoog, 97 gemiddeld en 22 laag**. Drie PR's verplaatsen lokaal 149 oorspronkelijke
meldingsinstanties buiten hun gerapporteerde bereiken; drie andere live meldingen waren
in de gecontroleerde hoofdbranch al verholpen, en 33 zijn lokaal nog steeds getroffen of niet verholpen
Het aantal meldingen van secretscanning is onbekend, niet nul.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->