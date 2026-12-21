# Registreeri Pythoni tööriistad skeemidega

Selle õppetunni sihtversioon on [MCP spetsifikatsioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käivita madala taseme Pythoni server, mis kirjeldab ja valideerib tööriista argumente.
Skeem kirjeldab eeldatavaid argumentide nimesid ja tüüpe.

## Mida õpid

Registreeri tööriist skeemiga ja kutsu seda MCP-kliendist.

## Eeltingimused

Kasuta CPythonit **3.13.17** ja **mcp==2.3.0**.

## Seadistamine ja käivitamine

Sellest kataloogist:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

macOS-is või Linuxis aktiveeri keskkond käsuga `source .venv/bin/activate`.
Klient käivitab madala taseme stdio-serveri ja kutsub `add(5, 3)`.
Väljundis kuvatakse `add` tööriist ning tulemuse sisu sisaldab `8.0`.

## Mida õpid

`tools/schema.py` määratleb sisendmudeli Pydanticu abil, mis on Pythoni andmete
valideerimise teek;
`tools/add.py` seob skeemi selle käsitlejaga. Server avalikustab
täieliku `model_json_schema()` selle asemel, et kaotustega skeemi käsitsi uuesti koostada.
See registreerib SDK `on_*` käsitlejad ja tagastab vigaste sisendite korral tööriista vead.

Käivita [ühised Pythoni testid](../../../tests/python/README.md) hoidla
juurkataloogist. Need kontrollivad avastamist, korrektseid ja vigaseid väljakutseid, loendi
stabiilsust ning kliendi käivitamist väljaspool seda kataloogi.

Lähtekoodi muster: [ametlik madala taseme serveri juhend](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Tõrkeotsing

Kui Python ei saa importida `mcp` või `pydantic`, aktiveeri virtuaalkeskkond ja
käivita uuesti `python -m pip install -r requirements.txt` sellest kataloogist.

## Kontrolli oma arusaamist

Miks anda täielik sisendskeem? See ütleb klientidele, milliseid argumente tööriist
aktsepteerib ja võimaldab valideerimist.

## Kokkuvõte

Server valideerib tööriista argumendid skeemi alusel ja käsitleb iga väljakutset.

## Mis edasi

Naase [edasijõudnutele mõeldud serveri õppetunni juurde](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->