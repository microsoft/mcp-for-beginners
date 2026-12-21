# Planlegg en OAuth-beskyttet MCP-distribusjon med Azure

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps kjører containeren; Azure API Management (APIM) er
gatewayen foran MCP-endepunktet.

**Trinn 5 · Avansert · Beregnet tid: 60–120 minutter**, utenom oppsett, nedlastinger
og klargjøring av skytjenester. Fullfør først [sikkerhetsmodul 02](../../02-Security/README.md),
den [lokale OAuth-leksjonen](README.md), og [modul 09](../../09-CaseStudy/README.md).
APIM er en gateway som kan autentisere og rute forespørsler før de når
backend-tjenesten din; den erstatter ikke backend-tjenestens autorisasjonskontroller.
Ressursdeling på tvers av opphav (CORS) styrer hvilke nettleseropphav som kan lese
svar; det er ikke en erstatning for autorisasjon.
OpenID Connect (OIDC) er et identitetslag bygget på OAuth.

> [!IMPORTANT]
> Dette vedlegget er en sjekkliste for utformingen av en distribusjon, ikke en testet oppskrift på Azure-distribusjon. Den uendrede lokale demoen er ikke
> klar for offentlig inngående trafikk. Ingen Container App, APIM-policy, ekstern identitetsleverandør
> eller skylegitimasjon ble prøvd ut
> i de lokale testene.

## Dette lærer du

- Identifisere den offentlige MCP-ressursen og utstederen til autorisasjonsserveren.
- Beskrive kontrollene som kreves ved gatewayen og backend-tjenesten.
- Planlegge akseptansetester før en distribusjon kalles produksjonsklar.

## Målversjoner og testet kildekode

| Komponent | Mål |
|---|---|
| MCP-spesifikasjon | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Se [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js for Inspector | 26.14.0 |

Begynn med [instruksjonene for lokalt oppsett og Inspector](README.md). Den faktiske
implementasjonen, ikke et ekstra konfigurasjonseksempel, er referansen:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) registrerer
  hilsningsverktøyet og tillatelseslistene for loopback-vertsnavn/og Origin.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  skiller mellom filtre for autorisasjonsserver og ressursserver, publiserer
  metadata for beskyttede ressurser og validerer utsteder, ressursmålgruppe og omfang.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) definerer
  den lokale utstederen, ressursen og porten.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  tester lokal utstedelse av token, metadata, autentiserte MCP-kall og
  tilfeller der transporten avvises.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  kontrollerer klientkonfigurasjonen og avviser feil JWT-utstedere og -målgrupper.

Disse testene bekrefter ikke at en gateway opprettholder den samme oppførselen.
Denne øvelsen inneholder ikke en distribuerbar APIM-policy.

## Velg den offentlige ressursen og utstederen

« **Utstederen** identifiserer autorisasjonsserveren som signerer tokenene.
« **Ressursmålgruppen** identifiserer API-et som et token kan få tilgang til. En klient-ID
identifiserer det kallende programmet; den er ikke MCP-ressursens målgruppe.

For eksempel er følgende utformingsplassholdere, ikke distribuerte endepunkter:

| Innstilling | Eksempel | Nødvendig samsvar |
|---|---|---|
| Offentlig MCP-ressurs | `https://mcp.example.com/mcp` | Klientens `resource` parameter, JWT-målgruppe, APIM-kontroll av målgruppe og backend-kontroll av målgruppe |
| Utsteder for autorisasjonsserver | `https://login.example.com/tenant` | Leverandørmetadata, JWT-utsteder, tillit hos APIM og tillit hos backend-tjenesten |
| Nødvendig tillatelse | `mcp.access` | Tokenrettigheter og begge autorisasjonsreglene for gatewayen/og backend-tjenesten |
| Metadata for beskyttet ressurs | En offentlig HTTPS-URL annonsert i MCP-utfordringen | Metadatafeltet `resource` er den offentlige MCP-ressursen; `authorization_servers` angir den betrodde utstederen |

Bruk URI-en til den offentlige MCP-ressursen som målgruppe, selv når APIM kobler seg til et
annet privat vertsnavn for backend-tjenesten. Sørg for at disse verdiene samsvarer, i stedet for å
svekke valideringen slik at en klient-ID eller et token for et uvedkommende API godtas.

