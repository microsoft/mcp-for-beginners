# Hurtig reference til MCP-sikkerhed

Denne lektion er målrettet [MCP-specifikationen 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Niveau:** Referencemateriale på mellemniveau. **Anslået tid:** 30 minutter, eksklusive
opsætning.

**Forudsætninger:** Gennemfør [sikkerhedslektionen](./README.md) først. Et
tokens **målgruppe** angiver den tjeneste, tokenet er beregnet til; dets **omfang**
angiver en tilladt handling. Se [avancerede begreber](./README.md#terms-for-the-advanced-references)
for OAuth- og anmodningsterminologi.

## Læringsmål

Når du har læst denne reference, kan du:

- Identificere kontroller for godkendelse, autorisation og inputhåndtering af et værktøj.
- Forklare, hvorfor et tilstandshåndtag eller et indholdsfilter ikke giver tilladelse.

## Sådan bruger du denne reference

Ved en første gennemgang skal du fokusere på de obligatoriske kontroller, inputvalidering,
godkendelse og applikationstilstand. De resterende afsnit er valgfrie
idéer til mere komplekse implementeringer, ikke en liste over produkter, du skal installere.
Hvis et værktøj f.eks. læser en fil, skal du kontrollere, at den, der foretager kaldet, må læse filen,
og at den opløste sti forbliver inden for den tilladte mappe.

**Kontrollér:** Er et uforudsigeligt filhåndtag nok til at godkende læsningen?
Nej. Kontrollér den, der foretager kaldet, og vedkommendes adgang til den specifikke fil ved hver anmodning.
Brug [referencen til kontroller](./mcp-security-controls.md) til en grundigere gennemgang.

Denne omfattende vejledning beskriver vigtig bedste praksis for sikkerhed ved
implementering af Model Context Protocol (MCP) -systemer, baseret på
**MCP-specifikationen 2026-07-28** og gældende branchestandarder. Denne
praksis adresserer både traditionelle sikkerhedsproblemer og AI-specifikke trusler,
som er særlige for MCP-implementeringer.

Brug [MCP- `2026-07-28` specifikationen](https://modelcontextprotocol.io/specification/2026-07-28/),
[autorisationskravene](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
og [den officielle sikkerhedsvejledning](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
som kilde til protokolkrav.

## Aktuel anmodningsmodel

Medtag den reserverede protokolversion, klientidentiteten og funktionerne i
`_meta` ved hver anmodning. HTTP kræver også `MCP-Protocol-Version`,
`Mcp-Method`, og `Mcp-Name` for navngivne handlinger. Brug `server/discover`;
der er intet håndtryk eller nogen protokolsession. Validér Host og Origin før
afsendelse. Brug `resultType` og private cacheanvisninger til data, der afhænger af den, der foretager kaldet.

Brug MRTR til yderligere input, godkend hver gentagelse på ny, og knyt beskyttede
`requestState` til den pågældende principal, handling og udløbstid. Behandl værktøjsoutput og
ressourcetekst som ikke-betroede data. Brug eksplicitte argumenter og principalbundne
håndtag, ikke en forbindelse, til applikationstilstand. Se
[den komplette tjekliste for anmodningsmodellen](./README.md#secure-the-current-request-model)
og [eksemplet på autorisation](./samples/cimd-dcr-auth/README.md).

## Kritiske sikkerhedskrav

### Obligatoriske sikkerhedskontroller (MUST-krav)

1. **Tokenvalidering**: MCP-servere **MÅ IKKE** acceptere tokens, der ikke udtrykkeligt er udstedt til selve MCP-serveren
2. **Autorisationsverifikation**: MCP-servere, der implementerer autorisation, **SKAL** verificere ALLE indgående anmodninger
3. **Brugersamtykke**: MCP-proxyservere, der bruger statiske tredjeparts-klient-id'er, **SKAL** indhente udtrykkeligt samtykke for hver MCP-klient, før et autorisationsflow videresendes
4. **Sikkerhed for tilstandshåndtag**: MCP-servere **MÅ IKKE** behandle besiddelse af et
	håndtag til applikationstilstand som godkendelse og **SKAL** autorisere hver
	anmodning, der bruger et sådant håndtag

## Grundlæggende sikkerhedspraksis

### 1. Inputvalidering og -sanering
- **Inputvalidering**: Validér værktøjsargumenter i forhold til skemaer og forretningsregler. Behandl hentet indhold som ikke-betroet; validering alene kan ikke forhindre alle promptinjektionsangreb.
- **Håndhævelse af parameterskema**: Implementér streng JSON-skemavalidering for alle værktøjsparametre og API-input
- **Indholdsfiltrering**: Brug relevante detektionsværktøjer såsom Microsoft Prompt Shields og Azure Content Safety; et godkendt resultat garanterer ikke, at indholdet er sikkert
- **Outputsanering**: Validér og sanér alt modeloutput, før det vises til brugere eller nedstrømssystemer

### 2. Fremragende godkendelse og autorisation  
- **Eksterne identitetsudbydere**: Uddelegér godkendelse til etablerede identitetsudbydere (Microsoft Entra ID, OAuth 2.1-udbydere) i stedet for at implementere brugerdefineret godkendelse
- **Klientregistrering**: Foretræk Client ID Metadata Documents eller forhåndsregistrering; brug kun den forældede Dynamic Client Registration af hensyn til kompatibilitet
- **OAuth-registrering**: Offentliggør RFC 9728-ressourcemetadata og en
  `resource_metadata` udfordring. Medtag RFC 8707 `resource` i både
  autorisation og tokenanmodninger
- **PKCE og validering af svar**: Brug S256. Validér en tilstedeværende RFC 9207 `iss`
  ved eksakt sammenligning før tokenudveksling, også uden annoncering;
  afvis en manglende `iss` hvis understøttelse blev annonceret
- **Legitimationsoplysninger knyttet til udsteder**: Knyt registreringer og tokens til udstederen;
  registrér på ny ved skift af autorisationsserver
- **Hentning af metadata**: Anvend CIMD-identitets/omdirigeringsvalidering og SSRF
  kontroller for opløste adresser, omdirigeringer, DNS-ændringer, størrelser og timeout
- **Finkornede tilladelser**: Implementér detaljerede, værktøjsspecifikke tilladelser efter princippet om mindst mulige privilegier
- **Håndtering af tokenlivscyklus**: Brug kortlivede adgangstokens med sikker rotation og korrekt målgruppevalidering
- **Multifaktorgodkendelse**: Kræv MFA for menneskelig administrativ adgang; brug passende ikke-interaktive legitimationsoplysninger til servicebelastninger

### 3. Sikre kommunikationsprotokoller
- **Transport Layer Security**: Brug HTTPS med korrekt certifikatvalidering
	til fjernkommunikation med MCP over HTTP; brug procesisolering og miljø
	legitimationsoplysninger til lokale stdio-servere
- **End-to-end-kryptering**: Implementér yderligere krypteringslag for særligt følsomme data under overførsel og i hvile
- **Certifikathåndtering**: Sørg for korrekt håndtering af certifikaters livscyklus med automatiserede fornyelsesprocesser
- **Håndhævelse af protokolversion**: Brug MCP `2026-07-28`, medtag de påkrævede
	versionsmetadata i hver anmodning, og afvis versioner, der ikke understøttes

### 4. Avanceret hastighedsbegrænsning og ressourcebeskyttelse
- **Hastighedsbegrænsning i flere lag**: Implementér hastighedsbegrænsning efter bruger, legitimationsoplysning,
  handling, værktøj og ressource for at forhindre misbrug
- **Adaptiv hastighedsbegrænsning**: Brug maskinlæringsbaseret hastighedsbegrænsning, der tilpasser sig brugsmønstre og trusselsindikatorer
- **Styring af ressourcekvoter**: Angiv passende grænser for beregningsressourcer, hukommelsesforbrug og køretid
- **DDoS-beskyttelse**: Implementér omfattende DDoS-beskyttelse og systemer til trafikanalyse

### 5. Omfattende logning og overvågning
- **Struktureret revisionslogning**: Implementér detaljerede, søgbare logfiler for alle MCP-handlinger, værktøjskørsler og sikkerhedshændelser
- **Sikkerhedsovervågning i realtid**: Implementér SIEM-systemer med AI-drevet anomalieregistrering for MCP-arbejdsbelastninger
- **Logning, der overholder krav til beskyttelse af personoplysninger**: Log sikkerhedshændelser, samtidig med at krav og regler om databeskyttelse overholdes
- **Integration med hændelsesrespons**: Forbind logningssystemer med automatiserede arbejdsgange for hændelsesrespons

### 6. Forbedret sikker lagring
- **Hardware Security Modules**: Brug nøglelagring understøttet af HSM (Azure Key Vault, AWS CloudHSM) til kritiske kryptografiske handlinger
- **Håndtering af krypteringsnøgler**: Implementér korrekt nøglerotation, adskillelse og adgangskontrol for krypteringsnøgler
- **Håndtering af hemmeligheder**: Opbevar alle API-nøgler, tokens og legitimationsoplysninger i dedikerede systemer til håndtering af hemmeligheder
- **Dataklassificering**: Klassificér data efter følsomhedsniveau, og anvend passende beskyttelsesforanstaltninger

### 7. Avanceret tokenhåndtering
- **Forebyggelse af tokenvideregivelse**: Forbyd udtrykkeligt mønstre for tokenvideregivelse, der omgår sikkerhedskontroller
- **Målgruppevalidering**: Kontrollér altid, at tokenets målgruppekrav stemmer overens med den tilsigtede MCP-serveridentitet
- **Kravbaseret autorisation**: Implementér finkornet autorisation baseret på tokenkrav og brugerattributter
- **Tokenbinding**: Validér, at tokens er rettet mod den tilsigtede MCP-ressource, og
	knyt håndtag til applikationstilstand på serversiden til den godkendte principal

### 8. Sikker applikationstilstand

- **Kryptografiske tilstandshåndtag**: Generér uigennemsigtige, ikke-deterministiske håndtag
	til tilstand, der strækker sig over flere anmodninger
- **Brugerbestemt binding**: Knyt hvert håndtag på serversiden til den godkendte
	principal; stol ikke på et bruger-id, som klienten angiver
- **Livscykluskontroller**: Udløb og tilbagekald håndtag, og fastlæg, hvordan brugere
	genopretter fra forældet tilstand
- **Autorisation ved hver anmodning**: Kontrollér autorisationen igen, hver gang et håndtag
	fremlægges; et håndtag er et navn, ikke en legitimationsoplysning

### 9. AI-specifikke sikkerhedskontroller
- **Forsvar mod promptinjektion**: Implementér Microsoft Prompt Shields med spotlighting, afgrænsere og datamærkningsteknikker
- **Forebyggelse af værktøjsforgiftning**: Validér værktøjsmetadata, overvåg dynamiske ændringer, og verificér værktøjets integritet
- **Validering af modeloutput**: Undersøg modeloutput for potentiel datalækage, skadeligt indhold eller brud på sikkerhedspolitikker
- **Beskyttelse af kontekstvinduet**: Implementér kontroller, der forhindrer forgiftning og manipulation af kontekstvinduet

### 10. Sikkerhed ved værktøjskørsel
- **Isolering af kørsler**: Kør værktøjer i containerbaserede, isolerede miljøer med ressourcebegrænsninger
- **Filsystemjail**: Kanonisér stier, og løs symbolske links, før du håndhæver
  den tilladte mappe; en stiparameter eller ressource-URI er ikke autorisation
- **Adskillelse af privilegier**: Kør værktøjer med de mindst mulige påkrævede privilegier, og brug separate tjenestekonti
- **Netværksisolering**: Implementér netværkssegmentering for miljøer til værktøjskørsel
- **Overvågning af kørsler**: Overvåg værktøjskørsler for unormal adfærd, ressourceforbrug og sikkerhedsbrud

### 11. Kontinuerlig sikkerhedsvalidering
- **Automatiseret sikkerhedstest**: Integrér sikkerhedstest i CI/CD-pipelines med værktøjer som GitHub Advanced Security
- **Håndtering af sårbarheder**: Scan regelmæssigt alle afhængigheder, herunder AI-modeller og eksterne tjenester
- **Penetrationstest**: Gennemfør regelmæssige sikkerhedsvurderinger, der specifikt retter sig mod MCP-implementeringer
- **Sikkerhedsgennemgang af kode**: Gør sikkerhedsgennemgange obligatoriske for alle kodeændringer relateret til MCP

### 12. Forsyningskædesikkerhed for AI
- **Verifikation af komponenter**: Verificér proveniens, integritet og sikkerhed for alle AI-komponenter (modeller, embeddings, API'er)
- **Håndtering af afhængigheder**: Vedligehold opdaterede fortegnelser over alle software- og AI-afhængigheder med sporing af sårbarheder
- **Betroede lagre**: Brug verificerede, betroede kilder til alle AI-modeller, biblioteker og værktøjer
- **Overvågning af forsyningskæden**: Overvåg løbende AI-tjenesteudbydere og modellagre for kompromitteringer

## Avancerede sikkerhedsmønstre

### Ældre noter

[Roots, Sampling, Logging og DCR er forældede, ikke fjernet](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Foretræk eksplicitte argumenter, direkte LLM-udbyder-API'er, stderr/OpenTelemetry,
og CIMD eller forhåndsregistrering. Bevaret protokollogning bruger pr. anmodning
`_meta["io.modelcontextprotocol/logLevel"]`, ikke `logging/setLevel`.

### Zero Trust-arkitektur til MCP
- **Stol aldrig på noget, verificér altid**: Implementér løbende verifikation for alle MCP-deltagere
- **Mikrosegmentering**: Isolér MCP-komponenter med detaljerede netværks- og identitetskontroller
- **Betinget adgang**: Implementér risikobaserede adgangskontroller, der tilpasses kontekst og adfærd
- **Løbende risikovurdering**: Evaluér dynamisk sikkerhedstilstanden på grundlag af aktuelle trusselsindikatorer

### Implementering af AI, der beskytter personoplysninger
- **Dataminimering**: Eksponér kun de mindst nødvendige data for hver MCP-handling
- **Differential privacy**: Implementér teknikker til beskyttelse af personoplysninger ved behandling af følsomme data
- **Homomorf kryptering**: Brug avancerede krypteringsteknikker til sikker beregning på krypterede data
- **Fødereret læring**: Implementér distribuerede læringstilgange, der bevarer dataenes placering og beskytter personoplysninger

### Hændelsesrespons for AI-systemer
- **Hændelsesprocedurer specifikke for AI**: Udarbejd hændelsesresponsprocedurer, der er skræddersyet til trusler specifikke for AI og MCP
- **Automatiseret respons**: Implementér automatiseret inddæmning og afhjælpning af almindelige AI-sikkerhedshændelser  
- **Forensiske muligheder**: Sørg for at være forberedt på forensisk undersøgelse af kompromittering af AI-systemer og databrud
- **Procedurer for genopretning**: Fastlæg procedurer for genopretning efter forgiftning af AI-modeller, promptinjektionsangreb og kompromittering af tjenester

## Implementeringsressourcer og standarder

### 🏔️ Praktisk sikkerhedstræning
- **[MCP Security Summit-workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** - Omfattende praktisk workshop om sikring af MCP-servere i Azure
- **[OWASP MCP Azure-sikkerhedsvejledning](https://microsoft.github.io/mcp-azure-security-guide/)** - Referencearkitektur og implementeringsvejledning til OWASP MCP Top 10

### Officiel MCP-dokumentation
- [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Aktuel MCP-protokolspecifikation
- [Bedste praksis for MCP-sikkerhed](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Officiel sikkerhedsvejledning
- [MCP-autorisationenspecifikation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - Autorisationsmønstre for HTTP
- [MCP-transporter](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Transportkrav

### Microsofts sikkerhedsløsninger
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Avanceret beskyttelse mod promptinjektion
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Omfattende filtrering af AI-indhold
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Identitets- og adgangsstyring til virksomheder
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Sikker håndtering af hemmeligheder og legitimationsoplysninger
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Scanning af forsyningskæde og kodesikkerhed

### Sikkerhedsstandarder og -rammer
- [Bedste praksis for OAuth 2.1-sikkerhed](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Aktuel vejledning om OAuth-sikkerhed
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Sikkerhedsrisici for webapplikationer
- [OWASP Top 10 for LLM'er](https://genai.owasp.org/download/43299/?tmstv=1731900559) - AI-specifikke sikkerhedsrisici
- [NIST-rammeværk for risikostyring af AI](https://www.nist.gov/itl/ai-risk-management-framework) - Omfattende risikostyring af AI
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Ledelsessystemer for informationssikkerhed

### Implementeringsvejledninger og -vejledninger
- [Azure API Management som MCP-gateway til godkendelse](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Mønstre for godkendelse i virksomheder
- [Microsoft Entra ID med MCP-servere](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Integration af identitetsudbydere
- [Implementering af sikker lagring af tokens](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Bedste praksis for tokenhåndtering
- [Fortrolig AI](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Beskyt data og modeller under brug med fortrolig databehandling

### Avancerede sikkerhedsressourcer
- [Microsofts livscyklus for sikkerhedsudvikling](https://www.microsoft.com/sdl) - Sikker udviklingspraksis
- [Vejledning til red teaming af AI](https://learn.microsoft.com/security/ai-red-team/) - Sikkerhedstest specifikt for AI
- [Trusselsmodellering for AI-systemer](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Metode til trusselsmodellering af AI
- [Privatlivsteknik til AI](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Teknikker til AI, der beskytter privatlivet

### Overholdelse af regler og styring
- [Overholdelse af GDPR for AI](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Overholdelse af regler om privatliv i AI-systemer
- [Rammeværk for AI-styring](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Implementering af ansvarlig AI
- [SOC 2 for AI-tjenester](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Sikkerhedskontroller for AI-tjenesteudbydere
- [HIPAA-overholdelse for AI](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Krav til overholdelse af regler for AI i sundhedssektoren

### DevSecOps og automatisering
- [DevSecOps-pipeline til AI](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Sikre pipelines til AI-udvikling
- [Automatiseret sikkerhedstest](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Kontinuerlig sikkerhedsvalidering
- [Sikkerhed for infrastruktur som kode](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Sikker udrulning af infrastruktur
- [Containersikkerhed til AI](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Containersikkerhed for AI-arbejdsbelastninger

### Overvågning og håndtering af hændelser  
- [Azure Monitor til AI-arbejdsbelastninger](https://learn.microsoft.com/azure/azure-monitor/overview) - Omfattende overvågningsløsninger
- [Håndtering af AI-sikkerhedshændelser](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Hændelsesprocedurer specifikt for AI
- [SIEM til AI-systemer](https://learn.microsoft.com/azure/sentinel/overview) - Sikkerhedsinformation og hændelseshåndtering
- [Microsoft Sentinel-trusselsefterretninger](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Integrer trusselsefterretningsfeeds i sikkerhedsovervågningen

## 🔄 Kontinuerlig forbedring

### Hold dig ajour med standarder i udvikling
- **Opdateringer af MCP-specifikationen**: Følg ændringer i den officielle MCP-specifikation og sikkerhedsadvarsler
- **Trusselsefterretninger**: Abonnér på feeds om AI-sikkerhedstrusler og sårbarhedsdatabaser  
- **Deltagelse i fællesskabet**: Deltag i diskussioner og arbejdsgrupper om MCP-sikkerhed i fællesskabet
- **Regelmæssig vurdering**: Foretag kvartalsvise vurderinger af sikkerhedstilstanden, og opdatér praksis i overensstemmelse hermed

### Bidrag til MCP-sikkerhed
- **Sikkerhedsforskning**: Bidrag til forskning i MCP-sikkerhed og programmer for ansvarlig videregivelse af sårbarheder
- **Deling af bedste praksis**: Del sikkerhedsimplementeringer og erfaringer med fællesskabet
- **Udvikling af standarder**: Deltag i udviklingen af MCP-specifikationen og udarbejdelsen af sikkerhedsstandarder
- **Udvikling af værktøjer**: Udvikl og del sikkerhedsværktøjer og biblioteker til MCP-økosystemet

---

*Dette dokument afspejler bedste praksis for MCP-sikkerhed pr. 9. september 2026,
baseret på MCP-specifikationen `2026-07-28`. Sikkerhedspraksis bør regelmæssigt
gennemgås, efterhånden som protokollen og trusselsbilledet udvikler sig.*

## Hovedpointe

Godkend hver handling uafhængigt, behandl eksternt indhold som ikke-betroet,
og beskyt tilstanden uden at være afhængig af at have et håndtag.

## Hvad nu?

- Forrige: [Sikkerhedslektion](./README.md)
- Valgfrit næste trin: [Bedste praksis for MCP-sikkerhed](./mcp-security-best-practices.md)
- Tilbage til: [Oversigt over sikkerhedsmodulet](./README.md)
- Fortsæt den grundlæggende gennemgang: [Enkel godkendelse](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->