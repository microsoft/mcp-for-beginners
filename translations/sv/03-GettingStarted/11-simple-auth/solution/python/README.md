# Verifiera OAuth-åtkomsttoken med begränsade behörigheter

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kör en lokal MCP-server som accepterar token med begränsade behörigheter från en betrodd utfärdare.

## Vad du kommer att lära dig

Verifiera en tokens signatur och anspråk och kräv ett visst scope.

## Förkunskaper

Använd CPython **3.13.17**, **mcp==2.3.0**, och **PyJWT==2.15.1**.
Du behöver en betrodd utfärdare som kan utfärda en åtkomsttoken för den här lokala resursen.
För terminologin JWT, RS256 och JWKS, se
[JWT-labben](../../code/jwt-lab/python/README.md).

## Konfigurera och kör

Från den här katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

På macOS eller Linux använder du `source .venv/bin/activate` och
`[ -e .env ] || cp .env.example .env`. Kopieringssteget bevarar en befintlig
`.env` fil.
Ange `OAUTH_ISSUER`, `OAUTH_JWKS_URL`, och `MCP_RESOURCE` för din betrodda
auktoriseringsserver och lokala slutpunkt. Resursen måste vara
`http://127.0.0.1:8000/mcp` för det här startkommandot.
Hämta en åtkomsttoken med den resursens/målgrupp och exakta scope
`Admin.Write`; ange `MCP_ACCESS_TOKEN`. Verifieraren kräver `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, och en blankstegsavgränsad `scope` sträng.
Håll utfärdarkonfigurationen konsekvent med tokenens exakta utfärdar-URL.
Använd HTTPS för utfärdaren och JWKS utanför lokal utveckling.

```powershell
python server.py
```

I en annan terminal med samma miljö kör du `python client.py`.
Resultatet innehåller aktuell tid med en `+00:00` UTC-offset.
Checka aldrig in `.env`. `util.py` verifierar token; den genererar inte längre
token eller skriver autentiseringsuppgifter till `.env`.

## Vad du lär dig och verifierar

Servern validerar RS256-signaturer via den konfigurerade JWKS-URL:en,
utfärdare, målgrupp, utgångstid, identitetsanspråk och exakt scope-tillhörighet.
SDK `AuthSettings(validate_token_resource=True)` lägger till resursbindning.
SDK:n tillhandahåller metadata för skyddade resurser enligt RFC 9728 och 401-utmaningar;
RFC 8707 binder utfärdade token till den här resursen.
Servern vidarebefordrar inte åtkomsttoken till någon annan tjänst.

Den [grundläggande nivån](../../code/basic/python/README.md) använder samma verifierare men
kräver `mcp:read`; den här nivån demonstrerar en annan auktoriseringspolicy.
JWT-labben [JWT-labben](../../code/jwt-lab/python/README.md) förklarar signaturer, inte
OAuth-utfärdande. Ingen av nivåerna ersätter en riktig auktoriseringsserver.

Kör de [delade Python-testerna](../../../tests/python/README.md) från
repositoryts rot. De testar en riktig HTTP-lyssnare och en test-JWKS-
utfärdare, felaktigt formaterade bearer-rubriker, ogiltiga signaturer, fel för utfärdare,/målgrupps-/och utgångstids-
kontroller, exakt-scope-kontroller, metadata, UTC-tidsstämplar samt Host-/och Origin-kontroller.
Dessa offline-tester verifierar inte integration med externa utfärdare eller interaktiv
inloggning/med PKCE; det kräver en separat konfigurerad auktoriseringsserver.

Källmönster: [officiell SDK-auktorisering](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Kontrollera din förståelse

Utfärdar den här servern token? Nej. Den validerar åtkomsttoken från en konfigurerad
auktoriseringsserver.

## Felsökning

Om klienten inte kan ansluta kontrollerar du att servern körs på port 8000.
Vid 401 eller 403 kontrollerar du tokenens utfärdare, målgrupp, utgångstid och
`Admin.Write` att scope stämmer överens med inställningarna. Dela inte token eller loggar som innehåller
den.

## Sammanfattning

Servern validerar token från utfärdaren och tillämpar det obligatoriska scopet.

## Nästa steg

Fortsätt till [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->