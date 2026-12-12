# Client MCP Python

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rulați un client care pornește și comunică cu un server MCP local.

## Ce vei învăța

Descoperiți capabilitățile serverului, citiți o resursă și apelați un instrument.

## Cerințe preliminare

Folosiți CPython **3.13.17** și **mcp==2.3.0**.

## Configurare și rulare

Din acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Pe macOS sau Linux, activați folosind `source .venv/bin/activate`.
Clientul pornește `server.py` prin stdio cu `sys.executable`, descoperă
serverul, listează instrumentele și resursele, citește `greeting://World`și apelează
`add(1, 7)`. Rezultatul instrumentului este `{"result": 8}`.
Stdio înseamnă că procesele fac schimb de mesaje prin intrarea și ieșirea standard;
`sys.executable` identifică interpretorul Python care rulează clientul.

## Ce înveți

`Client(..., mode="2026-07-28")` împiedică revenirea automată la un proces vechi de
negociere (un schimb inițial de negociere a protocolului). Modul fixat memorează un
rezultat sintetic de descoperire: o valoare generată
local, nu primită de la server. Prin urmare,
`session.discover()` poate returna fără a contacta serverul. Clientul
utilizează explicit `send_discover("2026-07-28")`, validează `DiscoverResult`și
adoptă rezultatul returnat pentru solicitările ulterioare.
Obiectele cu rezultate tipizate expun `.tools`, `.resources`și `.resource_templates`;
nu sunt liste simple.

Din rădăcina depozitului, rulați
[testele Python partajate](../../../tests/python/README.md).
Acestea execută, de asemenea, clientul dintr-un alt director de lucru.

Pentru un exercițiu opțional de căutare locală a codului, consultați
[căutarea codului prin stdio](./code-lookup/README.md). Acesta explorează diferența
dintre selectarea unui dosar, permisiunile procesului și expunerea datelor către model.

Model de sursă: [transporturi ale clientului SDK oficial](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Depanare

Dacă clientul nu poate importa `mcp`, activați mediul în care ați instalat
dependențele. Dacă descoperirea eșuează, verificați mesajul de eroare și confirmați că
fișierele clientului și ale serverului sunt prezente în acest director al soluției.

## Verifică-ți înțelegerea

De ce trimite acest client o solicitare explicită de descoperire? Modul fixat, de unul singur, poate
returna un rezultat sintetic din cache în loc să contacteze serverul.

## Rezumat

Clientul pornește un server, îi descoperă capabilitățile și apelează un instrument.

## Ce urmează

Continuați cu [lecția despre clientul LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->