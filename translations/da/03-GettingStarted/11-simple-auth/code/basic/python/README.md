# Beskyt et MCP-slutpunkt

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Forbind en lokal MCP-klient til en server, der er beskyttet af et token udstedt af en udsteder.

## Det lærer du

Konfigurer tokenverifikation, og skeln mellem autentificering og tokenudstedelse.

## Forudsætninger

Brug CPython **3.13.17**, **mcp==2.3.0**, og **PyJWT==2.15.1**.
Du skal bruge en betroet udsteder, der kan udstede et adgangstoken til denne lokale ressource.
Se [JWT-laboratoriet](../../jwt-lab/python/README.md).

## Konfigurer og kør

Fra denne mappe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

På macOS eller Linux skal du bruge `source .venv/bin/activate` og
`[ -e .env ] || cp .env.example .env`. Kopieringstrinnet bevarer en eksisterende
`.env` fil.
Angiv `OAUTH_ISSUER` og `OAUTH_JWKS_URL` til din betroede udsteder og dens offentlige
sæt-URL, og angiv
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Hent et RS256-adgangstoken fra denne udsteder med audience/resource lig
til `MCP_RESOURCE` og det præcise scope `mcp:read`. Gem det i `MCP_ACCESS_TOKEN`.
Brug HTTPS til udstederen og JWKS uden for lokal udvikling.

```powershell
python server.py
```

Kør `python client.py` i en anden terminal med det samme miljø.
Klienten finder den moderne server og kalder `get_time`, som returnerer
et tidsstempel med tidszone i UTC. Commit aldrig `.env` eller brug en API-nøgle fra en udbyder som et
MCP-adgangstoken.

## Det lærer du

Det officielle SDK's `TokenVerifier` og `AuthSettings` håndhæver autentificering,
præcise scopes og ressourcebinding. Dette trin bruger den fælles
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), som kontrollerer RS256
signaturer mod JWKS, udsteder, audience, påkrævede identitetskrav og
udløb. Løsningsdelen kræver `Admin.Write` i stedet for `mcp:read`.
Der er ikke længere noget fast token eller specialtilpasset middleware til parsing af headere.

SDK'et offentliggør `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Uautentificerede kald får 401 med `WWW-Authenticate` og en metadata-
reference. Gyldige tokens uden det påkrævede scope får 403.
At anmode om et token til den præcise ressource følger RFC 8707.
Dette eksempel bruger et eksisterende token; det demonstrerer ikke interaktivt
login, samtykke eller PKCE.

Kør de [fælles Python-tests](../../../../tests/python/README.md) fra
arkivets rodmappe. De bruger en lokal JWKS-udsteder, der kun er til test, med ægte RSA-
signaturer, ikke en verifikator, der omgår kontrollen. Integration med en ekstern udsteder kræver
legitimationsoplysninger og en betroet udsteder.

Kildemønster: [officiel SDK-autorisation](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Tjek din forståelse

Udsteder dette eksempel adgangstokens? Nej. Det validerer tokens fra en betroet
udsteder.

## Fejlfinding

Hvis klienten ikke kan oprette forbindelse, skal du kontrollere, at serveren kører på port 8000.
Ved en 401- eller 403-fejl skal du kontrollere, at tokenets udsteder, audience, udløbstidspunkt og `mcp:read`
scope stemmer overens med indstillingerne. Del ikke tokenet eller logfiler, der indeholder det.

## Opsummering

Serveren validerer et token udstedt af en udsteder, før den behandler anmodningen.

## Hvad er det næste?

Fortsæt med [autentificeringsløsningen](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->