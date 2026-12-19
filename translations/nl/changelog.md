# Wijzigingslogboek: MCP-curriculum voor beginners

Dit document houdt alle belangrijke wijzigingen bij die zijn aangebracht in het Model Context Protocol (MCP) -curriculum voor beginners. Wijzigingen worden in omgekeerd chronologische volgorde gedocumenteerd (nieuwste wijzigingen eerst).

## 10 december 2026

### Tooling, modelvoorbeelden en afhankelijkheden vernieuwd

- Een optionele [lokale codezoekoefening](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  toegevoegd, met een wegwerprepository en een Python-stdio-client en -server. Deze
  legt procesmachtigingen, lokale caches en blootstelling van modelgegevens uit.
- De actuele richtlijnen voor Inspector en uitvoerbare opdrachten bijgewerkt naar de gepatchte
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  De eerdere versie 2.17.0 is getroffen door een
  [advies van de upstream-leverancier](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Historische validatieregistraties behouden de versies die ze hebben getest.
- De voorbeelden met verouderde modellen in de Foundry Toolbox-configuratie vervangen
  en [de les over directe generatie](./05-AdvancedTopics/mcp-sampling/README.md)
  door `gpt-5.6-sol`. Het generatievoorbeeld gebruikt reasoning
  effort van de Responses API in plaats van temperature en legt limieten voor outputtokens uit.
- De afhankelijkheden van OpenAI, httpx2 en Azure Identity bijgewerkt in de betreffende voorbeelden.
  Module 10 controleert nu de consistentie van lockfiles en valideert bevroren `uv` en
  op hashes gecontroleerde `pip` installaties in CI.
- De `httpx2` vastgezette afhankelijkheid van Module 11 bijgewerkt naar `2.17.1`, compatibel met de gedocumenteerde
  Python 3.13-runtime, en `aiohttp`toegevoegd, vereist door async Azure Identity.
- De links naar de officiële prompt- en resourcevoorbeelden in de les over de [C# -client hersteld.](./03-GettingStarted/02-client/README.md)
  links naar de officiële prompt- en resourcevoorbeelden hersteld.

## 5 december 2026

### Bevindingen over publieke gereedheid aangepakt

- De onveranderlijke `cross-spawn` override bijgewerkt naar de upstream-release 7.1.1
  commit en de betreffende npm-lockfiles vernieuwd voor
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Dit vervangt de eerdere mitigatie voor 7.1.0 voor het zojuist gepubliceerde advies;
  de gedateerde migratieregistratie blijft ongewijzigd.
- Niet-goedgekeurde baggage-eigenschappen verwijderd voordat providerverzoeken worden doorgestuurd,
  en meerdere clientauthenticatiemethoden geweigerd bij beide lokale token
  eindpunten. Python- en TypeScript-regressietests dekken de oplossingen af.
- De sjabloon voor Microsoft-beveiligingsrapporten vernieuwd en lokale
  omgevingsvarianten, geneste builduitvoer en pytest-caches genegeerd, met behoud van
  omgevingssjablonen.
- Drie gegenereerde MCP Apps-bestanden uit versiebeheer verwijderd. De
  instructies van het voorbeeld bouwen nu de UI-bundel vóór het opstarten; de schone build en
  de door de SDK ondersteunde resourcetest genereren de vereiste uitvoer opnieuw.
- Actuele conformiteitssamenvattingen gecorrigeerd, het README-bewijs voor de voorbeeld-CI vernieuwd naar de meest recente
  37/37-run op de main-branch, en twee defecte Watch- en Star-badgebestemmingen vervangen. Eerdere
  gedateerde auditresultaten blijven ongewijzigd.

### De conformiteitscontrole voor de/client-server voltooien

- Een Python SDK-driver toegevoegd die alleen op loopback werkt, voor alle 32 vereiste upstream-clientscenario's, zonder foutbasislijn, en per scenario de wire-registraties behouden.
  Een Python SDK-driver toegevoegd die alleen op loopback werkt, voor alle 32 vereiste upstream-clientscenario's, zonder foutbasislijn, en per scenario de wire-registraties behouden.
- Een negatieve client toegevoegd die moet falen voor de exacte controle op ontbrekende metadata.
  Runner-tests wijzen ontbrekend bewijs, onverwachte successen en niet-gerelateerde fouten af.
- De canonieke Python-gateway hersteld, die abonnementsantwoorden buffert, en identiteitsmetadata voor replica's toegevoegd. Vier controles slagen nu, waardoor de basislijn is teruggebracht van
  34 naar 30; de resterende hiaten zijn expliciet en vormen geen claim van volledige conformiteit.
  De resterende hiaten zijn expliciet en vormen geen claim van volledige conformiteit.
- De daaropvolgende reparatie van de loopback-Origin brengt die basislijn terug tot 29 controles,
  elk aangeduid als `not implemented in lesson scope`. De afzonderlijke referentie
  fixture slaagt voor 37/37 vereiste serverscenario's zonder basislijn; het
  resultaat certificeert het basket-lesvoorbeeld niet.
- De [documentatie van de controle](./.github/conformance/README.md), de test
  les, de capabilitymatrix en het implementatierapport bijgewerkt. Dit vervangt de
  eerdere claim van uitsluitend een servercontrole; de historische resultaten blijven in de Git-geschiedenis.

### Gedateerd bewijs van interoperabiliteit op afstand behouden

- Toegevoegd: [waarnemingen van wire-verkeer in Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  een geweigerde discovery-probe in juli en een afzonderlijke, expliciete legacy-verbinding
  die 2025-06-18 onderhandelde en tools opsomde. Geen toolaanroepen of inloggegevens.
- Een optionele observer en vijf offlinetests toegevoegd die stille downgrade afwijzen,
  autorisatiefouten scheiden en voorkomen dat een legacy-catalogus wordt
  beschreven als bewijs uit juli. De voorbeeld-CI voert ze ook opnieuw uit wanneer een capture verandert.
- De capabilitymatrix en het implementatierapport bijgewerkt, met behoud van de
  voorbehouden voor gehoste Foundry-eindpunten en de waarneming van 3 december.

## 4 december 2026

### De productiegaten in de beslisnota dichten

- Praktijklabs toegevoegd, elk met lokale fixtures en negatieve tests:
  - [Duurzame taken](./05-AdvancedTopics/mcp-tasks/README.md): opt-in,
    persistente handles, `tasks/update` invoer, annuleringsintentie en een
    andere beller die wordt geweigerd.
  - [Gatewaybeleid](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    routering en `Mcp-Param-*` headers gecontroleerd aan de hand van de body, scope-escalatie,
    en W3C-tracecontext.
  - [Keuzevak enterprise-authenticatie](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    gebruikersdelegatie, clientreferenties en de EMA ID-JAG-uitwisseling, met
    drie afzonderlijke doelgroepen.
  - [Discovery is geen vertrouwen](./06-CommunityContributions/discover-vs-trust/README.md):
    lokale `server.json` validatie, Beta-extensies aangeduid met hun fase, en een
    keuzevak Skills waarin een vertrouwde skill wordt vergeleken met een gewijzigde skill.
  - [Een peer uit november migreren](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    oude en nieuwe traces, een fout bij stille downgrade en een migratiekaart
    per taal. Oplossingen in Python, TypeScript, C#, Rust en Java gebruiken dezelfde vastgezette peers met hun eigen SDK, en bewijzen elk dat een machtigings
    fout nooit de oudere revisie selecteert.
    fout nooit de oudere revisie selecteert.
  - [Twee echte replica's](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    en [toolontwerp](./08-BestPractices/tool-design/README.md).
- Bestaande lessen uitgebreid:
  - 3.18 krijgt een toestemmingsflow in URL-modus.
  - 3.19 krijgt deduplicatie op applicatieniveau en een wire-recorder.
  - 5.4 begint nu met expliciete argumenten, resource-URI's en autorisatie.
  - 5.6 heeft nu de titel "Een model rechtstreeks aanroepen".
  - De levenscycluszinnen in 3.2 en 3.13 beweren niet langer dat er universeel een eerste
    verzoek is.
- De les over de stateless core overgezet naar Java en Rust, en de les over meerdere roundtrips
  naar Java. Alle vijf talen spelen nu in de voorbeeld-CI één gedeeld wire-transcript opnieuw af.
  Alle vijf talen spelen nu in de voorbeeld-CI één gedeeld wire-transcript opnieuw af.
- Vastgesteld dat de `serveStdio` van TypeScript SDK 2.4.0 stopt met het controleren van de protocol
  versie na het eerste moderne verzoek. Het TypeScript-voorbeeld van de stateless core
  voegt een aangeduide controle per verzoek toe die `-32022`retourneert, en de
  [TypeScript-migratiekaart](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  legt uit waarom.
- De C-# voorbeelden en tests bijgewerkt van `ModelContextProtocol` 2.4.0 naar 2.4.1.
- Een upstream-conformiteitsworkflow toegevoegd, vastgezet op
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. Deze voert de server van les 3.17 uit
  tegen een vastgelegde basislijn van bekende fouten, vereist dat een fixtureserver
  alle vereiste scenario's doorstaat, en vereist dat een opzettelijk defecte
  server faalt voor de versiecontroles.
- Bijgewerkt `AGENTS.md`: het bereik 00–12, de gedateerde SDK-matrix en het
  onderscheid tussen Inspector, pakketherstel en conformiteitsresultaten.
- TypeScript-ports toegevoegd van het
  [cachelab](./04-PracticalImplementation/caching/typescript/README.md),
  het [gatewaybeleidslab](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  en de kern van het
  [keuzevak enterprise-authenticatie](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Elk wordt uitgevoerd in de voorbeeld-CI.
- Vastgelegde traces toegevoegd aan [realtime streaming](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  en [sidecars voor betrouwbaarheid](./08-BestPractices/reliability-sidecars/README.md):
  "vraag het later opnieuw", "laat het me weten wanneer de catalogus verandert" en "laat me weten hoe dit
  verzoek verloopt", naast elkaar, elk met één fouttrace.
- Een [capabilitymatrix](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  toegevoegd die voor elke taalc el de onderbouwing noemt, of een reden voor UNVERIFIED.

### Labs voor abonnementen en caching toevoegen

- Toegevoegd: [les 3.19](./03-GettingStarted/19-subscriptions/README.md) in
  Python: een `subscriptions/listen` stream met een resourcefilter, het
  bevestigde filter en abonnements-ID, cacheverwijdering bij `ResourceUpdated`,
  een nette serverafsluiting, en opnieuw luisteren met een nieuwe fetch omdat gemiste
  gebeurtenissen niet opnieuw worden afgespeeld. Acht SDK-tests draaien in CI, waaronder abrupt transport-EOF, een nieuwe verbinding, reconciliatie van verouderde cache en updates na herstel.
  Acht SDK-tests draaien in CI, waaronder abrupt transport-EOF, een nieuwe verbinding, reconciliatie van verouderde cache en updates na herstel.
- Het [cachelab](./04-PracticalImplementation/caching/README.md) toegevoegd
  aan `ttlMs` module 4: `cacheScope` en `use`/`refresh`/`bypass` hints,
  cachemodi, verwijdering van verouderde cursors en gepartitioneerde gedeelde stores. Privécache
  partities bevatten de gevalideerde referentie en de effectieve autorisatie
  context, niet alleen een gebruikers-ID. Regressietests dekken beperkte scopes, tokenrotatie,
  beleidswijzigingen en wijzigingen van tenants voor hetzelfde subject af.
- Het Inspector-berichtenlog gecorrigeerd (een voorbeeld dat begint met discovery, geen
  verplichte handshake), de lessen van de client over `ping` en discovery, de
  beveiligingsles over `_meta` vereisten en OAuth-hardening, en de formulering in de gids van 2026-07-28 over abonnementsherstel en extensiefasen.
  vereisten en OAuth-hardening, en de formulering in de gids van 2026-07-28 over abonnementsherstel en extensiefasen.
  Best practices vermelden nu het `task` resultaattype van de Tasks-extensie.

### Chunked-verzoeken door de nieuwe gateway doorsturen

- De TypeScript-gateway van les 3.17 hersteld, die voor geldige chunked
  verzoeken HTTP 500 retourneerde, door de inkomende transfer-encoding-header te verwijderen voordat de gebufferde body wordt doorgestuurd.
  Cross-replicatests versturen nu chunked verzoeken rechtstreeks
  via de gateway van elke taal, zonder de testrecorder.

### De afhankelijkheid die nieuwe voorbeelden processen laat starten patchen

- De transitieve afhankelijkheid van beide nieuwe TypeScript-voorbeelden vastgezet op `cross-spawn` versie
  de geverifieerde upstream-releasecommit 7.1.0, in overeenstemming met bestaande voorbeelden.
  Dit verhelpt [injectie van batchbestandsopdrachten in Windows](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  en [injectie van Windows-argumenten](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  zonder de vastgezette MCP SDK-versies te wijzigen.

### Voorbeelden voor elicitation met meerdere roundtrips toevoegen

- Toegevoegd: [les 3.18](./03-GettingStarted/18-multi-round-trip/README.md) in
  Python, TypeScript en C#: niet-gevoelige stijlkeuze met expliciete gebruikers
  beslissingen, beschermde status, nieuwe retry-ID's en exacte status-echo.
- Controles toegevoegd voor capabilities, accepteren/weigeren/annuleren, ongeldige invoer, manipulatie, verloop,
  beller-/argumentbinding en replay tegen daadwerkelijke SDK-servers en
  clients. De preview is alleen-lezen; statusbescherming dwingt geen eenmalig gebruik af.
- De nieuwe lessen over elicitation en expliciete context gelinkt vanuit de
  [vervangingsnotitie voor Sampling](./03-GettingStarted/14-sampling/README.md).
  Voorbeelden met directe providers blijven de aanbevolen vervanging voor generatie.

### Moderne stateless voorbeelden toevoegen

- Toegevoegd: [les 3.17](./03-GettingStarted/17-stateless-core/README.md) in Python,
  TypeScript en C#: echte discovery, onafhankelijke verzoekmetadata, expliciete
  aan bellers gebonden basket-handles, documenten op de toelatingslijst en twee SDK-listeners
  achter een round-robin-gateway.
- Wire- en SDK-clienttests toegevoegd voor voortzetting tussen replica's, eigenaarschap,
  consistentie van headers, versie-fouten en privécachehints. Het voorbeeld gebruikt
  onderwijsidentiteiten op loopback en gedeelde opslag in het proces, geen productie
  authenticatie of gedistribueerde persistentie.

### Kwetsbare dotenv-afhankelijkheden patchen

- De oplossingen voor de Python-modelclient en scoped-auth bijgewerkt van
  `python-dotenv==1.2.1` naar `1.2.2`, de eerste gepatchte versie voor
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  Het advies betreft het volgen van symlinks tijdens het `.env` herschrijven; deze
  voorbeelden laden omgevingsbestanden in plaats van de getroffen schrijf-API's aan te roepen.
- De andere twee dotenv-waarschuwingen verwezen naar les 3.14-manifesten die in de
  verwijderingslaag zijn geschrapt. GitHub meldt waarschuwingen 1602/en 1603 nu als opgelost, nadat de verwijderingen
  de default-branch hebben bereikt; ze zijn niet handmatig afgewezen.

### Ongeldige zelfstandige MCP-voorbeelden verwijderen

- De verweesde Rust-clientvermelding verwijderd: de verouderde levenscyclus en het niet-bestaande
  naastgelegen pad zijn vervangen door de uitvoerbare
  [moderne Rust-client](./03-GettingStarted/02-client/solution/rust/README.md).
- De zelfstandige Sampling-code, productopdracht en
  dubbele vergelijking met directe providers uit les 3.14 verwijderd. Sampling blijft verouderd, zelfs
  binnen MRTR; [wat dit heeft vervangen](./03-GettingStarted/14-sampling/README.md)
  linkt naar clients met directe providers, directe generatie en actuele elicitation.
- Bijgewerkte navigatie en lidmaatschap van de voorbeeldsuite. De integriteit van vervolgverzoeken,
  vervaltermijn, binding aan de aanroeper/en replaycontroles blijven in een
  testfixture die alleen voor elicitation wordt gebruikt; er is geen verouderde Sampling-payload nodig.
- De [les over wat er is gewijzigd](./01-CoreConcepts/mcp-2026-07-28.md),
  lessen over expliciete context en directe generatie in module 05, en historische
  vermeldingen hieronder zijn behouden. Er zijn geen SDK-versies gewijzigd en er is geen nieuw lesvoorbeeld toegevoegd.
- De vertaalbestanden zijn niet bewerkt. Exacte verwijderingen, vervangende links,
  validatiebeperkingen en bronnen voor het opnieuw genereren zijn vastgelegd in het
  [migratielogboek](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Audit van MCP-voorbeeldmigratie, 2026-07-28

Een audit van elk voorbeeld aan de hand van de [MCP-specificatie van 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
toonde aan dat de repository al de beoogde SDK's gebruikte, waardoor de migratie beperkt is. De
volledige inventaris en uitkomsten staan in
[het werkdocument/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Database-labsserver (`11-MCPServerHandsOnLabs/solution`)** gebruikt niet langer
  de verouderde protocolregistratiehelper van de SDK. De rapportagetool schrijft een opgeschoond
  aantal rijen naar stderr via de Python- `logging` module, omdat de Logging-
  functionaliteit is verouderd in 2026-07-28. De wire-tests en de Engelse labtekst
  zijn hierop aangepast; de suite slaagt nu met verouderings-
  waarschuwingen als fouten.
- **TypeScript-stdio-server (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  de pakketbeschrijving noemt nu specificatie 2026-07-28 in plaats van 2025-11-25.
  De code gebruikte al het moderne `serveStdio` ingangspunt.
- Er zijn geen SDK-versies gewijzigd; de bestaande vastgepinde versies komen al overeen met de huidige doelen.

## 3 december 2026

Vermeldingen voor deze datum staan van nieuw naar oud.

### Dekking van Microsoft Foundry Toolbox (fasen 1–3)

Samengevoegd op 3 december 2026 als drie opeenvolgende PR's:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (fase 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (fase 2) en
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (fase 3),
waarbij elke fase voortbouwt op de vorige.

- **Uitleg over Foundry Toolkit, Toolbox en de MCP-bridge** in les 3.7 en
  les 5.13. Er zijn onderling gelinkte verklarende woordenlijstitems toegevoegd voor Foundry Toolkit, Foundry
  Toolbox en MCP-bridge, waardoor de
  [verklarende woordenlijst](./00-Introduction/glossary.md) nu 45 termen bevat (#1335).
- **Optionele les 3.16 toegevoegd,
  [Wat is Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  aangemerkt als *Optioneel – cloud vereist*. De les toont de tools van een toolbox met MCP
  Inspector en een Python-client, legt uit dat `require_approval=always`
  een aanroep bij het eindpunt niet wordt geblokkeerd, en bevat stappen voor opschoning. Offline
  tests staan in `03-GettingStarted/tests/python/test_toolbox.py`; live uitvoeringen
  met een echte toolbox zijn niet uitgevoerd (#1336).
- **Optionele les 5.18 toegevoegd,
  [Gehoste agent met Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  aangemerkt als *Optioneel – cloud vereist*, met alleen Python- en .NET-voorbeelden. Een
  aanroeper vraagt de gebruiker om toestemming voordat een tool wordt gebruikt waarvoor goedkeuring nodig is, en weigert de aanroep als niemand kan
  reageren. De les behandelt ook versiepinnen, het zoeken naar tools en
  aanmelden namens de gebruiker, markeert Preview-functies en bevat
  stappen voor opschoning. Offline goedkeuringstests draaien in CI (met pytest voor Python en een
  .NET-smokerunner); live uitvoeringen met een echte toolbox zijn niet uitgevoerd
  (#1337).
- **Beide lessen zijn vermeld als *Optioneel – cloud vereist*** in de hoofd-README,
  de studiegids en de lesoverzichten van module 03 en module 05. Bij elke vermelding
  staat dat de les betaalde (Azure-resources vereist). Het register voor voorbeeldvalidatie
  (`.github/samples.json`) bevat nu het Python-voorbeeld van les 3.16 en de
  .NET-projecten van les 5.18; Dependabot controleert ook NuGet-pakketten onder
  `05-AdvancedTopics`.
- **Validatie van de hoofdbranch:** Bij `main` commit `8c13e61`is de
  [validatierun voor voorbeelden](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  geslaagd voor alle 31 taken (één selectietaak en 30 taken voor voorbeeldprojecten). Deze
  omvatten de Python-tests van module 03, waaronder die voor les 3.16, en de Python- en .NET-
  taken van les 5.18. De
  [CodeQL-run](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  is geslaagd voor alle zes taalanalyses. De validatieruns voor voorbeelden van de twee eerdere
  merge-commits zijn geannuleerd omdat de workflow een lopende run annuleert
  wanneer er een nieuwere push binnenkomt. De voorbeeldtests draaien offline; geen ervan gebruikte een live
  toolbox, Azure-resources of een geïmplementeerd model.
- De compatibiliteit van Toolbox met MCP `2026-07-28` is niet getest in deze
  cursus. Het trackingissue,
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334), is
  gesloten met de opmerking dat de validatie verder wordt opgevolgd met het Toolbox-
  team. Hier is geen compatibiliteitstestresultaat vastgelegd.
- Engelse bronwijzigingen moeten automatisch opnieuw worden vertaald, waaronder de nieuwe
  les en de README-bestanden van de voorbeelden. Gegenereerde vertalingen en vertaalde afbeeldingen
  zijn niet bewerkt.

### Leertraject voor beginners en huidige status

Samengevoegd in PR's [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
tot en met [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332), één
PR per onderdeel. Dit was grotendeels een documentatiewijziging, maar vier PR's wijzigden ook
code, notebooks of tests (die hieronder worden vermeld).

- **De hoofd-README is opnieuw gericht** op een snelle start, leerdoelen, een leertraject in vijf fasen,
  niveau- en tijdsinschattingen en essentiële voorkennis.
  Informatie over de status voor beheerders is uit de leertekst gehaald en staat nu in dit
  wijzigingslogboek en het [herstelrapport](./REMEDIATION_REPORT.md).
- **Een verklarende woordenlijst** met 42 kernbegrippen toegevoegd in
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) en bijgewerkt
  de [studiegids](./study_guide.md) met leertrajecten, waaronder een
  versnelde route (00, 01, 03.01, 03.02, 03.13 en daarna 02) met tijdsinschattingen.
- **Alle 13 modules herzien (00-12)** voor beginners, met duidelijkere doelen,
  vereisten en vervolgstappen. In de PR van elke module staan de gewijzigde Engelse
  bronnen vermeld.
- **Code en tests naast de lessen aangepast:**
  - Door het model voorgestelde toolaanroepen vereisen nu goedkeuring in de oplossingen voor LLM-clients
    in alle vijf talen; de MCP Apps-les vermeldt de bedieningselementen
    (#1332).
  - De TypeScript-oplossing voor eenvoudige authenticatie verwerkt tokenbestanden in een speciale
    module en bevat tests voor tokens (#1332).
  - Een test voor de Python-rekenmachine toegevoegd
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) en een
    documenttest voor het database-lab
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - Twee notebooks van module 05 herzien (#1323) en het register voor voorbeeldvalidatie bijgewerkt
    en de tests daarvoor (`.github/samples.json`) en de bijbehorende tests (#1332).
- **Validatie van de hoofdbranch:** Bij `main` commit `5fea3b7`is de
  [validatierun voor voorbeelden](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  geslaagd voor alle 29 taken (één selectietaak en 28 taken voor voorbeeldprojecten), en de
  [CodeQL-run](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  is geslaagd voor alle zes taalanalyses. Deze aantallen gelden alleen voor die workflows.
  Ze bewijzen niet dat elk lesfragment werkt en omvatten geen live
  providers, grafische tools of ondersteunende technologie, privacy van tokenbestanden in Windows,
  of de sluiting van beveiligingswaarschuwingen.
- Engelse bronwijzigingen moeten automatisch opnieuw worden vertaald. Sinds 2 december zijn er geen vertaalwijzigingen
  doorgevoerd, waardoor vertaalde versies achter kunnen lopen op deze
  updates. Gegenereerde vertalingen en vertaalde afbeeldingen zijn niet bewerkt.

### Migratie naar MCP 2026-07-28, CI-dekking en afhankelijkheidsupdates

Samengevoegd op 3 december 2026 in PR's
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) tot en met
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **Eersteklas lessen en voorbeelden in modules 00-12 gemigreerd** naar MCP met
  `2026-07-28`stateless verzoeken, `server/discover`metadata van verzoeken,
  `resultType`en de herziene richtlijnen voor autorisatie en beveiliging. Module-
  PR's: [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
  [#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302) (01),
  [#1284](https://github.com/microsoft/mcp-for-beginners/pull/1284) (02),
  [#1289](https://github.com/microsoft/mcp-for-beginners/pull/1289) (03),
  [#1301](https://github.com/microsoft/mcp-for-beginners/pull/1301) (04),
  [#1285](https://github.com/microsoft/mcp-for-beginners/pull/1285) (05),
  [#1296](https://github.com/microsoft/mcp-for-beginners/pull/1296) (06),
  [#1298](https://github.com/microsoft/mcp-for-beginners/pull/1298) (07),
  [#1297](https://github.com/microsoft/mcp-for-beginners/pull/1297) (08),
  [#1286](https://github.com/microsoft/mcp-for-beginners/pull/1286) (09),
  [#1290](https://github.com/microsoft/mcp-for-beginners/pull/1290) (10),
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11), en
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **Verouderde of niet-ondersteunde voorbeelden vervangen** (verzonnen API's, verouderde
  nevenkanalen en niet-onderbouwde statistische en nalevingsclaims) door
  uitvoerbare, actuele voorbeelden.
- **De modulegebonden afhankelijkheidsupdates samengevoegd** voor modules 02, 03, 04 en
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282), en
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277)). De
  volledige migratie van module 04 in #1301 vervangt de minimale update #1282.
- **Validatie van voorbeelden en dekking van updates toegevoegd** in
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281): een
  register van voorbeelden, native validatie op basis van padfilters, manifestdetectie en
  dekking voor Dependabot. Ook toegevoegd is het [herstelrapport](./REMEDIATION_REPORT.md).
  Ontbrekende opdrachten, afsluitcodes die niet nul zijn en lege testdetectie leiden tot een fout in plaats van
  overslaan.
- **De updates van historische documenten samengevoegd** in
  [PR #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **Reguliere afhankelijkheidsupdates samengevoegd:** `@modelcontextprotocol/node` 2.1.0 in
  het CIMD-/DCR-authenticatievoorbeeld (#1304), de Spring Boot-starter-parent 4.2.0 (#1313),
  en pydantic, httpx en python-dotenv (#1314 tot en met #1317).
- Samengevoegde patches bewijzen niet dat GitHub-beveiligingswaarschuwingen zijn gesloten.
  Beheerders moeten de status van waarschuwingen, het scannen op geheimen en de effectieve
  CodeQL-instellingen controleren met geautoriseerde toegang tot het tabblad Security. Details blijven buiten dit
  openbare bestand.

### Historische basislijn en navigatie naar herstelmaatregelen

- Het [auditrapport](./AUDIT_REPORT.md) aangemerkt als een historische basislijn van 2 december
  zonder de oorspronkelijke aantallen of resultaten van voorbeelden te herschrijven.
- Gekoppeld naar het [herstelrapport](./REMEDIATION_REPORT.md) voor latere
  wijzigingen, de huidige verificatiedekking en resterende belemmeringen. Dit
  begeleidende document is samengevoegd in
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- De verantwoordelijkheden van host, client, server en model verduidelijkt in de hoofd-
  README en de studiegids. SDK-versies alleen tonen niet aan dat aan de specificatie wordt voldaan.
- Een vroege, gepagineerde momentopname van Dependabot-waarschuwingen van 3 december (185
  opgehaalde records, waarvan er één al was verholpen) vastgelegd als historisch, niet als de huidige
  status van waarschuwingen. Openstaande patches betekenen niet dat problemen live zijn opgelost; ontoegankelijke instellingen voor het scannen op geheimen
  en beveiliging blijven ongeverifieerd.

## 2 december 2026

### Validatie-audit en verduidelijkingen van het protocol

- Een gedateerd [auditrapport](./AUDIT_REPORT.md) toegevoegd met een basislijn op basis van officiële bronnen, een
  inventaris van voorbeelden, waargenomen opdrachtresultaten, hiaten in de dekking en
  geprioriteerd vervolgwerk. Dit is een gedeeltelijke audit, geen beveiligingsverklaring
  of claim dat elk voorbeeld werkt.
- Het `2026-07-28` MRTR-voorbeeld, vereiste resultaat- en cachevelden,
  verwijderingen van transport, vereisten voor ontdekking en controles van de uitgever in autorisatieantwoorden
  gecorrigeerd. Integriteitsbescherming en binding aan de aanroeper voor teruggestuurde status verduidelijkt.
- Bewust behouden voorbeelden van verouderde SDK's onderscheiden van de beschikbaarheid van actuele SDK's
  en de labels Tasks en SSE in de studiegids gecorrigeerd.
- Afzonderlijke fixes voor afhankelijkheden en rekenmachines op moduleniveau voorbereid; de
  verificatie- en samenvoegstatus zijn vastgelegd in het auditrapport en, voor de
  latere migratie, het [remediatierapport](./REMEDIATION_REPORT.md).
- Ook samengevoegd op 2 december: de Python-client volgt nu de paginering van de toolcatalogus
  onjuiste links naar Advanced Security-resources zijn hersteld ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  zijn hersteld
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), Python-
  voorbeelden zijn afgestemd op ondersteunde MCP SDK-versies
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), en
  routinematige updates van afhankelijkheden zijn doorgevoerd (#1257 tot en met #1269 en #1273 tot en met
  #1276).
- Engelse bronwijzigingen moeten automatisch opnieuw worden vertaald. Gegenereerde vertalingen
  en vertaalde afbeeldingen zijn niet bewerkt.

## 9 september 2026

### MCP-afstemming op de definitieve specificatie van 2026-07-28

Het Engelse curriculum bijgewerkt van richtlijnen voor releasekandidaten en `2025-11-25`
basisrichtlijnen naar de definitieve MCP- `2026-07-28` specificatie.

- **Bijgewerkt**: Verwijzingen naar de huidige versie, links naar de specificatie, richtlijnen voor staatloze
  aanvragen, `server/discover`Streamable HTTP-headers en de levenscyclus van de Tasks
  extensie in 38 Engelstalige documentatiebestanden.
- **Gecorrigeerd**: Elicitation gebruikt nu `elicitation/create`Sampling gebruikt
  `sampling/createMessage`en `InputRequiredResult.resultType` gebruikt
  `"input_required"`.
- **Vervangen**: De onjuiste les over gespreksstatus in Root Context door een
  protocolgetrouwe les over Roots, met informatie over bestandssysteemsuggesties, de
  huidige workflow met meerdere heen-en-terugrondes, beveiligingsgrenzen en migratieopties.
- **Verduidelijkt**: Roots, Sampling, Logging en Dynamic Client Registration zijn
  verouderd in `2026-07-28`, met hun aanbevolen vervangingen en de vroegst mogelijke
  verwijderdatum.
- **Aangemerkt**: Voorbeelden die nog afhankelijk zijn van MCP `2025-11-25`, HTTP+SSE,
  initialisatiehandshakes of protocolsessies zijn behouden als voorbeelden voor
  verouderde compatibiliteit, in plaats van ze als actuele implementaties te presenteren.
- **Beveiligingsrichtlijnen**: De zelfstandige beveiligingshandleidingen bijgewerkt zodat ze gebruikmaken van
  autorisatie per aanvraag en expliciete handles voor applicatiestatus in plaats van
  verwijderde protocolsessie-ID's. Client ID Metadata Documents zijn nu de
  voorkeursmethode voor registratie; DCR is alleen als compatibiliteitsoptie beschreven.
- **Ondersteunend materiaal**: De studiegids, checklist voor bijdragers,
  casestudy van Publora en casestudy van APIM bijgewerkt. De APIM-uitleg beveelt nu het
  huidige Streamable HTTP- `/mcp` eindpunt aan in plaats van het verouderde `/sse`.
- **Canonieke links**: Verouderde en concept-URL's voor specificaties vervangen in de Engelse
  bron-Markdown door versiegebonden `2026-07-28` links, met behoud van expliciete
  links naar verouderde versies waar een voorbeeld aan oudere tooling gebonden blijft.
- **Stabiele bestandsnamen**: De handleiding voor de definitieve specificatie en twee beveiligingshandleidingen hernoemd om de achtervoegsels voor releasekandidaten en jaartallen te verwijderen, en vervolgens alle Engelse
  hyperlinks bijgewerkt naar hun stabiele paden.
  Nieuwe autorisatievoorbeeld
- **Nieuw autorisatievoorbeeld**: Een getest
  [TypeScript MCP- `2026-07-28` resourceserver](./02-Security/samples/cimd-dcr-auth/README.md)
  toegevoegd die de voorkeursmethode Client ID Metadata Documents vergelijkt met de verouderde terugvaloptie Dynamic
  Client Registration. Het voorbeeld omvat RFC 9728-discovery, JWKS-
  validatie, scopes per tool, twaalf tests en een configuratiehandleiding voor Auth0.
- **Vertaalbereik**: Alleen Engelse bronbestanden zijn bewerkt; gegenereerde
  vertalingen en vertaalde afbeeldingen blijven ongewijzigd, aangezien deze automatisch worden vertaald.

## 29 juli 2026

### Nieuwe begeleidende les bij module 08: Reliability Sidecars en veilige nieuwe pogingen

Een leveranciersneutrale begeleidende les toegevoegd voor MCP-tools die echte effecten
veroorzaken, afgestemd op de definitieve `2026-07-28` specificatie.

- **Nieuw**: De [begeleidende les over reliability sidecars][reliability-sidecar]
  gebruikt één verhaal over een ondersteuningsticket, twee Mermaid-diagrammen en een beslisproces voor nieuwe pogingen
  om stabiele bewerkingssleutels, atomische toelating van duplicaten,
  reconciliatie, bewijsmateriaal en de grenzen van de Tasks-extensie uit te leggen.
- **Nieuw**: Een Python- en SQLite-oefening met standaardbibliotheken en foutinjectie
  gebruikt afzonderlijke bewerkings- en ticketopslag om een verloren antwoord te demonstreren
  nadat een extern effect is vastgelegd. Zes deterministische tests behandelen naïeve
  duplicatie, beveiligd herstel na herstart, conflicten in payloads, gecachte resultaten,
  actieve claims en gelijktijdige toelating van duplicaten.
- **Bijgewerkt**: Module 08 bevat nu een link naar de begeleidende les, identificeert het
  definitieve `2026-07-28` model voor staatloze aanvragen, maakt onderscheid tussen waarneembaarheid via OpenTelemetry
  en de verouderde MCP-functie voor logging, en beperkt het generieke voorbeeld voor nieuwe pogingen
  tot alleen-lezenbewerkingen.
- **Optioneel**: De les koppelt de overdraagbare concepten aan één getagde community-
  implementatie, zonder de gehoste service of een netwerkoproep onderdeel te maken van
  de oefening.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2 juli 2026

### Nieuwe les: de MCP-specificatie-releasekandidaat van 2026-07-28

Behandelt de aanstaande `2026-07-28` releasekandidaat van de MCP-specificatie (aangekondigd op 21 mei 2026; definitieve release gepland voor 28 juli 2026), samengevat op basis van de [officiële aankondigingsblogpost](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). De basis van het curriculum blijft **MCP-specificatie 2025-11-25** totdat de nieuwe versie verschijnt; daarom wordt dit gepresenteerd als vooruitblikkende richtlijn en niet als een herziening van bestaande lessen.

- **Nieuw**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — een volledige les over de staatloze protocolkern (verwijdering van de `initialize` handshake en `Mcp-Session-Id`), de nieuwe `Mcp-Method`/`Mcp-Name` routeringsheaders, `ttlMs`/`cacheScope` cachingmetadata, W3C Trace Context in `_meta`, het formele Extensions-framework (MCP Apps en de nieuwe Tasks-extensie), zes SEP's voor aangescherpte autorisatie, de veroudering van Roots/Sampling/Logging en de overstap naar volledige ondersteuning voor JSON Schema 2020-12 in toolschema's.
- **Bijgewerkt** met vooruitblikkende verwijzingen naar de nieuwe les:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): opmerking over protocolversie, secties over Sampling/Roots/Logging/Tasks en "Wat nu?"
  - [02-Security/README.md](./02-Security/README.md): toelichting over aangescherpte autorisatie
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): toelichting over staatloos transport
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): toelichting over veroudering van Sampling
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): toelichting over veroudering van Logging en de Tasks-extensie
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): toelichting over staatloze/sessieroutering
  - [README.md](./README.md): opmerking "Vooruitblik" in de sectie over de specificatie en een nieuwe `1.1` vermelding in de tabel met curriculummodules
  - [study_guide.md](./study_guide.md): vooruitblikkend opsommingsteken onder het overzicht van Core Concepts en een gedateerde aanvulling
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): toelichting over de `mcp-session-id` transportkaart vóór het model voor staatloze aanvragen
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): toelichting bij het moduleoverzicht over Root Contexts/veroudering van Sampling en de Tasks-extensie
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): toelichting over aangescherpte autorisatie

## 24 juni 2026

### Nieuwe les: MCP gebruiken in de Copilot-app

- [sectie Tooling](./12-tooling/README.md) Sectie Tooling toegevoegd.
- [MCP in de Copilot-app](./12-tooling/01-copilot-app/README.md)

## 16 juni 2026

### Afstemming op de MCP-specificatie en validatie van voorbeelden

Het curriculum gevalideerd aan de hand van de actuele **MCP-specificatie 2025-11-25** en de nieuwste officiële SDK's, vervolgens de resterende verouderde verwijzingen naar specificaties gecorrigeerd en bevestigd dat de kernvoorbeelden nog steeds worden gebouwd en uitgevoerd.

#### Correcties van specificieversies (2025-06-18 / 2025-03-26 → 2025-11-25)

Engelstalige inhoud bijgewerkt waar nog werd beweerd dat een oudere specificatierevisie de *actuele/nieuwste* standaard was, en links omgeleid naar de canonieke `modelcontextprotocol.io` specificatiepaden:
- **05-AdvancedTopics/mcp-security/README.md**: De banner "Huidige standaard", introductie, kop over kernprincipes van beveiliging, kop over verplichte vereisten, sectie over Microsoft Entra ID, links onder Referenties en bronnen en afsluitende beveiligingsmelding bijgewerkt (8 verwijzingen) naar 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: De link naar de specificatie bij Aanvullende bronnen en de banner "Huidige standaard" bijgewerkt naar 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: De verouderde `2025-03-26` link naar security-and-trust vervangen door de actuele pagina met best practices voor beveiliging van 2025-11-25
- **03-GettingStarted/14-sampling/README.md**: De link naar de officiële Sampling-documentatie bijgewerkt naar 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: De verwijzing in de tegenwoordige tijd naar de "huidige MCP-specificatie" en de link naar de specificatie bij Aanvullende bronnen bijgewerkt naar 2025-11-25 (historische opmerkingen over de veroudering van SSE intact gelaten voor de nauwkeurigheid)

#### Voorbeeldvalidatie met actuele SDK's

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` opgelost `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` geslaagd zonder typefouten — bestaande `McpServer`/`StdioServerTransport` API's blijven geldig
- **Python (03-GettingStarted/01-first-server/solution/python)**: Gevalideerd in een geïsoleerde `.venv` met `mcp[cli]` (1.27.2); `py_compile` geslaagd en `FastMCP.list_tools()` gaf correct de `add` en `subtract` tools terug
- Bevestigd dat alle voorbeeldversies `@modelcontextprotocol/sdk` bereiken (`>=1.26.0` / `^1.26.0` / `^1.27.0`) zonder problemen worden opgelost naar de actuele `1.29.0` zonder ingrijpende API-wijzigingen

#### Afstemming van vastgezette afhankelijkheidsversies (resterende versieverschillen wegwerken)

Verouderde SDK-versies bijgewerkt zodat elk voorbeeld de actuele MCP-release gebruikt, overeenkomstig de conventie voor de hele repository:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Bijgewerkt `@modelcontextprotocol/sdk` van `^1.8.0` → `>=1.26.0` en de verouderde `"updated for MCP 2025-06-18"` pakketbeschrijving bijgewerkt naar `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** en **lab4/code/github_mcp_server/pyproject.toml**: De exacte vastgezette versie bijgewerkt `mcp==1.23.0` → `mcp>=1.26.0`; beide `uv.lock` bestanden opnieuw gegenereerd (`uv lock`) zodat de lockbestanden worden opgelost naar de actuele `mcp 1.27.2` en synchroon blijven met de manifesten

#### Analyse van hiaten in het curriculum — dekking van functies in de nieuwste specificatie

Gecontroleerd of het curriculum alle primitieven behandelt die zijn geïntroduceerd/en uitgebreid in MCP 2025-11-25; er zijn dus geen hiaten in de inhoud:
- **Sampling**: Les 03-GettingStarted/14-sampling en 05-AdvancedTopics/mcp-sampling
- **Elicitation (inclusief URL-modus)**: Gedocumenteerd in 01-CoreConcepts en 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Gedocumenteerd in 00-Introduction, 01-CoreConcepts en 05-AdvancedTopics/mcp-root-contexts
- **Tasks (experimentele, langlopende bewerkingen)**: Gedocumenteerd in 01-CoreConcepts en 05-AdvancedTopics/mcp-protocol-features
- **Toolannotaties** (`readOnlyHint` / `destructiveHint`): Gedocumenteerd in 01-CoreConcepts en 05-AdvancedTopics/mcp-protocol-features

### Aanscherping van beveiliging en herstel van kwetsbaarheden in afhankelijkheden

Een volledige beveiligingscontrole uitgevoerd van alle manifesten van afhankelijkheden en de voorbeeldbroncode, waarna alle gemelde npm-beveiligingsadviezen en één bevinding op codeniveau zijn verholpen. Na herstel `npm audit` rapporteren de **0 kwetsbaarheden** in elke gecontroleerde map.

#### Kwetsbaarheden in npm-afhankelijkheden (transitieve) — Opgelost

Alle 15 vastgelegde `package-lock.json` bestanden gecontroleerd. De kwetsbaarheden waren beperkt tot transitieve afhankelijkheden die werden opgehaald door de ontwikkeltool MCP Inspector, de OpenAI-client en de MCP SDK; ze zijn nu allemaal opgelost zonder de voorbeelden te breken:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** en **lab3/code/weather_mcp/inspector**: Bijgewerkt `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), waarmee de meegeleverde `ajv`, `brace-expansion`, `diff`, `path-to-regexp` en `ws` waarschuwingen. Een npm-vermelding toegevoegd die `overrides` de gepatchte `shell-quote@1.8.4` afdwingt om de resterende kritieke waarschuwing in `concurrently`te verhelpen; beide lockfiles opnieuw gegenereerd (nu 0 kwetsbaarheden)
- **03-GettingStarted/samples/typescript**: `npm audit fix` bijgewerkt naar de gepatchte `qs` (gemiddelde) versie
- **03-GettingStarted/samples/javascript**: `npm audit fix` bijgewerkt naar de gepatchte `hono` (gemiddelde) versie
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` bijgewerkt naar de gepatchte `form-data` (hoge) versie
- **03-GettingStarted/11-simple-auth/solution/typescript**: Het ontbrekende `package-lock.json` gegenereerd, zodat het project reproduceerbaar en controleerbaar is (0 kwetsbaarheden)

#### Beveiligingsfix op codeniveau (OWASP A03: Injectie)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Verwijderd `shell=True` uit de `open_in_vscode` tool. De vorige `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` liet toe dat shell-metatekens in een mappad werden geïnterpreteerd door `cmd.exe` (vector voor opdrachtinjectie). Het start nu het opgeloste `Code.exe` rechtstreeks met de map als argument — zonder shell — wat functioneel gelijkwaardig en veilig is

#### Python-afhankelijkheidsaudit

- Alle Python-requirementssets gecontroleerd met `pip-audit`. `05-AdvancedTopics` en `03-GettingStarted/samples/python` gerapporteerd **geen bekende kwetsbaarheden** (hun `mcp` / `httpx` / `pydantic` / `python-dotenv` bereiken komen uit op actuele gepatchte versies)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` markeerde de transitieve afhankelijkheid **`werkzeug` 3.1.1** met drie waarschuwingen voor `safe_join` DoS via Windows-apparaatnamen — `CVE-2025-66221`, `CVE-2026-21860`, en `CVE-2026-27199` (allemaal verholpen in 3.1.6). Een expliciete beveiligingspin toegevoegd `werkzeug>=3.1.6` zodat de gepatchte versie wordt gebruikt; gecontroleerd dat de beperking probleemloos wordt opgelost met de `chainlit` / `mcp` / `semantic-kernel` stack

### Productnaam gewijzigd

Alle lesinhoud bijgewerkt met de nieuwe productnamen van Microsoft:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Discord-communitylink bijgewerkt
- **AGENTS.md**: Discord-serververwijzing bijgewerkt
- **README.md**: Verwijzingen naar het technologie-ecosysteem bijgewerkt
- **study_guide.md**: Verwijzingen naar casestudy's bijgewerkt
- **05-AdvancedTopics/README.md**: Titel en beschrijving van module 5.13 bijgewerkt
- **05-AdvancedTopics/mcp-integration/README.md**: Sectiekop en beschrijving bijgewerkt
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Volledige moduletitel en inhoud bijgewerkt
- **05-AdvancedTopics/mcp-security-entra/README.md**: Kruisverwijzingslink bijgewerkt
- **07-LessonsfromEarlyAdoption/README.md**: Verwijzingen naar casestudy's bijgewerkt
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Kop, badges en mogelijkheden van sectie 9 bijgewerkt
- **08-BestPractices/README.md**: Discord-communitylink bijgewerkt
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Discord-kanaalverwijzing bijgewerkt
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Verwijzing naar modelimplementatie bijgewerkt
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Tabel met AI-services bijgewerkt
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Verwijzingen naar resources bijgewerkt

#### AI Toolkit / AITK → Microsoft Foundry Toolkit-extensie voor VS Code
- **README.md**: Verwijzingen in het hoofdcurriculum bijgewerkt
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Moduletitel, overzicht en alle modulekoppen bijgewerkt
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Titel, leerdoelen, installatie-instructies en resources bijgewerkt
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Titel, leerdoelen, tabel met MCP-hosts en kruisverwijzingen bijgewerkt
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Titel, badges, vereisten en resources bijgewerkt
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Verwijzingen naar Agent Builder en feedbacklink bijgewerkt
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Vereisten en verwijzingen naar extensies bijgewerkt

---

## 11 april 2026

### Nieuwe les, documentatiefixes en bijgewerkte afhankelijkheden

#### Nieuwe curriculuminhoud toegevoegd

**Module 05 - Geavanceerde onderwerpen**
- **Les 5.17: Adversariële redenering met meerdere agents en MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Nieuwe uitgebreide handleiding over het adversariële debatpatroon voor systemen met meerdere agents
  - Mermaid-architectuurdiagram: twee agents → gedeelde MCP-server → debattranscript → beoordelaar → oordeel
  - Gedeelde MCP-toolserver (`web_search` + `run_python`) geïmplementeerd in Python en TypeScript
  - Tegenovergestelde systeemprompts (VOOR / TEGEN / Beoordelaar) met expliciete vereisten voor toolgebruik
  - Debatorchestrator in Python, TypeScript en C# voor het beheren van rondes en routeren van argumenten
  - MCP `ClientSession` koppeling van de orchestrator aan echte toolaanroepen
  - Tabel met gebruiksscenario's (hallucinaties detecteren, dreigingsmodellering, API-ontwerp beoordelen, feiten verifiëren, technologie selecteren)
  - Beveiligingsoverwegingen: uitvoering in een sandbox, validatie van toolaanroepen, snelheidsbeperking, auditregistratie
  - Gestructureerde oefening met drie praktische scenario's (codereview, architectuurbesluit, contentmoderatie)

#### Documentatiefixes

**Module 03 - Aan de slag**
- **05-stdio-server/README.md**: Onvolledig TypeScript-stdio-servervoorbeeld hersteld — ontbrekende transportinstantiatie toegevoegd (`new StdioServerTransport()`) en `server.connect(transport)` aanroep toegevoegd zodat dit overeenkomt met de Python- en .NET-voorbeelden in dezelfde sectie
- **14-sampling/README.md**: Typefout hersteld — gecorrigeerd `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Curriculumupdates

**Hoofd-README.md**
- Vermelding 5.17 toegevoegd (Adversariële redenering met meerdere agents en MCP) aan de curriculumtabel, met een rechtstreekse link naar de nieuwe les

**05-AdvancedTopics/README.md**
- Les 5.17 toegevoegd aan de lessentabel

**study_guide.md**
- Onderwerp Adversariële redenering met meerdere agents toegevoegd aan de mindmap en de beschrijving van Geavanceerde onderwerpen

#### Code- en beveiligingsfixes

**Module 05 - Adversariële agents (`mcp-adversarial-agents`)**
- **Beveiligingsfix — opdrachtinjectie**: Vervangen `execSync` shellinterpolatie door `execFile` + `promisify` in de TypeScript `run_python` tool, waardoor het risico op opdrachtinjectie is weggenomen (Door een LLM beheerde code wordt nu als letterlijk argv-element doorgegeven, zonder shell)
- **MCP-toollus bedrading**: De Python-debatorchestrator bijgewerkt zodat deze `AsyncAnthropic` client (gebruikt in plaats van blokkerende synchrone `Anthropic`), een actieve `ClientSession` rechtstreeks aan elke agentbeurt doorgeeft, tooldefinities ophaalt via `session.list_tools()` bij elke beurt en `tool_use` blokken afhandelt via `session.call_tool()` in een lus totdat het model een definitief tekstantwoord geeft

#### Afhankelijkheden bijgewerkt

- Bijgewerkt `hono` naar 4.12.12 in meerdere pakketten (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Bijgewerkt `@hono/node-server` van 1.19.11 naar 1.19.13 in TypeScript-pakketten
- Bijgewerkt `cryptography` van 46.0.5 naar 46.0.7 in Python-pakketten (labs 3 en 4 van 10-StreamliningAIWorkflows)
- Bijgewerkt `lodash` van 4.17.23 naar 4.18.1 in inspector van 10-StreamliningAIWorkflows

#### Vertalingen

- Vertalingen voor meer dan 48 talen gesynchroniseerd met de nieuwste bronwijzigingen (i18n-update)

---

## 5 februari 2026

### Validatie voor de hele repository en verbeteringen aan de navigatie

#### Nieuwe curriculuminhoud toegevoegd

**Module 03 - Aan de slag**
- **12-mcp-hosts/README.md**: Nieuwe uitgebreide handleiding voor het instellen van MCP-hosts
  - Configuratievoorbeelden voor Claude Desktop, VS Code, Cursor, Cline en Windsurf
  - JSON-configuratiesjablonen voor alle belangrijke hosts
  - Vergelijkingstabel van transporttypen (stdio, SSE/HTTP, WebSocket)
  - Veelvoorkomende verbindingsproblemen oplossen
  - Aanbevolen beveiligingsprocedures voor hostconfiguratie

- **13-mcp-inspector/README.md**: Nieuwe handleiding voor foutopsporing met MCP Inspector
  - Installatiemethoden (npx, globale npm-installatie, vanuit de broncode)
  - Verbinding maken met servers via stdio en HTTP/SSE
  - Workflows voor tools, resources en prompts testen
  - Integratie van MCP Inspector met VS Code
  - Veelvoorkomende foutopsporingsscenario's met oplossingen

**Module 04 - Praktische implementatie**
- **pagination/README.md**: Nieuwe handleiding voor paginering
  - Op cursor gebaseerde pagineringspatronen in Python, TypeScript en Java
  - Paginering aan clientzijde afhandelen
  - Strategieën voor cursorontwerp (ondoorzichtig versus gestructureerd)
  - Aanbevelingen voor prestatieoptimalisatie

**Module 05 - Geavanceerde onderwerpen**
- **mcp-protocol-features/README.md**: Nieuwe diepgaande verkenning van protocolfuncties
  - Implementatie van voortgangsmeldingen
  - Patronen voor het annuleren van verzoeken
  - Resourcesjablonen met URI-patronen
  - Beheer van de serverlevenscyclus
  - Beheer van logniveaus
  - Patronen voor foutafhandeling met JSON-RPC-codes

#### Navigatiefixes (meer dan 24 bestanden bijgewerkt)

**README-bestanden van de hoofdmodules**
 Linkt nu naar zowel de eerste les ALS de volgende module

**Subbestanden van 02-Security**
- Alle vijf aanvullende beveiligingsdocumenten hebben nu navigatie met 'Wat volgt':

**Bestanden van 09-CaseStudy**
- Alle casestudybestanden hebben nu sequentiële navigatie:

**Labs van 10-StreamliningAI**
Sectie 'Wat volgt' toegevoegd aan het overzicht van module 10 en aan module 11

#### Code- en inhoudsfixes

**SDK's en afhankelijkheden bijgewerkt**
Lege openai-versie hersteld naar `^4.95.0`
SDK bijgewerkt van `^1.8.0` naar `>=1.26.0`
mcp-versiepins bijgewerkt naar `>=1.26.0`

**Codefixes**
Ongeldig model hersteld `gpt-4o-mini` naar `gpt-4.1-mini`

**Inhoudsfixes**
Defecte link hersteld `READMEmd` → `README.md`, curriculumkop hersteld `Module 1-3` → `Module 0-3`, hoofdlettergevoelig pad hersteld
Beschadigde dubbele inhoud van casestudy 5 verwijderd

**Verbeteringen voor beginners**
Een goede introductie, leerdoelen en vereisten voor beginners toegevoegd

#### Curriculumupdates

**Hoofd-README.md**
- Vermeldingen 3.12 toegevoegd (MCP-hosts), 3.13 (MCP Inspector), 4.1 (Paginering), 5.16 (Protocolfuncties) aan de curriculumtabel

**README-bestanden van de modules**
Lessen 12 en 13 toegevoegd aan de lessenlijst
Sectie Praktische handleidingen toegevoegd met een link naar paginering
Lessen 5.15 (Aangepast transport) en 5.16 (Protocolfuncties)

**study_guide.md**
- Mindmap bijgewerkt met alle nieuwe onderwerpen: MCP-hosts instellen, MCP Inspector, pagineringsstrategieën, diepgaande verkenning van protocolfuncties

## 28 januari 2026

### Beoordeling van naleving van de MCP-specificatie 2025-11-25

#### Uitbreiding van kernconcepten (01-CoreConcepts/)
- **Nieuw clientprimitief — Roots**: Uitgebreide documentatie toegevoegd over het Roots-clientprimitief, waarmee servers grenzen van bestandssystemen en toegangsrechten kunnen begrijpen
- **Toolannotaties**: Documentatie toegevoegd over annotaties voor toolgedrag (`readOnlyHint`, `destructiveHint`) voor betere beslissingen over de uitvoering van tools
- **Toolaanroepen in Sampling**: Sampling-documentatie bijgewerkt met `tools` en `toolChoice` parameters voor modelgestuurde toolaanroepen tijdens samplingverzoeken
- **URL-modus voor elicitation**: Documentatie toegevoegd over URL-gebaseerde elicitation voor externe webinteracties die door de server worden gestart
- **Taken (Experimenteel)**: Nieuwe sectie toegevoegd waarin de experimentele functie Tasks wordt beschreven voor wrappers voor duurzame uitvoering en het later ophalen van resultaten
- **Ondersteuning voor pictogrammen**: Vermeld dat tools, resources, resourcedefinities en prompts nu pictogrammen als aanvullende metadata kunnen bevatten

#### Documentatie-updates
- **README.md**: Referentie toegevoegd naar versie 2025-11-25 van de MCP-specificatie en uitleg over versiebeheer op basis van datums
- **study_guide.md**: Curriculummap bijgewerkt met Tasks en Tool Annotations in de sectie Kernconcepten; documenttijdstempel bijgewerkt

#### Verificatie van naleving van de specificatie
- **Protocolversie**: Gecontroleerd dat alle verwijzingen in de documentatie verwijzen naar de huidige MCP-specificatie 2025-11-25
- **Afstemming van de architectuur**: Bevestiging van de architectuur met twee lagen (Gegevenslaag + transportlaag) nauwkeurigheid van de documentatie
- **Documentatie van primitieven**: Serverprimitieven gevalideerd (Resources, Prompts, Tools) en clientprimitieven (Sampling, Elicitation, Logging, Roots)
- **Transportmechanismen**: Nauwkeurigheid van de documentatie over STDIO- en Streamable HTTP-transport geverifieerd
- **Beveiligingsrichtlijnen**: Afstemming bevestigd met de huidige documentatie over MCP-beveiligingsaanbevelingen

#### Belangrijke functies van MCP 2025-11-25 in de documentatie
- **OpenID Connect Discovery**: Detectie van de autorisatieserver via OIDC
- **OAuth Client ID Metadata Documents**: Aanbevolen mechanisme voor clientregistratie
- **JSON Schema 2020-12**: Standaarddialect voor MCP-schemadefinities
- **SDK-indelingssysteem**: Vereisten voor ondersteuning en onderhoud van SDK-functies geformaliseerd
- **Governancestructuur**: Working Groups en Interest Groups geformaliseerd binnen MCP-governance

### Grote update van de beveiligingsdocumentatie (02-Security/)

#### Workshop van de MCP Security Summit (Sherpa) integratie
- **Nieuwe praktische trainingsbron**: Uitgebreide integratie toegevoegd met de [Workshop van de MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) in alle beveiligingsdocumentatie
- **Dekking van de expeditieroute**: Het volledige traject van kamp naar kamp beschreven, van Base Camp tot de Summit
- **Afstemming op OWASP**: Alle beveiligingsrichtlijnen zijn nu gekoppeld aan de risico's uit de OWASP MCP Azure Security Guide

#### Integratie van OWASP MCP Top 10
- **Nieuwe sectie**: Tabel met de OWASP MCP Top 10-beveiligingsrisico's en Azure-beperkende maatregelen toegevoegd aan de hoofd-README over beveiliging
- **Risicogebaseerde documentatie**: mcp-security-controls-2025.md bijgewerkt met OWASP MCP-risicoverwijzingen voor elk beveiligingsdomein
- **Referentiearchitectuur**: Verwijzing toegevoegd naar de referentiearchitectuur en implementatiepatronen van de OWASP MCP Azure Security Guide

#### Bijgewerkte beveiligingsbestanden
- **README.md**: Overzicht van de Sherpa Workshop, tabel met de expeditieroute, samenvatting van de OWASP MCP Top 10-risico's en sectie over praktische training toegevoegd
- **mcp-security-controls-2025.md**: Kop bijgewerkt naar februari 2026, OWASP-risicoverwijzingen toegevoegd (MCP01-MCP08), inconsistentie in de specificatieversie verholpen
- **mcp-security-best-practices-2025.md**: Sectie met Sherpa- en OWASP-bronnen toegevoegd, tijdstempel bijgewerkt
- **mcp-best-practices.md**: Sectie met praktische training en links naar Sherpa en OWASP toegevoegd
- **azure-content-safety-implementation.md**: Verwijzing naar OWASP MCP06, afstemming op Sherpa Camp 3 en sectie met aanvullende bronnen toegevoegd

#### Nieuwe bronverwijzingen toegevoegd
- [Workshop van de MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Afzonderlijke OWASP MCP-risicopagina's (MCP01-MCP10)

### Afstemming op MCP-specificatie 2025-11-25 voor het hele curriculum

#### Module 03 - Aan de slag
- **SDK-documentatie**: Go SDK toegevoegd aan de officiële SDK-lijst; alle SDK-verwijzingen bijgewerkt zodat ze overeenkomen met MCP-specificatie 2025-11-25
- **Toelichting op transport**: Beschrijvingen van STDIO- en HTTP Streaming-transport bijgewerkt met expliciete verwijzingen naar de specificatie

#### Module 04 - Praktische implementatie
- **SDK-updates**: Go SDK toegevoegd; SDK-lijst bijgewerkt met verwijzing naar de specificieversie
- **Autorisatiespecificatie**: Link naar de MCP-autorisatiespecificatie bijgewerkt naar de huidige versie van 2025-11-25

#### Module 05 - Geavanceerde onderwerpen
- **Nieuwe functies**: Opmerking toegevoegd over nieuwe functies van MCP-specificatie 2025-11-25 (Tasks, Tool Annotations, URL Mode Elicitation, Roots)
- **Beveiligingsbronnen**: Links naar OWASP MCP Top 10 en de Sherpa-workshop toegevoegd aan de aanvullende referenties

#### Module 06 - Bijdragen van de community
- **SDK-lijst**: Swift- en Rust-SDK's toegevoegd; specificatielink bijgewerkt naar 2025-11-25
- **Specificatieverwijzing**: Link naar de MCP-specificatie bijgewerkt naar de directe specificatie-URL

#### Module 07 - Lessen uit vroege adoptie
- **Bronnen bijgewerkt**: Link naar MCP-specificatie 2025-11-25 en OWASP MCP Top 10 toegevoegd aan aanvullende bronnen

#### Module 08 - Aanbevolen werkwijzen
- **Specificieversie**: Verwijzing naar MCP-specificatie bijgewerkt naar 2025-11-25
- **Beveiligingsbronnen**: OWASP MCP Top 10 en Sherpa-workshop toegevoegd aan aanvullende referenties

#### Module 10 - AI-workflows stroomlijnen
- **Badge bijgewerkt**: MCP-versiebadge gewijzigd van SDK-versie (1.9.3) naar specificatieversie (2025-11-25)
- **Bronverwijzingen**: Link naar MCP-specificatie bijgewerkt; OWASP MCP Top 10 toegevoegd

#### Module 11 - Praktische labs voor MCP-servers
- **Specificatieverwijzing**: Link naar MCP-specificatie bijgewerkt naar versie 2025-11-25
- **Beveiligingsbronnen**: OWASP MCP Top 10 toegevoegd aan officiële bronnen

## 18 december 2025

### Update van beveiligingsdocumentatie - MCP-specificatie 2025-11-25

#### Aanbevolen MCP-beveiligingspraktijken (02-Security/mcp-best-practices.md) - Update van de specificieversie
- **Protocolversie bijgewerkt**: Bijgewerkt zodat wordt verwezen naar de nieuwste MCP-specificatie 2025-11-25 (uitgebracht op 25 november 2025)
  - Alle verwijzingen naar specificieversie bijgewerkt van 2025-06-18 naar 2025-11-25
  - Datumverwijzingen in documenten bijgewerkt van 18 augustus 2025 naar 18 december 2025
  - Gecontroleerd dat alle URL's van de specificatie naar de actuele documentatie verwijzen
- **Inhoudsvalidatie**: Uitgebreide validatie van aanbevolen beveiligingspraktijken aan de hand van de nieuwste standaarden
  - **Microsoft-beveiligingsoplossingen**: Actuele terminologie en links voor Prompt Shields gecontroleerd (voorheen "Jailbreak-risicodetectie"), Azure Content Safety, Microsoft Entra ID en Azure Key Vault
  - **OAuth 2.1-beveiliging**: Afstemming bevestigd met de nieuwste aanbevolen OAuth-beveiligingspraktijken
  - **OWASP-standaarden**: Gevalideerd dat verwijzingen naar OWASP Top 10 for LLMs nog actueel zijn
  - **Azure-services**: Alle links naar Microsoft Azure-documentatie en aanbevolen werkwijzen geverifieerd
- **Afstemming op standaarden**: Bevestigd dat alle genoemde beveiligingsstandaarden actueel zijn
  - NIST AI Risk Management Framework
  - ISO 27001:2022
  - Aanbevolen beveiligingspraktijken voor OAuth 2.1
  - Azure-beveiligings- en complianceframeworks
- **Implementatiebronnen**: Alle links en bronnen van implementatiehandleidingen gevalideerd
  - Verificatiepatronen voor Azure API Management
  - Integratiehandleidingen voor Microsoft Entra ID
  - Geheimenbeheer met Azure Key Vault
  - DevSecOps-pipelines en bewakingsoplossingen

### Kwaliteitsborging van documentatie
- **Naleving van de specificatie**: Ervoor gezorgd dat aan alle verplichte MCP-beveiligingsvereisten (MOET/MAG NIET) wordt voldaan conform de nieuwste specificatie
- **Actualiteit van bronnen**: Alle externe links naar Microsoft-documentatie, beveiligingsstandaarden en implementatiehandleidingen geverifieerd
- **Dekking van aanbevolen werkwijzen**: Uitgebreide dekking bevestigd van verificatie, autorisatie, AI-specifieke dreigingen, beveiliging van de toeleveringsketen en patronen voor ondernemingen

## 6 oktober 2025

### Uitbreiding van de sectie Aan de slag – Geavanceerd servergebruik en eenvoudige verificatie

#### Geavanceerd servergebruik (03-GettingStarted/10-advanced)
- **Nieuw hoofdstuk toegevoegd**: Een uitgebreide handleiding voor geavanceerd gebruik van MCP-servers geïntroduceerd, met zowel reguliere serverarchitecturen als architecturen op laag niveau.
  - **Reguliere server versus server op laag niveau**: Gedetailleerde vergelijking en codevoorbeelden in Python en TypeScript voor beide benaderingen.
  - **Ontwerp op basis van handlers**: Uitleg over beheer van tools op basis van handlers/resources/en prompts voor schaalbare, flexibele serverimplementaties.
  - **Praktische patronen**: Praktijksituaties waarin serverpatronen op laag niveau nuttig zijn voor geavanceerde functies en architectuur.

#### Eenvoudige verificatie (03-GettingStarted/11-simple-auth)
- **Nieuw hoofdstuk toegevoegd**: Stapsgewijze handleiding voor het implementeren van eenvoudige verificatie in MCP-servers.
  - **Verificatieconcepten**: Duidelijke uitleg over het verschil tussen verificatie en autorisatie en over het verwerken van inloggegevens.
  - **Implementatie van basisverificatie**: Op middleware gebaseerde verificatiepatronen in Python (Starlette) en TypeScript (Express), met codevoorbeelden.
  - **Doorgroeien naar geavanceerde beveiliging**: Richtlijnen om te beginnen met eenvoudige verificatie en door te groeien naar OAuth 2.1 en RBAC, met verwijzingen naar geavanceerde beveiligingsmodules.

Deze toevoegingen bieden praktische, direct toepasbare richtlijnen voor het bouwen van robuustere, veiligere en flexibelere MCP-serverimplementaties. Zo slaan ze een brug tussen basisconcepten en geavanceerde patronen voor productieomgevingen.

## 29 september 2025

### Praktische labs voor database-integratie in MCP-servers - Uitgebreid leertraject met oefeningen

#### 11-MCPServerHandsOnLabs - Nieuw, compleet curriculum voor database-integratie
- **Compleet leertraject met 13 labs**: Uitgebreid praktisch curriculum toegevoegd voor het bouwen van productierijpe MCP-servers met PostgreSQL-database-integratie
  - **Implementatie uit de praktijk**: Praktijksituatie voor Zava Retail-analyses, met patronen voor ondernemingen
  - **Gestructureerde leerprogressie**:
    - **Labs 00-03: Basisbeginselen** - Introductie, kernarchitectuur, beveiliging en multi-tenancy, omgevingsinstellingen
    - **Labs 04-06: De MCP-server bouwen** - Databaseontwerp en schema, implementatie van MCP-server, toolontwikkeling  
    - **Labs 07-09: Geavanceerde functies** - Integratie van semantisch zoeken, testen en fouten opsporen, VS Code-integratie
    - **Labs 10-12: Productie en aanbevolen werkwijzen** - Implementatiestrategieën, bewaking en observeerbaarheid, aanbevolen werkwijzen en optimalisatie
  - **Technologieën voor ondernemingen**: FastMCP-framework, PostgreSQL met pgvector, Azure OpenAI-embeddings, Azure Container Apps, Application Insights
  - **Geavanceerde functies**: Beveiliging op rijniveau (RLS), semantisch zoeken, toegang tot gegevens door meerdere tenants, vector-embeddings, realtimebewaking

#### Standaardisering van terminologie - modules omgezet naar labs
- **Uitgebreide documentatie-update**: Alle README-bestanden in 11-MCPServerHandsOnLabs systematisch bijgewerkt zodat overal de term "Lab" in plaats van "Module" wordt gebruikt
  - **Sectiekoppen**: "What This Module Covers" in alle 13 labs gewijzigd in "What This Lab Covers"
  - **Inhoudsbeschrijvingen**: "This module provides..." overal in de documentatie gewijzigd in "This lab provides..."
  - **Leerdoelen**: "By the end of this module..." gewijzigd in "By the end of this lab..." 
  - **Navigatielinks**: Alle verwijzingen "Module XX:" in kruisverwijzingen en navigatie gewijzigd in "Lab XX:"
  - **Voortgang bijhouden**: "After completing this module..." gewijzigd in "After completing this lab..."
  - **Technische verwijzingen behouden**: Verwijzingen naar Python-modules in configuratiebestanden behouden (bijv. `"module": "mcp_server.main"`)

#### Studiegids verbeterd (study_guide.md)
- **Visuele curriculummap**: Nieuwe sectie "11. Labs voor database-integratie" toegevoegd met een uitgebreide visualisatie van de labstructuur
- **Repositorystructuur**: Uitgebreid van tien naar elf hoofdsecties, met een gedetailleerde beschrijving van 11-MCPServerHandsOnLabs
- **Richtlijnen voor het leertraject**: Navigatie-instructies uitgebreid voor de secties 00-11
- **Technologiedekking**: Details toegevoegd over FastMCP, PostgreSQL en de integratie van Azure-services
- **Leerresultaten**: Nadruk gelegd op productierijpe serverontwikkeling, patronen voor database-integratie en beveiliging voor ondernemingen

#### Structuur van de hoofd-README verbeterd
- **Terminologie op basis van labs**: README.md in 11-MCPServerHandsOnLabs bijgewerkt zodat overal consequent de structuur "Lab" wordt gebruikt
- **Organisatie van het leertraject**: Duidelijke voortgang van basisconcepten via geavanceerde implementatie naar implementatie in productie
- **Focus op toepassingen uit de praktijk**: Nadruk op praktisch, ervaringsgericht leren met patronen en technologieën voor ondernemingen

### Verbeteringen in documentatiekwaliteit en consistentie
- **Nadruk op praktisch leren**: Praktische aanpak op basis van labs in de hele documentatie versterkt
- **Focus op patronen voor ondernemingen**: Productierijpe implementaties en beveiligingsoverwegingen voor ondernemingen benadrukt
- **Technologie-integratie**: Uitgebreide dekking van moderne Azure-services en integratiepatronen voor AI
- **Leerprogressie**: Duidelijk, gestructureerd traject van basisconcepten naar implementatie in productie

## 26 september 2025

### Casestudy's uitgebreid - Integratie met het GitHub MCP Registry

#### Casestudy's (09-CaseStudy/) - Focus op ecosysteemontwikkeling
- **README.md**: Aanzienlijk uitgebreid met een uitgebreide casestudy over het GitHub MCP Registry
  - **Casestudy over het GitHub MCP Registry**: Nieuwe, uitgebreide casestudy over de lancering van GitHubs MCP Registry in september 2025
    - **Probleemanalyse**: Gedetailleerde analyse van de uitdagingen bij het opsporen en implementeren van gefragmenteerde MCP-servers
    - **Oplossingsarchitectuur**: De gecentraliseerde registry-aanpak van GitHub, met installatie met één klik in VS Code
    - **Zakelijke impact**: Meetbare verbeteringen in het inwerken van ontwikkelaars en hun productiviteit
    - **Strategische waarde**: Focus op modulaire implementatie van agents en interoperabiliteit tussen tools
    - **Ecosysteemontwikkeling**: Positionering als fundamenteel platform voor agentische integratie
  - **Structuur van casestudy's verbeterd**: Alle zeven casestudy's bijgewerkt met consistente opmaak en uitgebreide beschrijvingen
    - Azure AI Travel Agents: nadruk op orkestratie van meerdere agents
    - Azure DevOps-integratie: focus op workflowautomatisering
    - Realtime ophalen van documentatie: implementatie van Python-consoleclient
    - Interactieve generator voor studieplannen: conversationele webapp met Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Uitgebreide conclusie**: Herschreven conclusiesectie met zeven casestudy's die meerdere dimensies van MCP-implementatie bestrijken
    - Enterprise-integratie, orkestratie van meerdere agents, productiviteit van ontwikkelaars
    - Categorisering van ecosysteemontwikkeling en educatieve toepassingen
    - Verbeterde inzichten in architectuurpatronen, implementatiestrategieën en best practices
    - Nadruk op MCP als volwassen, productieklaar protocol

#### Updates van de studiegids (study_guide.md)
- **Visuele curriculumkaart**: Mindmap bijgewerkt om GitHub MCP Registry toe te voegen aan de sectie Casestudy's
- **Beschrijving van casestudy's**: Uitgebreid van algemene beschrijvingen naar gedetailleerde uitsplitsingen van zeven uitgebreide casestudy's
- **Repositorystructuur**: Sectie 10 bijgewerkt met uitgebreide casestudy's en specifieke implementatiedetails
- **Integratie van changelog**: Vermelding van 26 september 2025 toegevoegd om de toevoeging van GitHub MCP Registry en verbeteringen aan casestudy's vast te leggen
- **Datumupdates**: Tijdstempel in de voettekst bijgewerkt naar de meest recente revisie (26 september 2025)

### Verbeteringen van de documentatiekwaliteit
- **Consistentieverbetering**: Opmaak en structuur van casestudy's gestandaardiseerd voor alle zeven voorbeelden
- **Uitgebreide dekking**: Casestudy's bestrijken nu scenario's rond enterprise, productiviteit van ontwikkelaars en ecosysteemontwikkeling
- **Strategische positionering**: Meer nadruk op MCP als fundamenteel platform voor de implementatie van agentische systemen
- **Integratie van bronnen**: Aanvullende bronnen bijgewerkt met een link naar GitHub MCP Registry

## 15 september 2025

### Uitbreiding van geavanceerde onderwerpen - aangepaste transporten en context engineering

#### Aangepaste MCP-transporten (05-AdvancedTopics/mcp-transport/) - Nieuwe handleiding voor geavanceerde implementatie
- **README.md**: Volledige implementatiehandleiding voor aangepaste MCP-transportmechanismen
  - **Azure Event Grid-transport**: Uitgebreide serverless, gebeurtenisgestuurde transportimplementatie
    - C#, TypeScript- en Python-voorbeelden met Azure Functions-integratie
    - Gebeurtenisgestuurde architectuurpatronen voor schaalbare MCP-oplossingen
    - Webhook-ontvangers en pushgebaseerde berichtverwerking
  - **Azure Event Hubs-transport**: Transportimplementatie voor streaming met hoge doorvoer
    - Realtime streamingmogelijkheden voor scenario's met lage latentie
    - Partitioneringsstrategieën en beheer van controlepunten
    - Berichten bundelen en prestaties optimaliseren
  - **Enterprise-integratiepatronen**: Productiegerichte architectuurvoorbeelden
    - Gedistribueerde MCP-verwerking over meerdere Azure Functions
    - Hybride transportarchitecturen waarin meerdere transporttypen worden gecombineerd
    - Berichtduurzaamheid, betrouwbaarheid en strategieën voor foutafhandeling
  - **Beveiliging en monitoring**: Integratie met Azure Key Vault en patronen voor waarneembaarheid
    - Verificatie met beheerde identiteiten en toegang met minimale bevoegdheden
    - Application Insights-telemetrie en prestatiemonitoring
    - Patronen voor circuitbreakers en fouttolerantie
  - **Testframeworks**: Uitgebreide teststrategieën voor aangepaste transporten
    - Unittests met testdubbels en mockingframeworks
    - Integratietests met Azure Test Containers
    - Aandachtspunten voor prestatie- en belastingtests

#### Context engineering (05-AdvancedTopics/mcp-contextengineering/) - Opkomend AI-vakgebied
- **README.md**: Uitgebreide verkenning van context engineering als opkomend vakgebied
  - **Kernprincipes**: Volledig context delen, bewustzijn van actiebeslissingen en beheer van het contextvenster
  - **Afstemming op het MCP-protocol**: Hoe het MCP-ontwerp uitdagingen van context engineering aanpakt
    - Beperkingen van contextvensters en strategieën voor geleidelijk laden
    - Relevantie bepalen en context dynamisch ophalen
    - Multimodale contextverwerking en beveiligingsoverwegingen
  - **Implementatiebenaderingen**: Architecturen met één thread versus meerdere agents
    - Technieken voor het opdelen en prioriteren van context
    - Strategieën voor geleidelijk laden en comprimeren van context
    - Gelaagde contextbenaderingen en optimalisatie van ophalen
  - **Meetkader**: Opkomende meetwaarden voor het evalueren van de effectiviteit van context
    - Efficiëntie van invoer, prestaties, kwaliteit en gebruikerservaring
    - Experimentele benaderingen voor contextoptimalisatie
    - Methoden voor faalanalyse en verbetering

#### Updates van curriculum-navigatie (README.md)
- **Verbeterde modulestructuur**: Curriculumtabel bijgewerkt met nieuwe geavanceerde onderwerpen
  - Context engineering toegevoegd (5.14) en aangepaste transporten (5.15) vermeldingen
  - Consistente opmaak en navigatielinks voor alle modules
  - Beschrijvingen bijgewerkt zodat ze de huidige inhoudsomvang weerspiegelen

### Verbeteringen van de directorystructuur
- **Standaardisering van naamgeving**: "mcp transport" hernoemd naar "mcp-transport" voor consistentie met andere mappen voor geavanceerde onderwerpen
- **Inhoudsordening**: Alle mappen in 05-AdvancedTopics volgen nu een consistent naamgevingspatroon (mcp-[topic])

### Verbeteringen van de documentatiekwaliteit
- **Afstemming op de MCP-specificatie**: In alle nieuwe inhoud wordt verwezen naar de huidige MCP Specification 2025-06-18
- **Voorbeelden in meerdere programmeertalen**: Uitgebreide codevoorbeelden in C#, TypeScript en Python
- **Enterprise-focus**: Doorlopend productieklare patronen en integratie met de Azure-cloud
- **Visuele documentatie**: Mermaid-diagrammen voor visualisatie van architectuur en stromen

## 18 augustus 2025

### Uitgebreide documentatie-update - MCP 2025-06-18-standaarden

#### Best practices voor MCP-beveiliging (02-Security/) - Volledig gemoderniseerd
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Volledig herschreven en afgestemd op MCP Specification 2025-06-18
  - **Verplichte vereisten**: Expliciete MUST-vereisten toegevoegd/MUST NOT-vereisten uit de officiële specificatie met duidelijke visuele aanduidingen toegevoegd
  - **12 kernpraktijken voor beveiliging**: Herzien van een lijst met 15 punten naar uitgebreide beveiligingsdomeinen
    - Tokenbeveiliging en verificatie met integratie van externe identiteitsproviders
    - Sessiebeheer en transportbeveiliging met cryptografische vereisten
    - AI-specifieke dreigingsbescherming met integratie van Microsoft Prompt Shields
    - Toegangsbeheer en machtigingen volgens het principe van minimale bevoegdheden
    - Inhoudsveiligheid en monitoring met integratie van Azure Content Safety
    - Beveiliging van de toeleveringsketen met uitgebreide verificatie van componenten
    - OAuth-beveiliging en preventie van confused deputy-aanvallen met PKCE-implementatie
    - Incidentrespons en herstel met geautomatiseerde mogelijkheden
    - Naleving en governance afgestemd op regelgeving
    - Geavanceerde beveiligingsmaatregelen met zero-trust-architectuur
    - Integratie met het Microsoft-beveiligingsecosysteem met uitgebreide oplossingen
    - Continue evolutie van beveiliging met adaptieve werkwijzen
  - **Microsoft-beveiligingsoplossingen**: Uitgebreide richtlijnen voor integratie van Prompt Shields, Azure Content Safety, Entra ID en GitHub Advanced Security
  - **Implementatiebronnen**: Uitgebreide bronlinks gecategoriseerd onder officiële MCP-documentatie, Microsoft-beveiligingsoplossingen, beveiligingsstandaarden en implementatiehandleidingen

#### Geavanceerde beveiligingsmaatregelen (02-Security/) - Enterprise-implementatie
- **MCP-SECURITY-CONTROLS-2025.md**: Volledig herzien met een beveiligingskader op enterpriseniveau
  - **9 uitgebreide beveiligingsdomeinen**: Uitgebreid van basismaatregelen naar een gedetailleerd enterprisekader
    - Geavanceerde verificatie en autorisatie met integratie van Microsoft Entra ID
    - Tokenbeveiliging en maatregelen tegen passthrough met uitgebreide validatie
    - Sessiebeveiligingsmaatregelen met preventie van sessiekaping
    - AI-specifieke beveiligingsmaatregelen ter preventie van promptinjectie en tool poisoning
    - Preventie van confused deputy-aanvallen met beveiliging van OAuth-proxy's
    - Beveiliging van tooluitvoering met sandboxing en isolatie
    - Beveiligingsmaatregelen voor de toeleveringsketen met verificatie van afhankelijkheden
    - Bewakings- en detectiemaatregelen met SIEM-integratie
    - Incidentrespons en herstel met geautomatiseerde mogelijkheden
  - **Implementatievoorbeelden**: Gedetailleerde YAML-configuratieblokken en codevoorbeelden toegevoegd
  - **Integratie van Microsoft-oplossingen**: Uitgebreide dekking van Azure-beveiligingsservices, GitHub Advanced Security en identiteitsbeheer voor enterprises

#### Beveiliging van geavanceerde onderwerpen (05-AdvancedTopics/mcp-security/) - Productieklaar implementeren
- **README.md**: Volledig herschreven voor implementatie van beveiliging op enterpriseniveau
  - **Afstemming op de huidige specificatie**: Bijgewerkt naar MCP Specification 2025-06-18 met verplichte beveiligingsvereisten
  - **Verbeterde verificatie**: Integratie van Microsoft Entra ID met uitgebreide voorbeelden voor .NET en Java Spring Security
  - **Integratie van AI-beveiliging**: Implementatie van Microsoft Prompt Shields en Azure Content Safety met gedetailleerde Python-voorbeelden
  - **Geavanceerde dreigingsbeperking**: Uitgebreide implementatievoorbeelden voor
    - Preventie van confused deputy-aanvallen met PKCE en validatie van gebruikerstoestemming
    - Preventie van token passthrough met doelgroepvalidatie en veilig tokenbeheer
    - Preventie van sessiekaping met cryptografische binding en gedragsanalyse
  - **Enterprise-beveiligingsintegratie**: Monitoring met Azure Application Insights, pipelines voor dreigingsdetectie en beveiliging van de toeleveringsketen
  - **Implementatiechecklist**: Duidelijk onderscheid tussen verplichte en aanbevolen beveiligingsmaatregelen, met de voordelen van het Microsoft-beveiligingsecosysteem

### Documentatiekwaliteit en afstemming op standaarden
- **Verwijzingen naar specificaties**: Alle verwijzingen bijgewerkt naar de huidige MCP Specification 2025-06-18
- **Microsoft-beveiligingsecosysteem**: Uitgebreide integratierichtlijnen in alle beveiligingsdocumentatie
- **Praktische implementatie**: Gedetailleerde codevoorbeelden in .NET, Java en Python met enterprise-patronen toegevoegd
- **Ordening van bronnen**: Uitgebreide categorisering van officiële documentatie, beveiligingsstandaarden en implementatiehandleidingen
- **Visuele aanduidingen**: Duidelijke markering van verplichte vereisten tegenover aanbevolen werkwijzen


#### Kernconcepten (01-CoreConcepts/) - Volledig gemoderniseerd
- **Protocolversie bijgewerkt**: Bijgewerkt om te verwijzen naar de huidige MCP Specification 2025-06-18 met datumgebaseerde versieaanduiding (notatie JJJJ-MM-DD)
- **Architectuur verfijnd**: Beschrijving van Hosts, Clients en Servers verbeterd zodat deze de huidige MCP-architectuurpatronen weerspiegelen
  - Hosts nu duidelijk gedefinieerd als AI-toepassingen die meerdere MCP-clientverbindingen coördineren
  - Clients beschreven als protocolconnectoren met één-op-éénrelaties met servers
  - Servers uitgebreid met scenario's voor lokale en externe implementatie
- **Herstructurering van primitieven**: Server- en clientprimitieven volledig herzien
  - Serverprimitieven: Resources (gegevensbronnen), Prompts (sjablonen), Tools (uitvoerbare functies) met gedetailleerde uitleg en voorbeelden
  - Clientprimitieven: Sampling (LLM-aanvullingen), Elicitation (gebruikersinvoer), Logging (foutopsporing/monitoring)
  - Bijgewerkt met de huidige patronen voor detectie (`*/list`), ophalen (`*/get`)en uitvoering (`*/call`) van methoden
- **Protocolarchitectuur**: Model met tweelaagse architectuur geïntroduceerd
  - Gegevenslaag: JSON-RPC 2.0-basis met levenscyclusbeheer en primitieven
  - Transportlaag: STDIO (lokaal) en Streamable HTTP met SSE (extern) transportmechanismen
- **Beveiligingskader**: Uitgebreide beveiligingsprincipes, waaronder expliciete toestemming van de gebruiker, bescherming van gegevensprivacy, veilige uitvoering van tools en beveiliging van de transportlaag
- **Communicatiepatronen**: Protocolberichten bijgewerkt om initialisatie-, detectie-, uitvoerings- en meldingsstromen weer te geven
- **Codevoorbeelden**: Voorbeelden in meerdere programmeertalen vernieuwd (.NET, Java, Python, JavaScript) om de huidige MCP SDK-patronen weer te geven

#### Beveiliging (02-Security/) - Uitgebreide herziening van beveiliging  
- **Afstemming op standaarden**: Volledig afgestemd op de beveiligingsvereisten van MCP Specification 2025-06-18
- **Evolutie van verificatie**: De ontwikkeling gedocumenteerd van aangepaste OAuth-servers naar delegatie aan externe identiteitsproviders (Microsoft Entra ID)
- **AI-specifieke dreigingsanalyse**: Uitgebreidere dekking van moderne AI-aanvalsvectoren
  - Gedetailleerde scenario's voor promptinjectieaanvallen met praktijkvoorbeelden
  - Mechanismen voor tool poisoning en aanvalspatronen van het type "rug pull"
  - Vervuiling van contextvensters en aanvallen die modellen in verwarring brengen
- **AI-beveiligingsoplossingen van Microsoft**: Uitgebreide dekking van het Microsoft-beveiligingsecosysteem
  - AI Prompt Shields met geavanceerde detectie, accentuering en scheidingstechnieken
  - Integratiepatronen voor Azure Content Safety
  - GitHub Advanced Security voor bescherming van de toeleveringsketen
- **Geavanceerde dreigingsbeperking**: Gedetailleerde beveiligingsmaatregelen voor
  - Sessiekaping met MCP-specifieke aanvalsscenario's en cryptografische vereisten voor sessie-ID's
  - Confused deputy-problemen in MCP-proxyscenario's met expliciete toestemmingsvereisten
  - Kwetsbaarheden door token passthrough met verplichte validatiemaatregelen
- **Beveiliging van de toeleveringsketen**: Uitgebreide dekking van de AI-toeleveringsketen, inclusief basismodellen, embeddingservices, contextproviders en API's van derden
- **Fundamentele beveiliging**: Verbeterde integratie met enterprise-beveiligingspatronen, waaronder zero-trust-architectuur en het Microsoft-beveiligingsecosysteem
- **Ordening van bronnen**: Uitgebreide bronlinks per type gecategoriseerd (Officiële documentatie, standaarden, onderzoek, Microsoft-oplossingen, implementatiehandleidingen)

### Verbeteringen van de documentatiekwaliteit
- **Gestructureerde leerdoelen**: Leerdoelen verbeterd met specifieke, uitvoerbare resultaten 
- **Kruisverwijzingen**: Links toegevoegd tussen verwante onderwerpen over beveiliging en kernconcepten
- **Actuele informatie**: Alle datumverwijzingen en specificatielinks bijgewerkt naar de huidige standaarden
- **Implementatierichtlijnen**: In beide secties specifieke, uitvoerbare implementatierichtlijnen toegevoegd

## 16 juli 2025

### Verbeteringen van README en navigatie
- De curriculumnavigatie in README.md volledig opnieuw ontworpen
- Vervangen `<details>` tags door een toegankelijkere indeling op basis van tabellen
- Alternatieve indelingsopties gemaakt in de nieuwe map "alternative_layouts"
- Navigatievoorbeelden toegevoegd met kaarten, tabbladen en accordeons
- Sectie over de repositorystructuur bijgewerkt met alle nieuwste bestanden
- Sectie "Dit curriculum gebruiken" verbeterd met duidelijke aanbevelingen
- Links naar de MCP-specificatie bijgewerkt met de juiste URL's
- Sectie over context engineering toegevoegd (5.14) aan de curriculumstructuur

### Updates van de studiegids
- De studiegids volledig herzien zodat deze aansluit op de huidige repositorystructuur
- Nieuwe secties toegevoegd over MCP-clients en -tools en populaire MCP-servers
- De visuele curriculumkaart bijgewerkt zodat deze alle onderwerpen correct weergeeft
- Beschrijvingen van geavanceerde onderwerpen uitgebreid met alle specialistische gebieden
- Sectie over casestudy's bijgewerkt zodat deze de daadwerkelijke voorbeelden weergeeft
- Deze uitgebreide changelog toegevoegd

### Bijdragen van de community (06-CommunityContributions/)
- Gedetailleerde informatie toegevoegd over MCP-servers voor het genereren van afbeeldingen
- Uitgebreide sectie toegevoegd over het gebruik van Claude in VSCode
- Instructies toegevoegd voor het instellen en gebruiken van de Cline-terminalclient
- Sectie over MCP-clients bijgewerkt met alle populaire clientopties
- Bijdragevoorbeelden verbeterd met nauwkeurigere codevoorbeelden

### Geavanceerde onderwerpen (05-AdvancedTopics/)
- Alle mappen met specialistische onderwerpen geordend met consistente naamgeving
- Materiaal en voorbeelden over context engineering toegevoegd
- Documentatie over integratie van Foundry-agents toegevoegd
- Documentatie over beveiligingsintegratie met Entra ID uitgebreid

## 11 juni 2025

### Eerste versie
- Eerste versie van het MCP for Beginners-curriculum uitgebracht
- Basisstructuur voor alle 10 hoofdonderdelen gemaakt
- Visuele curriculumkaart toegevoegd voor navigatie
- Eerste voorbeeldprojecten in meerdere programmeertalen toegevoegd

### Aan de slag (03-GettingStarted/)
- Voorbeelden van de eerste serverimplementatie gemaakt
- Richtlijnen voor clientontwikkeling toegevoegd
- Instructies voor de integratie van LLM-clients opgenomen
- Documentatie voor VS Code-integratie toegevoegd
- Server-Sent Events geïmplementeerd (SSE) servervoorbeelden

### Kernconcepten (01-CoreConcepts/)
- Gedetailleerde uitleg van de client-serverarchitectuur toegevoegd
- Documentatie over belangrijke protocolonderdelen gemaakt
- Berichtpatronen in MCP gedocumenteerd

## 23 mei 2025

### Repositorystructuur
- De repository opgezet met een basisstructuur voor mappen
- README-bestanden voor elk hoofdonderdeel gemaakt
- Infrastructuur voor vertalingen opgezet
- Afbeeldingen en diagrammen toegevoegd

### Documentatie
- Eerste README.md gemaakt met een overzicht van het curriculum
- Toegevoegd CODE_OF_CONDUCT.md en SECURITY.md
- SUPPORT.md opgezet met richtlijnen voor hulp
- Voorlopige structuur voor de studiegids gemaakt

## 15 april 2025

### Planning en raamwerk
- Eerste planning voor het MCP for Beginners-curriculum
- Leerdoelen en doelgroep gedefinieerd
- Structuur van het curriculum in 10 onderdelen uitgestippeld
- Conceptueel raamwerk ontwikkeld voor voorbeelden en casestudy's
- Eerste prototypevoorbeelden voor kernconcepten gemaakt

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->