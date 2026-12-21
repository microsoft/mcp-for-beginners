# Inžinierstvo kontextu v ekosystéme MCP

Táto lekcia vychádza zo špecifikácie [špecifikácie MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Spustiteľné príklady kontextu používajú Python **3.13.17** a oficiálnu
`mcp` SDK **2.3.0**, uzamknutú vo verzii uvedenej v [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fáza 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez prípravy prostredia, sťahovania
a zriaďovania cloudových služieb. Dokončite [modul 09](../../09-CaseStudy/README.md)
a lekciu o [explicitnom kontexte](../mcp-root-contexts/README.md).
Tokenizácia rozdeľuje text na jednotky, ktoré model spracúva; tokeny nie vždy
zodpovedajú jednotlivým slovám.

MCP neuchováva konverzáciu implicitne ani neinicializuje reláciu protokolu.
Vybratý kontext odovzdajte v argumentoch nástrojov alebo URI zdrojov a používajte autorizované
identifikátory vytvorené serverom na uchovávanie stavu aplikácie medzi volaniami. Lekcia o
[explicitnom kontexte](../mcp-root-contexts/README.md) predstavuje alternatívy
k zastaranej funkcii Roots. Prevádzkové záznamy zapisujte do stderr alebo používajte
OpenTelemetry, nie zastaranú funkciu protokolu Logging.

## Prehľad

Inžinierstvo kontextu je rozvíjajúci sa koncept v oblasti umelej inteligencie, ktorý skúma, ako sa informácie štruktúrujú, poskytujú a spravujú počas interakcií medzi klientmi a službami umelej inteligencie. S vývojom ekosystému protokolu Model Context Protocol (MCP) rastie aj dôležitosť účinnej správy kontextu. Tento modul predstavuje koncept inžinierstva kontextu a skúma jeho možné využitie v implementáciách MCP.

## Ciele vzdelávania

Na konci tohto modulu budete vedieť:

- porozumieť rozvíjajúcemu sa konceptu inžinierstva kontextu a jeho možnej úlohe v aplikáciách MCP
- identifikovať kľúčové výzvy pri správe kontextu, ktorými sa zaoberá návrh protokolu MCP
- preskúmať techniky zlepšovania výkonu modelu prostredníctvom kvalitnejšej práce s kontextom
- zvážiť prístupy k meraniu a hodnoteniu účinnosti kontextu
- uplatniť tieto rozvíjajúce sa koncepty na zlepšenie skúseností s umelou inteligenciou prostredníctvom rámca MCP

## Úvod do inžinierstva kontextu

Inžinierstvo kontextu je rozvíjajúci sa koncept zameraný na zámerný návrh a správu toku informácií medzi používateľmi, aplikáciami a modelmi umelej inteligencie. Na rozdiel od zavedených oblastí, ako je tvorba promptov, inžinierstvo kontextu ešte stále definujú odborníci, ktorí sa snažia riešiť osobitné výzvy spojené s poskytovaním správnych informácií modelom umelej inteligencie v správnom čase.

S vývojom veľkých jazykových modelov (LLM) sa čoraz viac ukazuje dôležitosť kontextu. Kvalita, relevantnosť a štruktúra poskytnutého kontextu priamo ovplyvňujú výstupy modelu. Inžinierstvo kontextu skúma tento vzťah a usiluje sa vytvárať zásady účinnej správy kontextu.

> „Modely v roku 2025 sú mimoriadne inteligentné. Ani ten najmúdrejší človek však nedokáže svoju prácu robiť efektívne bez kontextu toho, čo sa od neho žiada... ‚Inžinierstvo kontextu‘ je ďalšou úrovňou tvorby promptov. Ide o to, aby sa to robilo automaticky v dynamickom systéme.“ — Walden Yan, Cognition AI

Inžinierstvo kontextu môže zahŕňať:

1. **Výber kontextu**: Určenie, ktoré informácie sú relevantné pre danú úlohu
2. **Štruktúrovanie kontextu**: Usporiadanie informácií tak, aby im model čo najlepšie porozumel
3. **Poskytovanie kontextu**: Optimalizácia spôsobu a času odosielania informácií modelom
4. **Správa kontextu**: Spravovanie stavu kontextu a jeho vývoja v čase
5. **Hodnotenie kontextu**: Meranie a zlepšovanie účinnosti kontextu

Tieto oblasti sú obzvlášť dôležité pre ekosystém MCP, ktorý poskytuje štandardizovaný spôsob, ako môžu aplikácie poskytovať kontext LLM.


## Pohľad na cestu kontextu

Jedným zo spôsobov, ako si predstaviť inžinierstvo kontextu, je sledovať cestu informácií systémom MCP:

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

### Kľúčové fázy cesty kontextu:

1. **Vstup používateľa**: Pôvodné informácie od používateľa (text, obrázky, dokumenty)
2. **Zostavenie kontextu**: Spojenie vstupu používateľa so systémovým kontextom, históriou konverzácie a ďalšími získanými informáciami
3. **Spracovanie modelom**: Model umelej inteligencie spracuje zostavený kontext
4. **Vytvorenie odpovede**: Model vytvorí výstupy na základe poskytnutého kontextu
5. **Správa stavu**: Systém aktualizuje svoj interný stav na základe interakcie

Tento pohľad poukazuje na dynamickú povahu kontextu v systémoch umelej inteligencie a nastoľuje dôležité otázky o tom, ako čo najlepšie spravovať informácie v jednotlivých fázach.

## Rozvíjajúce sa zásady inžinierstva kontextu

S formovaním oblasti inžinierstva kontextu sa začínajú objavovať prvé zásady, ktoré vychádzajú zo skúseností odborníkov. Tieto zásady môžu pomôcť pri rozhodovaní o implementácii MCP:

### Zásada 1: Zdieľajte relevantný a autorizovaný kontext

Zachovajte dôkazy potrebné na rozhodnutie konzistentné medzi komponentmi, ktoré sú
oprávnené toto rozhodnutie urobiť. Nezdieľajte celé histórie, prihlasovacie údaje
ani súkromné dokumenty len preto, aby ste predišli roztriešteniu. Vyberte relevantné dôkazy,
zachovajte ich pôvod a vynucujte oprávnenia každého príjemcu.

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

V aplikáciách MCP odovzdávajte explicitné súbory dôkazov naprieč autorizovanými
hranicami. Konzistentnosť neprevažuje nad princípom najnižších oprávnení.

### Zásada 2: Uvedomte si, že činnosti zahŕňajú implicitné rozhodnutia

Každá činnosť modelu zahŕňa implicitné rozhodnutia o interpretácii kontextu. Keď rôzne komponenty pracujú s odlišným kontextom, tieto implicitné rozhodnutia si môžu odporovať a viesť k nekonzistentným výsledkom.

Táto zásada má pre aplikácie MCP dôležité dôsledky:
- Pri zložitých úlohách uprednostnite lineárne spracovanie pred paralelným vykonávaním s roztriešteným kontextom
- Každému rozhodovaciemu bodu poskytnite relevantné informácie, ktoré smie čítať
- Zachovajte predchádzajúce rozhodnutia a identifikátory zdrojov bez odovzdávania tajných údajov

### Zásada 3: Vyvažujte hĺbku kontextu a obmedzenia kontextového okna

S predlžovaním konverzácií a procesov sa kontextové okná napokon zaplnia. Účinné inžinierstvo kontextu skúma spôsoby, ako zvládnuť napätie medzi komplexným kontextom a technickými obmedzeniami.

Medzi skúmané možné prístupy patria:
- Kompresia kontextu, ktorá zachová podstatné informácie a zároveň zníži počet tokenov
- Postupné načítavanie kontextu podľa toho, ako súvisí s aktuálnymi potrebami
- Zhrnutie predchádzajúcich interakcií pri zachovaní kľúčových rozhodnutí a faktov

## Výzvy pri práci s kontextom a návrh protokolu MCP

Protokol Model Context Protocol (MCP) bol navrhnutý s ohľadom na osobitné výzvy správy kontextu. Ich pochopenie objasňuje kľúčové aspekty návrhu protokolu MCP:


### Výzva 1: Obmedzenia kontextového okna
Väčšina modelov umelej inteligencie má pevnú veľkosť kontextového okna, čo obmedzuje množstvo informácií, ktoré dokážu naraz spracovať.

**Reakcia návrhu MCP:** 
- Protokol podporuje štruktúrovaný kontext založený na zdrojoch, na ktorý možno efektívne odkazovať
- Zdroje možno rozdeliť na stránky a načítavať postupne

### Výzva 2: Určenie relevantnosti
Je ťažké určiť, ktoré informácie sú najrelevantnejšie na zahrnutie do kontextu.

**Reakcia návrhu MCP:**
- Flexibilné nástroje umožňujú dynamické získavanie informácií podľa potreby
- Štruktúrované prompty umožňujú konzistentné usporiadanie kontextu

### Výzva 3: Zachovanie kontextu
Správa stavu medzi interakciami si vyžaduje dôsledné sledovanie kontextu.

**Reakcia návrhu MCP:**
- Žiadna implicitná relácia protokolu ani história konverzácie
- Explicitný stav aplikácie odovzdávaný ako argumenty alebo autorizované identifikátory
- Opätovné overenie oprávnení, vypršanie platnosti a odvolanie pri rozpoznávaní uloženého identifikátora

### Výzva 4: Multimodálny kontext
Rôzne typy údajov (text, obrázky, štruktúrované údaje) si vyžadujú odlišné spracovanie.

**Reakcia návrhu MCP:**
- Návrh protokolu podporuje rôzne typy obsahu
- Štandardizované znázornenie multimodálnych informácií

### Výzva 5: Bezpečnosť a súkromie
Kontext často obsahuje citlivé informácie, ktoré treba chrániť.

**Reakcia návrhu MCP:**
- Jasné hranice medzi zodpovednosťami klienta a servera
- Možnosti lokálneho spracovania na minimalizáciu odhalenia údajov

Pochopenie týchto výziev a spôsobov, akými sa nimi MCP zaoberá, tvorí základ pre skúmanie pokročilejších techník inžinierstva kontextu.

## Rozvíjajúce sa prístupy k inžinierstvu kontextu

S rozvojom oblasti inžinierstva kontextu sa objavuje niekoľko sľubných prístupov. Odrážajú súčasné poznatky, nie zavedené osvedčené postupy, a pravdepodobne sa budú meniť s tým, ako získame viac skúseností s implementáciami MCP.

### 1. Jednovláknové lineárne spracovanie

Niektorí odborníci zisťujú, že jednovláknové lineárne spracovanie prináša konzistentnejšie výsledky než architektúry s viacerými agentmi, ktoré rozdeľujú kontext. Tento prístup zodpovedá zásade zachovania jednotného kontextu.
Nasledujúci diagram znázorňuje úlohu, ktorá prechádza tromi po sebe nasledujúcimi fázami spracovania
a potom vytvorí výsledok.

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

Pri lineárnom spracovaní dostane každý krok výsledky predchádzajúceho kroku. To, či
je spoľahlivejšie alebo efektívnejšie než paralelné spracovanie, závisí od úlohy;
porovnajte oba prístupy s použitím rovnakej vyhodnocovacej množiny.

### 2. Delenie kontextu na časti a určovanie priorít

Rozdeľovanie rozsiahleho kontextu na zvládnuteľné časti a určovanie toho najdôležitejšieho.

Začnite spustiteľným [kontextovým serverom](../../../../05-AdvancedTopics/samples/advanced_server.py) a
[klientom](../../../../05-AdvancedTopics/samples/advanced_client.py). Server sprístupňuje zoznam povolených položiek
a šablónu zdroja dokumentu; klient vyberie dokument a
odovzdáva explicitný identifikátor medzi volaniami nástrojov. Ukážková implementácia neobsahuje delenie na časti, hodnotenie ani generovanie.

Pri väčšej zbierke dokumentov autorizujte dokumenty pred hodnotením, rozdeľte ich na
časti s obmedzenou veľkosťou, zoraďte ich podľa dopytu a pri
zostavovaní vybraného kontextu zachovajte identifikátory zdrojov. Zmerajte úplnosť vyhľadávania a počet tokenov na pevnej
vyhodnocovacej množine. Ide o logiku získavania informácií v aplikácii, nie o
funkciu MCP. Zdieľajte iba relevantný a autorizovaný kontext, nie každý dostupný
dokument.

V `05-AdvancedTopics`spustite príklad:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Ukážková implementácia používa verejné lokálne dokumenty; nevyhľadáva v živom indexe
ani nevyhodnocuje výstup modelu. Ak ich chcete posúdiť samostatne, nakonfigurujte
poskytovateľov a porovnajte výsledky s vyhodnocovacou množinou údajov.

Skontrolujte, či výstup obsahuje položky katalógu `security` a `weather`a potom
vybraný dokument o počasí a stručný prehľad pre začiatočníkov. Identifikátor kontextu
odkazuje na stav uložený na serveri; nejde o poverenie ani reláciu protokolu.
Ak klient nedokáže importovať `mcp`, aktivujte prostredie z časti
[nastavenie modulu](../README.md#run-and-validate) a spustite ho znova.

Skúste si overiť: ak sa otázka týka počasia, ktorú ukážkovú položku by ste
mali vybrať a mali by ste odoslať celý katalóg ako súkromný kontext? Vyberte
`weather` a odošlite iba relevantné a autorizované informácie. Katalóg je
syntetický; jeho výber nedokazuje kvalitu živého systému na získavanie informácií.

### 3. Postupné načítavanie kontextu

Načítavanie kontextu postupne podľa potreby namiesto jeho načítania naraz.
V nasledujúcom diagrame aplikácia odošle úvodnú požiadavku, server položí modelu otázku s minimálnym kontextom a v prípade potreby pridá ďalší kontext
predtým, ako používateľovi vráti
konečnú odpoveď.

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

Postupné načítavanie kontextu začína s minimálnym kontextom a rozširuje ho len v prípade potreby. Pri jednoduchých otázkach tak možno výrazne znížiť počet tokenov a zároveň zachovať možnosť riešiť zložité otázky.

### 4. Kompresia a sumarizácia kontextu

Zmenšovanie kontextu pri zachovaní podstatných informácií.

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

Kompresia kontextu sa zameriava na:
- odstraňovanie nadbytočných informácií
- sumarizáciu rozsiahleho obsahu
- získavanie kľúčových faktov a podrobností
- zachovanie kritických prvkov kontextu
- optimalizáciu efektívneho využitia tokenov

Tento prístup môže byť obzvlášť užitočný pri udržiavaní dlhých konverzácií v rámci kontextových okien alebo pri efektívnom spracovaní rozsiahlych dokumentov. Niektorí odborníci používajú špecializované modely určené priamo na kompresiu kontextu a sumarizáciu histórie konverzácie.


## Úvahy o skúmaní inžinierstva kontextu

Pri skúmaní rozvíjajúcej sa oblasti inžinierstva kontextu sa pri práci s implementáciami MCP oplatí zvážiť niekoľko vecí. Nejde o záväzné osvedčené postupy, ale skôr o oblasti, ktorých skúmanie môže priniesť zlepšenia vo vašom konkrétnom prípade použitia.

### Zvážte ciele práce s kontextom

Pred zavedením zložitých riešení na správu kontextu si jasne určite, čo chcete dosiahnuť:
- Aké konkrétne informácie model potrebuje, aby dosiahol úspech?
- Ktoré informácie sú nevyhnutné a ktoré len doplnkové?
- Aké sú vaše výkonové obmedzenia (latencia, limity tokenov, náklady)?

### Skúmajte vrstvené prístupy ku kontextu

Niektorí odborníci dosahujú dobré výsledky s kontextom usporiadaným do pojmových vrstiev:
- **Základná vrstva**: Základné informácie, ktoré model vždy potrebuje
- **Situačná vrstva**: Kontext špecifický pre aktuálnu interakciu
- **Podporná vrstva**: Ďalšie informácie, ktoré môžu byť užitočné
- **Záložná vrstva**: Informácie, ku ktorým sa pristupuje iba v prípade potreby

### Skúmajte stratégie získavania informácií

Účinnosť kontextu často závisí od spôsobu získavania informácií:
Vektorová reprezentácia je číselné znázornenie, ktoré sa používa na porovnávanie sémantickej podobnosti.

- sémantické vyhľadávanie a vektorové reprezentácie na vyhľadávanie pojmovo relevantných informácií
- vyhľadávanie podľa kľúčových slov na získavanie konkrétnych faktických údajov
- hybridné prístupy kombinujúce viacero metód vyhľadávania
- filtrovanie metadát na zúženie rozsahu podľa kategórií, dátumov alebo zdrojov

### Experimentujte so súdržnosťou kontextu

Štruktúra a tok kontextu môžu ovplyvniť, ako mu model porozumie:
- zoskupovanie súvisiacich informácií
- používanie konzistentného formátovania a usporiadania
- zachovávanie logického alebo chronologického poradia, ak je to vhodné
- vyhýbanie sa protichodným informáciám

### Zvážte kompromisy architektúr s viacerými agentmi

Hoci sú architektúry s viacerými agentmi obľúbené v mnohých rámcoch umelej inteligencie, prinášajú značné výzvy pri správe kontextu:
- Roztrieštenie kontextu môže viesť k nekonzistentným rozhodnutiam jednotlivých agentov
- Paralelné spracovanie môže spôsobiť konflikty, ktoré sa ťažko zosúlaďujú
- Komunikačná réžia medzi agentmi môže vyvážiť prínosy vyššieho výkonu
- Na zachovanie súdržnosti je potrebná zložitá správa stavu

V mnohých prípadoch môže prístup s jedným agentom a komplexnou správou kontextu priniesť spoľahlivejšie výsledky než použitie viacerých špecializovaných agentov s roztriešteným kontextom.

### Vypracujte metódy hodnotenia

Ak chcete postupne zlepšovať inžinierstvo kontextu, zvážte, ako budete merať úspech:
- A/B/testovanie rôznych štruktúr kontextu
- sledovanie počtu tokenov a času odozvy
- sledovanie spokojnosti používateľov a miery dokončenia úloh
- analýza toho, kedy a prečo stratégie práce s kontextom zlyhávajú

Tieto úvahy predstavujú aktívne oblasti skúmania inžinierstva kontextu. S dozrievaním tejto oblasti sa pravdepodobne objavia jednoznačnejšie vzorce a postupy.

## Meranie účinnosti kontextu: vyvíjajúci sa rámec

Keďže sa inžinierstvo kontextu formuje ako koncept, odborníci začínajú skúmať, ako by sa dala merať jeho účinnosť. Zatiaľ neexistuje zavedený rámec, no zvažujú sa rôzne metriky, ktoré by mohli usmerniť budúcu prácu.

### Možné oblasti merania


#### 1. Úvahy o efektívnosti vstupu

- **Pomer kontextu k odpovedi**: Koľko kontextu je potrebné vzhľadom na dĺžku odpovede?
- **Využitie tokenov**: Aké percento tokenov poskytnutého kontextu ovplyvňuje odpoveď?
- **Redukcia kontextu**: Ako účinne možno komprimovať nespracované informácie?

#### 2. Aspekty výkonu

- **Vplyv na latenciu**: Ako správa kontextu ovplyvňuje čas odozvy?
- **Úspora tokenov**: Optimalizujeme využitie tokenov účinne?
- **Presnosť vyhľadávania**: Nakoľko sú získané informácie relevantné?
- **Využitie zdrojov**: Aké výpočtové zdroje sú potrebné?

#### 3. Aspekty kvality

- **Relevantnosť odpovede**: Nakoľko odpoveď reaguje na dopyt?
- **Faktická presnosť**: Zlepšuje správa kontextu faktickú správnosť?
- **Konzistentnosť**: Sú odpovede konzistentné pri podobných dopytoch?
- **Miera halucinácií**: Znižuje lepší kontext počet halucinácií modelu?

#### 4. Aspekty používateľskej skúsenosti

- **Miera doplňujúcich otázok**: Ako často používatelia potrebujú vysvetlenie?
- **Dokončenie úlohy**: Dosahujú používatelia úspešne svoje ciele?
- **Ukazovatele spokojnosti**: Ako používatelia hodnotia svoju skúsenosť?

### Prieskumné prístupy k meraniu

Pri experimentovaní s kontextovým inžinierstvom v implementáciách MCP zvážte tieto prieskumné prístupy:

1. **Porovnanie so základným stavom**: Pred testovaním pokročilejších metód stanovte základný stav pomocou jednoduchých prístupov ku kontextu

2. **Postupné zmeny**: Meňte vždy iba jeden aspekt správy kontextu, aby ste mohli oddeliť jeho účinky

3. **Hodnotenie zamerané na používateľa**: Kombinujte kvantitatívne metriky s kvalitatívnou spätnou väzbou od používateľov

4. **Analýza zlyhaní**: Preskúmajte prípady, v ktorých stratégie práce s kontextom zlyhávajú, aby ste zistili možné zlepšenia

5. **Viacrozmerné hodnotenie**: Zohľadnite kompromisy medzi efektívnosťou, kvalitou a používateľskou skúsenosťou

Tento experimentálny, viacstranný prístup k meraniu zodpovedá vznikajúcej povahe kontextového inžinierstva.

## Záverečné myšlienky

Kontextové inžinierstvo je rozvíjajúcou sa oblasťou skúmania, ktorá sa môže ukázať ako kľúčová pre efektívne aplikácie MCP. Premysleným zvážením toho, ako informácie prúdia vaším systémom, môžete vytvárať zážitky s AI, ktoré sú pre používateľov efektívnejšie, presnejšie a užitočnejšie.

Techniky a prístupy opísané v tomto module predstavujú počiatočné úvahy v tejto oblasti, nie ustálené postupy. Kontextové inžinierstvo sa môže vyvinúť na lepšie definovanú disciplínu s tým, ako sa budú rozvíjať schopnosti AI a prehlbovať naše poznatky. Zatiaľ sa ako najproduktívnejší prístup javí experimentovanie spojené s dôkladným meraním.

## Možné budúce smery

Oblasť kontextového inžinierstva je stále v počiatočnom štádiu, no objavuje sa niekoľko sľubných smerov:

- Princípy kontextového inžinierstva môžu výrazne ovplyvniť výkon modelu, efektívnosť, používateľskú skúsenosť a spoľahlivosť
- Prístupy s jedným vláknom a komplexnou správou kontextu môžu v mnohých prípadoch použitia prekonať architektúry s viacerými agentmi
- Špecializované modely na kompresiu kontextu sa môžu stať štandardnou súčasťou kanálov spracovania AI
- Napätie medzi úplnosťou kontextu a obmedzeniami počtu tokenov bude pravdepodobne hnacou silou inovácií v práci s kontextom
- Keď budú modely schopnejšie efektívne komunikovať spôsobom podobným ľuďom, skutočná spolupráca viacerých agentov sa môže stať uskutočniteľnejšou
- Implementácie MCP sa môžu vyvíjať smerom k štandardizácii vzorcov správy kontextu, ktoré vyplynú zo súčasného experimentovania

Nasledujúci diagram znázorňuje cyklus: skúmanie vedie k vznikajúcim
vz. orcom, ich overenie k ustáleným postupom a uplatnenie k novým výzvam
a inovácie späť k skúmaniu.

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

## Zdroje

### Oficiálne zdroje MCP
- [Webová stránka Model Context Protocol](https://modelcontextprotocol.io/)
- [Špecifikácia Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [Dokumentácia MCP](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Vizuálny nástroj na testovanie serverov MCP

### Články o kontextovom inžinierstve
- [Nestavajte systémy s viacerými agentmi: princípy kontextového inžinierstva](https://cognition.ai/blog/dont-build-multi-agents) - Postrehy Waldana Yana o princípoch kontextového inžinierstva
- [Praktická príručka na tvorbu agentov](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - Príručka OpenAI o efektívnom návrhu agentov
- [Tvorba efektívnych agentov](https://www.anthropic.com/engineering/building-effective-agents) - Prístup spoločnosti Anthropic k vývoju agentov

### Súvisiaci výskum
- [Dynamické rozšírenie získavania informácií pre veľké jazykové modely](https://arxiv.org/abs/2310.01487) - Výskum dynamických prístupov k získavaniu informácií
- [Stratené uprostred: Ako jazykové modely využívajú dlhé kontexty](https://arxiv.org/abs/2307.03172) - Dôležitý výskum vzorcov spracovania kontextu
- [Hierarchické generovanie obrázkov podmienené textom pomocou latentných reprezentácií CLIP](https://arxiv.org/abs/2204.06125) - Článok o DALL-E 2 s poznatkami o štruktúrovaní kontextu
- [Skúmanie úlohy kontextu v architektúrach veľkých jazykových modelov](https://aclanthology.org/2023.findings-emnlp.124/) - Nedávny výskum práce s kontextom
- [Spolupráca viacerých agentov: prehľad](https://arxiv.org/abs/2304.03442) - Výskum systémov s viacerými agentmi a ich výziev

### Ďalšie zdroje
- [Správa histórie konverzácie a kontextových okien](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: Dynamický výber komunít](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Dokumentácia Semantic Kernel](https://github.com/microsoft/semantic-kernel)
- [Microsoft Foundry Toolkit pre Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Čo ďalej 

**Predchádzajúce:** [Integrácia agenta Foundry](../mcp-foundry-agent-integration/README.md) ·
**Ďalej:** [Vlastný prenos MCP](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->