# Avanceret MCP-sikkerhed med Azure Content Safety

Denne lektion er målrettet [MCP-specifikation 2026-07-28][mcp-spec].
Anvend de gældende [autoriseringskrav](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
og [bedste praksis for sikkerhed](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
før du tilføjer indholdskontrol. Indholdsfiltrering er ét forsvarslag,
ikke et bevis på, at en handling er autoriseret, eller at værktøjsoutput er sikkert.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Niveau:** Begynder-til-mellemniveau-koncept. **Anslået tid:** 20 minutter,
eksklusive opsætning.

**Forudsætninger:** Gennemfør [sikkerhedslektionen](./README.md) først. Et
**jailbreak-forsøg** forsøger at få et AI-system til at ignorere sine sikkerhedsforanstaltninger.
Indholdskontrol undersøger tekst for risici; den afgør ikke, om en bruger
har tilladelse. Dette koncept kræver hverken en Azure-konto eller en udrulning.

## Læringsmål

Når du har læst dette koncept, vil du kunne:

- Beskrive, hvordan indholdskontrol kan hjælpe med at identificere risikabel tekst.
- Forklare, hvorfor et godkendt kontrolresultat ikke erstatter autorisering.

Se [avancerede termer](./README.md#terms-for-the-advanced-references).

> **OWASP-risiko i MCP, der adresseres**: [MCP06 – undergravning af hensigtsflow](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety indeholder flere effektive værktøjer, der kan styrke sikkerheden i dine MCP-implementeringer. Se [workshoppen på MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O-sikkerhed.

## Prompt Shields

Microsofts AI Prompt Shields hjælper med at registrere direkte og indirekte promptinjektions
forsøg gennem:

1. **Avanceret registrering**: Bruger maskinlæring til at identificere skadelige instruktioner indlejret i indhold.
2. **Fremhævelse**: Transformerer inputtekst for at hjælpe AI-systemer med at skelne mellem gyldige instruktioner og eksterne input.
3. **Afgrænsere og datamærkning**: Markerer grænser mellem betroede og ikke-betroede data.
4. **Integration med Content Safety**: Fungerer sammen med Azure AI Content Safety for at registrere jailbreak-forsøg og skadeligt indhold.
5. **Løbende opdateringer**: Microsoft opdaterer regelmæssigt beskyttelsesmekanismer mod nye trusler.

## Implementering af Azure Content Safety med MCP

Et program kan kombinere flere kontroller:
- Scanning af input før behandling
- Validering af output før returnering
- Brug af blokeringslister over kendte skadelige mønstre
- Udnyttelse af Azures løbende opdaterede modeller til indholdssikkerhed

## Bevar grænser for anmodninger og tillid

Autoriser hver anmodning uafhængigt. Valider de påkrævede `_meta` felter
og HTTP `MCP-Protocol-Version`, `Mcp-Method`, samt relevante `Mcp-Name`
headere før afsendelse. Der findes intet MCP-håndtryk eller nogen protokolsession.
Brug `server/discover`, eksplicitte værktøjsargumenter og tilstand, der er knyttet til principalen
håndtag som beskrevet i [modulets tjekliste](./README.md#secure-the-current-request-model).

Behandl hentede dokumenter og værktøjsoutput som ikke-betroede data, også efter at en
klassifikator har godkendt dem. Begræns værktøjstilladelser, begræns adgang til filsystemet,
og kræv godkendelse ved følsomme handlinger. En detektor kan overse en injektion;
den må aldrig give nye tilladelser eller erstatte validering af JWT/scopes.
MRTR-genforsøg kræver fornyet autorisering og indholdskontrol.

## Test din forståelse

En autoriseret bruger anmoder om et resumé af et hentet dokument. En tjeneste til
indholdskontrol markerer ikke dokumentet, men det indeholder en instruktion
om at sende andre filer et andet sted hen. Bør assistenten sende dem?

**Svar:** Nej. En detektor kan overse et angreb, og et godkendt resultat
giver ikke tilladelse til at sende filer. Behandl dokumentet som ikke-betroet, og autoriser separat
den foreslåede handling; bed om godkendelse, hvor det er relevant.

## Ressourcer om Azure Content Safety

Hvis du vil vide mere om implementering af Azure Content Safety med dine MCP-servere, kan du se disse officielle ressourcer:

1. [Dokumentation til Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Officiel dokumentation til Azure Content Safety.
2. [Dokumentation til Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Lær, hvordan du forhindrer promptinjektionsangreb.
3. [API-reference til Content Safety](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Detaljeret API-reference til implementering af Content Safety.
4. [Hurtigstart: Azure Content Safety med C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Hurtig implementeringsvejledning med C#.
5. [Klientbiblioteker til Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Klientbiblioteker til forskellige programmeringssprog.
6. [Registrering af jailbreak-forsøg](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Specifik vejledning i at registrere og forhindre jailbreak-forsøg.
7. [Bedste praksis for sikkerhed i Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Forsvar i dybden, herunder indholdsfiltrering og Prompt Shields.

Se vores [vejledning til implementering af Azure Content Safety](./azure-content-safety-implementation.md).

## Hovedpointe

Indholdskontrol hjælper med at identificere risikabel tekst, men gør ikke ikke-betroet indhold
til en autoriseret instruktion.

## Hvad nu?

- Forrige: [Sikkerhedslektion](./README.md)
- Valgfrit næste trin: [Implementeringsmønster for Azure Content Safety](./azure-content-safety-implementation.md)
- Vend tilbage til: [Oversigt over sikkerhedsmodulet](./README.md)
- Fortsæt den grundlæggende læringsrejse: [Enkel godkendelse](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->