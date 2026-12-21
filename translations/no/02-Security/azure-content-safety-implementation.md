# Implementering av Azure Content Safety med MCP

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28][mcp-spec].
Følg gjeldende [autorisasjonskrav](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
og [offisielle anbefalte fremgangsmåter for sikkerhet](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Den beskriver et integrasjonsmønster, ikke en kjørbar Azure SDK-implementering.
Det tilhørende lokale autorisasjonseksemplet distribuerer ingen Azure-ressurser.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivå:** Referanse for design på mellomnivå. **Anslått tidsbruk:** 20 minutter,
uten oppsett.

**Forutsetninger:** Les [konsepter for Azure Content Safety](./azure-content-safety.md)
og fullfør [sikkerhetsleksjonen](./README.md). **Mellomvare** er kode som
kjører som en del av behandlingen av forespørsler; en **klassifikator** analyserer innhold for å finne
potensielle risikoer. Resultatet fra en klassifikator gir ikke autorisasjon. Se
[avanserte begreper](./README.md#terms-for-the-advanced-references) for OAuth
begreper for forespørsler. Denne siden beskriver hvor kontrollene hører hjemme; den er ikke en kjørbar
Azure SDK-implementering. Bruk den tilknyttede Azure-hurtigstarten for å sette opp tjenesten.

## Læringsmål

Når du har lest denne designreferansen, skal du kunne:

- Plassere innholdskontroll og autorisasjon i en forespørselsflyt.
- Beskrive hva du skal gjøre når en påkrevd kontroll av innholdet får tidsavbrudd.

> **OWASP MCP-risiko som adresseres**: [MCP06 – undergraving av intensjonsflyt](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

For å styrke MCP-sikkerheten mot prompt-injeksjon, verktøyforgiftning og andre AI-spesifikke sårbarheter anbefales det på det sterkeste å integrere Azure Content Safety. Denne implementeringsveiledningen er i tråd med [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Integrasjon med MCP-server

For å integrere Azure Content Safety med MCP-serveren din legger du til innholdsfilteret som mellomvare i behandlingsløpet for forespørsler:

1. Initialiser filteret når serveren starter.
2. Autentiser hver forespørsel, valider omfang og argumenter, og kontroller forespørselens
   `Host`, `Origin`, reserverte `_meta`og speilede HTTP-hoder.
3. Kontroller ikke-klarert innhold før verktøyet kjøres. Hold tillatelsene for operasjoner
   uavhengige av avgjørelsen fra innholdsklassifikatoren.
4. Kontroller utgående innhold før du returnerer det, inkludert innhold som er hentet
   fra nedstrømsverktøy. Bevar protokollens `resultType` konvolutt.
5. Registrer redigerte sikkerhetshendelser, og varsle om brudd på retningslinjene uten å
   logge token, personopplysninger eller rått sensitivt innhold.
6. Hvis kontrollen mislykkes, må du stanse den beskyttede handlingen og returnere en tydelig
   feil. Fortsett aldri som om sikkerhetskontrollen var bestått.

MCP `2026-07-28` har ingen initialiseringshåndtrykk eller protokolløkt. Bruk
`server/discover` og eksplisitte argumenter eller håndtak knyttet til en prinsipal. For
MRTR må du autorisere på nytt og kontrollere innholdet ved hvert nytt forsøk; bekreft
`requestState` før bruk. Se
[sjekklisten for forespørselsmodellen](./README.md#secure-the-current-request-model).

Innholdskontroll kan bidra til å oppdage utrygg eller fiendtlig tekst, men kan ikke
garantere at verktøyforgiftning, dataeksfiltrering eller skadelig innhold oppdages.
Bruk integritetskontroller av verktøy, tilgangskontroller og håndtering av utdata som separate
forsvarstiltak.

## Kontroller et feilscenario

Anta at kontrolltjenesten får tidsavbrudd før et verktøy utfører en handling
som retningslinjene dine krever at kontrolleres. Stans handlingen og returner en
tydelig feil i stedet for å behandle tidsavbruddet som et bestått resultat. Prøv på nytt først
etter at en ny forespørsel er autorisert og kontrollen er fullført uten feil.

## Anbefalte fremgangsmåter for integrering av Azure Content Safety

1. **Egendefinerte blokkeringslister**: Opprett egendefinerte blokkeringslister spesielt for MCP-injeksjonsmønstre
2. **Justering av alvorlighetsgrad**: Juster tersklene for alvorlighetsgrad ut fra det konkrete bruksområdet og risikotoleransen din
3. **Omfattende dekning**: Bruk innholdssikkerhetskontroller på alle inndata og utdata
4. **Bufring**: Bruk innhold, policy/modellversjon og
   tenant-grensen som nøkkel. Respekter `ttlMs`/`cacheScope` for MCP-resultater; ikke gjenbruk
   bufret innhold eller autorisasjonsavgjørelser fra en annen prinsipal.
5. **Håndtering av feil**: Avvis som standard operasjoner som krever kontroll
   hvis tjenesten får tidsavbrudd eller ikke er tilgjengelig; returner en tydelig feil
6. **Tilbakemeldinger fra brukere**: Gi brukerne tydelige tilbakemeldinger når innhold blokkeres av sikkerhetshensyn
7. **Kontinuerlig forbedring**: Oppdater blokkeringslister og mønstre regelmessig basert på nye trusler

Klassifikatorer forhindrer ikke pålitelig alle prompt-injeksjoner. Behandle godkjent
innhold som ikke-klarert, håndhev minste privilegium, lås filsystemtilgang etter
oppløsning av symbolske lenker, og behold krav om menneskelig godkjenning for sensitive handlinger.

## Flere ressurser

### OWASP-veiledning for MCP-sikkerhet
- [OWASP-veiledning for Azure-sikkerhet med MCP](https://microsoft.github.io/mcp-azure-security-guide/) – Omfattende OWASP MCP Top 10 med Azure-implementering
- [MCP06 – prompt-injeksjon](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) – Detaljerte mønstre for å redusere risikoen for prompt-injeksjon
- [MCP Security Summit Workshop](https://azure-samples.github.io/sherpa/) – Praktisk Camp 3: I/O Security dekker innholdssikkerhet

### Azure-dokumentasjon
- [Oversikt over Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Dokumentasjon for Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Hurtigstart for Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## Hovedpoeng

Kontroller innhold som et separat lag, og stans beskyttede handlinger når en påkrevd
innholdskontroll mislykkes. Fortsett å autorisere forespørsler og begrense verktøytilgang.

## Hva skjer videre

- Forrige: [konsepter for Azure Content Safety](./azure-content-safety.md)
- Gå tilbake til: [sikkerhetsleksjonen](./README.md)
- Fortsett den grunnleggende læringsreisen: [Enkel autentisering](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->