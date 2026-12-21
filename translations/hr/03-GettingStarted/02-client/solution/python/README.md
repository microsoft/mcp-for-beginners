# Python MCP klijent

Ova je lekcija usmjerena na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pokrenite klijenta koji pokreće lokalni MCP poslužitelj i komunicira s njim.

## Što ćete naučiti

Otkrijte mogućnosti poslužitelja, pročitajte resurs i pozovite alat.

## Preduvjeti

Koristite CPython **3.13.17** i **mcp==2.3.0**.

## Postavite i pokrenite

Iz ovog direktorija:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

U sustavu macOS ili Linux aktivirajte pomoću `source .venv/bin/activate`.
Klijent pokreće `server.py` putem stdioa uz `sys.executable`, otkriva
poslužitelj, izlistava alate i resurse, čita `greeting://World`te poziva
`add(1, 7)`. Rezultat alata je `{"result": 8}`.
Stdio znači da procesi razmjenjuju poruke putem standardnog ulaza i izlaza;
`sys.executable` označava Pythonov interpreter koji pokreće klijent.

## Što ćete naučiti

`Client(..., mode="2026-07-28")` sprječava automatski povratak na zastarjelo
rukovanje (početnu razmjenu za pregovaranje o protokolu). Način rada s fiksiranjem predmemorira
sintetički rezultat otkrivanja: vrijednost generirana
lokalno, umjesto primljene s poslužitelja. Zbog toga,
`session.discover()` može vratiti rezultat bez kontaktiranja poslužitelja. Klijent
izričito upotrebljava `send_discover("2026-07-28")`, provjerava `DiscoverResult`, i
preuzima vraćeni rezultat za daljnje zahtjeve.
Objekti tipiziranih rezultata izlažu `.tools`, `.resources`, i `.resource_templates`;
nisu samo obični popisi.

Iz korijena repozitorija pokrenite
[zajedničke Python testove](../../../tests/python/README.md).
Oni također izvršavaju klijent iz drugog radnog direktorija.

Za neobveznu lokalnu vježbu traženja koda pogledajte
[traženje koda putem stdio-a](./code-lookup/README.md). Istražuje razliku
između odabira mape, dopuštenja procesa i izloženosti podataka modela.

Izvorni uzorak: [službeni SDK klijentski transporti](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Otklanjanje poteškoća

Ako klijent ne može uvesti `mcp`, aktivirajte okruženje u kojem ste instalirali
ovisnosti. Ako otkrivanje ne uspije, provjerite izlaz pogreške i potvrdite da su
datoteke klijenta i poslužitelja prisutne u ovom direktoriju rješenja.

## Provjerite svoje razumijevanje

Zašto ovaj klijent šalje izričit zahtjev za otkrivanje? Sam način rada s pinanjem može
vratiti predmemorirani sintetički rezultat umjesto povezivanja s poslužiteljem.

## Sažetak

Klijent pokreće poslužitelj, otkriva njegove mogućnosti i poziva alat.

## Što slijedi

Nastavite s [lekcijom o LLM klijentu](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->