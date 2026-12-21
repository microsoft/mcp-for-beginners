# Sikr en avanceret MCP-applikation

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python-eksemplerne bruger **3.13.17** og `mcp` **2.3.0**. Det beskyttede Java-eksempel
bruger Java **25.0.5.1+2**, Spring AI **2.1.0**, og MCP Java SDK **2.2.0**.
Se [Python-fastlåsningerne](../../../../05-AdvancedTopics/requirements.txt) og
[OAuth-eksemplet](../mcp-oauth2-demo/README.md) for en komplet opsætning.

**Trin 5 · Avanceret · Anslået 60–120 minutter**, eksklusive opsætning, downloads
og klargøring af cloudressourcer. Gennemfør først [sikkerhed i modul 02](../../02-Security/README.md),
[grundlæggende godkendelse](../../03-GettingStarted/11-simple-auth/README.md),
og [OAuth-](../mcp-oauth2-demo/README.md) og
[Entra ID-](../mcp-security-entra/README.md) lektionerne på trin 3.

En autorisationsbeslutning afgør, om en godkendt bruger må udføre
en handling. Samtykke registrerer en persons tilladelse; det erstatter ikke
serverens autorisationskontrol. Server-side request forgery (SSRF) opstår
når en angriber får en server til at hente en utilsigtet netværksdestination.
Cross-site request forgery (CSRF) snyder en browser til at sende en uønsket
anmodning ved hjælp af en brugers eksisterende legitimationsoplysninger.
En anmodning med flere rundrejser (MRTR) lader en server bede om input, før klienten
gentager handlingen med et svar.

## Læringsmål

- Adskil godkendelse, autorisation, samtykke og modellsikkerhed.
- Anvend aktuel OAuth-opdagelse og krav til ressourcebundne tokens.
- Forebyg forvirret stedfortræder-adfærd, videresendelse af tokens, SSRF og misbrug af handles.
- Begræns værktøjskørsel, og behandl hentede instruktioner som data, der ikke er til at stole på.
- Planlæg operationel overvågning og kontroller af forsyningskæden uden at overdrive dækningen.

## Identificer tillidsgrænserne

En MCP-vært indeholder klientkomponenter, der kommunikerer med servere. En model kan
foreslå et værktøjskald, men værten og serveren er fortsat ansvarlige for politikken.
Værktøjsbeskrivelser, prompts og outputannoteringer er ikke autorisation.
Godkend brugeren, kontrollér handlingens tilladelser, validér dens
argumenter, indhent påkrævet samtykke, og udfør først derefter handlingen.

Ved stdio starter værten en lokal proces og leverer legitimationsoplysninger via
miljøet eller en hemmelighedsmekanisme. HTTP OAuth-flow er ikke
godkendelsesmekanismen for stdio. En lokal proces kræver stadig filsystemisolering,
mindste privilegium og en gennemgået startkonfiguration.

## Tjekliste for HTTP-autorisation

