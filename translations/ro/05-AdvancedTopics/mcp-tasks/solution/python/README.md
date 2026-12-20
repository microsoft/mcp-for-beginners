# Sarcini în Python

Această lecție are ca obiectiv [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Activați `io.modelcontextprotocol/tasks` extensia, salvați un identificator de sarcină,
reporniți și verificați periodic același identificator până obțineți rezultatul. Citiți mai întâi
[prezentarea lecției](../../README.md) mai întâi.

## Cerințe preliminare și configurare

Folosiți Python 3.13.17. În acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pe macOS/Pe Linux, activați folosind `source .venv/bin/activate` în schimb.
Singura versiune fixată este MCP SDK 2.3.0. SQLite este inclus în Python.

## Fișiere

| Fișier | Ce face |
| --- | --- |
| `server.py` | Serverul de rapoarte. `TasksExtension` oferă contractul Tasks pentru protocol și stochează sarcinile în SQLite. |
| `client.py` | Modelele Tasks, `TaskClient`, `TasksClientExtension`, și o demonstrație stdio care repornește în timpul unei sarcini. |
| `wire_trace.py` | Rulează serverul prin Streamable HTTP în memorie, cu doi clienți demonstrativi, și înregistrează traficul de protocol. |
| `fixtures/wire-trace-2026-07-28.json` | Urma de protocol inclusă în commit. |
| `test_tasks.py` | 21 de teste, câte unul pentru fiecare comportament din [lecție](../../README.md#verify-the-behavior). |

## Rulare

```powershell
python -W error client.py
```

Clientul pornește `server.py` de trei ori prin stdio. Fiecare proces de server
folosește același fișier SQLite, astfel încât al treilea proces poate relua o sarcină creată de al doilea
proces. Clientul afișează un raport JSON. Comparați-l cu
[rezultatul așteptat](../../README.md#run-the-lab).

Clientul își șterge directorul de stare (`.task-state`) la închidere. Pentru a păstra
`tasks.db` și `handle.json` ca să le puteți inspecta, rulați
`python -W error client.py --keep-state`.

## Verificarea urmei de protocol

```powershell
python -W error wire_trace.py --check
```

Așteptați o linie care începe cu `Checked 8 exchanges` și se termină cu
`every request sent 2026-07-28.` Verificarea confirmă, de asemenea, că fiecare
`tasks/*` solicitare a transmis ID-ul sarcinii în `Mcp-Name` antet.

Datele de test înregistrează numele și versiunea clientului SDK. După ce actualizați
SDK-ul, regenerați-le folosind `python -W error wire_trace.py` și examinați
diferențele înainte de a face commit.

## Verificare

```powershell
python -W error -m unittest -v test_tasks
```

Așteptați-vă la 21 de teste reușite. Majoritatea rulează pe un server Streamable HTTP în memorie,
cu un ceas fals, astfel încât nimic nu așteaptă și nimic nu ascultă pe un port. Testul de
repornire închide un server și un client, apoi deschide un server și un client noi
folosind același fișier SQLite. Testul pentru clientul documentat rulează `client.py` ca
subproces.

Puteți rula aceleași teste și cu pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

Așteptați `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->