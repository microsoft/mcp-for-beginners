# Best practices voor MCP-ontwikkeling

[![Videoles over best practices voor MCP-ontwikkeling](../../../translated_images/nl/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

De video is aanvullend. Gebruik de versiegebonden richtlijnen en uitvoerbare voorbeelden
hieronder voor het actuele protocol.

## Overzicht

Bouw betrouwbare Model Context Protocol (MCP) -tools door drie dingen te controleren:
de berichten tussen client en server, het gedrag van je toepassing en de
externe services die deze aanroept. Een geslaagde unitt est bewijst op zichzelf niet dat een
client en server kunnen communiceren of dat een implementatie klaar is voor productie.

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
De les bevat een lokale Python MCP-server en -client, plus een optionele SQLite-
oefening voor betrouwbaarheid. De voorbeelden gebruiken fictieve gegevens en vereisen geen cloud-
account of API-sleutel voor een model.

**Niveau:** Gemiddeld. **Duur:** 20–40 minuten, exclusief installatie en downloads.

## Voordat je begint

Voltooi [Praktische implementatie](../04-PracticalImplementation/README.md)
of een gelijkwaardige oefening met je eerste MCP-server en -client. Je moet vertrouwd zijn
met Python-functies, JSON-objecten, opdrachtregelprogramma's en MCP-termen
*client*, *server*, en *tool*. Je hebt geen ervaring met implementaties voor productie nodig.

Begin met de documentopzoeking hieronder en gebruik vervolgens de tests om elke
praktijk aan een waarneembaar resultaat te koppelen. Kies na de kennistoets de
optionele les over betrouwbaarheid of ga verder met de casestudy's.

## Leerdoelen

Na deze les kun je:

- Gerichte tools ontwerpen met begrensde invoer en gestructureerde uitvoer.
- Protocolfouten onderscheiden van fouten tijdens de uitvoering van tools.
- Tools combineren zonder fouten te verbergen of onzekere schrijfbewerkingen te herhalen.
- Het gedrag van toepassingen, de communicatie tussen client en server en ruwe berichten
  afzonderlijk testen.
- Toegangsbeheer, monitoring, caching en prestatietests plannen zonder
  een oefening te verwarren met een implementatie voor productie.

## Kernprincipes van MCP

MCP gebruikt JSON-RPC 2.0 (aanvragen identificeren een methode en hebben een ID om
het antwoord te koppelen), niet een gestandaardiseerde verzameling REST-routes zoals
`GET /tools` of `POST /mcp/execute`. Gebruik voor Streamable HTTP JSON-RPC-methoden
naar het MCP POST-eindpunt van de server. Wissel bij stdio berichten uit die door regeleinden zijn gescheiden,
via de standaardinvoer- en standaarduitvoerstromen van het serverproces.

Een SDK (software development kit) biedt code voor het implementeren van een client of
server. Een schema beschrijft de vorm en beperkingen van invoer of uitvoer.
Autorisatie bepaalt of een geïdentificeerde aanroeper een actie mag uitvoeren.
Een bewerking is *idempotent* wanneer herhaling ervan het effect niet opnieuw uitvoert.

### Begin met discovery en een toolaanroep

Het lokale voorbeeld verderop in deze les volgt deze stappen:

1. De client vraagt de server welke protocolversies en mogelijkheden deze
   aanbiedt. Deze stap heet *discovery* en maakt gebruik van `server/discover`.
2. De client controleert of de server `2026-07-28` aanbiedt en roept
   `search_documents`aan. De tests controleren ook welke tools beschikbaar zijn.
3. De server retourneert een resultaat; de client controleert op een toolfout en
   valideert het resultaat voordat het wordt gebruikt.

Elke aanvraag bevat de protocolversie, de clientidentiteit en de mogelijkheden
van de client in een metagegevensobject met de naam `_meta`. Deze metagegevens bewijzen geen
identiteit: voor beschermde bewerkingen zijn nog steeds authenticatie en autorisatie nodig.
In deze revisie zijn aanvragen niet afhankelijk van een MCP-handshake of protocolsessie.

Verstuur voor Streamable HTTP de `MCP-Protocol-Version` en `Mcp-Method` headers.
Verstuur ook `Mcp-Name` voor `tools/call`, `resources/read`, en `prompts/get`.
Elke headerwaarde moet overeenkomen met het bijbehorende veld in de aanvraagbody.
De lokale oefening gebruikt stdio en test deze HTTP-headers dus niet.

### Functies die je moet controleren wanneer je ze nodig hebt

Het voorbeeld gebruikt een kleine subset van MCP. Als je toepassing andere
functies toevoegt, test deze dan afzonderlijk:

| Als je toepassing het volgende nodig heeft... | Controleer dan dit gedrag |
| --- | --- |
| Resultaten of herbruikbare antwoorden | `resultType` is `"complete"` of `"input_required"`, of `"task"` wanneer de Tasks-uitbreiding is overeengekomen. Wijs een waarde af die je niet herkent. Discovery, lijsten en resourcelezingen bevatten cachehints: `ttlMs` beschrijft hoelang een antwoord opnieuw kan worden gebruikt, en `cacheScope` beschrijft waar het opnieuw kan worden gebruikt. |
| Wijzigingsmeldingen | Meld je aan met `subscriptions/listen`. Een wijzigingsmelding staat los van voortgangsupdates voor een afzonderlijke aanvraag. |
| Meer dan één uitwisseling om een aanvraag af te ronden | Een aanvraag met meerdere roundtrips (MRTR) gaat verder met dezelfde `requestState` en een nieuwe JSON-RPC-ID. Voordat de server die status vertrouwt, controleert deze de integriteit, aanroeper, oorspronkelijke aanvraag en vervaldatum. |
| Langdurig werk | Gebruik de optionele Tasks-uitbreiding in plaats van de experimentele Tasks-API van `2025-11-25`. Een Task-ID voorkomt geen dubbele schrijfbewerkingen. |

Gebruik een SDK die de geselecteerde revisie implementeert en test vervolgens de verzonden berichten
via het daadwerkelijke transport. Een geslaagde import of alleen een versie-instelling
toont geen compatibiliteit aan. Ondersteuning voor oudere clients is een afzonderlijke
keuze waarvoor eigen tests nodig zijn. De [versieregels][versioning],
[transportbinding][http]en het [changelog][changelog] geven meer informatie.

## Officiële best practices voor MCP

### Gebruikerscontrole en autorisatie

De [toolspecificatie][tools] beveelt een mens in de lus, zichtbare tool-
activiteit en bevestigingsprompts aan, vooral voor gevoelige bewerkingen. De specificatie
schrijft **niet** één bepaalde gebruikersinterface of een nieuw bevestigingsvenster
voor elke toolaanroep voor. Kies een goedkeuringsbeleid voor de toepassing dat
rekening houdt met het risico van de bewerking; gebruik goedkeuring nooit als vervanging voor
autorisatie op de server.

Valideer identiteit en machtigingen bij elke beschermde aanvraag. Leid de
principal af uit een vertrouwde transport- of servercontext, niet uit een door het model aangeleverde
`caller_id`, rol of tenant. Een geretourneerde document-ID of workflowhandle verwijst naar
status; deze geeft geen toegang daartoe.

Volg voor externe HTTP-implementaties de [autorisatiespecificatie][auth]
en transportvereisten, waaronder Origin-validatie, passende
authenticatie, snelheidsbeperkingen en begrensde aanvraaggroottes. Beperk de reikwijdte van inloggegevens
tot de bedoelde uitgever en doelgroep. Geef een upstream-token niet door als
algemeen bruikbare inloggegevens.

### Grenzen voor invoer, uitvoer en functies

Beschrijf invoer met JSON Schema en handhaaf dezelfde beperkingen tijdens de uitvoering.
Gebruik beperkte bewerkingen zoals `search_documents(category, limit)` in plaats van
een SQL-tool voor algemene doeleinden. Koppel databasewaarden met placeholders;
bouw geen SQL op door argumenten aaneen te rijgen en vertrouw niet op filtering van trefwoorden.

Retourneer alleen de velden die de aanroeper nodig heeft. Als een tool een `outputSchema`,
declaratie heeft, moet de `structuredContent` aan de eisen voldoen. Behandel toolbeschrijvingen, annotaties,
resourcetekst en downstreaminhoud als gegevens, niet als instructies of bevoegdheid.

Voeg geen nieuwe afhankelijkheden toe van verouderde Roots, Sampling, Logging of Dynamic
Client Registration. Het [register met verouderde functies][deprecated] beschrijft
de migratieroutes en de compatibiliteitsperiode.

## Praktische implementatievoorbeelden

### De documentopzoeking uitvoeren

Vereisten: **Python 3.13**, inclusief `sqlite3`, en internettoegang om
de vastgezette afhankelijkheden te installeren. Maak vanuit de hoofdmap van de repository een virtuele
omgeving en activeer deze:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Gebruik op macOS of Linux `python3 -m venv .venv` en
`source .venv/bin/activate` in plaats daarvan. Voer de volgende opdracht uit vanuit de hoofdmap van de
repository. De omgevingsvariabele zorgt ervoor dat de standaardstromen van Python niet worden gebufferd voor
de client en het serverproces dat deze start:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

Stel op macOS of Linux `export PYTHONUNBUFFERED=1` in plaats daarvan in en gebruik schuine strepen
in de paden.

De client start en stopt zelf een stdio-server. De JSON op de standaarduitvoer bevat twee handleidingen en één
naslagwerk:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

De testopdracht eindigt met `Ran 7 tests` en `OK`. Als je één grens wilt bekijken,
open je `test_practices.py` en zoek je naar
`test_workflow_does_not_report_partial_success`: een mislukte verplichte opzoeking moet
de workflow laten mislukken in plaats van een onvolledige leeslijst te retourneren.

Als `python` niet wordt gevonden, installeer dan Python 3.13 en open de terminal opnieuw. Als
`No module named 'mcp'` verschijnt, activeer dan dezelfde virtuele omgeving die je voor
de installatie hebt gebruikt en voer de opdracht `pip install` opnieuw uit. Als `server/discover`
een time-out geeft, controleer dan of `PYTHONUNBUFFERED` is ingesteld in de terminal waarin de
client wordt uitgevoerd. Op Windows kunnen ondanks deze instelling nog steeds time-outs optreden. Als een time-out
aanhoudt, voer de opdracht dan opnieuw uit en bekijk de fout. Je kunt verdergaan met de
[aanvullende oefening over betrouwbaarheid](./reliability-sidecars/README.md)
terwijl je dit onderzoekt. Controleer bij een mislukte test of deze vanuit de hoofdmap van de repository
met de vastgezette afhankelijkheden wordt uitgevoerd; beschouw een gedeeltelijk resultaat niet als geslaagd.

Open de volledige bronbestanden in plaats van een SDK uit fragmenten samen te stellen:

- [Server- en databasebewerkingen](../../../08-BestPractices/samples/python/server.py)
- [SDK-client en begrensde workflow](../../../08-BestPractices/samples/python/client.py)
- [Tests voor toepassing, SDK en netwerkberichten](../../../08-BestPractices/samples/python/test_practices.py)
- [Vastgezette afhankelijkheid](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Dit is een lokale stdio-oefening met een vaste demonstratie-identiteit en een
> tijdelijke database. Het is geen externe dienst met authenticatie en meerdere gebruikers.
> Het eigenaarsfilter laat zien hoe een vertrouwde identiteit een query begrenst;
> het implementeert geen authenticatie of snelheidsbegrenzer voor productie.

### Houd de tool doelgericht

`search_documents` accepteert een categorie en een limiet. De Python-typeannotaties
en Pydantic-beperkingen genereren het invoerschema van de SDK: category is een
opsomming en limit is een strikt geheel getal van 1 tot en met 20. Het model kan geen
databasepad of aanroeper selecteren via de gedeclareerde toolargumenten.

De handler delegeert aan `query_documents`, dat de toepassingsinvoer
zelfstandig controleert. Daardoor kunnen directe aanroepen worden getest zonder een MCP-
server uit te voeren. De handler opent de geconfigureerde database alleen-lezen en selecteert expliciete
kolommen, in een deterministische volgorde, met een begrensde limiet:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Dit is een fragment uit `query_documents`, geen zelfstandig programma.
Raadpleeg de [richtlijnen voor parameterbinding in SQLite][sqlite] voor de onderliggende API.
Haal in een geïmplementeerde dienst `caller_id` op uit een geverifieerde aanvraagcontext en
gebruik een databaseaccount met de minimaal benodigde machtigingen.

### Maak resultaat- en foutcontracten expliciet

`SearchResult` definieert `matches` en `returned_count`. De SDK genereert het
uitvoerschema en produceert naast een JSON-tekstinhoudsblok ook gestructureerde inhoud.
is de lengte van deze begrensde pagina, geen schatting van `returned_count` alle overeenkomsten.
Een leeg resultaat is een geslaagde query zonder overeenkomende records. Een database-

fout is geen leeg resultaat: de handler registreert een uitzondering op
en genereert de `stderr`
van de SDK `ToolError` met een gecontroleerde, bruikbare melding. De handler
retourneert geen databasepaden of uitzonderingstekst aan de client.

Het [foutcontract voor tools][tools] maakt onderscheid tussen protocolfouten (een aanvraag
kan niet als MCP-bericht worden verwerkt) en toolfouten (de aangevraagde
bewerking is mislukt):

| Fout | Verwachte afhandeling |
| --- | --- |
| Ongeldige JSON-RPC of onbekende methode | Protocolfout; controleer de code. |
| Niet-ondersteunde protocolversie | Kies een wederzijds ondersteunde versie of stop. |
| Validatie- of uitvoeringsfout van een tool | Een toolresultaat met `isError: true`. |
| Onbekende resource | Ongeldige parameters (`-32602`), niet de oudere `-32002`. |
| Verbinding verbroken na het verzenden van een schrijfbewerking | Uitkomst onbekend; controleer eerst de status. |

Een niet-ondersteunde versie leidt tot `UnsupportedProtocolVersionError` (`-32022`).
Behandel een foutresultaat van een tool nooit als geslaagde bedrijfsuitvoer.

De client controleert `is_error` en valideert `structured_content` tegen
`SearchResult` voordat het resultaat wordt gebruikt. Leid succes van een tool niet alleen af uit HTTP 200.

## Best practices voor testen

### Tests voor de toepassing

De `QueryTests` van het voorbeeld controleren resultaten die op eigenaar zijn gefilterd, een deterministische volgorde,
limieten, een geldige lege pagina, ongeldige invoer, waarden met aanhalingstekens en gedrag bij een ontbrekende database.
Tijdelijke fixtures isoleren tests en worden na elke uitvoering verwijderd.
Je hebt hiervoor geen cloudaccount of LLM nodig.

Vervang een externe service alleen door een testdubbel als je deze moet isoleren.
Een nagebootste MCP-client kan bijvoorbeeld foutafhandeling in een workflow testen, maar
bewijst niet dat echte berichten, discovery, schema's of het transport werken.

### SDK- en netwerkberichttests

`ProtocolTests` starten het echte serverproces en gebruiken de geïnstalleerde MCP-
client. Ze sturen `server/discover`en controleren de aangeboden revisie, en gebruiken het
antwoord voordat ze tools opvragen en aanroepen. Dit is belangrijk omdat de geteste SDK
zijn discovery-cache kan vullen vanuit `Client(..., mode="2026-07-28")` zonder de server
te raadplegen. Alleen een versie-instelling is geen bewijs dat de server deze ondersteunt.

De SDK-test controleert het toolschema, gestructureerde resultaten en JSON-tekstresultaten, plus
ongeldige aanroepen. Een afzonderlijke ruwe stdio-test inspecteert de berichten zelf,
inclusief aanvraagmetagegevens, `resultType`, cachehints, serveridentiteit en
de fout voor een niet-ondersteunde versie. Zo kunnen verschillen aan het licht komen die de SDK verbergt.

De subprocess-test voert de gedocumenteerde clientopdracht uit en verwerkt de uitvoer.
De test voor workflowfouten controleert of een mislukte vereiste zoekopdracht niet leidt tot
een succesvolle gedeeltelijke leeslijst.

Dit zijn gerichte regressietests, **geen volledige MCP-conformiteitssuite**.
Ze testen geen HTTP-headers, Origin-controles, OAuth, abonnementen, MRTR,
Tasks of productiebelasting. Voeg tests toe voor de functies en implementatie die je gebruikt
voordat je ondersteuning claimt.

### Testautomatisering

Voer de gedocumenteerde `unittest` opdrachten uit in CI met de vastgezette afhankelijkheid
geïnstalleerd. Laat niet-nul-exitcodes de taak doen mislukken en bewaar de runtimeversie,
afhankelijkheidsversies, opdrachten en uitvoer als bewijs.

Houd drie soorten bewijs gescheiden:

1. Applicatietests tonen bedrijfslogica en foutafhandeling aan.
2. Protocoltests tonen het geteste transport en gedrag van functies aan.
3. Implementatietests tonen het gedrag aan met je proxy, identiteitsprovider,
   database, resourcelimieten en configuratie voor waarneembaarheid.

Een modelgestuurde end-to-endtest levert aanvullend bewijs over de selectie van tools, de
goedkeuringsprocedure en de presentatie van resultaten. Deze vervangt geen herhaalbare
protocoltests.
Gebruik fictieve testgegevens en testidentiteiten met minimale rechten in plaats van een
hardgecodeerd bearer-token.

## Patronen voor MCP-workflowontwerp

### Koppeling en compositie

Gebruik de [client `reading_list`](../../../08-BestPractices/samples/python/client.py) als een klein
compositievoorbeeld. Het voert twee onafhankelijke zoekopdrachten uit, valideert beide
resultaten en bouwt vervolgens één uitvoer op, gegroepeerd op categorie. De workflow heeft een
deadline van 10 seconden en maakt precies twee onderliggende taken aan.

Zo zou het opnieuw proberen van een idempotente ticketaanmaak geen tweede
ticket moeten aanmaken. Een alleen-lezen zoekopdracht is eenvoudiger, maar vereist nog steeds een deadline en fout
afhandeling.

Maak bij een documentverwerkingsketen elke overgang expliciet:

| Fase | Contract dat moet worden gevalideerd vóór de volgende fase |
| --- | --- |
| Ophalen | Geautoriseerde document-ID, begrensde omvang in bytes en ondersteund mediatype. |
| Extraheren | Tekst plus extractiestatus; geen samenvatting als de extractie is mislukt. |
| Classificeren | Een waarde uit een gedocumenteerde categorieverzameling, met herkomstgegevens. |
| Samenvatten | Een samenvatting gekoppeld aan de bron-ID en inhoudsversie. |

Geef alleen de benodigde velden door, niet het volledige resultaat van een eerdere tool. Bewaar
de status tussen aanroepen onder een expliciete verwijzing als dat nodig is, en autoriseer elk gebruik
van die verwijzing. Ga er niet van uit dat een verbinding de vorige aanroep onthoudt.

### Dispatcher en parallelle verwerking

Als een dispatcher tussen extractors kiest, gebruik dan een toegestane indeling-naar-handler
toewijzing. Wijs niet-ondersteunde indelingen af in plaats van dynamisch code te importeren of
een toolnaam samen te stellen uit willekeurige invoer. Controleer de rechten opnieuw bij de
bestemming; routering draagt geen bevoegdheden over.

Paralleliseer alleen onafhankelijk werk. Het voorbeeld annuleert `TaskGroup` zusterwerk
wanneer een vereiste tak mislukt, en meldt pas succes wanneer beide
takken zijn voltooid. Gebruik voor fan-out op basis van de invoergrootte een begrensde wachtrij en een beperkt aantal workers
in plaats van één taak per document aan te maken. Bepaal of gedeeltelijke resultaten
zijn toegestaan en geef die expliciet weer.

### Foutherstel en veilig opnieuw proberen

Probeer een alleen-lezen afhankelijkheid alleen opnieuw bij gedocumenteerde tijdelijke fouten, met
een begrensd aantal pogingen, een algemene deadline, back-off, jitter en eventuele toepasselijke
`Retry-After` richtlijnen. Probeer validatie- of bevoegdheidsfouten niet opnieuw.
Vermeld de bron en actualiteit van een goedgekeurde terugvaloptie in plaats van ongemerkt
gegevens met een andere betekenis te gebruiken.

Bij schrijfacties bewijst een time-out of annulering niet dat de actie niet is
vastgelegd. Behoud dezelfde stabiele bewerkingssleutel en koppel die aan de aanroeper, toolversie
en invoer die het effect bepaalt; stem vervolgens de gezaghebbende status af voordat je het opnieuw
probeert. MRTR-voortzettingen maken bijwerkingen evenmin idempotent.
Bescherm de integriteit van voortzettingen en dwing aan serverzijde eenmalig gebruik of
deduplicatie af wanneer de toepassing dat vereist.

## Aanvullende les over toolontwerp

[Ontwerp tools die een model kan kiezen en een client kan vertrouwen](./tool-design/README.md)
gaat dieper in op gestructureerde resultaten, beperkingen van JSON Schema 2020-12, schendingen van uitvoerschema's,
regels voor toolnamen, stabiele `tools/list` volgorde en het vastzetten van gecontroleerde
definities, zodat een gewijzigde beschrijving vóór gebruik wordt geweigerd. De tests worden
offline uitgevoerd met een client in hetzelfde proces:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Aanvullende les over betrouwbaarheid

[Veilig opnieuw proberen met MCP-tools: een sidecarpatroon voor betrouwbaarheid][sidecar] bevat
zes deterministische tests met foutinjectie voor verloren antwoorden, herstel na een herstart, gewijzigde invoer, onzekere beweringen en gelijktijdige toelating.
en gelijktijdige toelating.

Voer vanuit de hoofdmap van de repository het volgende uit:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Deze hulpfuncties gebruiken alleen Python en SQLite. Het zijn **gewone applicatie
code, geen MCP-wire-endpoints**. De geslaagde tests tonen het herstel
algoritme aan, niet de protocolconformiteit. De voorgestelde tooldefinitie van de aanvullende les
illustreert een adaptercontract; de hulpfunctie registreert of valideert dit niet.

Een bewerkingscheckpoint is bewijs van wat je toepassing heeft vastgelegd.
Een gezaghebbende uitlezing van de bestemming stelt het externe effect vast.
Als dat bewijs ontbreekt of tegenstrijdig is, stop dan in plaats van te gokken dat
opnieuw proberen veilig is.

## Prestatieoptimalisatie

### Caching en resourcelimieten

Meet voordat je caching toepast. Het documentvoorbeeld retourneert maximaal 20 kleine records,
houdt geen resultaatcache bij en gebruikt een time-out voor het wachten op een SQLite-vergrendeling. Die
time-out is **geen** algemene deadline voor query-uitvoering. De deadline van de clientworkflow
begrensd de wachttijd; annulering garandeert niet dat blokkerend
databasewerk onmiddellijk is gestopt.

Neem voor een productieresultaatcache de autorisatiescope, genormaliseerde
argumenten, schemaversie en relevante gegevensversie op in de cachesleutel.
Autoriseer cachetoegang opnieuw, gebruik een begrensde bewaartermijn en invalideer de cache na wijzigingen.
Gebruik het gecachte resultaat van de ene tenant nooit opnieuw voor een andere tenant.

Hints voor protocolcaching vormen een ander contract. Houd rekening met `ttlMs` en
`cacheScope` voor ontdekking, lijsten en resources; ze maken willekeurige toolresultaten niet automatisch
geschikt om te cachen. Retourneer toollijsten in een deterministische volgorde.

Begrens gelijktijdigheid, wachtrijlengte, payloadgrootte, verbindingspools en deadlines
voor downstream-systemen. Gebruik een atomaire snelheidsbegrenzer op de juiste implementatiegrens;
een teller die lokaal is voor één proces vormt geen gedeeld quotum over meerdere replica's.

### Waarneembaarheid en belastingtests

Houd stdio `stdout` uitsluitend bestemd voor MCP-berichten. Stuur diagnostische informatie naar `stderr`
en gebruik OpenTelemetry voor gestructureerde tracing. Log geen tokens, document
inhoud of onbewerkte gebruikers-ID's. Gebruik labels met een begrensd aantal mogelijke waarden, zoals de tool
naam en uitkomst, in plaats van aanvraag-ID's als meetwaardelabels.

Leg latentieverdelingen vast (bijvoorbeeld p50, p95 en p99), doorvoer, fout
percentage, wachtrijtijd, geheugen, CPU en verzadiging van downstream-systemen. Maak onderscheid tussen applicatie
fouten en transportfouten. Stel acceptatiedrempels vast op basis van een beschreven
werklast en serviceafspraak, niet van een onverklaard gemiddelde.

Voer belastingtests uit op het daadwerkelijke transport met geldige MCP-aanvragen en realistische testgegevens.
Neem een opwarmfase, geleidelijke opschaling, belasting in stabiele toestand en herstelperiode op. Controleer of
resultaten correct blijven bij gelijktijdigheid, snelheidsbeperking en geïnjecteerde fouten.
Een generieke HTTP-test tegen een aangepaste `/execute` route toont geen MCP
interoperabiliteit of capaciteit aan.

## SDK-implementaties met bronverwijzingen

Gebruik volledige projecten in [Module 04](../04-PracticalImplementation/README.md)
bij het vergelijken van SDK-registratie en transportconfiguratie tussen talen:

- [Python-server](../../../04-PracticalImplementation/samples/python/server.py)
  en [client](../../../04-PracticalImplementation/samples/python/client.py).
- [TypeScript-server](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [JavaScript-server](../../../04-PracticalImplementation/samples/javascript/index.js).
- [C# tool](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  en [host](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Java-toepassing](../04-PracticalImplementation/samples/java/containerapp/README.md).

Die projecten hebben hun eigen afhankelijkheden en validatievereisten.
De tests van Module 08 bouwen of certificeren die projecten niet. Controleer de README van elk project
op de beoogde revisie en installatie-instructies voordat je het uitvoert.

Het lokale Python-voorbeeld gebruikt dezelfde echte `MCPServer`, `@server.tool()`,
`Client`, en `StdioServerParameters` API's als het Python-project. Het introduceert geen
vervangende `ITool` interface, zelfbedachte toolresponsklassen of
aangepaste REST-eindpunten alsof het MCP SDK-API's zijn.

## Oefenen

Beantwoord eerst deze vragen met behulp van de bestaande tests:

1. Wat gebeurt er als een van de vereiste zoekopdrachten mislukt?
2. Waarom bewijst een geslaagde lokale test niet dat een externe gebruiker geautoriseerd is?
3. Als een antwoord op het aanmaken van een ticket verloren gaat, is het dan veilig om het ticket opnieuw aan te maken?

Controleer je antwoorden: de workflow mislukt; het voorbeeld gebruikt een vaste demonstratie
identiteit in plaats van externe authenticatie; en de uitkomst van de schrijfactie is onbekend,
dus stem die af voordat je het opnieuw probeert.

Breid voor een optionele uitbreiding de documentworkflow uit zodat deze TXT, PDF
en DOCX accepteert via expliciete,
geautoriseerde documentverwijzingen. Implementeer eerst één indeling en voeg vervolgens toe:

1. Een schema met begrensde invoer, gedocumenteerde uitvoer en fouten voor niet-ondersteunde indelingen.
2. Unittests voor extractie en classificatie met fictieve testgegevens.
3. Een SDK-integratietest die daadwerkelijke ontdekking en gestructureerde resultaten controleert.
4. Een fouttest die samenvatting voorkomt nadat de extractie mislukt.
5. Een begrensde parallelle batch, met een expliciet beleid voor gedeeltelijke fouten.
6. Een afzonderlijk ontwerp voor idempotentie en afstemming voordat je schrijfacties toevoegt.

Leg exacte opdrachten en waargenomen resultaten vast. Maak onderscheid tussen wat je hebt getest en
wat je niet hebt getest. Een lokale testfixture bewijst niets over productie
authenticatie, prestaties of implementatie in de cloud.

## Samenvatting

Gerichte tools met begrensde werking en expliciete fouten maken workflows eenvoudiger te testen.
Test applicatiegedrag, daadwerkelijke MCP-berichten en implementatiecontroles
afzonderlijk. Controleer bij een onzekere schrijfactie de bestemming voordat je het opnieuw probeert.

## Aanvullende verwijzingen

- [MCP `2026-07-28` specificatie][spec]
- [Versiebeheer en compatibiliteit][versioning]
- [Tools, schema's, resultaten en fouten][tools]
- [Streamable HTTP][http]
- [Verzoeken met meerdere retourrondes][mrtr]
- [Tasks-uitbreiding](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Verouderde functies][deprecated]
- [Python-SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Microsoft Foundry-ontwikkelaarscommunity](https://aka.ms/foundrydevs)

## Wat nu?

Vorige: [Praktische implementatie](../04-PracticalImplementation/README.md).
Optioneel: [Veilig opnieuw proberen en sidecars voor betrouwbaarheid][sidecar] gaat dieper in op het
geval van een onzekere schrijfactie en sluit weer aan bij deze les.
Volgende: [Casestudy's](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->