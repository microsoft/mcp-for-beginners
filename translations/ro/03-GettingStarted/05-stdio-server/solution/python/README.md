# Server Python stdio de nivel scăzut

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Explorați un server care gestionează solicitări pentru instrumente MCP prin intrarea și ieșirea standard.
Gazda pornește serverul ca subprocess și schimbă mesaje JSON-RPC
(cereri și răspunsuri structurate) prin aceste fluxuri.

## Ce veți învăța

Folosiți handler-e de nivel scăzut pentru a lista instrumentele și a valida apelurile.

## Cerințe preliminare

Folosiți CPython **3.13.17** și **mcp==2.3.0**.

## Configurare și rulare

Din acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Pe macOS sau Linux, activați mediul cu `source .venv/bin/activate`.
Serverul așteaptă date pe stdin. Conectați o gazdă MCP modernă folosind
executabilul Python din acest mediu și calea absolută către `server.py`.
Păstrați mesajele de diagnosticare pe stderr: stdout conține doar JSON-RPC.
Serverul înregistrează pe stderr numele și numerele furnizate. Folosiți valori de
exemplu nesensibile și verificați jurnalele înainte de a le partaja.

## Ce veți învăța

API-ul de nivel scăzut `Server` primește `on_list_tools` și `on_call_tool` handler-e,
nu decoratori învechiți. Expune `add`, `multiply`, `get_greeting`, și
`get_server_info`. Spre deosebire de `MCPServer`, handlerul de nivel scăzut trebuie să valideze
argumentele; acest exemplu validează fiecare apel în raport cu schema JSON anunțată.
Schema descrie numele și tipurile așteptate ale argumentelor.
Argumentele nevalide și instrumentele necunoscute generează rezultate explicite de eroare.
De exemplu, apelarea `add` cu `{"a": 5, "b": 3}` returnează text `8`.

Rulați [testele Python comune](../../../tests/python/README.md) din
rădăcina depozitului. Acestea descoperă subprocessul real, apelează fiecare instrument și
verifică metadatele moderne ale rezultatelor și erorile pentru versiunile neacceptate.

Model de cod: [ghidul oficial pentru servere de nivel scăzut](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Încercați serverul

După instalarea cerințelor comune pentru teste, rulați această comandă din
rădăcina depozitului, în același mediu Python:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Testele selectate ar trebui să treacă. Acestea își pornesc propriul subprocess de server, așa că
opriți serverul din primul terminal când ați terminat.

## Depanare

Dacă importurile eșuează, activați mediul care conține exemplul și cerințele comune
pentru teste. Dacă descoperirea expiră în Windows, încercați să setați
`PYTHONUNBUFFERED=1` în terminalul de testare înainte de a rula din nou comanda.
În PowerShell, setați-l cu `$env:PYTHONUNBUFFERED = "1"`.

## Verificați ce ați înțeles

Ce trebuie să facă acest handler de nivel scăzut cu argumentele instrumentului? Să le valideze în raport cu
schema anunțată înainte de a rula instrumentul.

## Rezumat

Serverul validează intrările instrumentelor și schimbă mesaje MCP prin stdio.

## Ce urmează

Continuați cu [HTTP cu streaming](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->