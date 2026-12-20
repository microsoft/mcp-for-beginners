# Transmiteți progresul MCP prin HTTP

Această lecție are ca obiectiv [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rulați un server și un client HTTP locale care raportează progresul în timpul unui apel de instrument.

## Ce veți învăța

Primiți notificări de progres asociate unei solicitări prin Streamable HTTP.
Aceste notificări aparțin solicitării instrumentului care le-a declanșat.

## Cerințe preliminare

Folosiți CPython **3.13.17** și **mcp==2.3.0**.

## Configurați și rulați

Din acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Pe macOS sau Linux, activați cu `source .venv/bin/activate`.
Într-un al doilea terminal, folosind același mediu, rulați `python client.py`.
Endpointul este `http://127.0.0.1:8000/mcp`.
Așteptați-vă la rapoarte de progres tot mai mari `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, urmate
de numele fișierelor procesate și de mesajul `hello`.

## Ce învățați

`process_files` simulează activitatea; nu citește fișiere de pe disc.
`ctx.report_progress` trimite notificări ca Server-Sent Events (SSE) în
răspunsul HTTP POST. O rută FastAPI obișnuită `/stream` nu este o implementare MCP
și nu este folosită aici. Vechea `welcome.html` nu este furnizată de
acest exemplu.

Serverul este fără stare: fiecare solicitare își poartă propriul context de protocol. Acesta
se leagă doar la interfața loopback ((mașina locală)) și validează antetele Host și Origin
pentru a limita adresele și originile browserului pe care le acceptă.
Clientul folosește descoperirea modernă și metadate specifice fiecărei solicitări. Nu trimite
`initialize`, nu folosește un antet de sesiune și nu deschide un flux GET independent.
Nu activați `json_response=True` când aveți nevoie de progres transmis în flux.
Această lecție locală, neautentificată, nu este o implementare pentru internet; parcurgeți
lecția despre autorizare înainte de a expune un endpoint altor utilizatori.

Rulați [testele Python comune](../../../tests/python/README.md) din
rădăcina depozitului. Acestea verifică progresul HTTP real, antetele de rutare, erorile de versiune
și valorile Host respinse/și Origin.

Exemple de cod: [progres SDK](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
și [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Depanare

Dacă clientul nu se poate conecta, verificați dacă serverul încă rulează în
primul terminal și dacă portul 8000 nu este deja folosit. Dacă importurile eșuează,
activați mediul în care ați instalat cerințele.

## Verificați ce ați înțeles

Citește `process_files` fișiere de pe disc? Nu. Simulează activitatea și raportează
progresul pentru numele furnizate.

## Rezumat

Clientul primește progres asociat solicitării în timp ce serverul HTTP local rulează.

## Ce urmează

Continuați cu [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->