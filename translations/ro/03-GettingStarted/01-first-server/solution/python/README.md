# Primul server MCP în Python

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Creează un server local care oferă instrumente aritmetice și o resursă de salut.
Serverul utilizează intrarea și ieșirea standard (stdio) pentru a face schimb de
mesaje JSON-RPC cu un client.

## Ce vei învăța

Pornește un server stdio și conectează un client la instrumentele și resursa acestuia.

## Cerințe preliminare

Utilizează CPython **3.13.17** și SDK-ul oficial Python **mcp==2.3.0**.

## Configurare și rulare

Din acest director, creează și activează un mediu virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Pe macOS sau Linux, activează-l cu `source .venv/bin/activate` în schimb.
Serverul așteaptă mesaje JSON-RPC pe stdin; este normal ca terminalul să rămână inactiv.
Apasă Ctrl+C pentru a-l opri. Pentru a încerca clientul exemplu, deschide un al doilea terminal,
activează același mediu virtual și rulează din acest director:

```sh
python ../../../02-client/client_example_python.py
```

Clientul pornește propriul server, îl descoperă, apelează `add` și `subtract`,
și citește `greeting://World`. Rezultatul său include rezultate `8` și `6` și
salutul `Hello, World!`. Rezolvă calea serverului independent de
directorul curent. Oprește separat primul server când ai terminat.

## Ce înveți

`MCPServer` derivă schemele instrumentelor din indicațiile de tip și înregistrează dinamic un
șablon de resursă.
Șablonul include o variabilă, precum `{name}` în `greeting://{name}`. O indicație de tip
precum `a: int`, declară tipul așteptat al valorii Python. SDK-ul gestionează
descoperirea, metadatele solicitării (informațiile care însoțesc o solicitare), și erorile.
Nu este necesar niciun adaptor personalizat pentru fluxul protocolului și nicio negociere inițială.

Din rădăcina depozitului, urmează
[instrucțiunile comune de testare Python](../../../tests/python/README.md).
Acestea testează serverul stdio propriu-zis, ambele instrumente, șablonul de resursă,
argumentele nevalide, listele deterministe, indicațiile de cache și versiunile nesuportate.

Model de implementare: [primii pași din SDK-ul oficial](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Depanare

Dacă clientul nu poate importa `mcp`, activează mediul în care ai instalat
dependențele. Dacă serverul pare inactiv, este normal până când un client
trimite o solicitare prin stdio.

## Verifică-ți înțelegerea

Clientul exemplu are nevoie de serverul pe care l-ai pornit în primul terminal?
Nu. Acesta pornește propriul proces de server.

## Rezumat

Serverul oferă instrumente aritmetice și o resursă de salut prin stdio.

## Ce urmează

Continuă cu [primul tău client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->