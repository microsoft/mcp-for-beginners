# Kontekstitehnika MCP ökosüsteemis

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Käivitatavad kontekstinäited kasutavad Pythonit **3.13.17** ja ametlikku
`mcp` SDK-d **2.3.0**, mis on fikseeritud failis [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. etapp · Edasijõudnutele · Eeldatav kestus 60–120 minutit**, arvestamata seadistamist, allalaadimisi
ja pilveressursside ettevalmistamist. Läbige [moodul 09](../../09-CaseStudy/README.md)
ja [selgesõnalise konteksti õppetund](../mcp-root-contexts/README.md).
Tekst tokeniseeritakse ühikuteks, mida mudel töötleb; tokenid ei vasta alati
üks ühele sõnadele.

MCP ei säilita vestlust ega algata protokolliseanssi automaatselt.
Edastage valitud kontekst tööriista argumentides või ressursi URI-des ning kasutage autoriseeritud,
serveri loodud tunnuseid rakenduse oleku säilitamiseks päringute vahel. Vaadake
[selgesõnalise konteksti õppetunnist](../mcp-root-contexts/README.md) alternatiivseid lahendusi
aegunud Rootsile. Operatiivlogid suunake stderr-i või
OpenTelemetrysse, mitte aegunud protokolli Logging-võimekusse.

## Ülevaade

Konteksti kujundamine on tehisintellekti valdkonnas esile kerkiv mõiste, mis uurib, kuidas teavet struktureeritakse, edastatakse ja hallatakse klientide ning tehisintellektiteenuste vahelise suhtluse käigus. Kuna Model Context Protocoli (MCP) ökosüsteem areneb, muutub konteksti tõhusa haldamise mõistmine üha olulisemaks. Selles moodulis tutvustatakse konteksti kujundamise mõistet ja uuritakse selle võimalikke rakendusi MCP teostustes.

## Õpieesmärgid

Mooduli lõpuks oskate:

- mõista esile kerkivat konteksti kujundamise mõistet ja selle võimalikku rolli MCP rakendustes
- tuvastada konteksti haldamise peamised probleemid, mida MCP protokolli ülesehitus lahendab
- uurida, kuidas konteksti parema käsitlemisega mudeli jõudlust parandada
- mõelda konteksti tõhususe mõõtmise ja hindamise viisidele
- rakendada neid esile kerkivaid mõisteid tehisintellekti kasutuskogemuse parandamiseks MCP raamistiku abil

## Sissejuhatus konteksti kujundamisse

Konteksti kujundamine on esile kerkiv valdkond, mis keskendub kasutajate, rakenduste ja tehisintellektimudelite vahelise teabevoo teadlikule kavandamisele ja haldamisele. Erinevalt väljakujunenud valdkondadest, nagu viipade kujundamine, alles määratlevad praktikud konteksti kujundamist, püüdes lahendada ainulaadseid probleeme, mis kaasnevad tehisintellektimudelitele õigel ajal õige teabe andmisega.

Suured keelemudelid (LLM-id) on arenenud ning konteksti tähtsus on muutunud üha ilmsemaks. Meie esitatud konteksti kvaliteet, asjakohasus ja struktuur mõjutavad otseselt mudeli väljundit. Konteksti kujundamine uurib seda seost ja püüab välja töötada tõhusa kontekstihalduse põhimõtteid.

> „2025. aastal on olemasolevad mudelid äärmiselt intelligentsed. Kuid isegi kõige targem inimene ei suuda oma tööd tõhusalt teha, kui tal puudub kontekst selle kohta, mida tal teha palutakse... „Konteksti kujundamine“ on viipade kujundamise järgmine tase. See tähendab selle automaatset tegemist dünaamilises süsteemis.“ — Walden Yan, Cognition AI

Konteksti kujundamine võib hõlmata järgmist:

1. **Konteksti valimine**: määrata, milline teave on konkreetse ülesande jaoks asjakohane
2. **Konteksti struktureerimine**: korraldada teave nii, et mudel sellest võimalikult hästi aru saaks
3. **Konteksti edastamine**: optimeerida, kuidas ja millal teavet mudelitele saadetakse
4. **Konteksti säilitamine**: hallata olekut ja konteksti muutumist aja jooksul
5. **Konteksti hindamine**: mõõta ja parandada konteksti tõhusust

Need valdkonnad on eriti olulised MCP ökosüsteemis, mis pakub rakendustele standardiseeritud viisi konteksti edastamiseks LLM-idele.


## Konteksti teekonna vaatenurk

Üks võimalus konteksti kujundamist visualiseerida on jälgida, millise teekonna teave MCP-süsteemis läbib:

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

### Konteksti teekonna põhietapid:

1. **Kasutaja sisend**: kasutaja esitatud algne teave (tekst, pildid, dokumendid)
2. **Konteksti koostamine**: kasutaja sisendi ühendamine süsteemi konteksti, vestlusajaloo ja muu hangitud teabega
3. **Mudeli töötlemine**: tehisintellektimudel töötleb koostatud konteksti
4. **Vastuse loomine**: mudel loob esitatud konteksti põhjal väljundi
5. **Olekute haldamine**: süsteem uuendab suhtluse põhjal oma sisemist olekut

See vaatenurk toob esile tehisintellektisüsteemide konteksti dünaamilise olemuse ja tõstatab olulisi küsimusi selle kohta, kuidas igas etapis teavet kõige paremini hallata.

## Konteksti kujundamise esile kerkivad põhimõtted

Kuna konteksti kujundamise valdkond kujuneb, hakkavad praktikute kogemustest esile kerkima mõned esialgsed põhimõtted. Need põhimõtted võivad aidata suunata MCP teostuste valikuid:

### Põhimõte 1: jaga asjakohast ja autoriseeritud konteksti

Hoia otsuse tegemiseks vajalik tõendusmaterjal ühtsena eri komponentides,
mis on volitatud seda otsust tegema. Ära jaga kogu ajalugu, mandaate
ega privaatdokumente üksnes killustatuse vältimiseks. Vali asjakohane tõendusmaterjal,
säilita selle päritolu ja jõusta iga vastuvõtja õigusi.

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

MCP rakendustes edasta selgesõnalised tõendusmaterjali kogumid volitatud
piiride vahel. Ühtsus ei kaalu üles vähimate õiguste põhimõtet.

### Põhimõte 2: arvesta, et tegevused kätkevad endas otsuseid

Iga mudeli tehtud tegevus kätkeb endas vaikimisi otsuseid konteksti tõlgendamise kohta. Kui eri komponendid tegutsevad erinevate kontekstide põhjal, võivad need vaikimisi tehtud otsused olla vastuolus ja viia ebajärjekindlate tulemusteni.

Sellel põhimõttel on MCP rakenduste jaoks olulised tagajärjed:
- Eelista keerukate ülesannete järjestikust töötlemist paralleelsele täitmisele killustatud kontekstiga
- Anna igale otsustuspunktile asjakohane teave, mille lugemiseks tal on luba
- Säilita varasemad otsused ja allikate tunnused ilma saladusi edasi saatmata

### Põhimõte 3: tasakaalusta konteksti põhjalikkus ja akna piirangud

Vestluste ja protsesside pikenedes saavad kontekstiaknad lõpuks täis. Tõhus konteksti kujundamine uurib, kuidas hallata vastuolu põhjaliku konteksti ja tehniliste piirangute vahel.

Uuritavad võimalikud lahendused hõlmavad järgmist:
- konteksti tihendamine, mis vähendab tokenite kasutust, säilitades samal ajal olulise teabe
- konteksti järkjärguline laadimine vastavalt selle asjakohasusele praeguste vajaduste jaoks
- varasemate suhtluste kokkuvõtmine, säilitades samal ajal olulised otsused ja faktid

## Kontekstiga seotud probleemid ja MCP protokolli ülesehitus

Model Context Protocol (MCP) loodi, arvestades konteksti haldamise ainulaadseid probleeme. Nende probleemide mõistmine aitab selgitada MCP protokolli ülesehituse põhiaspekte:


### Probleem 1: kontekstiakna piirangud
Enamikul tehisintellektimudelitel on kindla suurusega kontekstiaknad, mis piiravad korraga töödeldava teabe hulka.

**MCP lahendus:** 
- Protokoll toetab struktureeritud, ressursipõhist konteksti, millele saab tõhusalt viidata
- Ressursse saab lehekülgede kaupa esitada ja järk-järgult laadida

### Probleem 2: asjakohasuse kindlakstegemine
Raske on kindlaks teha, milline teave on konteksti lisamiseks kõige asjakohasem.

**MCP lahendus:**
- Paindlikud tööriistad võimaldavad teavet vajaduse järgi dünaamiliselt hankida
- Struktureeritud viibad võimaldavad konteksti järjepidevalt korraldada

### Probleem 3: konteksti püsimine
Suhtluste vahelise oleku haldamine nõuab konteksti hoolikat jälgimist.

**MCP lahendus:**
- Protokolliseanssi ega vestlusajalugu ei säilitata vaikimisi
- Rakenduse selgesõnaline olek edastatakse argumentidena või autoriseeritud tunnustena
- Salvestatud tunnuse lahendamisel kontrollitakse õigusi uuesti ning rakendatakse aegumist ja tühistamist

### Probleem 4: mitmemoodiline kontekst
Eri tüüpi andmed (tekst, pildid, struktureeritud andmed) vajavad erinevat käsitlemist.

**MCP lahendus:**
- Protokolli ülesehitus toetab eri sisutüüpe
- Mitmemoodilise teabe standardiseeritud esitus

### Probleem 5: turvalisus ja privaatsus
Kontekst sisaldab sageli tundlikku teavet, mida tuleb kaitsta.

**MCP lahendus:**
- Kliendi ja serveri vastutusalade selged piirid
- Andmete avalikustamise minimeerimiseks kohapealsed töötlemisvõimalused

Nende probleemide ja MCP pakutavate lahenduste mõistmine loob aluse konteksti kujundamise keerukamate võtete uurimiseks.

## Esile kerkivad konteksti kujundamise lähenemisviisid

Konteksti kujundamise valdkonna arenedes kerkib esile mitu paljulubavat lähenemisviisi. Need kajastavad praeguseid mõtteviise, mitte väljakujunenud parimaid tavasid, ning tõenäoliselt arenevad need edasi, kui MCP teostuste kohta rohkem kogemusi saame.

### 1. Ühelõimeline järjestikune töötlemine

Erinevalt mitme agendiga arhitektuuridest, kus kontekst jagatakse osadeks, leiavad mõned praktikud, et ühelõimeline järjestikune töötlemine annab järjepidevamaid tulemusi. See on kooskõlas ühtse konteksti säilitamise põhimõttega.
Järgmisel diagrammil liigub ülesanne läbi kolme järjestikuse töötlemis-
etapi, enne kui tulemus saadakse.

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

Järjestikuse töötlemise korral saab iga etapp eelmise etapi tulemused. Kas see
on paralleelsest töötlemisest usaldusväärsem või tõhusam, sõltub ülesandest;
võrdle mõlemat lähenemist sama hindamiskogumiga.

### 2. Konteksti tükeldamine ja tähtsuse järjekorda seadmine

Suurte kontekstide jagamine hallatavateks osadeks ja kõige olulisema eelistamine.

Alusta töötava [kontekstiserveriga](../../../../05-AdvancedTopics/samples/advanced_server.py) ja
[kliendiga](../../../../05-AdvancedTopics/samples/advanced_client.py). Server pakub lubatud loendisse kantud
kataloogi ja dokumendi ressursimalli; klient valib dokumendi ning
edastab tööriistakutsete vahel selgesõnalise tunnuse. Testandmestik ei rakenda tükeldamist, järjestamist ega genereerimist.

Suurema korpuse puhul anna dokumentidele enne järjestamist kasutusõigus, jaga need
piiratud suurusega tükkideks, järjestada need päringu järgi ning säilita valitud konteksti
koostamisel allikate tunnused. Mõõda tagasikutsumist ja tokenite kasutust kindla
hindamiskogumiga. See on rakenduse teabeotsingu loogika, mitte MCP
võimekus. Jaga ainult asjakohast ja autoriseeritud konteksti, mitte kõiki saadaolevaid
dokumente.

Käivita näide käsuga `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Testandmestik kasutab avalikke kohalikke dokumente; see ei päringusta reaalajas teabeotsingu
indeksit ega hinda mudeli väljundit. Nende eraldi hindamiseks seadista
pakkujad ja võrdle tulemusi hindamisandmestikuga.

Kontrolli väljundist kataloogi kirjeid `security` ja `weather`, seejärel
valitud ilmadokumenti ning algajale mõeldud lühiülevaadet. Konteksti tunnus
viitab serveris hoitavale olekule; see pole mandaat ega protokolliseanss.
Kui klient ei saa importida `mcp`, aktiveeri keskkond
[mooduli seadistusjuhendi](../README.md#run-and-validate) järgi ja käivita see uuesti.

Proovi vastata: kui küsimus puudutab ilma, millise testandmestiku peaksid
valima ja kas peaksid kogu kataloogi privaatse kontekstina saatma? Vali
`weather` ja saada ainult asjakohast, autoriseeritud teavet. Kataloog on
sünteetiline; selle valimine ei tõesta reaalajas teabeotsingusüsteemi kvaliteeti.

### 3. Konteksti järkjärguline laadimine

Konteksti järkjärguline laadimine vastavalt vajadusele, mitte kogu konteksti korraga.
Järgmisel diagrammil saadab rakendus esmase päringu, server esitab mudelile
küsimuse minimaalse kontekstiga ning lisab vajaduse korral konteksti enne
kasutajale lõpliku vastuse tagastamist.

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

Konteksti järkjärguline laadimine algab minimaalsest kontekstist ja laiendab seda ainult vajaduse korral. See võib lihtsate päringute puhul tokenite kasutust märkimisväärselt vähendada, säilitades samal ajal võimaluse vastata keerukatele küsimustele.

### 4. Konteksti tihendamine ja kokkuvõtete tegemine

Konteksti mahu vähendamine, säilitades samal ajal olulise teabe.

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

Konteksti tihendamisel keskendutakse järgmisele:
- üleliigse teabe eemaldamine
- pika sisu kokkuvõtmine
- oluliste faktide ja üksikasjade eraldamine
- kriitiliste kontekstielementide säilitamine
- tokenite tõhusa kasutuse optimeerimine

See lähenemisviis võib olla eriti kasulik pikkade vestluste hoidmiseks kontekstiakendes või suurte dokumentide tõhusaks töötlemiseks. Mõned praktikud kasutavad vestlusajaloo konteksti tihendamiseks ja kokkuvõtete tegemiseks spetsiaalselt loodud mudeleid.


## Konteksti kujundamise uurimuslikud kaalutlused

Konteksti kujundamise esile kerkivat valdkonda uurides tasub MCP teostustega töötamisel arvestada mitme asjaoluga. Need ei ole ettekirjutavad parimad tavad, vaid pigem uurimisvaldkonnad, mis võivad konkreetse kasutusjuhtumi puhul parandusi anda.

### Mõtle oma konteksti eesmärkidele

Enne keerukate kontekstihalduslahenduste rakendamist sõnasta selgelt, mida soovid saavutada:
- Millist konkreetset teavet mudel edu saavutamiseks vajab?
- Milline teave on hädavajalik ja milline täiendav?
- Millised on jõudluspiirangud (latentsus, tokenipiirangud, kulud)?

### Uuri kihilisi kontekstilähenemisi

Mõned praktikud saavutavad häid tulemusi, korraldades konteksti mõisteliste kihtidena:
- **Põhikiht**: oluline teave, mida mudel alati vajab
- **Olukorrakiht**: praeguse suhtlusega seotud kontekst
- **Tugikiht**: lisateave, millest võib kasu olla
- **Varukiht**: teave, millele pääsetakse ligi ainult vajaduse korral

### Uuri teabeotsingu strateegiaid

Konteksti tõhusus sõltub sageli sellest, kuidas teavet hangitakse:
Manus on arvuline esitus, mida kasutatakse semantilise sarnasuse võrdlemiseks.

- semantiline otsing ja manused mõisteliselt asjakohase teabe leidmiseks
- märksõnapõhine otsing konkreetsete faktide leidmiseks
- hübriidlahendused, mis ühendavad mitu teabeotsingu meetodit
- metaandmete põhjal filtreerimine ulatuse kitsendamiseks kategooriate, kuupäevade või allikate järgi

### Katseta konteksti sidususega

Konteksti struktuur ja voog võivad mõjutada mudeli arusaamist:
- seotud teabe rühmitamine
- järjepideva vormingu ja korralduse kasutamine
- vajaduse korral loogilise või kronoloogilise järjestuse säilitamine
- vastuolulise teabe vältimine

### Kaalu mitme agendiga arhitektuuride kompromisse

Kuigi mitme agendiga arhitektuurid on paljudes tehisintellektiraamistikes populaarsed, kaasnevad nendega konteksti haldamisel märkimisväärsed probleemid:
- konteksti killustumine võib agentide vahel põhjustada ebajärjekindlaid otsuseid
- paralleelne töötlemine võib tekitada konflikte, mida on raske lahendada
- agentidevahelise suhtluse lisakulu võib jõudluse kasvu tasakaalustada
- sidususe säilitamiseks on vaja keerukat olekuhaldust

Paljudel juhtudel võib põhjaliku kontekstihaldusega ühe agendi lähenemine anda usaldusväärsemaid tulemusi kui mitu eriotstarbelist, killustatud kontekstiga agenti.

### Tööta välja hindamismeetodid

Konteksti kujundamise aja jooksul täiustamiseks mõtle, kuidas edu mõõta:
- A/B-testimine/eri kontekstistruktuuride võrdlemiseks
- tokenite kasutuse ja vastamisaegade jälgimine
- kasutajate rahulolu ja ülesannete täitmise määra jälgimine
- analüüs, millal ja miks kontekstistrateegiad ebaõnnestuvad

Need kaalutlused tähistavad aktiivseid uurimisvaldkondi konteksti kujundamises. Valdkonna küpsedes kujunevad tõenäoliselt välja selgemad mustrid ja tavad.

## Konteksti tõhususe mõõtmine: arenev raamistik

Kuna konteksti kujundamine on esile kerkiv mõiste, hakkavad praktikud uurima, kuidas selle tõhusust mõõta. Väljakujunenud raamistikku veel pole, kuid kaalutakse mitmesuguseid mõõdikuid, mis võiksid edasist tööd suunata.

### Võimalikud mõõtmed


#### 1. Sisendi tõhususe kaalutlused

- **Konteksti ja vastuse suhe**: Kui palju konteksti on vaja vastuse suurusega võrreldes?
- **Tokenite kasutus**: Kui suur osa antud konteksti tokenitest mõjutab vastust?
- **Konteksti vähendamine**: Kui tõhusalt saab toorinfot tihendada?

#### 2. Jõudlusega seotud kaalutlused

- **Latentsuse mõju**: Kuidas mõjutab konteksti haldamine vastamisaega?
- **Tokenite säästlik kasutus**: Kas optimeerime tokenite kasutamist tõhusalt?
- **Otsingu täpsus**: Kui asjakohane on hangitud teave?
- **Ressursside kasutus**: Milliseid arvutusressursse on vaja?

#### 3. Kvaliteediga seotud kaalutlused

- **Vastuse asjakohasus**: Kui hästi vastab vastus päringule?
- **Faktiline täpsus**: Kas konteksti haldamine parandab faktitäpsust?
- **Järjepidevus**: Kas vastused on sarnaste päringute korral järjepidevad?
- **Hallutsinatsioonide määr**: Kas parem kontekst vähendab mudeli hallutsinatsioone?

#### 4. Kasutajakogemusega seotud kaalutlused

- **Täpsustuste küsimise määr**: Kui sageli vajavad kasutajad täpsustusi?
- **Ülesande täitmine**: Kas kasutajad saavutavad oma eesmärgid edukalt?
- **Rahulolu näitajad**: Kuidas kasutajad oma kogemust hindavad?

### Uurimuslikud mõõtmisviisid

MCP teostustes konteksti kujundamisega katsetades kaalu järgmisi uurimuslikke lähenemisviise:

1. **Võrdlus lähtealusega**: Loo lähtealus lihtsate kontekstipõhiste lähenemisviisidega, enne kui katsetad keerukamaid meetodeid

2. **Järkjärgulised muudatused**: Muuda korraga üht konteksti haldamise aspekti, et selle mõju eristada

3. **Kasutajakeskne hindamine**: Ühenda kvantitatiivsed mõõdikud kasutajate kvalitatiivse tagasisidega

4. **Tõrgete analüüs**: Uuri juhtumeid, kus kontekstistrateegiad ebaõnnestuvad, et mõista, mida saaks parandada

5. **Mitmemõõtmeline hindamine**: Arvesta tõhususe, kvaliteedi ja kasutajakogemuse vaheliste kompromissidega

Selline katsetav ja mitmetahuline mõõtmisviis sobib konteksti kujundamise alles kujuneva olemusega.

## Lõppmõtted

Konteksti kujundamine on kujunemisjärgus uurimisvaldkond, mis võib osutuda tõhusate MCP-rakenduste jaoks keskseks. Mõeldes hoolikalt läbi, kuidas teave sinu süsteemis liigub, saad luua tehisintellektil põhinevaid kasutuskogemusi, mis on tõhusamad, täpsemad ja kasutajatele väärtuslikumad.

Selles moodulis kirjeldatud tehnikad ja lähenemisviisid kajastavad selle valdkonna varajasi ideid, mitte väljakujunenud tavasid. Tehisintellekti võimekuse arenedes ja meie arusaamise süvenedes võib konteksti kujundamisest kujuneda selgemalt määratletud distsipliin. Praegu näib kõige tulemuslikum lähenemisviis olevat katsetamine koos hoolika mõõtmisega.

## Võimalikud tulevikusuunad

Konteksti kujundamise valdkond on alles algusjärgus, kuid esile on kerkimas mitu paljutõotavat suunda:

- Konteksti kujundamise põhimõtted võivad märkimisväärselt mõjutada mudeli jõudlust, tõhusust, kasutajakogemust ja töökindlust
- Ühe lõimega lähenemisviisid koos põhjaliku konteksti haldamisega võivad paljude kasutusjuhtude puhul mitme agendiga arhitektuuridest paremini toimida
- Spetsiaalsed konteksti tihendamise mudelid võivad saada tehisintellekti töövoogude standardkomponentideks
- Pinge konteksti täielikkuse ja tokenipiirangute vahel suunab tõenäoliselt konteksti käsitlemise uuendusi
- Kui mudelid saavad tõhusas, inimesesarnases suhtluses võimekamaks, võib tõeline mitme agendi koostöö muutuda teostatavamaks
- MCP teostused võivad areneda nii, et standardiseerivad praeguste katsetuste käigus esile kerkivaid konteksti haldamise mustreid

Järgmine diagramm illustreerib tsüklit: uurimine viib esilekerkivate
mustriteni, valideerimine väljakujunenud tavadeni, rakendamine uute väljakutseteni
ja innovatsioon tagasi uurimiseni.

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

## Ressursid

### Ametlikud MCP ressursid
- [Model Context Protocoli veebisait](https://modelcontextprotocol.io/)
- [Model Context Protocoli spetsifikatsioon](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [MCP dokumentatsioon](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [MCP Pythoni SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP TypeScripti SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - MCP serverite visuaalse testimise tööriist

### Artiklid konteksti kujundamisest
- [Ära loo mitut agenti: konteksti kujundamise põhimõtted](https://cognition.ai/blog/dont-build-multi-agents) - Walden Yani mõtted konteksti kujundamise põhimõtetest
- [Praktiline juhend agentide loomiseks](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - OpenAI juhend tõhusate agentide kujundamiseks
- [Tõhusate agentide loomine](https://www.anthropic.com/engineering/building-effective-agents) - Anthropic lähenemisviis agentide arendamisele

### Seotud uurimistööd
- [Dünaamiline otsingu abil täiendamine suurte keelemudelite jaoks](https://arxiv.org/abs/2310.01487) - Uurimus dünaamiliste otsingumeetodite kohta
- [Kadunud keskel: kuidas keelemudelid pikki kontekste kasutavad](https://arxiv.org/abs/2307.03172) - Oluline uurimistöö konteksti töötlemise mustrite kohta
- [Hierarhiline tekstiga juhitud pildigenereerimine CLIP-i latentruumidega](https://arxiv.org/abs/2204.06125) - DALL-E 2 artikkel, mis sisaldab mõtteid konteksti struktureerimise kohta
- [Konteksti rolli uurimine suurte keelemudelite arhitektuurides](https://aclanthology.org/2023.findings-emnlp.124/) - Hiljutised uurimistööd konteksti käsitlemise kohta
- [Mitme agendi koostöö: ülevaade](https://arxiv.org/abs/2304.03442) - Uurimistöö mitme agendiga süsteemide ja nende probleemide kohta

### Lisamaterjalid
- [Vestlusajaloo ja kontekstiakende haldamine](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: dünaamiline kogukondade valik](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Semantic Kerneli dokumentatsioon](https://github.com/microsoft/semantic-kernel)
- [Microsoft Foundry Toolkit Visual Studio Code'i jaoks](https://github.com/microsoft/foundry-dev-tools)

## Mis edasi? 

**Eelmine:** [Foundry agendi integreerimine](../mcp-foundry-agent-integration/README.md) ·
**Järgmine:** [MCP kohandatud transport](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->