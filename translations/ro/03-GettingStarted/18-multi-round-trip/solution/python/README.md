# Intrare cu mai multe runde în Python

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aflați cum să returnați `input_required`, să protejați starea, să obțineți decizia utilizatorului și să
reîncercați cu o copie exactă a stării. Citiți
[identitatea lecției și limitele reluării](../../README.md#protect-continuation-state).

## Cerințe preliminare și configurare

Folosiți Python 3.13.17. În acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pe macOS/Linux, activați cu `source .venv/bin/activate` în schimb.
Versiunile fixate sunt MCP SDK 2.3.0, Uvicorn 0.54.0 și httpx2 2.17.0.
Versiunea minimă acceptată de SDK este 2.0.0; acest exemplu folosește ținta mai nouă a depozitului.

## Rulați

```powershell
python -W error client.py
```

Așteptați-vă la `input_required: original request has ended`. Tastați `brief` când
vi se solicită, apoi așteptați-vă la `complete: brief note about MCP`. Repetați cu `decline`
sau `cancel`; nu ar trebui să apară nicio notă. Clientul nu furnizează niciodată automat consimțământul.

Pentru HTTP, lăsați acest server să ruleze:

```powershell
python -W error server.py --http
```

Într-un alt terminal, cu același mediu:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Interacțiunea este aceeași. Opriți serverul cu Ctrl+C.

## Rulați laboratorul în modul URL

`url_server.py` expune `demo_forecast`, care colectează o cheie API fictivă pe
propria pagină de loopback. `url_client.py` afișează URL-ul exact, cere confirmarea înainte să îl
deschidă într-un browser, nu accesează niciodată URL-ul și reîncearcă apelul inițial
pentru a obține rezultatul. Citiți mai întâi
[prezentarea lecției](../../README.md#ask-in-the-browser-without-exposing-credentials)
.

```powershell
python -W error url_client.py
```

Tastați `open`, conectați-vă la pagină ca `local-process`, introduceți o cheie precum
`demo-key-12345`, apoi apăsați Enter în terminal. Așteptați-vă la
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Tastați `decline` în schimb pentru a vedea
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Adăugați `--no-browser` pentru a afișa URL-ul în loc să deschideți un browser.

Pentru HTTP, lăsați `python -W error url_server.py --http` să ruleze, apoi executați:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Conectați-vă la pagină ca `local-alice`, identitatea pe care o trimite acest client.

Ambii clienți resping un `resultType` pe care nu îl recunosc, în loc să îl considere complet; consultați
pentru mai multe informații
[Verificați resultType înainte de a acționa](../../README.md#check-resulttype-before-you-act).

## Verificați

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Așteptați-vă la cinci teste de protocol reușite, `Ran 27 tests` cu `OK` pentru modul URL
și `resultType` pentru teste, precum și `preview_note` instrumentul. Testele pornesc și opresc
propriile servere și așteaptă ca fiecare server HTTP să răspundă înainte de a începe.
Inspector verifică descoperirea; testele clientului SDK exercită întregul ciclu.
Consultați [sursele API și dovezile](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->