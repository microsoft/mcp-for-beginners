# Pokrenite ilustrativne scenarije

Ova lokalna aplikacija provjerava dohvat referenci korisničke podrške,
dohvat slučajeva za zdravstvenu obuku i financijske izračune putem
službenog MCP Python SDK-a. Svi su podaci za testiranje izmišljeni. Ne poziva model,
ne šalje zahtjev za podršku ni pristupa elektroničkom zdravstvenom kartonu (EHR), ne donosi financijsku
odluku niti koristi vanjsku uslugu.

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ovo je lokalna vježba za lekciju [Pouke iz rane primjene](../../README.md).
Odvojite 10–15 minuta za pokretanje i pregled, ne računajući instalaciju Pythona i
preuzimanje ovisnosti.

Lekcija na višoj razini objašnjava stdio, JSON-RPC, sheme i druge pojmove MCP-a.
U Pythonu dekorator registrira funkciju na poslužitelju, a model Pydantic
opisuje i provjerava strukturirane podatke.

## Ciljevi učenja

- Pokrenite klijent i prepoznajte rezultate triju sintetičkih alata.
- Objasnite zašto dohvaćeni upit sam po sebi ne osigurava ljudski pregled.

## Preduvjeti

- Python 3.10 ili noviji; osnovna verzija za primjer je CPython `3.13.17`.
- `mcp==2.3.0`, zaključan u `requirements.txt`.
- `pytest==9.2.0` za testove, zaključan u `requirements-test.txt`.

Verzije SDK-a i protokola odvojene su.

## Instalacija i pokretanje

Otvorite terminal u korijenu repozitorija, a zatim prijeđite u direktorij primjera:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

U PowerShellu na sustavu Windows:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

Na sustavu macOS ili Linux prijeđite u `07-LessonsfromEarlyAdoption/samples/python`,
upotrijebite `python3` za stvaranje okruženja, pokrenite `export PYTHONUNBUFFERED=1`, a zatim
zamijenite `.\.venv\Scripts\python.exe` s `./.venv/bin/python`.
Nisu potrebne vjerodajnice. Klijent pokreće i zatvara podproces stdio
i ne ostavlja mrežnu uslugu koja osluškuje.

Ako je pokretanje uspješno, klijent ispisuje JSON koji sadrži sljedeće vrijednosti, među
ostalim poljima:

| Polje | Očekivana vrijednost |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Testna naredba trebala bi završiti s pozitivnim brojem uspješno položenih testova i bez
pogrešaka. Klijent poziva tri alata, čita resurs i dohvaća upit za pregled u jednom pokretanju; ne poziva model.
u jednom pokretanju; ne poziva model.

Pokrenite `server.py` izravno samo kad priključujete MCP klijent stdio. Čeka
JSON-RPC na stdin-u; to nije interaktivna terminalska aplikacija. Nikad ne ispisujte
dijagnostičke poruke na stdout jer taj tok prenosi poruke protokola.

## Otklanjanje poteškoća

- **Python nije pronađen:** Instalirajte Python i ponovno otvorite terminal; upotrijebite
  `python --version` (ili `python3 --version` na sustavu macOS/Linux) da biste to provjerili.
- **Ovisnost se ne može instalirati:** Provjerite mrežnu vezu i dostupnost
  paketa, a zatim ponovno pokrenite naredbu za instalaciju u direktoriju primjera. Datoteke
  sa zahtjevima zaključavaju izravne ovisnosti, ali ne i sve prijelazne pakete.
- **Modul nije pronađen:** Pokrenite naredbe za instalaciju i klijenta pomoću Pythona iz
  virtualnog okruženja, a ne sistemskog interpretera.
- **Čini se da poslužitelj čeka:** Zaustavite izravno pokrenuti `server.py` pomoću
  Ctrl+C i umjesto toga pokrenite `client.py` . Poslužitelj očekuje poruke protokola na
  stdin-u, a ne upisane naredbe.
- **`server/discover` istekne vremensko ograničenje:** Provjerite je li `PYTHONUNBUFFERED=1` postavljen u
  terminalu i pokušajte ponovno pokrenuti klijent. Nije poznato hoće li to pomoći: SDK ne
  prosljeđuje tu varijablu podprocesu poslužitelja, a vremenska ograničenja događala su se i
  kad je bila postavljena. Ako se problem nastavi, zabilježite cijelu pogrešku, verziju Pythona
  i verzije instaliranih paketa. Nezaključane prijelazne ovisnosti mogu se razlikovati
  među instalacijama.
- **Test ne prolazi ili se izlaz razlikuje:** Provjerite verzije Pythona i instaliranog SDK-a
  te pročitajte prijavljenu pogrešku.

## Pregled implementacije

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) registrira alate, resurs i upit pomoću
`MCPServer` dekoratora. Modeli Pydantic stvaraju sheme strukturiranog izlaza alata.
Vrste u `Literal` Pythonu ograničavaju ulazne podatke za podršku i zdravstvo na određene
vrijednosti; sheme decimalnih nizova ograničavaju financijske ulazne podatke. Poslužitelj vraća
izričite pogreške alata za nevaljane ulazne podatke. Napomene o alatima opisuju ponašanje,
ali ne dodjeljuju niti provode dopuštenja.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) upotrebljava vlastiti `sys.executable` okoliša za
podproces. U ovom SDK-u samo prikvačeni način rada klijenta omogućuje sintetičko otkrivanje,
stoga izričito šalje `server/discover`, provjerava vraćene verzije
i preuzima stvarni rezultat. Ne prihvaća se nikakav predmemorirani rezultat otkrivanja kao dokaz.

[testovi/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) obuhvaćaju obje teme podrške,
slučaj iz zdravstva, sve oglašene primitive, točne granice gubitka i zaokruživanja,
nevaljane argumente, resurs koji nedostaje `-32602`, dokumentirani
klijent, metapodatke sirovog modernog rezultata i nepodržanu verziju `-32022`.

## Podrijetlo i ograničenja

Registracija se temelji na službenom izvornom kodu na
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Primjer alata i resursa](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Primjer upita](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Implementacija klijenta](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Implementacija otkrivanja i preuzimanja](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Primjeri iz domene i aritmetike izvorni su nastavni primjeri, nisu preuzeti iz
implementacija za korisnike ni kliničkih/ili financijskih modela. Testiran je samo lokalni stdio. Nisu testirani
HTTP, autentifikacija, implementacija, usmjeravanje modela, usklađenost, vanjski
poslužitelji ni izvođenje na sustavu koji nije Windows. Zastarjela
kompatibilnost SDK-a nije onemogućena niti obuhvaćena ovim testovima.

## Sažetak i sljedeći koraci

Vratite se na [tri scenarija](../../README.md#three-illustrative-scenarios)
i usporedite njihove opise s izlazom. Primjer dohvaća sintetičke
podatke i upit za pregled; ne provodi odobravanje niti poziva model. Zatim
riješite provjeru znanja u lekciji na višoj razini.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->