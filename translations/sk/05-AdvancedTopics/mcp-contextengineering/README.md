# Kontextové inžinierstvo v ekosystéme MCP

Táto lekcia vychádza zo [špecifikácie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Spustiteľné príklady kontextu používajú Python **3.13.17** a oficiálny
`mcp` SDK **2.3.0**, uzamknutý vo verzii v súbore [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fáza 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez času na nastavenie, sťahovanie
a zriaďovanie cloudových zdrojov. Dokončite [Modul 09](../../09-CaseStudy/README.md)
a lekciu o [explicitnom kontexte](../mcp-root-contexts/README.md).
Tokenizácia rozdeľuje text na jednotky, ktoré model spracúva; tokeny nie vždy
zodpovedajú jednotlivým slovám.

MCP implicitne neuchováva konverzáciu ani neinicializuje protokolovú reláciu.
Vybraný kontext odovzdávajte v argumentoch nástrojov alebo URI zdrojov a používajte autorizované
identifikátory spravované serverom pre stav aplikácie zdieľaný medzi volaniami. Lekcia o
[explicitnom kontexte](../mcp-root-contexts/README.md) ukazuje alternatívy
k zastaranému Roots. Prevádzkové záznamy smerujte do stderr alebo
OpenTelemetry, nie do zastaranej protokolovej funkcie Logging.

## Prehľad

Kontextové inžinierstvo je nový pojem v oblasti umelej inteligencie, ktorý skúma, ako sa informácie štruktúrujú, poskytujú a spravujú počas interakcií medzi klientmi a službami umelej inteligencie. S vývojom ekosystému Model Context Protocol (MCP) rastie dôležitosť efektívnej správy kontextu. Tento modul predstavuje pojem kontextového inžinierstva a skúma jeho možné uplatnenie v implementáciách MCP.

## Ciele vzdelávania

Na konci tohto modulu budete vedieť:

- porozumieť novému pojmu kontextového inžinierstva a jeho možnej úlohe v aplikáciách MCP
- identifikovať kľúčové výzvy správy kontextu, ktorými sa zaoberá návrh protokolu MCP
- preskúmať techniky zlepšovania výkonu modelu prostredníctvom lepšej práce s kontextom
- zvážiť spôsoby merania a vyhodnocovania účinnosti kontextu
- uplatniť tieto nové koncepty na zlepšenie používateľských skúseností s umelou inteligenciou prostredníctvom rámca MCP

## Úvod do kontextového inžinierstva

Kontextové inžinierstvo je nová oblasť zameraná na zámerný návrh a správu toku informácií medzi používateľmi, aplikáciami a modelmi umelej inteligencie. Na rozdiel od etablovaných oblastí, ako je prompt engineering, sa kontextové inžinierstvo stále formuje a odborníci hľadajú riešenia jedinečných výziev spojených s poskytovaním správnych informácií modelom umelej inteligencie v správnom čase.

S vývojom veľkých jazykových modelov (LLM) sa čoraz viac ukazuje dôležitosť kontextu. Kvalita, relevantnosť a štruktúra kontextu, ktorý poskytujeme, priamo ovplyvňujú výstupy modelu. Kontextové inžinierstvo skúma tento vzťah a snaží sa vytvoriť zásady efektívnej správy kontextu.

> „Modely, ktoré máme v roku 2025, sú mimoriadne inteligentné. Ani ten najinteligentnejší človek však nebude schopný účinne pracovať bez kontextu toho, čo sa od neho žiada... ‚Kontextové inžinierstvo‘ je ďalšou úrovňou prompt engineeringu. Ide o automatizáciu tohto procesu v dynamickom systéme.“ — Walden Yan, Cognition AI

Kontextové inžinierstvo môže zahŕňať:

1. **Výber kontextu**: Určenie, ktoré informácie sú relevantné pre danú úlohu
2. **Štruktúrovanie kontextu**: Usporiadanie informácií tak, aby model čo najlepšie porozumel
3. **Poskytovanie kontextu**: Optimalizácia spôsobu a načasovania odosielania informácií modelom
4. **Údržba kontextu**: Správa stavu a vývoja kontextu v čase
5. **Vyhodnocovanie kontextu**: Meranie a zlepšovanie účinnosti kontextu

Tieto oblasti sú mimoriadne relevantné pre ekosystém MCP, ktorý aplikáciám poskytuje štandardizovaný spôsob odovzdávania kontextu LLM.


## Pohľad na cestu kontextu

Jedným zo spôsobov, ako znázorniť kontextové inžinierstvo, je sledovať cestu informácií systémom MCP:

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
3. **Spracovanie modelom**: Model umelej inteligencie spracúva zostavený kontext
4. **Generovanie odpovede**: Model vytvára výstupy na základe poskytnutého kontextu
5. **Správa stavu**: Systém aktualizuje svoj interný stav na základe interakcie

Tento pohľad zdôrazňuje dynamickú povahu kontextu v systémoch umelej inteligencie a vyvoláva dôležité otázky o tom, ako najlepšie spravovať informácie v každej fáze.

## Nové zásady kontextového inžinierstva

S formovaním oblasti kontextového inžinierstva sa medzi odborníkmi začínajú objavovať prvé zásady. Tieto zásady môžu pomôcť pri rozhodovaní o implementácii MCP:

### Zásada 1: Zdieľajte relevantný a autorizovaný kontext

Zabezpečte, aby jednotlivé komponenty mali konzistentné podklady potrebné na rozhodnutie a boli
oprávnené toto rozhodnutie prijať. Nezdieľajte celé histórie, prihlasovacie údaje
ani súkromné dokumenty len preto, aby ste predišli fragmentácii. Vyberte relevantné podklady,
zachovajte ich pôvod a uplatňujte oprávnenia každého príjemcu.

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

V aplikáciách MCP odovzdávajte explicitné balíky podkladov medzi autorizovanými
hranicami. Konzistentnosť neprevažuje nad zásadou najmenších oprávnení.

### Zásada 2: Uvedomte si, že každá akcia zahŕňa implicitné rozhodnutia

Každá akcia modelu zahŕňa implicitné rozhodnutia o tom, ako interpretovať kontext. Keď rôzne komponenty pracujú s odlišnými kontextmi, tieto implicitné rozhodnutia môžu byť v rozpore a viesť k nekonzistentným výsledkom.

Táto zásada má pre aplikácie MCP dôležité dôsledky:
- Pri zložitých úlohách uprednostňujte lineárne spracovanie pred paralelným vykonávaním s roztriešteným kontextom
- Každému rozhodovaciemu bodu poskytnite relevantné informácie, ktoré je oprávnený čítať
- Zachovajte predchádzajúce rozhodnutia a identifikátory zdrojov bez odovzdávania tajomstiev

### Zásada 3: Vyvažujte hĺbku kontextu a obmedzenia kontextového okna

Keď sa konverzácie a procesy predlžujú, kontextové okná sa napokon zaplnia. Efektívne kontextové inžinierstvo skúma spôsoby, ako riešiť napätie medzi úplnosťou kontextu a technickými obmedzeniami.

Medzi skúmané možné prístupy patria:
- Kompresia kontextu, ktorá zachová podstatné informácie a zároveň zníži počet tokenov
- Postupné načítavanie kontextu podľa jeho relevantnosti pre aktuálne potreby
- Zhrnutie predchádzajúcich interakcií so zachovaním kľúčových rozhodnutí a faktov

## Výzvy v oblasti kontextu a návrh protokolu MCP

Protokol Model Context (MCP) bol navrhnutý s ohľadom na jedinečné výzvy správy kontextu. Ich pochopenie pomáha vysvetliť kľúčové prvky návrhu protokolu MCP:


### Výzva 1: Obmedzenia kontextového okna
Väčšina modelov umelej inteligencie má pevnú veľkosť kontextového okna, čo obmedzuje množstvo informácií, ktoré dokážu naraz spracovať.

**Riešenie v návrhu MCP:** 
- Protokol podporuje štruktúrovaný kontext založený na zdrojoch, na ktorý možno efektívne odkazovať
- Zdroje možno stránkovať a načítavať postupne

### Výzva 2: Určenie relevantnosti
Je ťažké určiť, ktoré informácie sú najrelevantnejšie na zahrnutie do kontextu.

**Riešenie v návrhu MCP:**
- Flexibilné nástroje umožňujú dynamicky získavať potrebné informácie
- Štruktúrované prompty umožňujú konzistentne organizovať kontext

### Výzva 3: Uchovávanie kontextu
Správa stavu medzi interakciami si vyžaduje dôsledné sledovanie kontextu.

**Riešenie v návrhu MCP:**
- Žiadna implicitná protokolová relácia ani história konverzácie
- Explicitný stav aplikácie sa odovzdáva ako argumenty alebo autorizované identifikátory
- Opätovná autorizácia, skončenie platnosti a odvolanie pri načítaní uloženého identifikátora

### Výzva 4: Multimodálny kontext
Rôzne typy údajov (text, obrázky, štruktúrované údaje) si vyžadujú odlišné spracovanie.

**Riešenie v návrhu MCP:**
- Návrh protokolu podporuje rôzne typy obsahu
- Štandardizované zastúpenie multimodálnych informácií

### Výzva 5: Bezpečnosť a ochrana súkromia
Kontext často obsahuje citlivé informácie, ktoré treba chrániť.

**Riešenie v návrhu MCP:**
- Jasné hranice medzi zodpovednosťami klienta a servera
- Možnosti lokálneho spracovania na minimalizáciu odhalenia údajov

Pochopenie týchto výziev a spôsobov, akými sa nimi MCP zaoberá, vytvára základ na skúmanie pokročilejších techník kontextového inžinierstva.

## Nové prístupy ku kontextovému inžinierstvu

S rozvojom oblasti kontextového inžinierstva sa objavuje niekoľko sľubných prístupov. Odrážajú súčasné úvahy, nie zavedené osvedčené postupy, a pravdepodobne sa budú vyvíjať s tým, ako získame viac skúseností s implementáciami MCP.

### 1. Lineárne spracovanie v jednom vlákne

Niektorí odborníci zisťujú, že lineárne spracovanie v jednom vlákne prináša konzistentnejšie výsledky než architektúry s viacerými agentmi, ktoré rozdeľujú kontext. Zodpovedá to zásade zachovania jednotného kontextu.
Nasledujúci diagram znázorňuje úlohu, ktorá prechádza tromi po sebe nasledujúcimi krokmi
spracovania, než vytvorí výsledok.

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

Pri lineárnom spracovaní každý krok dostáva výsledky predchádzajúceho kroku. To, či je
spoľahlivejšie alebo efektívnejšie než paralelné spracovanie, závisí od úlohy;
porovnajte oba prístupy s použitím rovnakej vyhodnocovacej množiny.

### 2. Rozdelenie kontextu na časti a stanovenie priorít

Rozdeľovanie veľkých kontextov na zvládnuteľné časti a uprednostňovanie najdôležitejších informácií.

Začnite spustiteľným [kontextovým serverom](../../../../05-AdvancedTopics/samples/advanced_server.py) a
[klientom](../../../../05-AdvancedTopics/samples/advanced_client.py). Server sprístupňuje zoznam povolených položiek
a šablónu zdroja dokumentu; klient vyberie dokument a
medzi volaniami nástrojov odovzdá explicitný identifikátor. Ukážkový príklad neimplementuje delenie na časti, hodnotenie ani generovanie.

Pri väčšom korpuse najprv autorizujte dokumenty a až potom ich ohodnoťte, rozdeľte na
časti s obmedzenou veľkosťou, zoraďte podľa dopytu a pri
zostavovaní vybraného kontextu zachovajte identifikátory zdrojov. Vyhodnoťte úplnosť a využitie tokenov na základe
pevnej vyhodnocovacej množiny. Ide o logiku získavania informácií v aplikácii, nie o
funkciu MCP. Zdieľajte iba relevantný, autorizovaný kontext, nie každý dostupný
dokument.

V časti `05-AdvancedTopics`spustite príklad:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Ukážkový príklad používa verejné lokálne dokumenty; nevyhľadáva v živom indexe
ani nevyhodnocuje výstup modelu. Ak ich chcete posúdiť samostatne, nakonfigurujte
poskytovateľov a porovnajte výsledky s vyhodnocovacou množinou.

Skontrolujte, či výstup obsahuje položky katalógu `security` a `weather`, po
ktorých nasleduje vybraný dokument o počasí a stručný úvodný prehľad. Identifikátor kontextu
odkazuje na stav uložený na serveri; nie je to prihlasovací údaj ani protokolová relácia.
Ak klient nedokáže importovať `mcp`, aktivujte prostredie podľa pokynov v časti
[nastavenia modulu](../README.md#run-and-validate) a spustite ho znova.

Vyskúšajte túto kontrolu: ak sa otázka týka počasia, ktorú ukážkovú položku by ste
mali vybrať a mali by ste odoslať celý katalóg ako súkromný kontext? Vyberte
`weather` a odosielajte iba relevantné a autorizované informácie. Katalóg je
syntetický; jeho výber nedokazuje kvalitu živého systému na získavanie informácií.

### 3. Postupné načítavanie kontextu

Postupné načítavanie kontextu podľa potreby namiesto načítania všetkého naraz.
V nasledujúcom diagrame aplikácia odošle úvodnú požiadavku, server odošle modelu
požiadavku s minimálnym kontextom a v prípade potreby doplní kontext predtým, než
vráti používateľovi konečnú odpoveď.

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

Postupné načítavanie kontextu začína minimálnym kontextom a rozširuje ho iba vtedy, keď je to potrebné. Pri jednoduchých dopytoch to môže výrazne znížiť počet tokenov a zároveň zachovať schopnosť odpovedať na zložité otázky.

### 4. Kompresia a sumarizácia kontextu

Zmenšenie kontextu so zachovaním podstatných informácií.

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
- Odstraňovanie nadbytočných informácií
- Súhrn rozsiahleho obsahu
- Získavanie kľúčových faktov a podrobností
- Zachovanie kritických prvkov kontextu
- Optimalizáciu využitia tokenov

Tento prístup môže byť obzvlášť užitočný pri udržiavaní dlhých konverzácií v rámci kontextových okien alebo pri efektívnom spracovaní rozsiahlych dokumentov. Niektorí odborníci používajú špecializované modely určené na kompresiu kontextu a sumarizáciu histórie konverzácie.


## Úvahy pri skúmaní kontextového inžinierstva

Pri skúmaní novej oblasti kontextového inžinierstva sa pri práci s implementáciami MCP oplatí zohľadniť niekoľko vecí. Nejde o záväzné osvedčené postupy, ale o oblasti skúmania, ktoré môžu priniesť zlepšenia v konkrétnych prípadoch použitia.

### Zvážte svoje ciele v oblasti kontextu

Pred implementáciou zložitých riešení na správu kontextu si jasne stanovte, čo chcete dosiahnuť:
- Aké konkrétne informácie model potrebuje na úspešné splnenie úlohy?
- Ktoré informácie sú nevyhnutné a ktoré iba doplnkové?
- Aké sú vaše výkonnostné obmedzenia (latencia, limity tokenov, náklady)?

### Preskúmajte vrstvené prístupy ku kontextu

Niektorí odborníci dosahujú dobré výsledky usporiadaním kontextu do tematických vrstiev:
- **Základná vrstva**: Základné informácie, ktoré model potrebuje vždy
- **Situačná vrstva**: Kontext špecifický pre aktuálnu interakciu
- **Podporná vrstva**: Ďalšie informácie, ktoré môžu byť užitočné
- **Záložná vrstva**: Informácie, ku ktorým sa pristupuje iba v prípade potreby

### Preskúmajte stratégie získavania informácií

Účinnosť kontextu často závisí od spôsobu získavania informácií:
Vektorová reprezentácia je číselné vyjadrenie, ktoré sa používa na porovnávanie sémantickej podobnosti.

- Sémantické vyhľadávanie a vektorové reprezentácie na hľadanie pojmovo relevantných informácií
- Vyhľadávanie podľa kľúčových slov na nájdenie konkrétnych faktických údajov
- Hybridné prístupy kombinujúce viaceré metódy získavania informácií
- Filtrovanie metadát na zúženie rozsahu podľa kategórií, dátumov alebo zdrojov

### Experimentujte so súdržnosťou kontextu

Štruktúra a tok kontextu môžu ovplyvniť, ako mu model porozumie:
- Zoskupujte súvisiace informácie
- Používajte konzistentné formátovanie a usporiadanie
- V prípade potreby zachovávajte logické alebo chronologické poradie
- Vyhýbajte sa protichodným informáciám

### Zvážte kompromisy spojené s architektúrami s viacerými agentmi

Hoci sú architektúry s viacerými agentmi obľúbené v mnohých rámcoch umelej inteligencie, prinášajú značné výzvy v oblasti správy kontextu:
- Fragmentácia kontextu môže viesť k nekonzistentným rozhodnutiam jednotlivých agentov
- Paralelné spracovanie môže vyvolávať konflikty, ktoré sa ťažko riešia
- Náklady na komunikáciu medzi agentmi môžu vyvážiť zvýšenie výkonu
- Na zachovanie súdržnosti je potrebná zložitá správa stavu

V mnohých prípadoch môže prístup s jediným agentom a komplexnou správou kontextu priniesť spoľahlivejšie výsledky než viacero špecializovaných agentov s roztriešteným kontextom.

### Vytvorte metódy vyhodnocovania

Ak chcete časom zlepšovať kontextové inžinierstvo, zvážte, ako budete merať úspech:
- A/B/testovanie rôznych štruktúr kontextu
- Sledovanie využitia tokenov a času odozvy
- Sledovanie spokojnosti používateľov a miery dokončenia úloh
- Analýza toho, kedy a prečo stratégie kontextu zlyhávajú

Tieto úvahy predstavujú aktívne oblasti skúmania kontextového inžinierstva. S dozrievaním tejto oblasti sa pravdepodobne objavia ustálenejšie vzory a postupy.

## Meranie účinnosti kontextu: vyvíjajúci sa rámec

S tým, ako sa kontextové inžinierstvo formuje ako pojem, odborníci začínajú skúmať, ako by sa dala merať jeho účinnosť. Zatiaľ neexistuje zavedený rámec, no zvažujú sa rôzne metriky, ktoré by mohli pomôcť usmerniť budúcu prácu.

### Možné dimenzie merania


#### 1. Úvahy o efektívnosti vstupu

- **Pomer kontextu k odpovedi**: Koľko kontextu je potrebné vzhľadom na dĺžku odpovede?
- **Využitie tokenov**: Aké percento tokenov poskytnutých v kontexte má vplyv na odpoveď?
- **Redukcia kontextu**: Ako efektívne môžeme komprimovať nespracované informácie?

#### 2. Aspekty výkonu

- **Vplyv na latenciu**: Ako správa kontextu ovplyvňuje čas odozvy?
- **Hospodárnosť tokenov**: Optimalizujeme využitie tokenov efektívne?
- **Presnosť vyhľadávania**: Nakoľko relevantné sú vyhľadané informácie?
- **Využitie zdrojov**: Aké výpočtové zdroje sú potrebné?

#### 3. Aspekty kvality

- **Relevantnosť odpovede**: Nakoľko dobre odpoveď reaguje na otázku?
- **Faktická presnosť**: Zlepšuje správa kontextu faktickú správnosť?
- **Konzistentnosť**: Sú odpovede konzistentné pri podobných otázkach?
- **Miera halucinácií**: Znižuje lepší kontext počet halucinácií modelu?

#### 4. Aspekty používateľskej skúsenosti

- **Miera doplňujúcich otázok**: Ako často potrebujú používatelia objasnenie?
- **Dokončenie úloh**: Darí sa používateľom úspešne dosahovať ich ciele?
- **Ukazovatele spokojnosti**: Ako používatelia hodnotia svoju skúsenosť?

### Prieskumné prístupy k meraniu

Pri experimentovaní s kontextovým inžinierstvom v implementáciách MCP zvážte tieto prieskumné prístupy:

1. **Porovnanie so základným stavom**: Pred testovaním sofistikovanejších metód stanovte základný stav pomocou jednoduchých prístupov ku kontextu

2. **Postupné zmeny**: Meňte vždy iba jeden aspekt správy kontextu, aby ste oddelili jeho účinky

3. **Hodnotenie zamerané na používateľa**: Kombinujte kvantitatívne metriky s kvalitatívnou spätnou väzbou od používateľov

4. **Analýza zlyhaní**: Preskúmajte prípady, keď stratégie kontextu zlyhávajú, aby ste zistili, čo možno zlepšiť

5. **Viacrozmerné hodnotenie**: Zvážte kompromisy medzi efektívnosťou, kvalitou a používateľskou skúsenosťou

Tento experimentálny a viacrozmerný prístup k meraniu zodpovedá vznikajúcej povahe kontextového inžinierstva.

## Záverečné úvahy

Kontextové inžinierstvo je novou oblasťou skúmania, ktorá sa môže ukázať ako kľúčová pre efektívne aplikácie MCP. Premysleným zvážením toho, ako informácie prúdia vaším systémom, môžete vytvoriť zážitky s AI, ktoré budú efektívnejšie, presnejšie a pre používateľov hodnotnejšie.

Techniky a prístupy opísané v tomto module predstavujú počiatočné úvahy v tejto oblasti, nie zavedené postupy. Kontextové inžinierstvo sa môže s vývojom schopností AI a prehlbovaním našich poznatkov vyvinúť na jasnejšie vymedzenú disciplínu. Zatiaľ sa ako najproduktívnejší prístup javí experimentovanie spojené s dôkladným meraním.

## Možné budúce smerovania

Oblasť kontextového inžinierstva je stále v počiatočnom štádiu, no objavuje sa niekoľko sľubných smerovaní:

- Princípy kontextového inžinierstva môžu výrazne ovplyvniť výkon modelu, efektívnosť, používateľskú skúsenosť a spoľahlivosť
- Jednovláknové prístupy s komplexnou správou kontextu môžu v mnohých prípadoch použitia prekonať architektúry s viacerými agentmi
- Špecializované modely na kompresiu kontextu sa môžu stať štandardnou súčasťou kanálov AI
- Napätie medzi úplnosťou kontextu a obmedzeniami počtu tokenov bude pravdepodobne podnecovať inovácie v spracovaní kontextu
- Keď budú modely schopnejšie efektívne komunikovať podobne ako ľudia, skutočná spolupráca viacerých agentov môže byť uskutočniteľnejšia
- Implementácie MCP sa môžu vyvíjať smerom k štandardizácii vzorcov správy kontextu, ktoré vzniknú na základe súčasných experimentov

Nasledujúci diagram znázorňuje cyklus: skúmanie vedie k vznikajúcim
vzorcom, validácia k zavedeným postupom, uplatnenie k novým výzvam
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
- [Webová lokalita Model Context Protocol](https://modelcontextprotocol.io/)
- [Špecifikácia Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [Dokumentácia MCP](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [MCP SDK pre Python](https://github.com/modelcontextprotocol/python-sdk)
- [MCP SDK pre TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Vizuálny nástroj na testovanie serverov MCP

### Články o kontextovom inžinierstve
- [Nestavajte systémy s viacerými agentmi: princípy kontextového inžinierstva](https://cognition.ai/blog/dont-build-multi-agents) - Postrehy Waldena Yana o princípoch kontextového inžinierstva
- [Praktická príručka na tvorbu agentov](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - Príručka OpenAI o efektívnom návrhu agentov
- [Tvorba efektívnych agentov](https://www.anthropic.com/engineering/building-effective-agents) - Prístup spoločnosti Anthropic k vývoju agentov

### Súvisiaci výskum
- [Dynamické rozšírenie vyhľadávania pre veľké jazykové modely](https://arxiv.org/abs/2310.01487) - Výskum dynamických prístupov k vyhľadávaniu
- [Stratení uprostred: Ako jazykové modely pracujú s dlhými kontextmi](https://arxiv.org/abs/2307.03172) - Dôležitý výskum vzorcov spracovania kontextu
- [Hierarchické generovanie obrázkov podmienené textom pomocou latentných reprezentácií CLIP](https://arxiv.org/abs/2204.06125) - Článok o DALL-E 2 s poznatkami o štruktúrovaní kontextu
- [Skúmanie úlohy kontextu v architektúrach veľkých jazykových modelov](https://aclanthology.org/2023.findings-emnlp.124/) - Nedávny výskum spracovania kontextu
- [Spolupráca viacerých agentov: prehľad](https://arxiv.org/abs/2304.03442) - Výskum systémov s viacerými agentmi a ich výziev

### Ďalšie zdroje
- [Správa histórie konverzácie a kontextových okien](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: dynamický výber komunít](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Dokumentácia Semantic Kernel](https://github.com/microsoft/semantic-kernel)
- [Súprava nástrojov Microsoft Foundry pre Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Čo ďalej 

**Predchádzajúce:** [Integrácia agenta Foundry](../mcp-foundry-agent-integration/README.md) ·
**Ďalej:** [Vlastný prenos MCP](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->