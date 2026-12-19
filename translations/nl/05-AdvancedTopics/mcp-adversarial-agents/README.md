# Tegenstrijdige redeneringen van meerdere agents met MCP

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gebruik Python **3.13.17**, `mcp` **2.3.0**, en `openai` **3.44.0**, vastgezet in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Gevorderd · Geschatte duur: 60–120 minuten**, exclusief installatie, downloads
en het inrichten van cloudresources. Voltooi [Module 09](../../09-CaseStudy/README.md)
en bereid de [lokale testomgeving voor](../README.md#run-and-validate).
Tegenstrijdig betekent hier dat de agents bewust tegengestelde argumenten overwegen;
het geeft ze geen toestemming om beveiligingsmaatregelen voor tools te omzeilen.
Een baseline is een aanpak waarmee je vergelijkt, zoals dezelfde vragen beantwoorden
met één agent, waartegen je het debat evalueert.

## Leerdoelen

- Geef onafhankelijke agents tegengestelde redeneerrollen op basis van gedeeld MCP-bewijsmateriaal.
- Behoud de herkomst en houd de gesprekken van elke agent gescheiden.
- Voeg een afgebakende beoordelingsstap toe die onzekerheid rapporteert.
- Maak onderscheid tussen overeenstemming in het debat en juistheid, en handhaaf het toolbeleid centraal.

## Bekijk het voorbeeld

De [debate-functie](../../../../05-AdvancedTopics/samples/debate.py) gebruikt de huidige provider-SDK en een
officiële MCP `Client`server. Deze haalt hetzelfde alleen-lezen bewijsmateriaal op via
`route_query`, en stuurt het vervolgens naar twee onafhankelijke Responses-aanroepen:

| Rol | Instructie |
| --- | --- |
| Voor | Beargumenteer de claim en verwijs naar de bron en onzekerheden |
| Tegen | Beargumenteer de claim met hetzelfde bewijsmateriaal |
| Beoordelaar | Vergelijk beide argumenten met het bewijsmateriaal; overeenstemming is geen bewijs |

`asyncio.TaskGroup` bakent de twee parallelle argumenttaken af en annuleert de
neventaak als een van beide mislukt. Een derde, afzonderlijke provider-aanroep beoordeelt de resultaten.
Elk argument heeft een uitvoerlimiet van 400 tokens; de beoordelaar heeft een limiet van 500 tokens.
Er worden geen agents recursief gestart en er is geen onbegrensde debatlus.

Het bewijsmateriaal is afkomstig uit de expliciete synthetische fixture in
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Deze wordt niet gepresenteerd als
actuele weersinformatie of als vervanging wanneer een provider uitvalt. Vervang deze voor een live onderzoeks
oefening bewust door de
[geteste zoekserver](../web-search-mcp/README.md), met behoud van URL's en datums.

## Uitvoeren en testen

Voer dit uit vanuit `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

De test roept `debate` aan met een echte, moderne MCP-client en een gemockte
provider. De test controleert het gedeelde bewijsmateriaal, de tegengestelde rollen, de afzonderlijke aanroepen,
de invoer van de beoordelaar, de uitvoerlimieten en de afhandeling van fouten. De
[Foundry-bridge](../mcp-foundry-agent-integration/README.md) biedt het patroon voor
implementatie en referenties voor een live hosttoepassing.

Om vanuit die host een debat te starten, geef je de geconfigureerde providerclient door,
`Client(..., mode="2026-07-28")`, de implementatienaam en een afgebakende claim.
Houd providerreferenties buiten prompts en toolargumenten.
De lokale tests voeren geen live modeldebatten uit en tonen geen kwaliteits
verbeteringen of gedrag van cloudfacturering aan. Om die te evalueren, zijn referenties
en een evaluatiedataset nodig.

## Beperkingen en veiligheid

Twee agents kunnen dezelfde onjuiste aanname delen. Een beoordelaar kan vlotte formuleringen
belangrijker vinden dan bewijsmateriaal. Evalueer deze aanpak tegenover een baseline met één agent aan de hand van
vragen met bekende antwoorden, controles van bronvermeldingen en menselijke beoordeling. Meet ook de extra
latentie en kosten, naast het foutpercentage.

Toegang tot tools blijft/een beleidsbeslissing van de hostserver. Tegengestelde rollen geven geen
toestemming om code uit te voeren, privébronnen te doorzoeken of goedkeuringen te omzeilen.
Dit voorbeeld stelt bewust geen willekeurige tool voor code-uitvoering beschikbaar.
Opgehaalde tekst blijft niet-vertrouwde data, zelfs wanneer beide agents deze citeren.

MCP heeft geen protocolsessie die de geschiedenis van agents impliciet deelt. Deze
functie stuurt een expliciete bundel bewijsmateriaal naar afzonderlijke provider-aanroepen.
Als je debatresultaten bewaart, koppel dan verwijzingen aan de geauthenticeerde gebruiker,
beperk de bewaartermijn en autoriseer leesverzoeken opnieuw.

## Oefening

Stel een kleine evaluatieset samen met dubbelzinnige en onjuiste claims. Vergelijk de resultaten van
één agent, een debat en menselijke beoordeling. Voeg een geval met een providerfout toe
en controleer of de toepassing de fout meldt in plaats van een
argument te verzinnen of consensus uit te roepen.

## Controleren en samenvatten

Is een claim bewezen als beide agents het eens zijn? Nee. Ze kunnen dezelfde onjuiste aanname delen
of zich baseren op misleidend bewijsmateriaal. Controleer bronnen onafhankelijk en vergelijk het debat
met een baseline; de host handhaaft nog steeds dezelfde toolmachtigingen.

## Wat volgt

**Vorige:** [protocolmogelijkheden](../mcp-protocol-features/README.md) ·
**Volgende:** ga terug naar de [index met geavanceerde onderwerpen](../README.md) om een ander onderwerp te kiezen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->