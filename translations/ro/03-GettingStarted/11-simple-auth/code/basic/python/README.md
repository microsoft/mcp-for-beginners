# Protejarea unui endpoint MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Conectați un client MCP local la un server protejat de un token furnizat de un emitent.

## Ce veți învăța

Configurați verificarea tokenurilor și diferențiați autentificarea de emiterea tokenurilor.

## Cerințe preliminare

Folosiți CPython **3.13.17**, **mcp==2.3.0**, și **PyJWT==2.15.1**.
Aveți nevoie de un emitent de încredere care poate emite un token de acces pentru această resursă locală.
Pentru terminologia JWT, RS256 și JWKS, consultați [laboratorul JWT](../../jwt-lab/python/README.md).

## Configurare și rulare

Din acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Pe macOS sau Linux, folosiți `source .venv/bin/activate` și
`[ -e .env ] || cp .env.example .env`. Pasul de copiere păstrează
`.env` ca fișier existent.
Setați `OAUTH_ISSUER` și `OAUTH_JWKS_URL` la emitentul de încredere și la URL-ul setului său de chei publice
și setați
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Obțineți de la acel emitent un token de acces RS256 cu audiența/resursa egală
cu `MCP_RESOURCE` și domeniul de aplicare exact `mcp:read`. Puneți-l în `MCP_ACCESS_TOKEN`.
Folosiți HTTPS pentru emitent și JWKS în afara dezvoltării locale.

```powershell
python server.py
```

Rulați `python client.py` într-un al doilea terminal, folosind același mediu.
Clientul descoperă serverul modern și apelează `get_time`, care returnează
un marcaj temporal UTC cu fus orar. Nu trimiteți niciodată în depozit `.env` și nu folosiți o cheie API a unui furnizor drept token de acces
MCP.

## Ce veți învăța

SDK-ul oficial și metodele sale `TokenVerifier` și `AuthSettings` impun autentificarea,
domeniile de aplicare exacte și asocierea resursei. Această etapă folosește elementul comun
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), care verifică semnăturile RS256
împotriva JWKS, emitentului, audienței, revendicărilor de identitate obligatorii și
expirării. Etapa soluției necesită `Admin.Write` în loc de `mcp:read`.
Nu rămân tokenuri fixe sau middleware personalizat pentru analizarea antetelor.

SDK-ul publică `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Apelurile neautentificate primesc răspunsul 401 cu `WWW-Authenticate` și un indicator către metadate.
Tokenurile valide fără domeniul de aplicare obligatoriu primesc răspunsul 403.
Solicitarea unui token pentru resursa exactă respectă RFC 8707.
Acest exemplu folosește un token existent; nu demonstrează autentificarea interactivă,
consimțământul sau PKCE.

Rulați [testele Python comune](../../../../tests/python/README.md) din
rădăcina depozitului. Acestea folosesc un emitent JWKS local, doar pentru teste, cu semnături RSA reale,
nu un verificator care ocolește verificările. Integrarea cu un emitent extern necesită
acreditări și un emitent de încredere.

Model de referință: [autorizarea din SDK-ul oficial](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Verificați-vă înțelegerea

Emite acest exemplu tokenuri de acces? Nu. Validează tokenuri de la un emitent de încredere,
un emitent.

## Depanare

Dacă clientul nu se poate conecta, verificați dacă serverul rulează pe portul 8000.
Pentru un răspuns 401 sau 403, confirmați că emitentul, audiența și expirarea tokenului, precum și `mcp:read`
domeniul de aplicare corespund setărilor. Nu partajați tokenul sau jurnalele care îl conțin.

## Rezumat

Serverul validează un token furnizat de un emitent înainte de a procesa solicitarea.

## Ce urmează

Continuați cu [soluția de autentificare](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->