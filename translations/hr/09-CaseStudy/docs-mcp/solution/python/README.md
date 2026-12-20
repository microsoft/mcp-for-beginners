# Pretraživanje dokumentacije i planovi učenja uz MCP

Upotrijebite službeni MCP Python SDK za pretraživanje dokumentacije i izradu
plana učenja za svaki tjedan. Oba scenarija naredbenog retka prema zadanim postavkama rade s pravim lokalnim
MCP poslužiteljem, bez vjerodajnica ili pristupa mreži nakon instalacije.
Isti klijenti podržavaju udaljene krajnje točke Streamable HTTP.

Ova je lekcija usmjerena na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ovo rješenje podržava [slučaj dokumentacije](../../README.md),
srednje zahtjevnu vježbu procijenjenu na 45–90 minuta, ne uključujući postavljanje. Dovršite
uvod za [klijenta](../../../../03-GettingStarted/02-client/README.md)
najprije. Klijent traži pretraživanje; lokalni poslužitelj pruža mali,
odabrani skup referenci. Vodič u nastavku povezuje se s lokalnim poslužiteljem
putem protokola Streamable HTTP koristeći `--server`. Bez `--server` (ili uz
`--server demo`), klijent pokreće lokalni poslužitelj i komunicira putem
standardnog ulaza i izlaza (stdio) umjesto toga.

## Preduvjeti i instalacija

Upotrijebite Python 3.10 ili noviju verziju. Ovaj je primjer testiran s Python 3.13.17 i
`mcp==2.3.0`. Iz ovog direktorija:

```shell
python -m venv .venv
```

Aktivirajte okruženje:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Nije potreban model Azure OpenAI, Azure vjerodajnice ni plaćena implementacija.

## Pokrenite izvanmrežni poslužitelj

Iz ovog direktorija pokrenite demo na loopback adresi u aktiviranom terminalu:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Ostavite ga pokrenutim tijekom vježbi i pokrenite klijentske naredbe u nastavku u
drugom aktiviranom terminalu u istom direktoriju. Zaustavite poslužitelj pomoću Ctrl+C
kad završite. Loopback prihvaća veze samo s vašeg računala; ovaj demo
nema autentifikaciju i nije produkcijska implementacija.

## Scenarij 1: Pretraživanje dokumentacije

Pokrenite interaktivnu pretragu:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Unesite `Azure Functions`, `Key Vault`, ili `MCP`; unesite `exit` ili `quit` za zaustavljanje.
Za ponovljiv pojedinačni upit:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Poslužitelj `demo_server.py` izlaže alat `microsoft_docs_search` pomoću
`MCPServer`Pretražuje mali odabrani skup referenci i označava
svaki odgovor `OFFLINE DEMO`; ne tvrdi da dohvaća sadržaj Learn uživo.
Za temu bez podudaranja prikazuje izričitu poruku „Nema lokalnih referenci koje se podudaraju”.
Za naredbu s jednim upitom očekujte `MCP 2026-07-28: server discovery verified.`
i jedan `OFFLINE DEMO` rezultat koji sadrži URL pregleda Azure Functions.

## Scenarij 2: Izradite plan učenja

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Izostavite argumente kako biste interaktivno unijeli temu i trajanje. Trajanje je
ograničeno na 1–12 tjedana kako bi se ograničili udaljeni zahtjevi. Klijent traži
osnove u 1. tjednu, vodiče u srednjim tjednima i projekt/pregled u
završnom tjednu. Plan za jedan tjedan počinje osnovama.

Izlaz sadrži po jedan odjeljak za svaki tjedan i sadržaj dokumentacije alata,
uključujući sve izvorne URL-ove. Ovo je deterministički plan temeljen na pretraživanju, **nije**
odgovor koji je generirao LLM ni provjereni nastavni plan za certificiranje. Rezultati se mogu preklapati
između tjedana; izvanmrežna demonstracija namjerno sadrži samo nekoliko referenci. Pregledajte
izvore i prilagodite vježbe svojim ciljevima učenja.
Za gornju naredbu provjerite `# Study plan: Azure Functions` i odjeljke
`## Week 1` do `## Week 4`. Vrijednost nula tjedana odbacuje se prije povezivanja.

## Rješavanje problema

- **`No module named mcp`:** Aktivirajte virtualno okruženje i ponovno pokrenite
  prethodne naredbe za instalaciju koristeći isti `python` izvršni program.
- **Aktivacija je blokirana u PowerShellu:** Pokrenite interpreter virtualnog okruženja
  izravno pomoću `-m pip` za instalaciju te za obje naredbe poslužitelja
  i klijenta navedene gore, zamjenjujući `python` s `.\.venv\Scripts\python.exe`.
- **Nema podudarnih lokalnih referenci:** Pokušajte `Azure Functions`, `Key Vault`, ili `MCP`.
  Izvanmrežni demo ne pretražuje proizvoljne teme.
- **Daljinsko otkrivanje ne uspijeva:** Provjerite URL i podržanu reviziju pružatelja usluge.
  Koristite samo `--legacy-server` namjerno za stariju krajnju točku; to ne dokazuje podršku za trenutačni protokol.
  ne dokazuje podršku za trenutačni protokol.
- **Nedostaje alat za pretraživanje:** Provjerite izlaže li odabrani poslužitelj
  `microsoft_docs_search`; ne pruža svaki MCP poslužitelj taj alat.