Brug den normative
[autorisationsspecifikation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
sammen med
[sikkerhedsanbefalingerne](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Grænse | Påkrævet implementeringsadfærd |
| --- | --- |
| Ressourceopdagelse | RFC 9728-metadata og en offentlig 401-udfordring |
| Issuer-opdagelse | Validér RFC 8414-/OpenID Connect-issuer-metadata |
| Browserflow | PKCE S256, state og nøjagtige registrerede redirect-URI'er |
| Tokenmålretning | RFC 8707 `resource` for den kanoniske MCP-ressource |
| Autorisationssvar | Knyt den forventede issuer til flowet; validér eventuel tilstedeværende `iss` |
| Annonceret `iss` understøttelse | Afvis manglende `iss` når understøttelse er annonceret |
| Tokenvalidering | Signatur, issuer, audience, udløb, scopes eller roller |
| Opbevaring af legitimationsoplysninger | Isolér legitimationsoplysninger efter autorisationsserverens issuer |
| Klientregistrering | CIMD eller forhåndsregistrering; DCR er forældet |

Brug autorisationskodeflowet med PKCE S256 for interaktive klienter. Send
RFC 8707 `resource` i både autorisations- og tokenanmodninger. Registrér den
forventede issuer sammen med PKCE-transaktionen, og sammenlign eventuelle tilstedeværende svar
`iss` ved hjælp af en nøjagtig strengsammenligning, før koden indløses. Hvis metadata angiver
`authorization_response_iss_parameter_supported: true`, skal manglende
`iss` også afvises. Validér tokenet og de handlingsspecifikke tilladelser ved hver
ressourceanmodning, ikke kun under opdagelsen.

Foretræk Client ID Metadata Documents (CIMD) hvor det understøttes, eller
forhåndsregistrering. Genbrug ikke klientlegitimationsoplysninger efter et issuer-skift.

CIMD gør ikke vilkårlige HTTPS-metadata sikre. Begræns hentningens størrelse og varighed,
validér viderestillinger, slå destinationsadresser op og validér dem igen, og bloker
private adresser, loopback-adresser, link-local-adresser og cloud-metadataadresser, medmindre det er udtrykkeligt
godkendt af en separat politik for lokal udvikling. Anvend de samme SSRF-
kontroller på ressource-metadata, issuer-metadata og URL-hentning, der udløses af værktøjer.

Offentlige klienter kan ikke beskytte en klienthemmelighed. Fortrolige klienter skal beskytte
deres legitimationsoplysninger, helst via administreret identitet eller et sikkert lager til
legitimationsoplysninger. Brug ikke en models evne til at gentage en hemmelighed som godkendelse.

## Ingen videresendelse af tokens

MCP-serveren skal afvise tokens, der ikke er udstedt til dens egen ressource-audience.
Acceptér ikke et token, der er beregnet til Microsoft Graph eller Foundry, og videresend det
uændret. Hent en separat legitimationsoplysning til downstream via en udtrykkeligt
godkendt udveksling, delegeret flow eller arbejdsbelastningsidentitet. Håndhæv både
autorisationen for MCP-handlingen og autorisationen for downstream-API'et.

Når du fungerer som en OAuth-proxy, skal du indhente **samtykke pr. klient, før** du starter
upstream-flowet. Knyt samtykket til brugeren, klient-ID'et, scopes og den nøjagtige
redirect-URI. En eksisterende samtykkecookie fra en upstream-udbyder autoriserer ikke
en nyregistreret MCP-klient. Brug CSRF-beskyttelse, state, der kun kan bruges én gang, sikre
cookies og beskyttelse mod indlejring i rammer ved browsersamtykke.

## Tilstandsløs betyder ikke tilladelsesfri

Der er ingen protokolsession eller initialiseringshåndtryk i den aktuelle kerneprotokol.
Hver anmodning medfører version og kapabiliteter i `_meta`; HTTP-routing bruger
`Mcp-Method` og `Mcp-Name` hvor det er påkrævet. Disse felter er metadata, der ikke er til at stole på,
og ikke identitet. Autorisér aldrig ud fra klientnavn, et forbindelses-ID eller en husket
session.

Det [konteksteksempel](../../../../05-AdvancedTopics/samples/advanced_server.py) demonstrerer eksplicitte
serverudstedte handles med udløb, tilbagekaldelse og kontrol af ejerskab. Dets tilknytning til OS-brugeren
gælder kun for lokal stdio. En fjernserver skal knytte handles til den
validerede principal og genautorisere hver brug mod et delt lager. Modstandsdygtighed over for gæt
er ikke i sig selv autorisation.

MRTR `requestState` er kontrolleret af angriberen, når det returneres af klienten.
Beskyt tilstand, der påvirker forretningslogik, ved at knytte integritet, principal, handling,
parametre og udløb til den. Tilføj håndhævelse på serversiden, så engangshandlinger kun kan bruges én gang.
Fortolk ikke formularindhentning som en erstatning for
godkendelse eller godkendelse af en sideeffekt.

## Kontroller for lokal transport

Den [HTTP-fixtureserver](../../../../05-AdvancedTopics/samples/http_server.py) lytter på `127.0.0.1`
og aktiverer eksplicitte tilladelseslister for Host og Origin. Den eksponerer kun aritmetik
og er **ikke** et sikret produktionsendepunkt. Kontroller af loopback og Origin
afværger DNS-rebinding; de erstatter ikke godkendelse.

Brug [OAuth-eksemplet på en hilsen](../mcp-oauth2-demo/README.md) til det beskyttede lokale
maskine-til-maskine-flow. Testene afprøver reel tokenudstedelse, afvisning af forkert
ressource, issuer- og audience-kontroller samt værktøjskald med det officielle SDK.
Det er ikke en autorisationsserver til produktion eller en implementering af browserlogin.

## Sikkerhed for modeller og værktøjer

Behandl søgeuddrag, dokumenter, værktøjsoutput og agentargumenter som
data, der ikke er til at stole på. Hold instruktioner adskilt, bevar proveniens, tillad
kun godkendte værktøjer og destinationer, og kræv udtrykkelig godkendelse af følsomme handlinger.
Begræns inputstørrelse, outputstørrelse, samtidighed, køretid og udbyderomkostninger.
Brug proces-/og containerisolering til eksekverbare arbejdsbelastninger; eksponér ikke en
ubegrænset shell eller et filskrivningsværktøj som begynder eksempel.

Microsoft Prompt Shields og Azure AI Content Safety kan tilføje detektions-
signaler; de er ikke et bevis mod promptinjektion eller en autorisations-
grænse. Test falske positiver, falske negativer, nedbrud og krav til dataopbevaring,
før du aktiverer dem. Der hævdes ikke at være nogen aktiv Content Safety-integration
her.

## Overvågning og forsyningskæde

Skriv stdio-logfiler til stderr, og brug OpenTelemetry eller din godkendte telemetri-
pipeline til udrulninger. Redigér tokens, API-nøgler i forespørgselsstrenge, personligt
indhold og rå undtagelser fra udbydere. Registrér handlingsnavne, sikre status-
koder, varigheder, korrelationsidentifikatorer og politikbeslutninger. Begræns
adgangen til telemetri, og fastsæt opbevaringsperioden bevidst.

Fastlås afhængigheder, gennemgå upstream-udgivelser, kør scanning af oprindelige afhængigheder,
og behold testede låsefiler, når økosystemet bruger dem. En bestået enhedstest
fastslår ikke dækningen af en afhængighedsscanning. Gennemgå indrapporterede
sikkerhedsproblemer via arkivets private sikkerhedsproces.

## Afprøvning og dokumentation

Kør fra `05-AdvancedTopics`:

```powershell
python -m pytest tests -q
```

Undersøg de fokuserede test for forkert ejer,/udløbne handles, ugyldig Host og
Origin, protokolversionsfejl, udbyderfejl og udtrykkelig Foundry-godkendelse.
Kør testene for det separate Java-eksempel fra dets mappe som dokumenteret.
Dette er adfærdskontroller, ikke en penetrationstest eller en sikkerhedsgodkendelse.
Disse kontroller afprøver ikke live Entra, ekstern OAuth, Azure-udrulning eller
kald til sikkerhedstjenester; det kræver konfigurerede ressourcer og legitimationsoplysninger.

## Kontrollér og opsummér

Er et OAuth-token til en anden API tilstrækkeligt til at kalde denne MCP-ressource? Nej.
Validér tokenets tilsigtede audience og tilladelsen for hver handling.
Opdagelsesmetadata og et handle leveret af klienten er ikke bevis på identitet.

## Hvad er det næste?

**Forrige:** [skalering](../mcp-scaling/README.md) ·
**Næste:** [websøgning](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->