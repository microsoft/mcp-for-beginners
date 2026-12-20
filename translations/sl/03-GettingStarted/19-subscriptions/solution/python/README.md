# Naročnine v Pythonu

Ta lekcija je namenjena specifikaciji [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Poslušajte spremembe plošče, ob vsakem dogodku znova pridobite podatke in poskrbite za obnovitev, ko strežnik
zapre tok. Najprej preberite [pregled lekcije](../../README.md) .

## Predpogoji in nastavitev

Uporabite Python 3.13.17. V tem imeniku:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V macOS/Linuxu aktivirajte z `source .venv/bin/activate` namesto tega.
Edina zaklenjena odvisnost je MCP SDK 2.3.0.

## Zaženite

```powershell
python -W error client.py
```

Odjemalec se zažene `server.py` prek stdio, izvede en življenjski cikel naročnine
in izpiše poročilo JSON. Primerjajte ga s
[pričakovanim izhodom](../../README.md#run-the-lab).

## Preverjanje

```powershell
python -W error -m unittest -v test_subscriptions
```

Pričakujte 14 uspešno opravljenih testov. Večina se neposredno poveže s strežnikom v istem procesu.
Test izgube transporta namesto tega izvaja dispečer JSON-RPC iz SDK-ja prek pomnilniških
tokov, zapre izhod strežnika brez rezultata dokončanja in odpre novo
povezavo. Preveri `SubscriptionLost`, ponovno poslušanje, svež posnetek
po spregledani spremembi, brez ponovnega predvajanja dogodkov in dostavo novih dogodkov.
Testi ponovnih poskusov usmerijo strežnik prek `recording_relay` iz
`wire_recorder.py`, zavržejo prvi `add_task` odgovor in ponovijo poskus z možnostjo
in `operation_key`. Test dokumentiranega odjemalca zažene odjemalca stdio kot
podproces z `--record`in nato preveri zabeleženo sled.

## Zabeležite sled komunikacije

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Če želite zabeležiti katerega koli strežnika stdio v katerem koli jeziku, postavite zapisovalnik pred njegov
ukaz: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Glejte [Ločite tok poslušanja od toka klicev](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->