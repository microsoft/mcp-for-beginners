# Dokazi validacije

Ova je lekcija usklađena sa specifikacijom [MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Datum validacije: **2026-12-03 UTC**. Okruženje: Windows x64, izolirano
**CPython 3.13.17** virtualno okruženje, službeni **mcp 2.3.0**.

## Ponovite provjere

Iz `11-MCPServerHandsOnLabs/solution`, upotrijebite:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Virtualno okruženje stvoreno je pomoću odabranog tumača CPython 3.13.17.
Ovisnosti su uspješno instalirane običnim pipom i
provjerom certifikata nakon neuspjelog TLS rukovanja za preuzimanje paketa u uv-u.
Nisu korišteni globalni paketi ni zastavice za zaobilaženje TLS-a.

## Uočeni dokazi

| Provjera | Rezultat i ograničenja |
| --- | --- |
| Vraćanje ovisnosti | PROLAZ u novom izoliranom okruženju uz zaključane zahtjeve |
| Zadani skup testova pytest | PROLAZ: **39 prošlo, 1 preskočeno**, uz tretiranje upozorenja kao pogrešaka (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); više nema upozorenja o zastarjelosti SDK-a |
| Dosljednost ovisnosti | PROLAZ: `python -m pip check` ne prijavljuje neispravne zahtjeve |
| Kompilacija Pythona | PROLAZ: izvorni kod i testovi za izvođenje se kompiliraju |
| Provjera Markdowna | PROLAZ: markdownlint-cli2 0.24.2, 17 Markdown datoteka, bez problema; dugi retci tabličnog/koda izuzeti su konfiguracijom ograničenog opsega modula |
| Primjeri za PowerShell | PROLAZ: svi blokovi koda PowerShella raščlanjeni su izvornim raščlanjivačem PowerShella; vanjske naredbe nisu izvršene samo zato što se mogu raščlaniti |
| Usmjeravanje alata službenog SDK-a | PROLAZ za svih pet alata, oba načina pretraživanja, validaciju, odbijene pohrane, otkazivanje i slučajeve pogreške ovisnosti; eksplicitno otkrivanje putem žice potvrđuje da/se usvaja odgovor poslužitelja i potvrđuje odabrana verzija |
| Stdio JSON-RPC | PROLAZ: otkrivanje, obavezne vrste rezultata, pogreška zbog nepodržane verzije `-32022`, pogreška zbog nedostajućeg resursa `-32602`, MRTR, zapisivanje operatora na stderr i bez obavijesti o zapisniku protokola čak i kada je `logLevel` zadano |
| Granica baze podataka | PROLAZ s umetnutim skupom veza: kontekst tenanta unutar transakcije, vezane SQL vrijednosti, vraćanje transakcije/i oslobađanje resursa u slučaju pogrešaka i otkazivanja |
| Granica pružatelja usluge | PROLAZ sa stvarnim HTTP klijentom i umetnutim transportom: implementacija, opseg, tijelo zahtjeva, validacija vektora i redigirane pogreške |
| Primjeri dokumenata | Izdvojci izvornog koda Pythona i SQL-a/sintaksa konfiguracije/provjere oblika izvode se u zadanom skupu testova pytest; to nije izvršavanje vanjske usluge |
| Inspector 2.17.0 | PROLAZ: suvremeni `tools/list` i `tools/call` za svih pet alata prema stvarnom stdio usmjerivaču aplikacije/samo s vanjskim ovisnostima za testiranje |

Inspector je izrađen iz izvornog koda službene verzije 2.17.0 na
`2069a1a4d8c777360621f4c90c04017012bd5fae`, uz Node.js **26.14.0**.
Ovo su dokazi o **interoperabilnosti izgradnje iz izvornog koda**, a ne tvrdnja da je
objavljeni npm artefakt instaliran. Poziv CLI-ja upotrijebio je Pythonov tumač aplikacije i
njezin
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, i
`--connect-timeout 15000`. Zatim je svaki alat pozvan s `--method tools/call`,
njegovim `--tool-name`, i eksplicitnim `--tool-args-json`.

SDK označava pomoćnu funkciju za obavijesti zapisnika kao zastarjelu (SEP-2577). Aplikacija
je više ne poziva: alat za izvješća zapisuje sanitizirani broj redaka
putem Pythonova modula `logging` na stderr. Prije ove promjene skup testova
emitirao je četiri `MCPDeprecationWarning` poruke pozivom pomoćne funkcije; sada
čisto prolazi kada se upozorenja tretiraju kao pogreške. Test stdio žice potvrđuje
da se nijedan `notifications/message` ne šalje, čak ni kada zahtjev sadrži
`io.modelcontextprotocol/logLevel`, da se redak stderr-a pojavljuje i da nema
trajnih izmjena razine zapisivanja.

### Ponovna validacija promjene zapisivanja 2026-12-04

Skup testova ponovno je pokrenut 2026-12-04 UTC uz CPython 3.13.17 i zaključane
`mcp 2.3.0`. `httpx2` ovisnosti su razriješene na verziju **2.16.2** umjesto zaključane verzije
**2.17.0**: dostupni indeks paketa završavao je na verziji 2.16.2, a host datoteke PyPI-ja
nije uspio dovršiti TLS rukovanje s tog računala. `mcp 2.3.0` zahtijeva samo
`httpx2>=2.10.0`, ali točno zaključavanje na verziju **2.17.0 NIJE POTVRĐENO** ovdje. Nisu korištene
zastavice za zaobilaženje TLS-a ni globalne instalacije. Inspector **nije** ponovno pokrenut za
ovu promjenu zapisivanja; gornji dokazi za Inspector prethode joj.

## Regresija otkrivanja u fiksnom načinu rada

SDK 2.3.0 unaprijed učitava sintetičko otkrivanje za `Client(mode="2026-07-28")`;
`session.discover()` može ga vratiti bez slanja zahtjeva. Primjer i
testovi protokola sada pozivaju `send_discover("2026-07-28")`, provjeravaju sirovi odgovor
kao `DiscoverResult`, usvajaju ga i provjeravaju `session.protocol_version`.

Nova regresija ulazne točke primjera nije prošla s izvornim klijentom:
nije zabilježila nijedan zahtjev za otkrivanje. Prolazi s ispravljenim klijentom putem
stvarnog SDK usmjeravanja. Ciljani testovi protokola, stdio-a i dokumenata dali su rezultat
**24 prošla** (u tom trenutku, uz četiri upozorenja pomoćne funkcije zapisnika SDK-a, koja su u međuvremenu uklonjena):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Cijeli je skup testova ponovno pokrenut s gore navedenim rezultatom. Raniji dokazi za Inspector
ostaju neovisni; Inspector nije ponovno pokrenut za ovaj ispravak Pythonova klijenta.

## Izričito nije potvrđeno

- **PostgreSQL uživo/pgvector/RLS:** nema konfigurirane testne baze podataka s unaprijed unesenim podacima.
  `test_live_database.py` izričito se preskače bez `TEST_DATABASE_URL`.
  Lažni objekti i SQL raščlanjivač ne smatraju se dokazom za RLS.
- **Foundry:** nema aktivne krajnje točke, implementacije ni vjerodajnica za Azure; stvarno učitavanje podataka
  autorizacija pružatelja usluge, kvaliteta sličnosti, latencija i ponašanje kvote nisu provjereni.
- **VS Code:** nema interakcije s radnom površinom ni testa interoperabilnosti s točno određenom međuverzijom hosta.
- **Spremnici:** nije pokrenuta izgradnja Dockerove slike/niti je potvrđena platforma osnovne slike/.
- **Oblak:** nema implementacije na Azureu ni testa HTTP pristupnika poslužitelja za autorizaciju/,
  visoka dostupnost PostgreSQL-a/prebacivanje u slučaju pogreške, primitak podataka u Application Insightsu ni mjerenje troškova oblaka.
- **Opterećenje/sigurnosna kopija:** nema referentnog testa u produkcijskom opsegu ni aktivnog testa/vraćanja sigurnosne kopije.

To su vanjske aktivnosti prihvaćanja s jasnim preduvjetima, a ne razlozi
da se izvršiva aplikacija MCP zadrži na starijem protokolu. Karta
[izvornog koda lekcije/izvora](../README.md) razlikuje implementaciju od vođenog rada
operatora.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->