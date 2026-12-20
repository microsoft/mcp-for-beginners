# Strujanje napretka MCP-a putem HTTP-a

Ova lekcija prati [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pokrenite lokalni HTTP poslužitelj i klijent koji izvješćuju o napretku tijekom poziva alata.

## Što ćete naučiti

Primati obavijesti o napretku povezane sa zahtjevom putem Streamable HTTP-a.
Te obavijesti pripadaju zahtjevu alata koji ih je pokrenuo.

## Preduvjeti

Upotrijebite CPython **3.13.17** i **mcp==2.3.0**.

## Postavljanje i pokretanje

Iz ovog direktorija:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Na macOS-u ili Linuxu aktivirajte okruženje pomoću `source .venv/bin/activate`.
U drugom terminalu, koristeći isto okruženje, pokrenite `python client.py`.
Krajnja točka je `http://127.0.0.1:8000/mcp`.
Očekujte sve veći broj izvješća o napretku `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, a zatim
nazive obrađenih datoteka i poruku `hello`.

## Što se događa

`process_files` simulira rad; ne čita datoteke s diska.
`ctx.report_progress` šalje obavijesti kao događaje koje šalje poslužitelj (SSE) u
HTTP POST odgovoru. Obična ruta FastAPI `/stream` nije implementacija MCP-a
i ne upotrebljava se ovdje. Stari `welcome.html` nije dostupan u
ovom primjeru.

Poslužitelj je bez stanja: svaki zahtjev nosi vlastiti kontekst protokola. On
veže se samo uz loopback (lokalno računalo) te provjerava zaglavlja Host i Origin
kako bi ograničio adrese i izvore preglednika koje prihvaća.
Klijent upotrebljava moderno otkrivanje i metapodatke za svaki zahtjev. Ne šalje
`initialize`, ne koristi zaglavlje sesije niti otvara samostalan GET tok.
Nemojte omogućiti `json_response=True` kada vam je potreban napredak koji se prenosi u toku.
Ova lokalna lekcija bez autentifikacije nije namijenjena postavljanju na internet; prije izlaganja krajnje točke drugim korisnicima proučite
lekciju o autorizaciji.

Pokrenite [zajedničke Pythonove testove](../../../tests/python/README.md) iz
korijenskog direktorija repozitorija. Oni provjeravaju stvarni HTTP napredak, zaglavlja usmjeravanja, pogreške verzija
te odbijene vrijednosti zaglavlja Host/Origin.

Primjeri izvornog koda: [napredak SDK-a](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
i [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Otklanjanje poteškoća

Ako se klijent ne može povezati, provjerite radi li poslužitelj još uvijek u
prvom terminalu i koristi li se već port 8000. Ako uvoz ne uspije,
aktivirajte okruženje u koje ste instalirali preduvjete.

## Provjerite jeste li razumjeli

Čita li `process_files` datoteke s diska? Ne. Simulira rad i izvješćuje o
napretku za navedene nazive.

## Sažetak

Klijent prima obavijesti o napretku povezane sa zahtjevom dok radi lokalni HTTP poslužitelj.

## Što slijedi

Nastavite s [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->