# Implementering af Azure Content Safety med MCP

Denne lektion er målrettet [MCP-specifikationen 2026-07-28][mcp-spec].
Anvend de aktuelle [autorisationskrav](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
og [officielle bedste praksis for sikkerhed](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Den beskriver et integrationsmønster, ikke en kørbar Azure SDK-implementering.
Der udrulles ingen Azure-ressourcer med det medfølgende lokale autorisationseksempel.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Niveau:** Designreference på mellemniveau. **Anslået tid:** 20 minutter,
eksklusive opsætning.

**Forudsætninger:** Læs [begreberne bag Azure Content Safety](./azure-content-safety.md)
og gennemfør [sikkerhedslektionen](./README.md). **Middleware** er kode, der
kører som en del af anmodningsbehandlingen; en **klassifikator** analyserer indhold for
potentielle risici. Resultatet fra en klassifikator giver ikke autorisation. Se
[de avancerede begreber](./README.md#terms-for-the-advanced-references) om OAuth
anmodningsbegreber. Denne side beskriver, hvor kontroller hører hjemme; det er ikke en kørbar
Azure SDK-implementering. Brug den tilknyttede Azure-lynstartvejledning til opsætning af tjenesten.

## Læringsmål

Når du har læst denne designreference, vil du kunne:

- Placere indholdskontrol og autorisation i et anmodningsflow.
- Beskrive, hvad du skal gøre, hvis en påkrævet indholdskontrol får timeout.

> **OWASP MCP-risiko, der adresseres**: [MCP06 – undergravning af hensigtsflow](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

For at styrke MCP-sikkerheden mod promptinjektion, værktøjsforgiftning og andre AI-specifikke sårbarheder anbefales det på det kraftigste at integrere Azure Content Safety. Denne implementeringsvejledning er i overensstemmelse med [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O-sikkerhed.

## Integration med MCP-server

Hvis du vil integrere Azure Content Safety med din MCP-server, skal du tilføje indholdssikkerhedsfilteret som middleware i din anmodningsbehandlingspipeline:

1. Initialisér filteret under serverstart.
2. Autentificér hver anmodning, valider omfang og argumenter, og kontrollér dens
   `Host`, `Origin`, reserverede `_meta`og spejlede HTTP-headere.
3. Kontrollér ikke-betroet indhold, før værktøjet udføres. Hold driftstilladelser
   uafhængige af indholdsklassifikatorens afgørelse.
4. Kontrollér udgående indhold, før du returnerer det, herunder indhold, der er hentet
   fra underordnede værktøjer. Bevar protokollens `resultType` konvolut.
5. Registrér redigerede sikkerhedshændelser, og udsend alarmer om overtrædelser af politikker uden at
   logge tokens, personoplysninger eller råt følsomt indhold.
6. Hvis indholdskontrollen mislykkes, skal du stoppe den beskyttede handling og returnere en eksplicit
   fejl. Fortsæt aldrig, som om sikkerhedskontrollen var bestået.

MCP `2026-07-28` har ikke noget initialiseringshåndtryk eller nogen protokolsession. Brug
`server/discover` og eksplicitte argumenter eller principal-bundne handles. Ved
MRTR skal du godkende igen og kontrollere indholdet ved hver gentagelse. Bekræft beskyttede
`requestState` før brug. Se
[tjeklisten for anmodningsmodellen](./README.md#secure-the-current-request-model).

Indholdskontrol kan hjælpe med at identificere usikker eller fjendtlig tekst, men den kan ikke
garantere, at værktøjsforgiftning, dataeksfiltrering eller skadeligt indhold opdages.
Brug værktøjsintegritetskontroller, adgangskontroller og outputhåndtering som separate
forsvar.

## Kontrollér et fejlforløb

Antag, at indholdskontroltjenesten får timeout, før et værktøj udfører en handling,
som din politik kræver, at det kontrollerer. Stop handlingen, og returnér en
eksplicit fejl i stedet for at behandle timeouten som et bestået resultat. Prøv kun igen,
når en ny anmodning er godkendt, og indholdskontrollen lykkes.

## Bedste praksis for integration af Azure Content Safety

1. **Brugerdefinerede blokeringslister**: Opret brugerdefinerede blokeringslister specifikt til MCP-injektionsmønstre
2. **Justering af alvorlighedsgrad**: Tilpas tærsklerne for alvorlighedsgrad efter dit specifikke anvendelsestilfælde og din risikotolerance
3. **Omfattende dækning**: Anvend indholdssikkerhedskontroller på alle input og output
4. **Caching**: Nøgleinddel kontrolresultater efter indhold, politik,/modelversion og
   lejergrænse. Overhold `ttlMs`/`cacheScope` for MCP-resultater; genbrug ikke
   en anden principals cachelagrede indhold eller autorisationsbeslutninger.
5. **Fejlhåndtering**: Afvis som standard handlinger, der kræver kontrol,
   når tjenesten får timeout eller er utilgængelig; returnér en eksplicit fejl
6. **Brugerfeedback**: Giv brugerne tydelig feedback, når indhold blokeres af sikkerhedshensyn
7. **Kontinuerlig forbedring**: Opdatér regelmæssigt blokeringslister og mønstre i takt med nye trusler

Klassifikatorer forhindrer ikke pålideligt enhver promptinjektion. Behandl accepteret
indhold som ikke-betroet, håndhæv mindst mulige privilegier, lås filsystemadgang efter
opløsning af symbolske links, og kræv menneskelig godkendelse af følsomme handlinger.

## Yderligere ressourcer

### OWASP's MCP-sikkerhedsvejledning
- [OWASP's Azure-sikkerhedsvejledning til MCP](https://microsoft.github.io/mcp-azure-security-guide/) - Omfattende OWASP MCP Top 10 med Azure-implementering
- [MCP06 – promptinjektion](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Detaljerede mønstre til begrænsning af promptinjektion
- [MCP Security Summit Workshop](https://azure-samples.github.io/sherpa/) - Den praktiske Camp 3: I/O-sikkerhed omhandler indholdssikkerhed

### Azure-dokumentation
- [Oversigt over Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Dokumentation om Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Hurtigstart til Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## Hovedpointe

Kontrollér indhold som et separat lag, og stop beskyttede handlinger, når en påkrævet
indholdskontrol mislykkes. Fortsæt med at godkende anmodninger og begrænse værktøjsadgang.

## Hvad nu?

- Forrige: [Begreberne bag Azure Content Safety](./azure-content-safety.md)
- Tilbage til: [Sikkerhedslektion](./README.md)
- Fortsæt den grundlæggende læringsrejse: [Enkel autentificering](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->