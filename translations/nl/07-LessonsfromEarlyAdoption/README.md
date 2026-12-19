# Lessen uit vroege toepassing

[![Video waarin lessen van de eerste MCP-gebruikers worden geïntroduceerd](../../../translated_images/nl/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Gebruik de versiegebonden bron hieronder als de video oudere SDK-syntaxis toont.

MCP standaardiseert de toegang tot tools, resources en prompts. Het kiest geen
model, dwingt geen naleving van sectorregels af en maakt de acties van een tool niet vanzelf veilig.
Deze module maakt onderscheid tussen **illustratieve leerscenario's** en **gedocumenteerde
externe projecten**, en zet de scenario's vervolgens om in een uitvoerbare lokale applicatie.

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Gemiddeld, met uitleg die geschikt is voor beginners. **Tijdsduur:** 20–40 minuten
voor de kernles en lokale oefening, exclusief installatie en downloads. De
optionele projecten kosten meer tijd.

## Voordat je begint

Ga verder vanaf [Module 06: Community en bijdragen](../06-CommunityContributions/README.md).
Herhaal de concepten en zorg dat je weet hoe een host, client, server, tool, resource en
prompt op elkaar aansluiten.
Als deze begrippen nieuw voor je zijn, bekijk dan opnieuw [Kernconcepten](../01-CoreConcepts/README.md).
Voor de lokale oefening heb je Python en een terminal nodig; de
[installatie-instructies](samples/python/README.md) vermelden de versies. Een cloudaccount
of echte klantgegevens zijn niet nodig.

In deze les is een **fixture** vaste testdata, **modelroutering** het
kiezen van de modelprovider die een verzoek afhandelt, en **autorisatie** het
controleren of een identiteit een actie mag uitvoeren.
Een **SDK** is een softwareontwikkelingskit, een **schema** beschrijft de structuur van
gegevens en een **transport** vervoert berichten tussen een client en server.
**JSON-RPC** is de berichtindeling die MCP gebruikt voor verzoeken, antwoorden en
meldingen; **metadata** is aanvullende informatie die aan een bericht is gekoppeld.
Een **cache** slaat tijdelijk resultaten op voor hergebruik; een **tenant** is een
organisatie of andere geïsoleerde klant.

Volg deze route: voer de lokale client uit, lees de drie scenario's, toets je
begrip en kies vervolgens of je de
[Microsoft-serverhandleiding](microsoft-mcp-servers.md)wilt verkennen. Deze handleiding is een optionele
aftakking voordat je verdergaat naar [Module 10: MCP-workflows bouwen](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Leerdoelen

Na afloop van deze module kun je:

- Vereisten voor klantondersteuning, gezondheidszorg en financiële integraties analyseren.
- Een MCP-applicatie met tools, resources en prompts bouwen en testen.
- Protocolmogelijkheden onderscheiden van beleid van de host, provider en autorisatie.
- Een externe implementatie beoordelen aan de hand van bronnen en uitvoerbaar bewijs.
- Experimenten ontwerpen voor routering, promptbeheer en generatie met controle achteraf.

## De leerapplicatie uitvoeren

Begin met het [Python-voorbeeld](samples/python/README.md). Het gebruikt uitsluitend de officiële
`mcp==2.3.0` SDK en synthetische gegevens. Er is geen account, API-sleutel, modeldownload,
patiëntendossier, database of betaalde resource nodig.

De [server](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) biedt drie alleen-lezen-tools, een resource,
en een prompt. De [client](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) start die server via
standaardinvoer en -uitvoer (stdio), ontdekt de mogelijkheden ervan en roept elke
functie aan. Volg de README van het voorbeeld om het één keer uit te voeren en houd vervolgens de JSON-uitvoer
bij de hand terwijl je de scenario's hieronder leest. Als de ontdekking een time-out oplevert, raadpleeg dan de
sectie voor probleemoplossing van het voorbeeld en gebruik de vermelde verwachte waarden om de
concepten te volgen terwijl je de fout onderzoekt.

Eén uitvoerbare programmeertaal houdt de domeinlessen vergelijkbaar. Bestudeer voor andere talen de werkende implementaties in het versiegebonden
voorbeeld in
[C# en het](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
en [Java-voorbeeld](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Dit zijn afzonderlijke artefacten uit Module 04, geen C-#/of Java-implementaties van
deze scenario's uit Module 07.

### Wat is er veranderd in het protocol

Het [wijzigingslogboek van 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
beschrijft de wijzigingen die voor deze voorbeelden van belang zijn. De SDK verwerkt protocol
berichten, zodat applicatiecode zich op tools en gegevens kan richten.

- Moderne verzoeken zijn zelfstandig; er is geen
  `initialize`/`notifications/initialized` handshake of sessie op protocolniveau nodig.
- `server/discover` kondigt ondersteunde versies en mogelijkheden aan.
- Elk verzoek bevat de protocolversie en clientmogelijkheden in `_meta`.
  Resultaten bevatten `resultType` om hun soort aan te geven. Voor resultaten die in de cache kunnen worden opgeslagen,
  `ttlMs` geeft de geldigheidsduur in milliseconden aan en `cacheScope` geeft aan
  of een antwoord openbaar of privé bedoeld is.
- Ontbrekende resources gebruiken JSON-RPC `-32602`; niet-ondersteunde revisies gebruiken `-32022`.
- Streamable HTTP-verzoeken vereisen `Mcp-Method` en, waar van toepassing, `Mcp-Name`.
  Dit voorbeeld gebruikt stdio en **test geen HTTP-headers of autorisatie op afstand**.
- Nieuwe applicaties moeten verouderde Roots, Sampling of Logging niet gebruiken.
  Houd aanroepen van modelproviders in de applicatie en stdio-diagnostiek op stderr.

De SDK verwerkt de enveloppen. Python `Client(mode="2026-07-28")` op zichzelf is geen
bewijs van ontdekking: die modus vult een lokaal ontdekkingsresultaat in. Het voorbeeld
verstuurt de ontdekkingsaanvraag expliciet naar het subprocess en neemt het gevalideerde antwoord over.
De SDK ondersteunt mogelijk ook oudere clients; dit is geen voorbeeld van afwijzing van verouderde versies.

## Drie illustratieve scenario's

Dit zijn **verzonnen trainingsscenario's**, en geen verslagen over met naam genoemde of anonieme
klanten. Er zijn geen gemeten kostenbesparingen, klinische verbeteringen,
verbeteringen in implementatiesnelheid of nalevingscertificeringen aan verbonden.

### Scenario 1: Klantondersteuning voor bedrijven

**Probleem:** Verschillende ondersteuningsteams willen consistente antwoorden terwijl ze met verschillende modelproviders experimenteren. Gedeelde kennis mag niet afhangen van de trainingsgegevens van een model of het model toestemming geven om klantaccounts bij te werken.
De gedeelde kennis mag niet afhangen van de trainingsgegevens van een model of het model toestemming geven om klantaccounts bij te werken.
of het model toestemming geven om klantaccounts bij te werken.

**Ontwerp van de applicatie:** Plaats goedgekeurde ondersteuningsartikelen achter een alleen-lezen-tool,
maak revisies ervan zichtbaar en bied een herbruikbare beoordelingsprompt aan. De host
kiest het model en toont het voorgestelde antwoord aan een beoordelaar. Een afzonderlijke
tool voor het schrijven van tickets heeft, als die later wordt toegevoegd, een eigen autorisatie- en bevestigingsbeleid nodig; een prompt die om goedkeuring vraagt, is geen handhavingsmechanisme.
beleid nodig; een prompt die om goedkeuring vraagt, is geen handhavingsmechanisme.

**Probeer het:** Zoek in de clientuitvoer naar `support`. De client roept aan
`lookup_support_article` met `topic="billing"`.
Het resultaat bevat artikel `KB-DEMO-001`, de revisie ervan, vaste richtlijnen en
`requires_human_review=true`. Het `account_access` onderwerp waarschuwt ervoor niet om
wachtwoorden of toegangstokens te vragen. Onbekende onderwerpen leveren expliciete toolfouten op.

De `review_support_response` prompt bevat het geselecteerde artikel en de revisie ervan.
Een prompt ophalen voert geen model uit en verstuurt geen klantantwoord. De
`training://scenarios` resource beschrijft de vaste dataset en de gegevensgrens.

**Les:** MCP standaardiseert de interface voor goedgekeurde context. Modelroutering,
opslag van inloggegevens, cache-isolatie, handhaving van beoordelingen en machtigingen voor het ticketsysteem
blijven de verantwoordelijkheid van de applicatie. Toolannotaties zijn aanwijzingen,
geen toegangscontroles.

**Ontwerpoefening:** Stel een cachesleutel voor met tenant, artikelrevisie,
autorisatiecontext en modelconfiguratie. Leg uit hoe het intrekken van toegang
antwoorden uit de cache ongeldig maakt. Sla geen klanttekst op in de cache alleen omdat twee
verzoeken op elkaar lijken.

**Meet voordat je verbetering claimt:** Gebruik dezelfde synthetische vragen en
beoordelingscriteria voor elke provider. Registreer afzonderlijk de juistheid van antwoorden, bronvermelding,
latentie, tokens en werkelijke prijsgegevens. Het voorbeeld doet geen modelaanroepen
en levert dus geen bewijs over modelkosten of antwoordkwaliteit.

### Scenario 2: Referentie-informatie in de gezondheidszorg en menselijke beoordeling

**Probleem:** Een klinisch team wil het beoordelen van door AI gegenereerde samenvattingen oefenen
zonder patiëntgegevens bloot te stellen of het ophalen van referentie-informatie te verwarren met een diagnose.

**Ontwerp van de applicatie:** Begin met een vaste fictieve casus en expliciete herkomstinformatie.
Een echte implementatie vereist verificatie van identiteit, autorisatie op recordniveau,
toegang tot uitsluitend de minimaal noodzakelijke gegevens, bewaartermijnen en passende bescherming van auditgebeurtenissen. Een zorgorganisatie moet zelf de toepasselijke wettelijke,
klinische en contractuele vereisten beoordelen; een SDK-instelling kan geen HIPAA-
naleving certificeren.
Probeer het

**Zoek:** in de clientuitvoer. De client roept aan `healthcare` met
`get_training_case` en retourneert een `case_id="DEMO-001"` fictieve workflow en drie beoordelingsstappen: bevestig de fixture, vergelijk die met
een goedgekeurde bron en vraag een gekwalificeerde klinische beoordeling voor de interpretatie aan.
Er worden geen symptomen, voorgeschiedenis, patiëntidentificatie of willekeurige zoekopdracht geaccepteerd.
Andere casus-ID's en ontbrekende verplichte argumenten worden afgewezen.
Les

**Bepaal de gegevensgrens voordat je een elektronisch patiëntendossier:** EPD
(connector toevoegt. Dit voorbeeld haalt een trainingsreferentie op; het stelt geen) diagnose, beveelt geen behandeling aan, integreert niet met een EPD en toont geen
klinische doeltreffendheid aan.
Ontwerpoefening

**Teken de autorisatiegrens tussen de host, MCP-:** server en EPD-gegevensopslag. Bepaal waar je de
toegang van de aanvragende zorgprofessional bij
elk verzoek **verifieert. Beschrijf nuttige auditgebeurtenissen zonder**. patiënttekst in diagnostische logboeken op te nemen.
Meet voordat je verbetering claimt

**Evalueer met door clinici goedgekeurde synthetische:** fixtures de brongetrouwheid en ontbrekende informatie. Het voorbeeld toont geen klinische veiligheid,
effectiviteit in de praktijk of wettelijke naleving aan: er is geen
klinisch onderzoek, implementatie in de praktijk of nalevingsbeoordeling uitgevoerd.
Scenario 3: Rekenkundige berekening van financieel risico

### Probleem

**Meerdere afdelingen hebben behoefte aan een reproduceerbare berekening met expliciete:** invoer en een traceerbare formule, in plaats van niet-beoordeelde, door een model gegenereerde getallen.
Ontwerp van de applicatie

**Houd deterministische berekeningen in applicatiecode.:** Bied begrensde invoer en gestructureerde uitvoer aan via MCP. Versiebeheer de formule
onafhankelijk van het protocol en bewaar voldoende herkomstinformatie voor beoordeling.
Probeer het

**Zoek:** in de clientuitvoer. De client roept aan `finance` met deze tekenreeksargumenten:
`estimate_demo_expected_loss` De demonstratieformule is blootstelling vermenigvuldigd met de kans op wanbetaling,

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

vermenigvuldigd met één min het terugwinningspercentage. Het verwachte verlies bedraagt
USD. `"12.00"` De uitvoer bevat de invoertekenreeksen,
en een beperking die aangeeft dat dit geen gekalibreerd risicomodel `formula_version="demo-el-v1"`,
`synthetic=true`of financieel advies is.
Bedragen zijn decimale tekenreeksen van nul tot en met

, met maximaal twee `999999999.99`decimalen. Waarschijnlijkheden en terugwinningspercentages lopen van nul tot één, met
maximaal vier decimalen. Wetenschappelijke notatie, niet-eindige waarden en
waarden buiten het bereik worden afgewezen.
De rekenkunde vermijdt afwijkingen door binaire `Decimal` drijvendekommagetallen; het eindbedrag wordt afgerond met half-omhoog op centen.
Les

**Een reproduceerbare formule toont geen kalibratie van het model aan,:** noch eerlijkheid, wettelijke goedkeuring of geschiktheid voor leningen of beleggingen.
Daarvoor zijn onafhankelijk bewijs en governance nodig.
Ontwerpoefening

**Voeg een tweede formuleversie toe met synthetische fixtures.:** Vereis expliciete versieselectie en regressiegevallen bij afrondingsgrenzen.
Leg uit hoe een auditor een gewijzigde formule kan onderscheiden van gewijzigde invoer.
Meet voordat je verbetering claimt

**Controleer bekende uitvoerwaarden, randgevallen:** en afwijzingsgedrag. De tests verifiëren rekenkunde en transportgedrag,
geen nauwkeurigheid van risicovoorspellingen, fraudedetectie of naleving van regelgeving.
Leren van gedocumenteerde externe projecten

## Lees de

Microsoft-handleiding voor MCP-servers [voor bronnen,](microsoft-mcp-servers.md) grenzen aan de installatie en een compatibiliteitsstatus per server. Een openbare repository
of toegankelijke webpagina bewijst geen
compatibiliteit op de wire. `2026-07-28` Browserautomatisering met Playwright MCP

### De

Playwright MCP-broncode [beschrijft browsertools die gestructureerde toegankelijkheidssnapshots gebruiken.](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
Een toegankelijkheidssnapshot geeft de toegankelijke elementen van een pagina en
hun onderlinge relaties weer als gestructureerde gegevens.
Gebruik de implementatie van de uitgever in plaats van die na te bouwen met een
verzonnen
API. `createServer` Gebruik voor een leereexperiment een geïsoleerd browserprofiel en een tijdelijke

lokale pagina. Vraag eerst om navigatie en inspectie en vergelijk vervolgens elke gegenereerde
test met expliciete beweringen. Behandel pagina-inhoud als niet-vertrouwde invoer.
Browsertoegang kan inloggegevens blootleggen en schrijfbewerkingen uitvoeren; MCP zelf
isoleert een browser niet in een sandbox en maakt niet elke interactie controleerbaar.
Controleer voordat je op Playwright MCP vertrouwt welke protocolrevisies en

welk browsergedrag worden ondersteund voor de versie die je gebruikt; meet de productiviteitseffecten
afzonderlijk.
Azure MCP en hosting zijn verschillende zaken

### De

Azure MCP-README [beschrijft tools voor Azure-services en afzonderlijke opties voor externe hosting.](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
Azure MCP Server is niet hetzelfde als beheerde hosting voor willekeurige MCP-
applicaties. Gebruik gedocumenteerde implementatiesjablonen als je besluit te implementeren;
er is geen uitvoerbare
aangepaste resource in deze les. `mcp.microsoft.com/v1` Bepaal voor een experiment één alleen-lezenbewerking en de minst bevoorrechte

rol die daarvoor nodig is voordat je een account koppelt. Schakel geen schrijfbewerkingen in
alleen om de catalogus te verkennen.
Controleer de toegang tot Azure-services, implementatie, identiteitsconfiguratie, grenzen aan

cloudmachtigingen en protocolrevisies voor je eigen omgeving.
NLWeb en Foundry

### De

NLWeb-README [beschrijft conversatiegerichte website-interfaces met gestructureerde webinhoud en](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
een MCP-gerichte
mogelijkheid. De README presenteert proof-of-concept-implementaties, `ask` geen algemene garantie voor elke implementatie.
De

oude experimentele Foundry-repository [verwijst gebruikers nu naar een preview van een externe Foundry MCP Server. Volg de](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
oude experimentele startinstructies niet alsof ze bij de huidige service horen.
Controleer de protocolondersteuning en productiegereedheid voor een specifieke implementatie;

ga er niet van uit dat een van beide projecten gemeten klantresultaten heeft.
Praktijkprojecten

## Dit zijn uitbreidingsopdrachten, geen aanvullende voltooide of geteste voorbeelden.

Begin lokaal met synthetische fixtures en nagebootste providers.
Project 1: Routering voor meerdere providers bouwen

### Project 1: Routering voor meerdere providers bouwen

**Doel:** Eén MCP-interface behouden en drie modeladapters vergelijken.

Implementeer een routeringsbeleid aan de hostzijde met expliciete provider- en model-ID's.
Begin met drie deterministische lokale stubs en test vervolgens niet-beschikbare providers,
time-outs en verschillende responsindelingen. Houd providerreferenties buiten
prompts en versiebeheer. Voeg pas een tenantbewuste cache toe nadat de
ongeldigingsregels zijn vastgelegd. Rapporteer routeringsbeslissingen, latentie en fouten zonder
gevoelige aanvraaginhoud te loggen.

**Acceptatiebewijs:** Voer dezelfde testset uit via elke adapter en toon
welke provider elk verzoek heeft afgehandeld, test de doorgifte van time-outs en laat zien
dat een cachevermelding geen tenant- of autorisatiegrenzen kan overschrijden. Een dashboard
is alleen nuttig als het deze metingen weergeeft en geen besparingen verzint.

### Project 2: Beheer goedgekeurde promptversies

**Doel:** Versiebeheer prompts, laat ze beoordelen en haal ze op via een consistente API.

Breid het ondersteuningsscenario uit met een promptopslag met versiebeheer. Scheid concept- en
goedgekeurde versies, dwing goedkeuring af in applicatiecode en autoriseer lees- en
wijzigingsbewerkingen afzonderlijk. Neem de promptversie op in evaluatierecords.
Laat de toolcatalogus voor moderne MCP niet afhangen van eerdere
verzoeken van een verbinding; dwing toegang tot beschermde gegevens af tijdens de uitvoering.

**Acceptatiebewijs:** Toon aan dat een onbevoegde wijziging mislukt, dat een niet-goedgekeurde
versie niet als goedgekeurd kan worden aangeboden en dat een evaluatie kan worden herhaald
aan de hand van een opgegeven versie. Gebruik alleen een lokale testopslag.

### Project 3: Genereer inhoud met beoordeling

**Doel:** Bouw een generatieproces met beoordeling, feedback en herkomstgegevens.

Gebruik de ondersteuningstool en prompt om context voor een lokale modelstub voor te bereiden.
Houd opgehaalde inhoud gescheiden van vertrouwde instructies. Sla de bronrevisie,
modelconfiguratie en beoordelaarsbeslissing op bij elk concept.
Maak publicatie een afzonderlijke, expliciet geautoriseerde bewerking; voeg voor deze oefening geen echte
e-mail-, ticket- of socialemediabewerkingen toe.

**Acceptatiebewijs:** Demonstreer het genereren van concepten, afgewezen en goedgekeurde
beoordelingspaden en een invoer met misleidende, ingesloten instructies.
Meet de feitelijke overeenstemming met de vaste artikelen, niet alleen de vloeiendheid van de uitvoer.

## Toekomstige richtingen en onderzoek

Beschouw dit als vragen om te onderzoeken, niet als garanties die het protocol biedt:

- Hoe moeten autorisatie en cacheactualiteit op elkaar inwerken tussen organisaties?
- Welke multimodale workflows hebben baat bij MCP-resources in plaats van toolinvoer?
- Hoe kan een host wijzigingen in schema's, machtigingen en versies vergelijken voordat een
  bijgewerkte server wordt ingeschakeld?
- Welk bewijs moet een register vereisen naast de beschrijving van een uitgever?
- Hoe moet een edge-implementatie beperkingen op resources afwegen tegen responstijd?

Vergelijk voorstellen met de
[huidige specificatie](https://modelcontextprotocol.io/specification/2026-07-28/)
en [uitbreidingen](https://modelcontextprotocol.io/extensions/overview).
Beschrijf een voorgestelde compliance-uitbreiding of certificeringsprocedure niet als een
functie die al bestaat.

## Test je begrip

1. Welk veld in de clientuitvoer laat zien dat de zorgcasus
   synthetisch is? Waarom bewijst dat resultaat geen klinische effectiviteit?
2. Controleer of `finance.expected_loss_usd` is `"12.00"`. Bereken
   1,000 × 0.02 × (1 − 0.40) en vergelijk dit met het resultaat.
3. Als een prompt om menselijke goedkeuring vraagt, wat moet de applicatie dan nog doen
   voordat een antwoord wordt gepubliceerd?

**Controleer:** Het veld van het zorgobject `synthetic` is `true`; een fictieve
testfixture is geen klinische studie. De berekening is 12 USD. De applicatie
moet beoordeling en autorisatie zelf afdwingen: prompttekst alleen voorkomt niet
dat er iets wordt weggeschreven.

## Verdere oefeningen

1. Vervang het applicatiebeleid van één scenario en behoud de MCP-interface.
   Bepaal welke tests moeten veranderen en welke ongewijzigd moeten blijven.
2. Schrijf een technische specificatie voor één praktisch project, inclusief gegevens-
   grenzen, foutafhandeling en uitvoerbare acceptatiecriteria.
3. Kies een externe server uit de bijbehorende handleiding. Noteer de exacte release,
   hostversie, het transport, het ontdekkingsantwoord en één alleen-lezen-toolresultaat.
   Noteer welke stappen je niet kunt uitvoeren en leg uit waarom.
4. Stel een experiment in een andere sector voor. Maak onderscheid tussen illustratieve doelen en
   gemeten resultaten en geef aan wat je hypothese zou weerleggen.

## Aanvullende bronnen

- [Officiële Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [Levenscyclus van 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Autorisatie van 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP-projectmap van Microsoft](https://github.com/microsoft/mcp)

## Samenvatting en vervolgstappen

Het voorbeeld gebruikt MCP om synthetische referenties en deterministische
rekenkundige bewerkingen beschikbaar te maken. De applicatie blijft verantwoordelijk voor machtigingen, beoordeling en eventuele model-
aanroepen. Bronbeschrijvingen van externe servers bewijzen geen compatibiliteit
of veiligheid.

Verken desgewenst de [serverhandleiding van Microsoft](microsoft-mcp-servers.md), of
vervolg de begeleide route naar [Module 10: MCP-workflows bouwen](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->