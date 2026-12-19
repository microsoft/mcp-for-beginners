# Enterprise-autentiseringslab: TypeScript-løsning

> Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Denne porteringen kjører laboratoriets kjerneavtale i prosessen, med de samme lokale utstederne,
audienser og klient-ID-er som [Python-løsningen](../python/README.md). Den
trenger ikke MCP SDK, fordi den dekker utstedelse og kontroll av tokener, ikke en
MCP-transport. Hver kjøring genererer sine egne signeringsnøkler, så repositoriet inneholder ingen
nøkler.

## Forutsetninger

- Node.js 26.14.0
- Ingen skyressurser, kontoer eller nettverkstilgang

## Kjør den

Kjør følgende fra denne mappen:

```powershell
npm ci
npm run build
npm test
```

Forvent `tests 13`, `pass 13`, og `fail 0`. Kjør følgende for å skrive ut et sammendrag uten tokener for hvert scenario:
Kjør `npm start`.

## Hva testene beviser

Hver test avsluttes med en revisjon i `src/audit.ts`, som verifiserer hvert token
som ble utstedt eller godtatt, og feiler hvis en flyt utvidet tilgangen. En flyt som må
stoppe, har heller ikke noe tokensvar eller verktøyresultat.

| Kriterium | Test |
| --- | --- |
| Tre ulike audienser i ID-JAG-utvekslingen, og MCP-serveren avviser et ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Et token for klientlegitimasjon har ikke noe brukeremne og kan ikke kalle et verktøy delegert til en bruker | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Et token med feil audience avvises, mens en kontroll med korrekt audience godtas | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Reservebruk av brukerdelegering når EMA ikke er annonsert | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| En ryddig feil når EMA er påkrevd eller det ikke finnes noen reserve | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| En `iss` RFC 9207-mismatch stopper klienten før noen tokenforespørsel | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Et avslått oppfriskningstoken fører til ny autorisering med de samme omfangene | `handles a declined refresh token by re-authorizing with the same scopes` |
| Ingen `offline_access` forespørsel når AS-en ikke oppgir den | `doesn't ask for offline_access when the AS doesn't list it` |
| En oppfriskning legger aldri til omfang | `never lets a refresh add scopes` |
| Metadata-URL-er med bane i SEP-2351-rekkefølge | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Legitimasjon knyttes til utsteder | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Brukerdelegering med PKCE, `resource`, og trinnvis tilgangsøkning | `user delegation steps up to notes:write and acts for Alice` |

Hvis du fjerner `iss` sammenligningen fra `checkAuthorizationResponse` i
`src/client.ts`, feiler de to RFC 9207-testene.

## Hva denne porteringen ikke gjentar

Python-laboratoriet dekker også dette, men det gjør ikke denne porteringen:

- Autentiseringsleverandørene i MCP Python SDK mot testfiksturene
- CIMD- og DCR-registrering etter at serveren flyttes, og DCR `application_type`
- Tabellene over brudd på ID-JAG-krav og IdP-gruppepolicy
- En test som sender uoverensstemmende `Mcp-Method` eller `Mcp-Name` headere. Ressursserveren
  kontrollerer dem, men ingen test i denne porteringen sender noe avvik.
- Kontroller av samsvar mellom transkripsjon og README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->