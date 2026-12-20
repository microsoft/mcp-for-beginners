# Snabbreferens för MCP-säkerhet

Den här lektionen utgår från [MCP-specifikationen 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivå:** Referens för medelnivå. **Beräknad tid:** 30 minuter, exklusive
konfiguration.

**Förkunskaper:** Slutför [säkerhetslektionen](./README.md) först. En
målgrupp för en token **anger vilken tjänst den är avsedd för; dess** omfattning **anger en tillåten åtgärd. Se**
avancerade termer [för OAuth- och begärandeterminologi.](./README.md#terms-for-the-advanced-references)
för OAuth- och begärandeterminologi.

## Lärandemål

När du har läst den här referensen kan du:

- Identifiera kontroller för autentisering, auktorisering och indatahantering för ett verktyg.
- Förklara varför en tillståndshandtagare eller ett innehållsfilter inte ger behörighet.

## Så här använder du referensen

Vid en första granskning bör du fokusera på obligatoriska kontroller, indatavalidering,
autentisering och applikationstillstånd. De återstående avsnitten innehåller valfria
idéer för mer komplexa driftsättningar, inte en lista över produkter du måste installera.
Om ett verktyg till exempel läser en fil ska du kontrollera att anroparen får läsa filen
och att den upplösta sökvägen ligger kvar i den tillåtna katalogen.

**Kontrollera:** Räcker en oförutsägbar filhanterare för att auktorisera läsningen?
Nej. Verifiera anroparen och dennes åtkomst till den specifika filen vid varje begäran.
Använd [referensen för kontroller](./mcp-security-controls.md) för en grundligare granskning.

Den här omfattande vägledningen beskriver viktiga säkerhetsrutiner för
implementering av Model Context Protocol (MCP) system baserade på
**MCP-specifikationen 2026-07-28** och aktuella branschstandarder. Dessa
rutiner hanterar både traditionella säkerhetsfrågor och AI-specifika hot
som är unika för MCP-driftsättningar.

Använd [MCP- `2026-07-28` specifikationen](https://modelcontextprotocol.io/specification/2026-07-28/),
[auktoriseringskraven](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
och [den officiella säkerhetsvägledningen](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
som källa för protokollkrav.

## Aktuell begärandemodell

Skicka den reserverade protokollversionen, klientidentiteten och funktionerna
`_meta` vid varje begäran. HTTP kräver också `MCP-Protocol-Version`,
`Mcp-Method`, och `Mcp-Name` för namngivna åtgärder. Använd `server/discover`;
det finns ingen handskakning eller protokollsession. Validera Host och Origin innan
vidarebefordran. Använd `resultType` och privata cacheanvisningar för data som beror på anroparen.

Använd MRTR för ytterligare indata, auktorisera varje nytt försök och bind skyddade
`requestState` till dess huvudman, åtgärd och giltighetstid. Behandla verktygsutdata och
resurstext som opålitliga data. Använd explicita argument och huvudmannabundna
handtag, inte en anslutning, för applikationstillstånd. Se
[den fullständiga checklistan för begärandemodellen](./README.md#secure-the-current-request-model)
och [auktoriseringsexemplet](./samples/cimd-dcr-auth/README.md).

## Kritiska säkerhetskrav

### Obligatoriska säkerhetskontroller (MUST-krav)

1. **Tokenvalidering**: MCP-servrar **FÅR INTE** acceptera token som inte uttryckligen har utfärdats för själva MCP-servern
2. **Auktoriseringsverifiering**: MCP-servrar som implementerar auktorisering **MÅSTE** verifiera ALLA inkommande begäranden
3. **Användarsamtycke**: MCP-proxyservrar som använder statiska klient-ID:n från tredje part **MÅSTE** inhämta uttryckligt samtycke för varje MCP-klient innan ett auktoriseringsflöde vidarebefordras
4. **Säkerhet för tillståndshandtag**: MCP-servrar **FÅR INTE** betrakta innehav av ett
	applikationstillståndshandtag som autentisering och **MÅSTE** auktorisera varje
	begäran som använder ett sådant

## Grundläggande säkerhetsrutiner

### 1. Indatavalidering och sanering
- **Indatavalidering**: Validera verktygsargument mot scheman och affärsregler. Behandla hämtat innehåll som opålitligt; enbart validering kan inte förhindra alla promptinjektioner.
- **Tillämpning av parameterscheman**: Implementera strikt JSON-schemavalidering för alla verktygsparametrar och API-indata
- **Innehållsfiltrering**: Använd vid behov identifieringsverktyg som Microsoft Prompt Shields och Azure Content Safety; ett godkänt resultat garanterar inte att innehållet är säkert
- **Sanering av utdata**: Validera och sanera alla modellutdata innan de visas för användare eller nedströmsystem

### 2. Utmärkt autentisering och auktorisering  
- **Externa identitetsleverantörer**: Delegera autentisering till etablerade identitetsleverantörer (Microsoft Entra ID, OAuth 2.1-leverantörer) i stället för att implementera egen autentisering
- **Klientregistrering**: Föredra Client ID Metadata Documents eller förhandsregistrering; använd det föråldrade Dynamic Client Registration endast för kompatibilitet
- **OAuth-identifiering**: Publicera resursmetadata enligt RFC 9728 och en
  `resource_metadata` utmaning. Inkludera RFC 8707 `resource` i både
  auktoriserings- och tokenbegäranden
- **PKCE och validering av svar**: Använd S256. Validera en eventuell RFC 9207 `iss`
  genom exakt jämförelse före tokenutbyte, även utan annonsering;
  avvisa ett saknat `iss` när stöd har annonserats
- **Utfärdarbaserade autentiseringsuppgifter**: Bind registreringar och token till utfärdaren;
  registrera på nytt vid byte av auktoriseringsserver
- **Hämtning av metadata**: Tillämpa CIMD-identitets/omdirigeringsvalidering och SSRF-
  kontroller för upplösta adresser, omdirigeringar, DNS-ändringar, storlekar och tidsgränser
- **Finkorniga behörigheter**: Implementera detaljerade, verktygsspecifika behörigheter enligt principen om minsta privilegium
- **Hantering av tokenlivscykeln**: Använd kortlivade åtkomsttoken med säker rotation och korrekt målgruppsvalidering
- **Flerfaktorsautentisering**: Kräv MFA för mänsklig administrativ åtkomst; använd lämpliga icke-interaktiva autentiseringsuppgifter för tjänstearbetslaster

### 3. Säkra kommunikationsprotokoll
- **Transport Layer Security**: Använd HTTPS med korrekt certifikatvalidering
	för fjärrkommunikation med HTTP och MCP; använd processisolering och miljö
	autentiseringsuppgifter för lokala stdio-servrar
- **Kryptering från ände till ände**: Implementera ytterligare krypteringslager för särskilt känsliga data under överföring och i vila
- **Certifikathantering**: Säkerställ korrekt hantering av certifikatens livscykel med automatiserade förnyelseprocesser
- **Tillämpning av protokollversion**: Använd MCP `2026-07-28`, inkludera obligatoriska
	versionsmetadata i varje begäran och avvisa versioner som inte stöds

### 4. Avancerad hastighetsbegränsning och resursskydd
- **Hastighetsbegränsning i flera lager**: Tillämpa hastighetsbegränsning per användare, autentiseringsuppgift,
  åtgärd, verktyg och resurs för att förhindra missbruk
- **Adaptiv hastighetsbegränsning**: Använd maskininlärningsbaserad hastighetsbegränsning som anpassas efter användningsmönster och hotindikatorer
- **Hantering av resurskvoter**: Ange lämpliga gränser för beräkningsresurser, minnesanvändning och körtid
- **DDoS-skydd**: Driftsätt heltäckande DDoS-skydd och system för trafikanalys

### 5. Omfattande loggning och övervakning
- **Strukturerad granskningsloggning**: Implementera detaljerade, sökbara loggar för alla MCP-åtgärder, verktygskörningar och säkerhetshändelser
- **Säkerhetsövervakning i realtid**: Driftsätt SIEM-system med AI-baserad avvikelsedetektering för MCP-arbetslaster
- **Integritetsanpassad loggning**: Logga säkerhetshändelser samtidigt som dataskyddskrav och bestämmelser följs
- **Integrering av incidenthantering**: Anslut loggningssystem till automatiserade arbetsflöden för incidenthantering

### 6. Förbättrade rutiner för säker lagring
- **Hårdvarusäkerhetsmoduler**: Använd nyckellagring som stöds av HSM (Azure Key Vault, AWS CloudHSM) för kritiska kryptografiska åtgärder
- **Hantering av krypteringsnycklar**: Implementera korrekt nyckelrotation, åtskillnad och åtkomstkontroller för krypteringsnycklar
- **Hantering av hemligheter**: Lagra alla API-nycklar, token och autentiseringsuppgifter i särskilda system för hantering av hemligheter
- **Dataklassificering**: Klassificera data efter känslighetsnivå och tillämpa lämpliga skyddsåtgärder

### 7. Avancerad tokenhantering
- **Förhindrande av vidarebefordran av token**: Förbjud uttryckligen mönster för vidarebefordran av token som kringgår säkerhetskontroller
- **Målgruppsvalidering**: Verifiera alltid att tokenens målgruppsanspråk matchar den avsedda MCP-serverns identitet
- **Anspråksbaserad auktorisering**: Implementera finkornig auktorisering baserad på tokenanspråk och användarattribut
- **Tokenbindning**: Validera att token är avsedda för den avsedda MCP-resursen och
	bind applikationstillståndshandtag på serversidan till den autentiserade huvudmannen

### 8. Säkert applikationstillstånd

- **Kryptografiska tillståndshandtag**: Generera ogenomskinliga, icke-deterministiska handtag
	för tillstånd som sträcker sig över flera begäranden
- **Användarspecifik bindning**: Bind varje handtag på serversidan till den autentiserade
	huvudmannen; lita inte på ett användar-ID som klienten skickar
- **Livscykelkontroller**: Låt handtag upphöra och återkalla dem, och definiera hur anropare
	återhämtar sig från inaktuellt tillstånd
- **Auktorisering vid varje begäran**: Kontrollera auktoriseringen på nytt varje gång ett handtag
	skickas; ett handtag är ett namn, inte en autentiseringsuppgift

### 9. AI-specifika säkerhetskontroller
- **Försvar mot promptinjektion**: Driftsätt Microsoft Prompt Shields med tekniker för spotlighting, avgränsare och datamärkning
- **Förhindrande av verktygsförgiftning**: Validera verktygsmetadata, övervaka dynamiska ändringar och verifiera verktygens integritet
- **Validering av modellutdata**: Skanna modellutdata efter potentiellt dataläckage, skadligt innehåll eller överträdelser av säkerhetsprinciper
- **Skydd av kontextfönster**: Implementera kontroller för att förhindra förgiftnings- och manipulationsattacker mot kontextfönster

### 10. Säker körning av verktyg
- **Körningssandboxning**: Kör verktyg i containerbaserade, isolerade miljöer med resursbegränsningar
- **Filsystemsisolering**: Kanonisera sökvägar och lös upp symboliska länkar innan du tillämpar
  den tillåtna katalogen; en sökvägsparameter eller resurs-URI är inte en auktorisering
- **Behörighetsåtskillnad**: Kör verktyg med minsta nödvändiga behörighet och separata tjänstekonton
- **Nätverksisolering**: Implementera nätverkssegmentering för miljöer där verktyg körs
- **Körningsövervakning**: Övervaka verktygskörningar efter avvikande beteende, resursanvändning och säkerhetsöverträdelser

### 11. Kontinuerlig säkerhetsvalidering
- **Automatiserad säkerhetstestning**: Integrera säkerhetstestning i CI/CD-pipelines med verktyg som GitHub Advanced Security
- **Hantering av sårbarheter**: Skanna regelbundet alla beroenden, inklusive AI-modeller och externa tjänster
- **Penetrationstestning**: Genomför regelbundna säkerhetsbedömningar som särskilt riktar sig mot MCP-implementeringar
- **Säkerhetsgranskningar av kod**: Inför obligatoriska säkerhetsgranskningar av alla kodändringar som rör MCP

### 12. Säkerhet i AI:s leveranskedja
- **Komponentverifiering**: Verifiera proveniens, integritet och säkerhet för alla AI-komponenter (modeller, inbäddningar, API:er)
- **Beroendehantering**: Håll aktuella inventeringar av alla programvaru- och AI-beroenden med sårbarhetsspårning
- **Betrodda lagringsplatser**: Använd verifierade, betrodda källor för alla AI-modeller, bibliotek och verktyg
- **Övervakning av leveranskedjan**: Övervaka kontinuerligt efter komprometteringar hos AI-tjänsteleverantörer och i modellarkiv

## Avancerade säkerhetsmönster

### Äldre anteckningar

[Roots, Sampling, Logging och DCR är föråldrade, inte borttagna](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Föredra explicita argument, direkta API:er från LLM-leverantörer, stderr/OpenTelemetry,
och CIMD eller förhandsregistrering. Kvarvarande protokolloggning använder per begäran
`_meta["io.modelcontextprotocol/logLevel"]`, inte `logging/setLevel`.

### Nolltillitsarkitektur för MCP
- **Lita aldrig på någon, verifiera alltid**: Implementera kontinuerlig verifiering för alla MCP-deltagare
- **Mikrosegmentering**: Isolera MCP-komponenter med detaljerade nätverks- och identitetskontroller
- **Villkorad åtkomst**: Implementera riskbaserade åtkomstkontroller som anpassas efter sammanhang och beteende
- **Kontinuerlig riskbedömning**: Utvärdera säkerhetsläget dynamiskt utifrån aktuella hotindikatorer

### Integritetsskyddande AI-implementering
- **Dataminimering**: Exponera endast de minsta nödvändiga datamängderna för varje MCP-åtgärd
- **Differentiell integritet**: Implementera integritetsskyddande tekniker för behandling av känsliga data
- **Homomorf kryptering**: Använd avancerade krypteringstekniker för säker beräkning på krypterade data
- **Federerad inlärning**: Implementera distribuerade inlärningsmetoder som bevarar dataens lokala placering och integritet

### Incidenthantering för AI-system
- **AI-specifika incidentrutiner**: Utveckla incidenthanteringsrutiner anpassade till AI- och MCP-specifika hot
- **Automatiserad respons**: Implementera automatiserad begränsning och åtgärd för vanliga AI-säkerhetsincidenter  
- **Forensisk beredskap**: Upprätthåll forensisk beredskap inför komprometteringar av AI-system och dataintrång
- **Återställningsrutiner**: Fastställ rutiner för återställning efter modellförgiftning, promptinjektionsattacker och kompromettering av tjänster

## Implementeringsresurser och standarder

### 🏔️ Praktisk säkerhetsutbildning
- **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** – Omfattande praktisk workshop om hur MCP-servrar säkras i Azure
- **[OWASP:s MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** – Referensarkitektur och implementeringsvägledning för OWASP MCP Top 10

### Officiell MCP-dokumentation
- [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) – Aktuell specifikation för MCP-protokollet
- [Bästa praxis för MCP-säkerhet](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) – Officiell säkerhetsvägledning
- [MCP-auktoriseringsspecifikationen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) – Mönster för HTTP-auktorisering
- [MCP-transporter](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) – Transportkrav

### Microsofts säkerhetslösningar
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) – Avancerat skydd mot promptinjektion
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) – Omfattande AI-innehållsfiltrering
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) – Identitets- och åtkomsthantering för företag
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) – Säker hantering av hemligheter och autentiseringsuppgifter
- [GitHub Advanced Security](https://github.com/security/advanced-security) – Skanning av leveranskedja och kodsäkerhet

### Säkerhetsstandarder och ramverk
- [Bästa praxis för OAuth 2.1-säkerhet](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) – Aktuell vägledning för OAuth-säkerhet
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) – Säkerhetsrisker i webbapplikationer
- [OWASP Top 10 for LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) – AI-specifika säkerhetsrisker
- [NIST:s ramverk för AI-riskhantering](https://www.nist.gov/itl/ai-risk-management-framework) - Omfattande hantering av AI-risker
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Ledningssystem för informationssäkerhet

### Implementeringsguider och handledningar
- [Azure API Management som MCP-autentiseringsgateway](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Mönster för autentisering i företag
- [Microsoft Entra ID med MCP-servrar](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Integration av identitetsleverantörer
- [Implementering av säker tokenlagring](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Bästa praxis för tokenhantering
- [Konfidentiell AI](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Skydda data och modeller under användning med konfidentiell databehandling

### Avancerade säkerhetsresurser
- [Microsofts livscykel för säker programvaruutveckling](https://www.microsoft.com/sdl) - Säker utvecklingspraxis
- [Vägledning för AI-red teaming](https://learn.microsoft.com/security/ai-red-team/) - Säkerhetstestning specifikt för AI
- [Hotmodellering för AI-system](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Metodik för hotmodellering av AI
- [Integritetsteknik för AI](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Tekniker för AI som bevarar integriteten

### Efterlevnad och styrning
- [GDPR-efterlevnad för AI](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Integritetsefterlevnad i AI-system
- [Ramverk för AI-styrning](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Ansvarsfull implementering av AI
- [SOC 2 för AI-tjänster](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Säkerhetskontroller för AI-tjänsteleverantörer
- [HIPAA-efterlevnad för AI](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Krav på efterlevnad för AI inom hälso- och sjukvård

### DevSecOps och automatisering
- [DevSecOps-pipeline för AI](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Säkra utvecklingspipelines för AI
- [Automatiserad säkerhetstestning](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Kontinuerlig säkerhetsvalidering
- [Säkerhet för infrastruktur som kod](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Säker driftsättning av infrastruktur
- [Containersäkerhet för AI](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Säkerhet för containerisering av AI-arbetsbelastningar

### Övervakning och incidenthantering  
- [Azure Monitor för AI-arbetsbelastningar](https://learn.microsoft.com/azure/azure-monitor/overview) - Omfattande övervakningslösningar
- [Hantering av AI-säkerhetsincidenter](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Incidentrutiner specifika för AI
- [SIEM för AI-system](https://learn.microsoft.com/azure/sentinel/overview) - Säkerhetsinformation och händelsehantering
- [Microsoft Sentinel-hotinformation](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Integrera hotinformationsflöden i säkerhetsövervakningen

## 🔄 Kontinuerlig förbättring

### Håll dig uppdaterad om standarder i utveckling
- **Uppdateringar av MCP-specifikationen**: Följ officiella ändringar av MCP-specifikationen och säkerhetsmeddelanden
- **Hotinformation**: Prenumerera på hotflöden om AI-säkerhet och sårbarhetsdatabaser  
- **Engagemang i gemenskapen**: Delta i diskussioner och arbetsgrupper om MCP-säkerhet
- **Regelbunden bedömning**: Genomför kvartalsvisa bedömningar av säkerhetsläget och uppdatera rutinerna därefter

### Bidra till MCP-säkerhet
- **Säkerhetsforskning**: Bidra till MCP-säkerhetsforskning och program för rapportering av sårbarheter
- **Delning av bästa praxis**: Dela säkerhetslösningar och lärdomar med gemenskapen
- **Standardutveckling**: Delta i utvecklingen av MCP-specifikationen och skapandet av säkerhetsstandarder
- **Verktygsutveckling**: Utveckla och dela säkerhetsverktyg och bibliotek för MCP-ekosystemet

---

*Det här dokumentet beskriver bästa praxis för MCP-säkerhet den 9 september 2026,
baserat på MCP-specifikationen `2026-07-28`. Säkerhetsrutiner bör regelbundet
ses över i takt med att protokollet och hotbilden utvecklas.*

## Sammanfattning

Auktorisera varje åtgärd oberoende, behandla externt innehåll som obetrott
och skydda tillstånd utan att förlita dig på att någon har en identifierare.

## Vad händer härnäst

- Föregående: [Säkerhetslektion](./README.md)
- Valfritt nästa steg: [Bästa praxis för MCP-säkerhet](./mcp-security-best-practices.md)
- Tillbaka till: [Översikt över säkerhetsmodulen](./README.md)
- Fortsätt den grundläggande genomgången: [Enkel autentisering](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->