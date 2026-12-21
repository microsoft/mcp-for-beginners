# Rješenje za maloprodajnu bazu podataka i dohvat

Ova je lekcija namijenjena [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Koristite **CPython 3.13.17**, **mcp 2.3.0**, i neobavezni **Inspector 2.18.0**.
Ovo je zajednička aplikacija koju je moguće pokrenuti za
[svih 13 laboratorijskih vježbi iz modula 11](../README.md). Započnite s
[uvodom](../00-Introduction/README.md), a zatim upotrijebite ovaj vodič za postavljanje.
Svaka laboratorijska vježba traje 45–90 minuta, ne računajući postavljanje, preuzimanja i dodjelu resursa.

## Što ćete izraditi

Aplikacija izlaže alate samo za čitanje za provjeru ispravnosti, shemu, sažetak prodaje, semantičko/hibridno pretraživanje
i alate za preporuke. Poslužitelj upotrebljava službeni `MCPServer` usmjerivač.
Klijenti izričito otkrivaju alate pomoću `mode="2026-07-28"`. Ako nije odabrana trgovina, upotrebljava se
zahtjev s više povratnih obilazaka (MRTR): poslužitelj traži unos, a klijent
ponavlja zahtjev s odgovorom. Testovi pregledavaju dovršene rezultate i rezultate koji zahtijevaju unos
na stvarnoj stdio vezi.

U produkciji se upotrebljava PostgreSQL/s pgvectorom i Azure OpenAI u Microsoft Foundryju.
Testovi zamjenjuju samo te vanjske granice ubrizgavanjem ovisnosti kroz konstruktor.
Ne postoji prekidač za lažne podatke u produkciji, zamjenska vektorska pričuva, alat za proizvoljan SQL
ni neautentificirani HTTP slušač.

## Pokretanje bez vanjskih usluga

U korijenskom direktoriju repozitorija u PowerShellu:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Provjerite prikazuje li Python `3.13.17`. Na macOS-u/i Linuxu upotrijebite
`.venv/bin/python` i odgovarajuću sintaksu ljuske.

Zahtjevi za testiranje uključuju i zahtjeve za izvođenje. Sve izravne verzije komponenti za izvođenje
fiksirane su u datoteci [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Zahtjevi za testiranje
instaliraju i PostgreSQL parser za provjeru sintakse SQL-a. Nisu potrebni prijava u oblak,
baza podataka, Dockerova pozadinska usluga, plaćena usluga ni desktop host.

Ako nema `TEST_DATABASE_URL` pokreće se jedno izričito preskakanje testa uživo s bazom podataka. Uspješno
izvanmrežno izvođenje nema neuspjelih testova; preskakanje ne provjerava RLS.
Izvanmrežne lažne implementacije su isključivo testni kod u `tests/fakes.py` i
`tests/stdio_server.py`; nemojte ih pokretati kao produkcijski poslužitelj.

## Konfigurirajte stvarnu aplikaciju

Pregledajte [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Po želji ga kopirajte lokalno, ali imajte na umu da
Python ne učitava `.env` automatski. Vrijednosti zadajte putem ljuske
ili hosta. Nikad nemojte predati pohranjene nizove za povezivanje ni tokene.

| Postavka | Značenje |
| --- | --- |
| `DATABASE_URL` | Ograničeni, lozinkom zaštićeni asinkroni PostgreSQL DSN; nije prijava/superkorisnika za dodjelu resursa |
| `ALLOWED_STORES` | ID-jevi trgovina odvojeni zarezima koje odabire pouzdani lokalni operator, na primjer `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Neobavezno do unosa podataka za/pretraživanje: HTTPS krajnja točka resursa bez putanje projekta |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Naziv vašeg stvarnog kompatibilnog modela za ugrađivanje |
| `EMBEDDING_DIMENSIONS` | `1536`, usklađenog sa shemom i prilagodnikom |
| `INGEST_DATABASE_URL` | DSN za unos podataka namijenjen samo operatoru; nikad se ne daje MCP hostu |
| `TEST_DATABASE_URL` | Neobavezna, unaprijed popunjena jednokratna baza podataka uz ograničenu prijavu za izvođenje |

Ovo je **granica povjerenja za lokalni stdio**. Nemojte prihvaćati `ALLOWED_STORES` od
pozivatelja alata, metapodataka klijenta ni neprovjerenih HTTP zaglavlja. Za posluživanje/više korisnika
, dovršite [dodatni dizajn autorizacije](../02-Security/README.md)
prije izlaganja slušača.

## Dodjela resursa za PostgreSQL

Upotrijebite novu, namjensku jednokratnu bazu podataka s dostupnim pgvectorom i odgovarajućom
lozinkom/TLS-om/i mrežnom konfiguracijom. Kao operator zadužen za dodjelu resursa primijenite
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) jednom, a zatim [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Slijedite upute iz [laboratorijske vježbe za bazu podataka](../04-Database/README.md) za korake za ulogu i/lozinku.

Shema stvara ulogu s dopuštenjem samo za SELECT i nameće RLS za sve `mcp_reader` tablice klijenata.
Dajte aplikaciji zasebnu prijavu koja nije vlasnik i nasljeđuje tu ulogu. Nikad joj
nemojte dodijeliti privilegije superkorisnika, `BYPASSRLS`dopuštenja za pisanje ni pravo proizvoljnog stvaranja shema.
Pri pokretanju se odbijaju očite uloge koje zaobilaze zaštitu; dodjele u bazi podataka/i vlasništvo i dalje zahtijevaju
pregled operatora i provjeru uživo.

Početni su podaci sintetički, a poznati su iznosi: prihod od jakni za kišu u Seattleu iznosi
`"160.00"` za dvije jedinice; prihod od vrtlarskih rukavica u Redmondu iznosi `"36.00"` za tri jedinice.
Skripta za početne podatke ne izmišlja vektorske reprezentacije.

## Pokretanje sa stvarnim ovisnostima

Kad su zadani `DATABASE_URL` i `ALLOWED_STORES=seattle` , pokrenite:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Unesite cijeli DSN za izvođenje u maskirani upit, na primjer
`postgresql://zava_app:<password>@<host>:5432/zava_lab` uz stvarnu
lozinku i host. Rezervirane znakove u lozinci kodirajte postotnim kodiranjem
prema zahtjevima URI-ja za PostgreSQL vezu. Nemojte lijepiti vjerodajnice u praćenu
datoteku ni prijavu problema.
Varijabla okruženja koja se time postavlja dostupna je ovom procesu i njegovoj
djeci; upotrijebite pouzdani terminal i izbrišite je kad završite s
`Remove-Item Env:DATABASE_URL`.

Klijent upotrebljava Python iz ovog okruženja za pokretanje `server.py`, izričito
otkriva alate i zatražuje izvješće o prodaji u Seattleu. Naredba hosta za sam
poslužitelj glasi `python server.py` uz upotrebu ovog virtualnog okruženja.
Čeka MCP ulaz putem stdio veze; nije URL preglednika.

Konfiguracija Foundryja potrebna je samo za pretraživanje i unos podataka. Upotrijebite
[laboratorijsku vježbu za pretraživanje](../07-Semantic-Search/README.md) da biste zasebnom identitetu davatelja
dodijelili pristup, generirali stvarne vektore pomoću `python ingest.py`i usporedili
semantičke/hibridne/rezultate preporuka. Promjena modela zahtijeva ponovno
unošenje podataka, umjesto miješanja vektorskih prostora.

## Provjera izolacije u stvarnom PostgreSQL-u

Postavite `TEST_DATABASE_URL` na ograničenu prijavu za izvođenje za već popunjenu
namjensku bazu podataka. Zatim pokrenite iz `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Najprije postavite `DATABASE_URL` pomoću maskiranog upita iznad. Testu uživo potrebno je
dopuštenje za pristup objema početnim trgovinama, stoga upotrijebite ograničenu prijavu za bazu podataka
iz laboratorijske vježbe 04, a ne prijavu za dodjelu resursa. Izbrišite obje varijable okruženja kad
završite s vježbama uživo.

Test ne dodjeljuje resurse, ne/briše baze podataka, ne stvara uloge ni ne implementira ništa.
Provjerava stvarno odbijanje pristupa RLS-om bez konteksta, obje trgovine na ponovno upotrijebljenoj vezi,
istodobne operacije, čišćenje nakon vraćanja transakcije i odbijanje pisanja. Bez DSN-a
pytest preskače te provjere; lažne implementacije ne potvrđuju stvarno ponašanje RLS-a.

## Što ste naučili

Jedna povezana aplikacija može poučavati usmjeravanje protokola, siguran pristup bazi podataka, dohvat
i operativne granice bez dupliciranja nepotpunih isječaka.
Vratite se na [pregled lekcija](../README.md) ili započnite
[uvod.](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->