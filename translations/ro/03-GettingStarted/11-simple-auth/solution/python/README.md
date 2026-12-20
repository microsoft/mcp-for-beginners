# Verificați tokenurile de acces OAuth cu scope limitat

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rulați un server MCP local care acceptă tokenuri cu scope limitat de la un emitent de încredere.

## Ce veți învăța

Verificați semnătura și revendicările unui token și impuneți un anumit scope.

## Cerințe preliminare

Utilizați CPython **3.13.17**, **mcp==2.3.0**, și **PyJWT==2.15.1**.
Aveți nevoie de un emitent de încredere care să poată emite un token de acces pentru această resursă locală.
Pentru terminologia JWT, RS256 și JWKS, consultați
[laboratorul JWT](../../code/jwt-lab/python/README.md).

## Configurare și rulare

Din acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Pe macOS sau Linux, utilizați `source .venv/bin/activate` și
`[ -e .env ] || cp .env.example .env`. Pasul de copiere păstrează un fișier
`.env` existent.
Setați `OAUTH_ISSUER`, `OAUTH_JWKS_URL`, iar `MCP_RESOURCE` pentru serverul dvs. de autorizare de încredere
și punctul final local. Resursa trebuie să fie
`http://127.0.0.1:8000/mcp` pentru această comandă de lansare.
Obțineți un token de acces cu acea resursă/ca audiență și cu scope-ul exact
`Admin.Write`; setați `MCP_ACCESS_TOKEN`. Verificatorul impune `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, precum și un șir delimitat prin spații `scope` .
Păstrați configurația emitentului în concordanță cu URL-ul exact al emitentului din token.
Utilizați HTTPS pentru emitent și JWKS în afara dezvoltării locale.

```powershell
python server.py
```

Rulați comanda într-un alt terminal, cu același mediu `python client.py`.
Rezultatul include ora curentă cu un decalaj `+00:00` UTC.
Nu faceți niciodată commit la `.env`. `util.py` verifică tokenuri; nu mai generează
tokenuri și nu mai scrie acreditări în `.env`.

## Ce învățați și verificați

Serverul validează semnăturile RS256 prin URL-ul JWKS configurat,
emitentul, audiența, expirarea, revendicările privind identitatea și apartenența exactă la scope.
SDK-ul `AuthSettings(validate_token_resource=True)` adaugă asocierea resursei.
SDK-ul furnizează metadate pentru resurse protejate conform RFC 9728 și provocări 401;
RFC 8707 asociază tokenurile emise cu această resursă.
Serverul nu transmite tokenurile de acces către un alt serviciu.

Etapa de [bază](../../code/basic/python/README.md) utilizează același verificator, dar
impune `mcp:read`; această etapă demonstrează o politică de autorizare diferită.
Laboratorul [JWT](../../code/jwt-lab/python/README.md) explică semnăturile, nu emiterea
OAuth. Niciuna dintre etape nu înlocuiește un server de autorizare real.

Rulați [testele Python comune](../../../tests/python/README.md) din rădăcina
repozitoriului. Acestea testează un ascultător HTTP real și un emitent JWKS destinat exclusiv testării,
antete bearer malformate, semnături nevalide, emitentul,/audiența,/expirarea,
erorile, verificările de scope exact, metadatele, marcajele temporale UTC și verificările Host/și Origin.
Aceste teste offline nu validează integrarea cu un emitent extern sau autentificarea interactivă
și nici autentificarea/PKCE; acestea necesită un server de autorizare configurat separat.

Model de implementare: [autorizarea oficială a SDK-ului](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Verificați-vă înțelegerea

Emite acest server tokenuri? Nu. El validează tokenurile de acces de la un server de autorizare
configurat.

## Depanare

Dacă clientul nu se poate conecta, verificați dacă serverul rulează pe portul 8000.
Pentru un răspuns 401 sau 403, confirmați emitentul, audiența, expirarea și
`Admin.Write` dacă scope-ul corespunde setărilor. Nu distribuiți tokenul sau jurnalele care îl conțin
.

## Rezumat

Serverul validează tokenurile furnizate de emitent și impune scope-ul necesar.

## Ce urmează

Continuați cu [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->