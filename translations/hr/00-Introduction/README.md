# Uvod u Model Context Protocol (MCP)

[![Neobavezni videozapis: uvod u Model Context Protocol](../../../translated_images/hr/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Videozapis nije obavezan; ova pisana lekcija sadržava sve informacije koje su vam potrebne.
Videozapis ima automatske titlove na engleskom, ali njihova točnost nije
provjerena. Možda opisuje stariju verziju protokola.

Ova je lekcija usklađena sa specifikacijom [MCP-a od 28. 7. 2026.](https://modelcontextprotocol.io/specification/2026-07-28).

AI asistent možda će prije odgovora trebati pronaći dokument ili izračunati
rezultat. Kako se njegova aplikacija povezuje s tim značajkama bez izrade
zasebne integracije za svaku od njih? MCP omogućuje zajednički način na koji
aplikacija komunicira sa softverom koji ih nudi.

**Procijenjeno trajanje:** 20–40 minuta za koncepte, bez vremena potrebnog za postavljanje. Nisu potrebni
instalacija, račun, API ključ ni iskustvo u programiranju da biste pročitali
lekciju ili riješili vježbu za razmišljanje. Poznavanje AI asistenta
korisno je, ali nije nužno. Neobavezna lokalna vježba na kraju traje
dodatnih 45–90 minuta, bez vremena potrebnog za preuzimanje paketa.

## Ciljevi učenja

Nakon ove lekcije moći ćete:

- Objasniti što MCP povezuje i zašto je zajednički protokol koristan.
- Prepoznati host, klijent, poslužitelj i model u jednostavnoj interakciji.
- Razlikovati alate, resurse i upite.
- Opisati ulogu dopuštenja i korisničkog odobrenja pri zahtjevu za alat.

## Što je Model Context Protocol?

Model **Context Protocol (MCP)** je **otvoreni protokol** putem kojega se AI
aplikacije povezuju s podacima i operacijama. Protokol **je** skup pravila
za razmjenu poruka. Veliki jezični model **(large language model) (LLM)** model treniran
za razumijevanje i generiranje jezika. Alat **je** operacija koju aplikacija
može zatražiti, primjerice pretraživanje ili izračun. MCP **poslužitelj** je program
koji nudi alate ili podatke. MCP **klijent** dio je aplikacije koji
šalje zahtjeve poslužitelju. Sučelje za programiranje aplikacija (API) je
način na koji softver može zatražiti funkcionalnost druge komponente. LLM može
predložiti radnju, ali aplikacija odlučuje hoće li je izvršiti i koje će
rezultate podijeliti s modelom.

---

## Zašto je važan zajednički protokol

Kako se AI aplikacije razvijaju, zajednički protokol može olakšati izradu,
izmjenu i ponovnu upotrebu integracija. MCP pomaže tako što:

- omogućuje zajedničko sučelje između klijenata i poslužitelja aplikacija
- smanjuje krhka, jednokratna prilagođena rješenja
- omogućuje ponovnu upotrebu kompatibilnih poslužitelja u različitim host aplikacijama

Pratite
[službeno MCP spremište](https://github.com/modelcontextprotocol/modelcontextprotocol)
za promjene protokola i upravljanje njime. Otvoreni protokol ne jamči
da svaka implementacija podržava istu reviziju ili neobavezne značajke.

## Kako MCP smanjuje ponavljanje integracijskog posla

Bez zajedničkog protokola aplikaciji bi možda trebala zasebna integracija
za svaki alat ili izvor podataka. MCP dio tog ponavljajućeg posla zamjenjuje
zajedničkim porukama. Svaki poslužitelj i dalje treba vlastitu integraciju s uslugom
koju izlaže, a kompatibilnost i održavanje i dalje su važni.

### Prednosti zajedničkog protokola

| Prednost | Opis |
| --- | --- |
| Kompatibilnost | Zajednički način komunikacije različitih aplikacija |
| Dosljednost | Zajednički formati poruka |
| Ponovna upotreba | Poslužitelji se mogu dijeliti s hostovima koji imaju dopuštenje za njihovo korištenje |
| Brzina razvoja | Zajedničke biblioteke smanjuju ponavljanje integracijskog posla |

---

## Arhitektura MCP-a

MCP slijedi **model klijent-poslužitelj**, u kojem:

- **MCP hostovi** su aplikacije, primjerice uređivač koda ili asistent, koje koordiniraju
  pristup modelu, interakciju s korisnikom i dopuštenja. Host može koristiti lokalni model
  ili udaljenog pružatelja modela.
- **MCP klijenti** komponente su protokola unutar hosta koje šalju zahtjeve
  MCP poslužiteljima.
- **MCP poslužitelji** nude alate, resurse, upite i druge značajke protokola.

### Što poslužitelj može ponuditi

- **Resursi** – Podaci koje klijent može pročitati, primjerice dokument.
- **Upiti** – Predlošci poruka za ponovnu upotrebu koji pomažu korisnicima ili aplikacijama
  usmjeravati model.
- **Alati** – Operacije koje klijent može zatražiti, primjerice pretraživanje ili izračun.

Sljedeće neobavezne pojedinosti protokola nisu potrebne za vježbu:

- **Dodatni unos** – Ako poslužitelju treba više informacija da bi dovršio
  operaciju, može zatražiti od hosta da pribavi te informacije. Host može pitati
  korisnika, provjeriti svoja pravila i poslati novi zahtjev s odobrenim odgovorom.
- **Uzorkovanje** – Starija značajka koja je poslužitelju omogućivala da zatraži od hosta korištenje
  njegova modela. Uzorkovanje je zastarjelo (i više se ne preporučuje za nove
  implementacije) u MCP-u `2026-07-28`. Novi poslužitelji ne bi trebali usvajati uzorkovanje.
  Poslužitelj kojem treba model može koristiti zasebnu, odobrenu vezu s
  uslugom koja pruža model. MCP ne pokreće modele.
- **Korijeni** – Starija značajka za dijeljenje lokacija datotečnog sustava s poslužiteljem.
  Korijeni su zastarjeli (i više se ne preporučuju za nove implementacije) u MCP-u
  `2026-07-28`. Umjesto toga upotrijebite ulaze alata, identifikatore resursa ili pouzdanu konfiguraciju
  poslužitelja.

### Kako se poruke prenose

MCP definira i poruke i način njihova prijenosa:

- **Poruke**: MCP upotrebljava JSON-RPC 2.0, uobičajen način slanja
  zahtjeva i odgovora između softvera.
- **Prijenos**: Standardni ulaz i izlaz (stdio) omogućuje hostu komunikaciju
  s lokalnim programom. Streamable HTTP povezuje se s poslužiteljem putem HTTP-a;
  poslužitelj može raditi na istom računalu ili na drugom. Može koristiti
  događaje (SSE) za slanje odgovora u dijelovima čim budu spremni. Stariji prijenos HTTP+SSE
  je zastario (i više se ne preporučuje za nove implementacije).

Zasad ne morate pamtiti pojedinosti poruka. U MCP-u `2026-07-28`, svaki
zahtjev uključuje podatke o protokolu i klijentu u metapodacima (dodatne
informacije priložene zahtjevu). Poslužitelj može klijentu javiti koje
značajke podržava. Ako se njihove verzije protokola ne podudaraju, poslužitelj
vraća pogrešku. Aplikacija je i dalje odgovorna za praćenje vlastitog
stanja i odlučivanje o tome tko smije izvršiti svaku radnju.

---

## Kako funkcionira MCP zahtjev

Primjerice, asistent bi mogao upotrijebiti poslužitelj kalkulatora da odgovori na pitanje:

1. Korisnik postavlja pitanje hostu. Host provjerava koje značajke poslužitelj
   nudi i putem MCP klijenta dohvaća popis dostupnih alata.
2. Model prima dopušteni kontekst i opise alata te može predložiti
   poziv alata.
3. Host provjerava pravila o dopuštenim radnjama, pribavlja sva potrebna odobrenja
   i šalje poziv putem klijenta. Poslužitelj neovisno provjerava
   je li zahtjev dopušten.
4. Poslužitelj izvršava operaciju i vraća rezultat hostu. Host ga
   može podijeliti s modelom, a zatim korisniku prikazuje odgovor.

Sljedeći dijagram prikazuje i drugi, neobavezni poslužitelj. Host
komunicira sa svojim modelom odvojeno od MCP klijenata.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Tekstualni opis:** Aplikacija zasebno komunicira s AI modelom. Koristi
jedan MCP klijent za komunikaciju s lokalnim poslužiteljem kalkulatora, a drugi MCP klijent
za komunikaciju s udaljenim poslužiteljem pretraživanja. Korisnik aplikaciji šalje pitanje
i prima njezin odgovor.

## Izradite poslužitelj kasnije

MCP poslužitelji omogućuju AI aplikacijama korištenje dodatnih alata i podataka.

Nakon lekcije o osnovnim konceptima, lekcije za početnike vode vas kroz
izradu poslužitelja i klijenta. Komplet za razvoj softvera (SDK) sadržava
biblioteke i primjere za rad s MCP-om:

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

Lekcija o [prvom poslužitelju](../03-GettingStarted/01-first-server/README.md) je
praktično polazište nakon osnovnih koncepata. Konkretne
[implementacije](../04-PracticalImplementation/README.md) su
neobavezni kasniji izvor za pregled. Slijedite upute svake lekcije za postavljanje i kompatibilnost;
sama verzija SDK-a ne jamči kompatibilnost protokola.

## Primjeri upotrebe MCP-a

MCP omogućuje AI aplikacijama korištenje različitih alata i podataka:

| Aplikacija | Opis |
| --- | --- |
| Poslovne informacije | Pronađite informacije u odobrenim poslovnim sustavima |
| Višekoračni zadaci | Kombinirajte dopuštene alate da biste dovršili zadatak |
| Aplikacije za tekst, slike i zvuk | Radite s podržanim vrstama sadržaja |
| Aktualni podaci | Dohvatite najnovije informacije iz izvora podataka |

### Zajedničko sučelje, a ne API modela

Usporedba s USB-C-om korisna je za razumijevanje zajedničkog sučelja, ali ima
ograničenja. MCP standardizira komunikaciju između klijenata i poslužitelja aplikacija,
a ne način na koji jezični model sastavlja odgovor ni način rada svake usluge. Poslužitelj
i dalje treba kod za povezivanje s izvorom podataka, a host se i dalje mora
povezati s jezičnim modelom, provjeravati dopuštenja i podržavati istu verziju MCP-a
kao i njegovi poslužitelji.

Poslužitelj može ponuditi više alata. Svaki alat ima naziv, opis i
shemu ulaza (opis informacija koje očekuje). Kompatibilni
klijent može prikazati popis alata i zatražiti od poslužitelja da pokrene jedan od njih. Alat je jedna
operacija koju nudi poslužitelj, a ne drugi naziv za poslužitelj.

### Pristup informacijama

Poslužitelj može aplikaciji staviti informacije na raspolaganje. Primjerice,
poslužitelj bi aplikaciji mogao omogućiti pronalaženje dokumenata u poslovnoj knjižnici. Drugi
poslužitelj mogao bi ponuditi alate za slanje e-pošte ili ažuriranje zapisa. Klijent može pročitati
dokument kao resurs ili zatražiti od poslužitelja da pokrene alat za pretraživanje; resursi i
alati različite su značajke.

Nakon što se poslužitelj postavi i odobri za upotrebu, host može saznati koje
značajke nudi i u standardnom formatu prikazati popis dopuštenih alata ili resursa.
I dalje mogu biti potrebni konfiguracija, podaci za prijavu, korisničko odobrenje ili podržani model.
Vraćeni opisi i sadržaj nepouzdani su podaci, a ne dopuštenje za nadjačavanje pravila hosta.
—

Sljedeći dijagram prikazuje aplikaciju koja koristi dva poslužitelja za različite
informacije i operacije.

### Primjer: aplikacija s dva poslužitelja

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Tekstualni opis:** Korisnik postavlja pitanje aplikaciji. Aplikacija
koristi vezu s modelom za AI model te zasebne MCP klijente za dva
poslužitelja. Svaki poslužitelj može pružati informacije i alate. Aplikacija
odlučuje koje će rezultate podijeliti s modelom.

Host objedinjuje dopuštene alate i podatke s više poslužitelja. MCP ne
povezuje poslužitelje međusobno automatski. Poslužitelj može koristiti i MCP
klijent za povezivanje s drugim poslužiteljem, no to zahtijeva zasebno postavljanje,
podatke za prijavu, dopuštenja i sigurnosne provjere.

Objedinjavanjem poslužitelja ne objedinjuju se njihova dopuštenja. Svakoj vezi dajte samo
pristup koji joj je potreban. Nikad ne prosljeđujte pristupni token jedne usluge (vjerodajnicu koja
dokazuje pristup) drugoj usluzi.

### Neobavezno: dodatni unos tijekom poziva alata

Ovaj neobavezni primjer detaljnije prikazuje gore opisanu značajku dodatnog unosa. Ako
poslužitelj ne može dovršiti operaciju bez dodatnih informacija, zatraži ih od hosta.
Host odlučuje hoće li pitati korisnika i je li odgovor dopušten. Zatim host
šalje novi zahtjev poslužitelju. Poslužitelj vraća rezultat hostu, koji odlučuje koje će informacije podijeliti s modelom.
—

## Praktične prednosti i ograničenja

MCP može pomoći aplikaciji da:

- **Pronađe aktualne informacije**: Modeli mogu koristiti informacije iz izvora koji nadilaze
  njihove podatke za treniranje.
- **Upotrijebi specijalizirane operacije**: Modeli mogu zatražiti od alata izvršavanje zadataka koje ne mogu
  obaviti sami.
- **Upotrijebi dodatni kontekst**: Dohvaćene informacije mogu pomoći u odgovoru na pitanje,
  ali mogu biti nepotpune, netočne ili zlonamjerne te ih treba provjeriti.
- **Kontrolira dijeljenje podataka**: Host može ograničiti koji podaci dospijevaju do modela.
  Sam MCP ne jamči privatnost niti sprječava ulazak osjetljivih podataka u
  upite, zapisnike ili rezultate alata

## Neobavezna praktična vježba: pokrenite lokalni poslužitelj kalkulatora

Za vježbu za razmišljanje u nastavku nije potreban nikakav softver. Ako želite vidjeti kako MCP
klijent komunicira sa stvarnim poslužiteljem, pokrenite Pythonov test kalkulatora iz spremišta.
Test pokreće poslužitelj kao lokalni proces, provjerava podršku za protokol
i poziva njegove alate kalkulatora putem standardnog ulaza i izlaza
(stdio). Ne poziva uslugu u oblaku i ne zahtijeva API ključ. Izvorni kod poslužitelja
i njegovi testovi nalaze se u
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Preduvjeti:** Lokalna kopija ovog spremišta, CPython 3.13.17 i
internetska veza za preuzimanje paketa. Preuzmite i raspakirajte spremište
ili upotrijebite postojeću radnu kopiju. U ovim naredbama korijenska mapa spremišta
jest mapa koja sadržava `03-GettingStarted`; pokrenite naredbe iz nje. Primjer zaključava Pythonov
MCP SDK na verziju 2.3.0. Ove naredbe stvaraju virtualno okruženje unutar
mape primjera, pa se paketi ne instaliraju u sistemski Python. Ne
morate aktivirati okruženje ni sami pokrenuti poslužitelj.

1. Prijeđite u mapu primjera i provjerite je li Python instaliran. Naredba za
   verziju trebala bi ispisati `Python 3.13.17`.
2. Stvorite izolirano okruženje, instalirajte ovisnosti primjera i testa
   te pokrenite test.

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS i Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Očekivani rezultat:** Pytest ispisuje `1 passed`. Test potvrđuje da
klijent otkriva poslužiteljevu podršku za MCP `2026-07-28`, a zatim poziva
alate kalkulatora za provjeru daju li zbrajanje, oduzimanje, množenje i
dijeljenje očekivane rezultate te vraća li dijeljenje s nulom pogrešku.

**Rješavanje problema:** Ako Python prijavi drugu verziju, instalirajte CPython
3.13.17 i tim interpreterom izradite okruženje. Ako vidite
`ModuleNotFoundError` for `mcp` ili `pytest`, ponovno pokrenite `pip install` naredbu
iznad, a zatim pokrenite test pomoću izvršne datoteke Pythona iz istog virtualnog
okruženja. Ako ne možete pronaći mapu s primjerom, vratite se u korijensku mapu repozitorija
i pokušajte ponovno. Neuspjeli test sadržavat će tvrdnju ili pogrešku poslužitelja koju treba
riješiti; nemojte ga smatrati uspješnim rezultatom.

## Vježba: pratite zahtjev

Za ovu vježbu nije potreban nikakav softver ni račun. Zamislite da od asistenta tražite
da izračuna `12 + 8`. Njegov host ima pristup MCP poslužitelju kalkulatora.

1. Odredite host, klijenta, poslužitelj i model u ovom scenariju.
2. Pratite zahtjev od korisnikova pitanja do odgovora. Tko odlučuje
   hoće li se predloženi izračun izvršiti?
3. Ako poslužitelj nudi i alat za brisanje datoteke, bi li sam prijedlog modela
   trebao biti dovoljan za odobrenje te radnje?

### Provjerite svoje razumijevanje

1. Aplikacija asistenta je **host**. Njegov MCP **klijent** šalje
   zahtjeve poslužitelju kalkulatora **poslužitelju**. Jezični **model** tumači
   pitanje i može predložiti izračun.
2. Host modelu daje dopuštene opise alata. Ako model
   predloži izračun, host provjerava pravila i sva potrebna odobrenja,
   a zatim njegov klijent šalje zahtjev poslužitelju. Poslužitelj vraća, a `20`;
   host može proslijediti taj rezultat modelu i prikazati odgovor. U ovoj misaonoj vježbi zapravo nije pokrenut nijedan poslužitelj.
   U ovoj misaonoj vježbi zapravo nije pokrenut nijedan poslužitelj.
3. Ne. Host mora provoditi svoja pravila i ishoditi sva potrebna odobrenja;
   poslužitelj neovisno provodi kontrolu pristupa. Tretirajte rezultate alata kao
   nepouzdane podatke, a ne kao upute za zaobilaženje tih provjera.

Ako ste zamijenili klijenta i poslužitelja, ponovno pogledajte [arhitekturu MCP-a](#mcp-architecture)
i pročitajte tekstualni opis koji slijedi nakon dijagrama. Ako niste sigurni u vezi s
odobrenjem, proučite [Kako funkcionira MCP zahtjev](#how-an-mcp-request-works).

## Ključne napomene

U nastavku su ključne napomene za upotrebu MCP-a:

- **MCP** standardizira način na koji klijenti aplikacija komuniciraju s poslužiteljima koji
  nude alate i podatke; integracija modela odvojena je
- Olakšava **dodavanje alata i podataka** u aplikaciju
- Upotrebljava **dosljedne poruke** za komunikaciju
- Omogućuje aplikacijama **ponovnu upotrebu kompatibilnih poslužitelja** za više zadataka

## Dodatni resursi

- [MCP GitHub repozitorij](https://github.com/modelcontextprotocol)

## Nastavite dalje

Prethodno: [Pregled kurikuluma](../README.md) · Sljedeće:
[Osnovni pojmovi](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->