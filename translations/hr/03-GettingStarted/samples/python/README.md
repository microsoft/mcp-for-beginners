# Primjer MCP kalkulatora u Pythonu

Ova je lekcija usklađena sa specifikacijom [specifikacija MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Upotrijebite CPython **3.13.17** i **mcp==2.3.0**.

Ovaj neobavezni primjer prati lekciju [vaš prvi poslužitelj](../../01-first-server/README.md).
Izlaže četiri aritmetička alata putem lokalne stdio veze; ne
zahtijeva AI uslugu ni API ključ.

## Što ćete naučiti

Pokrenite lokalni kalkulator i utvrdite kako prijavljuje nevaljano dijeljenje.

## Preduvjeti

Pregledajte gornju lekciju o prvom poslužitelju i upotrijebite CPython 3.13.17 s MCP
Python SDK-om.

## Postavljanje i pokretanje

Iz ovog direktorija:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

Na macOS-u ili Linuxu aktivirajte okruženje naredbom `source .venv/bin/activate`.
Poslužitelj čeka JSON-RPC na standardnom ulazu. Konfigurirajte suvremeni MCP host pomoću
izvršne datoteke Pythona iz ovog okruženja i apsolutne putanje do skripte.
Uobičajeno je da proces čeka klijenta, umjesto da prikaže web-stranicu.
Pritisnite Ctrl+C da biste ga zaustavili.

## Što ćete naučiti i provjeriti

SDK generira sheme za `add`, `subtract`, `multiply`, i `divide`.
Svaka shema opisuje očekivane ulazne podatke alata. Kod stdio klijent i
poslužitelj komuniciraju putem standardnog ulaza i izlaza.
Dijeljenje s nulom daje rezultat `isError: true`; to nije niz koji se predstavlja kao uspjeh.
Primjer koristi izvorno otkrivanje i metapodatke SDK-a, a ne prilagođene omotače
toka koji umeću verzije ili preoblikuju odgovore s pogreškama.

Iz korijenskog direktorija repozitorija:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Pogledajte [zajedničku matricu testiranja](../../tests/python/README.md) za pokrivenost protokola
i ograničenja. `test_calculator.py` pokreće se i samostalno putem pytesta.

## Rješavanje problema

Ako Python ne može uvesti `mcp`, aktivirajte virtualno okruženje i instalirajte
`requirements.txt` iz direktorija ovog primjera. Ako nedostaje `pytest` , instalirajte gore navedene zahtjeve za testiranje.
Host bi trebao pokrenuti poslužitelj kao stdio
podproces, a ne povezivati se na HTTP priključak.

Obrazac izvornog koda: [alati službenog SDK-a](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Provjerite jeste li razumjeli

Što se događa kad je djelitelj nula? Alat vraća rezultat pogreške.

## Sažetak

Lokalni poslužitelj izlaže četiri aritmetička alata i odbija dijeljenje s nulom.

## Što slijedi

Nastavite s lekcijom [vaš prvi klijent](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->