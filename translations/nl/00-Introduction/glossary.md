# MCP-woordenlijst

Gebruik deze woordenlijst als een term onbekend is en ga daarna terug naar de
[studiegids](../study_guide.md) of de [inleiding](./README.md).
De definities beschrijven MCP, niet de interface van een specifieke hosttoepassing.
De laatste drie vermeldingen zijn namen van Microsoft Foundry-producten en een cursuspatroon.

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
De onderstaande protocolverwijzingen zijn gecontroleerd op 3 december 2026.

## Een term zoeken

[MCP](#model-context-protocol-mcp), [Host](#host), [Client](#client),
[Server](#server), [LLM](#large-language-model-llm), [Agent](#agent),
[Tool](#tool), [Resource](#resource), [Prompt](#prompt),
[Context](#context), [Transport](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Schema](#schema), [SDK](#software-development-kit-sdk),
[Detectie](#discovery), [Mogelijkheid](#capability),
[Verzoekmetadata](#request-metadata), [Resultaattype](#result-type),
[Stateless](#stateless), [Elicitation](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Extensie](#extension),
[Taak](#task), [Authenticatie](#authentication),
[Autorisatie](#authorization), [OAuth](#oauth), [Token](#access-token),
[Scope](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Promptinjectie](#prompt-injection), [Toolannotatie](#tool-annotation),
[Paginering](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Embedding](#embedding), [Roots](#roots), [Sampling](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[MCP-bridge](#mcp-bridge)

## Model Context Protocol (MCP)

Een open protocol voor het uitwisselen van context en het aanroepen van mogelijkheden tussen
toepassingen en servers. MCP standaardiseert de grens tussen client en/server, niet de
API die wordt gebruikt om een model aan te roepen. Begin met de [inleiding](./README.md).

## Host

De toepassing die de gebruikersinterface, modeltoegang, machtigingen
en MCP-clients coördineert. Een editor kan bijvoorbeeld een host zijn. De host bepaalt of
een door het model voorgestelde toolaanroep wordt verzonden; het model is zelf niet de MCP-client.

## Client

Een protocolcomponent die door een host wordt gemaakt om met één MCP-server te communiceren.
Een host kan meerdere clients beheren, elk gekoppeld aan een andere server.
Lees meer over het onderscheid in [kernconcepten](../01-CoreConcepts/README.md).

## Server

Een lokaal proces of externe service die MCP-mogelijkheden beschikbaar stelt, zoals tools,
resources en prompts. Een rekenmachine-server kan een `add` tool aanbieden zonder
een LLM uit te voeren. Probeer de [eerste server](../03-GettingStarted/01-first-server/README.md).

## Groot taalmodel (LLM)

Een model dat taal verwerkt en genereert. Een toepassing kan een LLM
toolbeschrijvingen geven en vragen om aanroepen voor te stellen. De toepassing houdt nog steeds de controle over
de uitvoering en over welke resultaten met het model worden gedeeld.

## Agent

Een toepassingsworkflow die een model helpt acties te kiezen om een doel te bereiken.
Een agent kan MCP-tools gebruiken, maar MCP definieert de planningscyclus niet en
verleent niet automatisch toestemming om te handelen.

## Tool

Een benoemde bewerking die een client kan aanroepen met gestructureerde argumenten, zoals
`add(a, b)` of een documentzoekopdracht. Tools kunnen neveneffecten hebben. Een invoerschema
beschrijft geldige argumenten; het verleent geen toestemming om ze uit te voeren.

## Resource

Gegevens die een server via een URI beschikbaar stelt, zoals een document of databaseschema.
Een resourcesjabloon beschrijft een verzameling URI's met parameters. Kennis van een
resource-URI geeft geen toegang tot de inhoud ervan.

## Prompt

Bij gewoon AI-gebruik: invoer of instructies die aan een model worden gegeven. Een **MCP-prompt**
is een door een server verstrekt herbruikbaar berichtsjabloon dat een client kan ophalen,
eventueel met argumenten. Een prompt ophalen roept op zichzelf geen model aan.
Vergelijk [tools, resources en prompts](../04-PracticalImplementation/README.md).

## Context

Informatie die wordt verstrekt om een model of toepassing te helpen een taak uit te voeren, zoals een
fragment uit een document of een toolresultaat. Context is niet automatisch betrouwbaar en
heeft geen voorrang op machtigingen. Verken
[expliciete context](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Transport

Het mechanisme waarmee protocolberichten worden verzonden. MCP definieert stdio- en Streamable
HTTP-bindingen; beide hebben dezelfde kernsemantiek voor berichten. Bekijk het officiële
[transportoverzicht](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Standaardinvoer en standaarduitvoer, gebruikt om berichten uit te wisselen met een
door de client gestart subprocess. Stuur diagnostische logboeken naar de standaardfoutstroom (`stderr`),
en niet naar de standaarduitvoer van het protocol (`stdout`). Probeer de
[stdio-les](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

Het standaard HTTP-transport voor MCP. Elk bericht is een HTTP POST naar een MCP-
eindpunt; een antwoord kan JSON zijn of een SSE-stream die aan het verzoek is gebonden. Er is geen
MCP-protocolsessie vereist. Probeer
[HTTP-streaming](../03-GettingStarted/06-http-streaming/README.md).

## Serververzonden gebeurtenissen (SSE)

Een HTTP-antwoordformaat voor het streamen van gebeurtenissen vanaf een server. Streamable HTTP
kan SSE-framing gebruiken; dat is niet hetzelfde als het verouderde HTTP+SSE-transport.
Een SSE-antwoord bewijst niet dat een model gegenereerde tekst streamt.

## JSON-RPC

Een gestructureerd berichtformaat voor verzoeken, antwoorden, fouten en meldingen.
MCP gebruikt JSON-RPC 2.0. Een verzoek heeft een ID zodat het bijbehorende antwoord kan worden gevonden; een
melding vraagt niet om een antwoord.

## Schema

Een machineleesbare beschrijving van een gegevensstructuur. Schema's voor toolinvoer gebruiken
JSON Schema om argumenten te beschrijven, zoals vereiste eigenschappen en getaltypen.
Validatie controleert de structuur, niet of een bewerking is toegestaan.

## Softwareontwikkelingskit (SDK)

Een bibliotheek met ondersteunende tools voor het implementeren van een client of server in een
programmeertaal. Versies van SDK-pakketten en revisies van de MCP-specificatie
zijn verschillende identificaties. Controleer de afhankelijkheden en ondersteunde
protocolrevisie van het voorbeeld afzonderlijk in [Aan de slag](../03-GettingStarted/README.md).

## Detectie

De versies en mogelijkheden vinden die een server aankondigt via
`server/discover`. Detectie is geen authenticatie, en aangekondigde ondersteuning is geen
toestemming om een tool aan te roepen. Zie
[serverdetectie](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Mogelijkheid

Een verklaring dat een client of server een functie ondersteunt. Clients nemen hun
mogelijkheden op in elk verzoek; servers maken die van hen bekend via detectie.
Voor een optionele functie is de toepasselijke ondersteuning aan beide kanten vereist.
Zie de officiële [architectuur](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Verzoekmetadata

Protocolinformatie die wordt meegestuurd in de `_meta` velden van een verzoek, waaronder de
versie en clientmogelijkheden. Streamable HTTP neemt geselecteerde velden ook over in headers.
Metadata bewijst niet de identiteit van de aanroeper.

## Resultaattype

Het `resultType` veld dat het soort geslaagd protocolresultaat aangeeft,
zoals `complete` of `input_required`. Een JSON-RPC-fout is een afzonderlijke fout
in het antwoord, geen geslaagd resultaat. Lees meer in de
[les over protocolfuncties](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Stateless

Elk protocolverzoek staat op zichzelf en is niet afhankelijk van een eerdere
initialisatiehandshake of protocolsessie. Toepassingen kunnen de status nog steeds
expliciet beheren, bijvoorbeeld via geautoriseerde handles. Stateless betekent niet
dat elke bewerking herhaalbaar is of veilig opnieuw kan worden geprobeerd.

## Elicitation

Een manier waarop een server als onderdeel van een antwoord aanvullende gebruikersinvoer kan opvragen.
De host toont het verzoek en verzamelt goedgekeurde invoer. In het huidige
protocol gebeurt dit volgens het MRTR-patroon, niet via een ongevraagde callback van de server.

## Verzoeken met meerdere retourrondes (MRTR)

Een patroon waarbij een server `input_required`terugstuurt, de client de
gevraagde invoer ophaalt en de bewerking opnieuw probeert met invoerreacties
en een ondoorzichtige verzoekstatus. Het nieuwe verzoek moet nog steeds geautoriseerd zijn.
Zie de officiële [MRTR-definitie](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Extensie

Een optionele toevoeging aan MCP waarvoor expliciete ondersteuning van de mogelijkheid vereist is.
Extensies zijn niet automatisch beschikbaar in elke host of server.
Voorbeelden zijn Tasks en MCP Apps; zie het
[specificatieoverzicht](https://modelcontextprotocol.io/specification/2026-07-28).

## Taak

In de optionele Tasks-extensie: een langlopende bewerking die wordt weergegeven door een
handle waarmee een client de voortgang kan controleren en het resultaat kan ophalen.
Dit is niet hetzelfde als een gewone toolaanroep of een oefening in een lesprogramma.
Lees eerst de [kernconcepten](../01-CoreConcepts/README.md) voordat je de extensie gebruikt.

## Authenticatie

Vaststellen wie of wat een verzoek doet. Zo kan het valideren van een inloggegeven
de identiteit van een aanroeper vaststellen. Dit verschilt van bepalen welke
specifieke bewerking die identiteit mag uitvoeren.

## Autorisatie

Bepalen waartoe een geauthenticeerde aanroeper toegang heeft of wat deze mag doen. Pas dit toe op elke
bewerking en opgevraagde resource, niet alleen bij het tot stand brengen van de verbinding.
Begin met [MCP-beveiliging](../02-Security/README.md).

## OAuth

Een raamwerk voor gedelegeerde toegang met toegangstokens. In de HTTP-
autorisatiestroom van MCP is de MCP-server een beschermde resource-server en verkrijgt de MCP-
client tokens van een autorisatieserver. OAuth op zichzelf is geen protocol voor
aanmelden; OpenID Connect voegt een identiteitslaag toe.
Zie [MCP-autorisatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
en de [OAuth-oefening](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Toegangstoken

Een inloggegeven dat aan een beschermde service wordt aangeboden. Een server moet het
token valideren, inclusief de uitgever, beoogde doelgroep, vervaldatum en toepasselijke
machtigingen. Registreer nooit tokens en stuur een token dat voor de ene service bedoeld is niet als snelle oplossing door naar
een andere service.

## Scope

Een benoemde machtiging die wordt aangevraagd of verleend via een autorisatiestroom.
Een scope beperkt de toegang; deze vervangt niet de controles op de specifieke gegevens of
bewerking. Vraag alleen de benodigde machtigingen aan.

## Bewijssleutel voor code-uitwisseling (PKCE)

Een OAuth-beveiligingsmaatregel die een autorisatiecode-uitwisseling koppelt aan een
door de client gegenereerd geheim dat een codeverificator wordt genoemd. Het autorisatieverzoek verstuurt
een afgeleide challenge; het tokenverzoek bewijst dat de verificator bekend is.
MCP-autorisatie gebruikt de S256-challengemethode.

## JSON Web Token (JWT)

Een formaat voor het weergeven van claims, vaak gebruikt voor toegangstokens. Een ondertekende JWT
is niet betrouwbaar alleen omdat deze kan worden gedecodeerd: controleer de handtekening, uitgever,
doelgroep, vervaldatum en toepasselijke machtigingen voordat je deze accepteert.
Zie [eenvoudige authenticatie](../03-GettingStarted/11-simple-auth/README.md).

## Client-ID-metadatadocument (CIMD)

Een OAuth-clientmetadatadocument dat wordt opgehaald via een HTTPS-URL als client-ID.
De autorisatieserver valideert het document en de geregistreerde omleidings
locaties. Het document beschrijft een client; het verleent geen toegang tot gegevens.
Zie [MCP-autorisatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Dynamische clientregistratie (DCR)

Een OAuth-mechanisme voor het programmatisch registreren van een client. DCR is verouderd
in MCP 2026-07-28; nieuwe integraties moeten waar passend Client-ID-metadatadocumenten
of preregistratie gebruiken. Het
[vergelijkingsvoorbeeld](../02-Security/samples/cimd-dcr-auth/README.md)
behoudt een verouderde werkwijze om ervan te leren, niet als standaard voor nieuw werk.

## Promptinjectie

Niet-vertrouwde inhoud die probeert een model of toepassing af te leiden van de beoogde
instructies. Een opgehaalde pagina of een toolresultaat kan zulke
inhoud bevatten. Behandel externe tekst als gegevens en dwing machtigingen buiten het model af.
Verken [beveiligingsmaatregelen](../02-Security/mcp-security-controls.md).

## Toolannotatie

Metadata-aanwijzingen over een tool, zoals `readOnlyHint`, `destructiveHint`, of
`idempotentHint`. Aanwijzingen helpen een client om aanroepen toe te lichten of af te handelen; ze zijn geen
beveiligingsmaatregel en bewijzen niet dat een tool veilig is.

## Paginering

Een begrensd deel van een lijst teruggeven met een cursor voor een volgende pagina.
Zo wordt de omvang van antwoorden beperkt en kunnen clients de rest bewust ophalen.
Probeer [paginering](../04-PracticalImplementation/pagination/README.md).

## Generatie met retrieval-augmentatie (RAG)

Een toepassingspatroon waarbij relevante informatie wordt opgehaald en aan
een model wordt verstrekt voordat er een antwoord wordt gegenereerd. MCP kan tools of gegevens voor het ophalen van informatie beschikbaar stellen,
maar definieert of garandeert niet de kwaliteit van een RAG-pipeline.
Ontdek de [labs voor databases en RAG](../11-MCPServerHandsOnLabs/README.md).

## Embedding

Een numerieke representatie van inhoud die wordt gebruikt voor bewerkingen zoals zoeken op basis van overeenkomst.
Overeenkomst is geen bewijs van juistheid of toestemming om een resultaat te openen.
Probeer [semantisch zoeken](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

Een verouderde MCP-functie om relevante bestandssysteemlocaties te beschrijven.
Roots waren informatief en vormden geen grens voor toegangsbeheer. Geef voor nieuw werk goedgekeurde paden door via
toolargumenten, resource-URI's of serverconfiguratie,
en handhaaf de toegangsbeveiliging onafhankelijk daarvan.

## Sampling

Een verouderde MCP-functie waarmee een server een client kon vragen om tekst te genereren
met een model. Dit betekent niet dat gewone modelgeneratie verouderd is.
Gebruik voor nieuwe serverintegraties een expliciet geautoriseerde API van een modelprovider;
zie [generatie rechtstreeks via een provider](../05-AdvancedTopics/mcp-sampling/README.md).
Het officiële [register van verouderde functies](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
maakt onderscheid tussen verouderde en verwijderde functies.

## Foundry Toolkit

Microsoft Foundry Toolkit voor Visual Studio Code: een extensie voor het bouwen
en testen van agents, modellen en MCP-servers in je editor. Het is een
ontwikkeltool, geen MCP-eindpunt, maar kan wel startcode genereren
voor een [Foundry Toolbox](#foundry-toolbox). Het is geen [MCP-bridge](#mcp-bridge).
Probeer de [les over Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
of lees het [overzicht op Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Een beheerd MCP-eindpunt in een Microsoft Foundry-project. Het biedt agents één
eindpunt voor allerlei tools, zoals MCP-servers, OpenAPI, A2A en zoeken op het web,
en vereist betaalde (Azure-resources). Een tool met de markering `require_approval=always`
blokkeert `tools/call`; de code van de agent moet eerst de gebruiker om toestemming vragen.
Compatibiliteit met MCP 2026-07-28 is niet getest
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Vergelijk [Foundry Toolkit](#foundry-toolkit) en [MCP-bridge](#mcp-bridge), of
lees het [overzicht van Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP-bridge

In deze cursus is hostcode de code die de tools van een MCP-server aan een Foundry-agent aanbiedt
als functietools. De host controleert een toelatingslijst, vraagt je om elke
aanroep goed te keuren, voert deze uit met een MCP-client en retourneert het resultaat. Dit is een patroon uit de cursus,
geen Microsoft-product, en verschilt van
[Foundry Toolbox](#foundry-toolbox) en [Foundry Toolkit](#foundry-toolkit).
Bekijk [les 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
en [functieaanroepen in Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Blijf leren

Ga terug naar het [leertraject in vijf fasen](../study_guide.md#five-stage-learning-path)
of [kernbegrippen](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->