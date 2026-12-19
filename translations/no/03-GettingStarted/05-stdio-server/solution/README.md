# Løsninger for MCP-stdio-servere

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Etter [stdio-leksjonen](../README.md), velg en løsning. Hver veiledning forklarer
forutsetningene for kjøretiden og hvordan du kjører den. Stdio (standard inn- og utdata)
kobler en klient til en lokal prosess. Bruk Streamable HTTP for en separat
hostet server; eldre HTTP+SSE er avviklet.

Velg et kjøremiljø:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Løsningene demonstrerer verktøy via stdio. Stdio unngår en lokal HTTP-lytter
men erstatter ikke sikker verktøyimplementering eller autorisering. Følg hver av
veiledningenes instruksjoner for en klient som støtter målprotokollen.

## Hva nå

Fortsett med [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->