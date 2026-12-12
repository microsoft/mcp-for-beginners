# Server Python stdio de nivel inferior

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Explorați un server care gestionează solicitări de instrumente MCP prin intrarea și ieșirea standard.
Gazda pornește serverul ca subprocess și face schimb de mesaje JSON-RPC
(solicitări și răspunsuri structurate) prin aceste fluxuri.

## Ce veți învăța

Folosiți gestionari de nivel inferior pentru a lista instrumentele și a valida apelurile.

## Cerințe preliminare

Folosiți CPython **3.13.17** și **mcp==2.3.0**.

## Configurare și pornire

Din acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Pe macOS sau Linux, activați mediul cu `source .venv/bin/activate`.
Serverul așteaptă date la stdin. Conectați o gazdă MCP modernă folosind executabilul Python din acest mediu și calea absolută către
și calea absolută către `server.py`.
Păstrați rezultatele de diagnosticare în stderr: stdout conține doar JSON-RPC.
Serverul înregistrează în stderr numele și numerele furnizate. Folosiți valori de
exemplu nesensibile și verificați jurnalele înainte de a le partaja.

## Ce veți învăța

API-ul de nivel inferior `Server` primește `on_list_tools` și `on_call_tool` funcții de gestionare,
nu decoratoare vechi. Expune `add`, `multiply`, `get_greeting`, precum și
`get_server_info`. Spre deosebire de `MCPServer`, gestionarul de nivel inferior trebuie să valideze
argumentele; acest exemplu validează fiecare apel în raport cu schema JSON anunțată.
Schema descrie numele și tipurile de argumente așteptate.
Argumentele nevalide și instrumentele necunoscute generează rezultate de eroare explicite.
De exemplu, apelarea `add` cu `{"a": 5, "b": 3}` returnează text `8`.

Rulați [testele Python comune](../../../tests/python/README.md) din rădăcina
de depozit. Acestea detectează subprocessul real, apelează fiecare instrument și
verifică metadatele moderne ale rezultatelor și erorile pentru versiunile nesuportate.

Model de cod: [ghidul oficial pentru servere de nivel inferior](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Încercați serverul

După instalarea cerințelor comune pentru testare, rulați această comandă din rădăcina
de depozit, în același mediu Python:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Testele selectate ar trebui să treacă. Acestea își pornesc propriul subprocess al serverului, așa că
opriți serverul din primul terminal când ați terminat.

## Depanare

Dacă importurile eșuează, activați mediul care conține exemplul și cerințele comune pentru
testare. Dacă descoperirea expiră în Windows, încercați să setați
`PYTHONUNBUFFERED=1` în terminalul de testare înainte de a rula din nou comanda.
În PowerShell, setați-l cu `$env:PYTHONUNBUFFERED = "1"`.

## Verificați ce ați înțeles

Ce trebuie să facă acest gestionar de nivel inferior cu argumentele instrumentului? Validați-le în raport cu
schema anunțată înainte de a rula instrumentul.

## Rezumat

Serverul validează intrările instrumentelor și schimbă mesaje MCP prin stdio.

## Ce urmează

Continuați cu [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->