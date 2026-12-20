# Implementacija MCP poslužitelja

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Koristite CPython **3.13.17**, **mcp 2.3.0**, i neobavezni Inspector **2.18.0**.
Zajednički [izvorni kod](../../../../11-MCPServerHandsOnLabs/solution/server.py) koristi službeni SDK-ov
visokorazinski `MCPServer` razred.
Odvojite 45–90 minuta, ne računajući postavljanje. Dovršite [vježbu 04](../04-Database/README.md)
i konfigurirajte ograničenu prijavu u bazu podataka kako biste pokrenuli stvarnog klijenta. Za
izvanmrežne testove protokola potrebno je samo [lokalno postavljanje](../solution/README.md#run-without-external-services).

## Ciljevi učenja

- Izraditi organiziran MCP poslužitelj uz aktualni službeni SDK.
- Integrirati združivanje veza i izričito rukovanje pogreškama.
- Izraditi alate za introspekciju sheme i izvršavanje upita.
- Ograničiti kontekst RLS-a na jednu operaciju.
- Dodati provjere ispravnosti i mogućnost praćenja.
- Testirati lokalno i povezati kompatibilno VS Code okruženje.

## Upoznajte se s korijenima sastavljanja

Tvornica [poslužitelja](../../../../11-MCPServerHandsOnLabs/solution/server.py) prima `Repository`,
`Embedder`, kao i pouzdani `Principal`. Registrira pet alata stabilnim redoslijedom.
Produkcijski `main` stvara te ovisnosti tijekom trajanja SDK-a;
testovi umeću vanjske granice, ali i dalje koriste stvarni SDK usmjerivač.

Dva ključna uvoza, preuzeta iz testiranog izvornog koda, jesu:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` ima opseg jednog zahtjeva. Omogućuje trenutačne metapodatke protokola i MRTR
ulazne odgovore. Nije mjesto za pohranu korisnikova/odabira trgovine za buduće
pozive, a pomoćne funkcije za obavijesti o zapisivanju u protokolu zastarjele su od
; zapisujte putem Pythonova `logging` modula u stderr umjesto toga.

`dependencies` u [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) otvara i zatvara skup veza asyncpg, vjerodajnicu Entra i HTTP klijent. Pokretanje odbija račune s privilegijama superkorisnika i
izvršne uloge. Slijedite
`BYPASSRLS` kako biste bili sigurni da je uloga ujedno i ne-vlasnička te da ima samo predviđena dopuštenja. [vježbu 04](../04-Database/README.md) kako biste osigurali
da uloga ujedno nije vlasnik te ima samo predviđena dopuštenja.

## Otkrijte prije pozivanja alata

Pokrenite [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), a ne zastarjeli slijed inicijalizacije.
Koristi `Client(..., mode="2026-07-28")` i izričito šalje
`client.session.send_discover("2026-07-28")` prije `client.call_tool`.
Provjerava odgovor pomoću `types.DiscoverResult.model_validate`, prihvaća
taj rezultat i provjerava je li `client.session.protocol_version` u SDK-u `2026-07-28`.
U SDK-u 2.3.0 fiksni način unaprijed učitava sintetičko otkrivanje: samostalni poziv
`client.session.discover()` poslužitelja
Slanje zahtjeva izričito potvrđuje stvarnu podršku poslužitelja.

SDK sastavlja rezervirane metapodatke za svaki zahtjev i serijalizira Pythonova
snake_case polja u nazive protokola. Uspješni odgovori na žici sadrže
`resultType: "complete"`; MRTR odgovori sadrže `resultType: "input_required"`.
Nepodržane verzije uzrokuju pogrešku `-32022`, kao što je pokazao test žičnog protokola.

Nemojte dodavati opcije inicijalizacije sesije/veze. Argumenti trgovine i datuma
pripadaju svakom zahtjevu. Aplikacija namjerno koristi stdio za lokalnu vježbu;
za udaljeni Streamable HTTP potrebna je zasebna
[granica autorizacije](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Pokrenite aplikaciju

Najprije dovršite [postavljanje](../solution/README.md) i pripremite bazu podataka.
Iz `solution`, uz zadane pouzdane vrijednosti okruženja:

```powershell
.\.venv\Scripts\python.exe client.py
```

Time se poslužitelj pokreće kao podređeni proces, otkriva ga i zatražuje
izvješće za Seattle za `[2026-01-01, 2027-01-01)`. Uz sintetičke početne podatke,
izvješće sadrži jaknu za kišu, dvije jedinice i prihod od `"160.00"`. Pogreške uzrokuju
da klijent ne uspije, umjesto da ispiše prazan „uspješan” rezultat.

Da bi drugi host mogao pokrenuti proces, konfigurirajte ga da izvršava `server.py`
uz isto virtualno okruženje. Nemojte ručno ispisivati natpise ni dijagnostičke
podatke na stdout; stdio transport upravlja stdoutom. Zapisivanje koristi stderr.

## Pregledajte ispravnost i pogreške

`health(store_id)` autorizira trgovinu i provjerava bazu podataka istim putem ograničenim na transakciju
kao i alati za podatke. To nije javna neautentificirana
administrativna krajnja točka. `schema(store_id)` vraća metapodatke tablica/i stupaca
vidljive ograničenoj ulozi, a ne sadržaj korisničkih zapisa.

Prije povezivanja s vanjskim uslugama pokrenite izvanmrežne testove protokola:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Testovi izvršavaju svaki alat putem službenog SDK usmjeravanja i neovisno provjeravaju sirovi
stdio protokol. Ne potvrđuju spremnost aktivne baze podataka.

## Vježba

Pratite `sales_summary` dekorator, shemu, provjeru argumenata, provjeru glavnog subjekta
autorizacije, poziv repozitorija i serijalizirani rezultat. Iz `solution`, pokrenite
postojeći test nevaljanog zahtjeva:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Pregledajte slučaj raspona datuma i potvrdite da test provjerava kako nema poziva ovisnosti.
Usporedite pogrešku alata s pogreškom protokola za nepodržanu reviziju.

Provjerite razumijevanje: nevaljan raspon datuma pogreška je alata; nepodržana
verzija protokola odbacuje se na granici protokola s `-32022`.

## Što ste naučili

SDK osigurava mehaniku protokola; aplikacijski kod osigurava ograničene
operacije i autorizaciju. [Prethodno: dizajn baze podataka](../04-Database/README.md) |
[Sljedeće: razvoj alata](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->