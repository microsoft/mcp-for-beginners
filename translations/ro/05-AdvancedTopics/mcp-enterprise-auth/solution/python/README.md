# Autentificare Enterprise în Python

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rulați delegarea utilizatorilor, extensia pentru acreditările clientului și Enterprise-Managed
Authorization împotriva unui IdP local, a unui server local de autorizare MCP și a două
servere MCP locale. Citiți mai întâi [prezentarea lecției](../../README.md) .

> [!CAUTION]
> Acestea sunt exemple didactice, nu cod de producție. Semnează tokenuri cu
> chei ES256 de unică folosință, generate în memorie, folosesc un ceas fix și redirecționează
> solicitările „HTTP” prin apeluri de funcții. Nu publică un JWKS, nu rotesc
> cheile, nu stochează secretele în siguranță și nu deschid un socket. În implementările reale, folosiți furnizorul de identitate și
> suportul OAuth din SDK-ul MCP.

## Cerințe preliminare și configurare

Folosiți Python 3.13.17. În acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pe macOS/Linux, activați cu `source .venv/bin/activate` în schimb.
Singura versiune fixată este MCP SDK 2.3.0. Se instalează și PyJWT și `cryptography`, care
sunt folosite de exemple pentru a semna tokenuri. Pentru a rula testele cu pytest, instalați și
`"pytest>=9.2.0,<10"`. Funcționează și runnerul `unittest` din biblioteca standard.

## Rulare

```powershell
python -W error demo.py
```

Demonstrația rulează opt scenarii și afișează un singur raport JSON. Raportul nu
conține niciodată un token. Comparați-l cu
[rezultatul așteptat](../../README.md#expected-output).

Pentru a regenera transcrierile HTTP din `../../transcripts`, rulați:

```powershell
python -W error demo.py --write-transcripts
```

Un test compară transcrierile comise cu rezultatul generat din nou, așa că regenerați-le
ori de câte ori modificați un exemplu.

## Verificare

```powershell
python -W error -m pytest -q
```

Sau, fără pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Așteptați-vă la 33 de teste reușite. Nu au nevoie de rețea: un test dezactivează socketurile și
rulează fiecare scenariu. Fiecare test se încheie cu un audit care verifică fiecare token emis sau
acceptat în raport cu limitele preluate din configurație, astfel încât un flux care extinde
accesul face să eșueze testul care l-a rulat. Consultați
[Verificați comportamentul](../../README.md#verify-the-behavior) pentru a vedea testele asociate
fiecărui criteriu.

## Conținutul acestui director

| Fișier | Rol |
| --- | --- |
| `idp.py` | IdP Enterprise. Autentifică utilizatorii, apoi schimbă un ID token cu un ID-JAG (RFC 8693) conform politicii de grup. |
| `authorization_server.py` | Server de autorizare MCP cu un emitent care include o cale. Acceptă `authorization_code` cu PKCE, `refresh_token`, `client_credentials`și grantul JWT bearer pentru ID-JAG-uri. Refuză tokenurile de reîmprospătare, dacă nu sunt configurate. |
| `resource_server.py` | Nivelul HTTP al serverului MCP. Verifică `typ`, `iss`, `aud`, domeniul de aplicare și antetele `Mcp-Method` și `Mcp-Name` și furnizează metadate pentru resursele protejate. |
| `discovery.py` | Construiește URL-urile metadatelor în ordinea SEP-2351 și verifică metadatele `issuer`. |
| `client.py` | Cei trei clienți: delegare de utilizator, serviciu și agent EMA. Include și verificarea RFC 9207, negocierea extensiilor, mecanismul de rezervă și acreditările asociate emitentului. |
| `world.py` | Conectează părțile într-un singur mediu în memorie, redirecționează solicitările după gazdă și cale și refuză orice gazdă pe care nu o deține. |
| `tokens.py` | Funcții ajutătoare de semnare și verificare JWT, exclusiv în scop didactic. |
| `wire.py` | Tipuri simple de solicitări și răspunsuri în format HTTP. |
| `asgi.py` | Un adaptor ASGI care permite furnizorilor OAuth ai SDK-ului MCP să apeleze exemplele în același proces. |
| `demo.py` | Rulează scenariile, afișează raportul și generează transcrierile. |
| `test_enterprise_auth.py` | Testele. |

## Încercați o altă setare a exemplului

`world.build_world()` acceptă argumente nominale care modifică un singur lucru odată.
De exemplu, dezactivați profilul ID-JAG din metadatele serverului de autorizare
și configurați un client de rezervă pentru agentul EMA. Din acest director:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Rezultatul așteptat:

```text
200 ['fallback:authorization_code']
```

Fără `fallback=`, agentul generează o eroare `ExtensionUnavailable` înainte de a trimite
orice solicitare de token. Consultați `build_world` din `world.py` pentru celelalte setări, cum ar fi
precum `metadata_location`, `issue_refresh_tokens`, `include_iss`, și
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->