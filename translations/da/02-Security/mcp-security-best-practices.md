# Bedste praksis for MCP-sikkerhed

Denne lektion er målrettet [MCP-specifikationen 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Niveau:** Reference for øvede til avancerede. **Anslået tid:** 30 minutter,
eksklusive opsætning.

**Forudsætninger:** Gennemfør [sikkerhedslektionen](./README.md) først. En
**JWT** er et tokenformat, der indeholder claims; dets audience angiver den tilsigtede
tjeneste, og dets scope angiver tilladte handlinger. De
[avancerede begreber](./README.md#terms-for-the-advanced-references) forklarer MRTR,
PKCE og klientregistrering.

## Læringsmål

Når du har læst denne reference, kan du:

- Skelne mellem tokenvalidering, ejerskab af tilstand og kontrol af værktøjsindhold.
- Vælge, hvilke afsnit på sikkerhedstjeklisten der er relevante for en servergennemgang.

## Vælg en gennemgangsvej

Begynd med tokensikkerhed, tilstandshåndtag, AI-specifikke trusler og tilladelser
(afsnit 1–4). Afsnit 5–12 dækker valgfri driftsmæssig praksis og praksis for virksomheder
. For hver kontrol skal du identificere den komponent, der håndhæver den, og det
bevismateriale, du vil undersøge; en tjekliste sikrer ikke i sig selv en server.

**Kontrollér:** Hvis en klient fremlægger et gyldigt token til en anden server, skal
denne server så acceptere det? Nej. Et token skal være udstedt til denne server og opfylde dens
autoriseringskrav, herunder eventuelle påkrævede scopes.

> **Vigtigt:** Dette dokument afspejler
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> og de officielle
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Følg [autorisationsspecifikationen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
og [den aktuelle tjekliste for request-modellen](./README.md#secure-the-current-request-model).
Brug [det kørbare autorisationseksempel](./samples/cimd-dcr-auth/README.md) til at
øve JWT-validering for hver request og operationsspecifikke scopes.

## Aktuelle protokolgrænser

MCP `2026-07-28` er tilstandsløs: ingen `initialize`, protokol-sessionheaders eller
selvstændig GET-stream. Find capabilities med `server/discover` og send
de reserverede `_meta` felter med hver request. Ved HTTP skal version,
metode og navngiven operation afspejles i `MCP-Protocol-Version`, `Mcp-Method`, og
`Mcp-Name`. Validér `Host` og en eventuel `Origin`.

Resultater indeholder `resultType`; hold cachehint, der afhænger af klienten, privat, og
godkend cachelagrede læsninger igen. Yderligere input bruger MRTR, ikke uafhængige
serverinitierede requests. Bind integritetsbeskyttede `requestState` til
klienten, den oprindelige operation og udløbstidspunktet; godkend gentagne forsøg igen, og håndhæv
engangsbrug, når det er påkrævet.

## 🏔️ Praktisk sikkerhedstræning

Hvis du vil have praktisk erfaring med implementering, anbefaler vi **[workshoppen MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** - en omfattende, guidet ekspedition i sikring af MCP-servere i Azure. Workshoppen dækker alle risici i OWASP MCP Top 10 med en metode baseret på "sårbar → udnyt → ret → validér".

Alle praksisser i dette dokument er i overensstemmelse med **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** for implementeringsvejledning, der er specifik for Azure.

## Grundlæggende sikkerhedspraksis for MCP-implementeringer

Model Context Protocol introducerer unikke sikkerhedsudfordringer, der rækker
ud over traditionel softwaresikkerhed. Denne praksis dækker grundlæggende
krav og MCP-specifikke trusler, herunder prompt injection, værktøjs-
forgiftning, kapring af tilstandshåndtag, deputy-forvirring og sårbarheder ved
videregivelse af tokens.

### **OBLIGATORISKE sikkerhedskrav** 

**Kritiske krav i MCP-specifikationen:**

> **MÅ IKKE**: MCP-servere **MÅ IKKE** acceptere tokens, der ikke udtrykkeligt er udstedt til MCP-serveren
> 
> **SKAL**: MCP-servere, der implementerer autorisation, **SKAL** verificere ALLE indgående requests
>  
> **MÅ IKKE**: MCP-servere **MÅ IKKE** betragte besiddelse af et tilstandshåndtag som autentificering
>
> **SKAL**: MCP-proxyservere, der bruger et statisk tredjeparts-klient-id, **SKAL**
> indhente samtykke for hver MCP-klient, før de videresender autorisation

---

## 1. **Tokensikkerhed og autentificering**

**Kontroller af autentificering og autorisation:**
   - **Grundig gennemgang af autorisation**: Gennemfør omfattende revisioner af MCP-serverens autorisationslogik for at sikre, at kun tilsigtede brugere og klienter kan få adgang til ressourcer
   - **Integration med ekstern identitetsudbyder**: Brug etablerede identitetsudbydere som Microsoft Entra ID i stedet for at implementere brugerdefineret autentificering
   - **Validering af tokenaudience**: Validér altid, at tokens udtrykkeligt er udstedt til din MCP-server – accepter aldrig upstream-tokens
   - **Korrekt tokenlivscyklus**: Implementér sikker tokenrotation og udløbspolitikker, og forebyg token-replay-angreb
   - **Ressourceopdagelse**: Offentliggør RFC 9728-metadata og en `resource_metadata`
     challenge; medtag RFC 8707 `resource` i autorisations- og tokenrequests
   - **Binding til udsteder**: Gem registreringer og tokens med udsteder som nøgle, og
     registrér igen med en nyvalgt autorisationsserver

**Sikker lagring af tokens:**
   - Brug Azure Key Vault eller tilsvarende sikre legitimationslager til alle hemmeligheder
   - Implementér kryptering af tokens både i hvile og under overførsel
   - Rotér legitimationsoplysninger regelmæssigt, og overvåg for uautoriseret adgang

## 2. **Sikkerhed for tilstandshåndtag og transport**

**Sikker håndtering af programtilstand:**

- **Uigennemsigtige tilstandshåndtag**: Brug sikre, ikke-deterministiske håndtag til
   programtilstand, der strækker sig over flere requests
- **Brugerbestemt binding**: Bind håndtag på serversiden til den autentificerede
   principal, og afvis genbrug på tværs af brugere
- **Livscyklusstyring**: Lad håndtag udløbe, og tilbagekald dem for at begrænse sårbarheds-
   vinduer
- **Autorisation for hver request**: Betragt aldrig et tilstandshåndtag som autentificering;
   godkend hver request, der indeholder et sådant

**Sikkerhed på transportlaget:**

- Kræv HTTPS for eksterne HTTP-transporter i produktion
- Brug procesisolering og miljølegitimationsoplysninger til lokale stdio-servere
- Konfigurér moderne TLS med korrekt certifikatrotation og validering

## 3. **Beskyttelse mod AI-specifikke trusler** 🤖

**Beskyttelse mod prompt injection:**
   - **Microsoft Prompt Shields**: Implementér AI Prompt Shields for avanceret registrering og filtrering af ondsindede instruktioner
   - **Inputvalidering**: Validér argumenter, og håndhæv autorisation; inputvalidering alene forhindrer ikke alle prompt injection- eller deputy-forvirringsangreb
   - **Indholdsgrænser**: Betragt værktøjsoutput, ressourcetekst og metadata som
     ikke-betroede data. Afgrænsere og klassifikatorer er ikke autorisationskontroller

**Forebyggelse af værktøjsforgiftning:**
   - **Validering af værktøjsmetadata**: Implementér integritetskontroller for værktøjsdefinitioner, og overvåg for uventede ændringer
   - **Overvågning af dynamiske værktøjer**: Overvåg adfærd under kørsel, og konfigurér alarmer for uventede eksekveringsmønstre
   - **Godkendelsesworkflows**: Kræv udtrykkelig brugergodkendelse af ændringer i værktøjer og capabilities

## 4. **Adgangskontrol og tilladelser**

**Princippet om mindst mulige rettigheder:**
   - Giv kun MCP-servere de minimale tilladelser, der kræves for den tilsigtede funktionalitet
   - Implementér rollebaseret adgangskontrol (RBAC) med detaljerede tilladelser
   - Gennemgå tilladelser regelmæssigt, og overvåg løbende for eskalering af privilegier

**Kontroller af tilladelser under kørsel:**
   - Anvend ressourcegrænser for at forhindre angreb, der udtømmer ressourcer
   - Brug containerisolering til miljøer for værktøjseksekvering  
   - Begræns filsystemadgang efter kanonisering og opløsning af symbolske links;
     eksplicitte stiangivelser og ressource-URI'er giver ikke tilladelse
   - Implementér just-in-time-adgang til administrative funktioner

## 5. **Indholdssikkerhed og overvågning**

**Implementering af indholdssikkerhed:**
   - **Integration med Azure Content Safety**: Brug Azure Content Safety til at registrere skadeligt indhold, jailbreak-forsøg og overtrædelser af politikker
   - **Adfærdsanalyse**: Implementér adfærdsovervågning under kørsel for at registrere uregelmæssigheder i MCP-serverens og værktøjernes eksekvering
   - **Omfattende logføring**: Log alle autentificeringsforsøg, værktøjskald og sikkerhedshændelser i sikker, manipulationssikret lagring

**Løbende overvågning:**
   - Alarmer i realtid ved mistænkelige mønstre og forsøg på uautoriseret adgang  
   - Integration med SIEM-systemer til centraliseret håndtering af sikkerhedshændelser
   - Regelmæssige sikkerhedsrevisioner og penetrationstest af MCP-implementeringer

## 6. **Forsyningskædesikkerhed**

**Verificering af komponenter:**
   - **Scanning af afhængigheder**: Brug automatiseret sårbarhedsscanning af alle softwareafhængigheder og AI-komponenter
   - **Validering af proveniens**: Verificér oprindelsen, licenseringen og integriteten af modeller, datakilder og eksterne tjenester
   - **Signerede pakker**: Brug kryptografisk signerede pakker, og verificér signaturer før udrulning

**Sikker udviklingspipeline:**
   - **GitHub Advanced Security**: Implementér scanning efter hemmeligheder, afhængighedsanalyse og statisk CodeQL-analyse
   - **CI/CD-sikkerhed**: Integrér sikkerhedsvalidering gennem hele automatiserede udrulningspipelines
   - **Artefaktintegritet**: Implementér kryptografisk verificering af udrullede artefakter og konfigurationer

## 7. **OAuth-sikkerhed og forebyggelse af deputy-forvirring**

**Implementering af OAuth 2.1:**

- **PKCE**: Brug autorisationskodeflowet med **S256**
- **Klientregistrering**: Foretræk Client ID Metadata Documents eller
  forhåndsregistrering; brug kun den forældede Dynamic Client Registration som
  reserve af hensyn til kompatibilitet
- **Udtrykkeligt samtykke**: MCP-proxyer, der bruger et statisk tredjeparts-klient-id, skal
  indhente samtykke for hver MCP-klient, før de videresender autorisation
- **Validering af omdirigerings-URI**: Kræv nøjagtig kontrol af omdirigerings-URI og klient-id
- **Udsteder i svaret**: Sammenlign en eventuel RFC 9207- `iss` nøjagtigt med den
  validerede udsteder, der blev registreret før omdirigering, også selvom den ikke blev annonceret.
  Afvis en manglende `iss` hvis understøttelse blev annonceret, før koden udveksles
- **CIMD og SSRF ved discovery**: Validér metadataidentitet og omdirigerings-URI'er.
  Begræns udgående trafik, opløste IP-adresser, omdirigeringer, DNS-ændringer, svarstørrelser og
  timeouts; antag ikke, at en HTTPS-URL er sikker at hente

### Ældre bemærkninger

[Roots, Sampling, Logging og DCR er forældet](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
men ikke fjernet i denne revision. Foretræk eksplicitte stiangivelser med jail,
direkte provider-API'er, stderr,/OpenTelemetry samt CIMD eller forhåndsregistrering.
Hvis protokollogning bevares, skal du angive `io.modelcontextprotocol/logLevel` i
hver requests `_meta`; brug ikke en vedvarende indstilling for logningsniveau.

**Proxy-sikkerhed:**

- Forebyg omgåelse af autorisation gennem udnyttelse af statiske klient-id'er
- Implementér korrekte samtykkeworkflows for tredjeparts-API-adgang
- Overvåg for tyveri af autorisationskoder og uautoriseret API-adgang

## 8. **Hændelseshåndtering og genoprettelse**

**Kapacitet til hurtig reaktion:**
   - **Automatiseret reaktion**: Implementér automatiserede systemer til rotation af legitimationsoplysninger og inddæmning af trusler
   - **Tilbagerulningsprocedurer**: Mulighed for hurtigt at vende tilbage til kendte, velfungerende konfigurationer og komponenter
   - **Forensiske muligheder**: Detaljerede revisionsspor og logning til undersøgelse af hændelser

**Kommunikation og koordinering:**
   - Tydelige eskaleringsprocedurer for sikkerhedshændelser
   - Integration med organisationens teams til hændelseshåndtering
   - Regelmæssige simuleringer af sikkerhedshændelser og tabletop-øvelser

## 9. **Overholdelse og styring**

**Overholdelse af lovkrav:**
   - Sørg for, at MCP-implementeringer overholder branchespecifikke krav (GDPR, HIPAA, SOC 2)
   - Implementér dataklassificering og privatlivskontroller for AI-databehandling
   - Vedligehold omfattende dokumentation til revision af overholdelse

**Ændringsstyring:**
   - Formelle sikkerhedsgennemgange af alle ændringer i MCP-systemer
   - Versionsstyring og godkendelsesworkflows for konfigurationsændringer
   - Regelmæssige vurderinger af overholdelse og analyse af mangler

## 10. **Avancerede sikkerhedskontroller**

**Zero Trust-arkitektur:**
   - **Stol aldrig på noget; verificér altid**: Løbende verificering af brugere, enheder og forbindelser
   - **Mikrosegmentering**: Detaljerede netværkskontroller, der isolerer individuelle MCP-komponenter
   - **Betinget adgang**: Risikobaserede adgangskontroller, der tilpasses den aktuelle kontekst og adfærd

**Programbeskyttelse under kørsel:**
   - **Selvbeskyttelse af programmer under kørsel (RASP)**: Implementér RASP-teknikker til trusselsregistrering i realtid
   - **Overvågning af programydelse**: Overvåg for uregelmæssigheder i ydeevnen, der kan tyde på angreb
   - **Dynamiske sikkerhedspolitikker**: Implementér sikkerhedspolitikker, der tilpasser sig det aktuelle trusselsbillede

## 11. **Integration med Microsofts sikkerhedsøkosystem**

**Omfattende Microsoft-sikkerhed:**
   - **Microsoft Defender for Cloud**: Styring af cloud-sikkerhedstilstanden for MCP-arbejdsbelastninger
   - **Azure Sentinel**: Cloudbaserede SIEM- og SOAR-funktioner til avanceret trusselsregistrering
   - **Microsoft Purview**: Datastyring og overholdelse for AI-arbejdsgange og datakilder

**Identitets- og adgangsstyring:**
   - **Microsoft Entra ID**: Identitetsstyring til virksomheder med politikker for betinget adgang
   - **Privileged Identity Management (PIM)**: Just-in-time-adgang og godkendelsesworkflows til administrative funktioner
   - **Identity Protection**: Risikobaseret betinget adgang og automatiseret trusselsreaktion

## 12. **Løbende udvikling af sikkerheden**

**Hold dig opdateret:**
   - **Overvågning af specifikationen**: Gennemgå regelmæssigt opdateringer af MCP-specifikationen og ændringer i sikkerhedsvejledningen
   - **Trusselsinformation**: Integration af AI-specifikke trusselsfeeds og indikatorer på kompromittering
   - **Engagement i sikkerhedsfællesskabet**: Aktiv deltagelse i MCP-sikkerhedsfællesskabet og programmer for offentliggørelse af sårbarheder

**Adaptiv sikkerhed:**
   - **Maskinlæringssikkerhed**: Brug maskinlæringsbaseret registrering af anomalier til at identificere nye angrebsmønstre
   - **Forudsigende sikkerhedsanalyse**: Implementér prædiktive modeller til proaktiv identifikation af trusler
   - **Sikkerhedsautomatisering**: Automatiserede opdateringer af sikkerhedspolitikker baseret på trusselsinformation og ændringer i specifikationen

---

## **Vigtige sikkerhedsressourcer**

### **Officiel MCP-dokumentation**
- [MCP-specifikation (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Bedste praksis for MCP-sikkerhed](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP-autoriseringsspecifikation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP-ressourcer om MCP-sikkerhed**
- [OWASP-guide til MCP-sikkerhed i Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Omfattende OWASP Top 10 for MCP med Azure-implementering
- [OWASP Top 10 for MCP](https://owasp.org/www-project-mcp-top-10/) - Officielle sikkerhedsrisici for MCP fra OWASP
- [Workshop på MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktisk sikkerhedstræning i MCP på Azure

### **Microsofts sikkerhedsløsninger**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Microsoft Entra ID-sikkerhed](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Sikkerhedsstandarder**
- [Bedste praksis for OAuth 2.0-sikkerhed (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 for store sprogmodeller](https://genai.owasp.org/)
- [NIST's rammeværk for risikostyring af AI](https://www.nist.gov/itl/ai-risk-management-framework)

### **Implementeringsvejledninger**
- [Gateway til MCP-godkendelse i Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID med MCP-servere](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Sikkerhedsmeddelelse:** MCP-sikkerhedspraksis udvikler sig hurtigt. Kontrollér altid
> op imod den gældende [MCP-specifikation](https://modelcontextprotocol.io/specification/2026-07-28/)
> og [officielle sikkerhedsdokumentation](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> før implementering.

## Hovedpointer

Validering af tokens, adgangsbeslutninger, kontrol af ejerskab af tilstand og indholdskontrol
beskytter forskellige grænser. Ingen af dem erstatter de øvrige.

## Hvad nu?

- Forrige: [Hurtig reference til sikkerhed](./mcp-best-practices.md)
- Valgfrit næste: [MCP-sikkerhedskontroller](./mcp-security-controls.md)
- Tilbage til: [Oversigt over sikkerhedsmodulet](./README.md)
- Fortsæt hovedforløbet: [Enkel godkendelse](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->