# Microsoft Entra ID og MCP-autorisasjon

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
De lokale Python-øvelsene bruker Python **3.13.17**, `mcp` **2.3.0**, og
`azure-identity` **1.27.0**. Den beskyttede
[Java-eksempelkoden](../mcp-oauth2-demo/README.md) bruker Java **25.0.5.1+2**,
Spring AI **2.1.0**, og MCP Java SDK. **2.2.0**.

**Nivå 3 · Middels · Beregnet 60–120 minutter**, utenom oppsett,
nedlastinger og klargjøring av skyressurser. Fullfør først [Modul 02 sikkerhet](../../02-Security/README.md),
[enkel autentisering](../../03-GettingStarted/11-simple-auth/README.md),
og [den lokale OAuth-leksjonen](../mcp-oauth2-demo/README.md).

Microsoft Entra ID er en identitetsleverandør. Den utsteder tokener som en separat
konfigurert MCP-server kan validere; det å registrere en applikasjon alene
beskytter ikke et endepunkt.

Flyten nedenfor bruker disse begrepene:

| Begrep | Betydning |
| --- | --- |
| Utsteder | Autorisasjonsserveren som utstedte et token |
| Målgruppe | Ressursen tokenet er ment for |
| Omfang eller rolle | En tillatelse som forespørres eller gis for en operasjon |
| JWT | Et JSON Web Token som inneholder signerte claims, for eksempel utsteder og målgruppe |
| OIDC | OpenID Connect, et identitetslag bygget på OAuth |
| SSRF | Server-side request forgery, der en server får i oppgave å hente fra en utilsiktet destinasjon |
| PKCE | Proof Key for Code Exchange, som knytter en autorisasjonskode til klienten som ba om den |
| CIMD | Client ID Metadata Documents, en måte å publisere informasjon om klientregistrering på |
| DCR | Dynamic Client Registration, en foreldet registreringsmekanisme i den gjeldende MCP-spesifikasjonen |

## Læringsmål

- Skille mellom offentlige og konfidensielle OAuth-klienter og MCP-servere.
- Planlegge Entra-registreringer for en ekstern MCP-ressurs.
- Validere målgruppe, utsteder, omfang og applikasjonsroller for hver operasjon.
- Skille MCP-autorisasjon fra Foundry-legitimasjon for nedstrømsressurser.
- Teste lokale autorisasjonsgrenser før en utrulling som krever legitimasjon.

## Roller og flyt

MCP-serveren er en beskyttet ressurs. MCP-klienten skaffer seg et tilgangstoken
for denne ressursen. Entra ID er den eksterne identitets- og autorisasjons-
leverandøren; modellen er ingen av disse komponentene.

En skrivebords- eller nettleserapplikasjon er vanligvis en **offentlig klient**, uansett om dens
MCP-server er lokal eller ekstern. Den kan ikke lagre en klienthemmelighet på en trygg måte.
En daemon med beskyttet legitimasjon er en **konfidensiell klient**. Serverens
plassering alene avgjør ikke klienttypen.

For en interaktiv HTTP-klient:

1. Les serverens 401-utfordring og RFC 9728 Protected Resource Metadata.
2. Finn den valgte autorisasjonsserveren via validert OAuth-/OIDC-metadata.
3. Bruk en forhåndsregistrert klient eller CIMD der leverandøren støtter det.
4. Be om autorisasjonskode pluss PKCE S256, med state-beskyttelse og
   RFC 8707 `resource` -indikatoren for denne MCP-ressursen.
5. Før du løser inn koden, sammenligner du eventuell autorisasjonsrespons
   `iss` nøyaktig med den registrerte utstederen. Hvis metadata oppgir støtte for utsteder,
   avvis også en manglende `iss` utsteder.
6. Ta med den samme ressursindikatoren i tokenforespørselen.
7. Send det målgruppebundne tilgangstokenet med hver MCP HTTP-forespørsel.

Ikke normaliser utstederen i en autorisasjonsrespons før sammenligning.
Lagre legitimasjon under autorisasjonsserveren som utstedte den, ikke bare under
serverens visningsnavn. DCR er foreldet; hvis du vedlikeholder det av hensyn til kompatibilitet,
bruk riktig `application_type` og utstederbundet registrering.

Entra-applikasjonsregistreringer og støttede tokenparametere avhenger av
leieren din og den valgte flyten. Valider integrasjonen mot gjeldende
Entra- og MCP-veiledning; ikke hev at protokollen er i samsvar bare fordi et
generisk OAuth-bærertoken fungerer.

## Konfigurer en ekstern ressurs med omhu

Registrer en ressursapplikasjon og eksponer delegerte tillatelser med snevert
omfang og/eller applikasjonsroller. Registrer klienten separat med
riktig type, offentlig eller/konfidensiell, og nøyaktige omdirigerings-URI-er. Bruk en
leierspesifikk, betrodd utsteder med mindre du uttrykkelig har implementert og
testet en tillitspolicy for flere leiere.

