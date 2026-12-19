# Ontwerp contextbewust zoeken in realtime

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gebruik Python **3.13.17** en `mcp` **2.3.0**. Zoek de `httpx` versie in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Geavanceerd · Geschatte duur: 60–120 minuten**, exclusief installatie, downloads,
en cloudinrichting. Voltooi [Module 09](../../09-CaseStudy/README.md)
en de [les over zoeken op internet](../web-search-mcp/README.md). Voor live zoeken is
een SerpAPI-account nodig; de gesimuleerde tests vereisen dat niet.
Semantische rangschikking vergelijkt betekenis; hybride rangschikking combineert semantische en
op trefwoorden gebaseerde signalen.
Server-side request forgery (SSRF) zorgt ervoor dat een server een onbedoelde
netwerkbestemming opvraagt.

## Leerdoelen

- Koppel een zoekprovider via de huidige MCP-tools.
- Maak onderscheid tussen het tijdstip van zoeken, de publicatiedatum, indexeringsvertraging en de betrouwbaarheid van de bron.
- Bouw gefaseerde, contextbewuste zoekopdrachten met expliciete invoer.
- Evalueer latentie, dekking, herkomst, kosten en weerstand tegen injecties.

## Voer het voorbeeld uit

Gebruik de [webzoekserver](../../../../05-AdvancedTopics/web-search-mcp/server.py) en de
[client](../../../../05-AdvancedTopics/web-search-mcp/client.py) in plaats daarvan. Deze bieden algemene, nieuws-,
product- en antwoordbewijsopvraging via SerpAPI, met gebruik van moderne
ontdekking en de officiële MCP-SDK.

Volg de [zoekconfiguratie](../web-search-mcp/README.md) om een providersleutel op te geven
zonder deze vast te leggen in de repository. De host start `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

zijn eigen stdio-server. Deze roept `initialize()` niet aan en
doet niet alsof een MCP-protocolsessie de onderzoekscontext van de gebruiker opslaat.

## Zoekpijplijn

Begin met een gebruikersvraag en expliciete beperkingen, zoals onderwerp, datumbereik
en toegestane brontypen. Roep een geschikte toegestane zoektool aan,
bekijk het geretourneerde bewijsmateriaal en verfijn de zoekopdracht alleen als
de eerste resultaten een specifieke leemte bevatten.

Houd de zoekopdracht, het ophaaltijdstip, de bron-URL, de beschikbare publicatiedatum
en de bewering die elke bron ondersteunt bij. De volgorde van zoekresultaten bewijst niet
hoe actueel of correct iets is. Ontbrekende datums moeten onbekend blijven en mogen niet worden
vervangen door het ophaaltijdstip. Een antwoordvak van een provider is bewijsmateriaal,
geen onafhankelijk geverifieerd eindantwoord.

Gebruik voor onderzoekscontext die meerdere aanroepen omvat expliciete argumenten of een
[geautoriseerde handle](../mcp-root-contexts/README.md). Sla voorkeuren alleen op
met passende toestemming en bewaartermijnen; MCP leert zelf niets van de
gebruiker en houdt geen profiel bij.

## Prestaties en federatie

Beperk de lengte van zoekopdrachten, het aantal resultaten, de time-out voor verzoeken en het totale aantal
verfijningsrondes. Hergebruik een providerverbinding en meld quotaoverschrijdingen
in plaats van ongemerkt verouderde gegevens te gebruiken. Voeg je een cache toe, neem dan
zoekparameters, verversingsbeleid en machtigingen van de aanroeper op in de sleutel.

Voor gefedereerd zoeken zijn normalisatie en deduplicatie op basis van canonieke bronnen nodig,
niet alleen het samenvoegen van rangschikkingen van providers. Behoud de provideridentiteit en
tijdstempels. Meld een trage of uitgevallen provider als ontbrekende dekking;
vervang deze niet door verzonnen bewijsmateriaal.

Evalueer semantische of hybride rangschikking aan de hand van gelabelde vragen, inclusief
moeilijke negatieve voorbeelden. Vergelijk recall, correctheid van citaten, actualiteit, latentie
en kosten. Test een meerfasige pijplijn met dezelfde vaste dataset, zodat een extra
zoekronde de extra complexiteit rechtvaardigt.

## Vertrouwensgrens

Behandel fragmenten en gelinkte pagina's als niet-vertrouwde inhoud, inclusief instructies
die de agent vragen het beleid te negeren. De zoekserver raadpleegt alleen een vast
providerendpoint; hij haalt geen willekeurige URL's uit zoekresultaten op. Voeg je een paginaophaler toe,
dwing dan beleid af voor grootte, MIME-type, omleidingen, DNS en netwerkbestemmingen
om SSRF te voorkomen.

Leg nooit de providersleutel, de volledige verzoek-URL met inloggegevens of ruwe
providerfouten vast in logs. Stuur geen privégebruikersdocumenten naar een zoekprovider
zonder expliciete toestemming.

## Oefening en bewijsmateriaal

```powershell
python -m pytest tests\test_search.py -q
```

De tests met een gesimuleerde provider gebruiken voor elke zoektool een echte MCP-client,
inclusief tests voor limieten, ongeldige reacties, time-outs, snelheidslimieten en
afscherming van gevoelige gegevens. De tests tonen geen live SerpAPI-resultaten of daadwerkelijke
rangschikking en actualiteit in de praktijk aan. Evalueer die met inloggegevens en een evaluatieset.

Voeg een geteste datumfilter toe, voer een onderzoek in twee fasen uit en citeer twee
onafhankelijke bronnen. Leg uit welke beweringen zelfs na een
succesvolle toolaanroep onzeker blijven.

## Controle en samenvatting

Kan een ophaaltijdstip een ontbrekende publicatiedatum vervangen? Nee. Noteer
de publicatiedatum als onbekend en behoud de bron-URL. De gesimuleerde tests
testen de MCP-zoekgrens, niet de actualiteit van live resultaten.

## Wat volgt

**Vorige:** [streaming in realtime](../mcp-realtimestreaming/README.md) ·
**Volgende:** [Foundry-agentintegratie](../mcp-foundry-agent-integration/README.md).
Bekijk voor een opfrisser over autorisatie opnieuw [Fase 3 Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->