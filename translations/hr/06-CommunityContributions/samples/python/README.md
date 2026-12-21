# Primjer doprinosa s lokalnim CSV-om

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Srednja. **Procijenjeno vrijeme:** 45–90 minuta, bez postavljanja i
preuzimanja ovisnosti.

Ovaj poslužitelj razvijen za kurikulum koristi službeni Python SDK kako bi prikazao
koristan doprinos bez baze podataka, modela, API ključa ili mrežne usluge.
Koristi `mcp==2.3.0` i CPython `3.13.17`. Minimalna verzija Pythona za SDK
je 3.10; druga izvršna okruženja nisu u potpunosti provjerena za ovaj primjer.

## Što ćete raditi

Pokrenite klijent koji pokreće lokalni poslužitelj, otkriva njegov alat i traži od njega da
sažme, filtrira i pretvori CSV (vrijednosti odvojene zarezima) tekst. Zatim promijenite
filtar klijenta i predvidite rezultat. Trebat će vam osnovno znanje Pythona, JSON-a,
terminala i pozivanja MCP alata iz
[lekcije zajednice](../../README.md).

Trebat će vam lokalna kopija ovog repozitorija, CPython `3.13.17`, terminal
i mrežni pristup za instalaciju fiksiranih paketa. Račun ni API ključ nisu
potrebni. Koristite sintetičke podatke: nemojte unositi osobne ili povjerljive CSV podatke u
primjer koda, javne prijave problema ili zapisnike.

## Postavljanje i pokretanje

U korijenu repozitorija prijeđite u direktorij primjera i stvorite izolirano
Python okruženje. Instalacija paketa zahtijeva mrežni pristup; pokretanje
primjera ne zahtijeva ga.