Ressursserveren må validere JWT-signaturen mot utstederens
betrodde nøkler, utsteder, forventet målgruppe, tidskrav og omfangene eller rollene
som kreves av hvert verktøy. Det er
ikke nok å godta et hvilket som helst token fra en kjent leier. Bufre nøkler på en trygg måte og støtt nøkkelrotasjon; ikke deaktiver signatur-
eller levetidsvalidering hvis henting av metadata mislykkes.

Publiser korrekte metadata for beskyttede ressurser og en nyttig utfordring gjennom
MCP-applikasjonen eller gatewayen din. En Entra-applikasjonsregistrering alene
publiserer ikke RFC 9728-metadata for MCP-endepunktet ditt.

## Transport- og applikasjonskontroller

Bruk HTTPS for eksterne endepunkter. For lokal HTTP binder du til `127.0.0.1` og
validerer Host og Origin mot eksplisitte tillatelseslister for å redusere risikoen for DNS
rebinding. Behandle henting av OAuth-/CIMD-metadata som en SSRF-grense, inkludert kontroller av
viderekoblinger og ny DNS-oppløsning.

Ikke send et innkommende Foundry- eller Graph-token videre til MCP, eller et MCP-token
uendret videre til en nedstrømsressurs. Skaff en separat autorisert nedstrøms
legitimasjon. Hvis du fungerer som en OAuth-proxy, håndhev brukersamtykke per klient
før oppstrømsflyten; en eksisterende oppstrøms samtykkeinformasjonskapsel er ikke nok.

MCP er tilstandsløs: Klientmetadata er ikke identitet. Når en applikasjon lagrer
tilstand mellom forespørsler, knytter du tilgang til den validerte innringeren og kontrollerer
autorisasjonen på nytt ved hver bruk. Sikkerhetssjekklisten i trinn 5 [for sikkerhet](../mcp-security/README.md)
går nærmere inn på referanser og forespørsler med flere rundreiser.

## Øv på autorisasjonsgrensen

Bruk [MCP-hilsenen med OAuth-beskyttelse](../mcp-oauth2-demo/README.md) for å lære om metadata,
ressursbundne tokener, håndheving av utsteder/og målgruppe samt moderne verktøykall.
Den innebygde autorisasjonsserveren er en lokal maskin-til-maskin-testressurs,
**ikke Entra ID**, og implementerer ikke nettleserbasert PKCE eller CIMD.

Den [Foundry-broen](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
bruker `DefaultAzureCredential` for den separate skytilkoblingen og en
offisiell moderne MCP-klient for en lokal underprosess. Testene bruker etterligninger av Foundry
og tester grensene for godkjenning og opprydding uten legitimasjon.

Den lokale øvelsen dekker ikke aktiv Entra-pålogging, samtykke fra leier, ekstern
oppdagelse av autorisasjonsserver eller utrulling til Azure. Dette krever en
konfigurert leier og ressurser. Fullfør disse testene før du beskriver en
utrulling som sikret av Entra ID.

## Øvelse

Dokumenter planlagt utsteder, MCP-ressursens URI,/målgruppe, delegerte omfang eller
applikasjonsroller, omdirigerings-URI og klienttype. Test feil utsteder, feil
målgruppe, utløpt token, manglende omfang, endrede metadata og avvist samtykke.
Lim aldri inn ekte tokener i kildekode, notatbøker, testdata eller sakstekst.

For en lokal kontroll kan du gå tilbake til OAuth-eksempelets `mvn clean verify` kommando.
Testene skal avsluttes med `BUILD SUCCESS` og vise ressursbundet
autorisasjon uten en Entra-leier. Hvis en lokal kontroll mislykkes, bruker du Maven-
feilen og feilsøkingstrinnene i OAuth-leksjonen før du fortsetter.

## Sjekk forståelsen

Gir et gyldig token fra leieren din automatisk tilgang til alle MCP-verktøy?
Nei. Serveren må også validere den tiltenkte målgruppen og kontrollere omfangene
eller rollene som kreves for hver operasjon. Den lokale øvelsen verifiserer ikke en
aktiv Entra-utrulling.

## Referanser

- [MCP-autorisasjon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Beste praksis for MCP-sikkerhet](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Microsofts identitetsplattform](https://learn.microsoft.com/entra/identity-platform/)
- [Entra-autentisering i Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Hva nå?

**Forrige:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Neste:** [testing av MCP-implementasjoner](../../03-GettingStarted/08-testing/README.md),
og deretter utrulling.
Gå tilbake til [Foundry-agentintegrasjon](../mcp-foundry-agent-integration/README.md)
i trinn 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->