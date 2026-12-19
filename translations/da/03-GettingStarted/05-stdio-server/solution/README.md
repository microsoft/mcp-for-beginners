# MCP stdio-serverløsninger

Denne lektion er baseret på [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Når du har gennemført [stdio-lektionen](../README.md), skal du vælge en løsning. Hver vejledning forklarer
dens krav til kørselsmiljøet, og hvordan du kører den. Stdio (standardinput og -output)
forbinder en klient med en lokal proces. Brug Streamable HTTP til en separat
hostet server; ældre HTTP+SSE er forældet.

Vælg et kørselsmiljø:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Løsningerne demonstrerer værktøjer via stdio. Stdio undgår en lokal HTTP-lytter
men erstatter ikke sikker implementering af værktøjer eller autorisation. Følg hver
vejlednings anvisninger til en klient, der understøtter målprotokollen.

## Hvad nu?

Fortsæt med [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->