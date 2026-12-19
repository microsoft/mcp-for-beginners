# Inženýrství kontextu v ekosystému MCP

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Spustitelné příklady kontextu používají Python **3.13.17** a oficiální
`mcp` SDK **2.3.0**, připnuté ve verzi uvedené v souboru [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. fáze · Pokročilá úroveň · Odhadovaná doba 60–120 minut**, bez započítání nastavení, stahování
a zřizování cloudových prostředků. Dokončete [modul 09](../../09-CaseStudy/README.md)
a lekci o [explicitním kontextu](../mcp-root-contexts/README.md).
Tokenizace rozděluje text na jednotky, které model zpracovává; tokeny vždy
neodpovídají jednotlivým slovům.

MCP konverzaci implicitně neuchovává ani neinicializuje protokolovou relaci.
Vybraný kontext předávejte v argumentech nástrojů nebo URI zdrojů a používejte
autorizované identifikátory spravované serverem pro stav aplikace mezi voláními. Lekce o
[explicitním kontextu](../mcp-root-contexts/README.md) ukazuje alternativy
k zastaralému Roots. Provozní protokoly zapisujte do stderr nebo používejte
OpenTelemetry, nikoli zastaralou protokolovou funkci Logging.

## Přehled

Inženýrství kontextu je nově vznikající koncept v oblasti umělé inteligence, který zkoumá, jak se informace strukturují, předávají a spravují během interakcí mezi klienty a službami AI. S vývojem ekosystému protokolu (MCP) roste význam toho, abychom věděli, jak efektivně spravovat kontext. Tento modul představuje koncept inženýrství kontextu a zkoumá jeho možné využití v implementacích MCP.

## Cíle výuky

Na konci tohoto modulu budete umět:

- Porozumět nově vznikajícímu konceptu inženýrství kontextu a jeho možné roli v aplikacích MCP
- Určit klíčové výzvy správy kontextu, kterými se zabývá návrh protokolu MCP
- Prozkoumat techniky zlepšování výkonu modelu pomocí lepší práce s kontextem
- Zvážit způsoby měření a hodnocení účinnosti kontextu
- Uplatnit tyto nové koncepty ke zlepšení uživatelských zkušeností s AI prostřednictvím rámce MCP

## Úvod do inženýrství kontextu

Inženýrství kontextu je nově vznikající oblast zaměřená na záměrné navrhování a správu toku informací mezi uživateli, aplikacemi a modely AI. Na rozdíl od zavedených oborů, jako je prompt engineering, se inženýrství kontextu stále utváří tím, jak odborníci řeší jedinečné problémy spojené s poskytováním správných informací modelům AI ve správný čas.

S vývojem velkých jazykových modelů (LLM) je význam kontextu stále zřejmější. Kvalita, relevance a struktura poskytnutého kontextu přímo ovlivňují výstupy modelu. Inženýrství kontextu tento vztah zkoumá a usiluje o rozvoj zásad efektivní správy kontextu.

> „Modely dostupné v roce 2025 jsou mimořádně inteligentní. Ale ani ten nejchytřejší člověk nebude schopen svou práci vykonávat efektivně, pokud nebude mít kontext toho, co má dělat… ‚Inženýrství kontextu‘ je další úrovní prompt engineeringu. Jde o to dělat to automaticky v dynamickém systému.“ — Walden Yan, Cognition AI

Inženýrství kontextu může zahrnovat:

1. **Výběr kontextu**: Určení informací relevantních pro daný úkol
2. **Strukturování kontextu**: Uspořádání informací tak, aby jim model co nejlépe porozuměl
3. **Předávání kontextu**: Optimalizaci toho, jak a kdy se informace modelům předávají
4. **Udržování kontextu**: Správu stavu a vývoje kontextu v čase
5. **Hodnocení kontextu**: Měření a zvyšování účinnosti kontextu

Tyto oblasti jsou pro ekosystém MCP obzvlášť důležité, protože poskytuje standardizovaný způsob, jak aplikace mohou předávat kontext LLM.


## Pohled na cestu kontextu

Jedním ze způsobů, jak znázornit inženýrství kontextu, je sledovat cestu informací systémem MCP:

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

### Klíčové fáze cesty kontextu:

1. **Vstup uživatele**: Původní informace od uživatele (text, obrázky, dokumenty)
2. **Sestavení kontextu**: Kombinace uživatelského vstupu se systémovým kontextem, historií konverzace a dalšími získanými informacemi
3. **Zpracování modelem**: Model AI zpracuje sestavený kontext
4. **Generování odpovědi**: Model vytvoří výstup na základě poskytnutého kontextu
5. **Správa stavu**: Systém aktualizuje svůj vnitřní stav podle průběhu interakce

Tento pohled zdůrazňuje dynamickou povahu kontextu v systémech AI a vyvolává důležité otázky, jak nejlépe spravovat informace v jednotlivých fázích.

## Nově vznikající principy inženýrství kontextu

S tím, jak se obor inženýrství kontextu formuje, začínají mezi odborníky vznikat první principy. Tyto principy mohou pomoci při rozhodování o implementaci MCP:

### Princip 1: Sdílejte relevantní a autorizovaný kontext

Zajistěte, aby komponenty
oprávněné rozhodovat měly k dispozici stejné podklady. Nesdílejte celé historie, přihlašovací údaje
ani soukromé dokumenty jen proto, abyste předešli roztříštění kontextu. Vybírejte relevantní podklady,
zachovávejte jejich původ a vynucujte oprávnění každého příjemce.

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

V aplikacích MCP předávejte mezi autorizovanými hranicemi
explicitní soubory podkladů. Konzistence nemá přednost před principem nejmenších oprávnění.

### Princip 2: Uvědomte si, že akce zahrnují implicitní rozhodnutí

Každá akce modelu zahrnuje implicitní rozhodnutí o tom, jak interpretovat kontext. Když různé komponenty jednají na základě odlišného kontextu, mohou si tato implicitní rozhodnutí odporovat a vést k nekonzistentním výsledkům.

Tento princip má pro aplikace MCP důležité důsledky:
- U složitých úloh upřednostňujte lineární zpracování před paralelním prováděním s roztříštěným kontextem
- Každému rozhodovacímu bodu poskytněte relevantní informace, které je oprávněn číst
- Zachovávejte dřívější rozhodnutí a identifikátory zdrojů, aniž byste předávali tajné údaje

### Princip 3: Vyvažujte hloubku kontextu a omezení kontextového okna

S prodlužováním konverzací a procesů se kontextová okna nakonec zaplní. Efektivní inženýrství kontextu hledá způsoby, jak zvládnout napětí mezi úplností kontextu a technickými omezeními.

Mezi zkoumané možné přístupy patří:
- Komprese kontextu, která zachová podstatné informace a zároveň sníží počet tokenů
- Postupné načítání kontextu podle relevance pro aktuální potřeby
- Shrnutí předchozích interakcí se zachováním klíčových rozhodnutí a faktů

## Výzvy spojené s kontextem a návrh protokolu MCP

Protokol Model Context Protocol (MCP) byl navržen s ohledem na jedinečné výzvy správy kontextu. Porozumění těmto výzvám pomáhá vysvětlit klíčové prvky návrhu protokolu MCP:


### Výzva 1: Omezení kontextového okna
Většina modelů AI má pevně danou velikost kontextového okna, což omezuje množství informací, které dokáže zpracovat najednou.

**Reakce návrhu MCP:** 
- Protokol podporuje strukturovaný kontext založený na zdrojích, na který lze efektivně odkazovat
- Zdroje lze stránkovat a načítat postupně

### Výzva 2: Určení relevance
Je obtížné určit, které informace jsou pro zahrnutí do kontextu nejrelevantnější.

**Reakce návrhu MCP:**
- Flexibilní nástroje umožňují dynamicky získávat informace podle potřeby
- Strukturované výzvy umožňují konzistentní uspořádání kontextu

### Výzva 3: Zachování kontextu
Správa stavu mezi interakcemi vyžaduje pečlivé sledování kontextu.

**Reakce návrhu MCP:**
- Žádná implicitní protokolová relace ani historie konverzace
- Explicitní stav aplikace předávaný jako argumenty nebo autorizované identifikátory
- Opětovné ověření oprávnění, vypršení platnosti a odvolání při vyřešení uloženého identifikátoru

### Výzva 4: Multimodální kontext
Různé typy dat (text, obrázky, strukturovaná data) vyžadují odlišné způsoby zpracování.

**Reakce návrhu MCP:**
- Návrh protokolu umožňuje pracovat s různými typy obsahu
- Standardizované vyjádření multimodálních informací

### Výzva 5: Bezpečnost a ochrana soukromí
Kontext často obsahuje citlivé informace, které je nutné chránit.

**Reakce návrhu MCP:**
- Jasně vymezené povinnosti klienta a serveru
- Možnosti místního zpracování, které minimalizují vystavení dat

Porozumění těmto výzvám a způsobu, jak se s nimi MCP vypořádává, poskytuje základ pro zkoumání pokročilejších technik inženýrství kontextu.

## Nově vznikající přístupy k inženýrství kontextu

S rozvojem oboru inženýrství kontextu se objevuje několik slibných přístupů. Jde o současné úvahy, nikoli zavedené osvědčené postupy; s přibývajícími zkušenostmi s implementacemi MCP se pravděpodobně budou vyvíjet.

### 1. Jednovláknové lineární zpracování

Někteří odborníci zjišťují, že jednovláknové lineární zpracování přináší konzistentnější výsledky než architektury s více agenty, které kontext rozdělují. To odpovídá principu zachování jednotného kontextu.
Následující diagram ukazuje úlohu, která prochází třemi po sobě jdoucími kroky
zpracování, než vznikne výsledek.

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

Při lineárním zpracování každý krok obdrží výsledky předchozího kroku. To, zda je
spolehlivější nebo efektivnější než paralelní zpracování, závisí na úloze;
porovnejte oba přístupy na stejné vyhodnocovací sadě.

### 2. Rozdělování a prioritizace kontextu

Rozdělení rozsáhlého kontextu na zvládnutelné části a upřednostnění toho nejdůležitějšího.

Začněte se spustitelným [kontextovým serverem](../../../../05-AdvancedTopics/samples/advanced_server.py) a
[klientem](../../../../05-AdvancedTopics/samples/advanced_client.py). Server zpřístupňuje seznam povolených položek
a šablonu zdroje dokumentu; klient vybere dokument a
předává explicitní identifikátor mezi voláními nástrojů. Ukázkový příklad neimplementuje dělení na části, řazení ani generování.

U rozsáhlejšího korpusu nejprve autorizujte dokumenty, rozdělte je na
omezeně velké části, seřaďte je podle dotazu a při
sestavování vybraného kontextu zachovejte identifikátory zdrojů. Měřte úplnost vyhledávání a využití
tokenů vůči pevné vyhodnocovací sadě. Jde o logiku získávání informací v aplikaci, nikoli o
funkci MCP. Sdílejte pouze relevantní
a autorizované informace, nikoli všechny dostupné dokumenty.

V části `05-AdvancedTopics`spusťte příklad:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Ukázka používá veřejné místní dokumenty; nevyhledává v aktivním indexu
ani nevyhodnocuje výstup modelu. Chcete-li tyto aspekty posoudit samostatně, nastavte
poskytovatele a porovnejte výsledky s vyhodnocovací datovou sadou.

Zkontrolujte, zda výstup obsahuje položky katalogu `security` a `weather`, a poté
vybraný dokument o počasí a stručný přehled pro začátečníky. Identifikátor kontextu
odkazuje na stav uložený na serveru; nejde o přihlašovací údaj ani protokolovou relaci.
Pokud klient nedokáže importovat `mcp`, aktivujte prostředí z
[nastavení modulu](../README.md#run-and-validate) a spusťte jej znovu.

Zkuste si ověřit: pokud se otázka týká počasí, kterou ukázku máte
vybrat a měli byste poslat celý katalog jako soukromý kontext? Vyberte
`weather` a odešlete pouze relevantní a autorizované informace. Katalog je
syntetický; jeho výběr nedokazuje kvalitu aktivního systému pro získávání informací.

### 3. Postupné načítání kontextu

Načítání kontextu postupně podle potřeby, nikoli najednou.
V následujícím diagramu aplikace odešle počáteční požadavek, server
položí modelu dotaz s minimálním kontextem a v případě potřeby přidá další kontext, než
vrátí uživateli konečnou odpověď.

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

Postupné načítání kontextu začíná minimálním kontextem a rozšiřuje jej pouze v případě potřeby. U jednoduchých dotazů tak lze výrazně snížit počet tokenů a zároveň zachovat schopnost řešit složité otázky.

### 4. Komprese a sumarizace kontextu

Zmenšení kontextu při zachování podstatných informací.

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

Komprese kontextu se zaměřuje na:
- Odstraňování nadbytečných informací
- Shrnování rozsáhlého obsahu
- Získávání klíčových faktů a podrobností
- Zachování zásadních prvků kontextu
- Optimalizaci využití tokenů

Tento přístup může být obzvlášť užitečný pro udržování dlouhých konverzací v mezích kontextových oken nebo pro efektivní zpracování rozsáhlých dokumentů. Někteří odborníci používají specializované modely přímo ke kompresi kontextu a shrnování historie konverzace.


## Úvahy při zkoumání inženýrství kontextu

Při zkoumání nově vznikající oblasti inženýrství kontextu stojí za to mít při práci s implementacemi MCP na paměti několik hledisek. Nejde o závazné osvědčené postupy, ale o oblasti k prozkoumání, které mohou přinést zlepšení ve vašem konkrétním případě použití.

### Zvažte cíle práce s kontextem

Než zavedete složitá řešení pro správu kontextu, jasně si stanovte, čeho chcete dosáhnout:
- Jaké konkrétní informace model potřebuje, aby byl úspěšný?
- Které informace jsou nezbytné a které pouze doplňkové?
- Jaká jsou vaše omezení výkonu (latence, limity tokenů, náklady)?

### Prozkoumejte vrstvené přístupy ke kontextu

Někteří odborníci dosahují dobrých výsledků s kontextem uspořádaným do koncepčních vrstev:
- **Základní vrstva**: Nezbytné informace, které model potřebuje vždy
- **Situační vrstva**: Kontext specifický pro aktuální interakci
- **Podpůrná vrstva**: Další informace, které mohou být užitečné
- **Záložní vrstva**: Informace, k nimž se přistupuje pouze v případě potřeby

### Prozkoumejte strategie získávání informací

Účinnost vašeho kontextu často závisí na způsobu získávání informací:
Embedding je číselná reprezentace používaná k porovnávání sémantické podobnosti.

- Sémantické vyhledávání a embeddingy pro hledání významově relevantních informací
- Vyhledávání podle klíčových slov pro konkrétní faktické údaje
- Hybridní přístupy kombinující více metod získávání informací
- Filtrování podle metadat pro zúžení rozsahu na základě kategorií, dat nebo zdrojů

### Experimentujte se soudržností kontextu

Struktura a tok kontextu mohou ovlivnit porozumění modelu:
- Seskupování souvisejících informací
- Používání konzistentního formátování a uspořádání
- Zachování logického nebo chronologického pořadí, je-li to vhodné
- Vyhýbání se protichůdným informacím

### Zvažte kompromisy spojené s architekturami s více agenty

Architektury s více agenty jsou v mnoha rámcích AI oblíbené, ale přinášejí významné výzvy pro správu kontextu:
- Roztříštění kontextu může vést k nekonzistentním rozhodnutím jednotlivých agentů
- Paralelní zpracování může způsobit konflikty, které je obtížné vyřešit
- Komunikace mezi agenty může vyvážit přínosy vyššího výkonu
- Udržování soudržnosti vyžaduje složitou správu stavu

V mnoha případech může přístup s jediným agentem a důkladnou správou kontextu přinést spolehlivější výsledky než více specializovaných agentů s roztříštěným kontextem.

### Vytvořte metody vyhodnocování

Chcete-li postupně zlepšovat inženýrství kontextu, zvažte, jak budete měřit úspěch:
- A/B/testování různých struktur kontextu
- Sledování využití tokenů a doby odezvy
- Sledování spokojenosti uživatelů a míry dokončení úloh
- Analýza toho, kdy a proč strategie práce s kontextem selhávají

Tyto úvahy představují aktivně zkoumané oblasti inženýrství kontextu. Jak bude obor dozrávat, pravděpodobně se objeví ustálenější vzorce a postupy.

## Měření účinnosti kontextu: vyvíjející se rámec

S tím, jak se inženýrství kontextu prosazuje jako koncept, začínají odborníci zkoumat, jak bychom mohli měřit jeho účinnost. Zatím neexistuje zavedený rámec, zvažují se však různé metriky, které by mohly pomoci nasměrovat budoucí práci.

### Možné oblasti měření


#### 1. Úvahy o efektivitě vstupu

- **Poměr kontextu a odpovědi**: Kolik kontextu je potřeba vzhledem k délce odpovědi?
- **Využití tokenů**: Jaké procento poskytnutých kontextových tokenů ovlivňuje odpověď?
- **Redukce kontextu**: Jak efektivně lze komprimovat nezpracované informace?

#### 2. Aspekty výkonu

- **Vliv na latenci**: Jak správa kontextu ovlivňuje dobu odezvy?
- **Úspora tokenů**: Optimalizujeme využití tokenů efektivně?
- **Přesnost vyhledávání**: Nakolik jsou vyhledané informace relevantní?
- **Využití zdrojů**: Jaké výpočetní zdroje jsou potřeba?

#### 3. Aspekty kvality

- **Relevance odpovědí**: Nakolik odpověď řeší dotaz?
- **Faktická přesnost**: Zlepšuje správa kontextu faktickou správnost?
- **Konzistence**: Jsou odpovědi konzistentní u podobných dotazů?
- **Míra halucinací**: Omezí lepší kontext halucinace modelu?

#### 4. Aspekty uživatelské zkušenosti

- **Míra následných dotazů**: Jak často uživatelé potřebují upřesnění?
- **Dokončení úkolu**: Dosahují uživatelé úspěšně svých cílů?
- **Ukazatele spokojenosti**: Jak uživatelé hodnotí svou zkušenost?

### Průzkumné přístupy k měření

Při experimentování s kontextovým inženýrstvím v implementacích MCP zvažte tyto průzkumné přístupy:

1. **Porovnání se základním stavem**: Než začnete testovat pokročilejší metody, stanovte základní stav pomocí jednoduchých přístupů ke kontextu

2. **Postupné změny**: Měňte vždy jen jednu oblast správy kontextu, abyste mohli určit její vliv

3. **Hodnocení zaměřené na uživatele**: Kombinujte kvantitativní metriky s kvalitativní zpětnou vazbou od uživatelů

4. **Analýza selhání**: Zkoumejte případy, kdy strategie práce s kontextem selhávají, a hledejte možnosti zlepšení

5. **Vícedimenzionální hodnocení**: Zvažujte kompromisy mezi efektivitou, kvalitou a uživatelskou zkušeností

Tento experimentální, mnohostranný přístup k měření odpovídá tomu, že kontextové inženýrství je stále se rozvíjející oblastí.

## Závěrečné myšlenky

Kontextové inženýrství je rozvíjející se oblast zkoumání, která se může ukázat jako zásadní pro efektivní aplikace MCP. Promyšleným zvážením toho, jak vaším systémem proudí informace, můžete vytvářet prostředí s AI, která jsou efektivnější, přesnější a pro uživatele přínosnější.

Techniky a přístupy popsané v tomto modulu představují počáteční úvahy v této oblasti, nikoli zavedené postupy. S vývojem schopností AI a prohlubováním našich znalostí se z kontextového inženýrství může stát vyhraněnější obor. Zatím se jako nejproduktivnější přístup jeví experimentování spojené s pečlivým měřením.

## Možné budoucí směry

Obor kontextového inženýrství je stále v počáteční fázi, rýsuje se však několik slibných směrů:

- Principy kontextového inženýrství mohou významně ovlivnit výkon modelů, efektivitu, uživatelskou zkušenost i spolehlivost
- Jednovláknové přístupy s komplexní správou kontextu mohou v mnoha případech překonat architektury s více agenty
- Specializované modely pro kompresi kontextu se mohou stát běžnou součástí systémů AI
- Napětí mezi úplností kontextu a omezením počtu tokenů bude pravděpodobně hnacím motorem inovací ve zpracování kontextu
- Až budou modely schopnější efektivní komunikace podobné lidské, může se skutečná spolupráce více agentů stát proveditelnější
- Implementace MCP se mohou vyvíjet směrem ke standardizaci vzorců správy kontextu, které vzejdou ze současného experimentování

Následující diagram znázorňuje cyklus: zkoumání vede ke vzniku nových
vzorců, jejich ověřování k zavedeným postupům a jejich uplatnění k novým výzvám,
zatímco inovace vedou zpět ke zkoumání.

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

### Oficiální zdroje MCP
- [Web Model Context Protocol](https://modelcontextprotocol.io/)
- [Specifikace Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [Dokumentace MCP](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Vizuální nástroj pro testování serverů MCP

### Články o kontextovém inženýrství
- [Nestavte systémy s více agenty: principy kontextového inženýrství](https://cognition.ai/blog/dont-build-multi-agents) - Postřehy Waldena Yana o principech kontextového inženýrství
- [Praktická příručka pro vytváření agentů](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - Příručka OpenAI k efektivnímu návrhu agentů
- [Vytváření efektivních agentů](https://www.anthropic.com/engineering/building-effective-agents) - Přístup společnosti Anthropic k vývoji agentů

### Související výzkum
- [Dynamické rozšiřování velkých jazykových modelů o vyhledávání](https://arxiv.org/abs/2310.01487) - Výzkum dynamických přístupů k vyhledávání
- [Ztraceni uprostřed: jak jazykové modely pracují s dlouhým kontextem](https://arxiv.org/abs/2307.03172) - Důležitý výzkum vzorců zpracování kontextu
- [Hierarchické generování obrázků podmíněné textem pomocí latentních reprezentací CLIP](https://arxiv.org/abs/2204.06125) - Článek o DALL-E 2 s poznatky o strukturování kontextu
- [Zkoumání role kontextu v architekturách velkých jazykových modelů](https://aclanthology.org/2023.findings-emnlp.124/) - Nedávný výzkum práce s kontextem
- [Spolupráce více agentů: přehled](https://arxiv.org/abs/2304.03442) - Výzkum systémů s více agenty a jejich problémů

### Další zdroje
- [Správa historie konverzace a kontextových oken](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: dynamický výběr komunit](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Dokumentace Semantic Kernel](https://github.com/microsoft/semantic-kernel)
- [Sada nástrojů Microsoft Foundry pro Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Co dál 

**Předchozí:** [Integrace agentů Foundry](../mcp-foundry-agent-integration/README.md) ·
**Další:** [Vlastní transport MCP](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->