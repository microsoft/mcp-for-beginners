# Exemplu de calculator Python pentru MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți CPython **3.13.17** și **mcp==2.3.0**.

Acest exemplu opțional însoțește [primul dvs. server](../../01-first-server/README.md).
Expune patru instrumente aritmetice printr-o conexiune locală stdio; nu
necesită un serviciu AI sau o cheie API.

## Ce veți învăța

Rulați un calculator local și identificați cum semnalează acesta o împărțire nevalidă.

## Cerințe preliminare

Consultați lecția despre primul server de mai sus și folosiți CPython 3.13.17 cu SDK-ul MCP
pentru Python.

## Configurare și rulare

Din acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

Pe macOS sau Linux, activați-l cu `source .venv/bin/activate`.
Serverul așteaptă JSON-RPC pe stdin. Configurați o gazdă MCP modernă cu
executabilul Python din acest mediu și calea absolută a scriptului.
Este normal ca procesul să aștepte un client, în loc să afișeze o pagină web.
Apăsați Ctrl+C pentru a-l opri.

## Ce învățați și verificați

SDK-ul generează scheme pentru `add`, `subtract`, `multiply`, și `divide`.
Fiecare schemă descrie intrările așteptate de instrument. Stdio înseamnă că clientul și
serverul comunică prin intrarea și ieșirea standard.
Împărțirea la zero produce `isError: true`; nu este un șir care indică un rezultat reușit.
Exemplul folosește descoperirea și metadatele native SDK-ului, nu adaptoare
de flux personalizate care injectează versiuni sau rescriu răspunsurile la erori.

Din rădăcina depozitului:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Consultați [matricea de teste comună](../../tests/python/README.md) pentru acoperirea protocolului
și limitările. `test_calculator.py` rulează, de asemenea, independent cu pytest.

## Depanare

Dacă Python nu poate importa `mcp`, activați mediul virtual și instalați
`requirements.txt` din directorul acestui exemplu. Dacă lipsește `pytest` , instalați
cerințele de testare prezentate mai sus. O gazdă ar trebui să pornească serverul ca
subproces stdio, nu să se conecteze la un port HTTP.

Modelul sursă: [instrumentele SDK-ului oficial](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Verificați-vă înțelegerea

Ce se întâmplă când divizorul este zero? Instrumentul returnează un rezultat de eroare.

## Rezumat

Serverul local expune patru instrumente aritmetice și respinge împărțirea la zero.

## Ce urmează

Continuați cu [primul dvs. client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->