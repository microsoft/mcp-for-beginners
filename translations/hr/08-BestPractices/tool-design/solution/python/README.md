# Izrada alata u Pythonu

> Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Izradite sustav za obradu narudžbi čije alate model može odabrati, a klijent ih može
provjeriti prije nego što im povjeruje. Najprije pročitajte [pregled lekcije](../../README.md) prvo.

## Preduvjeti i postavljanje

Koristite Python 3.13.17. U ovom direktoriju:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Na macOS-u/Linuxu aktivirajte pomoću `source .venv/bin/activate` umjesto toga.
`requirements.txt` zaključava MCP SDK 2.3.0, kao i verzije Pydantica i `jsonschema`
verzije koje razrješava, pa generirane sheme i hash-vrijednosti u
`tool_pins.json` ostaju stabilne.

## Pokretanje

```powershell
python -W error demo.py
python pin_tools.py --check
```

Demo se povezuje s `server.py` i `untrusted_server.py` unutar procesa te ispisuje
JSON izvješće. Usporedite ga s [očekivanim izlazom](../../README.md#run-the-lab).
Provjera zaključanih verzija ispisuje `All 4 tool definitions match their pins.` i završava s
kodom 0. Završava kodom 1 ako je promijenjena definicija alata ili redoslijed alata.

Za pokretanje sustava za obradu narudžbi preko stdio-a, primjerice pomoću MCP Inspectora, upotrijebite:

```powershell
python server.py
```

Ako promijenite naziv, naslov, opis, sheme ili napomene alata namjerno
pregledajte novu definiciju, a zatim pokrenite `python pin_tools.py` kako biste ponovno zapisali
`tool_pins.json`.

## Provjera

```powershell
python -W error -m unittest -v test_tool_design
```

Očekujte 37 uspješnih testova. Većina se izravno povezuje s poslužiteljem unutar procesa. Jedan
pokreće se `server.py` dvaput kao stdio podproces kako bi se provjerilo da je popis alata
jednak nakon ponovnog pokretanja. Mrežni test blokira DNS upite, povezivanja utičnica izvan povratne petlje
i dohvaćanja URL-ova dok provjerava udaljene `$ref` vrijednosti.

Ako imate `pytest` instaliran, pokreće isti skup testova:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->