Eksempelet bruker en lokal klientlegitimasjonsflyt, et klientregister i minnet
og signeringsnøkler som genereres ved oppstart. Hvis du endrer `DEMO_OAUTH_ISSUER` eller
`DEMO_OAUTH_RESOURCE` endres demoadressene; dette integrerer ikke en ekstern
identitetsleverandør, lagrer nøkler vedvarende eller konfigurerer produksjonstillit.

For produksjon må du implementere og validere en dedikert integrasjon med autorisasjonsserveren,
med vedvarende nøkkelrotasjon og håndtering av legitimasjon, før
distribusjon. Interaktive klienter krever autorisasjonskodeflyt med PKCE i OAuth 2.1,
validering av utstederen i autorisasjonssvaret og gjeldende krav til klientregistrering,
der CIMD foretrekkes fremfor utdatert DCR. Den lokale maskin-til-maskin-demoen
implementerer ikke disse interaktive flytene. Følg
[de gjeldende autorisasjonskravene for MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Klargjør grensen for Container App

Bruk en frittstående containerapp for denne egendefinerte Java-serveren. Det å være vert for en container
legger ikke automatisk til eller oppgraderer MCP-autorisasjon.

1. Bygg og verifiser prosjektet lokalt ved hjelp av [README](README.md), og
   bygg deretter [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) i et miljø med Docker. Kjøring av containeren
   dekkes ikke av de lokale Maven-testene.
2. Planlegg en inngående målport på **8081**, som samsvarer med dette eksempelet. Standardverdien
   `SERVER_ADDRESS=127.0.0.1` er ikke tilgjengelig via portviderekobling for containeren.
   Å binde til `SERVER_ADDRESS=0.0.0.0` inne i containeren er nødvendig for
   inngående trafikk, men gjør ikke programmet klart for offentlig bruk.
3. Behold SDK-ens validering av headere. Erstatt de lokale tillatelseslistene med
   gjennomgåtte og eksplisitte vertsnavn for backend-tjenesten og gatewayen/samt godkjente Origin-verdier for nettlesere
   for den valgte topologien. Ikke fjern validering eller bruk ubegrensede
   jokertegn for å få rutingen til å fungere. Stol bare på videresendte headere fra
   gatewayen du kontrollerer.
4. Foretrekk en privat backend-tjeneste som APIM har tilgang til, eller begrens inngående trafikk til backend-tjenesten til
   det tiltenkte gateway-nettverket. Ikke gjør Container App offentlig
   tilgjengelig bare for å forenkle gatewaykonfigurasjonen.
5. Krev HTTPS ved den offentlige grensen, og valider TLS-sertifikater for backend-tjenesten.
   Lagre legitimasjon i administrerte hemmeligheter eller Key Vault, ikke i bildelag,
   kommandoer eller kildefiler.
6. Avklar vedvarende lagring av nøkler og integrasjon med leverandøren før du legger til replikaer.
   Demoens nøkler for signering per prosess er ikke en delt identitetstjeneste
   og endres når prosessen startes på nytt.

Se
[MCP på Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
og [inngående trafikk i Container Apps](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Konfigurer APIM-grensen

Bruk APIM til å beskytte og rute det eksisterende HTTP-endepunktet for MCP. Ikke anta
at en aktivert administrert MCP-funksjon oppgraderer backend-protokollen.

**Valider ved begge grensene.** Konfigurer en egnet policy for tokenvalidering
som kontrollerer betrodd signatur, utsteder, utløpstid, den offentlige MCP-målgruppen
og den nødvendige tillatelsen før verktøyforespørsler rutes. Tilpass dette til leverandørens
faktiske format for omfang eller programtillatelseskrav. Behold validering av JWT-er og
tillatelser i backend-tjenesten selv når APIM validerer den samme forespørselen.

APIMs `validate-jwt` policy kan bruke et OpenID Connect-oppdagingsdokument fra en leverandør
til å finne signeringsnøkler. Bruk metadata- og nøkkelrotasjonskonfigurasjonen som den aktuelle leverandøren støtter.
Denne demoen aktiverer ikke OIDC-oppdagelse:
ikke anta at `/.well-known/openid-configuration` finnes, og ikke forveksle
oppdagelse av autorisasjonsserver med MCP-metadata for beskyttede ressurser.

**Sørg for at oppdagelse er tilgjengelig.** Rute metadata for beskyttede ressurser uten
å kreve tilgangstokenet klientene prøver å hente. Behold 401-utfordringen
`WWW-Authenticate` og dens `resource_metadata` URL. Utfordringen
og metadataene må inneholde tilgjengelige offentlige HTTPS-URL-er, ikke loopback- eller
private containeradresser. Hvis APIM avviser en forespørsel før den når
backend-tjenesten, må APIMs egen 401 inneholde den riktige metadatautfordringen.
Hold oppdagelse av autorisasjonsserver og tokenendepunkter utenfor kravet om
tilgangstoken for MCP-verktøyruten; tokenendepunktet krever fortsatt
klientautentisering fra den aktuelle leverandøren.

Den kombinerte lokale demoen bygger metadatautfordringen sin fra den lokale utstederen
fordi begge rollene deler én opprinnelse. Hvis autorisasjonsserveren
skilles fra MCP-ressursen, må denne logikken tilpasses og testes gjennom
gatewayen; det er ikke nok bare å endre adresseegenskapene.

**Bevar protokollen.** Videresend POST `/mcp`, JSON-innholdet, inkludert
per forespørsel `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, og de
nødvendige headere for innholdsforhandling. Bevar JSON-RPC-feil og strømmede
POST-svar uten å erstatte dem med HTML for innlogging, bufre fremdriftsmeldinger til
fullføring eller innføre en uegnet tidsavbruddsgrense. Ikke legg til en oppstartshåndtrykk,
sesjonsheader eller gjenopptakbar GET-transport. Ikke bruk delt hurtigbuffer for autentiserte
MCP-resultater mellom kallere.

**Ikke videresend uvedkommende token.** Det samme bearer-tokenet, bundet til MCP-ressursen,
kan sendes gjennom APIM til MCP-backend-tjenesten, der det valideres på nytt.
Dette er videresending fra gatewayen for én logisk ressurs, ikke en tillatelse til å godta
et token utstedt for et annet API eller videresende det til en nedstrøms tjeneste. Skaff
separat autorisert legitimasjon med riktig mål for nedstrøms kall.
Deaktiver aldri validering i backend-tjenesten eller erstatt målgruppekontroller for å få et token
godtatt.

Se [sikring av MCP-tilgang i APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
og [referansen for validate-jwt-policyen](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Sjekkliste for aksept av distribusjon

Kjør disse kontrollene mot den offentlige gatewayen, og dokumenter de faktiske kommandoene
og resultatene før du beskriver distribusjonen som fungerende:

- En manglende token gir 401 med en tilgjengelig utfordring om metadata for beskyttet ressurs;
  metadataene identifiserer den offentlige ressursen og den betrodde utstederen.
- Feil utsteder, målgruppe eller tillatelser, utløpte token og ugyldige signaturer
  avvises av både APIM og backend-tjenesten. Ingen alternativ rute omgår kontrollene.
- En autorisert klient med gjeldende protokoll oppdager serveren, viser og kaller
  `hello`, og mottar forventet hilsen gjennom APIM.
- Råsvar beholder `resultType`; versjoner som ikke støttes, avvises;
  Origin-/og Host-beskyttelse samt POST-begrensningen fungerer fortsatt.
- Strømming, når den brukes, bevarer fremdrift og fullføring. Hurtigbufring i gatewayen,
  CORS, feilpolicyer og tidsavbrudd endrer ikke MCP-kontrakten.
- Tester av omstart, rotasjon av signeringsnøkler og replikaer bevarer den tiltenkte
  autorisasjonsatferden uten å eksponere token i logger.

Resultater fra lokal Java og Inspector gjelder bare det lokale eksempelet; de
bekrefter ikke at Azure-distribusjonen fungerer. Verifiser Azure-ressurser, ruting, policyer,
tillit til leverandøren og distribusjonskostnader mot din egen konfigurerte distribusjon.

## Kontroll og neste steg

Hvis en gateway validerer et token, kan backend-tjenesten hoppe over sine egne kontroller av målgruppe og
tillatelser? Nei. Bruk og verifiser autorisasjon ved begge grensene.
Dette vedlegget er en utformingsøvelse, ikke en oppskrift på distribusjon. Gå tilbake til
[indeksen over avanserte emner](../README.md) for å velge et annet emne på trinn 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->