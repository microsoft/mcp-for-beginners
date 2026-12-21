# Avansert MCP-sikkerhet med Azure Content Safety

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28][mcp-spec].
Følg gjeldende [autorisasjonskrav](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
og [beste praksis for sikkerhet](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
før du legger til innholdskontroll. Filtrering av innhold er ett forsvarslag,
ikke et bevis på at en handling er autorisert eller at verktøyutdata er trygge.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivå:** Nybegynner- til middels nivå. **Anslått tidsbruk:** 20 minutter,
utenom oppsett.

**Forkunnskaper:** Fullfør [sikkerhetsleksjonen](./README.md) først. Et
**jailbreak-forsøk** prøver å få et KI-system til å ignorere sikkerhetstiltakene sine.
Innholdskontroll undersøker tekst for risikoer; den avgjør ikke om en innringer
har tillatelse. Dette konseptet krever ingen Azure-konto eller distribusjon.

## Læringsmål

Når du har lest dette konseptet, skal du kunne:

- Beskrive hvordan innholdskontroll kan bidra til å identifisere risikabel tekst.
- Forklare hvorfor et godkjent resultat fra innholdskontroll ikke erstatter autorisasjon.

Se [avanserte begreper](./README.md#terms-for-the-advanced-references).

> **OWASP-risiko som adresseres**: [MCP06 – omgåelse av intensjonsflyt](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety tilbyr flere kraftige verktøy som kan styrke sikkerheten i MCP-implementeringene dine. Hvis du vil ha praktisk erfaring med implementering, kan du se [workshopen på MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O-sikkerhet.

## Prompt Shields

Microsofts Prompt Shields for KI bidrar til å oppdage direkte og indirekte forsøk på
promptinjeksjon gjennom:

1. **Avansert deteksjon**: Bruker maskinlæring til å identifisere ondsinnede instruksjoner som er innebygd i innhold.
2. **Spotlighting**: Transformerer inndatatekst for å hjelpe KI-systemer med å skille mellom gyldige instruksjoner og eksterne inndata.
3. **Skilletegn og datamerking**: Markerer grenser mellom betrodde og ikke-betrodde data.
4. **Integrasjon med Content Safety**: Fungerer med Azure AI Content Safety for å oppdage jailbreak-forsøk og skadelig innhold.
5. **Kontinuerlige oppdateringer**: Microsoft oppdaterer regelmessig beskyttelsesmekanismer mot nye trusler.

## Implementering av Azure Content Safety med MCP

Et program kan kombinere flere kontroller:
- Skanning av inndata før behandling
- Validering av utdata før de returneres
- Bruk av blokkeringslister for kjente skadelige mønstre
- Utnyttelse av Azures kontinuerlig oppdaterte modeller for innholdssikkerhet

## Bevar grenser for forespørsler og tillit

Autoriser hver forespørsel uavhengig. Valider de påkrevde `_meta` feltene
og HTTP- `MCP-Protocol-Version`, `Mcp-Method`, samt gjeldende `Mcp-Name`
headere før videresending. Det finnes ingen MCP-håndtrykk eller protokolløkt.
Bruk `server/discover`, eksplisitte verktøyargumenter og tilstand knyttet til den aktuelle principalen
håndtak, som beskrevet i [modulens sjekkliste](./README.md#secure-the-current-request-model).

Behandle hentede dokumenter og verktøyutdata som ikke-betrodde data, selv etter at en
klassifikator har godkjent dem. Begrens verktøytillatelser, lås filsystemtilgangen,
og krev godkjenning for sensitive handlinger. En detektor kan overse en injeksjon;
den må aldri gi nye tillatelser eller erstatte validering av JWT-/omfang.
MRTR-forsøk på nytt krever fornyet autorisasjon og innholdskontroller.

## Test forståelsen din

En autorisert innringer ber om et sammendrag av et hentet dokument. En tjeneste for
innholdskontroll flagger ikke dokumentet, men det inneholder en instruksjon
om å sende andre filer et annet sted. Bør assistenten sende dem?

**Svar:** Nei. En detektor kan overse et angrep, og et godkjent resultat gir ikke
tillatelse til å sende filer. Behandle dokumentet som ikke-betrodd, og autoriser handlingen separat. Be om godkjenning
for den foreslåtte handlingen der det er hensiktsmessig.

## Ressurser for Azure Content Safety

Hvis du vil lære mer om å implementere Azure Content Safety med MCP-serverne dine, kan du se disse offisielle ressursene:

1. [Dokumentasjon for Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) – Offisiell dokumentasjon for Azure Content Safety.
2. [Dokumentasjon for Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) – Lær hvordan du kan forhindre promptinjeksjonsangrep.
3. [API-referanse for Content Safety](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) – Detaljert API-referanse for implementering av Content Safety.
4. [Hurtigstart: Azure Content Safety med C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) – Hurtigveiledning for implementering med C#.
5. [Klientbiblioteker for Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) – Klientbiblioteker for ulike programmeringsspråk.
6. [Oppdage jailbreak-forsøk](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) – Spesifikk veiledning om hvordan du oppdager og forhindrer jailbreak-forsøk.
7. [Beste praksis for sikkerhet i Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) – Dybdeforsvar, inkludert innholdsfiltrering og Prompt Shields.

Se vår veiledning for [implementering av Azure Content Safety](./azure-content-safety-implementation.md).

## Hovedpoeng

Innholdskontroll bidrar til å identifisere risikabel tekst, men gjør ikke ikke-betrodd innhold
til en autorisert instruksjon.

## Hva nå?

- Forrige: [Sikkerhetsleksjon](./README.md)
- Valgfritt neste steg: [Implementeringsmønster for Azure Content Safety](./azure-content-safety-implementation.md)
- Tilbake til: [Oversikt over sikkerhetsmodulen](./README.md)
- Fortsett den grunnleggende læringsreisen: [Enkel autentisering](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->