# Pretplate u Pythonu

Ova je lekcija namijenjena specifikaciji [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Slušajte promjene na ploči, ponovno dohvatite podatke pri svakom događaju i oporavite se nakon što poslužitelj
zatvori tok. Najprije pročitajte [pregled lekcije](../../README.md) prije nego što počnete.

## Preduvjeti i postavljanje

Koristite Python 3.13.17. U ovom direktoriju:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Na macOS-u/Linuxu aktivirajte pomoću `source .venv/bin/activate` umjesto toga.
Jedino je ograničenje verzije MCP SDK 2.3.0.

## Pokrenite

```powershell
python -W error client.py
```

Klijent se pokreće `server.py` putem stdio sučelja, prolazi kroz životni ciklus jedne pretplate
i ispisuje JSON izvješće. Usporedite ga s
[očekivanim izlazom](../../README.md#run-the-lab).

## Provjera

```powershell
python -W error -m unittest -v test_subscriptions
```

Očekujte 14 uspješnih testova. Većina se izravno povezuje s poslužiteljem unutar procesa.
Test gubitka transporta umjesto toga pokreće SDK-ov JSON-RPC dispečer preko tokova u memoriji,
zatvara izlaz poslužitelja bez rezultata dovršetka i otvara novu
Provjerava `SubscriptionLost`, ponovno slušanje, novu snimku stanja
nakon propuštene promjene, izostanak ponovne reprodukcije događaja i isporuku novih događaja.
Testovi ponovnog pokušaja usmjeravaju poslužitelj kroz `recording_relay` iz
`wire_recorder.py`i odbacuju prvi `add_task` odgovor te ponovno pokušavaju sa i bez
tog `operation_key`. Test dokumentiranog klijenta pokreće stdio klijent kao
podproces s `--record`i zatim provjerava zabilježeni trag.

## Zabilježite trag komunikacije

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Da biste zabilježili bilo koji stdio poslužitelj, na bilo kojem jeziku, postavite snimač ispred njegove
naredbe: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Pogledajte [Razlikujte tok za slušanje od toka poziva](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->