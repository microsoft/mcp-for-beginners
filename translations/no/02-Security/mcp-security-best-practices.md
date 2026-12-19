# Beste praksis for MCP-sikkerhet

Denne leksjonen tar sikte på [MCP-spesifikasjonen 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivå:** Referanse for middels til avansert nivå. **Anslått tid:** 30 minutter,
utenom oppsett.

**Forutsetninger:** Fullfør [sikkerhetsleksjonen](./README.md) først. En
**JWT** er et tokenformat som inneholder claims; målgruppen angir den tiltenkte
tjenesten, og omfanget angir tillatte operasjoner. De
[avanserte begrepene](./README.md#terms-for-the-advanced-references) forklarer MRTR,
PKCE og klientregistrering.

## Læringsmål

Når du har lest denne referansen, kan du:

- Skille mellom tokenvalidering, eierskap til tilstand og kontroller av verktøyinnhold.
- Velge hvilke deler av sikkerhetssjekklisten som gjelder for en servergjennomgang.

## Velg en gjennomgangsvei

Begynn med tokensikkerhet, tilstandsreferanser, AI-spesifikke trusler og tillatelser
(del 1–4). Del 5–12 dekker valgfrie driftsmessige og virksomhetsrettede
rutiner. For hver kontroll må du identifisere komponenten som håndhever den, og
hvilke bevis du vil undersøke; en sjekkliste alene sikrer ikke en server.

**Kontroll:** Hvis en innringer presenterer et gyldig token for en annen server, bør
denne serveren godta det? Nei. Et token må være utstedt for denne serveren og oppfylle dens
autorisasjonskrav, inkludert eventuelle påkrevde omfang.

> **Viktig:** Dette dokumentet gjenspeiler
> [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> og den offisielle
> [Beste praksis for MCP-sikkerhet](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Følg [autorisasjonsspesifikasjonen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
og [gjeldende sjekkliste for forespørselsmodellen](./README.md#secure-the-current-request-model).
Bruk [det kjørbare autorisasjonseksempelet](./samples/cimd-dcr-auth/README.md) for å
øve på JWT-validering for hver forespørsel og operasjonsspesifikke omfang.

## Gjeldende protokollgrenser

MCP `2026-07-28` er tilstandsløs: ingen `initialize`, protokollsesjonsheadere eller
frittstående GET-strøm. Oppdag funksjoner med `server/discover` og send
de reserverte `_meta` feltene med hver forespørsel. For HTTP må du speile versjon,
metode og navngitt operasjon i `MCP-Protocol-Version`, `Mcp-Method`, og
`Mcp-Name`. Valider `Host` og en eventuell `Origin`.

Resultater har `resultType`; hold anroperavhengige cachehint private, og
autoriser bufrede lesinger på nytt. Tilleggsinndata bruker MRTR, ikke uavhengige
forespørsler initiert av serveren. Knytt integritetsbeskyttede `requestState` til
innringeren, den opprinnelige operasjonen og utløpstiden; autoriser nye forsøk på nytt og håndhev
engangsbruk når det kreves.

## 🏔️ Praktisk sikkerhetsopplæring

For praktisk implementeringserfaring anbefaler vi **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** – en omfattende, veiledet ekspedisjon for å sikre MCP-servere i Azure. Workshopen dekker alle risikoene i OWASP MCP Top 10 ved hjelp av en «sårbar → utnytt → fiks → valider»-metodikk.

All praksis i dette dokumentet er i samsvar med **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** for implementeringsveiledning spesifikk for Azure.

## Viktige sikkerhetsrutiner for MCP-implementeringer

Model Context Protocol introduserer unike sikkerhetsutfordringer som går
utover tradisjonell programvaresikkerhet. Disse rutinene dekker grunnleggende
krav og MCP-spesifikke trusler, inkludert promptinjeksjon, verktøyforgiftning,
kapring av tilstandsreferanser, forvirret stedfortreder-problemer og sårbarheter for
videreformidling av tokens.

### **OBLIGATORISKE sikkerhetskrav** 

**Kritiske krav fra MCP-spesifikasjonen:**

> **MÅ IKKE**: MCP-servere **MÅ IKKE** godta noen tokens som ikke uttrykkelig er utstedt for MCP-serveren
> 
> **MÅ**: MCP-servere som implementerer autorisasjon **MÅ** verifisere ALLE innkommende forespørsler
>  
> **MÅ IKKE**: MCP-servere **MÅ IKKE** behandle besittelse av en tilstandsreferanse som autentisering
>
> **MÅ**: MCP-proxyservere som bruker en statisk tredjeparts klient-ID **MÅ**
> innhente samtykke for hver MCP-klient før autorisasjon videreformidles

---

## 1. **Tokensikkerhet og autentisering**

**Kontroller for autentisering og autorisasjon:**
   - **Grundig gjennomgang av autorisasjon**: Gjennomfør omfattende revisjoner av autorisasjonslogikken på MCP-serveren for å sikre at bare tiltenkte brukere og klienter får tilgang til ressurser
   - **Integrering med ekstern identitetsleverandør**: Bruk etablerte identitetsleverandører som Microsoft Entra ID i stedet for å implementere egendefinert autentisering
   - **Validering av tokenmålgruppe**: Valider alltid at tokens er uttrykkelig utstedt for MCP-serveren – godta aldri oppstrømstokens
   - **Riktig tokenlivssyklus**: Implementer sikker tokenrotasjon og utløpsregler, og forhindre replay-angrep med tokens
   - **Ressursoppdagelse**: Publiser RFC 9728-metadata og en `resource_metadata`
     utfordring; inkluder RFC 8707 `resource` i autorisasjons- og tokenforespørsler
   - **Utstederbinding**: Lagre registreringer og tokens med utsteder som nøkkel, og
     registrer på nytt med en nyvalgt autorisasjonsserver

**Sikker lagring av tokens:**
   - Bruk Azure Key Vault eller tilsvarende sikre lagre for legitimasjon til alle hemmeligheter
   - Krypter tokens både i ro og under overføring
   - Roter legitimasjon regelmessig, og overvåk uautorisert tilgang

## 2. **Tilstandsreferanser og transportsikkerhet**

**Sikker håndtering av programtilstand:**

- **Ugjennomsiktige tilstandsreferanser**: Bruk sikre, ikke-deterministiske referanser for
   programtilstand som strekker seg over flere forespørsler
- **Knyttet til den enkelte brukeren**: Knytt referanser på serversiden til den autentiserte
   hovedidentiteten, og avvis gjenbruk på tvers av brukere
- **Livssyklushåndtering**: Utløp og tilbakekall referanser for å begrense sårbarhets
   perioder
- **Autorisasjon for hver forespørsel**: Behandle aldri en tilstandsreferanse som autentisering;
   autoriser hver forespørsel som inneholder en slik referanse

**Sikkerhet på transportlaget:**

- Krev HTTPS for eksterne HTTP-transporter i produksjon
- Bruk prosessisolering og miljølegitimasjon for lokale stdio-servere
- Konfigurer moderne TLS med riktig sertifikatrotasjon og validering

## 3. **AI-spesifikk trusselbeskyttelse** 🤖

**Beskyttelse mot promptinjeksjon:**
   - **Microsoft Prompt Shields**: Ta i bruk AI Prompt Shields for avansert oppdagelse og filtrering av ondsinnede instruksjoner
   - **Validering av inndata**: Valider argumenter og håndhev autorisasjon; validering av inndata alene forhindrer ikke alle promptinjeksjonsangrep eller angrep med forvirret stedfortreder
   - **Innholdsgrenser**: Behandle verktøyutdata, ressurstekst og metadata som
     ikke-betrodde data. Avgrensere og klassifikatorer er ikke autorisasjonskontroller

**Forebygging av verktøyforgiftning:**
   - **Validering av verktøymetadata**: Implementer integritetskontroller for verktøydefinisjoner, og overvåk uventede endringer
   - **Overvåking av dynamiske verktøy**: Overvåk kjøretidsatferd, og konfigurer varsler for uventede kjøremønstre
   - **Arbeidsflyter for godkjenning**: Krev uttrykkelig brukergodkjenning av endringer i verktøy og funksjoner

## 4. **Tilgangskontroll og tillatelser**

**Prinsippet om minste privilegium:**
   - Gi MCP-servere bare minimumstillatelsene som trengs for den tiltenkte funksjonaliteten
   - Implementer rollebasert tilgangskontroll (RBAC) med finmaskede tillatelser
   - Gjennomgå tillatelser regelmessig, og overvåk kontinuerlig for eskalering av privilegier

**Kontroller av kjøretidstillatelser:**
   - Bruk ressursgrenser for å forhindre angrep med uttømming av ressurser
   - Bruk containerisolering for miljøer der verktøy kjøres  
   - Begrens filsystemtilgang etter kanonisering og løsning av symbolske lenker;
     eksplisitte baneargumenter og ressurs-URI-er gir ikke tillatelse
   - Implementer tidsbegrenset tilgang for administrative funksjoner

## 5. **Innholdssikkerhet og overvåking**

**Implementering av innholdssikkerhet:**
   - **Integrering med Azure Content Safety**: Bruk Azure Content Safety til å oppdage skadelig innhold, jailbreak-forsøk og brudd på retningslinjer
   - **Atferdsanalyse**: Implementer atferdsovervåking under kjøring for å oppdage avvik i MCP-serveren og verktøykjøringen
   - **Omfattende logging**: Logg alle autentiseringsforsøk, verktøykall og sikkerhetshendelser med sikker lagring som ikke kan tukles med

**Kontinuerlig overvåking:**
   - Varsling i sanntid om mistenkelige mønstre og forsøk på uautorisert tilgang  
   - Integrering med SIEM-systemer for sentralisert håndtering av sikkerhetshendelser
   - Regelmessige sikkerhetsrevisjoner og penetrasjonstesting av MCP-implementeringer

## 6. **Forsyningskjedesikkerhet**

**Komponentverifisering:**
   - **Søk etter sårbarheter i avhengigheter**: Bruk automatisert sårbarhetsskanning av alle programvareavhengigheter og AI-komponenter
   - **Validering av proveniens**: Bekreft opphav, lisensiering og integritet for modeller, datakilder og eksterne tjenester
   - **Signerte pakker**: Bruk kryptografisk signerte pakker, og verifiser signaturer før distribusjon

**Sikker utviklingspipeline:**
   - **GitHub Advanced Security**: Implementer skanning etter hemmeligheter, avhengighetsanalyse og statisk CodeQL-analyse
   - **CI/CD-sikkerhet**: Integrer sikkerhetsvalidering gjennom hele automatiserte distribusjonspipelines
   - **Artefaktintegritet**: Implementer kryptografisk verifisering av distribuerte artefakter og konfigurasjoner

## 7. **OAuth-sikkerhet og forebygging av forvirret stedfortreder**

**Implementering av OAuth 2.1:**

- **PKCE**: Bruk autorisasjonskodeflyten med **S256**
- **Klientregistrering**: Foretrekk Client ID Metadata Documents eller
  forhåndsregistrering; bruk bare utdatert Dynamic Client Registration som
  reserve for kompatibilitet
- **Uttrykkelig samtykke**: MCP-proxyer som bruker en statisk tredjeparts klient-ID, må
  innhente samtykke for hver MCP-klient før autorisasjon videreformidles
- **Validering av omdirigerings-URI**: Krev nøyaktige kontroller av omdirigerings-URI og klient-ID
- **Svarutsteder**: Sammenlign en eventuell RFC 9207 `iss` nøyaktig med den
  validerte utstederen som ble registrert før omdirigering, selv om den ikke ble annonsert.
  Avvis en manglende `iss` når støtte ble annonsert, før kodeutveksling
- **CIMD og SSRF ved oppdagelse**: Valider identiteten i metadataene og omdirigerings-URI-er.
  Begrens utgående trafikk, løste IP-adresser, omdirigeringer, DNS-endringer, svarstørrelser og
  tidsavbrudd; ikke anta at en HTTPS-URL er trygg å hente

### Merknader om eldre funksjoner

[Roots, Sampling, Logging og DCR er avviklet](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
men ikke fjernet fra denne revisjonen. Foretrekk eksplisitte baneargumenter med begrensning,
direkte leverandør-API-er, stderr/OpenTelemetry og CIMD eller forhåndsregistrering.
Hvis protokolllogging beholdes, angir du `io.modelcontextprotocol/logLevel` i
hver forespørsels `_meta`; ikke bruk en vedvarende innstilling for loggingsnivå.

**Proxy-sikkerhet:**

- Forhindre omgåelse av autorisasjon gjennom utnyttelse av statisk klient-ID
- Implementer gode samtykkearbeidsflyter for tilgang til tredjeparts-API-er
- Overvåk tyveri av autorisasjonskoder og uautorisert API-tilgang

## 8. **Hendelseshåndtering og gjenoppretting**

**Rask responskapasitet:**
   - **Automatisert respons**: Implementer automatiserte systemer for rotasjon av legitimasjon og begrensning av trusler
   - **Tilbakerullingsprosedyrer**: Mulighet til raskt å gå tilbake til kjente, gode konfigurasjoner og komponenter
   - **Forensisk kapasitet**: Detaljerte revisjonsspor og logger for hendelsesundersøkelser

**Kommunikasjon og koordinering:**
   - Tydelige eskaleringsprosedyrer for sikkerhetshendelser
   - Integrering med virksomhetens hendelseshåndteringsteam
   - Regelmessige simuleringer av sikkerhetshendelser og skrivebordsøvelser

## 9. **Samsvar og styring**

**Regelverksetterlevelse:**
   - Sørg for at MCP-implementeringer oppfyller bransjespesifikke krav (GDPR, HIPAA, SOC 2)
   - Implementer dataklassifisering og personvernkontroller for AI-databehandling
   - Oppretthold omfattende dokumentasjon for samsvarsrevisjoner

**Endringshåndtering:**
   - Formelle sikkerhetsgjennomganger av alle endringer i MCP-systemer
   - Versjonskontroll og godkjenningsarbeidsflyter for konfigurasjonsendringer
   - Regelmessige samsvarsvurderinger og gapanalyser

## 10. **Avanserte sikkerhetskontroller**

**Nulltillitsarkitektur:**
   - **Stol aldri på noe, verifiser alltid**: Kontinuerlig verifisering av brukere, enheter og tilkoblinger
   - **Mikrosegmentering**: Finmaskede nettverkskontroller som isolerer individuelle MCP-komponenter
   - **Betinget tilgang**: Risikobaserte tilgangskontroller som tilpasses gjeldende kontekst og atferd

**Programbeskyttelse under kjøring:**
   - **Selvbeskyttelse av programmer under kjøring (RASP)**: Ta i bruk RASP-teknikker for trusseloppdagelse i sanntid
   - **Overvåking av programprestasjoner**: Overvåk avvik i ytelsen som kan tyde på angrep
   - **Dynamiske sikkerhetsregler**: Implementer sikkerhetsregler som tilpasses det gjeldende trusselbildet

## 11. **Integrering med Microsofts sikkerhetsøkosystem**

**Omfattende Microsoft-sikkerhet:**
   - **Microsoft Defender for Cloud**: Håndtering av sikkerhetsstilling i skyen for MCP-arbeidsbelastninger
   - **Azure Sentinel**: Skybaserte SIEM- og SOAR-funksjoner for avansert trusseloppdagelse
   - **Microsoft Purview**: Datastyring og samsvar for AI-arbeidsflyter og datakilder

**Identitets- og tilgangsstyring:**
   - **Microsoft Entra ID**: Identitetsstyring for virksomheter med regler for betinget tilgang
   - **Privileged Identity Management (PIM)**: Tidsbegrenset tilgang og godkjenningsarbeidsflyter for administrative funksjoner
   - **Identitetsbeskyttelse**: Risikobasert betinget tilgang og automatisert trusselrespons

## 12. **Kontinuerlig utvikling av sikkerheten**

**Hold deg oppdatert:**
   - **Overvåking av spesifikasjoner**: Regelmessig gjennomgang av oppdateringer til MCP-spesifikasjonen og endringer i sikkerhetsveiledningen
   - **Trusseletterretning**: Integrering av AI-spesifikke trusselstrømmer og indikatorer på kompromittering
   - **Engasjement i sikkerhetsmiljøet**: Aktiv deltakelse i MCP-sikkerhetsmiljøet og programmer for sårbarhetsrapportering

**Tilpasningsdyktig sikkerhet:**
   - **Maskinlæringssikkerhet**: Bruk ML-basert avviksdeteksjon for å identifisere nye angrepsmønstre
   - **Prediktiv sikkerhetsanalyse**: Implementer prediktive modeller for proaktiv identifisering av trusler
   - **Sikkerhetsautomatisering**: Automatiske oppdateringer av sikkerhetsregler basert på trusseletterretning og endringer i spesifikasjonene

---

## **Viktige sikkerhetsressurser**

### **Offisiell MCP-dokumentasjon**
- [MCP-spesifikasjon (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Beste praksis for MCP-sikkerhet](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP-autoriseringsspesifikasjonen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP-ressurser for MCP-sikkerhet**
- [OWAPs veiledning om MCP-sikkerhet i Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Omfattende OWASP MCP Top 10 med implementering i Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Offisielle sikkerhetsrisikoer for MCP fra OWASP
- [Workshop på MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktisk sikkerhetsopplæring i MCP på Azure

### **Microsofts sikkerhetsløsninger**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Microsoft Entra ID-sikkerhet](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Sikkerhetsstandarder**
- [Beste praksis for OAuth 2.0-sikkerhet (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 for store språkmodeller](https://genai.owasp.org/)
- [NISTs rammeverk for risikostyring innen kunstig intelligens](https://www.nist.gov/itl/ai-risk-management-framework)

### **Implementeringsveiledninger**
- [Autentiseringsgateway for MCP i Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID med MCP-servere](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Sikkerhetsmerknad:** Sikkerhetspraksis for MCP utvikler seg raskt. Kontroller alltid
> mot gjeldende [MCP-spesifikasjon](https://modelcontextprotocol.io/specification/2026-07-28/)
> og [offisiell sikkerhetsdokumentasjon](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> før implementering.

## Hovedpoeng

Tokenvalidering, tilgangsavgjørelser, kontroller av eierskap til tilstand og innholdskontroll beskytter ulike grenser.
Ingen av dem erstatter de andre.

## Hva skjer videre

- Forrige: [Kort sikkerhetsreferanse](./mcp-best-practices.md)
- Valgfritt neste steg: [Sikkerhetskontroller for MCP](./mcp-security-controls.md)
- Gå tilbake til: [Oversikt over sikkerhetsmodulen](./README.md)
- Fortsett den grunnleggende gjennomgangen: [Enkel autentisering](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->