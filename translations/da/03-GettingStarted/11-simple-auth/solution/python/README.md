# Verificér OAuth-adgangstokens med afgrænsede scopes

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kør en lokal MCP-server, der accepterer tokens med afgrænsede scopes fra en betroet udsteder.

## Det lærer du

Verificér et tokens signatur og claims, og kræv et bestemt scope.

## Forudsætninger

Brug CPython **3.13.17**, **mcp==2.3.0**, og **PyJWT==2.15.1**.
Du skal bruge en betroet udsteder, der kan udstede et adgangstoken til denne lokale ressource.
Se
[JWT-laboratoriet](../../code/jwt-lab/python/README.md).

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
Angiv `OAUTH_ISSUER`, `OAUTH_JWKS_URL`, og `MCP_RESOURCE` for din betroede
autorisationsserver og lokale endepunkt. Ressourcen skal være
`http://127.0.0.1:8000/mcp` for denne startkommando.
Hent et adgangstoken med denne ressource/målgruppe og det nøjagtige scope
`Admin.Write`; angiv `MCP_ACCESS_TOKEN`. Verifikatoren kræver `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, og en mellemrumsepareret `scope` streng.
Sørg for, at udstederkonfigurationen stemmer overens med tokenets nøjagtige udsteder-URL.
Brug HTTPS til udstederen og JWKS uden for lokal udvikling.

```powershell
python server.py
```

Kør dette i en anden terminal med det samme miljø `python client.py`.
Resultatet indeholder det aktuelle tidspunkt med en `+00:00` UTC-forskydning.
Indsend aldrig `.env`. `util.py` verificerer tokens; den genererer ikke længere
tokens eller skriver legitimationsoplysninger til `.env`.

## Det, du lærer og verificerer

Serveren validerer RS256-signaturer via den konfigurerede JWKS-URL,
udsteder, målgruppe, udløbstid, identitetsclaims og præcist scope-medlemskab.
SDK'et `AuthSettings(validate_token_resource=True)` tilføjer ressourcebinding.
SDK'et leverer metadata for beskyttede ressourcer i henhold til RFC 9728 og 401-udfordringer;
RFC 8707 binder udstedte tokens til denne ressource.
Serveren videresender ikke adgangstokens til en anden tjeneste.

Det [grundlæggende trin](../../code/basic/python/README.md) bruger samme verifikator, men
kræver `mcp:read`; dette trin demonstrerer en anden autorisationspolitik.
Det [JWT-laboratorium](../../code/jwt-lab/python/README.md) forklarer signaturer, ikke
OAuth-udstedelse. Ingen af trinnene erstatter en rigtig autorisationsserver.

Kør de [fælles Python-tests](../../../tests/python/README.md) fra
roden af repositoriet. De afprøver en rigtig HTTP-lytter og en testbaseret JWKS-
udsteder, fejlformaterede bearer-headere, ugyldige signaturer, udsteder-/målgruppe-/udløbstids-
fejl, kontroller af præcist scope, metadata, UTC-tidsstempler samt Host-/og Origin-kontroller.
Disse offline-tests dokumenterer ikke integration med en ekstern udsteder eller interaktivt
login/PKCE; det kræver en separat konfigureret autorisationsserver.

Kildemønster: [officiel SDK-autorisering](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Tjek din forståelse

Udsteder denne server tokens? Nej. Den validerer adgangstokens fra en konfigureret
autorisationsserver.

## Fejlfinding

Hvis klienten ikke kan oprette forbindelse, skal du kontrollere, at serveren kører på port 8000.
Ved en 401- eller 403-fejl skal du kontrollere tokenets udsteder, målgruppe, udløbstid og
`Admin.Write` at scopet stemmer overens med indstillingerne. Del ikke tokenet eller logfiler, der indeholder
det.

## Opsummering

Serveren validerer tokens fra udstederen og håndhæver det krævede scope.

## Næste trin

Fortsæt til [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->