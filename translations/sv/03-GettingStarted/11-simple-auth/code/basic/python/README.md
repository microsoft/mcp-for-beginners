# Skydda en MCP-slutpunkt

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Anslut en lokal MCP-klient till en server som skyddas av en token från en utfärdare.

## Vad du lär dig

Konfigurera tokenverifiering och skilj autentisering från utfärdande av token.

## Förkunskaper

Använd CPython **3.13.17**, **mcp==2.3.0**, och **PyJWT==2.15.1**.
Du behöver en betrodd utfärdare som kan utfärda en åtkomsttoken för den här lokala resursen.
För terminologin JWT, RS256 och JWKS, se [JWT-laborationen](../../jwt-lab/python/README.md).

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
Ange `OAUTH_ISSUER` och `OAUTH_JWKS_URL` till din betrodda utfärdare och dess offentliga
URL för nyckeluppsättningen, och ange
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Hämta en RS256-åtkomsttoken från den utfärdaren med målgruppen/resurs lika med
till `MCP_RESOURCE` och exakt scope `mcp:read`. Lägg den i `MCP_ACCESS_TOKEN`.
Använd HTTPS för utfärdaren och JWKS utanför lokal utveckling.

```powershell
python server.py
```

Kör `python client.py` i en andra terminal med samma miljö.
Klienten identifierar den moderna servern och anropar `get_time`, som returnerar
en tidszonsmedveten UTC-tidsstämpel. Check `.env` eller använd en API-nyckel från en leverantör som en
MCP-åtkomsttoken.

## Vad du lär dig

SDK:ns officiella `TokenVerifier` och `AuthSettings` framtvingar autentisering,
exakta scopes och resursbindning. Det här steget använder den delade
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), som kontrollerar RS256
signaturer mot JWKS, utfärdare, målgrupp, obligatoriska identitetsanspråk och
giltighetstid. Lösningssteget kräver `Admin.Write` i stället för `mcp:read`.
Ingen fast token eller anpassad middleware för headerparsning finns kvar.

SDK:n publicerar `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Oautentiserade anrop får 401 med `WWW-Authenticate` och en metadata-
hänvisning. Giltiga tokens utan det obligatoriska scopet får 403.
Att begära en token för exakt resurs följer RFC 8707.
Det här exemplet använder en befintlig token; det demonstrerar inte interaktiv
inloggning, samtycke eller PKCE.

Kör [de delade Python-testerna](../../../../tests/python/README.md) från
repositoryts rot. De använder en lokal testutfärdare med endast JWKS och riktiga RSA-
signaturer, inte en verifierare som kringgår kontrollerna. Integration med extern utfärdare kräver
autentiseringsuppgifter och en betrodd utfärdare.

Källmönster: [auktorisering i den officiella SDK:n](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Kontrollera din förståelse

Utfärdar det här exemplet åtkomsttoken? Nej. Det validerar token från en betrodd
utfärdare.

## Felsökning

Om klienten inte kan ansluta kontrollerar du att servern körs på port 8000.
Vid 401 eller 403 kontrollerar du att tokenens utfärdare, målgrupp, giltighetstid och `mcp:read`
scope matchar inställningarna. Dela inte tokenen eller loggar som innehåller den.

## Sammanfattning

Servern validerar en token från en utfärdare innan den hanterar begäran.

## Nästa steg

Fortsätt med [autentiseringslösningen](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->