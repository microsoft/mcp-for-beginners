# Inženjerstvo konteksta u ekosustavu MCP-a

Ova lekcija temelji se na [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Izvršni primjeri konteksta koriste Python **3.13.17** i službeni
`mcp` SDK **2.3.0**, prikvačen u datoteci [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. faza · Napredno · Procijenjeno trajanje: 60–120 minuta**, ne uključujući postavljanje, preuzimanja
i dodjelu resursa u oblaku. Završite [Modul 09](../../09-CaseStudy/README.md)
i [lekciju o eksplicitnom kontekstu](../mcp-root-contexts/README.md).
Tokenizacija dijeli tekst na jedinice koje model obrađuje; tokeni ne odgovaraju uvijek
pojedinačnim riječima.

MCP ne pohranjuje implicitno razgovor niti pokreće protokolnu sesiju.
Proslijedite odabrani kontekst u argumentima alata ili URI-jevima resursa, a za stanje aplikacije između poziva koristite autorizirane
oznake koje je izdao poslužitelj. U
[lekciji o eksplicitnom kontekstu](../mcp-root-contexts/README.md) prikazane su alternative
zastarjelom Rootsu. Operativni zapisnici šalju se na stderr ili u
OpenTelemetry, a ne putem zastarjele mogućnosti zapisivanja protokola.

## Pregled

Inženjerstvo konteksta nov je pojam u području umjetne inteligencije koji proučava kako se informacije strukturiraju, isporučuju i održavaju tijekom interakcija između klijenata i usluga umjetne inteligencije. Kako se ekosustav (MCP) razvija, razumijevanje učinkovitog upravljanja kontekstom postaje sve važnije. Ovaj modul predstavlja pojam inženjerstva konteksta i istražuje njegove moguće primjene u implementacijama MCP-a.

## Ciljevi učenja

Do kraja ovog modula moći ćete:

- Razumjeti novi pojam inženjerstva konteksta i njegovu moguću ulogu u aplikacijama MCP-a
- Prepoznati ključne izazove upravljanja kontekstom koje rješava dizajn protokola MCP
- Istražiti tehnike poboljšanja performansi modela boljim rukovanjem kontekstom
- Razmotriti pristupe mjerenju i procjeni učinkovitosti konteksta
- Primijeniti ove nove koncepte za poboljšanje iskustava s umjetnom inteligencijom putem okvira MCP

## Uvod u inženjerstvo konteksta

Inženjerstvo konteksta novi je pojam usredotočen na namjerno oblikovanje i upravljanje protokom informacija između korisnika, aplikacija i modela umjetne inteligencije. Za razliku od uspostavljenih područja poput inženjerstva upita, inženjerstvo konteksta još definiraju praktičari dok rade na rješavanju posebnih izazova pružanja modelima umjetne inteligencije pravih informacija u pravom trenutku.

Kako su se veliki jezični modeli (LLM-ovi) razvijali, važnost konteksta postajala je sve očitija. Kvaliteta, relevantnost i struktura konteksta koji pružamo izravno utječu na izlazne rezultate modela. Inženjerstvo konteksta proučava taj odnos i nastoji razviti načela učinkovitog upravljanja kontekstom.

> „Modeli koji su dostupni 2025. iznimno su inteligentni. No čak ni najpametniji čovjek ne može učinkovito obavljati posao bez konteksta onoga što se od njega traži... „Inženjerstvo konteksta” sljedeća je razina inženjerstva upita. Riječ je o tome da se to radi automatski u dinamičkom sustavu.” — Walden Yan, Cognition AI

Inženjerstvo konteksta moglo bi obuhvaćati:

1. **Odabir konteksta**: Određivanje informacija relevantnih za određeni zadatak
2. **Strukturiranje konteksta**: Organiziranje informacija radi boljeg razumijevanja modela
3. **Isporuka konteksta**: Optimizacija načina i trenutka slanja informacija modelima
4. **Održavanje konteksta**: Upravljanje stanjem i promjenama konteksta tijekom vremena
5. **Procjena konteksta**: Mjerenje i poboljšavanje učinkovitosti konteksta

Ta su područja posebno relevantna za ekosustav MCP-a, koji aplikacijama pruža standardizirani način isporuke konteksta LLM-ovima.


## Perspektiva puta konteksta

Jedan od načina prikaza inženjerstva konteksta jest praćenje puta kojim informacije prolaze kroz sustav MCP-a:

```mermaid
graph LR
    A[User Input] --> B[Context Assembly]
    B --> C[Model Processing]
    C --> D[Response Generation]
    D --> E[State Management]
    E -->|Next Interaction| A
    
    style A fill:#A8D5BA,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#7FB3D5,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#C39BD3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

### Ključne faze puta konteksta:

1. **Korisnički unos**: Neobrađene informacije od korisnika (tekst, slike, dokumenti)
2. **Sastavljanje konteksta**: Kombiniranje korisničkog unosa sa sistemskim kontekstom, poviješću razgovora i drugim dohvaćenim informacijama
3. **Obrada modela**: Model umjetne inteligencije obrađuje sastavljeni kontekst
4. **Generiranje odgovora**: Model stvara izlazne rezultate na temelju pruženog konteksta
5. **Upravljanje stanjem**: Sustav ažurira svoje unutarnje stanje na temelju interakcije

Ova perspektiva ističe dinamičnu prirodu konteksta u sustavima umjetne inteligencije i otvara važna pitanja o najboljem načinu upravljanja informacijama u svakoj fazi.

## Nova načela inženjerstva konteksta

Kako se područje inženjerstva konteksta oblikuje, praktičari počinju utvrđivati neka rana načela. Ta načela mogu pomoći pri odabiru implementacije MCP-a:

### Načelo 1: Dijelite relevantan, autoriziran kontekst

Održavajte dokaze potrebne za odluku dosljednima među komponentama
koje su ovlaštene donositi tu odluku. Nemojte dijeliti cijele povijesti, vjerodajnice
ili privatne dokumente samo da biste izbjegli fragmentaciju. Odaberite relevantne dokaze,
sačuvajte njihovo podrijetlo i provodite dopuštenja svakog primatelja.

```mermaid
graph TD
    subgraph "Fragmented Context Approach"
    A1[Agent 1] --- C1[Context 1]
    A2[Agent 2] --- C2[Context 2]
    A3[Agent 3] --- C3[Context 3]
    end
    
    subgraph "Unified Context Approach"
    B1[Agent] --- D1[Authorized shared evidence]
    end
    
    style A1 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A2 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A3 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B1 fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C1 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C2 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C3 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D1 fill:#D7BDE2,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

U aplikacijama MCP-a prosljeđujte izričite pakete dokaza preko ovlaštenih
granica. Dosljednost ne nadjačava načelo najmanjih ovlasti.

### Načelo 2: Prepoznajte da radnje uključuju implicitne odluke

Svaka radnja koju model poduzme uključuje implicitne odluke o tumačenju konteksta. Kada više komponenti djeluje na temelju različitih konteksta, te se implicitne odluke mogu sukobiti i dovesti do nedosljednih ishoda.

Ovo načelo ima važne implikacije za aplikacije MCP-a:
- Za složene zadatke dajte prednost linearnoj obradi u odnosu na paralelno izvršavanje s fragmentiranim kontekstom
- Svakoj točki odlučivanja pružite relevantne informacije koje je ovlaštena čitati
- Sačuvajte ranije odluke i identifikatore izvora bez prosljeđivanja tajni

### Načelo 3: Uravnotežite dubinu konteksta s ograničenjima kontekstnog prozora

Kako razgovori i procesi postaju dulji, kontekstni prozori s vremenom se prepunjavaju. Učinkovito inženjerstvo konteksta istražuje načine upravljanja napetošću između sveobuhvatnog konteksta i tehničkih ograničenja.

Među mogućim pristupima koji se istražuju su:
- Sažimanje konteksta kojim se čuvaju ključne informacije uz smanjenje potrošnje tokena
- Postupno učitavanje konteksta ovisno o relevantnosti za trenutačne potrebe
- Sažimanje prethodnih interakcija uz očuvanje ključnih odluka i činjenica

## Izazovi konteksta i dizajn protokola MCP

Protokol konteksta modela (MCP) osmišljen je uz svijest o posebnim izazovima upravljanja kontekstom. Razumijevanje tih izazova pomaže objasniti ključne aspekte dizajna protokola MCP:


### Izazov 1: Ograničenja kontekstnog prozora
Većina modela umjetne inteligencije ima fiksnu veličinu kontekstnog prozora, što ograničava količinu informacija koju mogu istodobno obraditi.

**Odgovor dizajna MCP-a:** 
- Protokol podržava strukturirani kontekst temeljen na resursima, na koji se može učinkovito upućivati
- Resursi se mogu dohvaćati po stranicama i postupno učitavati

### Izazov 2: Određivanje relevantnosti
Teško je odrediti koje su informacije najrelevantnije za uključivanje u kontekst.

**Odgovor dizajna MCP-a:**
- Fleksibilni alati omogućuju dinamičko dohvaćanje informacija prema potrebi
- Strukturirani upiti omogućuju dosljedno organiziranje konteksta

### Izazov 3: Očuvanje konteksta
Upravljanje stanjem među interakcijama zahtijeva pažljivo praćenje konteksta.

**Odgovor dizajna MCP-a:**
- Nema implicitne protokolne sesije ni povijesti razgovora
- Izričito stanje aplikacije prosljeđuje se kao argumenti ili ovlaštene oznake
- Ponovna autorizacija, istek i opoziv pri razrješavanju pohranjene oznake

### Izazov 4: Multimodalni kontekst
Različite vrste podataka (tekst, slike, strukturirani podaci) zahtijevaju različito rukovanje.

**Odgovor dizajna MCP-a:**
- Dizajn protokola prilagođen je različitim vrstama sadržaja
- Standardizirani prikaz multimodalnih informacija

### Izazov 5: Sigurnost i privatnost
Kontekst često sadrži osjetljive informacije koje treba zaštititi.

**Odgovor dizajna MCP-a:**
- Jasne granice između odgovornosti klijenta i poslužitelja
- Mogućnosti lokalne obrade za smanjenje izlaganja podataka

Razumijevanje tih izazova i načina na koji ih MCP rješava pruža temelj za istraživanje naprednijih tehnika inženjerstva konteksta.

## Novi pristupi inženjerstvu konteksta

Kako se područje inženjerstva konteksta razvija, pojavljuje se nekoliko obećavajućih pristupa. Oni odražavaju trenutačna razmišljanja, a ne ustaljene najbolje prakse, i vjerojatno će se mijenjati kako stječemo više iskustva s implementacijama MCP-a.

### 1. Jednonitna linearna obrada

Za razliku od viš agentskih arhitektura koje raspodjeljuju kontekst, neki praktičari otkrivaju da jednonitna linearna obrada daje dosljednije rezultate. To je u skladu s načelom održavanja jedinstvenog konteksta.
Sljedeći dijagram prikazuje zadatak koji prolazi kroz tri uzastopna koraka obrade
prije nego što se dobije rezultat.

```mermaid
graph TD
    A[Task Start] --> B[Process Step 1]
    B --> C[Process Step 2]
    C --> D[Process Step 3]
    D --> E[Result]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Linearna obrada omogućuje svakom koraku da primi rezultate prethodnog koraka. Je li
pouzdanija ili učinkovitija od paralelne obrade ovisi o zadatku;
usporedite oba pristupa na istom skupu za procjenu.

### 2. Podjela konteksta na blokove i određivanje prioriteta

Razbijanje velikih konteksta na upravljive dijelove i određivanje prioriteta najvažnijih informacija.

Započnite s pokretljivim [poslužiteljem konteksta](../../../../05-AdvancedTopics/samples/advanced_server.py) i
[klijentom](../../../../05-AdvancedTopics/samples/advanced_client.py). Poslužitelj izlaže popis dopuštenih stavki
te predložak resursa dokumenta; klijent odabire dokument i
prosljeđuje izričitu oznaku između poziva alata. Primjer ne implementira podjelu na blokove, rangiranje ni generiranje.

Za veći korpus autorizirajte dokumente prije rangiranja, podijelite ih na
ograničene blokove, rangirajte ih prema upitu i zadržite identifikatore izvora pri
sastavljanju odabranog konteksta. Mjerite odziv i potrošnju tokena u odnosu na
fiksni skup za procjenu. To je logika dohvaćanja aplikacije, a ne mogućnost
MCP-a. Dijelite samo relevantan, autoriziran kontekst, a ne svaki dostupan
dokument.

Iz `05-AdvancedTopics`, pokrenite primjer:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Primjer koristi javno dostupne lokalne dokumente; ne pretražuje indeks dohvaćanja uživo
niti procjenjuje izlazni rezultat modela. Da biste te aspekte procijenili zasebno, konfigurirajte
davatelje usluga i usporedite rezultate sa skupom podataka za procjenu.

Provjerite sadrži li izlaz stavke kataloga `security` i `weather`, a zatim
odabrani vremenski dokument i sažetak za početnike. Oznaka konteksta
upućuje na stanje pohranjeno na poslužitelju; nije vjerodajnica ni protokolna sesija.
Ako klijent ne može uvesti `mcp`, aktivirajte okruženje iz
[postavljanja modula](../README.md#run-and-validate) i ponovno ga pokrenite.

Pokušajte odgovoriti: ako se pitanje odnosi na vrijeme, koji primjer trebate
odabrati i trebate li poslati cijeli katalog kao privatni kontekst? Odaberite
`weather` i pošaljite samo relevantne, autorizirane informacije. Katalog je
sintetički; njegov odabir ne dokazuje kvalitetu sustava za dohvaćanje uživo.

### 3. Postupno učitavanje konteksta

Postupno učitavanje konteksta prema potrebi, umjesto učitavanja svega odjednom.
Na sljedećem dijagramu aplikacija šalje početni zahtjev, poslužitelj
postavlja upit modelu s minimalnim kontekstom i, ako je potrebno, dodaje kontekst prije
nego što korisniku vrati konačan odgovor.

```mermaid
sequenceDiagram
    participant User
    participant App
    participant MCP Server
    participant AI Model

    User->>App: Ask Question
    App->>MCP Server: Initial Request
    MCP Server->>AI Model: Minimal Context
    AI Model->>MCP Server: Initial Response
    
    alt Needs More Context
        MCP Server->>MCP Server: Identify Missing Context
        MCP Server->>MCP Server: Load Additional Context
        MCP Server->>AI Model: Enhanced Context
        AI Model->>MCP Server: Final Response
    end
    
    MCP Server->>App: Response
    App->>User: Answer
```

Postupno učitavanje konteksta započinje minimalnim kontekstom i proširuje ga samo kada je potrebno. Time se može znatno smanjiti potrošnja tokena za jednostavne upite, uz zadržavanje mogućnosti obrade složenih pitanja.

### 4. Sažimanje i sumiranje konteksta

Smanjenje veličine konteksta uz očuvanje ključnih informacija.

```mermaid
graph TD
    A[Full Context] --> B[Compression Model]
    B --> C[Compressed Context]
    C --> D[Main Processing Model]
    D --> E[Response]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Sažimanje konteksta usredotočeno je na:
- Uklanjanje suvišnih informacija
- Sažimanje dugačkog sadržaja
- Izdvajanje ključnih činjenica i pojedinosti
- Očuvanje ključnih elemenata konteksta
- Optimizaciju potrošnje tokena

Ovaj pristup može biti osobito koristan za održavanje dugih razgovora unutar kontekstnih prozora ili za učinkovitu obradu velikih dokumenata. Neki praktičari koriste specijalizirane modele upravo za sažimanje konteksta i povijesti razgovora.


## Razmatranja pri istraživanju inženjerstva konteksta

Dok istražujemo novo područje inženjerstva konteksta, pri radu s implementacijama MCP-a vrijedi imati na umu nekoliko razmatranja. Ovo nisu propisane najbolje prakse, već područja istraživanja koja bi mogla donijeti poboljšanja za vaš konkretan slučaj upotrebe.

### Razmotrite ciljeve konteksta

Prije implementacije složenih rješenja za upravljanje kontekstom jasno odredite što želite postići:
- Koje su konkretne informacije modelu potrebne za uspješan rad?
- Koje su informacije nužne, a koje dopunske?
- Koja su vaša ograničenja performansi (latencija, ograničenja broja tokena, troškovi)?

### Istražite slojevite pristupe kontekstu

Neki praktičari postižu dobre rezultate organiziranjem konteksta u pojmovne slojeve:
- **Temeljni sloj**: Ključne informacije koje su modelu uvijek potrebne
- **Situacijski sloj**: Kontekst specifičan za trenutačnu interakciju
- **Pomoćni sloj**: Dodatne informacije koje mogu biti korisne
- **Rezervni sloj**: Informacije kojima se pristupa samo prema potrebi

### Istražite strategije dohvaćanja

Učinkovitost konteksta često ovisi o načinu dohvaćanja informacija:
Vektorsko ugrađivanje numerički je prikaz koji se koristi za usporedbu semantičke sličnosti.

- Semantičko pretraživanje i vektorska ugrađivanja za pronalaženje pojmovno relevantnih informacija
- Pretraživanje po ključnim riječima za određene činjenične pojedinosti
- Hibridni pristupi koji kombiniraju više metoda dohvaćanja
- Filtriranje po metapodacima radi sužavanja opsega prema kategorijama, datumima ili izvorima

### Eksperimentirajte s koherentnošću konteksta

Struktura i tijek konteksta mogu utjecati na razumijevanje modela:
- Grupirajte povezane informacije
- Koristite dosljedno oblikovanje i organizaciju
- Održavajte logičan ili kronološki redoslijed gdje je to primjereno
- Izbjegavajte proturječne informacije

### Odvažite kompromise višagentskih arhitektura

Iako su višagentske arhitekture popularne u mnogim okvirima umjetne inteligencije, donose znatne izazove za upravljanje kontekstom:
- Fragmentacija konteksta može dovesti do nedosljednih odluka među agentima
- Paralelna obrada može izazvati sukobe koje je teško razriješiti
- Komunikacijski troškovi među agentima mogu poništiti povećanje performansi
- Za održavanje koherentnosti potrebno je složeno upravljanje stanjem

U mnogim slučajevima pristup s jednim agentom i sveobuhvatnim upravljanjem kontekstom može dati pouzdanije rezultate od više specijaliziranih agenata s fragmentiranim kontekstom.

### Razvijte metode procjene

Kako biste s vremenom poboljšali inženjerstvo konteksta, razmotrite kako ćete mjeriti uspjeh:
- A/B/testiranje različitih struktura konteksta
- Praćenje potrošnje tokena i vremena odziva
- Praćenje zadovoljstva korisnika i stope dovršetka zadataka
- Analiza kada i zašto strategije konteksta ne uspijevaju

Ova razmatranja predstavljaju aktivna područja istraživanja inženjerstva konteksta. Kako područje bude sazrijevalo, vjerojatno će se pojaviti određeniji obrasci i prakse.

## Mjerenje učinkovitosti konteksta: okvir u razvoju

Kako se inženjerstvo konteksta pojavljuje kao pojam, praktičari počinju istraživati kako bismo mogli mjeriti njegovu učinkovitost. Još ne postoji uspostavljen okvir, no razmatraju se različite metrike koje bi mogle usmjeravati budući rad.

### Moguće dimenzije mjerenja


#### 1. Razmatranja učinkovitosti ulaza

- **Omjer konteksta i odgovora**: Koliko je konteksta potrebno u odnosu na veličinu odgovora?
- **Iskorištenost tokena**: Koliki postotak tokena iz zadanog konteksta utječe na odgovor?
- **Smanjenje konteksta**: Koliko učinkovito možemo sažeti neobrađene informacije?

#### 2. Razmatranja performansi

- **Utjecaj na latenciju**: Kako upravljanje kontekstom utječe na vrijeme odgovora?
- **Ekonomičnost tokena**: Optimiziramo li učinkovito upotrebu tokena?
- **Preciznost dohvaćanja**: Koliko su dohvaćene informacije relevantne?
- **Iskorištenost resursa**: Koji su računalni resursi potrebni?

#### 3. Razmatranja kvalitete

- **Relevantnost odgovora**: U kojoj mjeri odgovor odgovara na upit?
- **Činjenična točnost**: Poboljšava li upravljanje kontekstom činjeničnu točnost?
- **Dosljednost**: Jesu li odgovori dosljedni na slične upite?
- **Stopa halucinacija**: Smanjuje li bolji kontekst halucinacije modela?

#### 4. Razmatranja korisničkog iskustva

- **Stopa dodatnih pitanja**: Koliko često korisnici trebaju pojašnjenje?
- **Dovršetak zadatka**: Uspijevaju li korisnici ostvariti svoje ciljeve?
- **Pokazatelji zadovoljstva**: Kako korisnici ocjenjuju svoje iskustvo?

### Eksplorativni pristupi mjerenju

Pri eksperimentiranju s kontekstnim inženjeringom u implementacijama MCP-a razmotrite ove eksplorativne pristupe:

1. **Usporedbe s početnim stanjem**: Uspostavite početno stanje jednostavnim pristupima kontekstu prije testiranja naprednijih metoda

2. **Postupne promjene**: Mijenjajte jedan aspekt upravljanja kontekstom odjednom kako biste utvrdili njegove učinke

3. **Evaluacija usmjerena na korisnika**: Kombinirajte kvantitativne metrike s kvalitativnim povratnim informacijama korisnika

4. **Analiza neuspjeha**: Analizirajte slučajeve u kojima strategije konteksta ne uspijevaju kako biste utvrdili moguća poboljšanja

5. **Višedimenzionalna procjena**: Razmotrite kompromise između učinkovitosti, kvalitete i korisničkog iskustva

Ovaj eksperimentalni, višedimenzionalni pristup mjerenju usklađen je s novim područjem kontekstnog inženjeringa.

## Završne misli

Kontekstni inženjering područje je koje se tek istražuje, a moglo bi se pokazati ključnim za učinkovite MCP aplikacije. Promišljenim razmatranjem načina na koji informacije prolaze kroz vaš sustav možete potencijalno stvoriti iskustva s umjetnom inteligencijom koja su učinkovitija, točnija i korisnicima vrjednija.

Tehnike i pristupi opisani u ovom modulu predstavljaju rane ideje u tom području, a ne ustaljene prakse. Kako se mogućnosti umjetne inteligencije budu razvijale, a naše razumijevanje produbljivalo, kontekstni inženjering mogao bi se oblikovati kao jasnije definirana disciplina. Zasad se eksperimentiranje uz pažljivo mjerenje čini najplodonosnijim pristupom.

## Mogući budući smjerovi

Područje kontekstnog inženjeringa još je u ranoj fazi, no pojavljuje se nekoliko obećavajućih smjerova:

- Načela kontekstnog inženjeringa mogla bi znatno utjecati na performanse modela, učinkovitost, korisničko iskustvo i pouzdanost
- Pristupi s jednom dretvom i sveobuhvatnim upravljanjem kontekstom mogli bi nadmašiti arhitekture s više agenata u mnogim slučajevima upotrebe
- Specijalizirani modeli za sažimanje konteksta mogli bi postati standardne komponente u cjevovodima umjetne inteligencije
- Napetost između cjelovitosti konteksta i ograničenja broja tokena vjerojatno će potaknuti inovacije u obradi konteksta
- Kako modeli budu postajali sposobniji za učinkovitu komunikaciju nalik ljudskoj, istinska suradnja više agenata mogla bi postati izvedivija
- Implementacije MCP-a mogle bi se razviti tako da standardiziraju obrasce upravljanja kontekstom koji proizlaze iz trenutačnog eksperimentiranja

Sljedeći dijagram prikazuje ciklus: istraživanje vodi do novih
obrazaca, validacija do ustaljenih praksi, primjena do novih izazova,
a inovacija natrag do istraživanja.

```mermaid
graph TD
    A[Early Explorations] -->|Experimentation| B[Emerging Patterns]
    B -->|Validation| C[Established Practices]
    C -->|Application| D[New Challenges]
    D -->|Innovation| A
    
    style A fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F4D03F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

## Resursi

### Službeni MCP resursi
- [Mrežno mjesto Model Context Protocol](https://modelcontextprotocol.io/)
- [Specifikacija Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [Dokumentacija za MCP](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Vizualni alat za testiranje MCP poslužitelja

### Članci o kontekstnom inženjeringu
- [Nemojte graditi sustave s više agenata: načela kontekstnog inženjeringa](https://cognition.ai/blog/dont-build-multi-agents) - Uvidi Waldena Yana u načela kontekstnog inženjeringa
- [Praktični vodič za izradu agenata](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - OpenAI-jev vodič za učinkovit dizajn agenata
- [Izrada učinkovitih agenata](https://www.anthropic.com/engineering/building-effective-agents) - Anthropicov pristup razvoju agenata

### Povezana istraživanja
- [Dinamičko proširivanje dohvaćanjem za velike jezične modele](https://arxiv.org/abs/2310.01487) - Istraživanje dinamičkih pristupa dohvaćanju
- [Izgubljeni u sredini: kako jezični modeli koriste duge kontekste](https://arxiv.org/abs/2307.03172) - Važno istraživanje obrazaca obrade konteksta
- [Hijerarhijsko generiranje slika uvjetovano tekstom uz CLIP latente](https://arxiv.org/abs/2204.06125) - Rad o DALL-E 2 s uvidima u strukturiranje konteksta
- [Istraživanje uloge konteksta u arhitekturama velikih jezičnih modela](https://aclanthology.org/2023.findings-emnlp.124/) - Novija istraživanja obrade konteksta
- [Suradnja više agenata: pregled](https://arxiv.org/abs/2304.03442) - Istraživanje sustava s više agenata i njihovih izazova

### Dodatni resursi
- [Upravljanje poviješću razgovora i kontekstnim prozorima](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: dinamički odabir zajednica](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Dokumentacija za Semantic Kernel](https://github.com/microsoft/semantic-kernel)
- [Microsoft Foundry Toolkit za Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Što slijedi 

**Prethodno:** [Integracija agenta Foundry](../mcp-foundry-agent-integration/README.md) ·
**Sljedeće:** [Prilagođeni MCP prijenos](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->