# Var lektion 3.14 flyttade: fråga en användare eller en modell

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

De fristående exemplen med bloggsammanfattningar och produktbeskrivningar har
tagits bort. Sampling är föråldrat enligt SEP-2577, även när dess nyttolast skickas
genom en begäran med flera rundresor (MRTR). Nya implementationer bör använda
direkta API:er från modellleverantörer. Se [registret över föråldrade funktioner](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
och [ändringsloggen för revisioner](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Vad ersatte detta

Välj den rad som motsvarar det du försöker göra:

| Du vill… | Gå till | Varför |
| --- | --- | --- |
| **Fråga en användare** om ett värde som saknas och inte är känsligt | [3.18 Begäranden med flera rundresor](../18-multi-round-trip/README.md) | Servern returnerar ett `input_required` resultat med en begäran om elicitering, och klienten försöker igen med användarens svar. Exempel för Python, TypeScript och C# är körbara. |
| **Fråga en modell** att generera text från din server | [5.6 Anropa en modell direkt](../../05-AdvancedTopics/mcp-sampling/README.md) | Servern ansvarar för leverantörskonfigurationen, kostnadsgränserna och autentiseringsuppgifterna. Detta ersätter också den borttagna jämförelsen av direkta LLM-anrop. |
| **Fråga en modell** från din klient eller värd | [3.3 LLM-klienter](../03-llm-client/README.md) | Klienten hanterar leverantörens autentiseringsuppgifter, modellval och godkännande av verktyg. Exemplen omfattar Python, TypeScript och C#, Java och Rust. |
| **Ge servern kontext**, som vilket dokument som ska användas | [3.17 tillståndslös kärna](../17-stateless-core/README.md) och [5.4 explicit kontext](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Använd tillåtelselistebaserade argument, resurs-URI:er och anropsbundna handtag i stället för en Roots-funktion. |

Håll fortsättningstillståndet opakt och återge det oförändrat. Tillståndets integritet och
giltighetstid ersätter inte anroparens behörighetskontroll och förhindrar inte dubbla skrivningar:
behörighetskontrollera varje nytt försök och använd beständig idempotens knuten till anroparen för ändringar.
De [gemensamma Python-kontrollerna](../tests/python/README.md#protocol-and-security-checks)
omfattar fortfarande manipulering, giltighetstid och begärans/anropsbindning samt täckning för återuppspelning, med en
testfixtur som endast gäller elicitering.

Den här vägen finns kvar som en ersättningsnotering för befintliga bokmärken. Ingen Sampling-
uppgift eller körbart Sampling-exempel finns kvar här.

## Vad händer härnäst

Fortsätt till [MCP Apps](../15-mcp-apps/README.md) eller gå tillbaka till
[inlärningsvägen](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->