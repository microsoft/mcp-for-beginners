# Predmemorirajte katalog bez dijeljenja podataka zakupca

Ova lekcija namijenjena je [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Srednja. **Procijenjeno vrijeme:** 45–60 minuta, bez vremena za postavljanje
i preuzimanja. Upotrijebite CPython `3.13.17` i službeni `mcp` SDK `2.3.0`.

Prije početka dovršite lekciju o [paginaciji](../pagination/README.md).
Koristi istu ideju kataloga i iste naredbe.

Saznajte kako poslužitelj klijentima priopćava koliko dugo rezultat ostaje svjež i tko ga smije
ponovno upotrijebiti. Zatim pogledajte kako SDK klijent iz predmemorije poslužuje ponovljena čitanja. Izvedivi
poslužitelj [poslužitelj](../../../../04-PracticalImplementation/caching/server.py) i [klijent](../../../../04-PracticalImplementation/caching/client.py) koriste službeni SDK.
Port [za TypeScript](typescript/README.md) pokreće iste scenarije uz
SDK za TypeScript.

## Ciljevi učenja

- Postavite `ttlMs` i `cacheScope` za rezultat ili ih popunite savjetom za cijeli poslužitelj.
- Predvidite koji će pozivi klijenta dosegnuti poslužitelj, a koji će biti posluženi iz predmemorije,
  i dokažite to brojenjem zahtjeva.
- Odaberite vrijednosti `cache_mode` za pojedinačni poziv: `use`, `refresh`, odnosno `bypass`.
- Zadržite privatne rezultate unutar jednog konteksta autorizacije kada se koristi
  zajednička pohrana.
- Poništite valjani unos kada stigne obavijest o promjeni i nikad nemojte predmemorirati
  ponovni pokušaj s više kružnih putovanja (MRTR) .
- Mjerite stabilnost prefiksa upita odvojeno od stope pogodaka predmemorije kataloga.

## Zašto koristiti predmemoriju?

Klijent često više puta zatraži isti popis ili resurs: prije svakog
kružnog poteza modela, nakon ponovnog povezivanja ili kada korisnik otvori ploču. Ako se odgovor
nije promijenio, svaki zahtjev uzalud troši vrijeme i kapacitet poslužitelja. Specifikacija
[predmemoriranja](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) omogućuje poslužitelju da potpunom rezultatu priloži dvije naznake:

| Polje | Značenje | Primjer u ovoj lekciji |
| --- | --- | --- |
| `ttlMs` | Koliko milisekundi klijent može smatrati da je rezultat svjež. `0` znači da odmah zastarijeva. | Popis kataloga: `60000`. Stanje uživo: `0`. |
| `cacheScope` | `"public"` ako rezultat ne sadrži podatke specifične za korisnika, `"private"` ako ih sadrži. | Stavke kataloga: `public`. Profil: `private`. |

Poslužitelji **moraju** uključiti te naznake u potpune rezultate za
`server/discover`, četiri metode popisa i `resources/read`. Rezultat
`input_required` iz razmjene
[s više kružnih putovanja](../../03-GettingStarted/18-multi-round-trip/README.md)
ne može se predmemorirati.

### TTL nije interval anketiranja

Zamislite `ttlMs` kao rok trajanja, a ne kao budilicu. Klijent provjerava
svježinu kada su mu podaci potrebni i ponovno ih dohvaća samo ako je kopija zastarjela.
Specifikacija navodi da klijenti **NE BI TREBALI** tretirati TTL kao interval anketiranja
koji pokreće automatsko dohvaćanje u pozadini. Implementacije koje ipak odluče
provoditi anketiranje **MORAJU** primjenjivati nasumično odstupanje i eksponencijalno čekanje.

Test hladnog, toplog i isteklog unosa to provjerava: kada unos istekne,
broj zahtjeva ne mijenja se dok vaš kod ponovno ne pročita unos.

## Pokrenite cijeli primjer

Iz ovog direktorija upotrijebite Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Klijent pokreće poslužitelj kao podproces, čita neke resurse više od
jednom i ispisuje dobivene rezultate. Svaki odgovor poslužitelja sadrži broj koji
se povećava sa svakim čitanjem koje dosegne poslužitelj. Isti broj znači da je klijent
poslužio to čitanje iz svoje predmemorije:

```json
{
  "supported_versions": ["2026-07-28"],
  "catalog": {"ttl_ms": 60000, "cache_scope": "public"},
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ]
}
```

Stvarni je izlaz uvučen i proteže se kroz više redaka. Tumačite ga ovako:

- Drugo čitanje stavke pogodak je u predmemoriji pa se ponavlja odgovor 1.
- Stanje uživo ima `ttlMs: 0`, pa oba čitanja dosežu poslužitelj.
- Treće čitanje profila koristi `cache_mode="refresh"`. Dohvaća odgovor 5
  i pohranjuje ga, pa se pri četvrtom čitanju ponovno koristi odgovor 5.

Ako PowerShell blokira aktivaciju, pokrenite `.\.venv\Scripts\python.exe` umjesto
za svaku naredbu. `python` umjesto

## Razumijevanje poslužitelja

[server.py](../../../../04-PracticalImplementation/caching/server.py) koristi SDK niske razine `Server` i postavlja naznake na dva
načina:

- **Naznaka za cijeli poslužitelj.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  popunjava oba polja na svakoj `resources/list` stranici. Specifikacija zahtijeva da
  svaka stranica jednog popisa koristi isti `cacheScope`, a naznaka za cijeli poslužitelj
  osigurava da je tako.
- **Vrijednosti za pojedinačne rezultate.** Obrađivač `resources/read` vraća `ttl_ms` i
  `cache_scope` za svaki `ReadResourceResult`, jer svaki URI treba
  različite vrijednosti. Polje koje postavi obrađivač uvijek ima prednost pred naznakom
  za cijeli poslužitelj.

| Resurs | `ttlMs` | `cacheScope` | Razlog |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Jednak je za sve i rijetko se mijenja. |
| `account://profile` | `30000` | `private` | Sadržaj ovisi o tome tko ga traži. |
| `status://live` | `0` | `private` | Mijenja se pri svakom čitanju. |
| `report://export` | `30000` | `private` | Najprije traži format putem razmjene s više kružnih putovanja. Klijent ga nikad ne predmemorira, bez obzira na postavljene naznake. |

`resources/list` vraća ovih šest resursa po tri, pa druga
stranica ima pokazivač `catalog-v1:3`. Tekst profila i izvješća navodi
pozivatelja koji ga `build_server(caller=...)` prima. Taj argument predstavlja
identitet koji razrješava vaša međuprogramska oprema za autentifikaciju; zadana je vrijednost "
prijavljeni korisnik".

Odaberite `public` samo kada rezultat ne sadrži ništa specifično za pozivatelja.
Zajednički pristupnik ili proxy može poslužiti javni rezultat bilo kojem korisniku, čak i ako je
izvorni zahtjev bio autentificiran.

## Razumijevanje klijenta

SDK `Client` predmemorira prema zadanim postavkama. `Client(server, mode="2026-07-28")` koristi
privatnu pohranu u memoriji za tog klijenta i uvažava naznake poslužitelja. Zadržite
njegov kontekst autorizacije nepromijenjenim tijekom cijelog vijeka trajanja klijenta, čak i bez
zajedničke pohrane. Proslijedite `cache=None` da biste isključili predmemoriranje.

Klijent predmemorira samo:

- Prvu **stranicu** od `tools/list`, `prompts/list`, `resources/list`, te
  `resources/templates/list`. Stranice nastavka s pokazivačem uvijek dosežu
  poslužitelj. Pokazivač koji je prazan niz smatra se pokazivačem, a ne prvom
  stranicom.
- `resources/read` rezultate, indeksirane prema URI-ju.

Poziv koji prosljeđuje `meta` uvijek dosegne poslužitelj, a zatim zamijeni
predmemorirani unos.

### Nikad nemojte predmemorirati ponovni pokušaj MRTR-a

Razmjena s više kružnih putovanja [odgovara na zahtjev s](../../03-GettingStarted/18-multi-round-trip/README.md)
, a zatim klijent ponavlja zahtjev `resultType: "input_required"`s
i `inputResponses` . Specifikacija navodi da se privremeni `requestState`rezultati s
ne mogu predmemorirati i da ne sadrže `resultType: "input_required"` naznake predmemoriranja. Također navodi da se rezultati dobiveni ponovnim slanjem zahtjeva putem
mehanizma zahtjeva s više kružnih putovanja, odnosno zahtjeva koji sadrže
ili
`inputResponses` NE SMIJU `requestState`—**predmemorirati jer ovise o** ulaznim podacima koji nisu dio ključa predmemorije.
pokazuje zašto. Njegov završni rezultat sadrži

`report://export` i `ttlMs: 30000` , no tekst ovisi o formatu koji je odabrao korisnik.
`cacheScope: "private"`Kad bi ga klijent predmemorirao samo prema URI-ju, sljedeće bi čitanje ponovno upotrijebilo
prethodni odgovor bez ponovnog upita.
Klijent Python SDK-a primjenjuje to pravilo umjesto vas. Nikad ne predmemorira rezultat

dobiven putem
, a poziv kojem zadate `input_required`ili
`input_responses` uvijek doseže poslužitelj bez `request_state` čitanja ili pisanja u predmemoriju. Svaki se krug računa kao stvarni zahtjev: dva
čitanja od
dosegnu poslužitelj četiri puta. `report://export` Odabir načina rada predmemorije

### Svaki poziv koji se može predmemorirati prihvaća način rada

Čita iz predmemorije? `cache_mode`:

| `cache_mode` | Piše u predmemoriju? | Koristite ga kada | zadano |
| --- | --- | --- | --- |
| `"use"` (Da) | Da | Uobičajena čitanja. | Ne |
| `"refresh"` | Da | Znate da su se podaci promijenili, primjerice nakon vlastitog zapisivanja. | Ne |
| `"bypass"` | Ne | Potreban vam je jednokratni svježi odgovor bez utjecaja na predmemoriju. | Kada se unosi izbacuju |

### TTL nije jedini način na koji unos može zastarjeti. Klijent izbacuje i:

prvu stranicu popisa kada pokazivač nastavka vrati

- . Specifikacija navodi da ako pokazivač postane `-32602`
  (`Invalid Params`)nevažeći, klijent
  TREBAO BI **odbaciti sve predmemorirane stranice i ponovno dohvatiti podatke** od početka.
  Popis ili resurs kada na
- toku stigne odgovarajući događaj promjene. Lekcija o
  `subscriptions/listen` pretplatama
  [prikazuje sam tok.](../../03-GettingStarted/19-subscriptions/README.md)
  Poništavanje pri obavijesti o promjeni

### Specifikacija navodi da, kada se zaprimi relevantna obavijest dok je predmemorirani

odgovor još svjež, obavijest
poništava **predmemorirani** odgovor i treba ga smatrati odmah zastarjelim. U
, obavijesti o promjeni stižu putem `2026-07-28`toka, pa ih primate samo
dok je otvoren `subscriptions/listen` blok
. `client.listen(...)` U Python SDK-u to je poništavanje

automatsko **. Ne pišete nikakav**. kod za izbacivanje. Dok je tok slušanja otvoren, klijent izbacuje odgovarajuće
unose prije nego što vaša petlja primi događaj:
Događaj

| Unosi koje SDK izbacuje | Popis alata promijenjen |
| --- | --- |
| Predmemorirana | prva stranica. `tools/list` Popis upita promijenjen |
| Predmemorirana | prva stranica. `prompts/list` Popis resursa promijenjen |
| Predmemorirane | i `resources/list` prve stranice. Promjena popisa ne izbacuje `resources/templates/list` unose. `resources/read` Resurs ažuriran |
| Predmemorirani unos | samo za taj URI. `resources/read` Stoga će sljedeće čitanje nakon događaja točno jednom dosegnuti poslužitelj, a |

čitanje nakon njega ponovno će biti iz predmemorije. Ako za promjenu saznate na neki drugi način,
primjerice putem web-dojavnika, pri sljedećem čitanju sami proslijedite
. `cache_mode="refresh"` povezuje

`build_server(bus=...)` obrađivač s `subscriptions/listen` sabirnicom događaja u memoriji, tako da testovi mogu objaviti promjenu dok je unos
još svjež.
Sigurno dijeljenje pohrane predmemorije

## Pristupnik ili višekorisnički poslužitelj koji dijeli pohranu mora razdvojiti

kontekste **autorizacije
a ne samo korisnike. Isti subjekt može imati različite opsege,**, zakupce, vjerodajnice ili efektivne dozvole. Specifikacija navodi da se privatne
predmemorije
ne smiju **dijeliti između konteksta autorizacije, uključujući** različite pristupne tokene.
Pomoćna funkcija

u `AuthorizationContext` client.py [stvara particiju](../../../../04-PracticalImplementation/caching/client.py) na temelju izdavatelja, subjekta, zakupca, publike, efektivnih opsega, identiteta
vjerodajnice i revizije pravila autorizacije. Prije izračuna sažetka razvrstava opsege,
pa redoslijed opsega ne mijenja particiju.
Ovaj primjer konfiguracije koji se može pokrenuti koristi

testne sklopove **a ne stvarnu**, autentifikaciju. U aplikaciji popunite svako polje iz pouzdane
međuprogramske opreme za autentifikaciju i autorizaciju, nakon što ona provjeri vjerodajnicu
i razriješi efektivne dozvole:
obavezno je uz prilagođenu pohranu. Nikad nemojte koristiti samo ID

```python
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from client import AuthorizationContext

context = AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://contoso.example/mcp",
    scopes=frozenset({"profile:read"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)
store = InMemoryResponseCacheStore()
cache = CacheConfig(
    store=store,
    partition=context.cache_partition(),
    target_id="https://contoso.example/mcp",
)
```

- `partition` principala niti vjerovati vrijednosti
  , argumentu alata ili neprovjerenim tvrdnjama tokena da biste `clientInfo`odabrali particiju. Sažimanje polja ne provjerava vjerodajnice niti dodjeljuje dozvole.
  neprozirni je identifikator koji pouzdana međuprogramska oprema dodjeljuje
- `credential_id` jednoj provjerenoj vjerodajnici. Promijenite ga pri rotaciji tokena, čak i ako su subjekt
  i opsezi ostali nepromijenjeni. Ne stavljajte pristupne tokene u ključeve predmemorije ni zapisnike.
  mijenja se kada se promijeni efektivna autorizacija, primjerice pri opozivu
- `policy_revision` dozvole bez novog tokena. Ovaj primjer koristi pravilo koje se temelji na opsegu; uključite
  sve dodatne uloge ili tvrdnje o kojima ovisi vaše pravilo ili
  onemogućite ponovno korištenje predmemorije ako ne možete pouzdano utvrditi ekvivalentne kontekste.
  Izradite novi
- s novom particijom kad god se promijeni `Client` bilo koje **od ovih** polja konteksta, uključujući smanjene opsege za isti subjekt.
  Nemojte ponovno upotrebljavati stari klijent nakon promjene autorizacije.
  Nemojte ponovno upotrebljavati stari klijent nakon promjene autorizacije.
- `target_id` identificira poslužitelj. Obavezno je uz prilagođenu pohranu kada
  poslužitelj nije URL, primjerice podproces stdio.

Autentificirajte i autorizirajte prije traženja privatnih podataka u predmemoriji. TTL
ne produljuje valjanost vjerodajnice i `cacheScope` ne zamjenjuje
kontrole pristupa za pojedine resurse. Tekst profila i vrijednosti konteksta u ovom laboratoriju
služe kao testni podaci; laboratorij ne implementira provjeru tokena ni servis za dopuštenja.

> [!WARNING]
> `share_public=True` poslužuje unose koje je poslužitelj označio `"public"` svakoj
> particiji koja je također omogućila tu mogućnost. Omogućite je samo za poslužitelje kojima vjerujete da će
> ispravno označavati svoje rezultate. Pogrešno označen privatni rezultat procurio bi
> između korisnika. Privatni se unosi nikad ne dijele, bez obzira na ovu postavku.

## Broj zahtjeva koji stižu do poslužitelja

Test predmemorije koji provjerava samo stanje klijenta može proći iako klijent i dalje
poziva poslužitelj ili poslužuje podatke jednog pozivatelja drugome. Poslužitelj u ovom laboratoriju
bilježi svaki zahtjev koji prime njegovi rukovatelji, kao `(method, cursor or
URI)` parove u `Counters.requests`. Port u TypeScriptu čuva isti zapis
u `RequestLog`. Svaki test provjerava taj zapis i koristi testni sat
umjesto čekanja da TTL istekne.

| Scenarij | Zahtjevi koji stižu do poslužitelja | Pythonov test | TypeScriptov test |
| --- | --- | --- | --- |
| Čitanje iz prazne predmemorije | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Ponovno čitanje unutar TTL-a | 0 dodatnih | Isti test | Isti test |
| Čitanje nakon isteka | 1 dodatni pri sljedećem čitanju. Sam istek ne šalje ništa. | Isti test | Isti test |
| Različiti kursori | 1 za prvu stranicu, zatim 1 za svaki poziv za nastavak, čak i za ponovljeni kursor | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Prazan kursor `""` | 1, poslan kao kursor. Ne poslužuje se prva stranica iz predmemorije. | Isti Pythonov test i [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Promjena pozivatelja u zajedničkoj pohrani | 1 po kontekstu autorizacije za privatni profil, dakle 2 za dva pozivatelja. Nijedan pozivatelj nikad ne vidi unos drugoga. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Popis resursa promijenio se dok je popis još svjež | 1 dodatni, jedanput. Naknadna čitanja ponovno dolaze iz predmemorije, a pročitani unosi ostaju predmemorirani. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Resurs je ažuriran | 1 dodatni samo za taj URI | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR razmjena ili unaprijed zadani ponovni pokušaj | Svaki krug, svaki put: 2 po dovršenom čitanju, 1 po unaprijed zadanom ponovnom pokušaju | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

Port za [TypeScript](typescript/README.md) ima nekoliko razlika koje možete
vidjeti u brojevima. Njegov klijent obilazi svaku stranicu pri pozivu bez kursora
`listResources()` i predmemorira objedinjeni popis, pa hladan popis ovdje šalje dva
zahtjeva. Ne izbacuje predmemorirane stranice pri `-32602`, pa ih laboratorij osvježava
sam. Također `readResource()` predmemorira i rezultat dobiven putem
`input_required`, pa laboratorij za TypeScript izvodi MRTR krugove izvan predmemorije.

### Stabilnost prefiksa upita mjerite zasebno

Pogodak u predmemoriji kataloga štedi MCP zahtjev. Predmemorija upita davatelja modela
štedi nešto drugo: ponovno koristi prethodno obavljeni posao samo ako je početak upita
potpuno jednak bajt po bajt kao prošli put. To su dva različita broja, zato
ih mjerite zasebno.

[client.py](../../../../04-PracticalImplementation/caching/client.py) prikazuje katalog za upit modela pomoću
`catalog_prompt_prefix()`. Zadržava redoslijed poslužitelja i izostavlja
sve što se mijenja pri svakom dohvaćanju. Tijekom pet izmjena s modelom (hladno, toplo, isteklo,
nakon promjene popisa, pa ponovno toplo),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
bilježi oba broja:

| Mjera | Rezultat tijekom pet izmjena | Razlog |
| --- | --- | --- |
| Stopa pogodaka u predmemoriji kataloga | 2 od 5 čitanja prve stranice | Istek i promjena popisa zahtijevaju ponovno dohvaćanje. |
| Stabilan prefiks upita | 1 različit prefiks | Sadržaj kataloga nije se promijenio, pa ponovno dohvaćanje prikazuje iste bajtove. |
| Prefiks s vremenskom oznakom dohvaćanja | 5 različitih prefiksa | Jedna promjenjiva vrijednost onemogućuje ponovnu upotrebu predmemorije upita, čak i uz pogodak u predmemoriji. |

Niska stopa pogodaka u predmemoriji kataloga ne mora značiti da gubite mogućnost ponovne upotrebe predmemorije upita, a
visoka stopa ne jamči je. Vježba: tekst namijenjen modelu prikazujte samo iz
sadržaja kataloga, stabilnim redoslijedom, a vremenske oznake i ID-jeve zahtjeva
izostavite iz prefiksa upita. Predmemoriranje upita pripada davatelju modela,
a ne MCP-u, i ovaj laboratorij ne poziva model niti mjeri predmemoriju davatelja.

### Dokažite da test izolacije može pasti

Vježba: nakon što napišete test izolacije, pokvarite kod koji test štiti i
provjerite pada li test iz očekivanog razloga. U datoteci
[client.py](../../../../04-PracticalImplementation/caching/client.py), neka `cache_partition()` vraća isti niz za
svaki kontekst, a zatim pokrenite:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob sada prima Alicein profil iz predmemorije i test pada. Izlaz
sadrži:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Poništite promjenu i ponovno pokrenite test prije nego što nastavite. Test koji i dalje
prolazi uz stalnu particiju ne dokazuje da su pozivatelji međusobno izolirani.

## Provjerite ponašanje

Testovi za [predmemoriranje](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) koriste stvarne SDK
klijente povezane s ovim poslužiteljem. Umjesto čekanja koriste testni sat. Provjeravaju da:
Uputa za popis poštuje se točno do isteka

- Uputa za popis poštuje se točno do isteka `ttlMs` nakon toga slijedi ponovno dohvaćanje.
- Stranice za nastavak uvijek stižu do poslužitelja, a zastarjeli kursor izbacuje
  prvu stranicu iz predmemorije.
- `ttlMs: 0`, `refresh`, i `bypass` ponašaju se kako je opisano u gornjoj tablici.
- U zajedničkoj pohrani drugi principal ponovno dohvaća privatne rezultate. Ako je
  `share_public` omogućeno na oba klijenta, javni se rezultati ponovno upotrebljavaju, ali
  privatni ne.
- Isti subjekt ponovno upotrebljava privatni unos samo uz isti kontekst
  autorizacije. Smanjeni opseg, rotirana vjerodajnica, promijenjena revizija pravila
  ili drugi klijent svaki zahtijevaju novo čitanje, čak i uz `share_public=True`.
- Hladna, topla čitanja i čitanja nakon isteka, različiti kursori, promjena pozivatelja, promjena
  popisa, ažuriranje resursa i MRTR krugovi šalju točno onoliko zahtjeva koliko je navedeno u
  [tablici broja zahtjeva](#count-the-requests-that-reach-the-server).
- Stabilnost prefiksa upita mjeri se zasebno od stope pogodaka u predmemoriji
  kataloga: jedan prefiks tijekom pet izmjena, a pogodak u predmemoriji ostvaren je samo dva puta.
- Dokumentirani klijent ispisuje prethodno prikazani izlaz.

Testovi za [straničenje](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) provjeravaju da se
prazan kursor i izostavljeni kursor obrađuju zasebno.

Iz ovog direktorija pokrenite paket testova za Python:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Da biste pokrenuli iste scenarije u TypeScriptu, slijedite upute za
[port za TypeScript](typescript/README.md).

## Nastavite učiti

**Provjerite:** Poslužitelj vraća `ttlMs: 300000` za `tools/list`. Treba li vaš
klijent pozivati `tools/list` svakih pet minuta? Ne. TTL govori klijentu koliko dugo
njegova kopija ostaje svježa. Ponovno dohvatite popis kada vam zatreba, ako je
kopija zastarjela.

Zatim saznajte kako događaji promjena zamjenjuju dohvaćanje u pravilnim razmacima u lekciji o
[pretplatama](../../03-GettingStarted/19-subscriptions/README.md), ili se
vratite na [praktičnu implementaciju](../README.md).

## Podrijetlo izvora

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`, i `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` i `@modelcontextprotocol/server@2.4.0`
  za [port za TypeScript](typescript/README.md).
- [Specifikacija predmemoriranja](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  i [zapis promjena od 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Specifikacija straničenja](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->