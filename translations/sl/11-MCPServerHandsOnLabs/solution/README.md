# Rešitev za maloprodajno zbirko podatkov in iskanje

Ta lekcija je namenjena [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uporabite **CPython 3.13.17**, **mcp 2.3.0**, in izbirni **Inspector 2.18.0**.
To je skupna aplikacija, ki jo je mogoče zagnati, za
[vseh 13 laboratorijskih vaj 11. modula](../README.md). Začnite z
[uvodom](../00-Introduction/README.md), nato uporabite ta vodnik za nastavitev.
Posamezne laboratorijske vaje trajajo 45–90 minut, brez upoštevanja nastavitve, prenosov in priprave okolja.

## Kaj boste zgradili

Aplikacija ponuja orodja samo za branje za preverjanje stanja, shemo, povzetek prodaje, semantično/hibridno iskanje,
in priporočila. Strežnik uporablja uradni `MCPServer` usmerjevalnik.
Odjemalci izrecno odkrijejo `mode="2026-07-28"`. Če izbira trgovine manjka, se
uporabi zahteva z več izmenjavami (MRTR): strežnik zahteva vnos, odjemalec pa
zahtevo ponovi z odgovorom. Testi pregledajo dokončane rezultate in rezultate, ki zahtevajo vnos
prek dejanske povezave stdio.

Za produkcijsko okolje se uporablja PostgreSQL/pgvector in Azure OpenAI v Microsoft Foundry.
Testi z injiciranjem konstruktorja nadomestijo samo te zunanje meje.
Ni stikala za preklop na lažne podatke v produkciji, nadomestne lažne vektorske rešitve, orodja za poljubni SQL
ali poslušalnika HTTP brez preverjanja pristnosti.

## Zagon brez zunanjih storitev

V korenski mapi repozitorija v lupini PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Preverite, ali Python izpiše `3.13.17`. V sistemih macOS/Linux nadomestite
`.venv/bin/python` in ustrezno prilagodite sintakso lupine.

Zahteve za teste vključujejo tudi zahteve za izvajanje. Vse neposredne različice
za izvajanje so določene v datoteki [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Zahteve za teste
namestijo tudi razčlenjevalnik PostgreSQL za preverjanje sintakse SQL. Prijava v oblak,
podatkovna zbirka, demon Docker, plačljiva storitev ali namizno okolje niso potrebni.

Če `TEST_DATABASE_URL` ni na voljo, se izvede izrecno preskočen test za živo podatkovno zbirko. Uspešen
zagon brez povezave nima neuspešnih testov; preskočeni test ne preveri RLS.
Lažne implementacije za delo brez povezave so samo v testni kodi v datotekah `tests/fakes.py` in
`tests/stdio_server.py`; ne zaženite jih kot produkcijski strežnik.

## Nastavite pravo aplikacijo

Preglejte [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Po želji jo kopirajte lokalno, vendar upoštevajte, da
Python datoteke ne naloži `.env` samodejno. Vrednosti posredujte prek lupine
ali gostitelja. Nikoli ne objavite izpolnjenih povezovalnih nizov ali žetonov.

| Nastavitev | Pomen |
| --- | --- |
| `DATABASE_URL` | Omejeni asinhroni DSN za PostgreSQL asyncpg, zaščiten z geslom; ne gre za prijavo/naduporabnika |
| `ALLOWED_STORES` | Z vejicami ločeni ID-ji trgovin, ki jih izbere zaupanja vreden lokalni operater, na primer `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Izbirno do zaužitja podatkov za iskanje/: končna točka vira HTTPS brez poti projekta |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Ime vaše dejanske združljive uvedbe za vdelave |
| `EMBEDDING_DIMENSIONS` | `1536`, skladno s shemo in prilagojevalnikom |
| `INGEST_DATABASE_URL` | DSN za zaužitje podatkov, namenjen samo operaterju; nikoli ga ne posredujte gostitelju MCP |
| `TEST_DATABASE_URL` | Neobvezno vključena zasebna podatkovna zbirka z začetnimi podatki, ki uporablja omejeno prijavo za izvajanje |

To je **lokalna meja zaupanja za stdio**. Ne sprejemajte `ALLOWED_STORES` od
klicateljev orodij, metapodatkov odjemalca ali nepreverjenih glav HTTP. Za oddaljeno/večuporabniško
strežbo dokončajte [dodatno zasnovo preverjanja pooblastil](../02-Security/README.md)
preden izpostavite poslušalnik.

## Pripravite PostgreSQL

Uporabite novo namensko začasno podatkovno zbirko, v kateri je na voljo pgvector in so ustrezno nastavljeni
geslo,/TLS/in omrežje. Kot operater za pripravo okolja enkrat uporabite
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) , nato pa [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Za korake glede vlog in [gesel upoštevajte](../04-Database/README.md) laboratorijsko vajo o podatkovni zbirki/.

Shema ustvari vlogo, ki ima samo dovoljenje SELECT, `mcp_reader` in uveljavi RLS za vse
tabele najemnikov. Aplikaciji dodelite ločeno prijavo, ki ni lastnik in podeduje to vlogo. Nikoli ji ne
dodelite pravic naduporabnika, `BYPASSRLS`pravic za pisanje ali poljubno ustvarjanje shem.
Ob zagonu se zavrnejo očitne vloge, ki obidejo zaščito; pravice podatkovne zbirke in/lastništvo mora še vedno pregledati
operater in ju preveriti v živo.

Začetni podatki so sintetični, znani zneski pa so: prihodek od dežnih jaken v Seattlu znaša
`"160.00"` za dve enoti, prihodek od vrtnih rokavic v Redmondu pa `"36.00"` za tri.
Skript za začetne podatke ne ustvari vdelav.

## Zagon z dejanskimi odvisnostmi

Ko sta na voljo `DATABASE_URL` in `ALLOWED_STORES=seattle` , zaženite:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Ob pozivu z zakritim vnosom vnesite celoten DSN za izvajanje, na primer
`postgresql://zava_app:<password>@<host>:5432/zava_lab` z dejanskim
geslom in gostiteljem. Rezervirane znake v geslu po potrebi kodirajte z odstotki, kot zahtevajo URI-ji za povezavo s PostgreSQL. Poverilnic ne prilepite v datoteko, ki je vključena v nadzor različic,
ali v prijavo težave.
Nastala spremenljivka okolja je dostopna temu procesu in njegovim
podrejenim procesom; uporabite zaupanja vreden terminal in jo po koncu izbrišite z
.
`Remove-Item Env:DATABASE_URL`.

Odjemalec za zagon uporablja Python iz tega okolja `server.py`in izrecno
odkrije strežnik ter zahteva poročilo o prodaji v Seattlu. Ukaz gostitelja za
sam strežnik je `python server.py` z uporabo tega navideznega okolja.
Čaka na vhod MCP prek stdio; to ni URL v brskalniku.

Konfiguracijo Foundry potrebujeta samo iskanje in zaužitje podatkov. Uporabite
[laboratorijsko vajo o iskanju](../07-Semantic-Search/README.md) za podelitev dostopa ločeni identiteti
ponudnika, ustvarjanje dejanskih vektorjev z `python ingest.py`in primerjavo rezultatov
semantičnega/hibridnega/iskanja ter priporočil. Sprememba modela zahteva ponovno
zaužitje podatkov z združljivimi nastavitvami, namesto mešanja vektorskih prostorov.

## Preverite izolacijo v dejanskem PostgreSQL

Nastavite `TEST_DATABASE_URL` na omejeno prijavo za izvajanje v že napolnjeni
namenski podatkovni zbirki. Nato zaženite ukaz iz `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Najprej nastavite `DATABASE_URL` z uporabo zgoraj opisanega poziva z zakritim vnosom. Preizkus v živo potrebuje
dovoljenje za dostop do obeh podatkovnih zbirk z začetnimi podatki, zato uporabite omejeno prijavo v podatkovno zbirko
iz laboratorijske vaje 04, ne prijave za pripravo okolja. Ko končate vaje v živo, izbrišite obe spremenljivki okolja.
Dokončali ste vaje v živo.

Preizkus ne pripravlja okolja, ne/izbriše podatkovnih zbirk, ustvari vlog ali uvede česa v uporabo.
Preveri dejansko zavrnitev RLS brez konteksta, obe podatkovni zbirki prek znova uporabljene povezave,
sočasne operacije, čiščenje po povrnitvi transakcije in zavrnjena pisanja. Če DSN ni nastavljen,
pytest te preglede preskoči; lažne implementacije ne dokazujejo dejanskega delovanja RLS.

## Kaj ste se naučili

Z eno povezano aplikacijo se lahko naučite usmerjanja protokola, varnega dostopa do podatkovne zbirke, iskanja
in operativnih omejitev, ne da bi podvajali nepopolne izseke kode.
Vrnite se na [zemljevid lekcije](../README.md) ali začnite z
[uvodom](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->