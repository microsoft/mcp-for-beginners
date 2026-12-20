# Najbolje prakse za razvoj MCP-a

[![Video lekcija o najboljim praksama za razvoj MCP-a](../../../translated_images/hr/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Videozapis je dodatni materijal. Za aktualni protokol koristite verzionirane smjernice i izvršive primjere
u nastavku.

## Pregled

Izradite pouzdane alate Model Context Protocol (MCP) provjerom triju stvari:
poruka između klijenta i poslužitelja, ponašanja vaše aplikacije i
vanjskih usluga koje poziva. Uspješan jedinični test ne dokazuje da
klijent i poslužitelj mogu komunicirati ni da je implementacija spremna za produkciju.

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Uključuje lokalni MCP poslužitelj i klijent u Pythonu te neobaveznu vježbu
pouzdanosti za SQLite. Primjeri koriste izmišljene podatke i ne zahtijevaju
račun za uslugu u oblaku ni API ključ modela.

**Razina:** Srednja. **Trajanje:** 20–40 minuta, ne uključujući postavljanje i preuzimanje.

## Prije početka

Dovršite [Praktičnu implementaciju](../04-PracticalImplementation/README.md)
ili odgovarajuću početnu vježbu s MCP poslužiteljem i klijentom. Trebali biste biti upoznati
s funkcijama u Pythonu, JSON objektima, alatima naredbenog retka i pojmovima MCP-a
*klijent*, *poslužitelj*, i *alat*. Ne morate imati iskustva s produkcijskim implementacijama.

Počnite s pretraživanjem dokumenata u nastavku, a zatim pomoću njegovih testova povežite svaku
praksu s vidljivim rezultatom. Nakon provjere znanja odaberite
neobaveznu lekciju o pouzdanosti ili nastavite na studije slučaja.

## Ciljevi učenja

Do kraja ove lekcije moći ćete:

- Oblikovati usredotočene alate s ograničenim ulazima i strukturiranim izlazima.
- Razlikovati pogreške protokola od pogrešaka pri izvršavanju alata.
- Kombinirati alate bez skrivanja pogrešaka ili ponavljanja nesigurnih upisa.
- Zasebno testirati ponašanje aplikacije, komunikaciju klijenta i poslužitelja te sirove poruke
  među njima.
- Planirati kontrole pristupa, nadzor, predmemoriranje i testove performansi, a da pritom
  vježbu ne zamijenite za produkcijsku implementaciju.

## Temeljna načela MCP-a

MCP koristi JSON-RPC 2.0 (zahtjevi navode metodu i imaju ID za povezivanje s
odgovorom), a ne standardizirani skup REST ruta kao što su
`GET /tools` ili `POST /mcp/execute`. Za Streamable HTTP šaljite metode JSON-RPC-a
na MCP POST krajnju točku poslužitelja. Za stdio razmjenjujte poruke razdvojene znakom novog retka
s procesom poslužitelja putem njegovih standardnih ulaznih i izlaznih tokova.

SDK (komplet za razvoj softvera) sadrži kod za implementaciju klijenta ili
poslužitelja. Shema opisuje oblik i ograničenja ulaza ili izlaza.
Autorizacija određuje smije li identificirani pozivatelj izvršiti neku radnju.
Operacija je *idempotentna* ako njezino ponavljanje ne ponovi njezin učinak.

### Započnite otkrivanjem i pozivom alata

Lokalni primjer u nastavku ove lekcije slijedi ove korake:

1. Klijent pita poslužitelj koje verzije protokola i mogućnosti
   nudi. Taj se korak naziva *otkrivanje* i koristi `server/discover`.
2. Klijent provjerava nudi li poslužitelj `2026-07-28` i poziva
   `search_documents`. Testovi provjeravaju i dostupne alate.
3. Poslužitelj vraća rezultat; klijent provjerava ima li pogreške alata i
   provjerava valjanost rezultata prije njegove upotrebe.

Svaki zahtjev sadrži verziju protokola, identitet klijenta i mogućnosti klijenta
u objektu metapodataka nazvanom `_meta`. Ti metapodaci ne dokazuju
identitet: za zaštićene operacije i dalje su potrebni autentikacija i autorizacija.
U ovoj se reviziji zahtjevi ne oslanjaju na MCP rukovanje povezivanjem ni sesiju protokola.

Za Streamable HTTP šaljite zaglavlja `MCP-Protocol-Version` i `Mcp-Method` .
Šaljite i `Mcp-Name` za `tools/call`, `resources/read`, i `prompts/get`.
Vrijednost svakog zaglavlja mora odgovarati odgovarajućem polju u tijelu zahtjeva.
Lokalna vježba koristi stdio pa ne testira ta HTTP zaglavlja.

### Značajke koje treba provjeriti kada su vam potrebne

Uzorak koristi mali podskup MCP-a. Kada vaša aplikacija doda druge
značajke, testirajte ih zasebno:

| Ako su vašoj aplikaciji potrebni... | Provjerite ovo ponašanje |
| --- | --- |
| Rezultati ili odgovori za ponovnu upotrebu | `resultType` je `"complete"` ili `"input_required"`, ili `"task"` kada je dogovoreno proširenje Tasks. Odbijte vrijednost koju ne prepoznajete. Otkrivanje, popisi i čitanja resursa uključuju naznake predmemoriranja: `ttlMs` opisuje koliko dugo se odgovor može ponovno upotrebljavati, a `cacheScope` opisuje gdje se može ponovno upotrebljavati. |
| Obavijesti o promjenama | Uključite se pomoću `subscriptions/listen`. Obavijest o promjeni odvojena je od ažuriranja napretka za pojedinačni zahtjev. |
| Više od jedne razmjene za dovršetak zahtjeva | Zahtjev s više kružnih putovanja (MRTR) nastavlja se s istim `requestState` i novim ID-om JSON-RPC-a. Prije nego što se tom stanju povjeruje, poslužitelj provjerava njegov integritet, pozivatelja, izvorni zahtjev i istek valjanosti. |
| Dugotrajni zadaci | Umjesto eksperimentalnog API-ja Tasks iz `2025-11-25`upotrijebite neobavezno proširenje Tasks. ID zadatka ne sprječava duplicirane upise. |

Upotrijebite SDK koji implementira odabranu reviziju, a zatim testirajte poruke poslane
putem stvarnog transporta. Samo uspješan uvoz ili postavka verzije
ne potvrđuju kompatibilnost. Podrška za starije klijente zaseban je
odabir koji zahtijeva vlastite testove. Pojedinosti navode [pravila verzioniranja][versioning],
[povezivanje transporta][http]i [zapis promjena][changelog] .

## Službene najbolje prakse MCP-a

### Korisnička kontrola i autorizacija

Specifikacija [alata][tools] preporučuje ljudski nadzor, vidljivu aktivnost alata
i upite za potvrdu, osobito za osjetljive operacije. Ona
ne **propisuje** određeno korisničko sučelje niti novi dijaloški okvir za potvrdu
prije svakog poziva alata. Odaberite pravila odobravanja u aplikaciji koja
odražavaju rizik operacije; nikada nemojte odobravanje upotrebljavati kao zamjenu za autorizaciju
na poslužitelju.

Provjeravajte identitet i dopuštenja pri svakom zaštićenom zahtjevu. Izvedite
glavni identitet iz pouzdanog transporta ili konteksta poslužitelja, a ne iz vrijednosti
`caller_id`, uloge ili klijenta koje je dostavio model. Vraćeni ID dokumenta ili ručica tijeka rada označava
stanje; ne daje pristup tom stanju.

Za udaljene implementacije HTTP-a slijedite [specifikaciju autorizacije][auth]
i zahtjeve transporta, uključujući provjeru valjanosti zaglavlja Origin, odgovarajuću
autentikaciju, ograničenja brzine i ograničene veličine zahtjeva. Ograničite vjerodajnice
na predviđenog izdavatelja i publiku. Nemojte prosljeđivati uzvodni
token kao vjerodajnicu opće namjene.

### Ulazni, izlazni i funkcionalni opseg

Opišite ulaze pomoću JSON Schema i provedite ista ograničenja pri izvršavanju.
Upotrijebite usko definirane operacije poput `search_documents(category, limit)` umjesto
alata za izvršavanje SQL-a opće namjene. Povežite vrijednosti baze podataka pomoću rezerviranih mjesta;
nemojte sastavljati SQL spajanjem argumenata niti se oslanjati na filtriranje ključnih riječi.

Vraćajte samo polja koja pozivatelj treba. Kada alat deklarira `outputSchema`,
njegov `structuredContent` mora biti sukladan. Opise alata, napomene,
tekst resursa i sadržaj nizvodnih sustava tretirajte kao podatke, a ne kao upute ili ovlasti.

Nemojte dodavati nove ovisnosti o zastarjelim značajkama Roots, Sampling, Logging ili Dynamic
Client Registration. Registar [zastarjelih značajki][deprecated] objašnjava
putove migracije i razdoblje kompatibilnosti.

## Primjeri praktične implementacije

### Pokrenite pretraživanje dokumenata

Preduvjeti: **Python 3.13**, uključujući `sqlite3`, i pristup internetu za
instalaciju fiksiranih ovisnosti. U korijenu repozitorija izradite virtualno
okruženje i aktivirajte ga:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Na macOS-u ili Linuxu upotrijebite `python3 -m venv .venv` i
`source .venv/bin/activate` umjesto toga. Zatim pokrenite sljedeće iz korijena
repozitorija. Varijabla okruženja čini standardne tokove Pythona nebaferiranima za
klijenta i njegov podproces poslužitelja:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

Na macOS-u ili Linuxu umjesto toga postavite `export PYTHONUNBUFFERED=1` i upotrijebite kose crte
u putanjama.

Klijent sam pokreće i zaustavlja vlastiti stdio poslužitelj. JSON na standardnom izlazu sadrži dva vodiča i jednu
referencu:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

Naredba za testiranje završava s `Ran 7 tests` i `OK`. Da biste pregledali jedno ograničenje,
otvorite `test_practices.py` i pronađite
`test_workflow_does_not_report_partial_success`: neuspjelo obavezno pretraživanje mora
prekinuti tijek rada, umjesto da vrati nepotpun popis literature.

Ako `python` nije pronađen, instalirajte Python 3.13 i ponovno otvorite terminal. Ako se pojavi
`No module named 'mcp'` , aktivirajte isto virtualno okruženje koje ste upotrijebili
za instalaciju i ponovno pokrenite naredbu `pip install` . Ako `server/discover`
istekne vrijeme čekanja, provjerite je li `PYTHONUNBUFFERED` postavljen u terminalu u kojem se pokreće
klijent. Na Windowsu i uz ovu postavku ipak može isteći vrijeme čekanja. Ako se to
nastavi događati, ponovno pokrenite naredbu i pregledajte njezinu pogrešku. Dok istražujete problem, možete nastaviti s
[dodatnom vježbom o pouzdanosti](./reliability-sidecars/README.md)
. Ako test ne uspije, provjerite da se pokreće iz korijena repozitorija
s fiksiranim ovisnostima; nemojte djelomičan rezultat smatrati uspjehom.

Otvorite potpune izvore umjesto da sastavljate SDK iz isječaka:

- [Rad poslužitelja i baze podataka](../../../08-BestPractices/samples/python/server.py)
- [Klijent SDK-a i ograničeni tijek rada](../../../08-BestPractices/samples/python/client.py)
- [Testovi aplikacije, SDK-a i žičnog protokola](../../../08-BestPractices/samples/python/test_practices.py)
- [Fiksirana ovisnost](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Ovo je lokalna vježba sa stdio-om, fiksnim demonstracijskim identitetom i
> privremenom bazom podataka. To nije udaljena usluga s autentikacijom za više korisnika.
> Filtar vlasnika pokazuje gdje pouzdani identitet ograničava upit;
> ne implementira autentikaciju ni ograničivač brzine za produkciju.

### Neka alat bude usredotočen

`search_documents` prima kategoriju i ograničenje broja rezultata. Anotacije tipova u Pythonu
i ograničenja Pydantic stvaraju ulaznu shemu SDK-a: kategorija je
nabrajanje, a ograničenje je strogi cijeli broj od 1 do 20. Model ne može odabrati
putanju baze podataka ni pozivatelja putem deklariranih argumenata alata.

Rukovatelj delegira posao funkciji `query_documents`, koja neovisno provjerava svoje
ulaze aplikacije. To omogućuje testiranje izravnih poziva bez pokretanja MCP
poslužitelja. Funkcija otvara konfiguriranu bazu podataka samo za čitanje i odabire izričito
navedene stupce, determinističkim redoslijedom i s ograničenjem broja rezultata:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Ovo je isječak iz `query_documents`, a ne samostalan program.
Smjernice za povezivanje parametara u SQLiteu potražite u [dokumentaciji][sqlite] za temeljni API.
U implementiranoj usluzi dohvatite `caller_id` iz provjerenog konteksta zahtjeva i
upotrijebite račun baze podataka s minimalnim potrebnim dopuštenjima.

### Jasno definirajte ugovore rezultata i pogrešaka

`SearchResult` definira `matches` i `returned_count`. SDK generira svoju
izlaznu shemu i emitira strukturirani sadržaj uz tekstualni blok sadržaja
u JSON-u. `returned_count` označava duljinu ove ograničene stranice, a ne procjenu broja
svih podudaranja.

Prazan rezultat uspješan je upit bez podudarajućih zapisa. Pogreška baze podataka
nije prazan rezultat: rukovatelj bilježi iznimku na `stderr`
i podiže iznimku SDK-a `ToolError` s kontroliranom porukom koja omogućuje postupanje. Ne
vraća putanje baze podataka ni tekst iznimke klijentu.

Ugovor o pogreškama [alata][tools] razlikuje pogreške protokola (zahtjev
se ne može obraditi kao MCP poruka) od pogrešaka alata (zatražena
operacija nije uspjela):

| Pogreška | Očekivana obrada |
| --- | --- |
| Neispravan JSON-RPC ili nepoznata metoda | Pogreška protokola; pregledajte njezin kod. |
| Nepodržana verzija protokola | Odaberite verziju koju obje strane podržavaju ili prekinite. |
| Pogreška pri provjeri valjanosti ili izvršavanju alata | Rezultat alata s `isError: true`. |
| Nepoznat resurs | Nevaljani parametri (`-32602`), a ne stariji `-32002`. |
| Prekid veze nakon slanja upisa | Ishod je nepoznat; najprije ga provjerite. |

Nepodržana verzija uzrokuje `UnsupportedProtocolVersionError` (`-32022`).
Nikada nemojte rezultat pogreške alata smatrati uspješnim poslovnim izlazom.

Klijent provjerava `is_error` i validira `structured_content` prema
`SearchResult` prije upotrebe. Nemojte zaključivati da je alat uspio samo na temelju HTTP-a 200.

## Najbolje prakse testiranja

### Testovi aplikacije

Uzorakovi testovi `QueryTests` provjeravaju rezultate ograničene prema vlasniku, deterministički redoslijed,
ograničenja, valjanu praznu stranicu, nevaljan ulaz, vrijednosti u navodnicima i ponašanje kad baza podataka nedostaje.
Privremeni testni podaci izoliraju testove i uklanjaju se nakon svakog pokretanja.
Za njih nisu potrebni račun za uslugu u oblaku ni LLM.

Zamijenite vanjsku uslugu testnim dvojnikom samo kada je trebate izolirati.
Primjerice, lažni MCP klijent može testirati obradu pogrešaka u tijeku rada, ali
ne može dokazati da stvarne poruke, otkrivanje, sheme ili transport funkcioniraju.

### Testovi SDK-a i žičnog protokola

`ProtocolTests` pokreću stvarni proces poslužitelja i upotrebljavaju instalirani MCP
klijent. Šalju `server/discover`, provjeravaju ponuđenu reviziju i koriste
odgovor prije popisivanja i pozivanja alata. To je važno jer testirani SDK
može popuniti svoju predmemoriju otkrivanja iz `Client(..., mode="2026-07-28")` bez
slanja upita poslužitelju. Sama postavka verzije nije dokaz podrške poslužitelja.

Test SDK-a provjerava shemu alata, strukturirane i tekstualne rezultate u JSON-u te
nevaljane pozive. Zaseban sirovi stdio test pregledava same poruke,
uključujući metapodatke zahtjeva, `resultType`, naznake predmemoriranja, identitet poslužitelja i
pogrešku za nepodržanu verziju. Tako se mogu otkriti razlike koje SDK skriva.

Test podprocesa pokreće dokumentiranu naredbu klijenta i raščlanjuje njezin izlaz.
Test neuspjeha tijeka rada provjerava da neuspjelo obavezno dohvaćanje ne postane
uspješan djelomičan popis za čitanje.

Ovo su ciljani regresijski testovi, **a ne potpuni skup testova usklađenosti s MCP-om**.
Ne provjeravaju HTTP zaglavlja, provjere Origin, OAuth, pretplate, MRTR,
zadatke ni produkcijsko opterećenje. Dodajte testove za značajke i okruženje koja koristite
prije nego što tvrdite da su podržani.

### Automatizacija testiranja

Pokrenite dokumentirane `unittest` naredbe u CI-ju s instaliranom fiksnom verzijom ovisnosti
Neka izlazni kod koji nije nula uzrokuje neuspjeh posla, a verziju okruženja za izvođenje,
verzije ovisnosti, naredbe i izlaze sačuvajte kao dokaz.

Odvojite tri vrste dokaza:

1. Testovi aplikacije utvrđuju poslovno ponašanje i obradu pogrešaka.
2. Testovi protokola utvrđuju ponašanje testiranog prijenosa i značajki.
3. Testovi okruženja za implementaciju utvrđuju ponašanje uz vaš proxy, davatelja identiteta,
   bazu podataka, ograničenja resursa i konfiguraciju nadzora.

Testiranje od početka do kraja vođeno modelom pruža dodatne dokaze o odabiru alata,
iskustvu odobravanja i prikazu rezultata. Ne zamjenjuje ponovljive
testove protokola.
Koristite izmišljene testne podatke i testne identitete s najmanjim potrebnim ovlastima, a ne
tvrdo kodirani bearer token.

## Obrasci dizajna tijekova rada MCP-a

### Povezivanje i kompozicija

Upotrijebite [klijentov `reading_list`](../../../08-BestPractices/samples/python/client.py) kao mali primjer
kompozicije. Obavlja dva neovisna dohvaćanja, provjerava valjanost oba
rezultata, a zatim izrađuje jedan izlaz organiziran po kategorijama. Tijek rada ima
rok od 10 sekundi i stvara točno dva podzadatka.

Primjerice, ponovni pokušaj idempotentnog stvaranja zahtjeva ne bi smio stvoriti drugi
zahtjev. Dohvaćanje samo za čitanje jednostavnije je, ali i dalje zahtijeva rok i obradu
pogrešaka.

U lancu obrade dokumenata svaki prijelaz učinite eksplicitnim:

| Faza | Ugovor koji treba provjeriti prije sljedeće faze |
| --- | --- |
| Dohvaćanje | Ovlašteni ID dokumenta, ograničen broj bajtova i podržana vrsta medija. |
| Izdvajanje | Tekst i status izdvajanja; bez sažetka ako izdvajanje nije uspjelo. |
| Klasifikacija | Vrijednost iz dokumentiranog skupa kategorija, uz podatke o podrijetlu. |
| Sažimanje | Sažetak povezan s ID-om izvora i verzijom sadržaja. |

Prosljeđujte samo potrebna polja, a ne cijeli rezultat prethodnog alata. Po potrebi pohranite
stanje između poziva pod eksplicitnim identifikatorom i ovlastite svaku upotrebu
tog identifikatora. Nemojte se oslanjati na to da veza pamti prethodni poziv.

### Dispečer i paralelna obrada

Ako dispečer bira između ekstraktora, koristite popis dopuštenih mapiranja formata na rukovatelje.
Odbacite nepodržane formate umjesto dinamičkog uvoza koda ili
stvaranja naziva alata iz proizvoljnog unosa. Ponovno provjerite dopuštenja na
odredištu; usmjeravanje ne prenosi ovlasti.

Paralelizirajte samo neovisne poslove. Primjer `TaskGroup` otkazuje podređeni
posao kad obavezna grana ne uspije i ne prijavljuje uspjeh dok se obje
grane ne dovrše. Za širenje koje ovisi o veličini ulaza koristite ograničeni red čekanja i broj radnika
umjesto stvaranja jednog zadatka po dokumentu. Odredite jesu li djelomični rezultati
dopušteni i prikazujte ih eksplicitno.

### Oporavak od pogrešaka i sigurni ponovni pokušaji

Ponovno pokušajte dohvatiti ovisnost samo za čitanje isključivo kod dokumentiranih prolaznih pogrešaka, uz
ograničen broj pokušaja, ukupni rok, odgodu i nasumično odstupanje te sve primjenjive
`Retry-After` upute. Nemojte ponavljati pokušaj nakon pogreške provjere valjanosti ili dopuštenja.
Označite izvor i ažurnost odobrene zamjenske vrijednosti umjesto da neprimjetno
zamijenite podatke onima drugačijeg značenja.

Kod upisa, istek vremena ili otkazivanje ne dokazuje da radnja nije
izvršena. Zadržite isti stabilni ključ operacije, povežite ga s pozivateljem, verzijom alata
i ulazima koji određuju učinak, a zatim uskladite s autoritativnim stanjem prije novog
pokušaja. Ni nastavci MRTR-a ne čine popratne učinke idempotentnima.
Zaštitite integritet nastavaka i nametnite jednokratnu upotrebu na poslužiteljskoj strani ili
deduplikaciju kada je aplikacija zahtijeva.

## Prateća lekcija o dizajnu alata

[Dizajnirajte alate koje model može odabrati, a klijent im može vjerovati](./tool-design/README.md)
detaljnije obrađuje strukturirane rezultate, ograničenja JSON Schema 2020-12, kršenja izlazne sheme,
pravila naziva alata, stabilan `tools/list` redoslijed i fiksiranje pregledanih
definicija, tako da se promijenjeni opis odbije prije upotrebe. Testovi se izvode
izvan mreže, s klijentom unutar procesa:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Prateća lekcija o pouzdanosti

[Sigurni ponovni pokušaji za alate MCP-a: obrazac pomoćnog procesa za pouzdanost][sidecar] uključuje
šest determinističkih testova ubrizgavanja pogrešaka koji obuhvaćaju izgubljene odgovore, oporavak nakon ponovnog pokretanja,
promijenjene ulaze, nepotvrđene tvrdnje i istodobno prihvaćanje.

Iz korijenskog direktorija repozitorija pokrenite:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Ovi pomoćni programi koriste samo Python i SQLite. To je **uobičajeni aplikacijski
kod, a ne MCP krajnje točke žičnog protokola**. Njihovi uspješni testovi dokazuju algoritam
oporavka, a ne usklađenost s protokolom. Predložena definicija alata u pratećem materijalu
prikazuje ugovor prilagodnika; pomoćni program ga ne registrira ni provjerava.

Kontrolna točka operacije dokaz je onoga što je vaša aplikacija zabilježila.
Autoritativno ponovno čitanje odredišta utvrđuje vanjski učinak.
Ako takav dokaz nedostaje ili je proturječan, zaustavite se umjesto da nagađate je li
sigurno ponoviti pokušaj.

## Optimizacija performansi

### Predmemoriranje i ograničenja resursa

Izmjerite prije predmemoriranja. Primjer dokumenta vraća najviše 20 malih zapisa,
ne održava predmemoriju rezultata i koristi vremensko ograničenje čekanja na SQLite zaključavanje. To
vremensko ograničenje **nije** opći rok izvršavanja upita. Tijek rada klijenta
ograničava vrijeme čekanja; otkazivanje ne jamči da je blokirajući
rad s bazom podataka odmah zaustavljen.

Za predmemoriju rezultata u produkciji u ključ predmemorije uključite opseg ovlasti, normalizirane
argumente, verziju sheme i relevantnu verziju podataka.
Ponovno provjerite ovlasti za pristup predmemoriji, ograničite vrijeme čuvanja i poništite je nakon promjena.
Nikada nemojte ponovno upotrijebiti predmemorirani rezultat jednog klijenta za drugog.

Savjeti protokola za predmemoriranje predstavljaju zaseban ugovor. Poštujte `ttlMs` i
`cacheScope` za otkrivanje, popise i resurse; oni ne omogućuju automatski predmemoriranje proizvoljnih
rezultata alata. Vraćajte popise alata determinističkim redoslijedom.

Ograničite istodobnost, duljinu reda čekanja, veličinu sadržaja, skupove veza i rokove
za nizvodne sustave. Upotrijebite atomarni ograničivač brzine na odgovarajućoj granici implementacije;
brojač unutar procesa nije zajednička kvota za više replika.

### Nadzor i testovi opterećenja

Namijenite standardni izlaz `stdout` isključivo MCP porukama. Šaljite dijagnostičke podatke u `stderr`
i koristite OpenTelemetry za strukturirano praćenje. Nemojte zapisivati tokene, sadržaj dokumenata
ni neobrađene identifikatore korisnika. Koristite oznake s ograničenom kardinalnošću, poput naziva alata
i ishoda, umjesto ID-jeva zahtjeva kao oznaka metrika.

Bilježite distribucije latencije (primjerice p50, p95 i p99), propusnost, stopu
pogrešaka, vrijeme čekanja u redu, memoriju, CPU i zasićenost nizvodnih sustava. Razlikujte pogreške aplikacije
od pogrešaka prijenosa. Pragove prihvaćanja postavite na temelju navedenog
radnog opterećenja i cilja usluge, a ne neobjašnjenog prosjeka.

Testirajte opterećenjem stvarni prijenos koristeći valjane MCP zahtjeve i realistične testne podatke.
Uključite zagrijavanje, postupno povećavanje opterećenja, opterećenje u ustaljenom stanju i razdoblje oporavka. Provjerite ostaju li
rezultati točni pri istodobnom radu, ograničavanju brzine i ubrizgavanju pogrešaka.
Generički HTTP test prilagođene `/execute` rute ne dokazuje interoperabilnost MCP-a
ni kapacitet.

## Implementacije SDK-a s poveznicama na izvorni kod

Uspoređujte registraciju SDK-a i postavljanje prijenosa među jezicima koristeći potpune projekte u [modulu 04](../04-PracticalImplementation/README.md)
:

- [Poslužitelj za Python](../../../04-PracticalImplementation/samples/python/server.py)
  i [klijent](../../../04-PracticalImplementation/samples/python/client.py).
- [Poslužitelj za TypeScript](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [Poslužitelj za JavaScript](../../../04-PracticalImplementation/samples/javascript/index.js).
- [C# alat](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  i [okruženje](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Aplikacija za Javu](../04-PracticalImplementation/samples/java/containerapp/README.md).

Ti projekti imaju vlastite ovisnosti i zahtjeve za provjeru valjanosti.
Testovi modula 08 ne izgrađuju te projekte niti potvrđuju njihovu usklađenost. U README-u svakog projekta
provjerite ciljanu reviziju i postavljanje prije pokretanja.

Lokalni primjer za Python koristi iste stvarne `MCPServer`, `@server.tool()`,
`Client`i `StdioServerParameters` API-je kao projekt za Python. Ne
uvodi zamjensko `ITool` sučelje, izmišljene klase odgovora alata ni
prilagođene REST krajnje točke kao da su API-ji SDK-a za MCP.

## Vježba

Najprije odgovorite na ova pitanja pomoću postojećih testova:

1. Što se događa ako bilo koje obavezno dohvaćanje ne uspije?
2. Zašto uspješan lokalni test ne dokazuje da je udaljeni korisnik ovlašten?
3. Ako se izgubi odgovor na stvaranje zahtjeva, je li sigurno ponovno stvoriti zahtjev?

Provjerite odgovore: tijek rada ne uspijeva; primjer koristi fiksni demonstracijski
identitet umjesto udaljene autentikacije; a ishod upisa nije poznat,
pa ga treba uskladiti prije ponovnog pokušaja.

Za neobavezno proširenje prilagodite tijek rada s dokumentima tako da prihvaća TXT, PDF
i DOCX putem eksplicitnih,
ovlaštenih referenci na dokumente. Najprije implementirajte jedan format, a zatim dodajte:

1. Sheme s ograničenim ulazima, dokumentiranim izlazima i pogreškama za nepodržane formate.
2. Jedinične testove izdvajanja i klasifikacije s izmišljenim testnim podacima.
3. Integracijski test SDK-a koji provjerava stvarno otkrivanje i strukturirane rezultate.
4. Test pogreške kojim se sprječava sažimanje nakon neuspjelog izdvajanja.
5. Ograničenu paralelnu skupnu obradu s eksplicitnim pravilima za djelomične neuspjehe.
6. Zaseban dizajn idempotentnosti i usklađivanja prije dodavanja bilo kakvog upisa.

Zabilježite točne naredbe i uočene rezultate. Razlikujte ono što ste testirali od
onoga što niste testirali. Lokalni testni podaci ne dokazuju produkcijsku
autentikaciju, performanse ni implementaciju u oblaku.

## Sažetak

Usmjereni alati s ograničenjima i eksplicitnim pogreškama olakšavaju testiranje tijekova rada.
Zasebno testirajte ponašanje aplikacije, stvarne MCP poruke i kontrole
okruženja za implementaciju. Ako ishod upisa nije poznat, provjerite odredište prije ponovnog pokušaja.

## Dodatne reference

- [MCP `2026-07-28` specifikacija][spec]
- [Verzioniranje i kompatibilnost][versioning]
- [Alati, sheme, rezultati i pogreške][tools]
- [HTTP koji se može prenositi u toku][http]
- [Zahtjevi s više kružnih putovanja][mrtr]
- [Proširenje Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Zastarjele značajke][deprecated]
- [SDK za Python](https://github.com/modelcontextprotocol/python-sdk)
- [Zajednica razvojnih inženjera za Microsoft Foundry](https://aka.ms/foundrydevs)

## Što slijedi

Prethodno: [Praktična implementacija](../04-PracticalImplementation/README.md).
Neobavezno: [Sigurni ponovni pokušaji i pomoćni procesi za pouzdanost][sidecar] dodatno istražuje slučaj
upisa s nepoznatim ishodom i vraća se na ovu lekciju.
Sljedeće: [Studije slučaja](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->