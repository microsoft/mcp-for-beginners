# Multimodale MCP-inhoud teruggeven

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gebruik Python **3.13.17** en `mcp` **2.3.0**, vastgezet in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Gevorderd · Geschatte duur 60–120 minuten**, exclusief installatie, downloads,
en cloudprovisioning. Voltooi [Module 09](../../09-CaseStudy/README.md),
en bereid vervolgens de [lokale testomgeving](../README.md#run-and-validate).
Multimodale inhoud combineert indelingen zoals tekst, afbeeldingen en audio.
Een MIME-type identificeert een inhoudsindeling, zoals `image/png`.
Server-side request forgery (SSRF) zorgt ervoor dat een server een onbedoelde
netwerkbestemming ophaalt.
Pulscodemodulatie (PCM) geeft geluid weer als een reeks digitale samples.

## Leerdoelen

- Beeld-/en audio-overdracht onderscheiden van modelanalyse of -generatie.
- Meerdere getypeerde inhoudsblokken vanuit één tool teruggeven.
- MIME-typen behouden en de payloadgrootte en herkomst valideren.
- Een toegankelijk tekstalternatief ontwerpen voor niet-tekstuele uitvoer.

## Het voorbeeld uitvoeren

De `media_preview` tool in [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
geeft een daadwerkelijke `CallToolResult` met tekst, een in base64 gecodeerde PNG en
een korte PCM-WAV. De SDK serialiseert `mimeType` en het vereiste
`resultType: "complete"` veld.

De media is expliciet **synthetisch:**: een afbeelding van één pixel en 0,1 seconden
stilte. Dit is geen bewering over beeldherkenning, spraakherkenning of live
generatie door een provider. De bijbehorende tekst beschrijft precies wat er is teruggegeven.

Voer vanuit `05-AdvancedTopics`de volgende opdracht uit:

```powershell
python -m pytest tests\test_advanced.py -q
```

De officiële SDK-client roept de tool aan; de test decodeert de teruggegeven afbeelding
en WAV, controleert de PNG-handtekening en leest het aantal audioframes. Om
de server interactief te verkennen, configureer je je MCP-host om
`samples\advanced_server.py` te starten met dezelfde Python-omgeving.
Verwacht pytest' slaag/faaloverzicht; een geslaagde test bevestigt de payloads van deze fixture, niet dat een model ze begrijpt. Als
niet kan worden geïmporteerd, `mcp` activeer dan de omgeving uit de
module-instellingen [.](../README.md#run-and-validate).

## Grenzen tussen analyse en generatie

MCP-inhoudsblokken transporteren getypeerde gegevens. Een provider moet nog steeds beeldanalyse,
transcriptie of synthese uitvoeren. Gebruik een geconfigureerde implementatie die
de modaliteit en de bijbehorende gedocumenteerde API ondersteunt. Ga er niet van uit
dat een chat- of Responses-model audio- of beeldgeneratie ondersteunt.

De [les over directe providers](../mcp-sampling/README.md) toegangsgegevens-
isolatie en providerinjectie met een geteste tool voor tekstgeneratie demonstreert. Pas
die grenzen toe bij het toevoegen van een mediaprovider: test de exacte aanvraagvorm,
model-/implementatiemogelijkheden, responsconversie en foutafhandeling. Het lokale
voorbeeld test geen live beeld- of audioanalyse en -generatie; daarvoor
is een geconfigureerde provider nodig.

## Beveiliging en bruikbaarheid

Sta alleen toegestane MIME-typen toe, decodeer en/valideer payloads vóór verwerking.
Stel limieten in voor gecodeerde grootte, gedecodeerde afmetingen, audioduur en providerkosten. Laad geen willekeurige paden en volg geen door een model aangeleverde media-URL's zonder
autorisatie en SSRF-beveiliging. Scan niet-vertrouwde codecs of isoleer ze indien vereist
door je implementatie.
Behandel ingesloten tekst en getranscribeerde spraak als niet-vertrouwde invoer. Ze kunnen

instructies bevatten, maar die instructies hebben geen voorrang op het toepassingsbeleid.
Houd gevoelige media uit logboeken en vraag toestemming voordat je deze naar een
externe provider stuurt. Geef een zinvol tekstalternatief terug en behoud waar van toepassing de bronvermelding
en tijdstempels.
.

## Oefening

Vervang de synthetische afbeelding door een toegestane lokale fixture. Voeg een limiet voor de grootte
en tests voor een ongeldige payload en MIME-type toe. Ontwerp vervolgens een
transcriptietool op basis van een provider, met expliciete vereisten voor gegevensbewaring en goedkeuring;
noem deze niet geverifieerd voordat je de live API hebt getest.

## Controleren en samenvatten

Betekent ontvangst van een PNG-inhoudsblok dat een model de afbeelding heeft geïnterpreteerd? Nee.
MCP transporteert de getypeerde inhoud; een afzonderlijk model of een afzonderlijke provider voert
de analyse uit. De fixture bevat één synthetische pixel, stilte en een tekstueel
alternatief dat deze beschrijft.

## Wat volgt

**Vorige:** [integratie](../mcp-integration/README.md) ·
**Volgende:** [expliciete context](../mcp-root-contexts/README.md).
Raadpleeg voor een opfrisser over autorisatie de [OAuth-les van fase 3](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->