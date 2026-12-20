# Bästa säkerhetsrutiner för MCP

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivå:** Referens för medel till avancerad nivå. **Beräknad tid:** 30 minuter,
exklusive installation.

**Förkunskaper:** Gå först igenom [säkerhetslektionen](./README.md) . En
**JWT** är ett tokenformat som innehåller anspråk; dess målgrupp anger vilken
tjänst som avses och dess scope anger tillåtna åtgärder. De
[avancerade termerna](./README.md#terms-for-the-advanced-references) förklarar MRTR,
PKCE och klientregistrering.

## Lärandemål

När du har läst den här referensen kan du:

- Skilja mellan tokenvalidering, tillståndsägarskap och kontroller av verktygsinnehåll.
- Välja vilka avsnitt i säkerhetschecklistan som gäller för en servergranskning.

## Välj en granskningsväg

Börja med tokensäkerhet, tillståndshandtag, AI-specifika hot och behörighetsavsnitt
(1–4). Avsnitt 5–12 omfattar valfria drift- och företagsrelaterade
rutiner. För varje kontroll ska du identifiera vilken komponent som tillämpar den och vilka
belägg du skulle granska; en checklista säkrar inte en server i sig.

**Kontroll:** Om en anropare skickar en giltig token för en annan server, ska
den här servern acceptera den? Nej. En token måste utfärdas för den här servern och uppfylla dess
auktoriseringskrav, inklusive eventuellt obligatoriskt scope.

> **Viktigt:** Det här dokumentet återspeglar
> [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> och de officiella
> [bästa säkerhetsrutinerna för MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Följ [auktoriseringsspecifikationen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
och [den aktuella checklistan för begärandemodellen](./README.md#secure-the-current-request-model).
Använd [det körbara auktoriseringsexemplet](./samples/cimd-dcr-auth/README.md) för att
öva på JWT-validering för varje begäran och operationsspecifika scope.

## Aktuella protokollgränser

MCP `2026-07-28` är tillståndslöst: inga `initialize`, sessionshuvuden på protokollnivå eller
fristående GET-ström. Upptäck funktioner med `server/discover` och skicka
de reserverade `_meta` fälten med varje begäran. Spegla på HTTP version,
metod och namngiven åtgärd i `MCP-Protocol-Version`, `Mcp-Method`, och
`Mcp-Name`. Validera `Host` och en eventuell `Origin`.

Resultat innehåller `resultType`; håll cachetips som beror på anroparen privata och
auktorisera cachelagrade läsningar på nytt. Ytterligare indata använder MRTR, inte oberoende
serverinitierade begäranden. Bind integritetsskyddade `requestState` till
anroparen, den ursprungliga åtgärden och giltighetstiden; auktorisera omförsök på nytt och tillämpa
engångsanvändning när så krävs.

## 🏔️ Praktisk säkerhetsutbildning

För praktisk erfarenhet av implementering rekommenderar vi **[workshopen MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** – en omfattande, guidad expedition för att säkra MCP-servrar i Azure. Workshopen går igenom alla risker i OWASP MCP Top 10 med metoden "sårbar → exploatera → åtgärda → validera".

Alla rutiner i det här dokumentet överensstämmer med **[OWASP:s säkerhetsguide för MCP i Azure](https://microsoft.github.io/mcp-azure-security-guide/)** för vägledning om Azure-specifik implementering.

## Grundläggande säkerhetsrutiner för MCP-implementationer

Model Context Protocol medför unika säkerhetsutmaningar som går utöver
traditionell programvarusäkerhet. Dessa rutiner behandlar grundläggande
krav och MCP-specifika hot, däribland promptinjektion, verktygsförgiftning,
kapning av tillståndshandtag, förväxlade ombudsproblem och sårbarheter med
vidarebefordran av token.

### **OBLIGATORISKA säkerhetskrav** 

**Kritiska krav från MCP-specifikationen:**

> **FÅR INTE**: MCP-servrar **FÅR INTE** acceptera några token som inte uttryckligen har utfärdats för MCP-servern
> 
> **MÅSTE**: MCP-servrar som implementerar auktorisering **MÅSTE** verifiera ALLA inkommande begäranden
>  
> **FÅR INTE**: MCP-servrar **FÅR INTE** betrakta innehav av ett tillståndshandtag som autentisering
>
> **MÅSTE**: MCP-proxyservrar som använder ett statiskt klient-ID från tredje part **MÅSTE**
> inhämta samtycke för varje MCP-klient innan auktorisering vidarebefordras

---

## 1. **Tokensäkerhet och autentisering**

**Kontroller för autentisering och auktorisering:**
   - **Grundlig granskning av auktorisering**: Granska MCP-serverns auktoriseringslogik grundligt för att säkerställa att endast avsedda användare och klienter får åtkomst till resurser
   - **Integrering med extern identitetsleverantör**: Använd etablerade identitetsleverantörer som Microsoft Entra ID i stället för att implementera egen autentisering
   - **Validering av tokenmålgrupp**: Validera alltid att token uttryckligen har utfärdats för MCP-servern; acceptera aldrig uppströmstoken
   - **Korrekt tokenlivscykel**: Implementera säker tokenrotation och förfalloprinciper samt förhindra återuppspelningsattacker med token
   - **Resursupptäckt**: Publicera metadata enligt RFC 9728 och en `resource_metadata`
     utmaning; inkludera RFC 8707 `resource` i auktoriserings- och tokenbegäranden
   - **Bindning till utfärdare**: Lagra registreringar och token med nycklar baserade på utfärdaren och
     registrera om med en nyvald auktoriseringsserver

**Säker lagring av token:**
   - Använd Azure Key Vault eller liknande säkra autentiseringsuppgiftslager för alla hemligheter
   - Kryptera token både i vila och under överföring
   - Rotera autentiseringsuppgifter regelbundet och övervaka obehörig åtkomst

## 2. **Säkerhet för tillståndshandtag och transport**

**Säkra rutiner för programtillstånd:**

- **Opaka tillståndshandtag**: Använd säkra, icke-deterministiska handtag för
   programtillstånd som sträcker sig över flera begäranden
- **Bindning till användare**: Bind handtag på serversidan till den autentiserade
   identiteten och avvisa återanvändning mellan användare
- **Livscykelhantering**: Låt handtag upphöra och återkalla dem för att begränsa sårbarhets-
   fönster
- **Auktorisering för varje begäran**: Betrakta aldrig ett tillståndshandtag som autentisering;
   auktorisera varje begäran som innehåller ett sådant handtag

**Säkerhet på transportlagret:**

- Kräv HTTPS för fjärrtransporter via HTTP i produktion
- Använd processisolering och miljöautentiseringsuppgifter för lokala stdio-servrar
- Konfigurera modern TLS med korrekt certifikatrotation och validering

## 3. **Skydd mot AI-specifika hot** 🤖

**Skydd mot promptinjektion:**
   - **Microsoft Prompt Shields**: Använd AI Prompt Shields för avancerad upptäckt och filtrering av skadliga instruktioner
   - **Indatavalidering**: Validera argument och tillämpa auktorisering; enbart indatavalidering förhindrar inte alla promptinjektioner eller förväxlade ombudsattacker
   - **Innehållsgränser**: Behandla verktygsutdata, resurstext och metadata som
     otillförlitliga data. Avgränsare och klassificerare är inte auktoriseringskontroller

**Förebyggande av verktygsförgiftning:**
   - **Validering av verktygsmetadata**: Implementera integritetskontroller för verktygsdefinitioner och övervaka oväntade ändringar
   - **Övervakning av dynamiska verktyg**: Övervaka beteendet vid körning och konfigurera aviseringar för oväntade körningsmönster
   - **Godkännandeflöden**: Kräv uttryckligt användargodkännande av ändringar av verktyg och funktioner

## 4. **Åtkomstkontroll och behörigheter**

**Principen om minsta privilegium:**
   - Ge MCP-servrar endast de minsta behörigheter som krävs för avsedd funktionalitet
   - Implementera rollbaserad åtkomstkontroll (RBAC) med detaljerade behörigheter
   - Granska behörigheter regelbundet och övervaka kontinuerligt privilegieeskalering

**Behörighetskontroller vid körning:**
   - Tillämpa resursgränser för att förhindra attacker som uttömmer resurser
   - Använd containerisolering för verktygens körningsmiljöer  
   - Begränsa filsystemåtkomst efter kanonisering och lösning av symboliska länkar;
     uttryckliga sökvägsargument och resurs-URI:er ger inte behörighet
   - Implementera just-in-time-åtkomst för administrativa funktioner

## 5. **Innehållssäkerhet och övervakning**

**Implementering av innehållssäkerhet:**
   - **Integrering med Azure Content Safety**: Använd Azure Content Safety för att upptäcka skadligt innehåll, jailbreak-försök och policyöverträdelser
   - **Beteendeanalys**: Implementera beteendeövervakning vid körning för att upptäcka avvikelser i MCP-serverns och verktygens körning
   - **Omfattande loggning**: Logga alla autentiseringsförsök, verktygsanrop och säkerhetshändelser i säker, manipulationsskyddad lagring

**Kontinuerlig övervakning:**
   - Aviseringar i realtid om misstänkta mönster och obehöriga åtkomstförsök  
   - Integrering med SIEM-system för centraliserad hantering av säkerhetshändelser
   - Regelbundna säkerhetsgranskningar och penetrationstester av MCP-implementationer

## 6. **Säkerhet i leveranskedjan**

**Verifiering av komponenter:**
   - **Sökning efter sårbarheter i beroenden**: Använd automatiserad sårbarhetsskanning för alla programvaruberoenden och AI-komponenter
   - **Validering av proveniens**: Verifiera ursprung, licensiering och integritet för modeller, datakällor och externa tjänster
   - **Signerade paket**: Använd kryptografiskt signerade paket och verifiera signaturer före driftsättning

**Säker utvecklingspipeline:**
   - **GitHub Advanced Security**: Implementera hemlighetsskanning, beroendeanalys och statisk analys med CodeQL
   - **CI/CD-säkerhet**: Integrera säkerhetsvalidering genom hela automatiserade distributionspipelines
   - **Artefaktintegritet**: Implementera kryptografisk verifiering av driftsatta artefakter och konfigurationer

## 7. **OAuth-säkerhet och förebyggande av förväxlade ombud**

**Implementering av OAuth 2.1:**

- **PKCE**: Använd auktoriseringskodflödet med **S256**
- **Klientregistrering**: Föredra Client ID Metadata Documents eller
  förhandsregistrering; använd inaktuell dynamisk klientregistrering endast som
  reservlösning för kompatibilitet
- **Uttryckligt samtycke**: MCP-proxyservrar som använder ett statiskt klient-ID från tredje part måste
  inhämta samtycke för varje MCP-klient innan auktorisering vidarebefordras
- **Validering av omdirigerings-URI**: Kräv exakt kontroll av omdirigerings-URI och klient-ID
- **Svarsutfärdare**: Jämför en eventuell RFC 9207- `iss` exakt med den
  validerade utfärdare som registrerades före omdirigeringen, även om den inte annonserats.
  Avvisa en saknad `iss` när stöd har annonserats, före kodutväxling
- **CIMD och SSRF vid upptäckt**: Validera metadatans identitet och omdirigerings-URI:er.
  Begränsa utgående trafik, lösta IP-adresser, omdirigeringar, DNS-ändringar, svarsstorlekar och
  tidsgränser; anta inte att en HTTPS-URL är säker att hämta

### Äldre anmärkningar

[Roots, Sampling, Logging och DCR är föråldrade](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
men har inte tagits bort i den här versionen. Föredra uttryckliga sökvägsargument med begränsning,
direkta leverantörs-API:er, stderr/OpenTelemetry samt CIMD eller förhandsregistrering.
Om protokollogging behålls ska du ange `io.modelcontextprotocol/logLevel` i
varje begärans `_meta`; använd inte en beständig inställning för loggningsnivå.

**Proxysäkerhet:**

- Förhindra kringgående av auktorisering genom utnyttjande av statiska klient-ID:n
- Implementera korrekta samtyckesflöden för API-åtkomst från tredje part
- Övervaka stöld av auktoriseringskoder och obehörig API-åtkomst

## 8. **Incidenthantering och återställning**

**Kapacitet för snabb respons:**
   - **Automatiserad respons**: Implementera automatiserade system för rotation av autentiseringsuppgifter och begränsning av hot
   - **Rutiner för återställning**: Möjlighet att snabbt återgå till kända, fungerande konfigurationer och komponenter
   - **Forensisk kapacitet**: Detaljerade granskningsspår och loggning för incidentutredningar

**Kommunikation och samordning:**
   - Tydliga eskaleringsrutiner för säkerhetsincidenter
   - Integrering med organisationens incidenthanteringsteam
   - Regelbundna simuleringar av säkerhetsincidenter och övningar

## 9. **Efterlevnad och styrning**

**Regelefterlevnad:**
   - Säkerställ att MCP-implementationer uppfyller branschspecifika krav (GDPR, HIPAA, SOC 2)
   - Implementera dataklassificering och integritetsskydd för AI-databehandling
   - Upprätthåll omfattande dokumentation för efterlevnadsgranskningar

**Ändringshantering:**
   - Formella säkerhetsgranskningsprocesser för alla ändringar i MCP-system
   - Versionshantering och godkännandeflöden för konfigurationsändringar
   - Regelbundna efterlevnadsbedömningar och gap-analyser

## 10. **Avancerade säkerhetskontroller**

**Zero Trust-arkitektur:**
   - **Lita aldrig, verifiera alltid**: Kontinuerlig verifiering av användare, enheter och anslutningar
   - **Mikrosegmentering**: Detaljerade nätverkskontroller som isolerar enskilda MCP-komponenter
   - **Villkorlig åtkomst**: Riskbaserade åtkomstkontroller som anpassas efter aktuell kontext och aktuellt beteende

**Programskydd vid körning:**
   - **Självskydd för program vid körning (RASP)**: Använd RASP-tekniker för hotdetektering i realtid
   - **Övervakning av programprestanda**: Övervaka prestandaavvikelser som kan tyda på attacker
   - **Dynamiska säkerhetsprinciper**: Implementera säkerhetsprinciper som anpassas efter det aktuella hotlandskapet

## 11. **Integrering med Microsofts säkerhetsekosystem**

**Omfattande Microsoft-säkerhet:**
   - **Microsoft Defender for Cloud**: Hantering av molnsäkerhetsstatus för MCP-arbetsbelastningar
   - **Azure Sentinel**: Molnbaserade SIEM- och SOAR-funktioner för avancerad hotdetektering
   - **Microsoft Purview**: Datastyrning och efterlevnad för AI-arbetsflöden och datakällor

**Identitets- och åtkomsthantering:**
   - **Microsoft Entra ID**: Hantering av företagsidentiteter med principer för villkorlig åtkomst
   - **Privileged Identity Management (PIM)**: Just-in-time-åtkomst och godkännandeflöden för administrativa funktioner
   - **Identity Protection**: Riskbaserad villkorlig åtkomst och automatiserad hotrespons

## 12. **Kontinuerlig säkerhetsutveckling**

**Håll dig uppdaterad:**
   - **Övervakning av specifikationen**: Granska regelbundet uppdateringar av MCP-specifikationen och ändringar i säkerhetsvägledningen
   - **Hotunderrättelser**: Integrering av AI-specifika hotflöden och komprometteringsindikatorer
   - **Engagemang i säkerhetsgemenskapen**: Aktivt deltagande i MCP:s säkerhetsgemenskap och program för sårbarhetsrapportering

**Adaptiv säkerhet:**
   - **Maskininlärningssäkerhet**: Använd maskininlärningsbaserad avvikelsedetektering för att identifiera nya attackmönster
   - **Prediktiv säkerhetsanalys**: Implementera prediktiva modeller för proaktiv hotidentifiering
   - **Säkerhetsautomatisering**: Automatiserade uppdateringar av säkerhetsprinciper baserade på hotunderrättelser och ändringar i specifikationen

---

## **Kritiska säkerhetsresurser**

### **Officiell MCP-dokumentation**
- [MCP-specifikation (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Bästa praxis för MCP-säkerhet](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP-auktoriseringsspecifikation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP-resurser för MCP-säkerhet**
- [OWASP-guide för MCP-säkerhet i Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Omfattande OWASP MCP Top 10 med Azure-implementering
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Officiella OWASP-risker för MCP-säkerhet
- [Workshop för MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktisk säkerhetsutbildning för MCP på Azure

### **Microsofts säkerhetslösningar**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Säkerhet för Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Säkerhetsstandarder**
- [Bästa praxis för OAuth 2.0-säkerhet (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 för stora språkmodeller](https://genai.owasp.org/)
- [NIST:s ramverk för AI-riskhantering](https://www.nist.gov/itl/ai-risk-management-framework)

### **Implementeringsguider**
- [Azure API Management-gateway för MCP-autentisering](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID med MCP-servrar](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Säkerhetsmeddelande:** MCP-säkerhetspraxis utvecklas snabbt. Kontrollera alltid
> mot den aktuella [MCP-specifikationen](https://modelcontextprotocol.io/specification/2026-07-28/)
> och [officiell säkerhetsdokumentation](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> före implementering.

## Viktig slutsats

Tokenvalidering, åtkomstbeslut, kontroller av tillståndsägarskap och granskning av innehåll
skyddar olika gränser. Ingen av dessa kontroller ersätter de andra.

## Nästa steg

- Föregående: [Snabbreferens för säkerhet](./mcp-best-practices.md)
- Valfritt nästa steg: [MCP-säkerhetskontroller](./mcp-security-controls.md)
- Tillbaka till: [Översikt över säkerhetsmodulen](./README.md)
- Fortsätt den grundläggande genomgången: [Enkel autentisering](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->