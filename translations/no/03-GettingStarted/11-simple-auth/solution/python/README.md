# Bekreft OAuth-tilgangstokener med avgrenset tilgang

Denne leksjonen tar sikte på [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kjør en lokal MCP-server som godtar tokener med avgrenset tilgang fra en betrodd utsteder.

## Dette lærer du

Bekreft et tokens signatur og krav, og krev et bestemt omfang.

## Forutsetninger

Bruk CPython **3.13.17**, **mcp==2.3.0**, og **PyJWT==2.15.1**.
Du trenger en betrodd utsteder som kan utstede et tilgangstoken for denne lokale ressursen.
Se
[JWT-labøvelsen](../../code/jwt-lab/python/README.md).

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
Angi `OAUTH_ISSUER`, `OAUTH_JWKS_URL`, og `MCP_RESOURCE` for den betrodde
autorisasjonsserveren og det lokale endepunktet. Ressursen må være
`http://127.0.0.1:8000/mcp` for denne startkommandoen.
Hent et tilgangstoken med denne ressursen/målgruppe og nøyaktige omfang
`Admin.Write`; angi `MCP_ACCESS_TOKEN`. Bekreftelsesprogrammet krever `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, og en streng med omfang atskilt med mellomrom `scope` .
Sørg for at utstederkonfigurasjonen samsvarer med tokenets nøyaktige utsteder-URL.
Bruk HTTPS for utstederen og JWKS utenfor lokal utvikling.

```powershell
python server.py
```

Kjør dette i en annen terminal med det samme miljøet `python client.py`.
Resultatet inneholder gjeldende klokkeslett med et `+00:00` UTC-avvik.
Aldri sjekk inn `.env`. `util.py` bekrefter tokener; det genererer ikke lenger
tokener eller skriver legitimasjon til `.env`.

## Dette lærer og bekrefter du

Serveren validerer RS256-signaturer via den konfigurerte JWKS-URL-en,
utsteder, målgruppe, utløpstid, identitetskrav og nøyaktig samsvar med omfanget.
SDK-en `AuthSettings(validate_token_resource=True)` legger til ressursbinding.
SDK-en tilbyr beskyttede ressursmetadata og 401-utfordringer i henhold til RFC 9728;
RFC 8707 binder utstedte tokener til denne ressursen.
Serveren videresender ikke tilgangstokener til en annen tjeneste.

Det [grunnleggende trinnet](../../code/basic/python/README.md) bruker den samme bekreftelsesmekanismen, men
krever `mcp:read`; dette trinnet viser en annen autorisasjonspolicy.
JWT [labøvelsen](../../code/jwt-lab/python/README.md) forklarer signaturer, ikke
OAuth-utstedelse. Ingen av trinnene erstatter en ekte autorisasjonsserver.

Kjør de [delte Python-testene](../../../tests/python/README.md) fra
rotkatalogen i depotet. De bruker en ekte HTTP-lytter og en testbasert JWKS
utsteder, ugyldige bearer-headere, ugyldige signaturer, utsteder/målgruppe/utløpstid
feil, kontroller av nøyaktig omfang, metadata, UTC-tidsstempler og Host/Origin-kontroller.
Disse frakoblede testene bekrefter ikke integrasjon med eksterne utstedere eller interaktiv
innlogging/PKCE; dette krever en separat konfigurert autorisasjonsserver.

Kildemønster: [offisiell SDK-autorisasjon](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Test forståelsen din

Utsteder denne serveren tokener? Nei. Den validerer tilgangstokener fra en konfigurert
autorisasjonsserver.

## Feilsøking

Hvis klienten ikke kan koble til, må du kontrollere at serveren kjører på port 8000.
Ved 401 eller 403 må du kontrollere at tokenets utsteder, målgruppe, utløpstid og
`Admin.Write` omfang samsvarer med innstillingene. Ikke del tokenet eller logger som inneholder
det.

## Sammendrag

Serveren validerer tokener utstedt av en utsteder og håndhever det påkrevde omfanget.

## Hva nå?

Fortsett til [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->