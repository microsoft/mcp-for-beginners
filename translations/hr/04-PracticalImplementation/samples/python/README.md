# Praktični Pythonov poslužitelj i klijent

Ova je lekcija usklađena sa specifikacijom [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Upotrijebite CPython `3.13.17`, službeni `mcp` SDK `2.3.0`i pytest `9.2.0`.
Ovo je jedna od mogućnosti u [lekciji o praktičnoj implementaciji](../../README.md):
za lekciju, ne računajući postavljanje i preuzimanja, odvojite 60–120 minuta. Trebali biste
znati pokretati Python te razumjeti alate i resurse.
Pokrenut ćete klijent, pratiti poziv alata i razlikovati prompt od
odgovora modela.
SDK je biblioteka za izradu MCP aplikacije. Predložak resursa
opisuje skup adresa resursa, kao što je `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) izlaže sljedeće značajke:

| Vrsta | Naziv ili URI | Namjena |
| --- | --- | --- |
| Alat | `completion` | Vratiti simulirani odgovor iz `demo-model` |
| Alat | `add` | Zbrojiti dva cijela broja |
| Resurs | `models://` | Opisati lokalni demonstracijski model |
| Predložak resursa | `greeting://{name}` | Vratiti personalizirani pozdrav |
| Prompt | `review_code` | Sastaviti prompt za pregled koda |

Ne kontaktira se nijedan pružatelj modela. Parametri temperature i broja tokena
ilustrativni su ulazi, a ne dokaz stvarnog generiranja ili upotrebe modela.
Tokeni su dijelovi teksta koje model upotrebljava; temperatura obično utječe na
raznolikost odgovora modela. Nijedna od tih postavki ne mijenja ovu simulaciju.

## Instalacija i pokretanje

Iz ovog direktorija, pomoću ciljnog Pythonova interpretera:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) pokreće i zatvara vlastiti podproces poslužitelja pomoću
istog Pythonova interpretera. Nemojte pokretati drugi poslužitelj u zasebnom terminalu.
Ispisuje JSON koji sadrži otkrivenu verziju, nazive alata, zbroj, `12`,
simulirani dovršetak, opis modela, pozdrav i prompt za pregled.
Primjerice, pronađite `"sum": "12"` i `"greeting": "Hello, MCP Explorer!"`.

Ako je aktivacija blokirana, pokrenite
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
a zatim `.\.venv\Scripts\python.exe client.py` bez aktivacije. Za testove u nastavku upotrijebite
isti interpreter. Ako uvoz ne uspije, provjerite je li instalacija
uspjela za interpreter koji pokreće klijent.

**Ograničenje sustava Windows:** Tijekom testiranja s Pythonom isteklo je vrijeme za otkrivanje
`3.13.14` i `mcp` `2.3.0`. Gornja postavka onemogućuje međuspremanje izlaza klijenta, no
SDK ne prosljeđuje `PYTHONUNBUFFERED` poslužiteljskom podprocesu. Da biste onemogućili međuspremanje izlaza
tog procesa, izričito konfigurirajte `env={"PYTHONUNBUFFERED": "1"}` u
`StdioServerParameters` ili dodajte `-u` ispred skripte poslužitelja u njegove Pythonove
argumente. Nijedna od tih promjena nije provjereno rješenje za istek vremena pri dohvaćanju stranica.

Da biste drugom klijentu stdio omogućili pokretanje poslužitelja, konfigurirajte `python server.py`.
Izravnim pokretanjem te naredbe čeka se MCP poruke putem standardnog
ulaza/izlaza (stdio). Zapisnici poslužitelja šalju se na standardni izlaz za pogreške (stderr), nikad na
standardni izlaz (stdout), kojim se prenose poruke protokola. U ovom primjeru nema udaljenog
poslušatelja ni OAutha. OAuth je okvir za dodjelu pristupa
uslugama.

## Razumijevanje otkrivanja u trenutačnom protokolu

Otkrivanje klijentu omogućuje da sazna što poslužitelj podržava. Klijent odabire
`mode="2026-07-28"` pa ne može neprimjetno upotrijebiti stariju
verziju. U SDK-u `2.3.0`odabir verzije ujedno unaprijed popunjava lokalni rezultat otkrivanja
Samostalni poziv `session.discover()` može vratiti taj spremljeni rezultat
bez upita poslužitelju. Da bi provjerio stvarni poslužitelj, klijent šalje
`session.send_discover`, provjerava odgovor, provjerava ponuđenu verziju
i zatim upotrebljava taj odgovor.

Naknadni zahtjevi prenose verziju protokola i metapodatke klijenta, odnosno
informacije koje identificiraju klijenta. U ovom suvremenom tijeku nema razmjene `initialize` /
`notifications/initialized` informacija.

## Pokretanje testova

```powershell
python -m pytest -q tests
```

Pet provjera pokreće stvarne SDK poslužitelje, provjerava sve značajke, odbacuje
nepodržane modele i neispravne argumente, izvršava oba dokumentirana klijenta
te provjerava metapodatke sirovih rezultata stdio i pogreške nepodržane verzije.
Skup testova obuhvaća i
[poslužitelj i klijent za dohvaćanje stranica](../../pagination/README.md), uključujući sve
stranice, zastarjele i nevaljane pokazivače te resurse koji nedostaju.

## Pregled poslužitelja

Slijedite upute za postavljanje [sučelja Inspector CLI](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Ostavite virtualno okruženje aktivnim kako bi Inspector pokrenuo isti interpreter
i instalirani SDK.

## Provjera i nastavak

Pronađite `add` u [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) i njegov poziv u [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Zašto `review_code` sam po sebi nije pregled koda? Vraća prompt; ne
poziva model.

Klijent otkriva poslužitelj i upotrebljava njegove alate, resurse i prompt.
taj
taj [vježba lekcije](../../README.md#exercise) ili isprobajte
[dohvaćanje stranica](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->