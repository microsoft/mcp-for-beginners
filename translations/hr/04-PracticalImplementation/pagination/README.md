# Paginacija i veliki skupovi rezultata

Ova je lekcija namijenjena korisnicima [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Srednja. **Procijenjeno trajanje:** 45–90 minuta, ne uključujući postavljanje
i preuzimanja. Koristite CPython `3.13.17` i službeni `mcp` SDK `2.3.0`.

Prije početka dovršite [praktičnu implementaciju](../README.md) ili budite
naviknuti pokretati Python klijent i poslužitelj putem standardnog ulaza/izlaza
(`stdio`). Kursor je oznaka koju poslužitelj daje za sljedeću stranicu;
neprozirni kursor je onaj koji klijent tretira kao neprotumačenu vrijednost.

Naučite vraćati ograničene stranice, prenositi neprozirni kursor, očuvati stabilan redoslijed
i odbacivati nevažeće kursore. Izvršni
[poslužitelj](../../../../04-PracticalImplementation/pagination/server.py) i [klijent](../../../../04-PracticalImplementation/pagination/client.py) koriste službeni SDK.

## Zašto koristiti paginaciju?

Vraćanje cijele baze podataka ili direktorija može iscrpiti memoriju, odgoditi prvi
koristan odgovor i premašiti ograničenje konteksta ili zahtjeva klijenta. Dohvaćajte i
obrađujte jednu ograničenu stranicu odjednom.

MCP podržava paginaciju kursorima za `tools/list`, `resources/list`,
`prompts/list`, i `resources/templates/list`. Stranica sadrži zapise i,
kad postoji sljedeća stranica, `nextCursor`. Klijent šalje upravo tu vrijednost kao
`cursor` u sljedećem zahtjevu. Ako vrijednost izostaje ili je null, `nextCursor` obilazak se završava.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Pokretanje cjelovitog primjera

U ovom direktoriju upotrijebite Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Klijent pokreće vlastiti podproces i ispisuje nazive svih dvanaest stavki u JSON-u.
Testni skup obuhvaća ovaj katalog, ogledni primjer s praznim kursorom, vježbu s predmemoriranjem
i praktični primjer u Pythonu.
Potražite `"items": ["Item 001", ... "Item 012"]` i
`"supported_versions"` koji sadrže `2026-07-28`. Točan JSON ispisuje se u
jednom retku. Za raniji prekid pritisnite Ctrl+C.

Ako PowerShell blokira aktivaciju, izravno upotrijebite interpreter:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
zatim `.\.venv\Scripts\python.exe client.py` i
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` nakon
instalacije. Ako uvoz ne uspije, provjerite je li naredba za instalaciju uspjela
u aktivnom okruženju.

**Rješavanje problema u sustavu Windows:** Otkrivanje može isteći čak i uz
`PYTHONUNBUFFERED=1`. Ako klijent ili testovi isteknu čekajući
`server/discover`, provjerite verzije Pythona i `mcp` , zabilježite pogrešku
i nemojte pretpostaviti da je katalog obiđen.

Katalog je javan, nepromjenjiv i namjerno malen: dvanaest resursa
poslužuje se u stranicama od četiri stavke. Ne prikazuje performanse baze podataka ni
autorizaciju. Obje krajnje točke lokalni su procesi stdio, a ne udaljene usluge.

## Razumijevanje implementacije

### Povratni pozivi poslužitelja

[server.py](../../../../04-PracticalImplementation/pagination/server.py) koristi povratni poziv SDK-a niske razine `on_list_resources` jer
mora izričito upravljati paginacijom. Povratni je poziv funkcija koju
SDK poziva kad stigne zahtjev. Taj povratni poziv prima parametre
paginacije i vraća `ListResourcesResult`. SDK dodaje pojedinosti o poslužitelju
i savjete za predmemoriranje: private znači da rezultat nije namijenjen zajedničkoj predmemoriji,
a nulti rok trajanja znači da ga ne treba ponovno upotrijebiti kao svjež rezultat.

Poslužitelj prepoznaje samo točne oznake koje može izdati za verziju
kataloga `v1`. Nikad ne pretvara proizvoljan ulaz u neprovjereni pomak u popisu.
Prazan, neispravan, izvan raspona ili zastario kursor vraća `-32602`
(`Invalid Params`), umjesto da neprimjetno ponovno započne od prve stranice. Ovaj
poslužitelj nikad ne izdaje `""`, stoga je ovdje prazan kursor jednostavno onaj koji nije
izdao. Drugi poslužitelj može izdati `""` kao stvarni kursor; pogledajte
[Razlikovanje praznog kursora od izostavljenog](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` razrješava samo URI-jeve prisutne u istom katalogu; nepoznata
stavka također vraća `-32602`.

Tekstualni prikaz tih oznaka nije klijentsko sučelje. Klijenti
ne smiju ih raščlanjivati, uvećavati ni sami stvarati.

### Obilazak klijenta

[client.py](../../../../04-PracticalImplementation/pagination/client.py) odabire trenutačni protokol i šalje
`server/discover` kako bi provjerio što poslužitelj podržava. SDK sadrži i
unaprijed ispunjen rezultat otkrivanja kad je odabrana verzija. Sam taj lokalni rezultat
ne dokazuje da je poslužitelj primio zahtjev, pa klijent provjerava i
upotrebljava stvarni odgovor.

Zatim obilazak:

1. Zahtijeva prvu stranicu bez kursora.
2. Obrađuje vraćene stavke i čita njihove resurse.
3. Prosljeđuje `next_cursor` neizmijenjen.
4. Zaustavlja se samo kad nema sljedećeg kursora. Provjera je `cursor is None`, pa
   kursor kao prazan niz nastavlja obilazak.
5. Odbacuje ponovljeni kursor umjesto da se vrti u beskonačnoj petlji.

Pomoćna funkcija `iter_pages(client)` u [client.py](../../../../04-PracticalImplementation/pagination/client.py) provodi korake 1,
3, 4 i 5 te vraća po jednu stranicu.

Ovaj jednostavni prikaz prikuplja nazive dvanaest stavki radi čitljivog ispisa.
Za velike skupove podataka obrađujte ili vraćajte svaku stranicu unutar petlje umjesto da
zadržavate sve stavke. Također ograničite ukupan broj stranica, proteklo vrijeme i nizvodna
čitanja resursa prema ograničenjima svoje aplikacije.

## Razlikovanje praznog kursora od izostavljenog

Zahtjev bez `cursor` traži prvu stranicu. Zahtjev s
`cursor: ""` traži stranicu koju je poslužitelj označio praznim nizom.
To su različiti zahtjevi i treba ih tretirati različito.

Specifikacija [paginacije](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
navodi:

- Klijenti **MORAJU** tretirati kursore kao neprozirne tokene.
- Prazan niz valjan je kursor i zato se **NE SMIJE** tretirati kao
  kraj rezultata.
- Klijenti **TREBAJU** tretirati izostanak `nextCursor` kao kraj rezultata.
- Nevažeći kursori **TREBAJU** uzrokovati pogrešku s kodom `-32602`.
- Klijenti **NE SMIJU** pretpostavljati da je veličina stranice fiksna.

Specifikacija [predmemoriranja](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
dodaje da poslužitelji **MORAJU** primjenjivati iste `cacheScope` na sve stranice odgovora
za određeni zahtjev za popis.

Vježba: u Pythonu usporedite kursor s `None`. `if not cursor` i
`if cursor:` oboje tretiraju `""` kao „nema više stranica”, pa se obilazak prerano zaustavlja
i neprimjetno odbacuje ostatak popisa. U TypeScriptu usporedite s
`undefined` umjesto da provjeravate istinitost vrijednosti.

Testovi [paginacije](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) upotrebljavaju mali
ogledni poslužitelj čija je prva `nextCursor` vrijednost `""`. Svaki slučaj provjeravaju
zasebno:

| Test | Zahtjev | Što se njime dokazuje |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Bez kursora | Poslužitelj vraća prvu stranicu, a njezin `nextCursor` iznosi `""`, što znači da slijede dodatni rezultati. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Poslužitelj vraća drugu stranicu, a ne prvu. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Obilazak ne šalje kursor, zatim šalje `""`, pa `page-3`, vraća svih pet stavki i svaka stranica ima isti `ttlMs` i `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Predmemorirana prva stranica, zatim `cursor: ""` | Klijent SDK-a predmemorirao je samo stranicu bez kursora. Zahtjev s `""` ipak je stigao do poslužitelja. |

Da biste sami provjerili testove, promijenite `if cursor is None` u `iter_pages` u
`if not cursor` i pokrenite ih. Test obilaska neće proći jer se dohvaća samo prva
stranica. Nakon toga poništite promjenu.

## Odabir strategije za kursore

| Podaci | Prikladan pristup | Važno ograničenje |
| --- | --- | --- |
| Nepromjenjivi katalog | Točne oznake s verzijom | Odbacivanje zastarjelih verzija |
| Tablica koja se mijenja | Stabilni ključ uz dodatni ključ za razrješavanje jednakosti | Definirati ponašanje pri umetanju/i brisanju |
| Izvješće snimljeno u određenom trenutku | ID snimke i posljednji ključ | Istek zadržanih snimki |
| Privatni upit | Stanje zaštićeno i povezano s pozivateljem | Ponovna autorizacija na svakoj stranici |

Kad više redaka ima istu vrijednost za sortiranje, dodatni ključ za razrješavanje jednakosti jest dodatna jedinstvena vrijednost,
primjerice ID stavke, koja im daje dosljedan redoslijed.

Neprozirno ne znači šifrirano ili nepredvidljivo. Kursor nije autentikacija
ni dopuštenje za čitanje stavke. Base64 prikazuje podatke kao tekst i lako se
dekodira; to nije šifriranje. Sam Base64 ne osigurava ni cjelovitost ni
povjerljivost. Za osjetljive podatke povežite stanje kursora s potvrđenim
pozivateljem, upitom, redoslijedom sortiranja, verzijom skupa podataka i istekom. Odbacite izmijenjeno ili
isteklo stanje i izbjegavajte pohranjivanje tajni u kursorima.

Za baze podataka primijenite sortiranje, filtriranje i ograničenja stranica na izvoru podataka.
Učitavanje svih redaka pa njihovo rezanje ne rješava problem pritiska na memoriju.
Nemojte pretpostavljati da je redoslijed iteracije direktorija stabilan između zahtjeva za stranicama.

## Provjera ponašanja

Testovi [protokola](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) upotrebljavaju stvarne klijente SDK-a
i podprocese. Provjeravaju:

- Sve tri stranice imaju ograničen broj stavki, uređene su, potpune i ne preklapaju se.
- Posljednja stranica nema kursor za nastavak.
- Ponovljeni zahtjev za prvom stranicom daje deterministički rezultat.
- Nevažeći i zastarjeli kursori uzrokuju pogreške umjesto odgovora koji izgleda uspješno.
- Navedene resurse moguće je pročitati; čitanje nepoznatih resursa ne uspijeva.
- Prisutni su trenutačne vrste rezultata i polja predmemorije.

Testovi [paginacije](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) zasebno provjeravaju
izostavljene i prazne nizove kao kursore, kako je opisano u odjeljku
[Razlikovanje praznog kursora od izostavljenog](#tell-an-empty-cursor-from-an-omitted-one).
U ovom direktoriju pokrenite obje datoteke:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Uz [postavljanje Inspector CLI-ja](../README.md#inspector-cli-setup), pokrenite:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Naredba za popis u Inspectoru može automatski pratiti kursore i prikazati svih
dvanaest stavki. Upotrijebite testove SDK-a za pregled pojedinačnih stranica s četiri stavke.

## Nastavak učenja

**Provjerite:** Zašto klijent mora neizmijenjen proslijediti `nextCursor` ? Značenje oznake određuje poslužitelj; njezino stvaranje ili mijenjanje može odabrati
pogrešnu stranicu ili izazvati pogrešku zbog nevažećeg kursora.
? Značenje oznake određuje poslužitelj; njezino stvaranje ili mijenjanje može odabrati

Prošli ste tri ograničene stranice i naučili da kursor nije odobrenje za
autorizaciju. Vratite se na [praktičnu implementaciju](../README.md), ili
nastavite na [najbolje prakse](../../08-BestPractices/README.md) i
[studije slučaja](../../09-CaseStudy/README.md). Za dublji kontekst upravljanja kontekstom
pogledajte izbornu lekciju o [inženjerstvu konteksta](../../05-AdvancedTopics/mcp-contextengineering/README.md) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->