- **Istek vremena pri lokalnom otkrivanju putem stdio-a:** U sustavu Windows, uz Python 3.13.14 i
  `mcp==2.3.0`zadani demo-primjer dosegnuo je vremensko ograničenje tijekom `server/discover` u jednom
  okruženju. Postavljanje `$env:PYTHONUNBUFFERED = "1"` u PowerShellu omogućilo je
  da neki stdio pozivi uspiju u tom okruženju, ali nije uklonilo svako
  vremensko ograničenje. Upotrijebite [loopback HTTP poslužitelj](#start-the-offline-server) umjesto toga
  ako poziv i dalje ne uspije. Rezultati se mogu razlikovati ovisno o drugim konfiguracijama.

## Moderni udaljeni poslužitelji

Odaberite vlastitu modernu krajnju točku pomoću `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Ovaj [izvanmrežni poslužitelj](#start-the-offline-server) iznad je jedan primjer. Ostavite ga
vezanim za loopback; nema autentifikaciju.

Klijent koristi **MCP 2026-07-28** izričito. Šalje `server/discover`,
provjerava poslužiteljev `supportedVersions`, prihvaća taj rezultat, popisuje alate i
zatim poziva `microsoft_docs_search`. Sam način rada SDK-a s datumom može pokrenuti otkrivanje
lokalno, pa je izričiti `send_discover` važan pri provjeri poslužitelja.
Ne postoji moderno `initialize` rukovanje. SDK pruža metapodatke za svaki zahtjev
i HTTP zaglavlja za usmjeravanje, uključujući `Mcp-Method` i `Mcp-Name` za pozive alata.

Odbijeno otkrivanje završava procesom s izlaznim kodom različitim od nule. Klijent nikad
ne prelazi automatski na nižu verziju. Ne pretpostavlja se da je tekstualni sadržaj JSON; samo strukturirani
rezultati se serijaliziraju, a pogreške alata, prazni rezultati i nepodržani netekstualni
sadržaj izričito uzrokuju neuspjeh, umjesto da se pretvore u uspješan plan učenja.

## Microsoft Learn: Eksplicitna interoperabilnost sa zastarjelim sustavima

Dana **3. prosinca 2026.**, stvarni zahtjev SDK-a prema
`https://learn.microsoft.com/api/mcp` vratio je
`Method 'server/discover' is not available.` Pretraživanje uživo i dvotjedni plan
uspjeli su samo uz izričitu interoperabilnost sa starijim sustavima, što je uključivalo pregovore o **2025-06-18**.
To nije dokaz da vanjska usluga podržava MCP 2026-07-28.

Ova [opažanja mrežnog prometa od 5. prosinca](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
zadržavaju modernu pogrešku otkrivanja i zasebno naslijeđeno rukovanje/katalog
popis. Ponovno su zabilježili 2025-06-18, bez pozivanja ikakvog alata. Ovi datirani
zapisi nadopunjuju, a ne zamjenjuju opažanje od 3. prosinca.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Ovo su mrežni pozivi samo za čitanje. `--legacy-server` ispisuje stvarno dogovorenu
reviziju na standardni izlaz za pogreške i zahtijeva izričito odabranu krajnju točku. Upotrijebite ga samo kada
namjeravate testirati stariji vanjski poslužitelj, a ne potvrđivati podršku za moderne poslužitelje.
Kada pružatelj nadogradi sustav, uklonite zastavicu i ponovite strogu provjeru otkrivanja.
Za ove upite za Learn nije potreban API ključ ni Azure račun.

## Ponovljiva izvanmrežna validacija

Iz korijenskog direktorija repozitorija, nakon instalacije ovisnosti za ovaj primjer:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Testovi pokreću stvarne `MCPServer` instance, koriste instalirani `Client`, i
ubacuju samo izlaz pružatelja dokumentacije. HTTP testovi pregledavaju zahtjeve koji su doista
poslani putem loopbacka: otkrivanje, popis alata/pozivanje, metapodaci o verziji,
`Mcp-Method`, `Mcp-Name`, te izostanak rukovanja pri inicijalizaciji ili zaglavlja sesije
zaglavlja. Također testiraju CLI podprocese, zadanu vrijednost stdio, tjedni
sadržaj, ograničenja ulaza i prosljeđivanje pogrešaka. Ne kontaktiraju usluge u oblaku.

Izvanmrežni testovi ne utvrđuju da VS Code, autentificirani pružatelji usluga ili
implementacije trećih strana u oblaku podržavaju ciljnu reviziju.

## Scenarij 3: Dokumentacija u uređivaču

Za nativno postavljanje Copilota pogledajte `mcpServers` primjer u
[vodiču u uređivaču](../scenario3/README.md). Prateća
[konfiguracijska datoteka](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) koristi uređivačem upravljani `servers`
format isključivo radi kompatibilnosti s postojećim lokalnim testnim okvirom; nemojte ga upotrebljavati kao izvorni
korijenski direktorij radnog prostora `.mcp.json`. VS Code sam rješava kompatibilnost protokola, pa
sama konfiguracija ne potvrđuje podršku za ciljanu reviziju.

## Izvori

- [Službeni Python SDK u v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Implementacija klijenta](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Implementacija otkrivanja sesije](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [Verzioniranje MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [MCP poslužitelj za Microsoft Learn](https://github.com/MicrosoftDocs/mcp)

## Što slijedi

Vratite se na [studiju slučaja](../../README.md#check-your-understanding) kako biste usporedili
lokalna i udaljena pretraživanja ili isprobajte neobaveznu [granu VS Code](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->