# Vremenski MCP poslužitelj

Naučite koristiti tipizirane alate, resurse i promptove.
Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Koristite CPython **3.13.17**, MCP SDK **2.3.0**, neobavezni debugpy **1.8.22**,
i neobavezni Inspector **2.18.0**. Vremenski su podaci deterministički testni podaci,
a ne prognoza uživo; nije potreban vanjski vremenski račun.

Ovo je izvršivi prateći materijal uz [Vježbu 3](../../README.md). Alat izvršava
pretraživanje vremena, resurs objašnjava testne podatke, a prompt daje
ponovno upotrebljiv zahtjev za model.

## Instalacija i pokretanje

Iz ovog direktorija u PowerShellu:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Ostavite poslužitelj pokrenut. Njegova je krajnja točka `http://127.0.0.1:3001/mcp`.
Umjesto toga, za stdio pokrenite `& $python .\src\__init__.py stdio` putem MCP
klijenta; stdout je rezerviran za poruke protokola. Zaustavite HTTP poslužitelj pomoću
Ctrl+C kada završite.

Za uv postavite `UV_PROJECT_ENVIRONMENT` na kratku, namjensku putanju, primjerice
`$env:TEMP\mcp10-weather-uv`Da biste koristili predanu tranzitivnu razradu ovisnosti, pokrenite
`uv sync --frozen --extra dev
--python 3.13.17`, a zatim `uv run --frozen python src/__init__.py http`.
Pogledajte [napomene o postavljanju modula i platformama](../../../README.md#install-and-test-the-complete-module).

## Isprobajte sve mogućnosti

Slijedite [zajedničke upute za postavljanje Inspectora](../../../inspector/README.md) umjesto
instaliranja starog paketa ovisnosti za Inspector 2.0. On nije obavezan i nije
dio ovisnosti o kojima poslužitelj ovisi tijekom izvođenja.

| Operacija | Ulaz | Očekivani rezultat |
| --- | --- | --- |
| `server/discover` | Bez argumenata | Uključuje `2026-07-28` i identitet poslužitelja |
| `tools/list` | Bez argumenata | `get_weather` s ulaznim i izlaznim shemama |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`, i izvor sintetičkih podataka |
| `resources/read` | `weather://guide` | Objašnjava testne podatke |
| `prompts/get` | `weather_report`, Seattle | Napomena o sintetičkim podacima |

Navedite resurse i promptove prije nego što ih pročitate. Prazne lokacije daju
rezultat alata s `isError: true`; za nedostajuće resurse koristi se pogreška JSON-RPC-a
`-32602`. SDK pruža obavezne `resultType`, metapodatke identiteta i
savjete za predmemoriranje, bez prilagođene serijalizacije protokola.

Za Agent Builder ručno dodajte lokalnu krajnju točku Streamable HTTP i
odaberite vlastitu dostupnu implementaciju. Nije osigurana `.aitk` konfiguracija ni automatsko
povezivanje. Agent u oblaku ne može pristupiti vašem poslužitelju na loopback adresi.

## Otklanjanje pogrešaka i testiranje

Zaustavite postojeći proces koji osluškuje, odaberite ovo okruženje u VS Codeu i pokrenite:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Priključite Python Debugger na `127.0.0.1:5678`, postavite točku prekida u `get_weather`,
i zasebno povežite Inspector. Nema unaprijed konfiguriranog profila složenog pokretanja. Za automatiziranu provjeru instalirajte
okruženje za testiranje u korijenu modula
[a zatim pokrenite iz direktorija modula:](../../../README.md#install-and-test-the-complete-module),
Testovi provjeravaju alat za vremensku prognozu, resurs i prompt putem stvarnog SDK-a.

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Vizualno otklanjanje pogrešaka i povezivanje s Agent Builderom zahtijevaju interaktivnu provjeru.
Konfiguriranje HTTP-a na siguran način

## Postavite

prije pokretanja da biste odabrali drugi port i ažurirajte URL klijenta. `PORT` Poslužitelj prihvaća samo odgovarajuća zaglavlja Host
/Origin za loopback adresu. Nema/autentikacije: nemojte ga izlagati putem tunela ni vezati uz javnu adresu.
Informacije o autorizaciji za produkciju, TLS-u, izolaciji i dopuštenjima po korisniku potražite u
ovoj
granici implementacije [Otklanjanje poteškoća](../../../README.md#connect-and-deploy-safely).

## Ako se poslužitelj ne može pokrenuti jer je port 3001 zauzet, zaustavite drugi

- poslužitelj ili postavite
  i ažurirajte URL klijenta. `PORT` Ako se Inspector ne može povezati, provjerite radi li poslužitelj i jeste li
- odabrali HTTP za loopback URL ili stdio za naredbu Python.
  Ako alat prijavi nevažeću lokaciju, navedite neprazan niz od najviše
- 120 znakova. Nedostajući resurs protokolarna je pogreška, a ne vremenski podatak.
  Vratite se na

Vježbu 3 [Vježbu 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->