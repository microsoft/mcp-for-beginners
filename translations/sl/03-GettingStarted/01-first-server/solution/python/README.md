# Prvi strežnik MCP v Pythonu

Ta lekcija sledi [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ustvarite lokalni strežnik, ki ponuja aritmetična orodja in vir za pozdrav.
Strežnik uporablja standardni vhod in izhod (stdio) za izmenjavo strukturiranih
sporočil JSON-RPC z odjemalcem.

## Kaj se boste naučili

Zaženite strežnik stdio in povežite odjemalca z njegovimi orodji in virom.

## Predpogoji

Uporabite CPython **3.13.17** in uradni Python SDK **mcp==2.3.0**.

## Nastavitev in zagon

V tem imeniku ustvarite in aktivirajte virtualno okolje:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

V sistemu macOS ali Linux ga aktivirajte z `source .venv/bin/activate` namesto tega.
Strežnik čaka na sporočila JSON-RPC na stdin; pričakovano je, da je terminal nedejaven.
Pritisnite Ctrl+C, da ga ustavite. Če želite preizkusiti primer odjemalca, odprite drugi terminal,
aktivirajte isto virtualno okolje in zaženite iz tega imenika:

```sh
python ../../../02-client/client_example_python.py
```

Odjemalec zažene svoj strežnik, ga odkrije, pokliče `add` in `subtract`,
ter prebere `greeting://World`. Njegov izpis vključuje rezultate `8` in `6` ter
pozdrav `Hello, World!`. Pot do strežnika določi neodvisno od vašega
trenutnega imenika. Ko končate, prvi strežnik ustavite posebej.

## Kaj se boste naučili

`MCPServer` izpelje sheme orodij iz namigov tipov in registrira dinamično
predlogo vira. Shema opisuje pričakovane vhode orodja; predloga vira
vključuje spremenljivko, kot je `{name}` v `greeting://{name}`. Namig za tip
kot je `a: int`, določa pričakovani Pythonov tip vrednosti. SDK poskrbi za
odkrivanje, metapodatke zahtevka (informacije, ki spremljajo zahtevo)in napake.
Adapter po meri za tok protokola ali rokovanje pri inicializaciji ni potrebno.

V korenskem imeniku repozitorija upoštevajte
[skupna navodila za testiranje Pythona](../../../tests/python/README.md).
Ta preverijo dejanski strežnik stdio, obe orodji, predlogo vira,
neveljavne argumente, deterministične sezname, namige predpomnilnika in nepodprte različice.

Vzorec izvorne kode: [prvi koraki z uradnim SDK-jem](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Odpravljanje težav

Če odjemalec ne more uvoziti `mcp`, aktivirajte okolje, v katerega ste namestili
zahteve. Če je strežnik videti nedejaven, je to pričakovano, dokler odjemalec
ne pošlje zahteve prek stdio.

## Preverite svoje razumevanje

Ali primer odjemalca potrebuje strežnik, ki ste ga zagnali v prvem terminalu?
Ne. Zažene svoj strežniški proces.

## Povzetek

Strežnik prek stdio ponuja aritmetična orodja in vir za pozdrav.

## Kaj sledi

Nadaljujte z [svojim prvim odjemalcem](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->