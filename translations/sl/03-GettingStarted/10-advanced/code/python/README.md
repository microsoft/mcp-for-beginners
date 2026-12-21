# Registrirajte orodja Python s shemami

Ta lekcija je namenjena specifikaciji [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zaženite nizkonivojski strežnik Python, ki opisuje in preverja argumente orodja.
Shema opisuje pričakovana imena in vrste argumentov.

## Kaj se boste naučili

Registrirati orodje s shemo in ga poklicati iz odjemalca MCP.

## Predpogoji

Uporabite CPython **3.13.17** in **mcp==2.3.0**.

## Nastavitev in zagon

Iz tega imenika:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

V sistemu macOS ali Linux ga aktivirajte z `source .venv/bin/activate`.
Odjemalec zažene nizkonivojski strežnik stdio in pokliče `add(5, 3)`.
Izhod navede `add` kot orodje, vsebina rezultata pa vsebuje `8.0`.

## Kaj se naučite

`tools/schema.py` določa vhodni model z uporabo Pydantic, Pythonove podatkovne
knjižnice za preverjanje veljavnosti;
`tools/add.py` poveže shemo z njenim obravnavalnikom. Strežnik oglašuje
celoten `model_json_schema()` namesto da bi ročno znova sestavljali shemo z izgubo informacij.
Registrira obravnavalnike SDK `on_*` in pri neveljavnih vhodnih podatkih vrne napake orodja.

Zaženite [skupne teste za Python](../../../tests/python/README.md) iz
korenske mape repozitorija. Preverjajo odkrivanje, pravilne in neveljavne klice, stabilnost seznama
ter izvajanje odjemalca zunaj tega imenika.

Vzorec izvorne kode: [uradni vodnik za nizkonivojski strežnik](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Odpravljanje težav

Če Python ne more uvoziti `mcp` ali `pydantic`, aktivirajte navidezno okolje in
znova zaženite `python -m pip install -r requirements.txt` iz tega imenika.

## Preverite svoje razumevanje

Zakaj navesti celotno vhodno shemo? Odjemalcem pove, katere argumente orodje
sprejema, in omogoča preverjanje veljavnosti.

## Povzetek

Strežnik preverja argumente orodja glede na shemo in obravnava vsak klic.

## Kaj sledi

Vrnite se k [lekciji za napredne strežnike](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->