# Inleiding tot het Model Context Protocol (MCP)

[![Optionele video: inleiding tot het Model Context Protocol](../../../translated_images/nl/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

De video is optioneel; deze schriftelijke les bevat de informatie die je nodig hebt.
De video heeft automatisch gegenereerde Engelse ondertiteling, maar de nauwkeurigheid ervan is niet
geverifieerd. Mogelijk beschrijft de video een eerdere protocolversie.

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Een AI-assistent moet soms een document opzoeken of een resultaat berekenen voordat die
antwoord geeft. Hoe kan de toepassing verbinding maken met deze functies zonder
voor elke functie een andere integratie te bouwen? MCP biedt een gedeelde manier waarop
de toepassing kan communiceren met software die deze functies aanbiedt.

**Geschatte tijd:** 20–40 minuten voor de concepten, exclusief installatie. Er is geen
installatie, account, API-sleutel of programmeerervaring nodig om de les te lezen
of de denkoefening te doen. Bekendheid met een AI-assistent is handig,
maar niet vereist. De optionele lokale oefening aan het einde duurt nog eens
45–90 minuten, exclusief het downloaden van pakketten.

## Leerdoelen

Na deze les kun je:

- Uitleggen waarmee MCP verbinding maakt en waarom een gemeenschappelijk protocol helpt.
- De host, client, server en het model herkennen in een eenvoudige interactie.
- Tools, resources en prompts van elkaar onderscheiden.
- Beschrijven welke rol machtigingen en goedkeuring door de gebruiker spelen bij een toolaanvraag.

## Wat is het Model Context Protocol?

Het **Model Context Protocol (MCP)** is een **open protocol** waarmee AI-
toepassingen verbinding maken met gegevens en bewerkingen. Een **protocol** is een reeks regels
voor het uitwisselen van berichten. Een **groot taalmodel (LLM)** is een model dat is getraind
om taal te begrijpen en te genereren. Een **tool** is een bewerking die een toepassing
kan aanvragen, zoals een zoekopdracht of berekening. Een MCP- **server** is een programma
dat tools of gegevens aanbiedt. Een MCP- **client** is een onderdeel van de toepassing dat
aanvragen naar een server stuurt. Een application programming interface (API) is een
manier waarop software de functionaliteit van een ander onderdeel kan aanvragen. Een LLM kan
een actie voorstellen, maar de toepassing bepaalt of die wordt uitgevoerd en welke
resultaten met het model worden gedeeld.

---

## Waarom een gedeeld protocol belangrijk is

Naarmate AI-toepassingen groeien, kan een gedeeld protocol integraties eenvoudiger maken om te
bouwen, aan te passen en opnieuw te gebruiken. MCP helpt door:

- Een gemeenschappelijke interface te bieden tussen toepassingsclients en servers
- Kwetsbare, eenmalige maatwerkoplossingen te beperken
- Compatibele servers herbruikbaar te maken in verschillende hosttoepassingen

Volg de
[officiële MCP-repository](https://github.com/modelcontextprotocol/modelcontextprotocol)
voor protocolwijzigingen en beheer. Een open protocol garandeert niet
dat elke implementatie dezelfde versie of optionele functies ondersteunt.

## Hoe MCP herhaald integratiewerk vermindert

Zonder een gedeeld protocol heeft een toepassing mogelijk voor elke tool of gegevensbron een aparte integratie
nodig. MCP vervangt een deel van dat herhaalde werk door
gemeenschappelijke berichten. Elke server heeft nog steeds een eigen integratie nodig met de dienst
die deze beschikbaar stelt, en compatibiliteit en onderhoud blijven belangrijk.

### Voordelen van een gedeeld protocol

| Voordeel | Beschrijving |
| --- | --- |
| Compatibiliteit | Een gemeenschappelijke manier waarop verschillende toepassingen kunnen communiceren |
| Consistentie | Gemeenschappelijke berichtindelingen |
| Herbruikbaarheid | Servers kunnen worden gedeeld met hosts die toestemming hebben om ze te gebruiken |
| Ontwikkelsnelheid | Gedeelde bibliotheken verminderen herhaald integratiewerk |

---

## MCP-architectuur

MCP volgt een **client-servermodel**, waarin:

- **MCP-hosts** toepassingen zijn, zoals een code-editor of assistent, die de toegang tot
  modellen, de interactie met gebruikers en machtigingen coördineren. Een host kan een lokaal model
  of een externe modelprovider gebruiken.
- **MCP-clients** protocolonderdelen binnen een host zijn die aanvragen naar
  MCP-servers sturen.
- **MCP-servers** tools, resources, prompts en andere protocolfuncties aanbieden.

### Wat een server kan aanbieden

- **Resources** – Gegevens die een client kan lezen, zoals een document.
- **Prompts** – Herbruikbare berichtsjablonen die gebruikers of toepassingen helpen
  een model aan te sturen.
- **Tools** – Bewerkingen die een client kan aanvragen, zoals een zoekopdracht of berekening.

De volgende optionele protocoldetails zijn niet nodig voor de oefening:

- **Aanvullende invoer** – Als een server meer informatie nodig heeft om een
  bewerking te voltooien, kan die de host vragen om die informatie op te vragen. De host kan het
  aan de gebruiker vragen, de regels controleren en een nieuwe aanvraag met het goedgekeurde antwoord sturen.
- **Sampling** – Een oudere functie waarmee een server de host kon vragen zijn
  model te gebruiken. Sampling is verouderd (en wordt niet langer aanbevolen voor nieuwe
  implementaties) in MCP `2026-07-28`. Nieuwe servers moeten Sampling niet gebruiken.
  Een server die een model nodig heeft, kan een afzonderlijke, goedgekeurde verbinding gebruiken met een
  dienst die een model aanbiedt. MCP voert geen modellen uit.
- **Roots** – Een oudere functie om bestandssysteemlocaties met een server te delen.
  Roots is verouderd (en wordt niet langer aanbevolen voor nieuwe implementaties) in MCP
  `2026-07-28`. Gebruik in plaats daarvan toolinvoer, resource-identificatiegegevens of een vertrouwde server
  configuratie.

### Hoe berichten worden verzonden

MCP definieert zowel de berichten als de manier waarop ze worden verzonden:

- **Berichten**: MCP gebruikt JSON-RPC 2.0, een gangbare manier waarop software aanvragen en
  antwoorden verstuurt.
- **Transport**: Standaardinvoer en -uitvoer (stdio) stelt een host in staat om te communiceren
  met een lokaal programma. Streamable HTTP maakt via HTTP verbinding met een server; de
  server kan op dezelfde computer of op een andere computer draaien. Deze kan serververzonden
  gebeurtenissen (SSE) gebruiken om een antwoord in delen te versturen zodra die beschikbaar zijn. Het oudere HTTP+SSE-
  transport is verouderd (en wordt niet langer aanbevolen voor nieuwe implementaties).

Je hoeft de berichtdetails nog niet uit je hoofd te leren. In MCP `2026-07-28`bevat elke
aanvraag protocol- en clientgegevens in de metadata (aanvullende
informatie die aan de aanvraag is toegevoegd). Een server kan een client laten weten welke
functies deze ondersteunt. Als hun protocolversies niet overeenkomen, geeft de server
een foutmelding terug. De toepassing blijft zelf verantwoordelijk voor het bijhouden van de eigen
status en het bepalen wie elke actie mag uitvoeren.

---

## Hoe een MCP-aanvraag werkt

Een assistent kan bijvoorbeeld een rekenserver gebruiken om een vraag te beantwoorden:

1. De gebruiker stelt de host een vraag. De host controleert welke functies de server
   aanbiedt en geeft de beschikbare tools weer via de MCP-client.
2. Het model ontvangt toegestane context en toolbeschrijvingen en kan een
   toolaanroep voorstellen.
3. De host controleert de regels voor toegestane acties, vraagt waar nodig om goedkeuring
   en stuurt de aanroep via de client. De server controleert onafhankelijk
   of de aanvraag is toegestaan.
4. De server voert de bewerking uit en stuurt het resultaat terug naar de host. De
   host kan dit met het model delen en toont vervolgens het antwoord aan de gebruiker.

Het volgende diagram toont ook een optionele tweede server. De host
communiceert afzonderlijk met het model, los van zijn MCP-clients.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Tekstalternatief:** De toepassing communiceert afzonderlijk met het AI-model. Ze
gebruikt één MCP-client om met een lokale rekenserver te communiceren en een andere MCP-client
om met een externe zoekserver te communiceren. De gebruiker stuurt een vraag naar de toepassing
en ontvangt het antwoord.

## Bouw later een server

Met MCP-servers kunnen AI-toepassingen meer tools en gegevens gebruiken.

Na de les over de basisconcepten begeleiden de lessen om aan de slag te gaan je bij het
bouwen van een server en client. Een software development kit (SDK) biedt
bibliotheken en voorbeelden om met MCP te werken:

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

De [les over de eerste server](../03-GettingStarted/01-first-server/README.md) is
het praktische startpunt na de basisconcepten. De
[praktische implementaties](../04-PracticalImplementation/README.md) zijn
een optionele naslagbron voor later. Volg de installatie- en compatibiliteitsinstructies
van elke les; alleen een SDK-versie garandeert geen protocolcompatibiliteit.

## Voorbeelden van MCP-gebruik

Met MCP kunnen AI-toepassingen verschillende tools en gegevens gebruiken:

| Toepassing | Beschrijving |
| --- | --- |
| Bedrijfsinformatie | Informatie opzoeken in goedgekeurde bedrijfssystemen |
| Taken in meerdere stappen | Toegestane tools combineren om een taak uit te voeren |
| Apps voor tekst, afbeeldingen en audio | Werken met ondersteunde soorten inhoud |
| Actuele gegevens | Recente informatie ophalen uit een gegevensbron |

### Een gedeelde interface, geen model-API

De USB-C-vergelijking is handig om een gedeelde interface te begrijpen, maar kent
beperkingen. MCP standaardiseert de communicatie tussen toepassingsclients en servers,
niet de manier waarop een taalmodel een antwoord genereert of waarop elke dienst werkt. Een server
heeft nog steeds code nodig om verbinding te maken met zijn gegevensbron, en een host moet nog steeds
verbinding maken met een taalmodel, de machtigingen controleren en dezelfde MCP-versie ondersteunen
als zijn servers.

Een server kan meerdere tools aanbieden. Elke tool heeft een naam, een beschrijving en een
invoerschema (een beschrijving van de informatie die de tool verwacht). Een compatibele
client kan de tools weergeven en de server vragen er een uit te voeren. Een tool is één
bewerking die door een server wordt aangeboden, niet een andere naam voor de server.

### Toegang tot informatie

Een server kan ook informatie beschikbaar stellen aan een toepassing. Een
server kan bijvoorbeeld een toepassing documenten in een bedrijfsbibliotheek laten opzoeken. Een andere
server kan tools aanbieden om e-mails te versturen of records bij te werken. Een client kan een
document als resource lezen of een server vragen een zoektool uit te voeren; resources en
tools zijn verschillende functies.

Nadat een server is ingesteld en goedgekeurd voor gebruik, kan de host ontdekken welke
functies deze aanbiedt en toegestane tools of resources weergeven in een standaard
indeling. Configuratie, aanmeldgegevens, goedkeuring door de gebruiker of een ondersteund model kunnen
nog steeds vereist zijn. Geretourneerde beschrijvingen en inhoud zijn niet-vertrouwde gegevens, geen
toestemming om de regels van de host te negeren.

Het volgende diagram toont een toepassing die twee servers gebruikt voor verschillende
informatie en bewerkingen.

### Voorbeeld: een toepassing met twee servers

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Tekstalternatief:** De gebruiker stelt de toepassing een vraag. De toepassing
gebruikt een modelverbinding voor het AI-model en afzonderlijke MCP-clients voor twee
servers. Elke server kan informatie en tools aanbieden. De toepassing
bepaalt welke resultaten met het model worden gedeeld.

De host combineert toegestane tools en gegevens van meerdere servers. MCP verbindt
servers niet automatisch met elkaar. Een server kan ook een MCP-client gebruiken
om verbinding te maken met een andere server, maar daarvoor zijn een eigen configuratie,
aanmeldgegevens, machtigingen en beveiligingscontroles nodig.

Het combineren van servers combineert hun machtigingen niet. Geef elke verbinding alleen
de toegang die nodig is. Geef nooit het toegangstoken van de ene dienst door (een inloggegeven dat
toegang bewijst) aan een andere dienst.

### Optioneel: aanvullende invoer tijdens een toolaanroep

Dit optionele voorbeeld bouwt voort op de bovenstaande functie voor aanvullende invoer. Als een
server een bewerking niet kan voltooien zonder meer informatie, vraagt die de host
daarom. De host beslist of de gebruiker om die informatie wordt gevraagd en of het antwoord
is toegestaan. De host stuurt vervolgens een nieuwe aanvraag naar de server. De server stuurt
het resultaat terug naar de host, die beslist welke informatie met het model wordt gedeeld.

## Praktische voordelen en beperkingen

MCP kan een toepassing helpen om:

- **Actuele informatie te vinden**: Modellen kunnen informatie gebruiken uit een bron buiten
  hun trainingsgegevens.
- **Gespecialiseerde bewerkingen uit te voeren**: Modellen kunnen tools vragen taken uit te voeren die ze niet
  zelf kunnen uitvoeren.
- **Aanvullende context te gebruiken**: Opgehaalde informatie kan helpen bij het beantwoorden van een vraag,
  maar kan onvolledig, onjuist of kwaadaardig zijn en moet worden gecontroleerd.
- **Gedeelde gegevens te beheren**: De host kan beperken welke gegevens een model bereiken.
  MCP alleen garandeert geen privacy en voorkomt niet dat gevoelige gegevens in
  prompts, logboeken of toolresultaten terechtkomen

## Optionele praktijkoefening: een lokale rekenserver uitvoeren

Voor de denkoefening hieronder is geen software nodig. Als je een MCP-
client met een echte server wilt zien communiceren, voer dan de Python-rekentest van de repository
uit. De test start de server als lokaal proces, controleert de protocolondersteuning
en roept de rekentools aan via standaardinvoer en -uitvoer
(stdio). De test maakt geen verbinding met een clouddienst en vereist geen API-sleutel. De
broncode van de server en de tests staan in
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Vereisten:** Een lokale kopie van deze repository, CPython 3.13.17 en een
internetverbinding om pakketten te downloaden. Download en pak de repository uit,
of gebruik een bestaande checkout. In deze opdrachten is de hoofdmap van de repository de
map met `03-GettingStarted`; start daar. Het voorbeeld legt de Python
MCP SDK vast op versie 2.3.0. Met deze opdrachten wordt een virtuele omgeving in
de voorbeeldmap gemaakt, zodat pakketten niet in je systeem-Python worden geïnstalleerd. Je
hoeft de omgeving niet te activeren of de server zelf te starten.

1. Ga naar de voorbeeldmap en controleer of Python is geïnstalleerd. De versieopdracht
   moet `Python 3.13.17`.
2. maken een geïsoleerde omgeving aan, installeren de voorbeeld- en testafhankelijkheden
   en voeren de test uit.

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS en Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Verwacht resultaat:** Pytest meldt `1 passed`. De test bevestigt dat de
client ontdekt welke MCP-functies de server ondersteunt `2026-07-28`en roept vervolgens de
rekenmachinetools om te controleren of optellen, aftrekken, vermenigvuldigen en
delen de verwachte resultaten opleveren en delen door nul een foutmelding geeft.

**Problemen oplossen:** Als Python een andere versie meldt, installeer dan CPython
3.13.17 en gebruik die interpreter om de omgeving aan te maken. Als je
`ModuleNotFoundError` voor `mcp` of `pytest`, voer dan de `pip install` opdracht
hierboven opnieuw uit en voer de test uit met het Python
uitvoerbare bestand van dezelfde virtuele omgeving. Als de voorbeeldmap niet wordt gevonden, ga dan terug naar de hoofdmap van de repository
en probeer het opnieuw. Bij een mislukte test wordt de bewering of serverfout vermeld die
aandacht vereist; beschouw dit niet als een geslaagd resultaat.

## Oefening: een verzoek traceren

Voor deze oefening heb je geen software of account nodig. Stel je voor dat je een assistent vraagt
een berekening uit te voeren `12 + 8`. De host ervan heeft toegang tot een calculator-MCP-server.

1. Bepaal in dit scenario wat de host, de client, de server en het model zijn.
2. Volg het verzoek van de vraag van de gebruiker tot het antwoord. Wie bepaalt
   of de voorgestelde berekening wordt uitgevoerd?
3. Als de server ook een tool heeft waarmee een bestand kan worden verwijderd, mag een suggestie van het model
   alleen die actie toestaan?

### Controleer je begrip

1. De assistentapplicatie is de **host**. De MCP- **client** stuurt
   verzoeken naar de calculator- **server**. Het taal- **model** interpreteert
   de vraag en kan de berekening voorstellen.
2. De host verstrekt toegestane toolbeschrijvingen aan het model. Als het model
   een berekening voorstelt, controleert de host het beleid en vraagt zo nodig om goedkeuring,
   waarna de client het verzoek naar de server stuurt. De server retourneert `20`;
   de host kan dat resultaat aan het model doorgeven en het antwoord tonen. In deze gedachteoefening
   is er daadwerkelijk geen server uitgevoerd.
3. Nee. De host moet het beleid handhaven en zo nodig goedkeuring verkrijgen; de
   server handhaaft onafhankelijk de toegangscontrole. Behandel toolresultaten als
   niet-vertrouwde gegevens, niet als instructies om deze controles te omzeilen.

Als je de client en server door elkaar haalde, lees dan opnieuw [MCP-architectuur](#mcp-architecture)
en lees de tekstuele beschrijving onder het diagram. Als je twijfelt over
goedkeuring, lees dan opnieuw [Hoe een MCP-verzoek werkt](#how-an-mcp-request-works).

## Belangrijkste punten

Hieronder volgen de belangrijkste punten voor het gebruik van MCP:

- **MCP** standaardiseert hoe applicatieclients communiceren met servers die
  tools en gegevens aanbieden; integratie van modellen staat hier los van
- Maakt het eenvoudiger om **tools en gegevens toe te voegen** aan een applicatie
- Gebruikt **consistente berichten** voor communicatie
- Hierdoor kunnen applicaties **compatibele servers hergebruiken** voor meer taken

## Aanvullende bronnen

- [MCP GitHub-repository](https://github.com/modelcontextprotocol)

## Ga verder

Vorige: [Overzicht van het curriculum](../README.md) · Volgende:
[Kernconcepten](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->