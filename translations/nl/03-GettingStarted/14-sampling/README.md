# Waar les 3.14 naartoe is verplaatst: vraag het een gebruiker of een model

Deze les is bedoeld voor [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

De zelfstandige voorbeelden van een blogabstract en productbeschrijving zijn
verwijderd. Sampling is verouderd verklaard onder SEP-2577, ook wanneer de payload wordt verzonden
via een verzoek met meerdere roundtrips (MRTR). Nieuwe implementaties moeten gebruikmaken van
directe API's van modelproviders. Zie het [register met verouderde functies](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
en het [revisielogboek](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Wat is hiervoor in de plaats gekomen

Kies de rij die overeenkomt met wat je wilt doen:

| Je wilt… | Ga naar | Waarom |
| --- | --- | --- |
| **Een gebruiker vragen** om een ontbrekende, niet-gevoelige waarde | [3.18 verzoeken met meerdere roundtrips](../18-multi-round-trip/README.md) | De server retourneert een `input_required` resultaat met een elicitation-verzoek, en de client probeert het opnieuw met het antwoord van de gebruiker. De voorbeelden in Python, TypeScript en C# zijn uitvoerbaar. |
| **Een model vragen** om tekst van je server te genereren | [5.6 Een model rechtstreeks aanroepen](../../05-AdvancedTopics/mcp-sampling/README.md) | De server beheert de providerconfiguratie, kostenlimieten en inloggegevens. Dit vervangt ook de verwijderde directe vergelijking van LLM's. |
| **Een model vragen** vanuit je client of host | [3.3 LLM-clients](../03-llm-client/README.md) | De client beheert de inloggegevens van de provider, de modelselectie en de goedkeuring van tools. De voorbeelden omvatten Python, TypeScript, C#, Java en Rust. |
| **De server context geven**, zoals welk document moet worden gebruikt | [3.17 stateless core](../17-stateless-core/README.md) en [5.4 expliciete context](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Gebruik argumenten op een toelatingslijst, resource-URI's en aan de aanroeper gebonden handles in plaats van een Roots-capability. |

Houd de status voor voortzetting ondoorzichtig en stuur die ongewijzigd terug. De integriteit en
vervaltijd van de status vervangen geen autorisatie van de aanroeper en voorkomen geen dubbele schrijfbewerkingen:
autoriseer elke nieuwe poging en gebruik voor mutaties duurzame idempotentie die aan de aanroeper is gebonden.
De [gedeelde controles in Python](../tests/python/README.md#protocol-and-security-checks)
behouden dekking voor manipulatie, vervaltijd en binding van het verzoek/aan de aanroeper, en voor opnieuw afspelen, met een
testfixture die alleen elicitation gebruikt.

Deze route blijft bestaan als vervangingsnotitie voor bestaande bladwijzers. Er blijft hier geen Sampling-
toewijzing of uitvoerbaar Sampling-voorbeeld over.

## Wat nu

Ga verder met [MCP Apps](../15-mcp-apps/README.md) of keer terug naar
[het leertraject](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->