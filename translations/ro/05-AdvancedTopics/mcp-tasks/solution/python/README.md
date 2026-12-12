# Sarcini în Python

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Activați extensia `io.modelcontextprotocol/tasks` , salvați un identificator de sarcină,
reporniți și interogați același identificator până la obținerea rezultatului. Citiți
[prezentarea lecției](../../README.md) mai întâi.

## Cerințe preliminare și configurare

Folosiți Python 3.13.17. În acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pe macOS/Linux, activați cu `source .venv/bin/activate` în schimb.
Singura versiune fixată este MCP SDK 2.3.0. SQLite este inclus în Python.

## Fișiere

| Fișier | Ce face |
| --- | --- |
| `server.py` | Serverul de rapoarte. `TasksExtension` servește contractul de protocol Tasks și stochează sarcinile în SQLite. |
| `client.py` | Modelele Tasks, `TaskClient`, `TasksClientExtension`, și o demonstrație stdio care repornește în mijlocul unei sarcini. |
| `wire_trace.py` | Rulează serverul prin Streamable HTTP în memorie, cu doi clienți demonstrativi, și înregistrează protocolul. |
| `fixtures/wire-trace-2026-07-28.json` | Trasarea protocolului inclusă în depozit. |
| `test_tasks.py` | 21 de teste, câte unul pentru fiecare comportament din [lecție](../../README.md#verify-the-behavior). |

## Rulare

```powershell
python -W error client.py
```

Clientul pornește `server.py` de trei ori prin stdio. Fiecare proces server
folosește același fișier SQLite, astfel încât al treilea proces poate relua o sarcină pe care al doilea
a creat-o. Clientul afișează un raport JSON. Comparați-l cu
[rezultatul așteptat](../../README.md#run-the-lab).

Clientul șterge directorul său de stare (`.task-state`) la ieșire. Pentru a păstra
`tasks.db` și `handle.json` ca să le puteți inspecta, rulați
`python -W error client.py --keep-state`.

## Verificați trasarea protocolului

```powershell
python -W error wire_trace.py --check
```

Așteptați-vă la o linie care începe cu `Checked 8 exchanges` și se termină cu
`every request sent 2026-07-28.` Verificarea confirmă, de asemenea, că fiecare
`tasks/*` cerere a transmis ID-ul sarcinii în `Mcp-Name` antet.

Fixture-ul înregistrează numele și versiunea clientului propriu SDK-ului. După ce actualizați
SDK-ul, regenerați-l cu `python -W error wire_trace.py` și examinați
diferențele înainte de a-l trimite în depozit.

## Verificare

```powershell
python -W error -m unittest -v test_tasks
```

Așteptați-vă la 21 de teste reușite. Majoritatea rulează pe un server Streamable HTTP în memorie
cu un ceas simulat, așa că nu există pauze și nimic nu ascultă pe vreun port. Testul
de repornire închide un server și un client, apoi deschide un server și un client noi
pe același fișier SQLite. Testul clientului documentat rulează `client.py` ca
subproces.

Puteți rula aceleași teste și cu pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

Așteptați-vă `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->