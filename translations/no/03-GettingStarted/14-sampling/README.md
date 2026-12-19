# Hvor leksjon 3.14 ble flyttet: spør en bruker eller en modell

Denne leksjonen er rettet mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

De frittstående eksemplene med bloggoppsummeringer og produktbeskrivelser er blitt
fjernet. Sampling er foreldet under SEP-2577, selv når nyttelasten sendes
gjennom en forespørsel med flere rundeturer (MRTR). Nye implementasjoner bør bruke
direkte API-er fra modellleverandører. Se [registeret over foreldede funksjoner](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
og [endringsloggen for revisjoner](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Hva erstattet dette

Velg raden som passer med det du prøver å gjøre:

| Du vil … | Gå til | Hvorfor |
| --- | --- | --- |
| **Spør en bruker** om en manglende, ikke-sensitiv verdi | [3.18 forespørsler med flere rundeturer](../18-multi-round-trip/README.md) | Serveren returnerer et `input_required` resultat med en forespørsel om informasjon, og klienten prøver på nytt med brukerens svar. Eksemplene i Python, TypeScript og C# kan kjøres. |
| **Be en modell** om å generere tekst fra serveren din | [5.6 Kall en modell direkte](../../05-AdvancedTopics/mcp-sampling/README.md) | Serveren håndterer leverandørkonfigurasjon, kostnadsgrenser og legitimasjon. Dette erstatter også den slettede sammenligningen av direkte bruk av LLM-er. |
| **Be en modell** fra klienten eller verten din | [3.3 LLM-klienter](../03-llm-client/README.md) | Klienten håndterer leverandørlegitimasjon, modellvalg og godkjenning av verktøy. Eksemplene dekker Python, TypeScript, C#, Java og Rust. |
| **Gi serveren kontekst**, for eksempel hvilket dokument som skal brukes | [3.17 tilstandsløs kjerne](../17-stateless-core/README.md) og [5.4 eksplisitt kontekst](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Bruk tillatte argumenter, ressurs-URI-er og håndtak knyttet til den som kaller, i stedet for en Roots-funksjon. |

Hold fortsettelsestilstanden ugjennomsiktig, og send den tilbake uendret. Integritet og
utløpstid for tilstanden erstatter ikke autorisasjon av den som kaller eller hindrer dupliserte skrivinger:
autoriser hvert nytt forsøk, og bruk varig idempotens knyttet til den som kaller, for mutasjoner.
De [delte Python-kontrollene](../tests/python/README.md#protocol-and-security-checks)
beholder dekning av manipulering, utløp, binding av forespørsel til/den som kaller og avspilling, med en test-fixture som bare bruker forespørsler om informasjon.
Kun forespørsler om informasjon.

Denne ruten beholdes som en erstatningsmerknad for eksisterende bokmerker. Ingen Sampling
tilordning eller kjørbart Sampling-eksempel finnes her lenger.

## Hva nå

Fortsett med [MCP Apps](../15-mcp-apps/README.md) eller gå tilbake til
[læringsløpet](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->