U Windows PowerShellu, s odabranim CPythonom na `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

macOS-u ili Linuxu:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Prije nastavka provjerite ispis verzije. Testovi i klijent pokrenuti su na
Linuxu s CPythonom `3.13.17`. Točni koraci za stvaranje novog virtualnog okruženja i
CPython `3.13.17` na macOS-u i Windowsima su **NEPROVJERENI** jer nisu
pokrenuti. U Windowsima s CPythonom `3.13.14`povremeno su se pojavljivala prekoračenja vremena pri otkrivanju i
gašenju; to ne znači nužno da je postavljanje pogrešno.
Za pokretanje bez testiranja instalirajte `requirements.txt` umjesto toga; za naredbu testiranja
potreban je `requirements-test.txt`.

Klijent pokreće `csv_server.py` s istim interpreterom, šalje stvarni
`server/discover`, provjerava i prihvaća njegov rezultat, prikazuje popis alata i poziva sve
tri operacije. Fiksira suvremenu reviziju; ne vraća se na
naslijeđeni protokol početnog rukovanja. Pogreške se prosljeđuju umjesto da se prikazuju
kao uspješni rezultati. Poslužitelj zapisuje poruke protokola samo na stdout;
dijagnostika SDK-a zapisuje se na stderr.

JSON izlaz uključuje `protocol: "2026-07-28"`, alat naziva
`csv_processor`, sažetak s `rowCount: 2`, filtar koji vraća Grace u
New Yorku te dva pretvorena zapisa. `supported_versions` je stvarni popis koji oglašava
poslužitelj, a ne unaprijed zadano očekivanje da podržava
samo jednu reviziju.

## Isprobajte drugi filtar

1. Otvorite `client.py` u uređivaču teksta. Pronađite `filter_value="York"` i promijenite
   `York` u `London`. Spremite datoteku.
2. Iz direktorija primjera ponovno pokrenite klijent istim interpreterom:
   `.\.venv\Scripts\python.exe client.py` u PowerShellu ili
   `.venv/bin/python client.py` na macOS-u/ili Linuxu.
3. U `results.filter`očekujte da će `filteredRowCount` biti `1` a `data` biti
   sadržavati Adu u Londonu umjesto Grace u New Yorku. Sažetak i
   pretvorba i dalje će sadržavati oba zapisa.
4. Vratite `London` na `York` i spremite. Ponovno pokrenite klijent i testove kako biste
   vratili i provjerili izvorni primjer.

Zašto je filtar pronašao London? Provjerava pojavljuje li se vrijednost filtra
kao doslovni podniz koji razlikuje velika i mala slova u polju `city` .

## Otklanjanje poteškoća

- **Verzija Pythona nije odgovarajuća ili naredba nije pronađena:** instalirajte CPython
  `3.13.17` i provjerite je li interpreter s navedenom verzijom u putanji terminala.
  Ponovno stvorite virtualno okruženje pomoću tog interpretera.
- **Instalacija paketa ne uspijeva:** provjerite mrežni pristup i ponovno pokrenite naredbu za instalaciju
  iz ovog direktorija. Zahtjevi za testiranje također instaliraju SDK.
- **`No module named mcp` ili `pytest`:** upotrijebite Python iz virtualnog okruženja
  prikazanog iznad i instalirajte `requirements-test.txt` u to okruženje.
- **`server/discover` dođe do prekoračenja vremena:** provjerite koristi li virtualno okruženje
  dokumentiranu verziju Pythona i ovisnosti, a zatim pokušajte ponovno. Klijent čeka
  deset sekundi na odgovor; sporo pokretanje poslužitelja može premašiti to ograničenje.
- **Pojavi se pogreška o CSV zaglavljima ili širini retka:** navedite jedinstvena zaglavlja koja nisu prazna
  i jednak broj polja u svakom retku. Pogledajte ograničenja u nastavku.
- **Klijent ili testovi ne uspiju nakon pokusa s filtrom:** vratite `York` u
  `client.py`; test klijenta opisan u dokumentaciji očekuje izvorni primjer.

## Ugovor alata

Za sve pozive obavezni su `csv_data` (CSV tekst) i `operation`.

| Operacija | Dodatni argumenti | Strukturirani rezultat |
| --- | --- | --- |
| `summary` | Nema | Stupci, broj zapisa, prvih pet oglednih redaka |
| `filter` | `filter_column`, `filter_value` | Brojevi zapisa i podudarajući zapisi |
| `convert` | Nema | `columns`, `rowCount`, svi retci u `data` |

Polja sažetka su `columns`, `columnCount`, `rowCount`, i `sampleRows`.
Polja filtra su `originalRowCount`, `filteredRowCount`, i `data`.

Filtriranje traži podudaranje s **doslovnim podnizom** koji razlikuje velika i mala slova, a ne regularnim
izrazom. Prazna vrijednost filtra podudara se sa svakim retkom. Argumenti filtra za
drugu operaciju uzrokuju pogrešku. Pretvorba čuva vrijednosti kao nizove,
uključujući identifikatore poput `"001"`. CSV koji sadrži samo zaglavlje valjan je i vraća
nula podatkovnih redaka.

Poslužitelj prihvaća najviše 16 384 bajta UTF-8, 100 podatkovnih redaka i 32 stupca.
Zaglavlja moraju biti neprazna i jedinstvena, a svaki zapis mora odgovarati širini
zaglavlja. Podržani su zarezi i novi redci omeđeni navodnicima. Prazni zapisi bez polja
odbacuju se zbog neusklađene širine. Nedostajući ulazi, nepodržane operacije,
neispravan CSV i prekoračena ograničenja prikazuju se kao vidljivi rezultati pogreške alata.

Poslužitelj ne prihvaća URL-ove, ne otvara datoteke, ne obrađuje formule i ne zaključuje
numeričke tipove podataka. Pretvorba vraća zapise kompatibilne s JSON-om; ne
izvozi proračunsku tablicu. To su ograničenja na razini aplikacije, a ne ograničenja
veličine poruka ili brzine na razini prijenosa. Domaćin bi i dalje trebao ograničiti dolazne poruke,
istodobnost i ukupne resurse procesa. Ova lokalna vježba ne
prikazuje udaljeno postavljanje HTTP-a, autentifikaciju ni objavljivanje u registru
ni integraciju s korisničkim sučeljem domaćina.

## Testovi

`python -m pytest -q` provjeravaju instalirani službeni SDK pomoću stvarnih podprocesa i
stdio prijenosa, a ne lažnog prijenosa. Obuhvaćaju otkrivanje, generiranu shemu ulaza,
sve tri operacije, doslovno filtriranje, polja s navodnicima, očuvane
vrijednosti nizova, prazne rezultate, neispravan unos, točna ograničenja i njihova
prekoračenja te klijent opisan u dokumentaciji. Test sirovog protokola provjerava moderne
metapodatke, potpune omotnice rezultata i odbacivanje nepodržane verzije
bez slanja `initialize`.

Za ove Pythonove izvorne datoteke nije potreban korak kompilacije ni/izgradnje. Instalacija,
uvozi, testovi i pokretanje klijenta od početka do kraja relevantne su izvršne
provjere; ovo nije izrada distribucijskog paketa.

## Reference

Obrada CSV-a dio je koda kurikuluma, a ne ugrađena standardna biblioteka MCP-a.
Za istraživanje API-ja SDK-a koji se ovdje upotrebljavaju pogledajte:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, sheme izvedene iz tipova i službeni naziv paketa.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  registraciju alata i posluživanje putem stdio-a.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` za vidljive pogreške aplikacije.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  fiksirani način rada klijenta i tipizirano otkrivanje/popisa/rezultata poziva.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` i `adopt`.

Referenca protokola:
[verzioniranje i kompatibilnost MCP-a](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Ključne napomene

Klijent otkriva lokalni alat i poziva ga s CSV tekstom. Poslužitelj
vraća strukturirane rezultate, čuva nizove i odbacuje nevaljan unos.

## Što dalje

Vratite se na [lekciju zajednice](../../README.md), ili prijeđite na
[Lekcije iz ranog usvajanja](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->