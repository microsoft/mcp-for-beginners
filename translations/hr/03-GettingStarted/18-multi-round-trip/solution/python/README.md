# Unos s više povratnih ciklusa u Pythonu

Ova je lekcija namijenjena za [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučite vratiti `input_required`, zaštititi stanje, dobiti odluku korisnika i
ponoviti pokušaj uz točan odjek stanja. Pročitajte
[identitet lekcije i granice ponovne reprodukcije](../../README.md#protect-continuation-state).

## Preduvjeti i postavljanje

Upotrijebite Python 3.13.17. U ovom direktoriju:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Na macOS-u/Linuxu aktivirajte pomoću `source .venv/bin/activate` umjesto toga.
Zaključane su verzije MCP SDK-a 2.3.0, Uvicorna 0.54.0 i httpx2 2.17.0.
Najstarija podržana verzija SDK-a jest 2.0.0; ovaj primjer upotrebljava noviji cilj repozitorija.

## Pokrenite

```powershell
python -W error client.py
```

Očekujte `input_required: original request has ended`Upišite `brief` kada
se to zatraži, a zatim očekujte `complete: brief note about MCP`. Ponovite s `decline`
ili `cancel`; ne očekujte bilješku. Klijent nikad automatski ne daje pristanak.

Za HTTP ostavite ovaj poslužitelj pokrenut:

```powershell
python -W error server.py --http
```

U drugom terminalu s istim okruženjem:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Interakcija je ista. Zaustavite poslužitelj pritiskom na Ctrl+C.

## Pokrenite laboratorij načina URL-a

`url_server.py` izlaže `demo_forecast`, koji prikuplja izmišljeni API ključ na
vlastitoj lokalnoj stranici loopback. `url_client.py` prikazuje točan URL i traži potvrdu prije nego što ga
otvori u pregledniku, nikad sam ne dohvaća URL i ponavlja izvorni poziv
za ishod. Pročitajte
[vodič kroz lekciju](../../README.md#ask-in-the-browser-without-exposing-credentials)
najprije.

```powershell
python -W error url_client.py
```

Upišite `open`, prijavite se na stranici kao `local-process`, unesite ključ poput
`demo-key-12345`, a zatim pritisnite Enter u terminalu. Očekujte
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Upišite `decline` umjesto toga da biste vidjeli
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Dodajte `--no-browser` da biste ispisali URL umjesto otvaranja preglednika.

Za HTTP ostavite `python -W error url_server.py --http` pokrenut, a zatim pokrenite:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Prijavite se na stranici kao `local-alice`, identitet koji ovaj klijent šalje.

Oba klijenta odbacuju `resultType` koji ne prepoznaju umjesto da ga smatraju
dovršenim; pogledajte
[Provjerite resultType prije nego što postupite](../../README.md#check-resulttype-before-you-act).

## Provjerite

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Očekujte pet uspješnih testova protokola, `Ran 27 tests` s `OK` za način URL-a
i `resultType` testove te `preview_note` alat. Testovi pokreću i zaustavljaju
vlastite poslužitelje i čekaju da svaki HTTP poslužitelj odgovori prije nego što započnu.
Inspector provjerava otkrivanje; testovi klijenta SDK-a provode cijeli povratni ciklus.
Pogledajte [izvore API-ja i dokaze](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->