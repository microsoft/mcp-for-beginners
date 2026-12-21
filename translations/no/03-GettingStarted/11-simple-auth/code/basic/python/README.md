# Beskytt et MCP-endepunkt

Denne leksjonen tar for seg [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Koble en lokal MCP-klient til en server beskyttet av et token utstedt av en utsteder.

## Dette lærer du

Konfigurer tokenverifisering, og skill mellom autentisering og tokenutstedelse.

## Forutsetninger

Bruk CPython **3.13.17**, **mcp==2.3.0**, og **PyJWT==2.15.1**.
Du trenger en betrodd utsteder som kan utstede et tilgangstoken for denne lokale ressursen.
Se [JWT-laboratoriet](../../jwt-lab/python/README.md).

## Konfigurer og kjør

Fra denne katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

På macOS eller Linux bruker du `source .venv/bin/activate` og
`[ -e .env ] || cp .env.example .env`. Kopieringstrinnet bevarer en eksisterende
`.env` fil.
Angi `OAUTH_ISSUER` og `OAUTH_JWKS_URL` til den betrodde utstederen og dens offentlige
URL for nøkkelsettet, og angi
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Hent et RS256-tilgangstoken fra utstederen med audience/resource lik
til `MCP_RESOURCE` og det nøyaktige scopet `mcp:read`. Legg det i `MCP_ACCESS_TOKEN`.
Bruk HTTPS for utstederen og JWKS utenfor lokal utvikling.

```powershell
python server.py
```

Kjør `python client.py` i en andre terminal med det samme miljøet.
Klienten finner den moderne serveren og kaller `get_time`, som returnerer
et tidssonebevisst UTC-tidsstempel. Aldri legg `.env` i versjonskontroll, eller bruk en API-nøkkel fra leverandøren som et
MCP-tilgangstoken.

## Dette lærer du

Den offisielle SDK-ens `TokenVerifier` og `AuthSettings` håndhever autentisering,
nøyaktige scope-verdier og ressursbinding. Dette trinnet bruker den delte
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), som kontrollerer RS256
signaturer mot JWKS, utsteder, audience, obligatoriske identitetskrav og
Løsningsdelen krever `Admin.Write` i stedet for `mcp:read`.
Det brukes ikke lenger noe fast token eller egendefinert mellomvare for tolkning av headere.

SDK-en publiserer `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Uautentiserte kall får 401 med `WWW-Authenticate` og en peker til metadata.
Gyldige tokens uten det påkrevde scopet får 403.
Å be om et token for den nøyaktige ressursen følger RFC 8707.
Dette eksempelet bruker et eksisterende token; det demonstrerer ikke interaktiv
innlogging, samtykke eller PKCE.

Kjør de [felles Python-testene](../../../../tests/python/README.md) fra
roten av repositoriet. De bruker en lokal, kun for testing, JWKS-utsteder med ekte RSA
signaturer, ikke en verifikator som omgår kontrollene. Integrasjon med en ekstern utsteder krever
legitimasjon og en betrodd utsteder.

Kildemønster: [den offisielle SDK-ens autorisasjon](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Sjekk hva du har forstått

Utsteder dette eksempelet tilgangstokens? Nei. Det validerer tokens fra en betrodd
utsteder.

## Feilsøking

Hvis klienten ikke kan koble til, må du kontrollere at serveren kjører på port 8000.
Ved 401 eller 403 må du kontrollere at tokenets utsteder, audience, utløpstid og `mcp:read`
scope samsvarer med innstillingene. Ikke del tokenet eller logger som inneholder det.

## Sammendrag

Serveren validerer et token utstedt av en utsteder før den behandler forespørselen.

## Hva nå?

Fortsett med [autentiseringsløsningen](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->