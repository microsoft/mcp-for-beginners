# Client MCP pentru Python

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rulați un client care pornește și comunică cu un server MCP local.

## Ce vei învăța

Descoperiți capabilitățile serverului, citiți o resursă și apelați un instrument.

## Cerințe preliminare

Utilizați CPython **3.13.17** și **mcp==2.3.0**.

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
serverul, enumeră instrumentele și resursele, citește `greeting://World`și apelează
`add(1, 7)`. Rezultatul instrumentului este `{"result": 8}`.
Stdio înseamnă că procesele schimbă mesaje prin intrarea și ieșirea standard;
`sys.executable` identifică interpretorul Python care rulează clientul.

## Ce vei învăța

`Client(..., mode="2026-07-28")` împiedică revenirea automată la un vechi
handshake (un schimb inițial de negociere a protocolului). Modul de fixare stochează în cache un
rezultat sintetic de descoperire: o valoare generată
local, nu primită de la server. Prin urmare,
`session.discover()` poate returna fără a contacta serverul. Clientul
utilizează explicit `send_discover("2026-07-28")`, validează `DiscoverResult`, și
adoptă rezultatul returnat pentru solicitările ulterioare.
Obiectele de rezultat tipizate expun `.tools`, `.resources`, și `.resource_templates`;
nu sunt simple liste.

Din directorul rădăcină al depozitului, rulați
[testele Python comune](../../../tests/python/README.md).
Acestea execută și clientul dintr-un alt director de lucru.

Pentru un exercițiu opțional de căutare locală în cod, consultați
[căutarea în cod prin stdio](./code-lookup/README.md). Acesta explorează diferența
dintre selectarea unui folder, permisiunile procesului și expunerea datelor modelului.

Model de sursă: [transporturile clientului SDK oficial](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Depanare

Dacă clientul nu poate importa `mcp`, activați mediul în care ați instalat
cerințele. Dacă detectarea eșuează, verificați mesajul de eroare și confirmați că
fișierele client și server sunt prezente în acest director al soluției.

## Verificați-vă cunoștințele

De ce trimite acest client o solicitare explicită de descoperire? Modul de pinning singur poate
returna un rezultat sintetic memorat în cache în loc să contacteze serverul.

## Rezumat

Clientul pornește un server, îi descoperă capabilitățile și apelează un instrument.

## Ce urmează

Continuă cu [lecția despre clientul LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->