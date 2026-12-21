# Pythoni kalkulaatori MCP-näidis

See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kasuta CPythonit **3.13.17** ja **mcp==2.3.0**.

See valikuline näidis täiendab [teie esimest serverit](../../01-first-server/README.md).
See pakub kohaliku stdio-ühenduse kaudu nelja aritmeetikatööriista ega
nõua AI-teenust ega API-võtit.

## Mida õpid

Käivita kohalik kalkulaator ja vaata, kuidas see vigasest jagamistehtest teatab.

## Eeldused

Vaadake üle eespool olev esimese serveri õppetund ning kasutage CPython 3.13.17 koos MCP
Python SDK-ga.

## Seadistamine ja käivitamine

Sellest kataloogist:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

macOS-is või Linuxis aktiveerige keskkond käsuga `source .venv/bin/activate`.
Server ootab standard sisendist JSON-RPC-päringuid. Seadistage tänapäevane MCP-host kasutama
selle keskkonna Pythoni käivitatavat faili ja skripti absoluutset asukohta.
On täiesti tavaline, et protsess ootab kliendi ühendust ega kuva veebilehte.
Serveri peatamiseks vajutage Ctrl+C.

## Mida õpid ja kontrollid

SDK loob skeemid tööriistadele `add`, `subtract`, `multiply`, ja `divide`.
Iga skeem kirjeldab tööriista oodatavaid sisendeid. Stdio tähendab, et klient ja
server suhtlevad standardse sisendi ja väljundi kaudu.
Nulliga jagamine tagastab `isError: true`; see pole õnnestumisena näiv string.
Näidis kasutab SDK loomupärast avastamist ja metaandmeid, mitte kohandatud voo
ümbriseid, mis lisavad versiooniteavet või kirjutavad veavastuseid ümber.

Hoidla juurkataloogist:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Vaadake [ühist testmaatriksit](../../tests/python/README.md) protokollikatvuse
ja piirangute kohta. `test_calculator.py` käivitub iseseisvalt ka pytestiga.

## Tõrkeotsing

Kui Python ei saa importida `mcp`, aktiveerige virtuaalkeskkond ja installige
`requirements.txt` sellest näidiskataloogist. Kui `pytest` puudub, installige
eespool loetletud testimiseks vajalikud paketid. Host peaks käivitama serveri stdio-alamprotsessina, mitte ühenduma HTTP-pordiga.
Lähtekoodi muster:

ametlikud SDK tööriistad [Kontrolli oma arusaamist](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Mis juhtub, kui jagaja on null? Tööriist tagastab veatulemuse.

Kokkuvõte

## Kohalik server pakub nelja aritmeetikatööriista ja keeldub nulliga jagamisest.

Järgmiseks

## Jätka teemaga

teie esimene klient [.](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->