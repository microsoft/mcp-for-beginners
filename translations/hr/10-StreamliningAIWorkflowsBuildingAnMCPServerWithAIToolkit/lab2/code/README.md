# Uzorak agenta preglednika

Koristite CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, i neobavezni debugpy **1.8.22**.
Ova lekcija cilja [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Poslužitelj izravno koristi Playwright umjesto pokretanja vanjskog
MCP poslužitelja bez fiksirane verzije.

Ovo je izvršivi prateći primjer uz [Laboratorij 2](../README.md). Pokreće MCP
poslužitelj za objedinjenu stranicu i klijent koji poziva njegov jedini alat samo za čitanje.
Instalirajte Python 3.13.17 prije pokretanja naredbi u nastavku.

## Instalacija i pokretanje

Iz ovog direktorija u PowerShellu:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Zadana konfiguracija bez vjerodajnica koristi stdio. Izričito otkriva poslužitelj,
ispisuje protokol `2026-07-28`, a vraća sažetak stranice s naslovom
`MCP browser lesson` i tri naslova. Chromium navigira
`https://lesson.invalid/`, ali Playwright ispunjava taj zahtjev iz
`lesson.html`; svi se ostali mrežni zahtjevi prekidaju.

Za uv postavite `UV_PROJECT_ENVIRONMENT` na kratku namjensku putanju
`$env:TEMP\mcp10-browser-uv` prije sinkronizacije. Pokrenite ove naredbe:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Pogledajte
[napomene o postavljanju modula i platformama](../../README.md#install-and-test-the-complete-module).

## Koristite Streamable HTTP

U jednom terminalu vratite se u direktorij ovog uzorka i postavite `$python` na
interpreter za okruženje koje ste stvorili. Za pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Za uv postavite projektno okruženje na istu putanju koju ste upotrijebili za `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Pokrenite poslužitelj:

```powershell
& $python .\browser_server.py http
```

U drugom terminalu vratite se u direktorij ovog uzorka i postavite `$python` na
interpreter za okruženje koje ste stvorili. Za pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Za uv postavite projektno okruženje na istu putanju koju ste upotrijebili za `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Zatim pokrenite klijent u bilo kojem od tih okruženja:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` mijenja slušatelja i popis dopuštenih vrijednosti za Host/Origin zajedno. Ažurirajte i
URL klijenta. Poslužitelj se veže samo uz loopback; nemojte javno izlagati ovaj
poslužitelj za podučavanje bez autentifikacije. Zaustavite ga pomoću Ctrl+C kada završite.

## Neobavezno izvođenje zaključivanja putem Microsoft Foundryja

Koristite postojeću implementaciju koja podržava alate. Krajnja točka mora biti HTTPS
osnovni URL resursa, a ne URL projekta ili URL koji već završava s `/openai/v1/`.
Postavite vjerodajnice u terminalu ili odobrenom upravitelju tajni, nikad u izvornom
kodu. Na primjer:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Time se uključuje plaćeno zaključivanje. Klijent poziva
[API v1 chat-completions](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
s nazivom implementacije, asinkronim pozivima, bez automatskih ponovnih pokušaja zaključivanja
i ograničenom petljom alata. Ne koristi MCP Sampling ni zastarjelu krajnju točku GitHub Models
. Prijavite pogreške pružatelja umjesto da nedostajuće vjerodajnice
ili nedostupne implementacije zamijenite tvrdokodiranim modelom.

## Pregled, otklanjanje pogrešaka i testiranje

Upotrijebite [zajedničke upute za Inspector](../../inspector/README.md) s
`browser_server.py stdio` ili HTTP krajnjom točkom. Pozovite `inspect_lesson_page`
s `{}`. Ako Chromium nedostaje, dobit ćete pogrešku alata: pokrenite naredbu za instalaciju preglednika
umjesto da pretpostavite da je sistemski preglednik kompatibilan.

Za Python točke prekida odaberite ovo virtualno okruženje u VS Codeu i
pokrenite skriptu putem Python Debuggera ili pokrenite:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Priključite program za ispravljanje pogrešaka na port 5678 i zasebno povežite klijent.
Nije uključen unaprijed konfiguriran Toolkit profil za otklanjanje pogrešaka.

Za sve testove izradite [okruženje za validaciju u korijenu modula](../../README.md#install-and-test-the-complete-module),
zatim pokrenite iz direktorija modula:

```powershell
& $python -m pytest -q tests
```

Ovo obuhvaća stvarno izvođenje preglednika, suvremeni stdio/otkrivanje putem HTTP-a i metapodatke na žici
, tipizirane poruke alata pružatelja i nevaljane pozive pružatelju. Izvođenje uživo
zaključivanja putem Foundryja i vizualni hostovi zahtijevaju zasebnu interaktivnu validaciju.

## Otklanjanje poteškoća

- Ako alat preglednika prijavi da Chromium nedostaje, pokrenite
  `& $python -m playwright install chromium` u istom okruženju.
- Ako se HTTP ne može povezati, najprije pokrenite poslužitelj, provjerite URL i port,
  i zaustavite sve druge poslužitelje koji koriste taj port.
- Ako `server/discover` istekne vrijeme čekanja, provjerite odabranu verziju Pythona i
  okruženje te potražite pogreške poslužitelja. Istek vremena čekanja znači da otkrivanje nije
  dovršeno; nemojte to smatrati uspješnim pokretanjem niti potajno koristiti stariji
  protokol. Ako stdio i dalje nije dostupan, isprobajte lokalne
  [korake za Streamable HTTP](#use-streamable-http) umjesto toga.
- Ako `--model` prijavi nedostajuće varijable okruženja, postavite tri
  `AZURE_OPENAI_...` gore opisane vrijednosti. Provjerite pristup implementaciji i
  pojedinosti pogreške pružatelja umjesto da stavljate vjerodajnice u izvorne datoteke.

Vratite se na [Laboratorij 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->