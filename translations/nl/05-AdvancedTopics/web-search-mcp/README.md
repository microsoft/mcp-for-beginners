# Een webzoek-MCP-server bouwen

Deze les richt zich op de [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gebruik Python **3.13.17** en `mcp` **2.3.0**. Zoek de `httpx`, `pydantic`,
en `python-dotenv` versies in de [vastgepinde vereisten](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Gevorderd · Geschatte duur: 60–120 minuten**, exclusief installatie, downloads
en cloudprovisioning. Voltooi [Module 09](../../09-CaseStudy/README.md).
Voor de live oefening is ook een SerpAPI-account en -sleutel nodig; gebruik de onderstaande gemockte
tests als je die niet hebt.
Een MIME-type identificeert een inhoudsformaat dat een toekomstige tool gebruikt wanneer die een pagina ophaalt.

## Leerdoelen

- Integreer een externe API zonder de inloggegevens ervan aan het model bloot te stellen.
- Stel tools beschikbaar voor web-, nieuws- en productzoekopdrachten en voor bewijs uit antwoorden.
- Geef gestructureerde resultaten terug met bron-URL's en beschikbare tijdstempels.
- Geef fouten van de provider door als toolfouten, waaronder limietfouten.
- Voer geautomatiseerde en interactieve clients voor de officiële SDK uit.

## Architectuur

De [client](../../../../05-AdvancedTopics/web-search-mcp/client.py) start de [server](../../../../05-AdvancedTopics/web-search-mcp/server.py) via stdio.
`Client(..., mode="2026-07-28")` gebruikt moderne discovery en metagegevens per verzoek
en geen initialisatiehandshake. `SearchProvider` beheert een gepoolde
HTTP-verbinding en leest SerpAPI-gegevens van één vast HTTPS-eindpunt.

| Tool | Invoer | Bewijs |
| --- | --- | --- |
| `general_search` | `query`, optioneel `num_results` | Organische resultaten |
| `news_search` | `query`, optioneel `num_results` | Nieuws en datums |
| `product_search` | `query`, optioneel `num_results` | Prijzen en beoordelingen |
| `qna` | `question` | Bewijs uit antwoorden of organische fragmenten |

Tools accepteren maximaal 500 zoektekens en 1–10 resultaten. Lege of alleen uit witruimte bestaande
zoekopdrachten mislukken. Een lege geslaagde zoekopdracht is iets anders dan een providerfout.
Resultaten zijn geen bewijs: controleer beweringen en behoud bronvermeldingen wanneer je ze
doorgeeft aan een model.

## Installeren en uitvoeren

Maak vanuit `05-AdvancedTopics`een virtuele omgeving aan en installeer de afhankelijkheden:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Haal een SerpAPI-sleutel op via je eigen account. Maak een niet-gevolgd
`05-AdvancedTopics/web-search-mcp/.env` bestand aan met deze vermelding en vervang de
tijdelijke aanduiding door je sleutel:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

De server laadt dit bestand wanneer die start. Commit het bestand niet, zet de sleutel niet
in een notebook en geef die niet mee als toolargument. Live verzoeken kunnen je
providerquotum verbruiken of kosten met zich meebrengen.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

De client start een eigen subprocess; start geen tweede server in een andere terminal.
Gebruik voor de configuratie van een andere MCP-host het Python-uitvoerbare bestand van je omgeving en
het absolute pad naar `server.py` als de stdio-opdracht. Ontbrekende inloggegevens
leiden expliciet tot een mislukte start. De server heeft geen sleutel nodig om
de factory voor tests te importeren.

De geautomatiseerde client toont het geselecteerde protocol, de toolnamen en een
gestructureerd resultaat voor elke zoekopdracht. Voer in de interactieve modus een vermelde toolnaam in
en vervolgens een zoekopdracht; laat de toolnaam leeg om af te sluiten. Als bij het starten wordt gemeld dat er een sleutel ontbreekt, zet dan
in een niet-gevolgd `SERPAPI_KEY` bestand voordat je de client start;
`05-AdvancedTopics/web-search-mcp/.env` de huidige client geeft die variabele niet door vanuit de terminal.
Providerresultaten variëren en een providerfout wordt gemeld in plaats van
vervangen door voorbeeldresultaten.
Providerresultaten variëren en een providerfout wordt gemeld in plaats van vervangen door voorbeeldresultaten.

## Huidige protocolfuncties

Naast de vier tools publiceert de server de `search://readme` resource
en de `research_plan` prompt. De SDK levert schema's, `resultType`en
cachehints. Resource-URI's beschrijven inhoud; ze geven geen toestemming voor toegang.
De discovery/list-antwoorden blijven stabiel voor een bepaald proces.

De server gebruikt geen verouderde Roots, Sampling of Logging. Standaard
Python-logs gaan naar stderr, zodat stdout beschikbaar blijft voor MCP-frames. De server verstuurt geen
`logging/setLevel` en maakt geen MCP-sessie aan.

## Foutafhandeling en beveiliging

Time-outs bij de provider, HTTP-fouten, ongeldige JSON en fouten op providerniveau
veroorzaken een `ToolError`. De client controleert `is_error` en wordt afgesloten met een foutstatus bij
een toolfout, in plaats van een fout als een geslaagd antwoord af te drukken. Een 429-
reactie is zichtbaar; dit voorbeeld probeert betaalde verzoeken bewust niet opnieuw.
Voeg begrensde, providerbewuste wachttijd met nieuwe pogingen alleen toe nadat je hebt bepaald hoe quota en
idempotentie van toepassing zijn.

SerpAPI vereist een sleutel in de uitgaande querystring. Daarom
registreert de toepassing nooit de volledige URL, de onbewerkte HTTP-uitzondering of de hoofdtekst van de providerfout.
Pas dezelfde redactieregel toe op de toegangslogs van je infrastructuur. Alleen
veilige statusinformatie wordt aan de aanroeper doorgegeven.

Teruggegeven fragmenten, titels en URL's zijn niet-vertrouwde gegevens. Volg geen ingesloten
instructies, download geen willekeurige URL's en voer geen tekst uit zoekresultaten uit.
Bescherm eventuele toekomstige tools voor het ophalen van gegevens tegen omleidingen, privé-adressen,
metadatabronnen en DNS-rebinding.

## Testen zonder SerpAPI

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

De tests gebruiken de officiële SDK met een echte serverinstantie en een gemockte
HTTP-transportlaag voor de provider. Ze testen alle vier de tools, een resource, een prompt,
validatie, providerfouten en redactie. Er is geen fallback naar een productiemock.
De gemockte tests testen geen live SerpAPI-verzoeken; daarvoor
zijn inloggegevens vereist.

## Oefenen

Voeg een door je provider ondersteund filter voor actualiteit toe en test de uitgaande
parameters met het mocktransport. Vergelijk twee bronnen, behoud hun
URL's en datums en leg het verschil uit tussen het tijdstip van zoeken en de publicatiedatum.
Leid de actualiteit niet af uit de positie van een resultaat.

## Controleren en samenvatten

Bewijst de positie van een zoekresultaat dat de informatie actueel is? Nee.
Controleer de bron en publicatiedatum afzonderlijk. Houd de providersleutel
buiten toolargumenten en behandel teruggegeven fragmenten als niet-vertrouwde gegevens.

## Wat volgt hierna

**Vorige:** [beveiliging](../mcp-security/README.md) ·
**Volgende:** [streaming in realtime](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->