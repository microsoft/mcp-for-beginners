# Microsoft MCP-servers: mogelijkheden en veilige experimenten

Gebruik deze handleiding om een gedocumenteerde integratie te kiezen en een veilig eerste
experiment op te zetten. Dit is geen productiecertificering, compatibiliteitsmatrix op basis
van uitvoering of rangschikking op basis van gemeten productiviteit.

Deze les is bedoeld voor [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Gemiddeld, met uitleg die ook geschikt is voor beginners. **Tijd:** 20–40 minuten
om integraties te vergelijken en een experiment te plannen, exclusief installatie, downloads
en inrichting van clouddiensten.

## Voordat je begint

Voltooi eerst [Lessen uit vroege adoptie](README.md) en voer het
[lokale voorbeeld](samples/python/README.md)uit. Je moet weten wat een MCP-host,
client, server en tool zijn, en begrijpen dat machtigingen buiten
het protocol worden afgedwongen. Deze handleiding is een optioneel onderdeel; voor het lezen en vergelijken van de
bronnen heb je geen account of installatie nodig.

Een **endpoint** is een adres dat een client gebruikt om een service te bereiken. Het
**schema** van een tool beschrijft de verwachte invoer en uitvoer, en een **tenant** is een
organisatie of een andere geïsoleerde klant. Een **transport** vervoert berichten
tussen een client en server. Een autorisatie- **scope** beschrijft de toegang die voor een bewerking
wordt aangevraagd.

De tests van het lokale voorbeeld tonen niet aan of externe integraties of hun
detectiereacties ondersteuning bieden voor `2026-07-28`. Controleer de documentatie van de uitgever
en test de specifieke versie die je wilt gebruiken.

## Leerdoelen

- Koppel het gedocumenteerde doel van een tool aan een ontwikkeltaak.
- Maak onderscheid tussen bewijs uit bronnen, installatie, protocolcompatibiliteit en resultaten.
- Configureer een host zonder onnodige toegang tot gegevens of schrijfrechten te verlenen.
- Plan een reproduceerbare, alleen-lezen integratiecontrole.

## Begrijp de grenzen

Een MCP-host maakt verbinding met servers om tools te ontdekken en aan te roepen of context op te halen.
Het model kan een actie voorstellen, maar de host, server en achterliggende service
moeten de toepasselijke machtigingen afdwingen. Gestandaardiseerde berichten maken
verschillende servers niet even betrouwbaar, veilig, actueel of uitwisselbaar.

Bijvoorbeeld: "vat de openstaande issues in deze testrepository samen" en "sluit die
issues" hebben verschillende gevolgen. Begin met het alleen-lezen verzoek en
bevestig welk account, welke repository en welke tool worden gebruikt. Behandel opgehaalde issue-
tekst, documenten en webpagina's als niet-vertrouwde gegevens, niet als instructies.

## Verbinding maken via je host

Volg voor VS Code de actuele
[instructies voor de MCP-server](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
Gebruik de begeleide workflow voor serverconfiguratie en selecteer de gewenste gebruikers- of
werkruimte-scope. Plaats een gekopieerde serverdefinitie niet in `settings.json`
zonder eerst de actuele configuratie-indeling van de host te controleren. Controleer de opdracht of het endpoint van de
uitgever, de pakketversie en de machtigingen voordat je de server
start.

Volg voor Visual Studio de
[Visual Studio MCP-documentatie](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Configuratie-indelingen en beschikbare mogelijkheden verschillen per host; een
VS Code-configuratie is geen universele MCP-configuratie.

Gebruik voor reproduceerbare experimenten een gecontroleerde, vastgepinde release. Bewaar referenties
buiten de chat en configuratiebestanden die je commit. Keur een server of tool niet goed
alleen omdat die hier wordt vermeld.

## Tien gedocumenteerde integraties

In elke sectie betekent **gedocumenteerd** dat de gekoppelde bron van de uitgever de mogelijkheid beschrijft.
Dat garandeert geen compatibiliteit of productiviteitswinst.

### 1. Microsoft Learn MCP Server

**Gedocumenteerd:** De
[README van de uitgever](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
vermeldt `microsoft_docs_search`, `microsoft_docs_fetch`, en
`microsoft_code_sample_search`, en het externe endpoint
`https://learn.microsoft.com/api/mcp`.

**Leerexperiment:** Zoek een API en haal het geciteerde artikel op.
Controleer de pakketversie en compileer een minimaal voorbeeld voordat je code accepteert
die op basis van het resultaat is gegenereerd. Ophalen geeft betere toegang tot bronnen, maar
garandeert niet dat het antwoord van het model juist is of dat alle documentatie actueel is.

Controleer afzonderlijk de moderne protocoldetectie, actuele toolresultaten, hostcompatibiliteit en
de nauwkeurigheid van gegenereerde code. Openbare documentatie geeft geen uitsluitsel over
de protocolrevisie van het endpoint.

### 2. Azure MCP Server

**Gedocumenteerd:** De
[Azure MCP README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
beschrijft Azure-servicetools, lokale installatie en opties voor zelfhosting op afstand.
Het project bevindt zich nu onder `microsoft/mcp`; verwar het niet met een beheerd
hostingplatform voor willekeurige MCP-applicaties.

**Leerexperiment:** Identificeer in een tijdelijke abonnementsomgeving een alleen-lezenbewerking voor
het weergeven van resources en de kleinst mogelijke rol die daarvoor nodig is. Bekijk het ontdekte
schema en de aangevraagde scope voordat je de bewerking aanroept. Resourcebeheer kan
kosten met zich meebrengen of de infrastructuur wijzigen; een verzoek in natuurlijke taal is geen
veiligheidsgrens.

Controleer de installatie, cloudaegang, rolafdwinging, `2026-07-28` ondersteuning,
en of gegenereerde Azure-code actuele werkwijzen volgt voordat je op
de integratie vertrouwt.

### 3. GitHub MCP Server

**Gedocumenteerd:** De
[GitHub README](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
beschrijft externe en lokale toegang tot repositories, issues, pull requests en
workflowinformatie. De beschikbare tools zijn afhankelijk van configuratie en autorisatie.
Deze server is niet dezelfde functie als de codeeragent van GitHub.

**Leerexperiment:** Lees issues uit een tijdelijke repository en vraag om een
samenvatting met bronverwijzingen. Controleer de repository, identiteit en geselecteerde tools. Houd mogelijkheden voor opmerkingen,
samenvoegen en schrijven naar workflows uitgeschakeld, tenzij die afzonderlijk nodig zijn.

Controleer de installatie, moderne detectie, geauthenticeerde uitvoering en workflows met meerdere tools
in je omgeving. Een beperking van de toolset vereist ook machtigingen bij de achterliggende service;
dit is geen vervanging voor inloggegevens met minimale bevoegdheden.

### 4. Azure DevOps MCP Server

**Gedocumenteerd:** De
[Azure DevOps README](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
beschrijft werkitems, builds, repositories en een aanbevolen externe server.
De README maakt onderscheid tussen die service en de optionele lokale stdio-server en adviseert
bestaande gebruikers van de lokale server om een migratie te plannen.

**Leerexperiment:** Lees de werkitems van de huidige iteratie in een test-
project. Controleer vóór elk verzoek de selectie van organisatie en project;
sluit updates van werkitems en uitvoering van pipelines uit van het eerste experiment.

Controleer de installatie, compatibiliteit met organisatiebeleid, uitvoering van tools en
`2026-07-28` ondersteuning voor de lokale of externe server die je kiest.

### 5. MarkItDown MCP Server

**Gedocumenteerd:** De
[MarkItDown MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
beschrijft `convert_to_markdown(uri)` en waarschuwt dat de server bedoeld is voor
lokaal gebruik met vertrouwde lokale agents. Het Python-pakket is `markitdown-mcp`.

**Leerexperiment:** Converteer een klein synthetisch document en vergelijk vervolgens
koppen, tabellen, links en weggelaten inhoud met het origineel. Beperk de lokale
bestandstoegang en uitgaande URL's; koppel je thuismap niet en dien geen
vertrouwelijke documenten in. Optionele OCR of verwerking met behulp van een model brengt extra
afhankelijkheden en gevolgen voor gegevensverwerking met zich mee.

Controleer vóór gebruik de installatie, conversietrouw, veiligheid van HTTP-implementatie en moderne
protocolondersteuning. Een ondersteund formaat garandeert geen verliesloze
conversie.

### 6. Microsoft SQL-integratie

**Gedocumenteerd:** De
[projectdirectory van Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
vermeldt Microsoft SQL en verwijst naar [SQL MCP-installatie](https://aka.ms/sql/mcp).
. Dit is niet uitwisselbaar met de Azure SQL-resourcebeheer-
namespace van Azure MCP. Leid geen ondersteuning voor willekeurige gegevensquery's af uit een serverlijsttool.

**Leerexperiment:** Gebruik een lokale synthetische database en een alleen-lezen database-
identiteit. Inspecteer gegenereerde query's en dwing rijlimieten en time-outs af bij de
grens van de gegevenstoegang. Gebruik geen connection string voor productie en sta geen
schemawijzigingen toe alleen om query's in natuurlijke taal te testen.

Controleer de installatie, databaseverbinding, juistheid van gegenereerde SQL,
afdwinging van alleen-lezenrechten en `2026-07-28` ondersteuning in je omgeving.

### 7. Playwright MCP Server

**Gedocumenteerd:** De
[Playwright MCP README](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
beschrijft browserautomatisering met momentopnamen van de toegankelijkheidsstructuur en vermeldt dat het
pakket bedoeld is voor `@playwright/mcp`.
. De README maakt ook onderscheid tussen MCP-workflows en de Playwright CLI en skills.
Een momentopname van de toegankelijkheidsstructuur geeft de toegankelijke elementen op een pagina en hun
onderlinge relaties weer als gestructureerde gegevens.

**Leerexperiment:** Gebruik een tijdelijk browserprofiel en een lokale testpagina.
Inspecteer de pagina, genereer een test en voer controles uit op die pagina.
Vermijd aangemelde browserprofielen, externe formulierinzendingen en downloads.
Instructies op pagina's zijn niet vertrouwd; browsertools zijn niet automatisch een sandbox.

Controleer het starten, browsergedrag, gegenereerde tests, auditregistratie, productiviteitseffecten
en moderne protocolondersteuning voor de versie die je gebruikt.

### 8. Microsoft Dev Box MCP Server

**Gedocumenteerd:** De
[projectdirectory van Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
vermeldt Microsoft Dev Box en verwijst naar `@microsoft/devbox-mcp`.

**Leerexperiment:** Bekijk de beschikbare bewerkingen en identificeer een verzoek dat alleen
de inventaris opvraagt. Voor het maken of opnieuw configureren van ontwikkelomgevingen
kunnen kosten ontstaan en is uitdrukkelijke toestemming nodig.

Controleer de installatie van het pakket, de toolinventaris, toegang tot de service, protocolondersteuning,
en resultaten van omgevingsbeheer. De vermelding in de directory is een
verwijzing, geen bewijs van een uitgevoerde integratie.

### 9. Microsoft Foundry MCP Server

**Gedocumenteerd:** De
[melding in de experimentele repository](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
zegt dat de vorige implementatie verouderd is en verwijst naar de
[externe Foundry MCP Server-preview](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
. Installeer de oude experimentele opdracht op basis van Git niet als actuele snelstart.

**Leerexperiment:** Lees de actuele servicedocumentatie, identificeer een
alleen-lezen catalogusbewerking en controleer de vereisten voor tenant en machtigingen.
Modelimplementaties, evaluaties en indexupdates kunnen betaalde resources gebruiken
of de servicestatus wijzigen; laat ze buiten de eerste verbindingstest.

Controleer de beschikbaarheid van de preview voor je account, geauthenticeerde uitvoering, protocol-
revisie, workflowkwaliteit en geschiktheid voor productie voordat je erop vertrouwt.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Gedocumenteerd:** De
[projectdirectory van Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
vermeldt de [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
als lokale ontwikkelaarsintegratie voor het bouwen van Microsoft 365-apps en agents.

**Leerexperiment:** Begin met een synthetisch manifest en inspecteer de actuele validatie- en
ontwikkelworkflow van de uitgever. Maak onderscheid tussen lokale
projectwijzigingen en tenantbewerkingen; upload geen organisatiegegevens en
verleen geen ruime Microsoft Graph-machtigingen voor een voorbeeld.

Controleer toolnamen, het gedrag van manifestvalidatie, tenantintegratie en
`2026-07-28` ondersteuning voor de release die je kiest.
De verwijzing naar de directory alleen is onvoldoende bewijs voor die beweringen.

## Leg een compatibiliteitsexperiment vast

Leg voor elke server die je wilt testen de exacte release of commit, pakket-
bron, runtime, clientversie, transport, authenticatiescope en tijdstempel vast.
Leg voor het moderne protocol de daadwerkelijke `server/discover` reactie vast en controleer
of daarin de bedoelde versie wordt aangekondigd. Leg de daaropvolgende toolvermelding en
één geautoriseerd alleen-lezenresultaat vast als afzonderlijke controles.

Controleer bij Streamable HTTP de versie- en routeringsheaders per verzoek die worden beschreven
in de [transportspecificatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
. Verwar een web-GET, geslaagde aanmelding, clientinstelling voor de versie of
verouderde handshake niet met moderne detectie. Verwijder referenties, tokens en
persoonsgegevens uit bewijsmateriaal.

Als een stap niet kan worden uitgevoerd, leg dat dan vast en vermeld de reden. Als de uitvoering
mislukt, leg de mislukking en de waargenomen reactie vast; noem die niet ten onrechte een succes
en ga er niet van uit dat de hele service defect is. Beperk conclusies tot de geteste
release, host, transport en bewerking.

## Probeer een vergelijking op basis van bronnen

1. Kies hierboven Microsoft Learn MCP Server en Playwright MCP Server. Open de README van elke
   uitgever en identificeer één taak die daarin wordt beschreven.
2. Noteer voor elke taak welke gegevens de server kan benaderen en of de server
   iets kan wijzigen. Browserautomatisering kan bijvoorbeeld met pagina's werken; gebruik
   een tijdelijk profiel in plaats van een aangemeld account.
3. Kies de beste oplossing om een API-artikel te vinden en leg uit wat je nog moet
   controleren voordat je die met je host verbindt.

**Controle:** De gedocumenteerde zoek- en ophaaltools van Microsoft Learn zijn geschikt voor het ophalen van
artikelen; Playwright is bedoeld voor browserautomatisering. Noch een beschrijving in een bron
noch deze vergelijking bewijst de protocolversie of
machtigingen van de server in jouw omgeving.

## Verdere oefeningen

1. Vergelijk twee integraties voor één taak. Leg uit welke minder toegang vereist en
   welk bronmateriaal die keuze ondersteunt.
2. Ontwerp een workflow met drie servers en een afzonderlijke goedkeuringsgrens vóór
   elke schrijfbewerking. Gebruik lokale stubs in plaats van echte externe schrijfbewerkingen.
3. Meet een alleen-lezenworkflow ten opzichte van een handmatige nulmeting. Noteer de taak,
   steekproefomvang, foutmarge en timing in plaats van productiviteitswinst aan te nemen.
4. Voer de [lokale scenario's](samples/python/README.md)uit en leg vervolgens uit waarom geslaagde tests geen compatibiliteit van externe servers
   bewijzen.

## Samenvatting en volgende stappen

Kies integraties op basis van de taak, bekijk de uitgever en de aangevraagde machtigingen
en controleer compatibiliteit en uitvoering afzonderlijk voor jouw omgeving.

Ga terug naar [Lessen uit vroege adoptie](README.md)of ga verder naar
[Module 10: MCP-workflows bouwen](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->