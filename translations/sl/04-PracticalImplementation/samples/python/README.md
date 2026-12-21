# Praktični strežnik in odjemalec v Pythonu

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uporabite CPython `3.13.17`, uradni `mcp` SDK `2.3.0`in pytest `9.2.0`.
To je ena od možnosti v [lekciji o praktični implementaciji](../../README.md):
Za lekcijo si vzemite 60–120 minut, brez časa za namestitev in prenose. Morali
bi znati zagnati programe v Pythonu ter razumeti orodja in vire.
Zagnali boste odjemalca, spremljali klic orodja ter razlikovali med pozivom in
odgovorom modela.
SDK je knjižnica za izdelavo aplikacije MCP. Predloga vira
opisuje družino naslovov virov, na primer `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) omogoča te funkcije:

| Vrsta | Ime ali URI | Namen |
| --- | --- | --- |
| Orodje | `completion` | Vrni simuliran odgovor iz `demo-model` |
| Orodje | `add` | Seštej dve celi števili |
| Vir | `models://` | Opiši lokalni demonstracijski model |
| Predloga vira | `greeting://{name}` | Vrni prilagojen pozdrav |
| Poziv | `review_code` | Sestavi poziv za pregled kode |

Noben ponudnik modela ni kontaktiran. Parametra temperature in števila žetonov sta
ponazoritvena vnosa in ne dokaz dejanskega generiranja ali uporabe modela.
Žetoni so deli besedila, ki jih uporablja model; temperatura običajno vpliva na
raznolikost odgovorov modela. Nobena od teh nastavitev ne spremeni te simulacije.

## Namestitev in zagon

V tem imeniku uporabite ciljni tolmač Pythona:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) zažene in zapre lasten podproces strežnika z uporabo
istega tolmača Pythona. Ne zaganjajte drugega strežnika v ločenem terminalu.
Izpiše JSON z odkrito različico, imeni orodij, vsoto in `12`,
simuliranim dokončanjem, opisom modela, pozdravom in pozivom za pregled.
Poiščite na primer `"sum": "12"` in `"greeting": "Hello, MCP Explorer!"`.

Če je aktivacija blokirana, zaženite
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
nato pa `.\.venv\Scripts\python.exe client.py` brez aktivacije. Za
spodnje teste uporabite isti tolmač. Če uvoz ne uspe, preverite, ali je bila
namestitev uspešno izvedena za tolmač, ki poganja odjemalca.

**Omejitev v sistemu Windows:** Med testiranjem je odkrivanje poteklo pri Pythonu
`3.13.14` in `mcp` `2.3.0`. Zgornja nastavitev odjemalca prepreči medpomnjenje, vendar
SDK ne posreduje nastavitve `PYTHONUNBUFFERED` strežniškemu podprocesu. Če želite preprečiti medpomnjenje v
tem procesu, izrecno nastavite `env={"PYTHONUNBUFFERED": "1"}` v
`StdioServerParameters` ali dodajte `-u` pred strežniški skript v argumentih Pythona. Nobena od teh sprememb ni preverjena rešitev za časovne omejitve pri paginaciji.
Če želite, da drug odjemalec stdio zažene strežnik, nastavite

Če ta ukaz zaženete neposredno, čaka na sporočila MCP prek standardnega `python server.py`.
vhoda
in izhoda/(stdio) (. Dnevniki strežnika se izpisujejo na standardni izhod za napake)(stderr) (, nikoli pa na)standardni izhod
(stdout) (, po katerem se prenašajo sporočila protokola. Ta primer nima oddaljenega)poslušalnika ali OAuth. OAuth je ogrodje za dodeljevanje dostopa do
storitev.
Razumevanje odkrivanja v trenutnem protokolu

## Odkrivanje odjemalcu omogoča, da spozna zmogljivosti strežnika. Odjemalec izbere

različico, zato ne more neopazno uporabiti starejše
`mode="2026-07-28"` različice. V SDK
izbira različice vnaprej izpolni tudi lokalni rezultat odkrivanja `2.3.0`. Samostojen klic
lahko vrne shranjeni rezultat `session.discover()` brez poizvedbe strežniku. Če želi odjemalec preveriti dejanski strežnik, pošlje
, preveri odgovor in ponujeno različico,
`session.send_discover`nato pa uporabi ta odgovor.
Naslednje zahteve vsebujejo različico protokola in metapodatke odjemalca,

podatke, ki določajo odjemalca. V tem sodobnem toku ni
izmenjave. `initialize` /
`notifications/initialized` Zaženite teste

## Pet preverjanj zažene prave strežnike SDK, preizkusi vse funkcije, zavrne

```powershell
python -m pytest -q tests
```

nepodprte modele in nepravilne argumente, izvede oba dokumentirana odjemalca
ter preveri metapodatke neobdelanih rezultatov stdio in napake zaradi nepodprtih različic.
Zbirka testov vključuje tudi strežnik in odjemalca za
paginacijo
[, vključno z vsemi](../../pagination/README.md)stranmi, zastarelimi in neveljavnimi kazalci ter manjkajočimi viri.
Preglejte strežnik

## Upoštevajte

navodila za nastavitev CLI Inspector: [Virtualno okolje naj ostane aktivno, da Inspector zažene isti tolmač](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

in nameščeni SDK.
Preverite in nadaljujte

## Poiščite

v datoteki `add` server.py [in njegov klic v datoteki](../../../../../04-PracticalImplementation/samples/python/server.py) client.py [.](../../../../../04-PracticalImplementation/samples/python/client.py).
Zakaj `review_code` sama po sebi ni pregled kode? Vrne poziv, ne pa
klica modela.

Odjemalec odkrije strežnik in uporablja njegova orodja, vire ter poziv.
Odgovor z dokončanjem je simuliran, ne pa ustvarjen z modelom. Vrnite se
k [vaji lekcije](../../README.md#exercise) ali poskusite
[paginacijo.](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->