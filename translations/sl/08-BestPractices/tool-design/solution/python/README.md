# Zasnova orodij v Pythonu

> Ta lekcija sledi [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zgradite sistem za obdelavo naročil, katerega orodja lahko model izbira, odjemalec pa jih lahko
preveri, preden jim zaupa. Preberite [pregled lekcije](../../README.md) najprej.

## Predpogoji in nastavitev

Uporabite Python 3.13.17. V tem imeniku:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V sistemu macOS/Linux aktivirajte z `source .venv/bin/activate` namesto tega.
`requirements.txt` določa različico MCP SDK 2.3.0 ter različici Pydantic in `jsonschema`
ki ju ta razreši, tako da ustvarjene sheme in zgoščene vrednosti v
`tool_pins.json` ostanejo nespremenjene.

## Zaženite

```powershell
python -W error demo.py
python pin_tools.py --check
```

Predstavitev se poveže z `server.py` in `untrusted_server.py` v istem procesu ter izpiše
poročilo JSON. Primerjajte ga s [pričakovanim izhodom](../../README.md#run-the-lab).
Preverjanje zaklenjenih različic izpiše `All 4 tool definitions match their pins.` in se konča z
izhodno kodo 0. Konča se z izhodno kodo 1, če se spremeni definicija katerega koli orodja ali vrstni red orodij.

Če želite sistem za obdelavo naročil zagnati prek stdio, na primer z MCP Inspector, uporabite:

```powershell
python server.py
```

Če namenoma spremenite ime, naslov, opis, sheme ali opombe orodja,
preglejte novo definicijo, nato zaženite `python pin_tools.py` da prepišete
`tool_pins.json`.

## Preverjanje

```powershell
python -W error -m unittest -v test_tool_design
```

Pričakujte 37 uspešno opravljenih testov. Večina se poveže neposredno s strežnikom v istem procesu. Eden
se zažene `server.py` dvakrat kot podproces stdio, da preveri, ali je seznam orodij
enak po ponovnem zagonu. Omrežni test blokira poizvedbe DNS in povezave prek vtičnic, ki niso povratne zanke
ter pridobivanje URL-jev, medtem ko preverja oddaljene `$ref` vrednosti.

Če imate `pytest` nameščen, zažene isti nabor testov:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->