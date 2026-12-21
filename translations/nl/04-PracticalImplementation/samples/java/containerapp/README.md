# Rekenmachine voor inhoudsveiligheid

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gebruik Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 en
LangChain4j 1.24.1. De MCP-client selecteert expliciet `2026-07-28`, zonder
terugval op legacy.

Dit is een geavanceerde, optionele tak van de
[praktische implementatieles](../../../README.md), die naar schatting 60–120
minuten duurt, exclusief installatie, downloads en het inrichten van clouddiensten. Je moet vertrouwd zijn met
Java, het uitvoeren van een HTTP MCP-server en omgevingsvariabelen.
Voor de offline tests zijn geen Azure-resources nodig; voor de weboefening heb je een Microsoft
Foundry-modelimplementatie, een Azure Content Safety-resource en een actieve
rekenmachineserver nodig. Aan clouddiensten kunnen kosten verbonden zijn.

Je volgt een prompt door de screening, een model en een rekenmachinetool, en
bepaalt welke controles authenticatie of autorisatie niet vervangen.
LangChain4j is een Java-bibliotheek die het model met de MCP-client verbindt. Een
eindpunt is het adres dat de applicatie gebruikt om een dienst te bereiken. Een model
implementatie is een model dat beschikbaar is gemaakt op een service-eindpunt.

## Systeemarchitectuur

Dit project demonstreert een webapplicatie die prompts van gebruikers controleert op inhoudsveiligheid voordat ze via Model Context Protocol aan een rekenmachineservice worden doorgegeven (MCP).

![Sequentiediagram met promptscreening, rekenmachineaanroepen en responsescreening.](../../../../../../translated_images/nl/plant.b079fed84e945b7c.webp)

De stap ‘Waarschuwing weergeven’ in het diagram is onvolledig voor een onveilige respons:
de weergegeven veiligheidsanalyse bevat ook de gemarkeerde responstekst.

### Zo werkt het

1. **Gebruikersinvoer**: De gebruiker voert een rekenprompt in via de webinterface
2. **Screening op inhoudsveiligheid (van invoer)**: De prompt wordt geanalyseerd door de Azure Content Safety API
3. **Veiligheidsbeslissing (voor invoer)**:
   - Als de inhoud veilig is (de ernstscore < in alle categorieën lager is dan 2), wordt de prompt doorgestuurd naar de rekenmachine
   - Als de inhoud mogelijk schadelijk is, stopt het proces en wordt een waarschuwing weergegeven
4. **Rekenmachine-integratie**: Veilige inhoud wordt verwerkt door LangChain4j, dat communiceert met de MCP-rekenmachineserver
5. **Screening op inhoudsveiligheid (van uitvoer)**: De respons van de bot wordt geanalyseerd door de Azure Content Safety API
6. **Veiligheidsbeslissing (voor uitvoer)**:
   - Als de respons van de bot veilig is, wordt deze aan de gebruiker getoond
   - Als de respons van de bot mogelijk schadelijk is, bevat het responsveld
     een waarschuwing, maar de weergegeven veiligheidsanalyse bevat nog steeds de
     gemarkeerde responstekst
7. **Respons**: Resultaten (als deze veilig is) worden samen met beide veiligheidsanalyses aan de gebruiker getoond

## Model Context Protocol gebruiken met rekenmachineservices

Dit project demonstreert hoe je Model Context Protocol (MCP) gebruikt om vanuit LangChain4j rekenmachinebewerkingen aan te roepen via MCP-services. De implementatie gebruikt een lokale MCP-server op poort 8080 voor rekenmachinebewerkingen.

### Azure Content Safety instellen

Voordat je de functies voor inhoudsveiligheid gebruikt, moet je een Azure Content Safety-serviceresource maken:

