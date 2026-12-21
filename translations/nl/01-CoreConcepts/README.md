# Kernconcepten van MCP: hosts, clients en servers

**Vorige:** [Inleiding tot MCP](../00-Introduction/README.md) ·
**Volgende:** [De revisie van 2026-07-28](./mcp-2026-07-28.md)

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![MCP Kernconcepten](../../../translated_images/nl/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Selecteer de afbeelding hierboven om de optionele lesvideo te bekijken. Deze kan een
eerdere protocolrevisie tonen; gebruik deze les voor het huidige aanvraagmodel.

Het [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
biedt een standaardmanier waarop applicaties verbinding kunnen maken met externe tools en
gegevens. Een groot taalmodel (LLM) kan voorstellen een tool te gebruiken, maar de
applicatie bepaalt of het verzoek wordt verzonden en wat er wordt gedeeld.

**Vereiste:** Lees de [inleiding](../00-Introduction/README.md). Er is geen
programme eromgeving, account of eerdere MCP-ervaring nodig voor de
conceptuele oefening.

**Geschatte tijd:** 20–40 minuten, exclusief installatie en downloads. Lees de
architectuur, serverprimitieven, informatiestroom en belangrijkste inzichten, en
voltooi de oefening. De protocoldetails en taalspecifieke code zijn
optioneel naslagmateriaal; kom hier na de eerste serverles op terug.

## Te kennen begrippen

- **Protocol:** afgesproken regels voor het uitwisselen van berichten.
- **Host:** de applicatie die je gebruikt. De **client** stuurt MCP-berichten naar een
  **server**, een programma dat mogelijkheden biedt.
- **Transport:** standaardinvoer/standaarduitvoer (stdio) verbindt
  lokale processen; Streamable HTTP verstuurt berichten via HTTP.
- **JSON-RPC:** een formaat voor verzoeken en antwoorden in JSON. Een
  **schema** beschrijft de vorm en beperkingen van gegevens, zoals toolinvoer.
- **Mogelijkheid:** een ondersteunde functie. **Ontdekking** laat een client ontdekken wat een
  server ondersteunt; een **URI** is een identificatie voor een resource.
- **Verzoek met meerdere roundtrips (MRTR):** een verzoek waarbij de server een
  resultaat dat om invoer vraagt retourneert en de client opnieuw kan proberen met de gevraagde invoer.

## Belangrijkste leerdoelen

Aan het einde van deze les zul je:

- Begrijp de MCP-client-serverarchitectuur.
- Identificeer de rollen en verantwoordelijkheden van Hosts, Clients en Servers.
- Analyseer de kernfuncties die MCP tot een flexibele integratielaag maken.
- Leer hoe informatie binnen het MCP-ecosysteem stroomt.
- Beschrijf een veilig toolverzoek en toets je begrip aan de hand van een voorbeeld.

## MCP-architectuur: een diepere blik

Het MCP-ecosysteem is gebouwd op een client-server model. Deze modulaire structuur maakt het mogelijk dat AI-toepassingen efficiënt met tools, databases, API's en contextuele bronnen communiceren. Laten we deze architectuur opbreken in de kerncomponenten.

MCP volgt in de kern een client-serverarchitectuur waarbij een hostapplicatie verbinding kan maken met meerdere servers:

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **MCP Hosts**: Programma's zoals VSCode, Claude Desktop, IDE's, of AI-tools die data via MCP willen benaderen
- **MCP Clients**: Protocolcomponenten die één logische relatie onderhouden
  met een server; MCP `2026-07-28` verzoeken zijn niet afhankelijk van een persistente
  verbinding of sessie
- **MCP Servers**: Lichtgewicht programma's die elk specifieke mogelijkheden blootstellen via het gestandaardiseerde Model Context Protocol
- **Lokale Databronnen**: De bestanden, databases en services van jouw computer waarop MCP-servers veilig kunnen inloggen
- **Externe Services**: Externe systemen beschikbaar via internet waarmee MCP-servers via API's kunnen verbinden.

De MCP-specificatie is een evoluerende standaard die versiebeheer op basis van datums gebruikt
(YYYY-MM-DD-indeling). De huidige stabiele protocolversie is **2026-07-28**
(gecontroleerd op 3 december 2026). Zie de
[protocolspecificatie van 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Huidige release:** MCP `2026-07-28` maakt het protocol staatloos op de
> transportlaag door de `initialize` handshake en protocolgebonden
> sessie-ID's. Ook formaliseert deze een framework voor extensies en raadt deze
> Roots, Sampling en Logging af ten gunste van nieuwere patronen. Zie
> [Wat is er veranderd in MCP: de specificatie van 2026-07-28](./mcp-2026-07-28.md)
> voor een toelichting en migratieadvies. De optionele codevoorbeelden hieronder
> zijn gericht op `2026-07-28`; de release-les duidt de historische vergelijking ervan aan.

### 1. Hosts

Binnen het Model Context Protocol (MCP), **Hosts** zijn AI-toepassingen die dienen als de primaire interface waarmee gebruikers met het protocol communiceren. Hosts coördineren meerdere MCP-servers via speciale clients, één logische clientrelatie per server. Voorbeelden van hosts zijn:

- **AI-toepassingen**: Claude Desktop, Visual Studio Code, Claude Code
- **Ontwikkelomgevingen**: IDE's en code-editors met MCP-integratie  
- **Aangepaste toepassingen**: Speciaal gebouwde AI-agenten en tools

**Hosts** zijn applicaties die AI-modelinteracties coördineren. Ze:

- **Orkestreren AI-modellen**: Voeren LLM's uit of interageren ermee om antwoorden te genereren en AI-workflows te coördineren
- **Beheren klantrelaties**: Creëren en beheren één MCP-client per MCP
  server die de host gebruikt
- **Beheren gebruikersinterface**: Afhandelen van gespreksstromen, gebruikersinteracties en antwoordpresentatie  
- **Handhaven beveiliging**: Controleren van machtigingen, beveiligingsbeperkingen en authenticatie
- **Beheren gebruikersconsent**: Regelen van gebruikersgoedkeuring voor data delen en tooluitvoering

### 2. Clients

**Clients** zijn protocolcomponenten die door een host worden aangemaakt voor specifieke MCP
servers. Dit is een logische één-op-één relatie, geen vereiste voor een
persistente netwerkverbinding. In MCP `2026-07-28` is elk verzoek
op zichzelf staand en kan door elke serverinstantie worden afgehandeld.

**Clients** zijn connectorcomponenten binnen de hostapplicatie. Ze:

- **Protocolcommunicatie**: Verstuur JSON-RPC 2.0-verzoeken zoals `tools/call`, `resources/read`, en `prompts/get`; een chatbericht van een gebruiker is op zichzelf geen MCP-verzoek
- **Mogelijkheden ontdekken**: Gebruik `server/discover` om de door een server ondersteunde
  protocolversies, mogelijkheden en uitbreidingen
- **Tooluitvoering**: Verstuur door de host geautoriseerde toolaanroepen en geef de resultaten terug aan de host
- **Realtime-updates**: Schakel ondersteunde wijzigingsmeldingen in met `subscriptions/listen`
- **Reactieverwerking**: Decodeer protocolresultaten; de host bepaalt wat het model en de gebruikersinterface bereikt

### 3. Servers

**Servers** zijn programma's die context, tools en mogelijkheden aan MCP-clients leveren. Ze kunnen lokaal draaien (op dezelfde machine als de Host) of extern (op externe platforms), en zijn verantwoordelijk voor het verwerken van clientverzoeken en het bieden van gestructureerde antwoorden. Servers bieden specifieke functionaliteit via het gestandaardiseerde Model Context Protocol.

**Servers** zijn diensten die context en mogelijkheden bieden. Ze:

- **Functieregistratie**: Registreer en ontsluit beschikbare primitieven (bronnen, prompts, tools) aan clients
- **Verzoekverwerking**: Ontvang en voer toolaanroepen, bronverzoeken en promptverzoeken van clients uit
- **Contextvoorziening**: Bied contextuele informatie en gegevens om modelreacties te verbeteren
- **Statusbeheer**: Houd de toepassingsstatus bij met expliciete handles die worden meegestuurd
  in verzoeken wanneer dat nodig is; MCP `2026-07-28` heeft geen sessies op protocolniveau
- **Realtime meldingen**: Verstuur wijzigingsmeldingen alleen naar clients die zich hebben aangemeld via `subscriptions/listen`; voortgang met betrekking tot verzoeken blijft op de antwoordstroom van het oorspronkelijke verzoek

Servers kunnen door iedereen worden ontwikkeld om functionaliteit te specialiseren en modelmogelijkheden uit te breiden, en ondersteunen zowel lokale als externe implementatiescenario’s.

### 4. Serverprimitieven

Servers binnen het Model Context Protocol (MCP) bieden drie kern-**primitieven** die de fundamentele bouwstenen definiëren voor rijke interacties tussen cliënten, hosts en taalmodellen. Deze primitieven specificeren de typen contextuele informatie en acties die via het protocol beschikbaar zijn.

MCP-servers kunnen elke combinatie van de volgende drie kernprimitieven blootstellen:

#### Bronnen

**Bronnen** zijn gegevensbronnen die contextuele informatie aan AI-toepassingen verstrekken. Ze vertegenwoordigen statische of dynamische inhoud die het begrip van het model en de besluitvorming kunnen verbeteren:

- **Contextuele Data**: Gestructureerde informatie en context voor consumptie door AI-modellen
- **Kennisbanken**: Documentrepositories, artikelen, handleidingen en onderzoeksartikelen
- **Lokale Gegevensbronnen**: Bestanden, databases en lokale systeeminformatie  
- **Externe Data**: API-antwoorden, webservices en gegevens van externe systemen
- **Dynamische Inhoud**: Realtime data die geüpdatet wordt op basis van externe omstandigheden

Bronnen worden geïdentificeerd door URI’s en ondersteunen ontdekking via `resources/list` en opvraging via `resources/read` methoden:

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Deze URI's zijn illustratieve identificatoren, geen verzoeken om toegang te krijgen tot die systemen.
Geparameteriseerde resources worden aangeboden via `resources/templates/list`.
De host kiest welke resource-inhoud in de modelcontext wordt opgenomen.

#### Prompts

**Prompts** zijn herbruikbare sjablonen die helpen bij het structureren van interacties met taalmodellen. Ze bieden gestandaardiseerde interactiepatronen en sjabloongedreven workflows:

- **Op sjablonen gebaseerde interacties**: Vooraf gestructureerde berichten en gespreksstarters
- **Workflowsjablonen**: Gestandaardiseerde reeksen voor veelvoorkomende taken en interacties
- **Few-shot-voorbeelden**: Sjablonen met voorbeelden om het model instructies te geven
- **Door de host geselecteerde instructies**: Sjablonen die de host kan opnemen in de context van het model, geen manier voor een server om de syste instructies van de host te overschrijven
- **Dynamische sjablonen**: Geparametriseerde prompts die zich aanpassen aan specifieke contexten

Prompts ondersteunen variabele substitutie en kunnen worden ontdekt via `prompts/list` en opgevraagd met `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Dit is illustratieve sjabloontekst, geen MCP-wirebericht of verplichte
interpolatiesyntaxis. De server implementeert argumentsubstitutie; de gebruiker
kiest doorgaans een prompt via de host.

#### Tools

**Hulpmiddelen** zijn uitvoerbare functies die een model kan voorstellen om te gebruiken. De host voert beleids- en toestemmingscontroles uit, waarna zijn MCP-client de aanroep naar de server verstuurt. Hulpmiddelen vertegenwoordigen de ‘werkwoorden’ van het MCP-ecosysteem:

- **Uitvoerbare Functies**: Afgebakende operaties die modellen kunnen aanroepen met specifieke parameters
- **Integratie Externe Systemen**: API-aanroepen, databasequeries, bestandshandelingen, berekeningen
- **Unieke Identiteit**: Elke tool heeft een unieke naam, beschrijving en parameterschema
- **Gestructureerde I/O**: Tools accepteren gevalideerde parameters en geven gestructureerde, getypeerde antwoorden terug
- **Actiemogelijkheden**: Stellen modellen in staat om handelingen in de echte wereld uit te voeren en live data op te halen

Tools worden gedefinieerd met JSON Schema voor parameter-validatie en ontdekt via `tools/list` en uitgevoerd via `tools/call`. Tools kunnen ook **iconen** bevatten als extra metadata voor een betere UI-presentatie.

**Toolannotaties**: Tools ondersteunen gedragsannotaties (bijv. `readOnlyHint`, `destructiveHint`) die bedoeld gedrag beschrijven. Dit zijn niet-vertrouwde aanwijzingen, geen verleende toestemmingen of bewijs van veiligheid.

Deze conceptuele tooldefinitie is protocolgegevens, geen SDK-registratieaanroep:

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

De server valideert argumenten en past eventuele standaardwaarden voor weggelaten argumenten toe in zijn
implementatie; een JSON Schema `default` -annotatie vult geen waarden in.
Behoud bij het aanpassen van MCP-tools voor een modelprovider het volledige
`inputSchema`, inclusief `$defs`, verwijzingen en compositiezoekwoorden. Laat niet
het reconstrueren op basis van alleen `properties` en `required`. Als de provider een schemafunctie niet
ondersteunt, rapporteer die beperking dan in plaats van stilzwijgend
beperkingen weg te laten. Behoud validatie aan de serverzijde, ook wanneer de host eveneens valideert.
Zie de laatste [regels voor tool-schema's](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Client-primitieven

In het Model Context Protocol (MCP) kunnen **clients** primitieve functies blootstellen die servers in staat stellen om aanvullende mogelijkheden van de hostapplicatie op te vragen. Deze client-side primitieve functies stellen servers in staat om rijkere, interactievere implementaties te maken die toegang hebben tot AI-modelmogelijkheden en gebruikersinteracties.

### Sampling

> **Verouderd in MCP `2026-07-28`:** Sampling blijft beschikbaar voor
> compatibiliteit, maar nieuwe implementaties dienen direct te integreren met een LLM
> provider-API. Het kan verwijderd worden in de eerste specificatierevisie
> uitgebracht op of na 28 juli 2027. Zie
> [Wat is veranderd in MCP: De specificatie van 2026-07-28](./mcp-2026-07-28.md).

**Sampling** stelt servers in staat om taalmodel-completions aan te vragen bij de AI-toepassing van de client. Deze primitief maakt het voor servers mogelijk om toegang te krijgen tot LLM-mogelijkheden zonder hun eigen modelafhankelijkheden in te bouwen:

- **Modelonafhankelijke toegang**: Servers kunnen completions aanvragen zonder LLM-SDK's op te nemen of modeltoegang te beheren
- **AI op verzoekniveau**: Een server kan een completion aanvragen terwijl een ondersteund clientverzoek wordt afgehandeld, onder voorbehoud van het beleid van de host
- **Recursieve LLM-interacties**: Ondersteunt complexe scenario's waarin servers AI-hulp nodig hebben voor verwerking
- **Dynamische contentgeneratie**: Hiermee kunnen servers contextuele reacties maken met behulp van het model van de host
- **Ondersteuning voor het aanroepen van tools**: Servers kunnen opnemen `tools` en `toolChoice` parameters om het model van de client tools te laten aanroepen tijdens sampling

In deze revisie plaatst compatibiliteitssampling `sampling/createMessage` in
een `InputRequiredResult`; het is geen onafhankelijke RPC van server naar client.

### Roots

> **Verouderd in MCP `2026-07-28`:** Roots blijven beschikbaar voor
> compatibiliteit, maar nieuwe implementaties dienen directories of bestanden door te geven via
> toolparameters, resource-URI's of serverconfiguratie. Roots kunnen worden
> verwijderd in de eerste specificatierevisie uitgebracht op of na 28 juli
> 2027. Zie
> [Wat is veranderd in MCP: De specificatie van 2026-07-28](./mcp-2026-07-28.md).

**Roots** bieden een gestandaardiseerde manier voor clients om bestandslocaties
aan te wijzen die relevant zijn voor servers:

- **Bestandssysteem hints**: Identificeert mappen en bestanden die relevant zijn voor het verzoek
- **Aparte autorisatie**: Verleen geen toegang en hanteer geen beveiligingsgrens
- **Mogelijkheid per verzoek**: Clients geven Roots-ondersteuning aan in request-metadata
- **URI-gebaseerde identificatie**: Roots gebruiken `file://` URI's om toegankelijke directories en bestanden te identificeren

In MCP `2026-07-28` vraagt een server `roots/list` aan via een
`InputRequiredResult` tijdens het verwerken van een ondersteund clientverzoek. De client
retourneert de roots wanneer het dat oorspronkelijke verzoek opnieuw probeert.

### Elicitation  

**Elicitation** stelt servers in staat om aanvullende informatie of bevestiging aan gebruikers te vragen via de clientinterface:

- **Verzoeken om gebruikersinvoer**: Servers kunnen aanvullende informatie vragen wanneer dat nodig is voor tooluitvoering
- **Bevestigingsdialogen**: Vraag gebruikersgoedkeuring voor gevoelige of impactvolle handelingen
- **Interactieve workflows**: Maak het mogelijk voor servers om stapsgewijze gebruikersinteracties te creëren
- **Dynamische parameterverzameling**: Verzamel ontbrekende of optionele parameters tijdens tooluitvoering

Elicitation gebruikt de `elicitation/create` methode binnen een
`InputRequiredResult` om gebruikersinvoer te verzamelen via de interface van de client.
De host moet de relevante elicitation-capaciteit aankondigen. De host kan weigeren
of annuleren, en de server mag niet aannemen dat er een nieuwe poging zal volgen. Formulier-elicitation
mag geen wachtwoorden, tokens of andere gevoelige inloggegevens verzamelen.

**URL-modus-elicitation**: Servers kunnen een out-of-band webinteractie aanvragen.
De host toont de bestemming ter beoordeling aan de gebruiker; het voltooien van die interactie
is op zichzelf geen toestemming om een niet-gerelateerde toolactie uit te voeren. In deze
revisie verneemt de client de uitkomst door het oorspronkelijke verzoek opnieuw te proberen, niet
via `notifications/elicitation/complete`.

### Logboekregistratie

> **Verouderd in MCP `2026-07-28`:** Logboekregistratie blijft beschikbaar voor
> compatibiliteit, maar nieuwe implementaties moeten `stderr` met stdio en
> OpenTelemetry gebruiken voor gestructureerde observatie. Logboekregistratie kan
> worden verwijderd in de eerste specificatieherziening die op of na 28 juli 2027 wordt uitgebracht. Zie
> [Wat is veranderd in MCP: De specificatie van 2026-07-28](./mcp-2026-07-28.md).

**Logboekregistratie** stelt servers in staat om gestructureerde logberichten naar clients te sturen voor debugging, monitoring en operationele zichtbaarheid:

- **Ondersteuning voor debugging**: Servers kunnen gedetailleerde uitvoeringslogs leveren voor probleemoplossing
- **Operationele monitoring**: Statusupdates en prestatiestatistieken naar clients sturen
- **Foutmeldingen**: Gedetailleerde foutcontext en diagnostische informatie geven
- **Auditsporen**: Uitgebreide logs van serveractiviteiten en beslissingen aanmaken

Compatibiliteitslogging vereist `io.modelcontextprotocol/logLevel` binnen de context van het
oorspronkelijke verzoek `_meta`; zonder dit mag de server geen
`notifications/message`. `logging/setLevel` is verwijderd. Schrijf nooit diagnostische
logs naar de stdout van een stdio-server, die is gereserveerd voor protocolberichten.

## Informatiestroom in MCP

Het Model Context Protocol (MCP) definieert een gestructureerde stroom van informatie tussen hosts, clients, servers en modellen. Het begrijpen van deze stroom helpt te verduidelijken hoe gebruikersverzoeken worden verwerkt en hoe externe tools en gegevens worden geïntegreerd in modelantwoorden.

- **Host maakt een client aan**
  De host maakt voor een server een protocolclient aan via stdio of Streamable HTTP, de twee standaardtransporten. Voor aangepaste transporten is expliciete overeenstemming vereist; WebSocket is geen standaard-MCP-transport.

- **Versie- en mogelijkhedenverkenning**
  De client kan aanroepen `server/discover` om te achterhalen welke versies en mogelijkheden de server ondersteunt. Elk verzoek bevat de versie en clientmogelijkheden in `_meta`; er wordt geen initialisatiehandshake gebruikt om een sessie tot stand te brengen.

- **Gebruikersverzoek**  
  De gebruiker communiceert met de host (bijvoorbeeld door een prompt of opdracht in te voeren). De host coördineert het modelgesprek; de MCP-client vervangt de host niet en roept het model niet namens de host aan.

- **Gebruik van resources of tools**  
  - De client kan de server om extra context of resources vragen (zoals bestanden, databasevermeldingen of artikelen uit een kennisbank) om het begrip van het model te verdiepen.
  - Als het model een tool voorstelt (bijvoorbeeld om gegevens op te halen of een berekening uit te voeren), controleert de host de machtigingen en eventuele vereiste goedkeuring voordat de client de naam en argumenten naar de server stuurt.

- **Serveruitvoering**  
  De server ontvangt het verzoek om een resource of tool, voert de benodigde bewerkingen uit (zoals een functie uitvoeren, een database bevragen of een bestand ophalen), en stuurt de resultaten in een gestructureerd formaat terug naar de client.

- **Genereren van een antwoord**  
  De client stuurt het protocolresultaat terug naar de host. De host behandelt serverinhoud als niet-vertrouwde gegevens en bepaalt wat er in de interactie met het model wordt opgenomen.

- **Presentatie van het resultaat**  
  De host presenteert het antwoord van het model en relevante resultaten van tools of resources aan de gebruiker. MCP standaardiseert niet de API van de modelaanbieder of de gebruikersinterface van de host.

Deze stroom stelt MCP in staat geavanceerde, interactieve en contextbewuste AI-toepassingen te ondersteunen door modellen naadloos te verbinden met externe tools en databronnen.

## Protocolarchitectuur en lagen

MCP bestaat uit twee verschillende architectuurlagen die samenwerken om een volledig communicatieframework te bieden:

### Datalayer

De **Datalayer** implementeert het kern-MCP-protocol met **JSON-RPC 2.0** als basis. Deze laag definieert de berichtstructuur, semantiek en interactiepatronen:

#### Kerncomponenten

- **JSON-RPC 2.0-protocol**: Alle communicatie gebruikt een gestandaardiseerd JSON-RPC 2.0-berichtformaat voor methodeaanroepen, antwoorden en meldingen
- **Versiebeheer en ontdekking**: Verklaart de protocolversie en clientmogelijkheden per verzoek; `server/discover` maakt ondersteuning door de server bekend
- **Serverprimitieven**: Hiermee kunnen servers kernfunctionaliteit bieden via tools, resources en prompts
- **Clientinvoer**: Gebruikt MRTR om invoer bij de gebruiker uit te vragen (om aanvullende invoer te vragen); Sampling en Roots blijven verouderde compatibiliteitsfuncties
- **Meldingen**: Scheidt opt-in-abonnementen op wijzigingen van voortgang die verband houdt met verzoeken

#### Belangrijkste functies

- **Protocolversienegotiatie**: Gebruikt datumgebaseerde versiebeheer (YYYY-MM-DD) om compatibiliteit te waarborgen
- **Mogelijkheden ontdekken**: Clients kunnen servermogelijkheden ontdekken en in elk verzoek hun eigen mogelijkheden aangeven
- **Expliciete applicatiestatus**: Status wordt opgegeven via gewone argumenten, zoals een door de server uitgegeven winkelmand-handle, niet via verborgen protocolsessies; een handle vervangt nooit autorisatie

### Transportlaag

De **Transportlaag** beheert communicatiekanalen, berichtafbakening en authenticatie tussen MCP-deelnemers:

#### Ondersteunde transportmechanismen

1. **STDIO-transport**:
   - Gebruikt JSON-RPC, gescheiden door regeleinden, op standaardinvoer/uitvoer voor directe communicatie tussen processen
   - Geschikt voor lokale processen op dezelfde machine, zonder HTTP-listener
   - Wordt vaak gebruikt voor lokale MCP-serverimplementaties

2. **Streambare HTTP-transport**:
   - Gebruikt HTTP POST voor berichten van client naar server  
   - Geeft JSON of een verzoekgebonden Server-Sent Events (SSE) -reactie terug, een stroom van gebeurtenissen via HTTP; HTTP-clients moeten beide ondersteunen
   - Maakt communicatie met externe servers via netwerken mogelijk
   - Gebruikt de OAuth-autorisatiespecificatie van MCP voor beveiligde externe servers
   - Heeft geen zelfstandige GET-gebeurtenisstroom; wijzigingen waarvoor is aangemeld gebruiken een POST `subscriptions/listen` responsestroom

#### Transportabstractie

De transportlaag abstraheert communicatiedetails van de datalaag, waardoor hetzelfde JSON-RPC 2.0 berichtenformaat over alle transportmechanismen kan worden gebruikt. Deze abstractie maakt het mogelijk applicaties naadloos te laten schakelen tussen lokale en externe servers.

### Beveiligingsoverwegingen

MCP-implementaties moeten voldoen aan verschillende kritieke beveiligingsprincipes om veilige, betrouwbare en beveiligde interacties over alle protocolhandelingen heen te garanderen:

- **Toestemming en controle**: Gebruikers moeten uitdrukkelijk toestemming geven voordat gegevens worden geraadpleegd of bewerkingen worden uitgevoerd. Ze moeten duidelijk kunnen bepalen welke gegevens worden gedeeld en voor welke acties toestemming wordt verleend, ondersteund door intuïtieve gebruikersinterfaces om activiteiten te bekijken en goed te keuren.

- **Gegevensprivacy**: Gebruikersgegevens mogen alleen met uitdrukkelijke toestemming worden blootgesteld en moeten worden beschermd met passende toegangscontroles. MCP-implementaties moeten ongeoorloofde gegevensoverdracht voorkomen en ervoor zorgen dat de privacy tijdens alle interacties gewaarborgd blijft.

- **Veiligheid van tools**: Maak beschikbare tools en hun aanroepen zichtbaar, zorg dat gebruikers ze kunnen weigeren en bevestig gevoelige of ingrijpende bewerkingen. MCP vereist geen afzonderlijk bevestigingsvenster voor elke aanroep. Autorisatie aan de serverzijde blijft vereist, zelfs als een host de aanroep heeft goedgekeurd.

Dit zijn implementatieverantwoordelijkheden, geen garanties die alleen door
MCP te gebruiken worden geboden. Valideer voor HTTP `Origin`, koppel lokale ontwikkellisten aan
loopback en authenticeer beveiligde verzoeken. Zie de
[vereisten voor transportbeveiliging](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Codevoorbeelden: belangrijkste onderdelen

Deze complete stdio-servers stellen een `add` tool beschikbaar.
deterministisch: er zijn geen weer-API, inloggegevens of account bij een modelprovider nodig.
Elke SDK verwerkt framing, ontdekking, metadata per verzoek en resultaatenveloppen.
Gebruik een client die is geconfigureerd voor MCP `2026-07-28`, niet een `initialize`-only-client.
Dit zijn referentie-implementaties, geen vereisten voor de conceptuele
oefening. Volg voor een begeleide installatie de
[eerste serverles](../03-GettingStarted/01-first-server/README.md) in plaats daarvan;
deze biedt de omgeving en de testworkflow.

### .NET: attributen en dependency-injectie

Maak met .NET SDK 10 een consoleproject en voeg de vastgezette pakketten toe:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Vervang `Program.cs` door:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

Bouw met `dotnet build`. Configureer uw MCP-client om `dotnet` met
de gecompileerde `ConceptsServer.dll` als pad als argument te gebruiken. Gebruik de gecompileerde DLL
in plaats van `dotnet run` zodat builduitvoer stdout niet kan vervuilen.
Attributen beschrijven de tool; de .NET generic host registreert deze en beheert het
afsluiten van het serverproces. Deze .NET-hostingabstractie is niet de AI-host
die eerder in de les is beschreven.
De expliciet opgegeven protocolversie weigert verouderde initialisatie.

Bronnen: [C# SDK v2.4.0-snelstartgids](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
en [optie voor protocolversie](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: moderne serverfuncties

De Java-SDK verdeelt het moderne protocol in
`io.modelcontextprotocol.modern`. Een toolfunctie biedt zowel een lijstbewerking
als een naamopzoeking; het transport verzorgt het protocol zonder een initialisatie-
handshake.

Met JDK 25 en Maven maak je een lege projectmap en plaats je dit
`pom.xml` erin:

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

Maak de `src/main/java` mappen in het project en sla dit vervolgens op als
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

Bouw de klasse en kopieer de runtime-afhankelijkheden:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Configureer uw client om te starten `java` met argumenten `-cp`,
`target/classes;target/dependency/*`, en `AddServer`, waarbij de project
map als werkmap wordt gebruikt. Gebruik op Linux en macOS `:` in plaats van
`;` als scheidingsteken voor het classpath. De functie valideert argumenten voordat de
handler wordt uitgevoerd. Houd het proces actief met `start().block()` totdat stdin wordt gesloten.

Gebruik voor een Java-project op basis van een framework en bouwinstructies de
[eerste Java-serveroplossing](../03-GettingStarted/01-first-server/solution/java/README.md).
Bronnen: [moderne stdio-serverfixture](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
en [gevalideerde toolfunctie](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: type-hints en decorators

Gebruik Python 3.13.17 en het officiële `mcp` pakket, niet het afzonderlijke
externe `fastmcp` pakket:

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Voer de installatieopdracht uit met een recente pip-versie die ondersteuning biedt voor `--python`, of
activeer `.venv` en voer `python -m pip install "mcp==2.3.0"`.
Sla dit op als `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Configureer je client om de Python-interpreter van de virtuele omgeving te starten
met het absolute `server.py` pad. Typehints bepalen het argumentschema;
de decorator registreert de functie. Deze server ondersteunt moderne aanvragen;
de SDK ondersteunt ook oudere clients, dus configureer je client expliciet voor
`2026-07-28` bij het controleren van deze les.

Bron: [minimale server van Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
en [serverimplementatie](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: schema's en een serverfactory

Gebruik Node.js 26.14.0. Installeer in een lege map het modulaire server-
pakket en Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Sla dit op als `server.mjs` (de `.mjs` extensie maakt ES-modules mogelijk):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

Configureer uw client om te starten `node` met het absolute `server.mjs` pad.
`registerTool` koppelt een gevalideerd schema aan de implementatie ervan.
`serveStdio` selecteert modern serveergedrag; een server rechtstreeks verbinden met
`StdioServerTransport` is het verouderde pad in deze SDK, zelfs als een versie is
geconfigureerd. `legacy: "reject"` voorkomt onbedoelde terugval.

Bronnen: [registratievoorbeelden voor TypeScript SDK v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
en [modern stdio-toegangspunt](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Probeer dezelfde bewerking in verschillende talen

Als je al een moderne client hebt geconfigureerd, stuur dan `server/discover`, en `tools/list`, en roep `add`
aan met `{"a": 2, "b": 3}`. Het resultaat moet `5`voorstellen.
De SDK's kunnen een `content` primitief resultaat anders verpakken, dus inspecteer
`structuredContent` en, indien aanwezig, in plaats van aan te nemen dat elke SDK identieke tekst retourneert.
Stuur ook een niet-numeriek argument en bevestig dat dit mislukt in plaats van een
geslaagde som op te leveren. Inspecteer de door discovery ondersteunde versies en de daadwerkelijke aanvraag
metadata: alleen een actief proces bewijst niet welk protocol het aanbiedt.

Alle vier de inline servers gebruiken stdio en wachten op invoer van de client; als je er een in
een gewone terminal uitvoert, wordt er geen chatantwoord weergegeven. Gebruik stdout uitsluitend
voor MCP-berichten en stderr voor diagnostische meldingen. Als de client de
server niet kan starten, controleer dan het uitvoerbare bestand en het absolute pad naar het script of de DLL, de werkmap
en de geïnstalleerde SDK-versie. Als detectie mislukt, controleer dan of de
client gebruikt `2026-07-28` in plaats van de oudere initialisatiehandshake.
Bekijk de stderr-uitvoer van de server in plaats van aan te nemen dat een actief proces
reageert. Zie voor een begeleide client de
[clientles](../03-GettingStarted/02-client/README.md).

## Beveiliging en autorisatie

MCP bevat verschillende ingebouwde concepten en mechanismen voor het beheren van beveiliging en autorisatie door het protocol heen:

1. **Beheer van toolmachtigingen**:  
  Clients kunnen per verzoek of workflow opgeven welke tools een model mag gebruiken.
  Dit vermindert onbedoelde blootstelling aan het model, maar is geen serverzijdige toegangs-
  controle. De server moet de aanroeper bij elk verzoek onafhankelijk autoriseren.

2. **Authenticatie**:  
  Beveiligde externe servers volgen de MCP OAuth-autorisatiespecificatie.
  Valideer bearertokens voor de bedoelde resource en maak onderscheid tussen
  authenticatie (wie er belt) en autorisatie (wat diegene mag doen).

3. **Validatie**:  
  Elke tool definieert verwachte typen en beperkingen, en de server moet de
  argumenten valideren voordat ze worden uitgevoerd. Alleen schemavalidatie voorkomt geen injectie:
  gebruik geparametriseerde databasequery's, veilige subprocess-API's en expliciete padgrenzen
  in de implementatie.

4. **Snelheidsbeperking**:  
  Om misbruik te voorkomen en een eerlijk gebruik van serverresources te waarborgen, kunnen MCP-servers
  snelheidsbeperkingen instellen voor toolaanroepen en toegang tot resources. Snelheidslimieten kunnen
  worden toegepast per gebruiker, referentie, bewerking of globaal.

Door deze mechanismen te combineren biedt MCP een veilige basis voor het integreren van taalmodellen met externe tools en databronnen, terwijl gebruikers en ontwikkelaars fijne controle krijgen over toegang en gebruik.

## Protocolberichten en communicatiestroom

MCP-communicatie gebruikt gestructureerde **JSON-RPC 2.0**-berichten om duidelijke en betrouwbare interacties tussen hosts, clients en servers te faciliteren. Het protocol definieert specifieke berichtpatronen voor verschillende soorten handelingen:

### Belangrijkste berichttypen

#### Verzoekmetadata en ontdekking

- **Metadata per verzoek**: Elk `2026-07-28` verzoek is op zichzelf staand.
  Protocolversie en clientmogelijkheden in `_meta` zijn vereist. Client
  identiteit (`clientInfo`) is een SHOULD: de voorbeelden in deze cursus sturen deze mee als een
  conventie en accepteren verzoeken zonder deze. Alle drie zijn zelf opgegeven
  clientbeweringen, geen authenticatie; autoriseer nooit een verzoek op basis van
  hiervan. De `identity-is-optional` stap in het
  [3.17 wire-transcript](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  test dit.
- **`server/discover` Verzoek**: Haalt ondersteunde protocolversies, server
  identiteit, mogelijkheden en extensies op wanneer de client deze nodig heeft.
- **Streamable HTTP-headers**: HTTP-verzoeken bevatten `MCP-Protocol-Version` en
  `Mcp-Method`; `tools/call`, `resources/read`, en `prompts/get` bevatten ook
  `Mcp-Name`, overeenkomstig de `name` of resource `uri`. De protocolheader
  moet overeenkomen met de versiegegevens in de body.

De `initialize`/`notifications/initialized` handshake en sessie-ID's op protocolniveau behoren
tot eerdere protocolversies en maken geen deel uit van MCP `2026-07-28`.

#### Ontdekkingsberichten

- **`tools/list` Verzoek**: Ontdekt beschikbare tools van de server
- **`resources/list` Verzoek**: Lijst aanwezige bronnen (databronnen)
- **`prompts/list` Verzoek**: Haalt beschikbare prompttemplates op

#### Uitvoeringsberichten

- **`tools/call` Verzoek**: Voert een specifieke tool uit met opgegeven parameters
- **`resources/read` Verzoek**: Haalt content op van een specifieke bron
- **`prompts/get` Verzoek**: Haalt een prompttemplate met optionele parameters op

#### Invoeraanvragen aan de clientzijde

- **`elicitation/create`**: Server vraagt gebruikersinput via de client-
  interface tijdens het verwerken van een clientverzoek.
- **`sampling/createMessage`**: Verouderd serververzoek voor een LLM-completion.
- **`roots/list`**: Verouderd serververzoek voor clientfilesysteembreedtes.

Onder `2026-07-28` gebruiken server-naar-client invoerverzoeken het multi-ronde-vraag
`InputRequiredResult` patroon in plaats van te vertrouwen op een persistente sessie.

#### Meldingsberichten

Wijzigingsmeldingen vereisen een ondersteunde `subscriptions/listen` aanvraag met
het bijbehorende opt-infilter en een bevestiging. Ze worden niet uitgezonden
naar elke verbonden client:

- **`notifications/tools/list_changed`**: Server meldt client toolwijzigingen
- **`notifications/resources/list_changed`**: Server meldt client bronwijzigingen  
- **`notifications/prompts/list_changed`**: Server meldt client promptwijzigingen

Verzoekgebonden `notifications/progress` vereist een voortgangstoken van de
client en blijft gekoppeld aan het oorspronkelijke verzoek, niet aan de
wijzigingsabonnementsstroom. Voltooide cachebare resultaten voor ontdekking, lijst- en
resourceleesbewerkingen vereisen `ttlMs` en `cacheScope`; gebruik de geadverteerde
actualiteit en isoleer privé-caches op basis van de autorisatiecontext, niet alleen op basis van de
gebruiker. Cache geen tussentijdse MRTR-resultaten of resultaten van herhaalde pogingen die
`inputResponses` of `requestState`. Zie
[abonnementen](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
en [caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Berichtstructuur

Alle MCP-berichten volgen het JSON-RPC 2.0-formaat met:

- **Verzoekberichten**: Bevatten `id` en `method`; voor moderne MCP-verzoeken is ook `params._meta`vereist, hoewel de basisversie van JSON-RPC `params` optioneel maakt
- **Antwoordberichten**: Bevatten `id` en ofwel `result` of `error`  
- **Meldingsberichten**: Bevatten `method` en optionele `params` (geen `id` of antwoord verwacht)

Ook objecten met een succesvol resultaat vereisen `resultType`: `"complete"` voor een definitief
resultaat, of `"input_required"` voor een tussentijds MRTR-resultaat. Beschouw een ontbrekende
`resultType` als `"complete"` alleen van een server met een eerdere protocol
versie; een server van 2026-07-28 MOET dit versturen. Een client MOET een
`resultType` waarde die het niet herkent als ongeldig beschouwen. Protocolfouten
gebruiken een JSON-RPC `error`; een fout bij de uitvoering van een tool kan in plaats daarvan worden weergegeven als een afgerond
toolresultaat met `isError: true`. Beschouw geen van beide als geslaagde uitvoer.

Deze gestructureerde communicatie zorgt voor betrouwbare, traceerbare en uitbreidbare interacties die geavanceerde scenario's ondersteunen zoals realtime updates, toolketens en robuuste foutafhandeling.

### Taken-extensie

In MCP `2026-07-28` is Taken een officiële extensie in plaats van een experimentele
kernfunctie. Het gebruikt een herontworpen `tasks/get`, `tasks/update` en
`tasks/cancel` levenscyclus; `tasks/list` is verwijderd. De experimentele
`2025-11-25` Tasks API is niet achterwaarts compatibel met deze extensie. Zie
[Wat is veranderd in MCP: De specificatie van 2026-07-28](./mcp-2026-07-28.md).

**Taken** bieden duurzame uitvoering-omslagen voor uitgestelde resultaatsopvraging en
statustracking:

- **Langdurige operaties**: Houdt zware berekeningen, workflowautomatisering en batchverwerking bij
- **Uitgestelde resultaten**: Toont taakstatus en haalt resultaten op wanneer operaties zijn voltooid
- **Statusbijhouding**: Bewaakt voortgang van taken via gedefinieerde levenscyclusstadia
- **Meervoudige stappen operaties**: Ondersteunt complexe workflows die meerdere interacties omvatten

Taken wikkelen standaard MCP-verzoeken in om asynchrone uitvoeringspatronen mogelijk te maken voor operaties die niet onmiddellijk kunnen worden afgerond.

## Belangrijkste punten

- **Architectuur**: MCP gebruikt een client-serverarchitectuur waarin hosts meerdere clientverbindingen met servers beheren
- **Deelnemers**: Het ecosysteem omvat hosts (AI-toepassingen), clients (protocolconnectors), en servers (aanbieders van mogelijkheden)
- **Transportmechanismen**: Communicatie ondersteunt stdio (lokaal) en Streamable
  HTTP (op afstand); `2026-07-28` verwijdert de zelfstandige GET-gebeurtenisstroom
- **Kernprimitieven**: Servers stellen tools beschikbaar (uitvoerbare functies), bronnen (gegevensbronnen), en prompts (sjablonen)
- **Clientprimitieven**: Elicitation ondersteunt gebruikersinvoer, terwijl Sampling en
  Roots alleen behouden blijven als verouderde compatibiliteitsfuncties
- **Extensies**: De officiële Tasks-extensie biedt duurzame uitvoering
  wrappers voor langlopende bewerkingen
- **Protocolfundament**: Gebouwd op JSON-RPC 2.0 met datumgebaseerde versieaanduiding
  (huidig: `2026-07-28`)
- **Realtime mogelijkheden**: Ondersteunt opt-in-abonnementsmeldingen voor wijzigingen en voortgangsmeldingen die aan verzoeken zijn gekoppeld
- **Beveiliging voorop**: Expliciete toestemming van de gebruiker, bescherming van gegevensprivacy en beveiligd transport zijn essentiële vereisten

## Oefening

Oefen zonder iets te installeren:

1. Een gebruiker vraagt een assistent om 2 en 3 op te tellen. Identificeer de host, client, server,
   tool, invoer en resultaat in dit scenario.
2. Noem één actie die de host moet uitvoeren voordat een ingrijpende toolaanroep plaatsvindt.
3. Ontwerp een tool die nuttig is in jouw vakgebied. Noteer de naam en invoerparameters,
   de verwachte uitvoer en een situatie waarin een model de tool zou kunnen voorstellen.

**Controleer je werk:** De assistentapplicatie is de host, het MCP-component ervan
is de client en het rekenprogramma is de server. De `add` tool
ontvangt `2` en `3` en retourneert `5`. De host moet de actie tonen en vragen
om bevestiging wanneer deze gevoelig is of aanzienlijke gevolgen heeft; de server moet
het verzoek nog steeds autoriseren. Het antwoord van je eigen tool kan variëren.

---

## Wat volgt

Ga verder naar [de revisie van 2026-07-28](./mcp-2026-07-28.md) om
het huidige aanvraagmodel te begrijpen en oudere voorbeelden te herkennen. Bouw vervolgens een
[eerste server](../03-GettingStarted/01-first-server/README.md). De
[beveiligingsles](../02-Security/README.md) volgt op de inleidende praktische
reeks.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->