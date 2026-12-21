# Oplossingen voor MCP-stdio-servers

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Na de [stdio-les](../README.md), kies je een oplossing. In elke handleiding wordt uitgelegd
welke runtimevereisten er zijn en hoe je de oplossing uitvoert. Stdio (standaardinvoer en -uitvoer)
verbindt een client met een lokaal proces. Gebruik Streamable HTTP voor een afzonderlijk
gehoste server; verouderd HTTP+SSE is afgeschaft.

Kies een runtime:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

De oplossingen demonstreren tools via stdio. Stdio vermijdt een lokale HTTP-listener,
maar vervangt geen veilige implementatie van tools of autorisatie. Volg de
instructies in elke handleiding voor een client die het doelprotocol ondersteunt.

## Volgende stappen

Ga verder met [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->