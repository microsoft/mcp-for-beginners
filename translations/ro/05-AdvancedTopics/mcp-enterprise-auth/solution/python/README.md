# Autentificare Enterprise în Python

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Executați delegarea utilizatorului, extensia pentru acreditările clientului și
Autorizarea gestionată de Enterprise împotriva unui IdP local, a unui server local de autorizare MCP și a două
servere MCP locale. Citiți [prezentarea generală a lecției](../../README.md) mai întâi.

> [!CAUTION]
> Acestea sunt fixture-uri didactice, nu cod de producție. Semnează tokenuri cu
> chei ES256 temporare generate în memorie, folosesc un ceas fix și direcționează
> solicitările „HTTP” prin apeluri de funcții. Nu publică un JWKS, nu rotesc
> cheile, nu stochează secretele în siguranță și nu deschid un socket. În implementările
> reale, folosiți furnizorul dvs. de identitate și suportul OAuth din SDK-ul MCP.

## Cerințe preliminare și configurare

Folosiți Python 3.13.17. În acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pe macOS/Linux, activați cu `source .venv/bin/activate` în schimb.
Singura versiune fixată este MCP SDK 2.3.0. Instalează și PyJWT și `cryptography`, care
pe care fixture-urile le folosesc pentru a semna tokenuri. Pentru a rula testele cu pytest, instalați și
`"pytest>=9.2.0,<10"`. Biblioteca standard `unittest` funcționează și runnerul ei.

## Rulați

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

Un test compară transcrierile salvate cu rezultatul proaspăt, așadar regenerați-le
ori de câte ori modificați un fixture.

## Verificați

```powershell
python -W error -m pytest -q
```

Sau, fără pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Așteptați-vă la 33 de teste reușite. Nu necesită rețea: un test dezactivează socketurile și
rulează fiecare scenariu. Fiecare test se încheie cu un audit care verifică fiecare token emis sau
acceptat în raport cu limitele preluate din configurație, astfel încât un flux care lărgește
accesul face ca testul rulat să eșueze. Consultați
[Verificați comportamentul](../../README.md#verify-the-behavior) pentru testele asociate
fiecărui criteriu.

## Ce se află în acest director

| Fișier | Ce face |
| --- | --- |
| `idp.py` | IdP Enterprise. Autentifică utilizatorii, apoi schimbă un token ID pe un ID-JAG (RFC 8693) în cadrul politicii de grup. |
| `authorization_server.py` | Server de autorizare MCP cu un emitent care include o cale. Acceptă `authorization_code` cu PKCE, `refresh_token`, `client_credentials`, și grantul JWT bearer pentru ID-JAG-uri. Refuză tokenurile de reîmprospătare dacă nu sunt configurate. |
| `resource_server.py` | Strat HTTP al serverului MCP. Verifică `typ`, `iss`, `aud`, domeniul de aplicare și `Mcp-Method` și `Mcp-Name` antetele și oferă metadatele resursei protejate. |
| `discovery.py` | Construiește URL-urile metadatelor în ordinea SEP-2351 și verifică metadatele `issuer`. |
| `client.py` | Cei trei clienți: delegarea utilizatorului, serviciu și agent EMA. De asemenea, verificarea RFC 9207, negocierea extensiei, fallback-ul și acreditările asociate emitentului. |
| `world.py` | Conectează părțile într-o lume în memorie, direcționează solicitările după gazdă și cale și refuză orice gazdă pe care nu o deține. |
| `tokens.py` | Funcții ajutătoare didactice pentru semnarea și verificarea JWT. |
| `wire.py` | Tipuri mici de solicitări și răspunsuri în stil HTTP. |
| `asgi.py` | Un adaptor ASGI, astfel încât furnizorii OAuth din SDK-ul MCP să poată apela fixture-urile în același proces. |
| `demo.py` | Rulează scenariile, afișează raportul și generează transcrierile. |
| `test_enterprise_auth.py` | Testele. |

## Încercați o setare diferită pentru fixture

`world.build_world()` acceptă argumente keyword care modifică un singur aspect odată.
De exemplu, dezactivați profilul ID-JAG din metadatele serverului de autorizare
și oferiți agentului EMA un client de fallback. Din acest director:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Rezultatul așteptat:

```text
200 ['fallback:authorization_code']
```

Fără `fallback=`, agentul ridică `ExtensionUnavailable` înainte să trimită
orice solicitare de token. Citiți `build_world` în `world.py` pentru celelalte setări, cum
ar fi `metadata_location`, `issue_refresh_tokens`, `include_iss`, și
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->