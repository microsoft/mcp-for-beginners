# Primul server MCP în Python

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Creați un server local care oferă instrumente aritmetice și o resursă de salut.
Serverul folosește intrarea și ieșirea standard (stdio) pentru a face schimb de mesaje structurate
JSON-RPC cu un client.

## Ce veți învăța

Porniți un server stdio și conectați un client la instrumentele și resursa acestuia.

## Condiții preliminare

Folosiți CPython **3.13.17** și SDK-ul oficial Python **mcp==2.3.0**.

## Configurare și rulare

Din acest director, creați și activați un mediu virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Pe macOS sau Linux, activați-l cu `source .venv/bin/activate` în schimb.
Serverul așteaptă mesaje JSON-RPC pe stdin; este normal ca terminalul să rămână inactiv.
Apăsați Ctrl+C pentru a-l opri. Pentru a încerca clientul exemplu, deschideți un al doilea terminal,
activați același mediu virtual și rulați din acest director:

```sh
python ../../../02-client/client_example_python.py
```

Clientul își pornește propriul server, îl descoperă și apelează `add` și `subtract`,
și citește `greeting://World`. Rezultatul său include rezultate `8` și `6` și resursa de
salutul `Hello, World!`. Rezolvă calea serverului independent de
directorul curent. Opriți separat primul server când ați terminat.

## Ce veți învăța

`MCPServer` derivă schemele instrumentelor din adnotările de tip și înregistrează un șablon dinamic
de resursă. O schemă descrie intrările așteptate ale unui instrument; un șablon de resursă
include o variabilă, precum `{name}` în `greeting://{name}`. Un
indiciu de tip, precum `a: int`, declară tipul valorii Python așteptate. SDK-ul gestionează
descoperirea, metadatele cererii (informații care însoțesc o cerere)și erorile.
Nu este necesar niciun adaptor personalizat pentru fluxul protocolului sau nicio negociere de inițializare.

Din rădăcina depozitului, urmați
[instrucțiunile comune de testare pentru Python](../../../tests/python/README.md).
Acestea testează serverul stdio real, ambele instrumente, șablonul de resursă,
argumentele nevalide, listele deterministe, indiciile de cache și versiunile neacceptate.

Model de implementare: [primii pași cu SDK-ul oficial](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Depanare

Dacă clientul nu poate importa `mcp`, activați mediul în care ați instalat
dependințele. Dacă serverul pare inactiv, este normal până când un client
trimite o solicitare prin stdio.

## Verifică dacă ai înțeles

Clientul exemplu are nevoie de serverul pornit în primul terminal?
Nu. Își pornește propriul proces de server.

## Rezumat

Serverul oferă instrumente aritmetice și o resursă de salut prin stdio.

## Ce urmează

Continuați cu [primul client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->