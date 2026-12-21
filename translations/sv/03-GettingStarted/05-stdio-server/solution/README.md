# Lösningar för MCP-servrar via stdio

Den här lektionen riktar sig till [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Efter [stdio-lektionen](../README.md), välj en lösning. Varje guide beskriver
dess krav på körmiljö och hur du kör den. Stdio ((standardindata och standardutdata))
kopplar en klient till en lokal process. Använd Streamable HTTP för en separat
värdbaserad server; äldre HTTP+SSE är föråldrat.

Välj en körmiljö:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Lösningarna demonstrerar verktyg via stdio. Stdio undviker en lokal HTTP-lyssnare
men ersätter inte säker implementering av verktyg eller behörighetskontroll. Följ varje
guides instruktioner för en klient som stöder målprotokollet.

## Nästa steg

Fortsätt med [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->