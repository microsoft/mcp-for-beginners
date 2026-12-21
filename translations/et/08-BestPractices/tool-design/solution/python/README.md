# Tööriistade kujundamine Pythonis

> See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Koosta tellimuste halduslaud, mille tööriistade vahel saab mudel valida ja mida klient saab
enne nende usaldamist kontrollida. Loe [õppetunni ülevaadet](../../README.md) kõigepealt.

## Eeldused ja seadistus

Kasuta Python 3.13.17. Selles kataloogis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-is/Linuxis aktiveeri käsuga `source .venv/bin/activate` selle asemel.
`requirements.txt` fikseerib MCP SDK versioonile 2.3.0 ning Pydanticu ja `jsonschema`
versioonid, milleks see need lahendab, nii et genereeritud skeemid ja failis
`tool_pins.json` püsivad muutumatuna.

## Käivita

```powershell
python -W error demo.py
python pin_tools.py --check
```

Demorakendus loob ühenduse `server.py` ja `untrusted_server.py` protsessis ning väljastab
JSON-aruande. Võrdle seda [oodatava väljundiga](../../README.md#run-the-lab).
Versioonide fikseerimise kontroll väljastab `All 4 tool definitions match their pins.` ja lõpetab koodiga
0. See lõpetab koodiga 1, kui mõne tööriista määratlus või tööriistade järjestus on muutunud.

Tellimuste halduslaua käivitamiseks stdio kaudu, näiteks MCP Inspectoriga, kasuta:

```powershell
python server.py
```

Kui muudate tööriista nime, pealkirja, kirjeldust, skeeme või annotatsioone
teadlikult, vaadake uus määratlus üle ja käivitage seejärel `python pin_tools.py` et see ümber kirjutada
`tool_pins.json`.

## Kontrolli

```powershell
python -W error -m unittest -v test_tool_design
```

Eelda, et kõik 37 testi läbivad. Enamik loob ühenduse otse samas protsessis töötava serveriga. Üks
käivitab `server.py` kaks korda stdio-alamprotsessina, et kontrollida, kas tööriistade loend on
pärast taaskäivitamist sama. Võrgutest blokeerib DNS-päringud ja mitte-loopbacki
sokliühendused ning URL-ide laadimised, kui see kontrollib kaug `$ref` väärtusi.

Kui teil on `pytest` installitud, käivitab see sama testikomplekti:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->