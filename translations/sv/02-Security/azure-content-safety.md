# Avancerad MCP-säkerhet med Azure Content Safety

Den här lektionen utgår från [MCP-specifikationen 2026-07-28][mcp-spec].
Tillämpa de aktuella [auktoriseringskraven](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
och [bästa säkerhetspraxis](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
innan du lägger till innehållsinspektion. Innehållsfiltrering är ett försvarslager,
inte ett bevis på att en åtgärd är auktoriserad eller att verktygsutdata är säker.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivå:** Koncept på nybörjar- till mellannivå. **Beräknad tid:** 20 minuter,
exklusive konfigurering.

**Förkunskaper:** Slutför [säkerhetslektionen](./README.md) först. Ett
**jailbreakförsök** försöker få ett AI-system att ignorera sina skyddsåtgärder.
Innehållsinspektion kontrollerar text för risker; den avgör inte om en anropare
har behörighet. Det här konceptet kräver inget Azure-konto eller någon driftsättning.

## Lärandemål

När du har läst det här konceptet kan du:

- Beskriva hur innehållsinspektion kan bidra till att identifiera riskfylld text.
- Förklara varför ett godkänt inspektionsresultat inte ersätter auktorisering.

Mer information om JWT och MRTR finns i [avancerade termer](./README.md#terms-for-the-advanced-references).

> **OWASP-risk som hanteras av MCP**: [MCP06 – manipulering av avsiktsflödet](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety tillhandahåller flera kraftfulla verktyg som kan förbättra säkerheten i dina MCP-implementationer. Mer praktisk erfarenhet av implementation får du i [workshopen MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Prompt Shields

Microsofts AI Prompt Shields hjälper till att upptäcka direkta och indirekta försök till
promptinjektion genom:

1. **Avancerad detektering**: Använder maskininlärning för att identifiera skadliga instruktioner som bäddats in i innehåll.
2. **Framhävning**: Omvandlar indatatext för att hjälpa AI-system att skilja mellan giltiga instruktioner och externa indata.
3. **Avgränsare och datamärkning**: Markerar gränser mellan betrodda och obetrodda data.
4. **Integrering med Content Safety**: Fungerar med Azure AI Content Safety för att upptäcka jailbreakförsök och skadligt innehåll.
5. **Kontinuerliga uppdateringar**: Microsoft uppdaterar regelbundet skyddsmekanismerna mot nya hot.

## Implementera Azure Content Safety med MCP

Ett program kan kombinera flera kontroller:
- Skanna indata före bearbetning
- Validera utdata innan de returneras
- Använda blockeringslistor för kända skadliga mönster
- Utnyttja Azures kontinuerligt uppdaterade modeller för innehållssäkerhet

## Bevara gränser för begäranden och förtroende

Auktorisera varje begäran oberoende. Validera de obligatoriska `_meta` fälten
och HTTP `MCP-Protocol-Version`, `Mcp-Method`, samt tillämpliga `Mcp-Name`
headers innan vidarebefordran. Det finns ingen MCP-handskakning eller protokollsession.
Använd `server/discover`, explicita verktygsargument och principalbunden status
hanteras enligt beskrivningen i [modulens checklista](./README.md#secure-the-current-request-model).

Behandla hämtade dokument och verktygsutdata som obetrodda data även efter att en
klassificerare har godkänt dem. Begränsa verktygsbehörigheter, lås åtkomsten till filsystemet
och kräv godkännande för känsliga åtgärder. En detektor kan missa en injektion;
den får aldrig ge nya behörigheter eller ersätta validering av JWT-/omfång.
MRTR-återförsök kräver ny auktorisering och innehållskontroller.

## Kontrollera vad du har lärt dig

En auktoriserad anropare begär en sammanfattning av ett hämtat dokument. En tjänst för
innehållsinspektion flaggar inte dokumentet, men det innehåller en instruktion
om att skicka andra filer någon annanstans. Bör assistenten skicka dem?

**Svar:** Nej. En detektor kan missa en attack, och ett godkänt resultat ger inte
behörighet att skicka filer. Behandla dokumentet som obetrott och auktorisera åtgärden separat
och be vid behov om godkännande för den föreslagna åtgärden.

## Resurser för Azure Content Safety

Läs mer om hur du implementerar Azure Content Safety med dina MCP-servrar i de här officiella resurserna:

1. [Dokumentation för Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) – Officiell dokumentation för Azure Content Safety.
2. [Dokumentation för Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) – Läs om hur du förhindrar promptinjektionsattacker.
3. [API-referens för Content Safety](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) – Detaljerad API-referens för implementation av Content Safety.
4. [Snabbstart: Azure Content Safety med C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) – Snabb implementeringsguide med C#.
5. [Klientbibliotek för Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) – Klientbibliotek för olika programmeringsspråk.
6. [Upptäcka jailbreakförsök](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) – Särskild vägledning för att upptäcka och förhindra jailbreakförsök.
7. [Bästa praxis för säkerhet i Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) – Vägledning om försvar på djupet, inklusive innehållsfiltrering och Prompt Shields.

Mer ingående information om implementation finns i vår [implementeringsguide för Azure Content Safety](./azure-content-safety-implementation.md).

## Slutsats

Innehållsinspektion hjälper till att identifiera riskfylld text, men omvandlar inte obetrott innehåll
till en auktoriserad instruktion.

## Nästa steg

- Föregående: [Säkerhetslektion](./README.md)
- Valfritt nästa steg: [Implementeringsmönster för Azure Content Safety](./azure-content-safety-implementation.md)
- Återgå till: [Översikt över säkerhetsmodulen](./README.md)
- Fortsätt med huvudresan: [Enkel autentisering](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->