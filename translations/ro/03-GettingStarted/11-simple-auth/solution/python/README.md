# Verificați tokenurile de acces OAuth cu domeniu de aplicare

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rulați un server MCP local care acceptă tokenuri cu domeniu de aplicare de la un emitent de încredere.

## Ce veți învăța

Să verificați semnătura și revendicările unui token și să impuneți un anumit domeniu de aplicare.

## Cerințe preliminare

Folosiți CPython **3.13.17**, **mcp==2.3.0**, și **PyJWT==2.15.1**.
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

Pe macOS sau Linux, folosiți `source .venv/bin/activate` și
`[ -e .env ] || cp .env.example .env`. Pasul de copiere păstrează un fișier
`.env` existent.
Setați `OAUTH_ISSUER`, `OAUTH_JWKS_URL`, iar `MCP_RESOURCE` pentru serverul de autorizare de încredere
și punctul final local. Resursa trebuie să fie
`http://127.0.0.1:8000/mcp` pentru această comandă de lansare.
Obțineți un token de acces cu acea resursă/ca audiență și cu domeniul exact de aplicare
`Admin.Write`; setați `MCP_ACCESS_TOKEN`. Verificatorul impune `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, iar un șir de `scope` domenii de aplicare separate prin spații.
Păstrați configurația emitentului în concordanță cu URL-ul exact al emitentului din token.
Folosiți HTTPS pentru emitent și JWKS în afara dezvoltării locale.

```powershell
python server.py
```

Într-un alt terminal cu același mediu, rulați `python client.py`.
Rezultatul conține ora curentă cu un decalaj `+00:00` UTC.
Nu includeți niciodată în commit `.env`. `util.py` verifică tokenurile; nu le mai generează
și nu mai scrie acreditări în `.env`.

## Ce veți învăța și verifica

Serverul validează semnăturile RS256 prin URL-ul JWKS configurat,
emitentul, audiența, expirarea, revendicările de identitate și apartenența exactă la domeniul de aplicare.
SDK-ul `AuthSettings(validate_token_resource=True)` adaugă legarea la resursă.
SDK-ul furnizează metadate pentru resurse protejate conform RFC 9728 și provocări 401;
RFC 8707 leagă tokenurile emise de această resursă.
Serverul nu transmite tokenurile de acces către alt serviciu.

Etapa [de bază](../../code/basic/python/README.md) folosește același verificator, dar
impune `mcp:read`; această etapă demonstrează o altă politică de autorizare.
Laboratorul [JWT](../../code/jwt-lab/python/README.md) explică semnăturile, nu
emiterea OAuth. Niciuna dintre etape nu înlocuiește un server de autorizare real.

Rulați [testele Python comune](../../../tests/python/README.md) din
rădăcina depozitului. Acestea exercită un ascultător HTTP real și un emitent JWKS
folosit doar pentru teste, antete bearer malformate, semnături nevalide, emitentul/audiența/expirarea
eșecuri, verificări exacte ale domeniului de aplicare, metadate, marcaje temporale UTC și verificări ale antetelor Host/și Origin.
Aceste teste offline nu demonstrează integrarea cu un emitent extern sau autentificarea interactivă;
autentificarea/PKCE; acestea necesită un server de autorizare configurat separat.

Model de implementare: [autorizarea din SDK-ul oficial](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Verificați-vă înțelegerea

Emite acest server tokenuri? Nu. Validează tokenuri de acces de la un server de autorizare
configurat.

## Depanare

Dacă clientul nu se poate conecta, verificați dacă serverul rulează pe portul 8000.
Pentru un răspuns 401 sau 403, confirmați emitentul, audiența, expirarea și faptul că
`Admin.Write` domeniul de aplicare corespunde setărilor. Nu partajați tokenul sau jurnalele care îl conțin
—

## Rezumat

Serverul validează tokenurile furnizate de emitent și impune domeniul de aplicare necesar.

## Ce urmează

Continuați cu [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->