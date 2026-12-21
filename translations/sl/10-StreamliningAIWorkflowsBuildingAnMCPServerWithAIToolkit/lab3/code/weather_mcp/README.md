# Strežnik Weather MCP

Spoznajte tipizirana orodja, vire in pozive.
Ta lekcija uporablja [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Uporabite CPython **3.13.17**, MCP SDK **2.3.0**, izbirni debugpy **1.8.22**,
in izbirni Inspector **2.18.0**. Vremenski podatki so deterministični testni podatki,
ne pa sprotna napoved; račun za zunanjo vremensko storitev ni potreben.

To je izvedljivi spremljevalni projekt za [Vajo 3](../../README.md). Orodje izvede
poizvedbo o vremenu, vir pojasnjuje testne podatke, poziv pa modelu poda
ponovljivo zahtevo.

## Namestitev in zagon

V tem imeniku v PowerShellu zaženite:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Strežnik naj deluje. Njegova končna točka je `http://127.0.0.1:3001/mcp`.
Če želite namesto tega uporabiti stdio, zaženite `& $python .\src\__init__.py stdio` prek odjemalca MCP; standardni izhod je namenjen izključno sporočilom protokola. Strežnik HTTP zaustavite s
Ctrl+C, ko končate.
Za uv nastavite

na kratko namensko pot, na primer `UV_PROJECT_ENVIRONMENT` na primer
`$env:TEMP\mcp10-weather-uv`Če želite uporabiti potrjeno tranzitivno razrešitev, zaženite
`uv sync --frozen --extra dev
--python 3.13.17`, nato `uv run --frozen python src/__init__.py http`.
Oglejte si [opombe za nastavitev modula in platformo](../../../README.md#install-and-test-the-complete-module).

## Preizkusite vse zmožnosti

Upoštevajte [skupna navodila za nastavitev Inspectorja](../../../inspector/README.md) namesto
namestitve starega svežnja odvisnosti Inspector 2.0. Ta ni obvezen in ni
del izvajalnih odvisnosti strežnika.

| Operacija | Vhod | Pričakovani rezultat |
| --- | --- | --- |
| `server/discover` | Brez argumentov | Vključuje `2026-07-28` in identiteto strežnika |
| `tools/list` | Brez argumentov | `get_weather` s shemama vhoda in izhoda |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`in vir sintetičnih podatkov |
| `resources/read` | `weather://guide` | Pojasnjuje testne podatke |
| `prompts/get` | `weather_report`, Seattle | Opozorilo glede sintetičnih podatkov |

Pred branjem naštejte vire in pozive. Prazne lokacije vrnejo
rezultat orodja z `isError: true`; manjkajoči viri povzročijo napako JSON-RPC
`-32602`. SDK zagotovi zahtevane `resultType`, metapodatke identitete in
namige za predpomnilnik brez serializacije protokola po meri.

Za Agent Builder ročno dodajte lokalno končno točko Streamable HTTP in
izberite svojo razpoložljivo uvedbo. Nobena `.aitk` konfiguracija ali samodejna
povezava ni zagotovljena. Agent, gostovan v oblaku, ne more dostopati do vašega strežnika loopback.

## Odpravljanje napak in preizkušanje

Zaustavite obstoječi poslušalnik, v VS Code izberite to okolje in zaženite:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Priključite razhroščevalnik Python na `127.0.0.1:5678`, nastavite prekinitveno točko v `get_weather`,
in Inspector povežite ločeno. Vnaprej nastavljene sestavljene konfiguracije zagona ni. Za samodejno preverjanje namestite
preizkusno okolje v korenu modula
[nato iz imenika modula zaženite:](../../../README.md#install-and-test-the-complete-module),
Preizkusi prek pravega SDK-ja preverijo vremensko orodje, vir in poziv.

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Vizualno razhroščevanje in povezave z Agent Builderjem zahtevajo interaktivno preverjanje.
Vizualno razhroščevanje in povezave z Agent Builderjem zahtevajo interaktivno preverjanje.

## Varna konfiguracija HTTP

Nastavite `PORT` pred zagonom, da izberete druga vrata, in posodobite URL odjemalca.
Strežnik sprejema samo ustrezno zankočno glavo Host/in Origin. Nima
preverjanja pristnosti: ne objavljajte ga prek tunela in ga ne vežite na javni naslov.
Za avtorizacijo, TLS, izolacijo in dovoljenja za posamezne uporabnike v produkciji glejte
mejo [uvajanja](../../../README.md#connect-and-deploy-safely).

## Odpravljanje težav

- Če se poslušalnik ne more zagnati, ker so vrata 3001 zasedena, zaustavite drug
  strežnik ali nastavite `PORT` in posodobite URL odjemalca.
- Če se Inspector ne more povezati, preverite, ali strežnik deluje in ali ste
  za naslov loopback izbrali HTTP oziroma za ukaz Python stdio.
- Če orodje sporoči neveljavno lokacijo, navedite neprazen niz z največ
  120 znaki. Manjkajoči vir je napaka protokola, ne vremenski podatek.

Vrnite se na [Vajo 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->