# Implementera Azure Content Safety med MCP

Den här lektionen utgår från [MCP-specifikationen 2026-07-28][mcp-spec].
Tillämpa de aktuella [auktoriseringskraven](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
och [officiella säkerhetsmetoder](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Den beskriver ett integrationsmönster, inte en körbar Azure SDK-implementering.
Inga Azure-resurser distribueras med det medföljande lokala auktoriseringsexemplet.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivå:** Referens för design på mellannivå. **Beräknad tid:** 20 minuter,
exklusive konfiguration.

**Förkunskaper:** Läs om [begreppen bakom Azure Content Safety](./azure-content-safety.md)
och slutför [säkerhetslektionen](./README.md). **Middleware** är kod som
körs som en del av begärandebehandlingen; en **klassificerare** analyserar innehåll för att hitta
potentiella risker. En klassificerares resultat ger inte behörighet. Se
[avancerade begrepp](./README.md#terms-for-the-advanced-references) för OAuth
begrepp för begäranden. Den här sidan beskriver var kontrollerna hör hemma; den är inte en körbar
Azure SDK-implementering. Använd den länkade Azure-snabbstarten för att konfigurera tjänsten.

## Lärandemål

När du har läst den här designreferensen kommer du att kunna:

- Placera innehållsgranskning och auktorisering i ett begärandeflöde.
- Beskriva vad du ska göra om en obligatorisk granskningskontroll får timeout.

> **OWASP MCP-risk som hanteras**: [MCP06 – Intent Flow Subversion](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

För att stärka MCP-säkerheten mot promptinjektion, verktygsförgiftning och andra AI-specifika sårbarheter rekommenderas starkt att integrera Azure Content Safety. Den här implementeringsguiden följer [workshopen på MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Integrering med MCP-server

Om du vill integrera Azure Content Safety med MCP-servern lägger du till filtret för innehållssäkerhet som middleware i bearbetningskedjan för begäranden:

1. Initiera filtret när servern startar.
2. Autentisera varje begäran, validera omfång och argument samt kontrollera dess
   `Host`, `Origin`, reserverade `_meta`och speglade HTTP-rubriker.
3. Granska ej betrott innehåll innan verktyget körs. Håll behörigheter för åtgärder
   åtskilda från innehållsklassificerarens beslut.
4. Granska utgående innehåll innan det returneras, inklusive innehåll som hämtats
   från nedströmsverktyg. Bevara protokollets `resultType` kuvert.
5. Logga redigerade säkerhetshändelser och avisera vid policyöverträdelser utan att
   logga token, personuppgifter eller rått känsligt innehåll.
6. Om granskningen misslyckas ska den skyddade åtgärden stoppas och ett uttryckligt
   fel returneras. Fortsätt aldrig som om en säkerhetskontroll hade godkänts.

MCP `2026-07-28` har ingen initieringshandskakning eller protokollsession. Använd
`server/discover` och uttryckliga argument eller principalbundna handtag. För
MRTR ska behörigheten kontrolleras på nytt och innehållet granskas vid varje återförsök; verifiera skyddade
`requestState` innan de används. Se
[checklistan för begärandemodellen](./README.md#secure-the-current-request-model).

Innehållsgranskning kan hjälpa till att identifiera osäker eller antagonistisk text, men den kan inte
garantera att verktygsförgiftning, dataexfiltrering eller skadligt innehåll upptäcks.
Använd kontroller av verktygsintegritet, åtkomstkontroller och utdatahantering som separata
skyddsåtgärder.

## Kontrollera ett feltillstånd

Anta att granskningstjänsten får timeout innan ett verktyg utför en åtgärd
som enligt din policy måste granskas. Stoppa åtgärden och returnera ett
uttryckligt fel i stället för att behandla timeouten som ett godkänt resultat. Försök igen endast
när en ny begäran har auktoriserats och granskningen har lyckats.

## Bästa praxis för integrering av Azure Content Safety

1. **Anpassade blockeringslistor**: Skapa anpassade blockeringslistor specifikt för MCP-injektionsmönster
2. **Justering av allvarlighetsgrad**: Justera tröskelvärden för allvarlighetsgrad utifrån ditt användningsfall och din risktolerans
3. **Omfattande täckning**: Tillämpa kontroller av innehållssäkerhet på alla indata och utdata
4. **Cachning**: Nyckla granskningsresultat efter innehåll, policy,/modellversion och
   tenantgräns. Följ `ttlMs`/`cacheScope` för MCP-resultat; återanvänd inte
   en annan principalens cachade innehåll eller auktoriseringsbeslut.
5. **Felsvar**: Misslyckas säkert för åtgärder som kräver granskning
   om tjänsten får timeout eller inte är tillgänglig; returnera ett uttryckligt fel
6. **Användaråterkoppling**: Ge användarna tydlig återkoppling när innehåll blockeras av säkerhetsskäl
7. **Kontinuerlig förbättring**: Uppdatera regelbundet blockeringslistor och mönster utifrån nya hot

Klassificerare förhindrar inte tillförlitligt alla promptinjektioner. Behandla godkänt
innehåll som ej betrott, tillämpa minsta privilegium, spärra filsystemsåtkomst efter
att symboliska länkar har lösts upp och kräv mänskligt godkännande för känsliga åtgärder.

## Ytterligare resurser

### OWASP:s säkerhetsvägledning för MCP
- [OWASP:s säkerhetsguide för Azure och MCP](https://microsoft.github.io/mcp-azure-security-guide/) – Omfattande OWASP MCP Top 10 med Azure-implementering
- [MCP06 – Prompt Injection](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) – Detaljerade mönster för att begränsa promptinjektion
- [Workshoppen på MCP Security Summit](https://azure-samples.github.io/sherpa/) – Den praktiska Camp 3: I/O Security behandlar innehållssäkerhet

### Azure-dokumentation
- [Översikt över Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Dokumentation om Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Snabbstart för Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## Sammanfattning

Granska innehåll som ett separat lager och stoppa skyddade åtgärder när en obligatorisk
granskning misslyckas. Fortsätt att auktorisera begäranden och begränsa verktygsåtkomst.

## Nästa steg

- Föregående: [Begrepp bakom Azure Content Safety](./azure-content-safety.md)
- Tillbaka till: [Säkerhetslektionen](./README.md)
- Fortsätt den grundläggande utbildningsvägen: [Enkel autentisering](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->