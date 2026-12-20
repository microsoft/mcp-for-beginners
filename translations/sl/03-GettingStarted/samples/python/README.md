# Primer kalkulatorja MCP v Pythonu

Ta lekcija je namenjena različici [specifikacije MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Uporabite CPython **3.13.17** in **mcp==2.3.0**.

Ta izbirni primer spremlja lekcijo [vaš prvi strežnik](../../01-first-server/README.md).
Izpostavlja štiri aritmetična orodja prek lokalne povezave stdio; ne
zahteva storitve umetne inteligence ali ključa API.

## Kaj se boste naučili

Zaženite lokalni kalkulator in ugotovite, kako sporoči neveljavno deljenje.

## Predpogoji

Oglejte si zgornjo lekcijo o prvem strežniku in uporabite CPython 3.13.17 ter
Python SDK.

## Nastavitev in zagon

V tem imeniku zaženite:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

V sistemih macOS ali Linux aktivirajte z `source .venv/bin/activate`.
Strežnik čaka na sporočila JSON-RPC na standardnem vhodu. Sodobnega gostitelja MCP konfigurirajte z
izvedljivo datoteko Pythona iz tega okolja in absolutno potjo do skripta.
Običajno je, da proces čaka na odjemalca, namesto da bi prikazal spletno stran.
Pritisnite Ctrl+C, da ga ustavite.

## Kaj se boste naučili in preverili

SDK ustvari sheme za `add`, `subtract`, `multiply`, in `divide`.
Vsaka shema opisuje pričakovane vhode orodja. Pri stdio odjemalec in
strežnik komunicirata prek standardnega vhoda in izhoda.
Deljenje z nič povzroči `isError: true`; ne vrne niza, ki bi dajal vtis uspeha.
Primer uporablja odkrivanje in metapodatke, ki so del SDK-ja, ne pa prilagojenih ovojnih
plasti za tokove, ki vstavijo različice ali preoblikujejo odzive z napakami.

V korenu repozitorija zaženite:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Oglejte si [skupno preskusno matriko](../../tests/python/README.md) za preverjanje protokola
in omejitev. `test_calculator.py` se izvaja tudi samostojno s pytest.

## Odpravljanje težav

Če Python ne more uvoziti `mcp`, aktivirajte navidezno okolje in namestite
`requirements.txt` iz tega vzorčnega imenika. Če `pytest` manjka, namestite
zgoraj navedene zahteve za preskušanje. Gostitelj naj strežnik zažene kot podproces stdio,
namesto da bi se povezal z vrati HTTP.

Vzorec izvorne kode: [uradna orodja SDK](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Preverite svoje razumevanje

Kaj se zgodi, ko je delitelj enak nič? Orodje vrne rezultat z napako.

## Povzetek

Lokalni strežnik izpostavlja štiri aritmetična orodja in zavrne deljenje z nič.

## Kaj sledi

Nadaljujte z lekcijo [o svojem prvem odjemalcu](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->