<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# MCP-curriculumherstelrapport

## Conclusie en reikwijdte

**Status bijgewerkt op 3 december 2026, op basis van `main` op
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** De hieronder beschreven migratie-PR's
(#1277 tot en met #1302) en de PR's voor het beginnersproces (#1318 tot en met #1332) zijn
samengevoegd in `main`; er stonden geen andere PR's open toen deze status werd gecontroleerd. Eigen
voorbeelden zijn gericht op MCP `2026-07-28`, met bewijs van native offline uitvoering voor de
onderstaande scopes. Dit is **geen veiligheidsgoedkeuring of certificering van elke
SDK, implementatie, externe integratie of documentatiesnippet**.

De oorspronkelijke audit begon bij `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. De
gecombineerde revisie voor bronvalidatie is
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Het onderstaande bewijs per module is
vastgelegd op basis van die revisies van vóór de samenvoeging en is **historisch**; het huidige
gehoste bewijs staat in [CI, update-dekking en
reproductie](#ci-update-coverage-and-reproduction). Dit rapport vervangt de
beweringen over de migratiestatus in de gedateerde [historische audit](AUDIT_REPORT.md); het
wijzigt de oorspronkelijke resultaten van die audit niet.

Modules **00 tot en met 12** zijn meegenomen. Gegenereerde `translations/` en
`translated_images/` zijn niet bewerkt en niet meegeteld als eigen programma's.
Ruwe, geauthenticeerde beveiligingsexports, het volledige register met waarschuwingen, beveiligingsbewijs van de broncode
en gedetailleerde commandologs blijven in beperkte sessieartefacten staan, niet in
deze openbare repository.

## Officiële basislijn

Officiële release/specificatiebronnen zijn gecontroleerd op 2 en 3 december 2026. De
volledige releasegeschiedenis van de specificatie bevatte geen nieuwere stabiele revisie of
nieuwere RC. De oudere `2026-07-28-RC` is niet de definitieve revisie.

| Component                            | Waargenomen doel                                          | Officieel bewijs                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, definitief                                      | [Specificatie][spec], [release][spec-release], [changelog][spec-changelog]                |
| Python SDK                           | `mcp==2.3.0`                                             | [Release][python-release]                                                                  |
| TypeScript SDK                       | Modulaire client/server/core `2.4.0`; Node-adapter `2.1.2` | [Release][typescript-release]                                                              |
| Verouderd monolithisch TypeScript-pakket | `@modelcontextprotocol/sdk` release `1.32.2`             | [Release][legacy-typescript-release]; geen monolithische SDK `2.4.0`                         |
| C# SDK                               | `ModelContextProtocol` `2.4.0`                           | [Release][csharp-release]                                                                  |
| Java SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rust SDK                             | `rmcp` `3.12.1`                                          | [Release][rust-release]                                                                    |
| Go                                   | Niet van toepassing                                           | Geen bijgehouden Go-broncode of `go.mod` binnen de scope                                                  |
| MCP Inspector                        | Officiële broncoderelease `2.17.0`                         | [Release][inspector-release]; uitvoering van broncode, geen succesvolle installatie van npm-artefacten |
| Beveiliging / autorisatie             | Revisie `2026-07-28`                                    | [Beveiligingsrichtlijnen][security-spec], [autorisatie][authorization-spec]                    |

Geteste toolchains waren Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`en Rust `1.100.1`.
Dit zijn **geteste versies**, geen bewijs dat elke gedeclareerde minimale runtime
werkt. Tools en omgevingen waren geïsoleerd; er zijn geen globale runtimes, inloggegevens,
beveiligingsinstellingen of certificaatvalidatie gewijzigd.

## Historische momentopname van beveiligingswaarschuwingen en lokale toepasbaarheid

> **Historische momentopname, geen actuele status van waarschuwingen.** Alles in deze sectie
> is verzameld op 3 december 2026, ongeveer tussen 02:00 en 02:32 UTC, voordat de
> migratie-PR's werden samengevoegd. De huidige status van waarschuwingen is niet opnieuw opgevraagd voor dit
> rapport en wordt hier niet bevestigd. De samengevoegde wijzigingen bewijzen niet dat een
> GitHub-waarschuwing is gesloten. Een bevoegde beheerder moet het tabblad Security controleren
> en de gepagineerde query's opnieuw uitvoeren (zie [resterende werkzaamheden voor de beheerder
> werkzaamheden](#documentation-and-remaining-operator-work)).

De laatste gepagineerde API-verzameling op **3 december 2026, ongeveer 02:00
UTC**, leverde aanvankelijk dezelfde **185 record-ID's op** als de oorspronkelijke
verzameling. Alle pagina's zijn verzameld. Belangrijk is dat het endpoint dat werd opgevraagd met
`state=open` bevatte **één record dat op 23 oktober al als opgelost was gemarkeerd**. Een
onafhankelijke herhaalde query bevestigde deze discrepantie. De telling van de daadwerkelijke recordstatussen gaf
als resultaat **184 openstaande waarschuwingen**, en niet 185. De historische export is bewaard
zonder het opgeloste record stilzwijgend te verwijderen. Een laatste query om **02:32 UTC**
leverde **182 openstaande records plus dat reeds opgeloste record op**. Directe individuele
API-aanvragen bevestigden dat de twee andere kritieke records die sinds de basislijn verouderd waren, om 02:28 UTC opgelost waren
. Er wordt geen oplossing toegeschreven aan de migratie-PR's, die op dat moment nog
niet waren samengevoegd.

| Ernst  | Eerder openstaand | Uiteindelijk openstaand | Lokaal nieuw buiten het oorspronkelijke bereik | Tijdens de audit opgelost, verouderd ten opzichte van de basislijn | Lokaal nog binnen het oorspronkelijke bereik |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Kritiek  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Hoog      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Gemiddeld    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Laag       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Totaal** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Dit zijn **aantallen waarschuwingen**, geen unieke adviezen of bewezen exploitatiepaden
. Bij de afstemming is het door elk advies opgegeven bereik vergeleken met de oorspronkelijke
en vastgelegde integratie-lockfiles:

- **75** gevallen bevatten pakketten buiten hun oorspronkelijke bereiken.
- **98** gevallen bevatten pakketten die ontbreken in opnieuw gegenereerde afhankelijkheidsbomen.
- **9** gevallen betreffen verwijderde, verouderde gebundelde afhankelijkheidsmanifesten.
- **2 records die aanvankelijk open waren** waren in de basislijn al opgelost en zijn
  tijdens de momentopname door GitHub als opgelost gemarkeerd.
- **1 extra opgelost record** was eveneens al opgelost in de basislijn.

Afwezigheid is geen testresultaat: bewijs voor vervangende programma's wordt afzonderlijk vastgelegd
. Een lokale bereikvergelijking is geen nieuwe scan van alle adviezen, geen afwijzing van een waarschuwing
en geen sluiting door GitHub. De aantallen op pushbanners kwamen overeen met de respectieve
werkelijke openstaande statussen, niet met de aantallen onbewerkte geretourneerde rijen.

| Bron of instelling                  | Waargenomen resultaat (momentopname)                   | Nog te doen                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Open Dependabot-waarschuwingen / afgewezen        | `182` / `0`; één extra opgelost record geretourneerd | Voer de gepagineerde query opnieuw uit en controleer de statussen nu de PR's zijn samengevoegd                  |
| Openstaande waarschuwingen van code scanning          | `0`                                          | Leid uit een lege lijst niet af dat de scannerconfiguratie volledig is                            |
| Adviezen van de repository              | `0`                                          | Geen bewijs dat er geen niet-openbaar gemaakte defecten zijn                                               |
| Waarschuwingen van secret scanning             | **NIET GECONTROLEERD**, HTTP `404`                   | De beheerder moet onderscheid maken tussen geen toegang en uitgeschakelde scanning                  |
| Open PR's van Dependabot       | `0`                                          | De herstel-PR's zijn handmatig voorbereid, niet door een bot aangemaakt                                   |
| CodeQL-configuratie voor standaardinstellingen | **NIET GECONTROLEERD**, HTTP `403`                   | De beheerder moet de effectieve instellingen controleren                                             |
| Beveiligingsupdates / waarschuwingsinstellingen | **NIET GECONTROLEERD**, HTTP `404`                   | Er zijn geen instellingen gewijzigd                                                                  |
| Privé melden                  | API retourneerde `enabled: false`                | Volg [SECURITY.md](SECURITY.md) en MSRC; schakel geen alternatief in zonder goedkeuring |

Het privé **register met 185 waarschuwingsrijen** bevat alle 182 records die op het moment van de momentopname openstonden
en de drie records die sinds de basislijn waren opgelost. Het bevat de bron/ID,
GHSA/CVE, CVSS, pakket/ecosysteem, manifest- en basislijnregels, voorbeeld, getroffen
bereik, eerste gepatchte versie, afhankelijkheidsrelatie, status van bot-PR's, leeftijd in UTC,
basislijn/huidige versies, GitHub-status, fixgroep en afhandeling. Ontbrekende API-
gegevens zijn expliciet gemarkeerd als **NIET GECONTROLEERD**. De drie records die sinds de basislijn waren opgelost, worden niet
aan deze wijzigingen toegeschreven en zijn niet afgewezen. Er wordt geen actuele sluiting toegeschreven aan
dit werk.

### Groepen voor het verhelpen van afhankelijkheidsproblemen

Alle acht onderstaande PR's zijn samengevoegd in `main` op 3 december 2026.

| Scope                     | Nieuwe verholpen gevallen binnen het oorspronkelijke bereik | Beveiligings-PR     | Huidige migratie |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Module 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Module 03, inclusief Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Module 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Module 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

De volledige migratie van module 04 (#1301) vervangt de minimale update van verouderde afhankelijkheden
update (#1282); beide zijn samengevoegd. De aantallen gevallen zijn de afstemming op basis van het oorspronkelijke bereik
die hierboven in de momentopname is vastgelegd, en zijn geen actuele aantallen waarschuwingen.

## Migratie- en native-uitvoeringstracker

Alle PR's in deze tabel zijn samengevoegd in `main` (3 december 2026). Het lokale
bewijs is vastgelegd voor de broncode van vóór de samenvoeging op elke PR, niet op `main`; de latere
gehoste uitvoering op `main` wordt beschreven onder [CI, update-dekking en
reproductie](#ci-update-coverage-and-reproduction). **GESLAAGD** betekent dat de genoemde
lokale controle is geslaagd op de vastgelegde broncode. Providermocks testen de SDK-
integratie zonder toegang tot een liveprovider aan te tonen. Gedeelde suites en overlappende
native/Inspector-controles mogen niet worden opgeteld als onafhankelijke aantallen toepassingen
.

| Module | Actie en bewijs                                                                                                                                                                                                                   | Samengevoegde PR       | Expliciete beperking                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Gecorrigeerde host/client/modelrollen, ontdekking, MRTR, federatie en claims over gegevensbeheer; vier lokale verwijzingen en beperkte Markdown-lintcontrole geslaagd                                                                                           | [#1293][pr1293] | Broncode van drie diagrammen beoordeeld, niet gerenderd                                                                                  |
| 01     | Verzonnen/verouderde API's in vier talen vervangen; C#/Java-compilatie, Python/JS-laden/syntaxiscontrole geslaagd; 36 begrensde communicatie-uitwisselingen via echte verbindingen; laatste JSON-schemacontroles                                                                                | [#1302][pr1302] | Inline-voorbeelden afzonderlijk getest; volledige upstream-conformiteit niet gecertificeerd                                                    |
| 02     | Actuele OAuth/beveiligingslessen en beschermd voorbeeld met officiële SDK; schone npm-installatie/build, 21 tests, afzonderlijke beschermde Inspector-lijst/twee aanroepen                                                                                      | [#1284][pr1284] | Browser/provider/CIMD/cloudintegratie en laatste controle van adviezen blijven niet geverifieerd                                          |
| 03     | Alle 14 npm-roots hersteld; 13 builds plus JS-syntaxiscontrole, zes gerichte suites en 14 centrale protocolcontroles; zeven .NET-builds/gedeelde rooktest; zes Java-roots/19 tests; zes native Rust-groepen; 46 Python-controles                              | [#1289][pr1289] | Eén time-out bij het starten van een Python-subproces; ongewijzigde volledige herhaling geslaagd; live modellen/identiteit/editor/implementatie niet geverifieerd |
| 04     | JS/vier echte TS-protocoltests; Python/vijf paginerings-tests en beide gedocumenteerde clients; zelfstandige .NET- en door Aspire beheerde HTTP-rooktest; drie Java-tests en schone verify; acht Inspector-bewerkingen                                | [#1301][pr1301] | Voltooiingsgegevens zijn expliciet gesimuleerd; cloudimplementatie en laatste npm-auditvernieuwing niet geverifieerd                              |
| 05     | Verouderde backchannels vervangen door expliciete actuele stromen, aanroepen beheerd door providers en uitvoerbare voorbeelden; 31 Python-controles, vier Java-tests, offline controles van notebook en vijf Inspector-bewerkingen                                      | [#1285][pr1285] | Live Azure/Foundry/zoeken/brokers/kwaliteit en NVD-scan niet geverifieerd                                                             |
| 06     | Verzonnen standaardbibliotheek-/API's voor bijdragen vervangen door een begrensde echte CSV-server; zes tests, gedocumenteerde client en Inspector-lijst/filteraanroep geslaagd                                                                                   | [#1296][pr1296] | Geen URL-/bestandstoegang; publiceren en andere platforms niet geverifieerd                                                                 |
| 07     | Niet-ondersteunde API's vervangen/statistieken/nalevingsclaims door drie synthetische, op broncode gebaseerde scenario's; negen tests, client- en Inspector-lijst/aanroep geslaagd zonder decimaalverlies                                                                  | [#1298][pr1298] | Geen klinische validiteit of live EHR/financiële/claims van providers; ondersteuning voor revisies op externe servers niet geverifieerd                          |
| 08     | Onvolledige pseudocode vervangen door het huidige documentopzoekproces en de clientworkflow; zeven nieuwe tests, zes behouden tests voor SQLite-sidecars en Inspector-lijst/opzoekaanroep geslaagd                                                               | [#1297][pr1297] | Sidecar is een gewone Python-helper, geen MCP-endpoint                                                                     |
| 09     | Chainlit verwijderd/Semantic Kernel `mcp<2` blokkade; huidige lokale stdio/standaard-HTTP en CLI voor begrensde studieplannen; 11 unittest-controles, compilatie en gedocumenteerde opdrachten geslaagd                                                           | [#1286][pr1286] | Openbaar Learn-endpoint wees moderne discovery af; optionele expliciete legacy-interoperabiliteit staat hier los van                        |
| 10     | Huidige SDK-labs samengevoegd en verouderde meegeleverde Inspector-bomen verwijderd; 17 tests in hash-vergrendelde pip- en bevroren uv-omgevingen; echte listeners, Chromium, tijdelijke Git en vastgelegde editorstart; CLI en daadwerkelijk bewijs van de Inspector-GUI | [#1290][pr1290] | Live-inferentie, geauthenticeerde Toolkit/Copilot-UI, externe clone en daadwerkelijke editor-GUI niet geverifieerd                             |
| 11     | Eén canonieke database toegevoegd/RAG-app voor de 13 lessen; 39 tests geslaagd, één live-databaseskip; regressietest voor daadwerkelijke discovery en controles van Inspector-tools                                                                                 | [#1283][pr1283] | Live-PostgreSQL/RLS, identiteit, embeddings, implementatie en belasting niet geverifieerd                                                     |
| 12     | Toolingconfiguratie en compatibiliteit gecorrigeerd/beveiligingsgrenzen; lokale en externe bestemmingen geslaagd; bestaande calculator en ruwe moderne controles geslaagd                                                                                   | [#1288][pr1288] | Huidige app-UI/OAuth/cloudstappen niet uitgevoerd                                                                                 |

De beperkte huidige inventaris is een aanvulling op de oorspronkelijke 77 mogelijke hoofdprojecten
met nieuw geïntroduceerde gedeelde suites en vervangende voorbeelden. De inventaris registreert
gedeclareerde afhankelijkheden apart van geteste runtimes en waargenomen gedrag
op de draad. Lessen met alleen documentatie, samengevoegde hoofdprojecten, notebooks, helpers, clients en
verwijderde startbundels worden niet gerapporteerd als zelfstandig draaiende servers.
Huidige SDK-declaraties en lockbestanden zijn behouden voor reproduceerbaarheid van
het vastgelegde native bewijs, niet als permanente compatibiliteitsgaranties. De oude
standaardbeperking van module 09 `mcp<2` is verwijderd. Geen behouden declaratie
staat een oplossing voor de oorspronkelijke waarschuwingsbereiken in de weg; die conclusie is geen vervanging
voor geblokkeerde nieuwe adviesscans. De beperkte inventaris met pinbeslissingen
onderscheidt daadwerkelijke SDK-declaraties van zoekresultaten voor brede zoekopdrachten op projectnamen of
eigenschappen.

## Wijzigingen in protocol en beveiligingsrichtlijnen

| Vereiste             | Geïmplementeerd of getest                                                                                                             | Beperking                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Stateless core          | Echte discovery; verzoek `_meta`, serveridentiteit, volledige resultaten; geen legacy-handshake/sessieheader in geteste moderne paden        | Geen uitputtende conformatiesuite voor upstream-SDK's                                                            |
| Transport               | Native stdio- en Streamable HTTP-clients/servers; moderne HTTP-routering/resultaatcontroles                                                  | Productieproxy, browser, implementatie en oorsprongsbeleid vereisen omgevingsspecifieke validatie              |
| MRTR                    | Daadwerkelijke resolutie van invoer door de client/providerintegratie, getypeerde antwoorden en beschermde status in toepasselijke voorbeelden                 | Integriteit is geen eenmalig gebruik of idempotentie van effecten; exact herhaald, geautoriseerd gebruik kan een effect herhalen |
| Discovery-bewijs      | Python-clients versturen expliciet discovery, valideren `DiscoverResult`, en nemen die vervolgens over                                                   | Alleen de geforceerde modus `discover()` kan synthetische gegevens uit de cache teruggeven en is geen bewijs op de draad                       |
| Resultaat/cachegedrag   | Ruwe controles omvatten `resultType`, cachevelden, serveridentiteit, deterministische opsommingen en ongeldige/ontbrekende invoer in benoemde suites       | Normalisatie door Inspector is geen bewijs voor elk onbewerkt veld                                                 |
| Paginering              | Onveranderlijke catalogus met 12 resources, pagina's van vier items, cursorvalidatie, leesbare items en verouderde/fouten voor ongeldige cursors                  | Geen claim van snapshotsemantiek voor meerdere schrijvers in productie                                                      |
| Verouderde functies     | Sampling/Roots/Onderscheid in logging, huidige vervangingen, abonnementen waarvoor expliciet is ingeschreven/voortgang en labeling van Tasks-extensies                | Geen claim dat elke optionele extensie is geïmplementeerd of getest                                            |
| OAuth en autorisatie | Verantwoordelijkheden van resource server en client/provider, audience/issuer/scopecontroles, geen tokenpassthrough, CIMD/PKCE/SSRF-richtlijnen | Interactieve issuer-integratie en productiecontroles voor meerdere tenants niet geverifieerd                              |
| Vertrouwen en neveneffecten  | Autorisatie gebonden aan de aanroeper, begrensde invoer, minimale bevoegdheden, niet-vertrouwde toolinhoud en richtlijnen voor reconciliatie                      | Geen algemene claim dat handles, annotaties of inhoudsfilters autorisatie afdwingen                         |

Een doorzoeking van bijgehouden broncode op verouderde patronen leverde **19** resultaten op, die zijn geclassificeerd in plaats van
blind verwijderd: vier geldige aanroepen van de C# stdio-builder, zes assertions dat
sessieheaders ontbreken, één assertion voor de MRTR-samplingmethode in een embedded voorbeeld, één initialisatie van een RSA
sleutelgenerator en zeven toepassingen/tests van de SDK `ClientSession`
klasse. Dit bewijst geen legacy-gedrag op de draad. Historische vergelijkingen,
expliciete externe compatibiliteitsmodi, CLI-aliassen en uitleg over verouderde functies
blijven bewust als zodanig aangeduid.

Een gerichte, onafhankelijke statische beoordeling van gewijzigde vertrouwensgrenzen in productiecode
rapporteerde **geen nieuwe kwetsbaarheden in broncode met hoge betrouwbaarheid binnen de beoordeelde
scope**. Het was geen beoordeling van de volledige basislijn, runtime, afhankelijkheden, implementatie of formele
beveiliging. Beperkt bewijs behoudt de beperkingen rond SDK-randgevallen; er is geen
gevoelige bevinding gepubliceerd als openbaar beveiligingsadvies.

## Scannerevidence en hiaten

| Controle                           | Huidig bewijs                                                                                                              | Kwalificatie                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Oorspronkelijke GitHub-waarschuwingsbereiken    | Alle 185 oorspronkelijke ID's vergeleken met de snapshot van 3 dec.: 182 open en drie al in de basislijn opgeloste waarschuwingen; 182 lokaal nieuw opgelost       | Historisch, niet de huidige waarschuwingsstatus; geen dekking van nieuwe adviezen of live-oplossing toegeschreven aan dit werk         |
| npm-audits                      | Meerdere afgebakende audits geslaagd; meerdere laatste vernieuwingen gaven HTTP `429`; TLS-fouten bij directe endpoints bewaard            | **NIET GEVERIFIEERD** waar de controle mislukte; eerdere grafieken met alleen beveiligingsgegevens zijn geen auditresultaten van moderne migraties             |
| NuGet                           | Twaalf projectscans meldden geen bekende kwetsbaarheden in de controles van gecompileerde eigenaren                                           | Geen bewijs van de beveiliging van alle applicaties                                                                        |
| Cargo                           | Zes native audits geslaagd na herstel; informatieve onderhoudswaarschuwingen behouden                                       | Overeenkomsten met adviezen en aantallen GitHub-waarschuwingsinstanties zijn verschillende meeteenheden                                     |
| Java dependency-check           | NVD-database/API-toegang onvolledig                                                                                            | **NIET GEVERIFIEERD**, geen schone scan                                                                             |
| Python                          | Eerder bewijs van native audits behouden; nieuwe vastgezette omgevingen herstellen en slagen `pip check`                                  | Consistentie van afhankelijkheden is geen kwetsbaarheidsscan; eerdere resultaten certificeren niet elke uiteindelijke omgeving |
| Optionele bronbuild van Inspector | Expliciete overrides van module 10: audits van root, web en launcher gaven nul resultaten; vernieuwing van afzonderlijk CLI-subproject mislukte door `429`/TLS | Bronrelease, npm-publicatie, CLI, GUI en audit van de hele boom zijn afzonderlijke claims                           |
| CodeQL                          | PR-controles van module 03 slaagden voor vijf taalanalyses; de [`main` uitvoering op `5fea3b7`][main-codeql] slaagde voor alle zes (voegt Actions toe)   | Waargenomen uitvoeringen bewijzen geen configuratie op de hele repository; instellingen van de standaardconfiguratie zijn **NIET GEVERIFIEERD**       |
| Geheimen                         | Laatste scan van de geredigeerde werkboom vond één ongewijzigde, verlopen JWT voor labs; geen bevestigde actieve inloggegevens; API niet toegankelijk         | Geen scan van de geldigheid van actieve inloggegevens of de volledige geschiedenis; geen rotatie of herschrijven van de geschiedenis                      |

Controles van de Inspector-CLI gebruikten de officiële broncodecommit
`2069a1a4d8c777360621f4c90c04017012bd5fae`. De versie `2.17.0` uitvoering werd
vastgesteld op basis van die broncode. Pariteit met de npm-publicatie bleef niet beschikbaar.
Module 10 documenteert beperkte, reproduceerbare overrides voor optionele tools en afzonderlijk
GUI-bewijs; die resultaten certificeren niet de ongewijzigde CLI-boom die elders is gebruikt.

## CI, update-dekking en reproductie

[PR #1281][pr1281] voegde native validatie op basis van padenfilters, manifestdetectie,
afhankelijkheidsranden voor gedeelde suites en Dependabot-dekking toe. De PR is samengevoegd in
`main`.

### Huidig bewijs van gehoste uitvoering op `main`

Bij `main` commit `5fea3b7f8d0919dd089a52c916daa0c89d44602c`, die alle
migratie- en beginnersreis-PR's bevat:

- De [voorbeeldvalidatie-uitvoering][main-ci] (push-gebeurtenis; [workflow
  definitie](.github/workflows/samples-ci.yml)) **geslaagd: 29 van de 29 taken
  geslaagd**. Deze bestaan uit de selectietaak plus **28 native uitvoeringseenheden**
  (6 Cargo, 8 Maven, 3 npm, 2 NuGet en 9 pip). Geen enkele is overgeslagen.
- De [CodeQL-uitvoering][main-codeql] slaagde voor alle **zes** analysetaken: Rust,
  Actions, Python, JavaScript/TypeScript, Java/Kotlin en C#. GitHub meldde
  de gebeurtenis als `dynamic`; de effectieve configuratie van de standaardinstellingen blijft
  **NIET GEVERIFIEERD** (zie [de tabel met instellingen](#historical-security-alert-snapshot-and-local-applicability)).
- Een lokale heruitvoering op dezelfde commit slaagde **50** infrastructuurregressies
  (de eerdere snapshot hieronder vermeldde 49). Het volledige selectierapport ontdekte opnieuw
  ecosysteem **71** mapvermeldingen die/bijgehouden manifest- en **99** lockbestanden omvatten,
  uitvoerbare eenheden en **28** leden die **43** door een gedeelde suite worden gedekt.
  De latere PR's voor de beginnersreis bestaan grotendeels uit documentatie, maar vier ervan

wijzigden ook notebooks, code of tests, en
(#1323, #1325, #1329 en #1332) deden dat eveneens;
PR #1332 wijzigde het voorbeeldregister. Die wijzigingen dateren van na het bewijs vóór samenvoeging van de module
tracker; de geslaagde gehoste uitvoering op `main` omvat ze.
Die uitvoering bewijst geen live-toegang tot providers, gedrag van grafische tools of
hulptechnologie, privacy van tokenbestanden in Windows of elk inline
documentatievoorbeeld.
Modules 00, 01 en 12 hebben geen gehoste uitvoeringseenheid; hun bewijs bestaat uit de
eerder hierboven vastgelegde lokale en inline controles, niet uit de gehoste matrix.

### Historisch bewijs van vóór samenvoeging

Bij de eerdere geïntegreerde broncodesnapshot (`a76d99d1…`):

- **77** behouden de oorspronkelijke auditkandidaten hun expliciete classificaties.
- **71** ontdekte ecosysteem/mapvermeldingen omvatten **99** bijgehouden manifest-
  en lockbestanden.
- **28** native uitvoeringseenheden dekken zichzelf en **43** leden van gedeelde
  suites; geen van die 71 vermeldingen is stilzwijgend weggelaten.
- **49** infrastructuurregressies slaagden, waaronder daadwerkelijke dekking van Dependabot-YAML
  voor zelfstandige clients,/paginering,/routering van helpers en bijgehouden solution-
  paden.
- De opnieuw gegenereerde statische inventaris vond **72** declaraties van afhankelijkheden en
  geparste **96** Python-bestanden. Syntaxis parsen is geen programma uitvoeren.

De aantallen gebruiken verschillende, expliciete noemers. Een gedeelde suite wordt niet herhaald
voor elk productieproject. Inline Markdown-voorbeelden worden niet allemaal uitgevoerd door
de workflow; de afzonderlijke bewijzen in vier talen van module 01 mogen niet worden
voorgesteld als dekking door de gehoste matrix.

Exacte argumentreeksen voor installatie,/build/en test per eenheid worden bijgehouden in
[het voorbeeldregister](../../.github/samples.json) en toegelicht in
[de documentatie voor de runner](.github/scripts/README.md). Ontbrekende opdrachten, afsluitcodes die niet nul zijn
en het ontbreken van testdetectie leiden tot fouten in plaats van skips.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

Met de opdracht hierboven wordt lokaal een selectierapport gemaakt; commit geen gegenereerde logs
of geauthenticeerde exports. Python-syntaxiscompilatie is geen build van een pakket,
en een geslaagde selector is geen geslaagde applicatiematrix.

De [eerste integratie-uitvoering][initial-ci] mislukte door een onjuist pad naar de oplossing van module 04
en ontbrekende manifesten van module 08 en/10. Die laatste werden geleverd door
de bijbehorende migraties. Een tweede uitvoering bevestigde het defect in het pad naar de oplossing. Het werd
gecorrigeerd in PR #1281, met een regressietest die vóór de correctie faalt. De
tweede uitvoering slaagde voor de overige 28 taken, waaronder de vervangingen van module 08/10.
De [gecorrigeerde gecombineerde broncode-uitvoering][final-ci] valideerde de revisie van vóór samenvoeging
`a76d99d1…`: **SUCCES, 29 van de 29 taken geslaagd**. Dit omvatte de detectie-
en infrastructuurtaak plus alle **28 native uitvoeringseenheden**. Geen enkele taak was
in behandeling, geannuleerd, mislukt of overgeslagen toen het eindresultaat werd uitgelezen. Gedocumenteerde
overgeslagen testgevallen, zoals het live-databasegeval, blijven van toepassing; geslaagde taken
bewijzen geen dekking van live-integraties of van elk inline documentatievoorbeeld.

### Integratiegeschiedenis

De module-PR's werden voorbereid als native stacks en onafhankelijke PR's en vervolgens samengevoegd
in `main` op 3 december 2026. De eerdere volgorde voor beoordeling blijft behouden als
referentie:

- Native stack **1287**: [#1278][pr1278] daarna [#1284][pr1284].
- Native stack **1299**: [#1279][pr1279], [#1289][pr1289], daarna [#1301][pr1301];
  De .NET-suite van module 04 gebruikt de helper van module 03.
- Native stack **1300**: [#1277][pr1277] daarna [#1290][pr1290].
- De overige module-PR's waren onafhankelijk. Historische documentatie-updates op rootniveau
  staan in [#1280][pr1280]; dit rapport en de CI-infrastructuur staan in
  [#1281][pr1281].

Basis van de stack/volgorde/head/wachtrijcontroles werden vóór registratie gecontroleerd en exacte
nacontroles daarna geverifieerd. Stackregistratie heeft **niet** zelf PR's samengevoegd, automatisch samenvoegen ingeschakeld, waarschuwingen genegeerd, branches van andere eigenaren gerebased of
gewijzigd
instellingen. De daaropvolgende samenvoegingen zijn vastgelegd in de PR-geschiedenis.

## Documentatie en resterend operatorwerk

De oorspronkelijk bevestigde ontbrekende lokale verwijzingen en verouderde bestemmingen zijn
gerepareerd of verwijderd via de PR's van de betreffende modules. Vervangende links zijn
gecontroleerd, niet gegokt. Toegangsbeperkte/voorwaardelijke bestemmingen blijven
uitdrukkelijk niet geverifieerd. Bewijs van lintcontroles met beperkte reikwijdte is geen claim dat de hele repository schoon is.
claim: behouden opmaakbevindingen, met name lange regels in Modules 01/02/04 en
enige geavanceerde inhoud, worden vermeld in de afzonderlijke PR's. Een volledige
Markdown-linkcontrole vóór samenvoeging bracht **818 lokale verwijzingen** in **174
documenten in kaart**. Van de **449 externe doelen**, **441** gaven er 441 een succesvol resultaat; acht blijven
ongeverifieerd vanwege geweigerde/voorwaardelijke antwoorden, time-outs van het netwerk of twee
GitHub-pagina's voor sociale navigatie die voor anonieme gebruikers HTTP 404 retourneren. Ankers, ruwe HTML,
runtime-URL's en UI-gedrag na aanmelden zijn niet gecertificeerd. Een afzonderlijke, uitsluitend lokale
controle van de Engelse documenten tijdens deze vernieuwing (buiten `translations/` en
`translated_images/`) vond **1.520 verwijzingen naar lokale bestanden** in **175 documenten**
en geen werkelijk ontbrekend doel; het enige gemarkeerde item is een vals-positief resultaat van een codeblok
in `03-GettingStarted/10-advanced/README.md`. Er werd een andere
telmethode gebruikt dan voor de historische cijfers hierboven, dus de twee sets zijn niet
vergelijkbaar. Ook zijn de externe links niet opnieuw gecontroleerd; die blijven **NIET GEVERIFIEERD**
voor de samengevoegde status.

Elke gewijzigde Engelse Markdown-bron moet na beoordeling opnieuw worden vertaald. Elke
PR voor een module en de beginnersroute vermeldt de exacte bronpaden; het beperkte
definitieve `retranslation-paths.json` bestand bevat de gezamenlijke lijst voor de migratie-PR's. Deze
vernieuwing wijzigt ook `README.md`, `changelog.md` en `REMEDIATION_REPORT.md`.
Bewerk gegenereerde vertalingen niet handmatig. Bij `main` commit `5fea3b7`, is er geen commit
geweest die `translations/` sinds 2 december 2026 heeft aangeraakt, waardoor vertaalde kopieën achterlopen op
de samengevoegde Engelse wijzigingen. Alleen `samples-ci.yml` wordt bijgehouden onder
`.github/workflows/`; de vertaalworkflow waarnaar `AGENTS.md` verwijst
is niet aanwezig in deze checkout. Beheerders moeten bevestigen welk Co-op Translator-proces wordt onderhouden, in plaats van aan te nemen dat de vertalingen opnieuw zijn gegenereerd.
Co-op Translator-proces wordt onderhouden, in plaats van aan te nemen dat de vertalingen opnieuw zijn gegenereerd.

Voor de resterende acties is een bevoegde beheerder of goedgekeurde omgeving nodig:

1. Nu de PR's zijn samengevoegd, voer je alle gepagineerde alert-exports en nieuwe
   native adviesscans opnieuw uit en vergelijk je de resultaten met de historische momentopname hierboven.
   Beschouw samengevoegde patches niet als gesloten alerts. Verwerk de drie
   achterhaalde basisregistraties voordat je iets afwijst.
2. Bevestig secret scanning, push protection, instellingen voor beveiligingsupdates en
   de effectieve CodeQL-dekking. Volg MSRC voor gevoelige meldingen.
3. Voer controles uit met een live issuer,/PKCE,/CIMD, database-/RLS, model- en cloud-/proxy, UI- en
   implementatiecontroles met goedgekeurde resources en inloggegevens. Beschouw mocks
   of loopback-fixtures niet als die integraties.
4. Onderzoek beperkingen van upstream SDK's en geblokkeerd scannerbewijs, en verifieer de
   volledige conformiteitssuite voordat je claimt dat er volledige conformiteit is.
5. Genereer vertalingen opnieuw via het onderhouden proces en bevestig dat dit
   is uitgevoerd, omdat de samengevoegde Engelse wijzigingen nog niet zijn verwerkt.

**Kortom:** de migratie- en beginnersroutewijzigingen zijn samengevoegd in
`main`. Bij `5fea3b7`, slaagde de gehoste Sample-validatie met (29 van de 29 taken) en slaagden de CodeQL-
(zes van de zes analyses) runs. De eerstelijns leervoorbeelden hebben actuele
werkende offline alternatieven en de resterende hiaten zijn vastgelegd. De huidige
status van het tabblad Security is voor dit rapport niet opnieuw opgevraagd: de 182 openstaande alerts
uit de historische momentopname dateren van vóór de samenvoegingen en zijn geen actueel aantal.
Volledige certificering van de implementatie, scanners en protocollen is **niet vastgesteld.**.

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
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->