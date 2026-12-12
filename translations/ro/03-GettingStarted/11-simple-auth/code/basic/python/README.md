# Protejarea unui endpoint MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Conectează un client MCP local la un server protejat de un token furnizat de un emitent.

## Ce vei învăța

Configurează verificarea tokenurilor și distinge autentificarea de emiterea tokenurilor.

## Condiții preliminare

Folosește CPython **3.13.17**, **mcp==2.3.0**, și **PyJWT==2.15.1**.
Ai nevoie de un emitent de încredere care să poată emite un token de acces pentru această resursă locală.
Pentru terminologia JWT, RS256 și JWKS, consultă [laboratorul JWT](../../jwt-lab/python/README.md).

## Configurarea și rularea

Din acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Pe macOS sau Linux, folosește `source .venv/bin/activate` și
`[ -e .env ] || cp .env.example .env`. Pasul de copiere păstrează un fișier
`.env` existent.
Setează `OAUTH_ISSUER` și `OAUTH_JWKS_URL` la emitentul tău de încredere și la URL-ul setului său de chei
publice, apoi setează
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Obține de la emitentul respectiv un token de acces RS256 cu audiența/resursă egală
cu `MCP_RESOURCE` și domeniul de aplicare exact `mcp:read`. Pune-l în `MCP_ACCESS_TOKEN`.
Folosește HTTPS pentru emitent și JWKS în afara dezvoltării locale.

```powershell
python server.py
```

Rulează `python client.py` într-un al doilea terminal, folosind același mediu.
Clientul descoperă serverul modern și apelează `get_time`, care returnează
un marcaj temporal UTC. Nu comite niciodată `.env` și nu folosi o cheie API a furnizorului drept token de acces
MCP.

## Ce înveți

elementele SDK-ului oficial `TokenVerifier` și `AuthSettings` impun autentificarea,
domeniile de aplicare exacte și legarea la resursă. Această etapă folosește elementul comun
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), care verifică semnăturile RS256 în raport cu JWKS, emitentul, audiența, revendicările de identitate obligatorii și
expirarea. Etapa soluției impune
în loc de `Admin.Write` . Nu mai există niciun token fix sau niciun middleware personalizat pentru analizarea antetelor. `mcp:read`.
SDK-ul publică

RFC 9728 `/.well-known/oauth-protected-resource/mcp` (Apelurile neautentificate primesc răspunsul 401 cu).
și un indicator către metadate `WWW-Authenticate` . Tokenurile valide fără domeniul de aplicare necesar primesc răspunsul 403.
Solicitarea unui token pentru resursa exactă respectă RFC 8707.
Acest exemplu folosește un token existent; nu demonstrează autentificarea interactivă,
consimțământul sau PKCE.
Rulează

testele Python comune [din directorul-rădăcină al](../../../../tests/python/README.md) depozitului. Acestea folosesc un emitent JWKS local, destinat exclusiv testării, cu semnături RSA reale,
nu un verificator de ocolire. Integrarea cu un emitent extern necesită
acreditări și un emitent de încredere.
Model sursă:

autorizarea SDK-ului oficial [Verifică-ți înțelegerea](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Acest exemplu emite tokenuri de acces? Nu. Validează tokenuri de la un emitent de încredere.

emitent.
Depanare

## Dacă clientul nu se poate conecta, verifică dacă serverul rulează pe portul 8000.

În cazul unui răspuns 401 sau 403, confirmă că emitentul, audiența, expirarea și
domeniul de aplicare al tokenului corespund setărilor. Nu partaja tokenul sau jurnalele care îl conțin. `mcp:read`
Rezumat

## Serverul validează un token furnizat de emitent înainte de a procesa solicitarea.

Ce urmează

## Continuă cu

soluția de autentificare [soluția de autentificare](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->