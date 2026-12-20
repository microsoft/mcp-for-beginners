# Inženirstvo konteksta v ekosistemu MCP

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Izvedljivi primeri konteksta uporabljajo Python **3.13.17** in uradni
`mcp` SDK **2.3.0**, določen v datoteki [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. stopnja · Napredno · Predvideno trajanje 60–120 minut**, brez časa za nastavitev, prenose
in zagotavljanje virov v oblaku. Dokončajte [modul 09](../../09-CaseStudy/README.md)
in lekcijo o [izrecnem kontekstu](../mcp-root-contexts/README.md).
Tokenizacija razdeli besedilo na enote, ki jih model obdeluje; tokeni se ne ujemajo vedno
ena proti ena z besedami.

MCP ne ohranja pogovora implicitno in ne inicializira protokolarne seje.
Izbrani kontekst posredujte v argumentih orodja ali URI-jih virov, za stanje aplikacije med klici pa uporabite pooblaščene
ročice, ki jih izda strežnik. Lekcija o
[izrecnem kontekstu](../mcp-root-contexts/README.md) prikazuje alternative
zastarelimu Roots. Operativne dnevnike zapisujte v stderr ali jih pošiljajte prek
OpenTelemetry, ne pa prek zastarele zmožnosti protokola Logging.

## Pregled

Inženirstvo konteksta je nastajajoč koncept na področju umetne inteligence, ki preučuje, kako se informacije strukturirajo, posredujejo in vzdržujejo med interakcijami med odjemalci in storitvami umetne inteligence. Z razvojem ekosistema (MCP) postaja razumevanje učinkovitega upravljanja konteksta vse pomembnejše. Ta modul predstavi koncept inženirstva konteksta ter razišče njegove morebitne uporabe v implementacijah MCP.

## Učni cilji

Ob koncu tega modula boste znali:

- razumeti nastajajoči koncept inženirstva konteksta in njegovo morebitno vlogo v aplikacijah MCP
- prepoznati ključne izzive pri upravljanju konteksta, ki jih obravnava zasnova protokola MCP
- raziskati tehnike za izboljšanje delovanja modela z boljšim ravnanjem s kontekstom
- preučiti načine merjenja in vrednotenja učinkovitosti konteksta
- uporabiti te nastajajoče koncepte za izboljšanje izkušenj z umetno inteligenco prek ogrodja MCP

## Uvod v inženirstvo konteksta

Inženirstvo konteksta je nastajajoč koncept, osredotočen na premišljeno načrtovanje in upravljanje pretoka informacij med uporabniki, aplikacijami in modeli umetne inteligence. Za razliko od uveljavljenih področij, kot je inženirstvo pozivov, inženirstvo konteksta izvajalci še opredeljujejo, medtem ko rešujejo posebne izzive zagotavljanja pravih informacij modelom umetne inteligence ob pravem času.

Z razvojem velikih jezikovnih modelov (LLM-jev) je pomen konteksta postajal vse očitnejši. Kakovost, ustreznost in struktura posredovanega konteksta neposredno vplivajo na izhode modela. Inženirstvo konteksta preučuje to razmerje in si prizadeva oblikovati načela učinkovitega upravljanja konteksta.

> »Leta 2025 so modeli, ki so na voljo, izjemno inteligentni. Toda tudi najpametnejši človek svojega dela ne bo mogel učinkovito opravljati brez konteksta o tem, kaj se od njega pričakuje ... 'Inženirstvo konteksta' je naslednja stopnja inženirstva pozivov. Gre za samodejno izvajanje tega v dinamičnem sistemu.« — Walden Yan, Cognition AI

Inženirstvo konteksta lahko vključuje:

1. **Izbira konteksta**: Določanje, katere informacije so pomembne za določeno nalogo
2. **Strukturiranje konteksta**: Organiziranje informacij za čim boljše razumevanje modela
3. **Posredovanje konteksta**: Optimiziranje načina in časa pošiljanja informacij modelom
4. **Vzdrževanje konteksta**: Upravljanje stanja konteksta in njegovega spreminjanja skozi čas
5. **Vrednotenje konteksta**: Merjenje in izboljševanje učinkovitosti konteksta

Ta področja so še posebej pomembna za ekosistem MCP, ki aplikacijam zagotavlja standardiziran način posredovanja konteksta LLM-jem.


## Pogled na pot konteksta

Eden od načinov za ponazoritev inženirstva konteksta je sledenje poti informacij skozi sistem MCP:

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

### Ključne stopnje na poti konteksta:

1. **Uporabniški vnos**: Neobdelane informacije uporabnika (besedilo, slike, dokumenti)
2. **Sestavljanje konteksta**: Združevanje uporabniškega vnosa s sistemskim kontekstom, zgodovino pogovora in drugimi pridobljenimi informacijami
3. **Obdelava modela**: Model umetne inteligence obdela sestavljeni kontekst
4. **Ustvarjanje odgovora**: Model ustvari izhod na podlagi posredovanega konteksta
5. **Upravljanje stanja**: Sistem na podlagi interakcije posodobi svoje notranje stanje

Ta pogled poudarja dinamično naravo konteksta v sistemih umetne inteligence in odpira pomembna vprašanja o najboljšem upravljanju informacij na vsaki stopnji.

## Nastajajoča načela inženirstva konteksta

Z oblikovanjem področja inženirstva konteksta se med izvajalci uveljavljajo nekatera začetna načela. Ta lahko pomagajo pri odločanju o implementacijah MCP:

### Načelo 1: Delite ustrezen kontekst, za katerega imate dovoljenje

Dokazi, potrebni za odločitev, naj bodo enaki v vseh komponentah, ki so
pooblaščene za sprejemanje te odločitve. Ne delite celotnih zgodovin, poverilnic
ali zasebnih dokumentov zgolj zato, da bi se izognili razdrobljenosti. Izberite ustrezne dokaze,
ohranite njihovo poreklo in uveljavljajte dovoljenja vsakega prejemnika.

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

V aplikacijah MCP posredujte izrecne sklope dokazov prek pooblaščenih
meja. Doslednost ne prevlada nad načelom najmanjših privilegijev.

### Načelo 2: Prepoznajte, da dejanja vključujejo implicitne odločitve

Vsako dejanje modela vključuje implicitne odločitve o tem, kako razlagati kontekst. Kadar več komponent deluje na podlagi različnih kontekstov, si lahko te implicitne odločitve nasprotujejo in povzročijo nedosledne izide.

To načelo pomembno vpliva na aplikacije MCP:
- Pri kompleksnih nalogah dajte prednost linearnemu procesiranju pred vzporednim izvajanjem z razdrobljenim kontekstom
- Vsaki odločitveni točki posredujte ustrezne informacije, do katerih ima dovoljen dostop
- Ohranite prejšnje odločitve in identifikatorje virov, ne da bi posredovali skrivnosti

### Načelo 3: Uravnotežite globino konteksta z omejitvami kontekstnega okna

Ko pogovori in procesi postajajo daljši, se kontekstna okna sčasoma zapolnijo. Učinkovito inženirstvo konteksta raziskuje načine za obvladovanje napetosti med celovitim kontekstom in tehničnimi omejitvami.

Med pristopi, ki jih raziskujejo, so:
- stiskanje konteksta, ki ohrani bistvene informacije in hkrati zmanjša porabo tokenov
- postopno nalaganje konteksta glede na njegovo pomembnost za trenutne potrebe
- povzemanje prejšnjih interakcij ob ohranjanju ključnih odločitev in dejstev

## Izzivi konteksta in zasnova protokola MCP

Protokol Model Context Protocol (MCP) je bil zasnovan ob upoštevanju posebnih izzivov upravljanja konteksta. Razumevanje teh izzivov pojasni ključne vidike zasnove protokola MCP:


### Izziv 1: Omejitve kontekstnega okna
Večina modelov umetne inteligence ima določeno velikost kontekstnega okna, kar omejuje količino informacij, ki jih lahko hkrati obdelajo.

**Odziv zasnove MCP:** 
- Protokol podpira strukturiran kontekst na podlagi virov, na katere se je mogoče učinkovito sklicevati
- Vire je mogoče razdeliti na strani in nalagati postopoma

### Izziv 2: Določanje pomembnosti
Težko je določiti, katere informacije so najpomembnejše za vključitev v kontekst.

**Odziv zasnove MCP:**
- Prilagodljiva orodja omogočajo dinamično pridobivanje informacij glede na potrebe
- Strukturirani pozivi omogočajo dosledno organizacijo konteksta

### Izziv 3: Vztrajnost konteksta
Upravljanje stanja med interakcijami zahteva skrbno sledenje kontekstu.

**Odziv zasnove MCP:**
- Protokolna seja ali zgodovina pogovora nista implicitni
- Izrecno stanje aplikacije se posreduje kot argumenti ali pooblaščene ročice
- Ponovna avtorizacija, potek veljavnosti in preklic pri razreševanju shranjene ročice

### Izziv 4: Večmodalni kontekst
Različne vrste podatkov (besedilo, slike, strukturirani podatki) zahtevajo različno obravnavo.

**Odziv zasnove MCP:**
- Zasnova protokola omogoča različne vrste vsebine
- Standardizirana predstavitev večmodalnih informacij

### Izziv 5: Varnost in zasebnost
Kontekst pogosto vsebuje občutljive informacije, ki jih je treba zaščititi.

**Odziv zasnove MCP:**
- Jasno razmejene odgovornosti odjemalca in strežnika
- Možnosti lokalne obdelave za zmanjšanje izpostavljenosti podatkov

Razumevanje teh izzivov in načina, kako jih obravnava MCP, je podlaga za raziskovanje naprednejših tehnik inženirstva konteksta.

## Nastajajoči pristopi k inženirstvu konteksta

Z razvojem področja inženirstva konteksta se uveljavlja več obetavnih pristopov. Ti odražajo trenutno razmišljanje, ne pa uveljavljenih najboljših praks, in se bodo verjetno spreminjali z več izkušnjami pri implementacijah MCP.

### 1. Linearno procesiranje v eni niti

V nasprotju z večagentnimi arhitekturami, ki porazdelijo kontekst, nekateri izvajalci ugotavljajo, da linearno procesiranje v eni niti daje bolj dosledne rezultate. To je skladno z načelom ohranjanja enotnega konteksta.
Naslednji diagram prikazuje nalogo, ki gre skozi tri zaporedne korake
obdelave, preden nastane rezultat.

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

Pri linearnem procesiranju vsak korak prejme rezultate prejšnjega. Ali je
zanesljivejše ali učinkovitejše od vzporednega procesiranja, je odvisno od naloge;
oba pristopa primerjajte z istim naborom za vrednotenje.

### 2. Razdelitev konteksta na kose in določanje prednosti

Razdelitev obsežnih kontekstov na obvladljive dele in dajanje prednosti najpomembnejšim informacijam.

Začnite z delujočim [strežnikom konteksta](../../../../05-AdvancedTopics/samples/advanced_server.py) in
[odjemalcem](../../../../05-AdvancedTopics/samples/advanced_client.py). Strežnik izpostavlja seznam dovoljenih elementov
ter predlogo vira dokumenta; odjemalec izbere dokument in
med klici orodij posreduje izrecno ročico. Testni primer ne izvaja razdeljevanja na kose, razvrščanja ali ustvarjanja.

Pri obsežnejšem korpusu dokumente najprej avtorizirajte, nato jih razvrstite, razdelite na
omejeno velike kose, razvrstite glede na poizvedbo in pri
sestavljanju izbranega konteksta ohranite identifikatorje virov. Na podlagi
nespremenljivega nabora za vrednotenje izmerite priklic in porabo tokenov. To je logika pridobivanja na ravni aplikacije, ne zmožnost
MCP. Delite le ustrezen kontekst, za katerega imate dovoljenje, ne pa vseh razpoložljivih
dokumentov.

V mapi `05-AdvancedTopics`zaženite primer:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Testni primer uporablja javne lokalne dokumente; ne poizveduje po aktivnem indeksu za pridobivanje
in ne vrednoti izhoda modela. Za ločeno ocenjevanje konfigurirajte
ponudnike in primerjajte rezultate z naborom podatkov za vrednotenje.

Preverite, ali izhod vsebuje vnose kataloga `security` in `weather`, nato pa še
izbrani vremenski dokument ter uvodni povzetek. Ročica konteksta
se nanaša na stanje, shranjeno na strežniku; ni poverilnica ali protokolarna seja.
Če odjemalec ne more uvoziti `mcp`, aktivirajte okolje iz
[nastavitve modula](../README.md#run-and-validate) in ga znova zaženite.

Preizkusite to: če se vprašanje nanaša na vreme, kateri testni primer bi morali
izbrati in ali bi morali poslati celoten katalog kot zasebni kontekst? Izberite
`weather` in pošljite le ustrezne informacije, za katere imate dovoljenje. Katalog je
sintetičen; njegova izbira ne dokazuje kakovosti aktivnega sistema za pridobivanje informacij.

### 3. Postopno nalaganje konteksta

Postopno nalaganje konteksta po potrebi namesto vsega naenkrat.
V naslednjem diagramu aplikacija pošlje začetno zahtevo, strežnik
poizveduje pri modelu z minimalnim kontekstom in po potrebi doda kontekst, preden
uporabniku vrne končni odgovor.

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

Postopno nalaganje konteksta se začne z minimalnim kontekstom in ga razširi le, ko je to potrebno. S tem se lahko občutno zmanjša poraba tokenov pri preprostih poizvedbah, hkrati pa se ohrani možnost obravnave kompleksnih vprašanj.

### 4. Stiskanje in povzemanje konteksta

Zmanjšanje velikosti konteksta ob ohranitvi bistvenih informacij.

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

Stiskanje konteksta se osredotoča na:
- odstranjevanje odvečnih informacij
- povzemanje obsežne vsebine
- izluščanje ključnih dejstev in podrobnosti
- ohranjanje ključnih elementov konteksta
- optimizacijo porabe tokenov

Ta pristop je lahko še posebej koristen za ohranjanje dolgih pogovorov znotraj kontekstnih oken ali za učinkovito obdelavo obsežnih dokumentov. Nekateri izvajalci uporabljajo specializirane modele prav za stiskanje konteksta in povzemanje zgodovine pogovora.


## Razmisleki pri raziskovanju inženirstva konteksta

Pri raziskovanju nastajajočega področja inženirstva konteksta je pri delu z implementacijami MCP vredno upoštevati več stvari. Ne gre za predpisujoče najboljše prakse, temveč za področja raziskovanja, ki lahko izboljšajo vaš konkretni primer uporabe.

### Premislite o svojih ciljih glede konteksta

Pred uvedbo kompleksnih rešitev za upravljanje konteksta jasno opredelite, kaj želite doseči:
- Katere konkretne informacije model potrebuje za uspešno delovanje?
- Katere informacije so bistvene in katere zgolj dopolnilne?
- Kakšne so vaše omejitve glede zmogljivosti (zakasnitev, omejitve tokenov, stroški)?

### Raziščite večplastne pristope h kontekstu

Nekateri izvajalci dosegajo dobre rezultate s kontekstom, razporejenim v konceptualne plasti:
- **Osnovna plast**: Bistvene informacije, ki jih model vedno potrebuje
- **Situacijska plast**: Kontekst, specifičen za trenutno interakcijo
- **Podporna plast**: Dodatne informacije, ki so lahko koristne
- **Rezervna plast**: Informacije, do katerih se dostopa le po potrebi

### Raziščite strategije pridobivanja

Učinkovitost vašega konteksta je pogosto odvisna od načina pridobivanja informacij:
Vdelava je številska predstavitev, ki se uporablja za primerjavo semantične podobnosti.

- semantično iskanje in vdelave za iskanje pojmovno ustreznih informacij
- iskanje na podlagi ključnih besed za določena dejstva
- hibridni pristopi, ki združujejo več načinov pridobivanja
- filtriranje metapodatkov za omejitev obsega glede na kategorije, datume ali vire

### Preizkusite skladnost konteksta

Struktura in potek konteksta lahko vplivata na razumevanje modela:
- združujte povezane informacije
- uporabljajte dosledno oblikovanje in organizacijo
- po potrebi ohranjajte logični ali kronološki vrstni red
- izogibajte se nasprotujočim si informacijam

### Pretehtajte kompromise večagentnih arhitektur

Čeprav so večagentne arhitekture priljubljene v številnih ogrodjih umetne inteligence, prinašajo precejšnje izzive pri upravljanju konteksta:
- Razdrobljenost konteksta lahko povzroči nedosledne odločitve med agenti
- Vzporedno procesiranje lahko povzroči konflikte, ki jih je težko razrešiti
- Stroški komunikacije med agenti lahko izničijo izboljšanje zmogljivosti
- Za ohranjanje skladnosti je potrebno kompleksno upravljanje stanja

V številnih primerih lahko pristop z enim agentom in celovitim upravljanjem konteksta prinese zanesljivejše rezultate kot več specializiranih agentov z razdrobljenim kontekstom.

### Razvijte metode vrednotenja

Za postopno izboljševanje inženirstva konteksta razmislite, kako boste merili uspešnost:
- A/B/testiranje različnih struktur konteksta
- spremljanje porabe tokenov in odzivnih časov
- sledenje zadovoljstvu uporabnikov in stopnjam dokončanja nalog
- analiza, kdaj in zakaj strategije konteksta odpovejo

Ti premisleki so aktivna področja raziskovanja inženirstva konteksta. Z zorenjem področja se bodo verjetno uveljavili jasnejši vzorci in prakse.

## Merjenje učinkovitosti konteksta: razvijajoči se okvir

Ker se inženirstvo konteksta uveljavlja kot koncept, izvajalci začenjajo raziskovati, kako bi lahko merili njegovo učinkovitost. Uveljavljenega okvira še ni, vendar se preučujejo različne metrike, ki bi lahko usmerjale prihodnje delo.

### Možne razsežnosti merjenja


#### 1. Razmisleki o učinkovitosti vnosa

- **Razmerje med kontekstom in odgovorom**: Koliko konteksta je potrebnega glede na velikost odgovora?
- **Izkoriščenost žetonov**: Kolikšen odstotek žetonov v podanem kontekstu vpliva na odgovor?
- **Zmanjšanje konteksta**: Kako učinkovito lahko stisnemo neobdelane informacije?

#### 2. Premisleki o zmogljivosti

- **Vpliv na zakasnitev**: Kako upravljanje konteksta vpliva na odzivni čas?
- **Ekonomična raba žetonov**: Ali učinkovito optimiziramo porabo žetonov?
- **Natančnost pridobivanja**: Kako pomembne so pridobljene informacije?
- **Poraba virov**: Kateri računski viri so potrebni?

#### 3. Premisleki o kakovosti

- **Ustreznost odgovora**: Kako dobro odgovor obravnava poizvedbo?
- **Dejanska točnost**: Ali upravljanje konteksta izboljšuje dejansko pravilnost?
- **Doslednost**: Ali so odgovori dosledni pri podobnih poizvedbah?
- **Stopnja halucinacij**: Ali boljši kontekst zmanjša halucinacije modela?

#### 4. Premisleki o uporabniški izkušnji

- **Pogostost dodatnih vprašanj**: Kako pogosto uporabniki potrebujejo pojasnilo?
- **Opravljanje nalog**: Ali uporabniki uspešno dosežejo svoje cilje?
- **Kazalniki zadovoljstva**: Kako uporabniki ocenjujejo svojo izkušnjo?

### Raziskovalni pristopi k merjenju

Pri eksperimentiranju s kontekstnim inženiringom v implementacijah MCP upoštevajte naslednje raziskovalne pristope:

1. **Primerjava z izhodiščem**: Pred preizkušanjem zahtevnejših metod določite izhodiščno vrednost z uporabo preprostih pristopov h kontekstu

2. **Postopne spremembe**: Spreminjajte po en vidik upravljanja konteksta, da boste lahko ugotovili njegove učinke

3. **Vrednotenje z vidika uporabnika**: Združite kvantitativne metrike s kvalitativnimi povratnimi informacijami uporabnikov

4. **Analiza napak**: Preučite primere, v katerih strategije konteksta ne delujejo, da bi ugotovili možne izboljšave

5. **Večdimenzionalna ocena**: Upoštevajte kompromise med učinkovitostjo, kakovostjo in uporabniško izkušnjo

Ta eksperimentalni, večplasten pristop k merjenju se ujema z nastajajočo naravo kontekstnega inženiringa.

## Sklepne misli

Kontekstni inženiring je nastajajoče področje raziskovanja, ki bi se lahko izkazalo za ključno pri učinkovitih aplikacijah MCP. S premišljenim razmislekom o tem, kako informacije potujejo skozi vaš sistem, lahko ustvarite učinkovitejše, natančnejše in uporabnikom koristnejše izkušnje z umetno inteligenco.

Tehnike in pristopi, predstavljeni v tem modulu, odražajo zgodnje razmišljanje na tem področju in ne uveljavljenih praks. Z razvojem zmogljivosti umetne inteligence in poglabljanjem našega razumevanja bi se kontekstni inženiring lahko razvil v bolj jasno opredeljeno disciplino. Za zdaj se zdi najproduktivnejši pristop eksperimentiranje v kombinaciji s skrbnim merjenjem.

## Možne prihodnje smeri

Področje kontekstnega inženiringa je še v zgodnji fazi, vendar se kaže več obetavnih smeri:

- Načela kontekstnega inženiringa lahko pomembno vplivajo na zmogljivost modelov, učinkovitost, uporabniško izkušnjo in zanesljivost
- Enonitni pristopi s celovitim upravljanjem konteksta lahko v številnih primerih uporabe prekašajo večagentske arhitekture
- Specializirani modeli za stiskanje konteksta lahko postanejo standardne komponente v cevovodih umetne inteligence
- Napetost med celovitostjo konteksta in omejitvami števila žetonov bo verjetno spodbujala inovacije na področju obravnave konteksta
- Ko bodo modeli vse zmogljivejši pri učinkoviti, človeku podobni komunikaciji, bo resnično sodelovanje več agentov morda postalo izvedljivejše
- Implementacije MCP se lahko razvijejo tako, da bodo standardizirale vzorce upravljanja konteksta, ki bodo izšli iz trenutnega eksperimentiranja

Naslednji diagram prikazuje cikel: raziskovanje vodi do nastajajočih
vzorcev, potrjevanje do uveljavljenih praks, uporaba do novih izzivov,
in inovacije nazaj k raziskovanju.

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

## Viri

### Uradni viri MCP
- [Spletno mesto Model Context Protocol](https://modelcontextprotocol.io/)
- [Specifikacija Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [Dokumentacija MCP](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [SDK MCP za Python](https://github.com/modelcontextprotocol/python-sdk)
- [SDK MCP za TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Orodje za vizualno testiranje strežnikov MCP

### Članki o kontekstnem inženiringu
- [Ne gradite večagentskih sistemov: načela kontekstnega inženiringa](https://cognition.ai/blog/dont-build-multi-agents) - Uvidi Waldena Yana o načelih kontekstnega inženiringa
- [Praktični vodnik za izdelavo agentov](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - Vodnik OpenAI za učinkovito zasnovo agentov
- [Izdelava učinkovitih agentov](https://www.anthropic.com/engineering/building-effective-agents) - Anthropicov pristop k razvoju agentov

### Sorodne raziskave
- [Dinamično dopolnjevanje z iskanjem za velike jezikovne modele](https://arxiv.org/abs/2310.01487) - Raziskave dinamičnih pristopov k pridobivanju informacij
- [Izgubljeni v sredini: kako jezikovni modeli uporabljajo dolge kontekste](https://arxiv.org/abs/2307.03172) - Pomembne raziskave vzorcev obdelave konteksta
- [Hierarhično ustvarjanje slik, pogojeno z besedilom, z latentnimi predstavitvami CLIP](https://arxiv.org/abs/2204.06125) - Članek o DALL-E 2 z uvidi v strukturiranje konteksta
- [Raziskovanje vloge konteksta v arhitekturah velikih jezikovnih modelov](https://aclanthology.org/2023.findings-emnlp.124/) - Nedavne raziskave obravnave konteksta
- [Sodelovanje več agentov: pregled](https://arxiv.org/abs/2304.03442) - Raziskave večagentskih sistemov in njihovih izzivov

### Dodatni viri
- [Upravljanje zgodovine pogovorov in kontekstnih oken](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: dinamični izbor skupnosti](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Dokumentacija Semantic Kernel](https://github.com/microsoft/semantic-kernel)
- [Orodje Microsoft Foundry Toolkit za Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Kaj sledi 

**Prejšnje:** [Integracija agenta Foundry](../mcp-foundry-agent-integration/README.md) ·
**Naprej:** [Transport po meri MCP](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->