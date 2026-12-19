# MCP-toolaanvragen routeren

Deze les is gebaseerd op [de MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gebruik Python **3.13.17** en `mcp` **2.3.0** uit de
[requirements van de module](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Geavanceerd · Geschatte duur: 60–120 minuten**, exclusief installatie, downloads,
en cloudprovisioning. Voltooi [Module 09](../../09-CaseStudy/README.md)
en bereid de [lokale testomgeving voor](../README.md#run-and-validate).
Routering bepaalt welke bestemming een aanvraag afhandelt.
Backpressure vertraagt of weigert nieuwe aanvragen wanneer een service zijn capaciteit bereikt.
Een idempotente bewerking kan worden herhaald zonder een extra effect te veroorzaken.

## Leerdoelen

- Implementeer routering op basis van inhoud naar bekende services.
- Onderscheid routering op basis van de applicatie van routering op basis van de naam van de HTTP-methode/van de naam.
- Plan load balancing met deadlines, statuscontroles en backpressure.
- Pas autorisatie toe voordat je een backend selecteert.

## Voer het voorbeeld uit

De [geavanceerde server](../../../../05-AdvancedTopics/samples/advanced_server.py) stelt de
`route_query` tool beschikbaar via de officiële MCP SDK. De topic-enum selecteert
een van twee bekende backends, `weather` of `security`, en retourneert zowel tekst als
een bron-ID. Niet-ondersteunde bestemmingen worden afgewezen bij schemavalidatie.

Voer uit vanuit `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

De client toont protocoldetectie en de fixture-documenten; hij
roept `route_query`niet aan. De test roept die tool aan met `security` en controleert of
de `source` van het resultaat `security`is; ook wordt gecontroleerd of een willekeurige URL wordt
afgewezen. Verwacht de geslaagde/en mislukte tests in de samenvatting van pytest. Als `mcp` niet kan worden geïmporteerd,
activeer dan de omgeving in de [installatie-instructies van de module](../README.md#run-and-validate).

De [Foundry-bridge](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
laat zien hoe een model deze tool selecteert, met een expliciete allowlist en goedkeuring
voordat de host de aanroep uitvoert. Het model kan geen willekeurige
bestemmings-URL opgeven of wijzigen welke tools zijn toegestaan.

## Routeringslagen

| Laag | Verantwoordelijkheid |
| --- | --- |
| MCP HTTP-transport | Koppel `Mcp-Method`/`Mcp-Name` aan de bewerking |
| Applicatiebeleid | Controleer identiteit, machtigingen, invoer en bestemmingen |
| Inhoudsrouter | Selecteer een geschikte backend voor het aangevraagde onderwerp |
| Load balancer | Kies een gezonde replica binnen de geautoriseerde backend |
| Providerclient | Beperk aanvragen; gebruik servicegebonden inloggegevens |

Routeringsheaders zijn geen identiteitsclaims. Gebruik geen door een model gegenereerde headers
om het beleid te omzeilen. Een onderwerp- of documentnaam selecteert context, geen privileges.

## Schaal de beslissing veilig op

Gebruik expliciete routeringsregels voordat je een classifier op basis van een model introduceert.
Meet de fouten, latentie en kosten van de classifier aan de hand van gelabelde aanvragen. Als een
classifier niet met voldoende zekerheid kan kiezen, retourneer dan een expliciete melding dat de aanvraag niet wordt ondersteund
of vraag om verduidelijking via een
[aanvraag met meerdere rondreizen (MRTR)](../mcp-protocol-features/README.md). Bij een
MRTR vraagt de server om invoer en probeert de client het opnieuw met het antwoord.
Stuur gevoelige gegevens niet stilzwijgend naar een andere provider.

Gebruik binnen een geautoriseerde backend gemeten wachtrijdiepte, latentie en status
voor load balancing. Beperk gelijktijdigheid en nieuwe pogingen; voor een toolaanroep met externe
neveneffecten is idempotentie vereist voordat failover plaatsvindt. Circuit breakers moeten de onbeschikbare service melden,
en geen verzonnen resultaten retourneren.

MCP biedt niet langer een protocolsessie voor affiniteit. Plaats vereiste
status tussen aanroepen in een geautoriseerde gedeelde backend en geef een
[door de server aangemaakt handvat door](../mcp-root-contexts/README.md). De detectie en tool
catalogi mogen niet variëren per verbinding.

## Oefening

Voeg een derde toegestane topic toe en test vervolgens de route en de afwijzing van een
willekeurige URL. Ontwerp een backend met twee replica's en specificeer de deadline,
limiet voor gelijktijdigheid, het statusbeleid en de regels voor nieuwe pogingen. Het lokale voorbeeld
meet geen belasting en test geen gedistribueerde failover; test die in je
implementatie voordat je erop vertrouwt.

## Controleren en samenvatten

Kan een model in dit voorbeeld een willekeurige backend-URL selecteren? Nee. De tool
accepteert alleen de `weather` en `security` topics. Routering selecteert een
bestemming na de beleidscontroles; de routeringskeuze zelf is geen autorisatie.

## Wat volgt

**Vorige:** [expliciete context](../mcp-root-contexts/README.md) ·
**Volgende:** [rechtstreeks een model aanroepen](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->