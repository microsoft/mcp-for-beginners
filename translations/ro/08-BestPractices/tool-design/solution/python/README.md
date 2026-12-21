# Proiectarea instrumentelor în Python

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Creați un birou de gestionare a comenzilor, cu instrumente între care un model poate alege și pe care un client le poate
verifica înainte de a avea încredere în ele. Citiți [prezentarea generală a lecției](../../README.md) mai întâi.

## Cerințe preliminare și configurare

Folosiți Python 3.13.17. În acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pe macOS/Linux, activați cu `source .venv/bin/activate` în schimb.
`requirements.txt` fixează MCP SDK 2.3.0, precum și Pydantic și `jsonschema`
versiunile la care se rezolvă, astfel încât schemele generate și hashurile din
`tool_pins.json` să rămână stabile.

## Rulare

```powershell
python -W error demo.py
python pin_tools.py --check
```

Demonstrația se conectează la `server.py` și `untrusted_server.py` în același proces și afișează
un raport JSON. Comparați-l cu [rezultatul așteptat](../../README.md#run-the-lab).
Verificarea versiunilor fixate afișează `All 4 tool definitions match their pins.` și se încheie cu
codul 0. Se încheie cu codul 1 dacă definiția vreunui instrument sau ordinea instrumentelor s-a schimbat.

Pentru a rula biroul de gestionare a comenzilor prin stdio, de exemplu cu MCP Inspector, folosiți:

```powershell
python server.py
```

Dacă schimbați intenționat numele, titlul, descrierea, schemele sau adnotările unui instrument,
examinați definiția nouă, apoi rulați `python pin_tools.py` pentru a rescrie
`tool_pins.json`.

## Verificare

```powershell
python -W error -m unittest -v test_tool_design
```

Așteptați-vă la 37 de teste trecute. Majoritatea se conectează direct la un server din același proces. Unul
pornește `server.py` de două ori ca subproces stdio pentru a verifica dacă lista instrumentelor este
identică după repornire. Testul de rețea blochează căutările DNS, conexiunile socket care nu sunt loopback
și solicitările URL în timp ce verifică valorile `$ref` la distanță.

Dacă aveți `pytest` instalat, rulează aceeași suită:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->