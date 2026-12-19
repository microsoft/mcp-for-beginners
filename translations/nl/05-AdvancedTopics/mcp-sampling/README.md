# Roep rechtstreeks een model aan

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gebruik Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, en
`azure-identity` **1.27.1**, vastgepind in [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Gevorderd · Geschatte duur: 60–120 minuten**, exclusief installatie, downloads
en inrichting van cloudvoorzieningen. Voltooi [Module 09](../../09-CaseStudy/README.md)
en bereid de [lokale testomgeving voor](../README.md#run-and-validate).
Een modelprovider levert de service die modelantwoorden genereert.
De Responses API is de providerinterface die hier wordt gebruikt om generatie aan te vragen.

## Leerdoelen

- Kies generatieparameters voor extractie, uitleg en brainstormen.
- Beperk de grootte van invoer en uitvoer, de latentie en de kosten.
- Integreer rechtstreeks met een provider in plaats van de verouderde MCP Sampling te gebruiken.
- Maak onderscheid tussen doelen voor reproduceerbaarheid en garanties die een modelservice niet biedt.
- Houd menselijke goedkeuring en providerreferenties buiten niet-vertrouwde modelinvoer.

## Architectuur

De [generatieserver](../../../../05-AdvancedTopics/samples/generation_server.py) biedt een `generate`
tool beschikbaar via de officiële MCP SDK. Deze roept een geconfigureerde modelimplementatie van Microsoft Foundry aan via de OpenAI-compatibele Responses API. MCP-transports
vervoeren het toolverzoek en het resultaat; ze kiezen het model niet en voeren het niet uit.
MCP-transports vervoeren het toolverzoek en het resultaat; ze kiezen het model niet en voeren het niet uit.

| Taak | Redeneerinspanning | Maximumaantal uitvoertokens |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Dit zijn toepassingsvoorinstellingen, geen MCP-velden of parameters die universeel worden ondersteund. Dit voorbeeld gebruikt de GPT-5-redeneerinspanning via de Responses API;
kies een implementatie die beide ondersteunt. Een hogere inspanning kan de latentie en het gebruik van
redeneringstokens verhogen. De
limiet omvat redenering en `max_output_tokens` zichtbare uitvoer, dus een antwoord kan onvolledig zijn als het budget te klein is.
Niet-ondersteunde parameters moeten zichtbaar mislukken; probeer niet stilzwijgend een ander model en verwijder de beperkingen niet.
Niet-ondersteunde parameters moeten zichtbaar mislukken; probeer niet stilzwijgend een ander model en verwijder de beperkingen niet.
Niet-ondersteunde parameters moeten zichtbaar mislukken; probeer niet stilzwijgend een ander model en verwijder de beperkingen niet.

De redeneerinspanning bepaalt hoeveel het model redeneert; het is geen instelling voor willekeur
en **garandeert geen deterministische uitvoer**. Provider-versie
wijzigingen, infrastructuur en niet-deterministische bewerkingen kunnen antwoorden veranderen.
Leg een implementatieversie vast als dat wordt ondersteund, registreer evaluatie-invoer en provideridentificaties, en vergelijk kwaliteitsmetingen in plaats van een exacte reproductie
te beloven, tot op de byte nauwkeurig
te reproduceren.

## Uitvoeren met je implementatie

Het aanroepen van het geconfigureerde model kan kosten met zich meebrengen; gebruik een geautoriseerde implementatie
en budget.

Voer vanuit `05-AdvancedTopics`, installeer de vastgepinde vereisten, meld je aan met
`az login`, en stel het eindpunt en **de daadwerkelijke naam van je implementatie**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Het eindpunt moet HTTPS gebruiken en eindigen op `/openai/v1/`. `DefaultAzureCredential`
haalt een token op voor de Foundry-service; er wordt geen API-sleutel of toegangstoken van een gebruiker in een toolargument geplaatst. Ken alleen de vereiste rol voor het aanroepen van modellen toe.
haalt een token op voor de Foundry-service; er wordt geen API-sleutel of toegangstoken van een gebruiker in een toolargument geplaatst. Ken alleen de vereiste rol voor het aanroepen van modellen toe.
Voer dit stdio-proces uit vanuit een MCP-host, of configureer de host om het te starten.
Verstuur geen vrije prompts met referenties of persoonsgegevens.

De server valideert de invoerlengte en de taak-enum, stuurt een expliciete
implementatie en een begrensde voorinstelling door, en wijst onvolledige of lege providerantwoorden af. Providerfouten worden MCP-toolfouten in plaats van een verzonnen
antwoord. Bekijk het fout- en herhaalbeleid voordat je automatische nieuwe pogingen toevoegt aan
een betaalde bewerking.
een betaalde bewerking.

## Testen zonder cloudtoegang

```powershell
python -m pytest tests\test_providers.py -q
```

De tests injecteren een mockprovider en controleren de daadwerkelijke SDK-aanvraagparameters, de afhandeling van onvolledige antwoorden en de doorgifte van fouten. Ze testen geen live
Foundry-generatie, waarvoor een geconfigureerde implementatie en referenties nodig zijn.
Foundry-generatie, waarvoor een geconfigureerde implementatie en referenties nodig zijn.
Tests met mocks bevestigen niet de regionale beschikbaarheid, modelondersteuning of live
autorisatie.

## Menselijke controle

Generatie-instellingen zijn geen toestemming, en een modelaanroep is niet gratis. Houd drie
zaken uit elkaar:

| Aspect | Waar het wordt behandeld |
| --- | --- |
| **Kosten**: beperk tokens, latentie, gelijktijdigheid en provideruitgaven | [Schalen: limieten voor providerkosten](../mcp-scaling/README.md) en de bovenstaande voorinstellingen |
| **Toestemming**: keur goed voordat een tool berichten verstuurt, geld uitgeeft of gegevens wijzigt | [Beveiligingspraktijk: beoordeel een toolverzoek](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Ontbrekende invoer**: de server heeft een niet-gevoelige waarde van de gebruiker nodig | [3.18-verzoeken met meerdere rondritten](../../03-GettingStarted/18-multi-round-trip/README.md) |

Gebruik 3.18 alleen om ontbrekende invoer te verzamelen. De server retourneert
`resultType: "input_required"` met een elicitation-verzoek, waarna de client
de oorspronkelijke aanroep opnieuw uitvoert met het antwoord van de gebruiker. Dat antwoord is invoer, geen
goedkeuring om geld uit te geven, en het is geen MCP Sampling: deze les roept de modelprovider
zelf aan.
Gebruik stderr of OpenTelemetry voor operationele logs; als je protocollogging onderhoudt, respecteer dan de
instelling per verzoek van de aanroeper
`io.modelcontextprotocol/logLevel` en schrijf zonder die instelling geen protocollog.

## Oefening

Voeg een geteste voorinstelling voor samenvattingen toe met een kleiner uitvoerbudget. Evalueer
deze op dezelfde invoer als `explain`en meet de latentie en antwoordkwaliteit, en
registreer de implementatieversie. Leg uit waarom het wijzigen van de redeneerinspanning geen garantie biedt voor correctheid of determinisme.
registreer de implementatieversie. Leg uit waarom het wijzigen van de redeneerinspanning geen garantie biedt voor correctheid of determinisme.

## Opmerking over verouderde functies

MCP Sampling is verouderd in `2026-07-28`; nieuwe implementaties moeten
provider-API's rechtstreeks aanroepen. Bij compatibiliteitsonderhoud moeten samplingverzoeken
MRTR gebruiken in plaats van ongevraagde `sampling/createMessage` aanroepen. Voeg geen
samplingmogelijkheid toe aan het voorbeeld.

## Controleren en samenvatten

Garandeert het instellen van de redeneerinspanning op `none` elke keer hetzelfde antwoord?
Nee. De implementatie en provider kunnen nog steeds variatie opleveren. MCP vervoert het toolverzoek; de geconfigureerde provider voert de generatie uit en moet zelf de toegangs- en kostenbeheersing toepassen.
Nee. De implementatie en provider kunnen nog steeds variatie opleveren. MCP vervoert het toolverzoek; de geconfigureerde provider voert de generatie uit en moet zelf de toegangs- en kostenbeheersing toepassen.
Nee. De implementatie en provider kunnen nog steeds variatie opleveren. MCP vervoert het toolverzoek; de geconfigureerde provider voert de generatie uit en moet zelf de toegangs- en kostenbeheersing toepassen.

## Referenties

- [Verouderde functies](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [OpenAI-compatibel eindpunt van Foundry](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Wat volgt

**Vorige:** [routering](../mcp-routing/README.md) ·
**Volgende:** [schalen](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->