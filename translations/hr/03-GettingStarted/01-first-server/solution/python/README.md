# Prvi MCP poslužitelj u Pythonu

Ova je lekcija usklađena sa specifikacijom [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Izradite lokalni poslužitelj koji nudi aritmetičke alate i resurs s pozdravom.
Poslužitelj upotrebljava standardni ulaz i izlaz (stdio) za razmjenu strukturiranih
poruka JSON-RPC s klijentom.

## Što ćete naučiti

Pokrenuti stdio poslužitelj i povezati klijenta s njegovim alatima i resursom.

## Preduvjeti

Upotrijebite CPython **3.13.17** i službeni Python SDK **mcp==2.3.0**.

## Postavljanje i pokretanje

U ovom direktoriju izradite i aktivirajte virtualno okruženje:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Na macOS-u ili Linuxu aktivirajte ga naredbom `source .venv/bin/activate` umjesto toga.
Poslužitelj čeka poruke JSON-RPC na standardnom ulazu; očekivano je da terminal bude neaktivan.
Pritisnite Ctrl+C da biste ga zaustavili. Da biste isprobali primjer klijenta, otvorite drugi terminal,
aktivirajte isto virtualno okruženje i pokrenite iz ovog direktorija:

```sh
python ../../../02-client/client_example_python.py
```

Klijent pokreće vlastiti poslužitelj, otkriva ga, poziva `add` i `subtract`,
te čita `greeting://World`. Njegov izlaz uključuje rezultate `8` i `6` te
pozdrav `Hello, World!`. Putanju poslužitelja određuje neovisno o vašem
trenutačnom direktoriju. Kad završite, zasebno zaustavite prvi poslužitelj.

## Što ćete naučiti

`MCPServer` izvodi sheme alata iz naznaka tipova i registrira dinamički
predložak resursa. Shema opisuje očekivane ulazne vrijednosti alata; predložak resursa
sadrži varijablu, primjerice `{name}` u `greeting://{name}`. Naznaka
tipa, kao što je `a: int`, određuje očekivani tip vrijednosti u Pythonu. SDK obrađuje
otkrivanje, metapodatke zahtjeva (informacije koje prate zahtjev)i pogreške.
Nisu potrebni prilagođeni adapter toka protokola ni rukovanje inicijalizacijom.

U korijenu repozitorija slijedite
[zajedničke upute za testiranje u Pythonu](../../../tests/python/README.md).
One testiraju stvarni stdio poslužitelj, oba alata, predložak resursa,
nevaljane argumente, determinističke popise, naznake predmemorije i nepodržane verzije.

Uzorak izvornog koda: [prvi koraci sa službenim SDK-om](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Rješavanje problema

Ako klijent ne može uvesti `mcp`, aktivirajte okruženje u koje ste instalirali
zahtjeve. Ako se čini da poslužitelj ne radi, to je očekivano dok klijent
ne pošalje zahtjev putem stdio-a.

## Provjerite svoje razumijevanje

Treba li primjeru klijenta poslužitelj koji ste pokrenuli u prvom terminalu?
Ne. Pokreće vlastiti proces poslužitelja.

## Sažetak

Poslužitelj putem stdio-a nudi aritmetičke alate i resurs s pozdravom.

## Što slijedi

Nastavite s lekcijom [izrada prvog klijenta](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->