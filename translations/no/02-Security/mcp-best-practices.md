# Kortreferanse om MCP-sikkerhet

Denne leksjonen tar for seg [MCP-spesifikasjonen 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivå:** Mellomnivåreferanse. **Anslått tid:** 30 minutter, utenom
oppsett.

**Forutsetninger:** Fullfør [sikkerhetsleksjonen](./README.md) først. Et
tokens **målgruppe** identifiserer tjenesten det er ment for; tokenets **omfang**
navngir en tillatt operasjon. Se [avanserte begreper](./README.md#terms-for-the-advanced-references)
for OAuth- og forespørselsterminologi.

## Læringsmål

Etter å ha lest denne referansen kan du:

- Identifisere kontroller for autentisering, autorisasjon og inndatahåndtering for et verktøy.
- Forklare hvorfor en tilstandshåndtak eller et innholdsfilter ikke gir tillatelse.

## Slik bruker du denne referansen

Ved en første gjennomgang bør du fokusere på obligatoriske kontroller, inndatavalidering,
autentisering og applikasjonstilstand. De resterende delene er valgfrie
forslag for mer komplekse utrullinger, ikke en liste over produkter du må installere.
Hvis et verktøy for eksempel leser en fil, må du kontrollere at den som kaller det, har tillatelse til å lese filen,
og at den oppløste banen forblir i den tillatte katalogen.

**Kontroller:** Er et uforutsigbart filhåndtak tilstrekkelig til å autorisere lesingen?
Nei. Kontroller innringeren og vedkommendes tilgang til den aktuelle filen ved hver forespørsel.
Bruk [referansen for kontroller](./mcp-security-controls.md) for en grundigere gjennomgang.

Denne omfattende veiledningen beskriver viktige anbefalte sikkerhetstiltak for
implementering av Model Context Protocol (MCP) systemer basert på
**MCP-spesifikasjonen 2026-07-28** og gjeldende bransjestandarder. Disse
tiltakene håndterer både tradisjonelle sikkerhetsproblemer og AI-spesifikke trusler
som er særegne for MCP-utrullinger.

Bruk [MCP `2026-07-28` spesifikasjonen](https://modelcontextprotocol.io/specification/2026-07-28/),
[autorisasjonskravene](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
og [offisiell sikkerhetsveiledning](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
som kilde for protokollkrav.

## Gjeldende forespørselsmodell

Send den reserverte protokollversjonen, klientidentiteten og funksjonene i
`_meta` ved hver forespørsel. HTTP krever også `MCP-Protocol-Version`,
`Mcp-Method`, og `Mcp-Name` for navngitte operasjoner. Bruk `server/discover`;
det finnes ingen håndtrykk eller protokolløkt. Valider Host og Origin før
utsending. Bruk `resultType` og private hurtigbufferhint for data som avhenger av innringeren.

Bruk MRTR for ytterligere inndata, autoriser på nytt ved hvert forsøk, og knytt beskyttede
`requestState` til sin principal, operasjon og utløpstid. Behandle verktøyutdata og
ressurstekst som ikke-klarerte data. Bruk eksplisitte argumenter og principaltilknyttede
håndtak, ikke en tilkobling, for applikasjonstilstand. Se
[den fullstendige sjekklisten for forespørselsmodellen](./README.md#secure-the-current-request-model)
og [autorisasjonseksemplet](./samples/cimd-dcr-auth/README.md).

## Kritiske sikkerhetskrav

### Obligatoriske sikkerhetskontroller (MÅ-krav)

1. **Tokenvalidering**: MCP-servere **MÅ IKKE** godta token som ikke uttrykkelig er utstedt for selve MCP-serveren
2. **Autorisasjonsverifisering**: MCP-servere som implementerer autorisasjon **MÅ** verifisere ALLE innkommende forespørsler
3. **Brukersamtykke**: MCP-proxyservere som bruker statiske tredjeparts klient-ID-er **MÅ** innhente uttrykkelig samtykke for hver MCP-klient før en autorisasjonsflyt videresendes
4. **Sikkerhet for tilstandshåndtak**: MCP-servere **MÅ IKKE** behandle besittelse av et
	tilstandshåndtak for applikasjonen som autentisering, og **MÅ** autorisere hver
	forespørsel som bruker et slikt håndtak

## Grunnleggende sikkerhetspraksis

### 1. Inndatavalidering og rensing
- **Inndatavalidering**: Valider verktøyargumenter mot skjemaer og forretningsregler. Behandle hentet innhold som ikke-klarert; validering alene kan ikke forhindre alle prompt-injeksjoner.
- **Håndheving av parameterskjema**: Implementer streng JSON-skemavalidering for alle verktøyparametere og API-inndata
- **Innholdsfiltrering**: Bruk deteksjonsverktøy som Microsoft Prompt Shields og Azure Content Safety der det er hensiktsmessig; et godkjent resultat garanterer ikke at innholdet er trygt
- **Rensing av utdata**: Valider og rens alle modellutdata før de presenteres for brukere eller nedstrømssystemer

### 2. Fremragende autentisering og autorisasjon  
- **Eksterne identitetsleverandører**: Overlat autentisering til etablerte identitetsleverandører (Microsoft Entra ID, OAuth 2.1-leverandører) i stedet for å implementere egen autentisering
- **Klientregistrering**: Foretrekk Client ID Metadata Documents eller forhåndsregistrering; bruk det utdaterte Dynamic Client Registration bare for kompatibilitet
- **OAuth-oppdaging**: Publiser ressursmetadata i henhold til RFC 9728 og en
  `resource_metadata` utfordring. Inkluder RFC 8707 `resource` i både
  autorisasjons- og tokenforespørsler
- **PKCE og validering av svar**: Bruk S256. Valider en tilstedeværende RFC 9207 `iss`
  ved eksakt sammenligning før tokenutveksling, også uten annonsering;
  avvis en manglende `iss` når støtte er annonsert
- **Legitimasjon knyttet til utsteder**: Knytt registreringer og token til utstederen;
  registrer på nytt ved bytte av autorisasjonsserver
- **Henting av metadata**: Bruk CIMD-identitet/omdirigeringsvalidering og SSRF
  kontroller for oppløste adresser, omdirigeringer, DNS-endringer, størrelser og tidsavbrudd
- **Detaljerte tillatelser**: Implementer detaljerte, verktøyspesifikke tillatelser etter prinsippet om minste privilegium
- **Håndtering av tokenlivssyklus**: Bruk kortlivede tilgangstokener med sikker rotasjon og korrekt målgruppevalidering
- **Flerfaktorautentisering**: Krev MFA for menneskelig administratortilgang; bruk egnede ikke-interaktive legitimasjoner for tjenestearbeidsbelastninger

### 3. Sikker kommunikasjonsprotokoll
- **Sikkerhet i transportlaget**: Bruk HTTPS med korrekt sertifikatvalidering
	for ekstern HTTP-basert MCP-kommunikasjon; bruk prosessisolering og miljø
	legitimasjon for lokale stdio-servere
- **Kryptering fra ende til ende**: Implementer ekstra krypteringslag for svært sensitive data under overføring og i ro
- **Sertifikathåndtering**: Sørg for god håndtering av sertifikaters livssyklus med automatiserte fornyelsesprosesser
- **Håndheving av protokollversjon**: Bruk MCP `2026-07-28`, inkluder de påkrevde
	versjonsmetadataene i hver forespørsel, og avvis versjoner som ikke støttes

### 4. Avansert hastighetsbegrensning og ressursbeskyttelse
- **Hastighetsbegrensning på flere nivåer**: Begrens forespørselsraten per bruker, legitimasjon,
  operasjon, verktøy og ressurs for å forhindre misbruk
- **Adaptiv hastighetsbegrensning**: Bruk maskinlæringsbasert hastighetsbegrensning som tilpasser seg bruksmønstre og trusselindikatorer
- **Håndtering av ressurskvoter**: Sett passende grenser for beregningsressurser, minnebruk og kjøretid
- **DDoS-beskyttelse**: Ta i bruk omfattende DDoS-beskyttelse og systemer for trafikkovervåking

### 5. Omfattende logging og overvåking
- **Strukturert revisjonslogging**: Implementer detaljerte, søkbare logger for alle MCP-operasjoner, verktøykjøringer og sikkerhetshendelser
- **Sikkerhetsovervåking i sanntid**: Ta i bruk SIEM-systemer med AI-drevet avviksdeteksjon for MCP-arbeidsbelastninger
- **Personvernkompatibel logging**: Loggfør sikkerhetshendelser samtidig som krav til personvern og regelverk overholdes
- **Integrering med hendelsesrespons**: Koble loggsystemer til automatiserte arbeidsflyter for hendelsesrespons

### 6. Forbedret sikker lagring
- **Maskinvaresikkerhetsmoduler**: Bruk nøkkellagring støttet av HSM (Azure Key Vault, AWS CloudHSM) for kritiske kryptografiske operasjoner
- **Håndtering av krypteringsnøkler**: Sørg for korrekt nøkkelrotasjon, -segregering og tilgangskontroll for krypteringsnøkler
- **Håndtering av hemmeligheter**: Lagre alle API-nøkler, token og legitimasjon i dedikerte systemer for håndtering av hemmeligheter
- **Dataklassifisering**: Klassifiser data etter sensitivitetsnivå, og iverksett egnede beskyttelsestiltak

### 7. Avansert tokenhåndtering
- **Forebygging av tokenviderekobling**: Forby uttrykkelig mønstre for tokenviderekobling som omgår sikkerhetskontroller
- **Målgruppevalidering**: Kontroller alltid at tokenenes målgruppekrav samsvarer med identiteten til den tiltenkte MCP-serveren
- **Kravbasert autorisasjon**: Implementer detaljert autorisasjon basert på tokenkrav og brukerattributter
- **Tokenbinding**: Valider at token er rettet mot den tiltenkte MCP-ressursen, og
	knytt tilstandshåndtak for applikasjonen til den autentiserte principalen på serversiden

### 8. Sikker applikasjonstilstand

- **Kryptografiske tilstandshåndtak**: Generer ugjennomsiktige, ikke-deterministiske håndtak
	for tilstand som strekker seg over flere forespørsler
- **Brukerspesifikk binding**: Knytt hvert håndtak til den autentiserte
	principalen på serversiden; ikke stol på en bruker-ID oppgitt av klienten
- **Livssykluskontroller**: La håndtak utløpe og tilbakekall dem, og definer hvordan innringere
	gjenoppretter fra foreldet tilstand
- **Autorisasjon ved hver forespørsel**: Kontroller autorisasjonen på nytt hver gang et håndtak
	presenteres; et håndtak er et navn, ikke en legitimasjon

### 9. AI-spesifikke sikkerhetskontroller
- **Forsvar mot prompt-injeksjon**: Ta i bruk Microsoft Prompt Shields med teknikker for fremheving, skilletegn og datamerking
- **Forebygging av verktøyforgiftning**: Valider verktøymetadata, overvåk dynamiske endringer og kontroller verktøyintegriteten
- **Validering av modellutdata**: Skann modellutdata for mulig datalekkasje, skadelig innhold eller brudd på sikkerhetspolicyer
- **Beskyttelse av kontekstvindu**: Implementer kontroller for å forhindre forgiftning av kontekstvinduet og manipulasjonsangrep

### 10. Sikkerhet ved verktøykjøring
- **Sandkasse for kjøring**: Kjør verktøy i containeriserte, isolerte miljøer med ressursbegrensninger
- **Filssystem-jail**: Kanoniser baner og løs opp symbolske lenker før du håndhever
  den tillatte katalogen; en baneparameter eller ressurs-URI er ikke autorisasjon
- **Privilegieseparasjon**: Kjør verktøy med minst nødvendige privilegier og separate tjenestekontoer
- **Nettverksisolering**: Implementer nettverkssegmentering for miljøer der verktøy kjøres
- **Overvåking av kjøring**: Overvåk verktøykjøring for unormal atferd, ressursbruk og sikkerhetsbrudd

### 11. Kontinuerlig sikkerhetsvalidering
- **Automatisert sikkerhetstesting**: Integrer sikkerhetstesting i CI/CD-pipelines med verktøy som GitHub Advanced Security
- **Sårbarhetshåndtering**: Skann alle avhengigheter regelmessig, inkludert AI-modeller og eksterne tjenester
- **Penetrasjonstesting**: Gjennomfør regelmessige sikkerhetsvurderinger som er spesielt rettet mot MCP-implementeringer
- **Sikkerhetsgjennomgang av kode**: Krev obligatoriske sikkerhetsgjennomganger av alle kodeendringer knyttet til MCP

### 12. Forsyningskjedesikkerhet for AI
- **Verifisering av komponenter**: Kontroller opprinnelse, integritet og sikkerhet for alle AI-komponenter (modeller, embedding-er, API-er)
- **Avhengighetshåndtering**: Hold oppdaterte oversikter over alle programvare- og AI-avhengigheter, og følg opp sårbarheter
- **Pålitelige lagre**: Bruk verifiserte, pålitelige kilder for alle AI-modeller, biblioteker og verktøy
- **Overvåking av forsyningskjeden**: Overvåk kontinuerlig for kompromittering hos AI-tjenesteleverandører og i modellregistre

## Avanserte sikkerhetsmønstre

### Eldre notater

[Roots, Sampling, Logging og DCR er avviklet, men ikke fjernet](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Foretrekk eksplisitte argumenter, direkte API-er fra LLM-leverandører, stderr/OpenTelemetry,
og CIMD eller forhåndsregistrering. Beholdt protokollogging bruker per forespørsel
`_meta["io.modelcontextprotocol/logLevel"]`, ikke `logging/setLevel`.

### Nulltillitsarkitektur for MCP
- **Stol aldri på noen; verifiser alltid**: Implementer kontinuerlig verifisering av alle MCP-deltakere
- **Mikrosegmentering**: Isoler MCP-komponenter med detaljerte kontroller for nettverk og identitet
- **Betinget tilgang**: Implementer risikobaserte tilgangskontroller som tilpasses kontekst og atferd
- **Kontinuerlig risikovurdering**: Evaluer sikkerhetsstillingen dynamisk basert på gjeldende trusselindikatorer

### Personvernbevarende AI-implementering
- **Dataminimering**: Eksponer bare de nødvendige minimumsdataene for hver MCP-operasjon
- **Differensielt personvern**: Implementer personvernbevarende teknikker for behandling av sensitive data
- **Homomorf kryptering**: Bruk avanserte krypteringsteknikker for sikker beregning på krypterte data
- **Føderert læring**: Implementer distribuerte læringsmetoder som ivaretar datalokalisering og personvern

### Hendelsesrespons for AI-systemer
- **AI-spesifikke hendelsesprosedyrer**: Utvikle prosedyrer for hendelsesrespons tilpasset trusler som er spesifikke for AI og MCP
- **Automatisert respons**: Implementer automatisert begrensning og utbedring ved vanlige AI-sikkerhetshendelser  
- **Forensiske evner**: Sørg for forensisk beredskap ved kompromittering av AI-systemer og datainnbrudd
- **Gjenopprettingsprosedyrer**: Etabler prosedyrer for gjenoppretting etter forgiftning av AI-modeller, prompt-injeksjonsangrep og kompromittering av tjenester

## Ressurser og standarder for implementering

### 🏔️ Praktisk sikkerhetsopplæring
- **[MCP Security Summit-verksted (Sherpa)](https://azure-samples.github.io/sherpa/)** - Omfattende praktisk verksted om sikring av MCP-servere i Azure
- **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** - Referansearkitektur og veiledning for implementering av OWASP MCP Top 10

### Offisiell MCP-dokumentasjon
- [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Gjeldende MCP-protokollspesifikasjon
- [Anbefalte fremgangsmåter for MCP-sikkerhet](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Offisiell sikkerhetsveiledning
- [MCP-autorisasjonsspesifikasjon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - Autorisasjonsmønstre for HTTP
- [MCP-transportmekanismer](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Transportkrav

### Microsofts sikkerhetsløsninger
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Avansert beskyttelse mot prompt-injeksjon
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Omfattende filtrering av AI-innhold
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Identitets- og tilgangsadministrasjon for bedrifter
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Sikker håndtering av hemmeligheter og legitimasjon
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Skanning av forsyningskjede og kodesikkerhet

### Sikkerhetsstandarder og rammeverk
- [Anbefalte sikkerhetspraksiser for OAuth 2.1](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Gjeldende OAuth-sikkerhetsveiledning
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Risikoer for webapplikasjonssikkerhet
- [OWASP Top 10 for LLM-er](https://genai.owasp.org/download/43299/?tmstv=1731900559) - AI-spesifikke sikkerhetsrisikoer
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) - Helhetlig risikohåndtering for KI
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Ledelsessystemer for informasjonssikkerhet

### Implementeringsveiledninger og opplæringsressurser
- [Azure API Management som MCP-autentiseringsgateway](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Mønstre for autentisering i virksomheter
- [Microsoft Entra ID med MCP-servere](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Integrering av identitetsleverandører
- [Implementering av sikker lagring av tokener](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Beste praksis for tokenhåndtering
- [Konfidensiell KI](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Beskytt data og modeller under bruk med konfidensiell databehandling

### Avanserte sikkerhetsressurser
- [Microsoft Security Development Lifecycle](https://www.microsoft.com/sdl) - Sikker utviklingspraksis
- [Veiledning for red teaming av KI](https://learn.microsoft.com/security/ai-red-team/) - Sikkerhetstesting spesielt for KI
- [Trusselmodellering for KI-systemer](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Metodikk for trusselmodellering av KI
- [Personvernsteknikk for KI](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - KI-teknikker som ivaretar personvernet

### Samsvar og styring
- [GDPR-samsvar for KI](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Samsvar med personvernkrav i KI-systemer
- [Rammeverk for KI-styring](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Ansvarlig implementering av KI
- [SOC 2 for KI-tjenester](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Sikkerhetskontroller for leverandører av KI-tjenester
- [HIPAA-samsvar for KI](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Krav til samsvar for KI i helsesektoren

### DevSecOps og automatisering
- [DevSecOps-pipeline for KI](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Sikre utviklingspipeliner for KI
- [Automatisert sikkerhetstesting](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Kontinuerlig sikkerhetsvalidering
- [Sikkerhet for Infrastructure as Code](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Sikker utrulling av infrastruktur
- [Containersikkerhet for KI](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Containersikkerhet for KI-arbeidsbelastninger

### Overvåking og hendelsesrespons  
- [Azure Monitor for KI-arbeidsbelastninger](https://learn.microsoft.com/azure/azure-monitor/overview) - Helhetlige overvåkingsløsninger
- [Hendelsesrespons for KI-sikkerhet](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Hendelsesprosedyrer spesielt for KI
- [SIEM for KI-systemer](https://learn.microsoft.com/azure/sentinel/overview) - Sikkerhetsinformasjon og hendelseshåndtering
- [Trusselinformasjon i Microsoft Sentinel](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Integrer kilder for trusselinformasjon i sikkerhetsovervåkingen

## 🔄 Kontinuerlig forbedring

### Hold deg oppdatert på standarder i utvikling
- **Oppdateringer av MCP-spesifikasjonen**: Følg med på offisielle endringer i MCP-spesifikasjonen og sikkerhetsvarsler
- **Trusselinformasjon**: Abonner på informasjonsstrømmer om KI-sikkerhetstrusler og sårbarhetsdatabaser  
- **Samarbeid med fellesskapet**: Delta i diskusjoner og arbeidsgrupper om MCP-sikkerhet
- **Regelmessig vurdering**: Gjennomfør kvartalsvise vurderinger av sikkerhetsnivået, og oppdater praksis deretter

### Bidra til MCP-sikkerhet
- **Sikkerhetsforskning**: Bidra til forskning på MCP-sikkerhet og programmer for varsling om sårbarheter
- **Deling av beste praksis**: Del sikkerhetsimplementeringer og erfaringer med fellesskapet
- **Standardutvikling**: Delta i utviklingen av MCP-spesifikasjonen og utarbeidelsen av sikkerhetsstandarder
- **Verktøyutvikling**: Utvikle og dele sikkerhetsverktøy og biblioteker for MCP-økosystemet

---

*Dette dokumentet gjenspeiler beste praksis for MCP-sikkerhet per 9. september 2026,
basert på MCP-spesifikasjonen `2026-07-28`. Sikkerhetspraksis bør jevnlig
gjennomgås etter hvert som protokollen og trussellandskapet utvikler seg.*

## Hovedpoeng

Autoriser hver operasjon uavhengig, behandle eksternt innhold som ikke-klarert,
og beskytt tilstanden uten å basere deg på at noen har en referanse.

## Hva nå?

- Forrige: [Sikkerhetsleksjon](./README.md)
- Valgfritt neste: [Beste praksis for MCP-sikkerhet](./mcp-security-best-practices.md)
- Tilbake til: [Oversikt over sikkerhetsmodulen](./README.md)
- Fortsett hovedløpet: [Enkel autentisering](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->