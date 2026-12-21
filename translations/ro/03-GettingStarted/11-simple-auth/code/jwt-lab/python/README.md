# Aflați despre revendicările JWT semnate

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Semnați și verificați un token didactic local fără a porni un server MCP.

## Ce veți învăța

Identificați revendicările JWT obișnuite și explicați ce verifică o semnătură.

## Cerințe preliminare

Folosiți CPython **3.13.17** și **PyJWT[crypto]==2.15.1**.
Exemplele MCP din jur folosesc **mcp==2.3.0**; acest laborator introductiv nu
furnizează un endpoint MCP.

## Configurare și rulare

Din acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

Pe macOS sau Linux, activați mediul cu `source .venv/bin/activate`.
Programul generează o cheie RSA efemeră, semnează un JWT RS256 valabil cinci minute
și verifică semnătura, emitentul, publicul și expirarea înainte de a afișa revendicările.
Cheia și tokenul nu sunt scrise pe disc.

Rezultatul este un dicționar Python care conține `iss` (emitent), `aud` (destinat
public), `sub` (subiect), `client_id`, `scope`, `iat` (momentul emiterii), și
`exp` (expirarea). Orele se schimbă la fiecare rulare.

## Ce veți învăța

Tokenurile web JSON (JWT-urile) conțin revendicări: afirmații precum cine a emis un token și
cui îi este destinat. RS256 este un algoritm de semnătură care folosește o cheie privată
pentru semnare și una publică pentru verificare. JWKS este un set publicat de chei publice pe care
un verificator îl poate folosi pentru a verifica semnăturile.

Semnarea JWT demonstrează integritatea, nu autentificarea OAuth sau un server de autorizare.
Cheia generată în exemplu este doar pentru învățare; nu folosiți acest laborator
pentru a genera tokenuri pentru serverul protejat.
Serverul [MCP de bază](../../basic/python/README.md) are în schimb încredere în
JWKS-ul unui emitent extern și necesită un token de acces legat de o resursă.

Rulați [testele Python comune](../../../../tests/python/README.md) din rădăcina
depozitului pentru laborator și pentru cazurile de eșec ale verificatorului HTTP real.
Autentificarea interactivă și PKCE nu sunt implementate în acest laborator.

Referință: [Utilizarea PyJWT](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Depanare

Dacă Python nu poate importa `jwt` sau `cryptography`, activați mediul virtual
și rulați din nou `python -m pip install -r requirements.txt` din acest director.

## Verificați-vă înțelegerea

Semnarea unui JWT implementează autentificarea OAuth? Nu. Semnarea demonstrează integritatea;
autentificarea și autorizarea necesită mecanisme suplimentare.

## Rezumat

Semnătura unui JWT protejează revendicările împotriva modificărilor nedetectate; nu
implementează autentificarea.

## Ce urmează

Continuați cu [serverul MCP de bază](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->