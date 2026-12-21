# Dokazila o validaciji

Ta lekcija cilja na [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Datum validacije: **2026-12-03 UTC**. Okolje: Windows x64, izolirano
**CPython 3.13.17** virtualno okolje, uradni **mcp 2.3.0**.

## Ponovitev preverjanj

V `11-MCPServerHandsOnLabs/solution`uporabi:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Virtualno okolje je bilo ustvarjeno z izbranim tolmačem CPython 3.13.17.
Odvisnosti so se uspešno namestile z običajnim pipom in
preverjanjem potrdil, potem ko je med rokovanjem TLS pri prenosu paketov z uv prišlo do napake.
Niso bili uporabljeni globalni paketi ali zastavice za obid preverjanja TLS.

## Ugotovljeni dokazi

| Preverjanje | Rezultat in omejitve |
| --- | --- |
| Obnovitev odvisnosti | USPEŠNO v novem izoliranem okolju z uporabo zaklenjenih zahtev |
| Privzeta zbirka pytest | USPEŠNO: **39 uspešnih, 1 preskočen**, ob obravnavi opozoril kot napak (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); opozoril o opuščanju SDK-ja ni več |
| Skladnost odvisnosti | USPEŠNO: `python -m pip check` ne poroča o neizpolnjenih zahtevah |
| Kompilacija Pythona | USPEŠNO: izvorna koda izvajalnega okolja in testi se uspešno prevedejo |
| Preverjanje sloga Markdown | USPEŠNO: markdownlint-cli2 0.24.2, 17 datotek Markdown, brez težav; dolge vrstice kode v tabelah/so izvzete s konfiguracijo, omejeno na ta modul |
| Primeri PowerShell | USPEŠNO: vse bloke PowerShell je razčlenil izvorni razčlenjevalnik PowerShell; zunanji ukazi niso bili izvedeni zgolj zato, ker so se pravilno razčlenili |
| Usmerjanje orodij uradnega SDK-ja | USPEŠNO za vseh pet orodij, oba načina iskanja, preverjanje, zavrnjene shrambe, preklic in primere napak odvisnosti; izrecno odkrivanje prek protokola potrdi, da/se uporabi strežniški odziv in preveri izbrana različica |
| Stdio JSON-RPC | USPEŠNO: odkrivanje, zahtevane vrste rezultatov, napaka zaradi nepodprte različice `-32022`, napaka zaradi manjkajočega vira `-32602`, MRTR, beleženje operaterja na stderr in brez protokolnega obvestila o beleženju, tudi če je podana vrednost `logLevel` ravni beleženja |
| Meja podatkovne baze | USPEŠNO z vbrizganim bazenom: kontekst najemnika, vezan na transakcijo, vezane vrednosti SQL/sprostitev ob napakah in preklicu |
| Meja ponudnika | USPEŠNO z resničnim odjemalcem HTTP in vbrizganim transportom: uvedba, obseg, telo zahteve, preverjanje vektorjev in redigirane napake |
| Primeri dokumentov | Izseki izvorne kode Python in SQL/preverjanja oblike konfiguracije se izvajajo v privzeti zbirki pytest; to niso preizkusi izvajanja zunanjih storitev/oblike se preverjajo v privzeti zbirki pytest; to niso preizkusi izvajanja zunanjih storitev |
| Inspector 2.17.0 | USPEŠNO: sodobni `tools/list` in `tools/call` za vseh pet orodij prek prave aplikacije stdio/z usmerjevalnikom in zunanjimi odvisnostmi, namenjenimi samo testom |

Inspector je bil zgrajen iz uradne izvorne kode izdaje 2.17.0 na
`2069a1a4d8c777360621f4c90c04017012bd5fae`, z uporabo Node.js **26.14.0**.
To so **dokazi o interoperabilnosti z gradnjo iz izvorne kode,**, ne pa trditev, da je bil nameščen
objavljeni artefakt npm. Klic CLI je uporabil tolmač Python aplikacije in
ter
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, in
`--connect-timeout 15000`. Nato je bilo vsako orodje poklicano z `--method tools/call`,
njegovim `--tool-name`in izrecnim `--tool-args-json`.

Pomožna funkcija SDK-ja za obvestila o beleženju je označena kot opuščena (SEP-2577). Aplikacija
je ne kliče več: orodje za poročila zabeleži število očiščenih vrstic
prek modula `logging` Python. Pred to spremembo je zbirka testov
izpisala štiri `MCPDeprecationWarning` sporočila zaradi klica pomožne funkcije; zdaj ob
obravnavi opozoril kot napak uspešno prestane teste. Preizkus protokola stdio potrjuje,
da se `notifications/message` ne pošlje, tudi če zahteva vsebuje
`io.modelcontextprotocol/logLevel`, da se vrstica prikaže na stderr in da ni
trajnega spreminjanja ravni beleženja.

### Ponovno preverjanje spremembe beleženja 2026-12-04

Zbirka testov je bila znova zagnana 2026-12-04 UTC s CPython 3.13.17, zaklenjena različica pa
`mcp 2.3.0`. `httpx2` se je razrešila v **2.16.2** namesto v zaklenjeno
**2.17.0**: dosegljivi indeks paketov se je ustavil pri 2.16.2, gostitelj datotek PyPI pa
ni uspel vzpostaviti rokovanja TLS s tega računalnika. `mcp 2.3.0` zahteva le
`httpx2>=2.10.0`, vendar je točna zaklenjena različica **2.17.0 tukaj NEPREVERJENA** . Niso bile uporabljene
zastavice za obid TLS ali globalne namestitve. Inspector **ni bil** znova zagnan za
to spremembo beleženja; zgornji dokazi za Inspector so nastali pred njo.

## Regresija odkrivanja v načinu fixed

SDK 2.3.0 vnaprej naloži sintetične podatke za odkrivanje, zato lahko `Client(mode="2026-07-28")`;
`session.discover()` vrne brez pošiljanja zahteve. Vzorec in
preizkusi protokola zdaj kličejo `send_discover("2026-07-28")`, preverijo surovi odziv
kot `DiscoverResult`, ga uporabijo in preverijo `session.protocol_version`.

Novi regresijski preizkus vstopne točke vzorca ni uspel z izvirnim odjemalcem:
zaznal ni nobene zahteve za odkrivanje. S popravljenim odjemalcem pa uspešno prestane
preizkus prek usmerjanja pravega SDK-ja. Osredotočeni preizkusi protokola, stdio in dokumentov so vrnili rezultat
**24 uspešnih** (takrat s štirimi opozorili pomožne funkcije beleženja SDK-ja, ki so bila odtlej odstranjena):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Celotna zbirka testov je bila znova zagnana z zgornjim rezultatom. Prejšnji dokazi za Inspector
ostajajo neodvisni; Inspector ni bil znova zagnan za ta popravek odjemalca Python.

## Izrecno nepreverjeno

- **Delujoči PostgreSQL/pgvector/RLS:** ni konfigurirane testne podatkovne baze z vnaprej vnesenimi podatki.
  `test_live_database.py` se izrecno preskoči brez `TEST_DATABASE_URL`.
  Lažni objekti in razčlenjevalnik SQL se ne štejejo kot dokaz za RLS.
- **Foundry:** ni delujoče končne točke, uvedbe ali poverilnic Azure; dejansko vnašanje podatkov,
  pooblastitev ponudnika, kakovost podobnosti, zakasnitev in obnašanje kvot niso preverjeni.
- **VS Code:** ni bilo interakcije z namizno aplikacijo ali preizkusa interoperabilnosti z natančno različico gostitelja.
- **Zabojniki:** ni bilo zgrajene slike Docker/ali preverjene osnovne slike/na platformi.
- **Oblak:** ni bilo uvedbe v Azure ali preizkusa prehoda/strežnika za avtorizacijo HTTP,
  visoke razpoložljivosti PostgreSQL/in preklopa ob napaki, prejema v Application Insights ali merjenja stroškov oblaka.
- **Obremenitev/varnostna kopija:** ni bilo primerjalnega preizkusa v obsegu produkcije ali preizkusa/obnovitve iz delujoče varnostne kopije.

To so zunanji preizkusi sprejema z jasnimi predpogoji, ne razlogi
za to, da bi izvajalna aplikacija MCP ostala na starejšem protokolu. Zemljevid
[lekcije/izvorne kode](../README.md) ločuje izvedbo od vodenega
dela operaterja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->