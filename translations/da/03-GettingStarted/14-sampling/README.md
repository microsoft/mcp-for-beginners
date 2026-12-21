# Hvor lektion 3.14 flyttede hen: spørg en bruger eller en model

Denne lektion følger [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

De selvstændige eksempler med blogresuméer og produktbeskrivelser er blevet
fjernet. Sampling er forældet ifølge SEP-2577, også når dens payload sendes
gennem en anmodning med flere round trips (MRTR). Nye implementeringer bør bruge
direkte API'er til modeludbydere. Se [registret over forældede funktioner](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
og [ændringsloggen for revisioner](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Hvad erstattede dette

Vælg den række, der passer til det, du vil gøre:

| Du vil… | Gå til | Hvorfor |
| --- | --- | --- |
| **Spørge en bruger** om en manglende, ikke-følsom værdi | [3.18 anmodninger med flere round trips](../18-multi-round-trip/README.md) | Serveren returnerer et `input_required` resultat med en elicitation-anmodning, og klienten prøver igen med brugerens svar. Eksempler i Python, TypeScript og C# eksempler kan køres. |
| **Spørge en model** om at generere tekst fra din server | [5.6 Kald en model direkte](../../05-AdvancedTopics/mcp-sampling/README.md) | Serveren styrer udbyderkonfigurationen, omkostningsgrænserne og legitimationsoplysningerne. Dette erstatter også den slettede direkte LLM-sammenligning. |
| **Spørge en model** fra din klient eller vært | [3.3 LLM-klienter](../03-llm-client/README.md) | Klienten håndterer udbyderens legitimationsoplysninger, valg af model og godkendelse af værktøjer. Eksemplerne dækker Python, TypeScript, C#, Java og Rust. |
| **Give serveren kontekst**, såsom hvilket dokument der skal bruges | [3.17 tilstandsløs kerne](../17-stateless-core/README.md) og [5.4 eksplicit kontekst](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Brug tilladte argumenter, ressource-URI'er og håndtag knyttet til den, der kalder, i stedet for en Roots-kapabilitet. |

Hold fortsættelsestilstanden uigennemsigtig, og send den uændret tilbage. Tilstandsintegritet og
udløb erstatter ikke godkendelse af den kaldende part og forhindrer ikke dobbelte skrivninger:
godkend hvert forsøg igen, og brug varig idempotens knyttet til den kaldende part ved ændringer.
De [fælles Python-kontroller](../tests/python/README.md#protocol-and-security-checks)
bevarer dækning af manipulation, udløb, anmodnings-/binding til den kaldende part og replay med en
testfixture, der kun bruger elicitation.

Denne vejledning bliver her som en erstatningsnote til eksisterende bogmærker. Der er ingen Sampling-
tildeling eller kørbart Sampling-eksempel tilbage her.

## Hvad nu

Fortsæt med [MCP Apps](../15-mcp-apps/README.md) eller vend tilbage til
[læringsforløbet](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->