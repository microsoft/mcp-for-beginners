# Lär dig om signerade JWT-anspråk

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Signera och verifiera en lokal övningstoken utan att starta en MCP-server.

## Vad du kommer att lära dig

Identifiera vanliga JWT-anspråk och förklara vad en signatur verifierar.

## Förkunskaper

Använd CPython **3.13.17** och **PyJWT[crypto]==2.15.1**.
De omgivande MCP-exemplen använder **mcp==2.3.0**; det här förkunskapslabbet tillhandahåller inte
en MCP-slutpunkt.

## Konfigurera och kör

Från den här katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

På macOS eller Linux aktiverar du med `source .venv/bin/activate`.
Programmet genererar en tillfällig RSA-nyckel, signerar en RS256-JWT som gäller i fem minuter,
och verifierar signaturen, utfärdaren, målgruppen och utgångstiden innan anspråken skrivs ut.
Nyckeln och tokenen skrivs inte till disk.

Utdata är en Python-dictionary som innehåller `iss` (utfärdare), `aud` (avsedd
målgrupp), `sub` (subjekt), `client_id`, `scope`, `iat` (utfärdandetid), och
`exp` (utgångstid). Tiderna ändras vid varje körning.

## Vad du lär dig

JSON Web Tokens (JWT:er) innehåller anspråk: påståenden som exempelvis vem som utfärdade en token och
vem den är avsedd för. RS256 är en signaturalgoritm som använder en privat nyckel
för att signera och en offentlig nyckel för att verifiera. JWKS är en publicerad uppsättning offentliga nycklar som
en verifierare kan använda för att kontrollera signaturer.

JWT-signering demonstrerar integritet, inte en OAuth-inloggning eller en auktoriserings
server. Nyckeln som exemplet genererar är bara för inlärning; använd inte det här labbet
för att utfärda token för den skyddade servern.
Den [grundläggande MCP-servern](../../basic/python/README.md) litar i stället på en
extern utfärdares JWKS och kräver en åtkomsttoken som är bunden till en resurs.

Kör de [delade Python-testerna](../../../../tests/python/README.md) från
kodförrådets rotkatalog för labbet och fall med verifieringsfel i riktig HTTP.
Interaktiv inloggning och PKCE är inte implementerade i det här labbet.

Referens: [PyJWT-användning](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Felsökning

Om Python inte kan importera `jwt` eller `cryptography`aktiverar du den virtuella miljön
och kör om `python -m pip install -r requirements.txt` från den här katalogen.

## Kontrollera din förståelse

Implementerar signering av en JWT OAuth-inloggning? Nej. Signering demonstrerar integritet;
inloggning och auktorisering kräver ytterligare mekanismer.

## Sammanfattning

En JWT-signatur skyddar anspråk mot obemärkt ändring; den
implementerar inte inloggning.

## Nästa steg

Fortsätt med den [grundläggande MCP-servern](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->