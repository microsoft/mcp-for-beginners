# Abonamente în Python

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ascultați modificările panoului, preluați din nou datele la fiecare eveniment și recuperați-vă după ce serverul
închide fluxul. Citiți [prezentarea generală a lecției](../../README.md) mai întâi.

## Cerințe preliminare și configurare

Utilizați Python 3.13.17. În acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pe macOS/Linux, activați cu `source .venv/bin/activate` în schimb.
Singura dependență fixată este MCP SDK 2.3.0.

## Rulați

```powershell
python -W error client.py
```

Clientul pornește `server.py` prin stdio, parcurge un ciclu de
abonare și afișează un raport JSON. Comparați-l cu
[rezultatul așteptat](../../README.md#run-the-lab).

## Verificați

```powershell
python -W error -m unittest -v test_subscriptions
```

Așteptați-vă la 14 teste reușite. Majoritatea se conectează direct la un server în proces.
Testul de pierdere a transportului rulează în schimb dispecerul JSON-RPC al SDK-ului peste fluxuri
de memorie, închide ieșirea serverului fără un rezultat de finalizare și deschide o
conexiune nouă. Verifică `SubscriptionLost`, reluarea ascultării, un instantaneu nou
după o modificare ratată, lipsa reluării evenimentelor și livrarea evenimentelor noi.
Testele de reîncercare direcționează serverul prin `recording_relay` de la
`wire_recorder.py`, renunță la primul `add_task` răspuns și reîncearcă cu și fără
un `operation_key`. Testul clientului documentat rulează clientul stdio ca
subproces cu `--record`, apoi verifică urma înregistrată.

## Înregistrați o urmă a comunicațiilor pe fir

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Pentru a înregistra orice server stdio, în orice limbaj, plasați recorderul în fața
comenzii: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Consultați [Deosebiți fluxul de ascultare de fluxul de apeluri](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->