1. Meld je aan bij de [Azure-portal](https://portal.azure.com)
2. Klik op ‘Een resource maken’ en zoek naar ‘Content Safety’
3. Selecteer ‘Content Safety’ en klik op ‘Maken’
4. Voer een unieke naam in voor je resource
5. Selecteer je abonnement en de resourcegroep (of maak een nieuwe)
6. Kies een ondersteunde regio (raadpleeg [Beschikbaarheid van regio's](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) voor meer informatie)
7. Selecteer een geschikt prijstarief
8. Klik op ‘Maken’ om de resource te implementeren
9. Klik na voltooiing van de implementatie op ‘Naar resource gaan’
10. Selecteer in het linkerdeelvenster onder ‘Resourcebeheer’ de optie ‘Sleutels en eindpunt’
11. Kopieer een van de sleutels en de eindpunt-URL voor gebruik in de volgende stap

### Omgevingsvariabelen configureren

Stel het Microsoft Foundry-model-eindpunt, de API-sleutel en de naam van je bestaande
implementatie in de terminal in waarmee je de app start. Het volgende
voorbeeld is voor PowerShell; vervang tijdelijke aanduidingen lokaal en commit nooit sleutels:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

Gebruik in een POSIX-shell `export` in plaats daarvan:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Stel voor functies voor inhoudsveiligheid het volgende in:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

De applicatie heeft geldige aanmeldgegevens nodig. Als instellingen voor Content Safety ontbreken,
worden tijdelijke waarden gebruikt waarmee je niet kunt verifiëren; als een
model-eindpunt ontbreekt, kan de app ook niet starten. Plak geen geheimen in prompts en
deel geen terminaluitvoer waarin ze staan.

### De MCP-rekenmachineserver starten

Volg in een aparte terminal de
[instructies voor de Java-rekenmachineserver](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
om de server te bouwen en uit te voeren op localhost:8080. Laat deze actief terwijl je
de app gebruikt. De client maakt verbinding met `http://127.0.0.1:8080/mcp` via Streamable
HTTP.

## Projectbeschrijving

Dit project demonstreert de integratie van Model Context Protocol (MCP) met LangChain4j om rekenmachineservices aan te roepen. Belangrijke functies zijn:

- MCP gebruiken om verbinding te maken met een rekenmachineservice voor eenvoudige wiskundige bewerkingen
- Inhoudsveiligheid in twee lagen, zowel voor prompts van gebruikers als voor antwoorden van de bot
- Integratie met een geïmplementeerd Microsoft Foundry-model via LangChain4j
- Het Streamable HTTP-transport voor MCP gebruiken (LangChain4j `StreamableHttpMcpTransport`)
- Gebouwd met Java 25 LTS, Spring Boot 4.1.2 en LangChain4j 1.24.1

## Bouwen en testen

```powershell
mvn clean verify
```

Voer dit uit vanuit `04-PracticalImplementation/samples/java/containerapp` en
verwacht de Maven-uitvoer `BUILD SUCCESS`. Als Maven of Java niet wordt gevonden, controleer dan de
geïnstalleerde versies en de terminal `PATH`; als het downloaden van afhankelijkheden mislukt, controleer dan
de verbinding met de pakketbron en probeer het opnieuw nadat je de fout hebt onderzocht.

De offline tests starten een lokale testserver en controleren of de MCP-client
tools kan ontdekken, weergeven en aanroepen met de vereiste versie en HTTP-headers.
Andere tests vervangen het model en de Content Safety-services door testdubbelgangers,
zodat ze de invoer- en uitvoerscreening kunnen controleren zonder Azure. De lijst met
rekenmachinetools staat vast; de client abonneert zich niet op wijzigingen in de toollijst.

Microsoft Entra ID is de service van Microsoft voor identiteits- en toegangsbeheer.
Voor live Content Safety, Microsoft Foundry-modelaanroepen, Entra ID en Azure-
implementatie zijn afzonderlijke aanmeldgegevens nodig en deze moeten apart worden gecontroleerd.
De webapplicatie luistert standaard op `127.0.0.1` ; controleer de authenticatie en
HTTP-beveiligingen voordat je de app buiten je eigen machine toegankelijk maakt.

## Integratie met Content Safety

Het project screent zowel invoer van gebruikers als systeemresponsen:

1. **Invoerscreening**: Alle prompts van gebruikers worden vóór verwerking geanalyseerd op schadelijke inhoudscategorieën, zoals haatdragende taal, geweld, zelfbeschadiging en seksuele inhoud.

2. **Uitvoerscreening**: Het systeem controleert gegenereerde antwoorden met dezelfde
   filters voor inhoudsveiligheid. De analyse toont de gecontroleerde tekst,
   inclusief gemarkeerde antwoorden.

Screening vermindert risico's, maar garandeert niet dat alle schadelijke inhoud wordt
gedetecteerd. Controleer voor jouw gebruikssituatie de categorieën en drempelwaarden van de service.

## Webclient

De applicatie bevat een gebruiksvriendelijke webinterface waarmee gebruikers kunnen werken met het systeem Rekenmachine voor inhoudsveiligheid:

### Functies van de webinterface

- Eenvoudig, intuïtief formulier voor het invoeren van rekenprompts
- Inhoudsveiligheidscontrole in twee lagen (van invoer en uitvoer)
- Directe feedback over de veiligheid van prompts en antwoorden
- Kleurgecodeerde veiligheidsindicatoren voor eenvoudige interpretatie
- Strak, responsief ontwerp dat op verschillende apparaten werkt
- Voorbeelden van veilige prompts om gebruikers op weg te helpen

### De webclient gebruiken

1. Start de applicatie:
   ```sh
   mvn spring-boot:run
   ```

2. Open je browser en ga naar `http://localhost:8087`

3. Voer een rekenprompt in het daarvoor bestemde tekstvak in (bijvoorbeeld: ‘Bereken de som van 24,5 en 17,3’)

4. Klik op ‘Verzenden’ om je verzoek te verwerken

5. Bekijk de resultaten, waaronder:
   - de analyse van de inhoudsveiligheid van je prompt
   - het berekende resultaat (als de prompt veilig was)
   - de analyse van de inhoudsveiligheid van het antwoord van de bot
   - eventuele veiligheidswaarschuwingen als de invoer of uitvoer is gemarkeerd

Voor het bovenstaande voorbeeld moet een geslaagde respons het resultaat `41.8`
tonen, samen met beide veiligheidsanalyses. De formulering van het model kan verschillen. Als het opstarten mislukt,
controleer dan de omgevingsvariabelen en of de rekenmachine luistert op
poort 8080. Als screening of modelaanroepen mislukken, controleer dan het betreffende eindpunt,
de implementatie, de aanmeldgegevens en de toegang tot de service; publiceer geen aanmeldgegevens wanneer je
fouten deelt. Druk in elke terminal op Ctrl+C om beide lokale processen te stoppen.
Verwijder na afloop alle cloudresources die je alleen voor deze oefening hebt gemaakt.

## Controleren en doorgaan

**Controleren:** Betekent een geslaagde invoerscreening dat het gegenereerde antwoord veilig is
of dat de gebruiker toestemming heeft om een tool aan te roepen? Nee. De app screent het
antwoord afzonderlijk, en screening verleent geen toestemming en garandeert de
veiligheid niet.

De app screent de prompt, roept voor geaccepteerde invoer het model en de rekenmachine aan,
en screent de respons. Het voorbeeld is een lokale demonstratie, geen
beveiligingsgrens voor productie.
Keer terug naar de [lesoefening](../../../README.md#exercise) of ga verder naar
[aanbevolen werkwijzen](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->