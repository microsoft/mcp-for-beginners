# Az MCP alapfogalmai: hostok, kliensek és szerverek

**Előző:** [Bevezetés az MCP-be](../00-Introduction/README.md) ·
**Következő:** [A 2026-07-28-as változat](./mcp-2026-07-28.md)

Ez a lecke a következőre vonatkozik: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Az MCP alapfogalmai](../../../translated_images/hu/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

A választható leckevideó megtekintéséhez válaszd ki a fenti képet. A videó egy
korábbi protokollverziót mutathat; az aktuális kérésmodellhez ezt a leckét használd.

A [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
szabványos módot biztosít az alkalmazások számára a külső eszközökhöz és
adatokhoz való csatlakozáshoz. Egy nagy nyelvi modell (LLM) javasolhatja egy eszköz használatát, de az
alkalmazás dönti el, hogy elküldi-e a kérést, és mit oszt meg.

**Előfeltétel:** Olvasd el a [bevezetőt](../00-Introduction/README.md). Nincs szükség
programozási környezetre, fiókra vagy korábbi MCP-tapasztalatra a
fogalmi gyakorlathoz.

**Becsült idő:** 20–40 perc, a beállítás és a letöltések nélkül. Olvasd el az
architektúrát, a szerverprimitíveket, az információáramlást és a legfontosabb tanulságokat, majd
végezd el a gyakorlatot. A protokoll részletei és a nyelvspecifikus kódok
opcionális referenciaanyagok; az első szerverről szóló lecke után térj vissza hozzájuk.

## Ismerendő fogalmak

- **Protokoll:** az üzenetváltás egyeztetett szabályai.
- **Host:** az általad használt alkalmazás. Ennek **kliense** küld MCP-üzeneteket egy
  **szervernek**, olyan programnak, amely képességeket biztosít.
- **Átvitel:** az üzenetek továbbításának módja. A szabványos bemenet/és kimenet (stdio) helyi folyamatokat kapcsol össze; a Streamable HTTP HTTP-n keresztül küld üzeneteket.
  ; a Streamable HTTP HTTP-n keresztül küld üzeneteket.
- **JSON-RPC:** JSON-formátumú kérések és válaszok formátuma. Egy
  **séma** írja le az adatok – például az eszközbemenetek – szerkezetét és megkötéseit.
- **Képesség:** egy támogatott funkció. **Felfedezés** lehetővé teszi, hogy a kliens megismerje, mit támogat egy
  szerver; az **URI** egy erőforrás azonosítója.
- **Többfordulós kérés (MRTR):** olyan kérés, amelynél a szerver egy
  bemenetet igénylő eredményt küld vissza, és a kliens újrapróbálkozhat a kért bemenettel.

## A legfontosabb tanulási célok

A lecke végére képes leszel:

- Megérteni az MCP kliens-szerver architektúráját.
- Azonosítani a hostok, kliensek és szerverek szerepét és felelősségét.
- Elemezni az MCP-t rugalmas integrációs réteggé tevő alapvető funkciókat.
- Megismerni az információáramlást az MCP-ökoszisztémán belül.
- Leírni egy biztonságos eszközkérést, és példával ellenőrizni a megértésedet.

## Az MCP-architektúra részletesebben

Az MCP-ökoszisztéma kliens-szerver modellre épül. Ez a moduláris felépítés lehetővé teszi, hogy az AI-alkalmazások hatékonyan lépjenek kapcsolatba eszközökkel, adatbázisokkal, API-kkal és kontextuális erőforrásokkal. Bontsuk fel ezt az architektúrát az alapvető összetevőire.

Az MCP alapvetően olyan kliens-szerver architektúrát követ, amelyben egy hostalkalmazás több szerverhez is csatlakozhat:

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **MCP-hostok**: Olyan programok, mint a VSCode, a Claude Desktop, az IDE-k vagy az AI-eszközök, amelyek MCP-n keresztül szeretnének hozzáférni az adatokhoz
- **MCP-kliensek**: Protokoll-összetevők, amelyek egy logikai kapcsolatot tartanak fenn
  egy szerverrel; az MCP `2026-07-28` kérések nem függnek egyetlen állandó
  kapcsolattól vagy munkamenettől
- **MCP-szerverek**: Könnyűsúlyú programok, amelyek mindegyike meghatározott képességeket tesz elérhetővé a szabványosított Model Context Protocolon keresztül
- **Helyi adatforrások**: A számítógépeden található fájlok, adatbázisok és szolgáltatások, amelyekhez az MCP-szerverek biztonságosan hozzáférhetnek
- **Távoli szolgáltatások**: Az interneten elérhető külső rendszerek, amelyekhez az MCP-szerverek API-kon keresztül csatlakozhatnak.

Az MCP-specifikáció folyamatosan fejlődő szabvány, amely dátumalapú verziószámozást használ
(ÉÉÉÉ-HH-NN formátum). A jelenlegi stabil protokollverzió: **2026-07-28**
(ellenőrizve: 2026. december 3.). Lásd a
[2026-07-28-as protokollspecifikációt](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Jelenlegi kiadás:** Az MCP `2026-07-28` állapot nélkülivé teszi a protokollt az
> átviteli rétegben a `initialize` kézfogás és a protokollszintű
> munkamenet-azonosítók eltávolításával. Emellett hivatalossá teszi az Extensions keretrendszert, és elavulttá nyilvánítja a
> Roots, Sampling és Logging funkciókat, az újabb megoldások javára. Lásd:
> [Az MCP változásai: a 2026-07-28-as specifikáció](./mcp-2026-07-28.md)
> a magyarázatért és a migrációs útmutatóért. Az alábbi választható kódpéldák a
> 2026-07-28-as kiadást célozzák `2026-07-28`; a kiadáshoz tartozó lecke ismerteti a korábbi változattal való összehasonlítást.

### 1. Hostok

A Model Context Protocolban ((MCP)), **a hostok** olyan AI-alkalmazások, amelyek elsődleges felületként szolgálnak, és amelyeken keresztül a felhasználók kapcsolatba lépnek a protokollal. A hostok dedikált klienseken keresztül több MCP-szervert hangolnak össze, szerverenként egy logikai klienskapcsolattal. A hostok például:

- **AI-alkalmazások**: Claude Desktop, Visual Studio Code, Claude Code
- **Fejlesztői környezetek**: MCP-integrációval rendelkező IDE-k és kódszerkesztők  
- **Egyéni alkalmazások**: Speciális célra fejlesztett AI-ügynökök és eszközök

**A hostok** az AI-modellekkel való interakciókat összehangoló alkalmazások. Feladataik:

- **AI-modellek összehangolása**: LLM-ek futtatása vagy azokkal való interakció válaszgenerálás és AI-munkafolyamatok összehangolása céljából
- **Klienskapcsolatok kezelése**: Egy MCP-klienst hoznak létre és kezelnek minden egyes olyan MCP-
  szerverhez, amelyet a host használ
- **Felhasználói felület vezérlése**: A beszélgetés menetét, a felhasználói interakciókat és a válaszok megjelenítését kezelik  
- **Biztonság érvényesítése**: Az engedélyeket, a biztonsági korlátozásokat és a hitelesítést vezérlik
- **Felhasználói hozzájárulás kezelése**: Kezelik a felhasználó jóváhagyását az adatmegosztáshoz és az eszközök futtatásához

### 2. Kliensek

**A kliensek** olyan protokoll-összetevők, amelyeket a host egyes MCP-
szerverekhez hoz létre. Ez logikai egy-egyhez kapcsolatot jelent, nem pedig
állandó hálózati kapcsolatot. Az MCP-ben `2026-07-28`minden kérés
önálló, és bármelyik szerverpéldány kezelheti.

**A kliensek** a hostalkalmazáson belüli csatlakozókomponensek. Feladataik:

- **Protokollkommunikáció**: JSON-RPC 2.0-kérések küldése, például `tools/call`, `resources/read`, valamint `prompts/get`; a felhasználó csevegőüzenete önmagában nem MCP-kérés
- **Képességek felfedezése**: Használják a `server/discover` funkciót a szerver által támogatott
  protokollverziók, képességek és bővítmények megismerésére
- **Eszközök végrehajtása**: A host által engedélyezett eszközhívások elküldése, majd az eredmények visszaküldése a hostnak
- **Valós idejű frissítések**: Feliratkoznak a támogatott változásértesítésekre a következővel: `subscriptions/listen`
- **Válaszok feldolgozása**: A protokolleredmények dekódolása; a host dönti el, mi jut el a modellhez és a felhasználói felülethez

### 3. Szerverek

**A szerverek** olyan programok, amelyek kontextust, eszközöket és képességeket biztosítanak az MCP-klienseknek. Futtathatók helyben (a hosttal azonos gépen) vagy távolról (külső platformokon), továbbá felelősek a klienskérések kezeléséért és strukturált válaszok biztosításáért. A szerverek a szabványosított Model Context Protocolon keresztül tesznek elérhetővé meghatározott funkciókat.

**A szerverek** olyan szolgáltatások, amelyek kontextust és képességeket biztosítanak. Feladataik:

- **Funkciók regisztrálása**: Az elérhető primitívek regisztrálása és közzététele (erőforrások, promptok, eszközök) a kliensek számára
- **Kérések feldolgozása**: Az eszközhívások, erőforráskérések és promptkérések fogadása és végrehajtása a kliensektől
- **Kontextus biztosítása**: A modellválaszok gazdagítását szolgáló kontextuális információk és adatok biztosítása
- **Állapotkezelés**: Az alkalmazás állapotának fenntartása explicit kezelőazonosítókkal, amelyeket
  szükség esetén a kérések továbbítanak; az MCP-nek `2026-07-28` nincsenek protokollszintű munkamenetei
- **Valós idejű értesítések**: Változásértesítések küldése kizárólag azoknak a klienseknek, amelyek feliratkoztak a `subscriptions/listen`funkcióra; a kéréssel kapcsolatos előrehaladás az eredeti kérés válaszfolyamában marad

A szervereket bárki fejlesztheti, hogy speciális funkciókkal bővítse a modellek képességeit; helyi és távoli telepítést egyaránt támogatnak.

### 4. Szerverprimitívek

A Model Context Protocolban működő szerverek ((MCP)) három alapvető **primitívet** biztosítanak, amelyek meghatározzák a kliensek, hostok és nyelvi modellek közötti gazdag interakciók alapvető építőelemeit. Ezek a primitívek adják meg a protokollon keresztül elérhető kontextuális információk és műveletek típusait.

Az MCP-szerverek az alábbi három alapvető primitív tetszőleges kombinációját tehetik elérhetővé:

#### Erőforrások

**Az erőforrások** olyan adatforrások, amelyek kontextuális információkat biztosítanak az AI-alkalmazások számára. Statikus vagy dinamikus tartalmat képviselnek, amely javíthatja a modell megértését és döntéshozatalát:

- **Kontextuális adatok**: Strukturált információk és kontextus az AI-modellek számára
- **Tudásbázisok**: Dokumentumtárak, cikkek, kézikönyvek és kutatási tanulmányok
- **Helyi adatforrások**: Fájlok, adatbázisok és helyi rendszerinformációk  
- **Külső adatok**: API-válaszok, webszolgáltatások és távoli rendszerek adatai
- **Dinamikus tartalom**: Valós idejű adatok, amelyek a külső körülmények változásával frissülnek

Az erőforrásokat URI-k azonosítják; a felfedezésük az `resources/list` az adatok lekérése pedig a `resources/read` metódusok segítségével történik:

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Ezek az URI-k szemléltető azonosítók, nem az adott rendszerek elérésére irányuló kérések.
A paraméterezett erőforrásokat a következővel hirdetik meg: `resources/templates/list`.
A host választja ki, mely erőforrástartalmak kerüljenek be a modell kontextusába.

#### Promptok

**A promptok** újrafelhasználható sablonok, amelyek segítenek a nyelvi modellekkel folytatott interakciók strukturálásában. Szabványosított interakciós mintákat és sablonalapú munkafolyamatokat biztosítanak:

- **Sablonalapú interakciók**: Előre strukturált üzenetek és beszélgetésindítók
- **Munkafolyamat-sablonok**: Gyakori feladatok és interakciók szabványosított lépései
- **Néhány példán alapuló minták**: Példákkal illusztrált sablonok a modell utasításaihoz
- **A host által kiválasztott utasítások**: A host által a modell kontextusába illeszthető sablonok; ezek nem teszik lehetővé, hogy a szerver felülírja a host rendszerutasításait
- **Dinamikus sablonok**: Meghatározott kontextusokhoz igazodó, paraméterezett promptok

A promptok támogatják a változóhelyettesítést, és a következőn keresztül fedezhetők fel: `prompts/list` lekérésük pedig a következővel történik: `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Ez szemléltető sablonszöveg, nem MCP-üzenet a protokollon, és nem kötelező
interpolációs szintaxis. Az argumentumok helyettesítését a szerver valósítja meg; a felhasználó
jellemzően a hoston keresztül választ promptot.

#### Eszközök

**Az eszközök** végrehajtható függvények, amelyek használatát a modell javasolhatja. A host érvényesíti a szabályzatot és ellenőrzi a hozzájárulást, majd az MCP-kliense elküldi a hívást a szervernek. Az eszközök az MCP-ökoszisztéma „igéit” jelentik:

- **Végrehajtható függvények**: Meghatározott paraméterekkel meghívható, elkülönült műveletek
- **Külső rendszerek integrációja**: API-hívások, adatbázis-lekérdezések, fájlműveletek és számítások
- **Egyedi azonosítás**: Minden eszköz egyedi névvel, leírással és paramétersémával rendelkezik
- **Strukturált bemenet/és kimenet**: Az eszközök ellenőrzött paramétereket fogadnak, és strukturált, típusos válaszokat adnak vissza
- **Műveleti képességek**: Lehetővé teszik a modellek számára valós műveletek végrehajtását és élő adatok lekérését

Az eszközök paramétereit JSON Schema határozza meg az érvényesítéshez; felfedezésük a `tools/list` segítségével, végrehajtásuk pedig a `tools/call`útján történik. Az eszközök **ikonokat** is tartalmazhatnak kiegészítő metaadatként, a jobb felületi megjelenítés érdekében.

**Eszközannotációk**: Az eszközök viselkedési annotációkat támogatnak (például: `readOnlyHint`, `destructiveHint`) amelyek leírják a kívánt viselkedést. Ezek nem megbízható útmutatások, nem adnak engedélyt, és nem bizonyítják a biztonságosságot.

Ez a fogalmi eszközdefiníció protokolladat, nem SDK-regisztrációs hívás:

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

A szerver a saját
megvalósításában ellenőrzi az argumentumokat, és alkalmazza a kihagyott argumentumok alapértelmezett értékeit; a JSON Schema `default` annotáció nem tölti ki az értékeket.
Amikor MCP-eszközöket alakítasz át egy modellszolgáltató számára, őrizd meg a teljes
`inputSchema`sémát, beleértve a `$defs`hivatkozásokat és az összetételi kulcsszavakat is. Ne
építsd újra pusztán a `properties` és a `required`alapján. Ha a szolgáltató nem
támogat egy sémafunkciót, jelezd ezt a korlátozást ahelyett, hogy észrevétlenül elhagynád a
megkötéseket. Akkor is tartsd meg a szerveroldali ellenőrzést, ha a host szintén ellenőriz.
Lásd a végső [eszközsémára vonatkozó szabályokat](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Kliensprimitívek

A Model Context Protocolban ((MCP)), **a kliensek** olyan primitíveket tehetnek elérhetővé, amelyek segítségével a szerverek további képességeket kérhetnek a hostalkalmazástól. Ezek a kliensoldali primitívek gazdagabb, interaktívabb szervermegvalósításokat tesznek lehetővé, amelyek hozzáférhetnek az AI-modellek képességeihez és a felhasználói interakciókhoz.

### Sampling

> **Az MCP-ben elavulttá nyilvánítva `2026-07-28`:** A Sampling kompatibilitási célból továbbra is elérhető,
> de az új megvalósításoknak közvetlenül egy LLM-szolgáltató API-jával
> kell integrálódniuk. Az első, 2027. július 28-án vagy azt követően
> kiadott specifikációváltozatban eltávolítható. Lásd:
> [Az MCP változásai: a 2026-07-28-as specifikáció](./mcp-2026-07-28.md).

**A Sampling** lehetővé teszi a szerverek számára, hogy nyelvimodell-kiegészítéseket kérjenek a kliens AI-alkalmazásától. Ez a primitív lehetővé teszi a szerverek számára, hogy saját modellfüggőségek beágyazása nélkül férjenek hozzá az LLM-ek képességeihez:

- **Modelltől független hozzáférés**: A szerverek úgy kérhetnek kiegészítéseket, hogy nem kell LLM SDK-kat beágyazniuk vagy a modellhozzáférést kezelniük
- **Kéréshez kötött AI**: A szerver egy támogatott klienskérés kezelése közben kiegészítést kérhet, a host szabályzatának megfelelően
- **Rekurzív LLM-interakciók**: Támogatja az összetett eseteket, amelyekben a szervereknek AI segítségére van szükségük a feldolgozáshoz
- **Dinamikus tartalomgenerálás**: Lehetővé teszi a szervereknek, hogy a host modelljével kontextuális válaszokat hozzanak létre
- **Eszközhívások támogatása**: A szerverek megadhatnak `tools` és `toolChoice` paramétereket, hogy a kliens modellje eszközöket hívhasson meg a Sampling során

Ebben a változatban a kompatibilitási Sampling az `sampling/createMessage` MCP-kérést
egy `InputRequiredResult`üzenetbe ágyazza; nem önálló szerver-kliens RPC.

### Roots

> **Az MCP-ben elavulttá nyilvánítva `2026-07-28`:** A Roots kompatibilitási célból továbbra is elérhető,
> de az új megvalósításoknak könyvtárakat vagy fájlokat kell átadniuk a következőn keresztül
> eszközparaméterekre, erőforrás-URI-kra vagy kiszolgálókonfigurációra. A Roots eltávolítható
> a 2027. július 28-án vagy azt követően kiadott első specifikációs felülvizsgálatban. Lásd:
> A
> [A MCP 2026-07-28-as specifikációjának változásai](./mcp-2026-07-28.md).

**A Roots** szabványos módot biztosít az ügyfelek számára a fájlrendszer azon
helyeinek azonosítására, amelyek relevánsak a kiszolgálók számára:

- **Fájlrendszerre vonatkozó jelzések**: A kérés szempontjából releváns könyvtárak és fájlok azonosítása
- **Elkülönült engedélyezés**: Nem ad hozzáférést, és nem érvényesít biztonsági határt
- **Kérésenkénti képesség**: Az ügyfelek a kérés metaadataiban jelzik a Roots támogatását
- **URI-alapú azonosítás**: A Roots `file://` URI-k segítségével azonosítja az elérhető könyvtárakat és fájlokat

Az MCP-ben `2026-07-28`a kiszolgáló `roots/list` útján kér
`InputRequiredResult` egy támogatott ügyfélkérés feldolgozása közben. Az ügyfél
az eredeti kérés újbóli elküldésekor adja vissza a gyökereket.

### Elicitation

**Az Elicitation** lehetővé teszi a kiszolgálók számára, hogy az ügyfél felületén keresztül további információt vagy megerősítést kérjenek a felhasználóktól:

- **Felhasználói adatbekérés**: A kiszolgálók szükség esetén további információt kérhetnek az eszköz végrehajtásához
- **Megerősítési párbeszédablakok**: A felhasználó jóváhagyásának kérése érzékeny vagy jelentős hatású műveletekhez
- **Interaktív munkafolyamatok**: Lépésenkénti felhasználói interakciók létrehozásának lehetővé tétele a kiszolgálók számára
- **Dinamikus paramétergyűjtés**: Hiányzó vagy nem kötelező paraméterek bekérése az eszköz végrehajtása közben

Az Elicitation a `elicitation/create` metódust használja egy
`InputRequiredResult` részeként, hogy az ügyfél felületén keresztül gyűjtsön felhasználói adatokat.
A gazdagépnek jeleznie kell a megfelelő elicitation-képességet. A kérést elutasíthatja
vagy megszakíthatja, és a kiszolgáló nem feltételezheti, hogy újrapróbálkozás történik. Az űrlapos elicitation
nem használható jelszavak, tokenek vagy más érzékeny hitelesítő adatok bekérésére.

**URL-módú elicitation**: A kiszolgálók kérhetnek külső webes interakciót.
A gazdagép ellenőrzésre megjeleníti a célcímet a felhasználónak; az interakció
befejezése önmagában nem jelent engedélyt egy nem kapcsolódó eszközművelet végrehajtására. Ebben
a felülvizsgálatban az ügyfél az eredményt az eredeti kérés újbóli elküldésével tudja meg, nem pedig
a következőn keresztül: `notifications/elicitation/complete`.

### Naplózás

> **Elavult az MCP-ben `2026-07-28`:** A naplózás továbbra is elérhető
> kompatibilitási okokból, de az új megvalósításoknak a következőt kell használniuk: `stderr` stdio esetén, illetve
> strukturált megfigyelhetőséghez. A naplózás eltávolítható
> a 2027. július 28-án vagy azt követően kiadott első specifikációs felülvizsgálatban. Lásd:
> [A MCP 2026-07-28-as specifikációjának változásai](./mcp-2026-07-28.md).

**A naplózás** lehetővé teszi, hogy a kiszolgálók strukturált naplóüzeneteket küldjenek az ügyfeleknek hibakereséshez, felügyelethez és működési áttekintéshez:

- **Hibakeresés támogatása**: Részletes végrehajtási naplók biztosítása a kiszolgálóktól a hibaelhárításhoz
- **Működésfelügyelet**: Állapotfrissítések és teljesítménymutatók küldése az ügyfeleknek
- **Hibajelentés**: Részletes hibakörnyezet és diagnosztikai információk biztosítása
- **Ellenőrzési nyomvonalak**: Átfogó naplók készítése a kiszolgálóműveletekről és döntésekről

A kompatibilitási célú naplózáshoz szükség van a következőre: `io.modelcontextprotocol/logLevel` az
eredeti kérés `_meta`mezőjében; enélkül a kiszolgáló nem bocsáthat ki
`notifications/message`. `logging/setLevel` eltávolításra került. Diagnosztikai adatokat soha ne írjon
egy stdio-kiszolgáló stdout kimenetére, mert az a protokollüzenetek számára van fenntartva.

## Információáramlás az MCP-ben

A Model Context Protocol ((MCP)) strukturált információáramlást határoz meg a gazdagépek, ügyfelek, kiszolgálók és modellek között. Ennek megértése segít tisztázni, hogyan dolgozza fel a rendszer a felhasználói kéréseket, és hogyan épülnek be a külső eszközök és adatok a modell válaszaiba.

- **A gazdagép létrehoz egy ügyfelet**
  A gazdagép stdio vagy Streamable HTTP használatával protokollügyfelet hoz létre egy kiszolgálóhoz; ez a két szabványos átviteli mód. Az egyéni átviteli módokhoz kifejezett megállapodás szükséges; a WebSocket nem szabványos MCP-átviteli mód.

- **Verzió- és képességfelderítés**
  Az ügyfél meghívhatja a `server/discover` metódust, hogy megismerje a kiszolgáló által támogatott verziókat és képességeket. Minden kérés tartalmazza a verzióját és az ügyfél képességeit a következőben: `_meta`; inicializálási kézfogással nem jön létre munkamenet.

- **Felhasználói kérés**  
  A felhasználó a gazdagéppel lép kapcsolatba ((például beír egy promptot vagy parancsot)). A gazdagép koordinálja a modellbeszélgetést; az MCP-ügyfél nem helyettesíti a gazdagépet, és nem hívja meg helyette a modellt.

- **Erőforrás vagy eszköz használata**  
  - Az ügyfél további kontextust vagy erőforrásokat kérhet a kiszolgálótól ((például fájlokat, adatbázis-bejegyzéseket vagy tudásbáziscikkeket)) a modell ismereteinek bővítésére.
  - Ha a modell eszköz használatát javasolja ((például adatok lekéréséhez vagy számítás elvégzéséhez)), a gazdagép ellenőrzi az engedélyeket és a szükséges jóváhagyásokat, mielőtt az ügyfél elküldi a nevet és az argumentumokat a kiszolgálónak.

- **Kiszolgálói végrehajtás**  
  A kiszolgáló megkapja az erőforrás- vagy eszközkérést, végrehajtja a szükséges műveleteket ((például függvényt futtat, adatbázisban keres vagy fájlt kér le)), majd strukturált formátumban visszaküldi az eredményeket az ügyfélnek.

- **Válaszgenerálás**  
  Az ügyfél visszaadja a protokoll eredményét a gazdagépnek. A gazdagép nem megbízható adatként kezeli a kiszolgáló tartalmát, és eldönti, mit vesz figyelembe a modellinterakcióban.

- **Eredmény megjelenítése**  
  A gazdagép megjeleníti a modell válaszát, valamint a felhasználó számára releváns eszköz- vagy erőforráseredményeket. Az MCP nem szabványosítja a modellszolgáltató API-ját vagy a gazdagép felhasználói felületét.

Ez az információáramlás lehetővé teszi, hogy az MCP fejlett, interaktív és kontextusérzékeny MI-alkalmazásokat támogasson a modellek és a külső eszközök, illetve adatforrások zökkenőmentes összekapcsolásával.

## A protokoll architektúrája és rétegei

Az MCP két különálló architekturális rétegből áll, amelyek együtt teljes kommunikációs keretrendszert biztosítanak:

### Adatréteg

Az **adatréteg** az MCP alapvető protokollját valósítja meg, amelynek alapja a **JSON-RPC 2.0** . Ez a réteg határozza meg az üzenetek szerkezetét, szemantikáját és interakciós mintáit:

#### Alapvető összetevők

- **JSON-RPC 2.0 protokoll**: Minden kommunikáció a metódushívásokhoz, válaszokhoz és értesítésekhez szabványos JSON-RPC 2.0 üzenetformátumot használ
- **Verziókezelés és felderítés**: Kérésenként deklarálja a protokollverziót és az ügyfél képességeit; a `server/discover` felfedi a kiszolgáló támogatását
- **Kiszolgálói primitívek**: Lehetővé teszi, hogy a kiszolgálók eszközök, erőforrások és promptok révén alapvető funkciókat biztosítsanak
- **Ügyféltől érkező bemenet**: MRTR-t használ a felhasználói adatok bekérésére (további bemenet kérése); a Sampling és a Roots elavult kompatibilitási funkcióként marad elérhető
- **Értesítések**: Elkülöníti a kéréshez kapcsolódó előrehaladást a külön bekapcsolható változásfeliratkozásoktól

#### Főbb jellemzők

- **Protokollverzió-egyeztetés**: Dátumalapú verziózást használ (YYYY-MM-DD) a kompatibilitás biztosítására
- **Képességfelderítés**: Az ügyfelek felderíthetik a kiszolgáló képességeit, és minden kérésben deklarálhatják a sajátjaikat
- **Kifejezett alkalmazásállapot**: Az állapotot szokásos argumentumokkal, például a kiszolgáló által létrehozott kosárazonosítóval kezelik, nem rejtett protokollmunkamenetekkel; az azonosító soha nem helyettesíti az engedélyezést

### Átviteli réteg

Az **átviteli réteg** kezeli a kommunikációs csatornákat, az üzenetkeretezést és az MCP-résztvevők közötti hitelesítést:

#### Támogatott átviteli mechanizmusok

1. **STDIO-átvitel**:
   - Sortöréssel elválasztott JSON-RPC-t használ a szabványos bemeneten/és kimeneten, közvetlen folyamatok közötti kommunikációhoz
   - Alkalmas ugyanazon a gépen futó helyi folyamatokhoz HTTP-figyelő nélkül
   - Gyakran használják helyi MCP-kiszolgálók megvalósításához

2. **Streamable HTTP-átvitel**:
   - HTTP POST-ot használ az ügyféltől a kiszolgáló felé küldött üzenetekhez  
   - JSON-t vagy kéréshez kötött Server-Sent Events ((SSE)) választ ad vissza, vagyis HTTP-n továbbított eseményfolyamot; a HTTP-ügyfeleknek mindkettőt támogatniuk kell
   - Lehetővé teszi a távoli kiszolgálók közötti hálózati kommunikációt
   - A védett távoli kiszolgálókhoz az MCP OAuth-engedélyezési specifikációját használja
   - Nincs önálló GET-eseményfolyam; a feliratkozott változások POST `subscriptions/listen` válaszfolyamot használnak

#### Átviteli absztrakció

Az átviteli réteg elrejti a kommunikáció részleteit az adatréteg elől, így minden átviteli mechanizmus ugyanazt a JSON-RPC 2.0 üzenetformátumot használhatja. Ez az absztrakció lehetővé teszi, hogy az alkalmazások zökkenőmentesen váltsanak a helyi és távoli kiszolgálók között.

### Biztonsági megfontolások

Az MCP-megvalósításoknak számos alapvető biztonsági elvet kell követniük annak érdekében, hogy a protokoll minden művelete biztonságos, megbízható interakciókat biztosítson:

- **Felhasználói beleegyezés és irányítás**: Az adatokhoz való hozzáférés vagy műveletek végrehajtása előtt a felhasználóknak kifejezett beleegyezésüket kell adniuk. Világos irányítási lehetőséget kell biztosítani számukra annak meghatározására, hogy milyen adatokat osztanak meg, és mely műveleteket engedélyezik; ezt az áttekintést és jóváhagyást támogató, intuitív felhasználói felületnek kell segítenie.

- **Adatvédelem**: A felhasználói adatokat csak kifejezett beleegyezéssel szabad hozzáférhetővé tenni, és megfelelő hozzáférés-vezérléssel kell védeni. Az MCP-megvalósításoknak védeniük kell a jogosulatlan adattovábbítás ellen, és minden interakció során biztosítaniuk kell az adatvédelmet.

- **Eszközbiztonság**: Tegye láthatóvá az elérhető eszközöket és azok meghívását, biztosítsa, hogy a felhasználók elutasíthassák őket, és kérjen megerősítést az érzékeny vagy jelentős következményekkel járó műveletekhez. Az MCP nem követel meg külön megerősítési párbeszédablakot minden híváshoz. A kiszolgálóoldali engedélyezés akkor is kötelező, ha a gazdagép jóváhagyta a hívást.

Ezek megvalósítási felelősségek, nem pedig pusztán az
MCP használata által biztosított garanciák. HTTP esetén ellenőrizze a `Origin`értékét, a helyi fejlesztési figyelőket a
loopback címhez rendelje, és hitelesítse a védett kéréseket. Lásd:
[az átviteli réteg biztonsági követelményei](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Kódpéldák: alapvető összetevők

Ezek a teljes stdio-kiszolgálók egy `add` eszközt tesznek elérhetővé. A számtani példa
determinista: nincs szükség időjárási API-ra, hitelesítő adatokra vagy modellszolgáltatói fiókra.
Mindegyik SDK kezeli a keretezést, a felderítést, a kérésenkénti metaadatokat és az eredményburkolókat.
MCP-hez konfigurált ügyfelet használjon `2026-07-28`ne pedig egy `initialize`kizárólagos ügyfelet.
Ezek referenciamegvalósítások, nem pedig a fogalmi
gyakorlathoz szükséges előfeltételek. Vezetett beállításhoz futtassa az
[első kiszolgálóról szóló leckét](../03-GettingStarted/01-first-server/README.md) ;
az biztosítja a környezetet és a tesztelési munkafolyamatot.

### .NET: attribútumok és függőséginjektálás

A .NET SDK 10 használatával hozzon létre konzolprojektet, és adja hozzá a rögzített verziójú csomagokat:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Cserélje le a `Program.cs` értékét erre:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

A következővel készítse el: `dotnet build`. Állítsa be úgy az MCP-ügyfelet, hogy elindítsa a `dotnet` fájlt, és adja meg neki
a lefordított `ConceptsServer.dll` elérési útját argumentumként. A lefordított DLL-t használja,
ne a `dotnet run` fájlt, hogy az összeállítás kimenete ne szennyezhesse a stdoutot.
Az attribútumok írják le az eszközt; a .NET általános gazdagépe regisztrálja azt, és kezeli
a kiszolgálófolyamat leállítását. Ez a .NET-gazdagépabsztrakció nem azonos az óra korábban bemutatott MI-gazdagépével.
A kifejezetten megadott protokollverzió elutasítja az örökölt inicializálást.
Források:

A [SDK v2.4.0 – rövid útmutató# és](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
a protokollverzió beállítása [Java: modern kiszolgálói funkciók](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### A Java SDK a modern protokollt a következőkre bontja:

. Egy eszközfunkció listázási műveletet
`io.modelcontextprotocol.modern`és név szerinti lekérdezést is biztosít; az átviteli réteg inicializálási
kézfogás nélkül szolgálja ki a protokollt.
JDK 25 és Maven használatával hozzon létre egy üres projektkönyvtárat, és helyezze el benne ezt:

Hozza létre a
`pom.xml` könyvtárakat a projekten belül, majd mentse ezt a következő néven:

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

Fordítsa le az osztályt, és másolja be a futásidejű függőségeit: `src/main/java` Állítsa be az ügyfelet úgy, hogy argumentumokkal indítsa el a
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

fájlt, a projekt

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

könyvtárát használva munkakönyvtárként. Linuxon és macOS-en használja a `java` helyett a `-cp`,
`target/classes;target/dependency/*`értéket osztályútvonal-elválasztóként. A funkció ellenőrzi az argumentumokat a `AddServer`kezelő futtatása előtt. Tartsa életben a folyamatot a
segítségével, amíg a stdin le nem zárul. `:` Keretrendszer-alapú Java-projekthez és összeállítási útmutatóhoz használja az
`;` első kiszolgálós Java-megoldást
Források: `start().block()` modern stdio-kiszolgálópélda

és
[érvényesített eszközfunkció](../03-GettingStarted/01-first-server/solution/java/README.md).
Python: típusjelzések és dekorátorok [Használja a Python 3.13.17-es verzióját és a hivatalos](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
csomagot, ne a különálló [külső fejlesztőtől származó](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### csomagot:

Futtassa a telepítési parancsot olyan friss pip-verzióval, amely támogatja a `mcp` funkciót, vagy
aktiválja a `fastmcp` környezetet, és futtassa a

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

parancsot `--python`Mentse ezt a következő néven:
Állítsa be az ügyfelet úgy, hogy elindítsa a virtuális környezet Python-értelmezőjét `.venv` az abszolút `python -m pip install "mcp==2.3.0"`.
elérési úttal. A típusjelzések létrehozzák az argumentum-sémát; `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

a dekorátor regisztrálja a függvényt. Ez a kiszolgáló támogatja a modern kéréseket;
az SDK a régi ügyfeleket is támogatja, ezért a lecke ellenőrzésekor kifejezetten a `server.py` beállítást használja.
Forrás:
Python SDK v2.3.0 – minimális kiszolgáló
`2026-07-28` és

kiszolgálómegvalósítás [JavaScript: sémák és kiszolgálógyár](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
Használja a Node.js 26.14.0-s verzióját. Egy üres könyvtárban telepítse a moduláris kiszolgáló [csomagot és a Zodot:](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### Mentse ezt a következő néven:

a
kiterjesztés engedélyezi az ES-modulokat

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Állítsa be az ügyfelet úgy, hogy elindítsa a `server.mjs` (fájlt az abszolút `.mjs` elérési úttal.):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

érvényesített sémát társít a megvalósításához. `node` modern kiszolgálói viselkedést választ; ebben az SDK-ban a kiszolgáló közvetlen csatlakoztatása a következőhöz `server.mjs` az örökölt módszer, még akkor is, ha egy verzió van
`registerTool` beállítva.
`serveStdio` megakadályozza a véletlen visszaállást.
`StdioServerTransport` ...
... `legacy: "reject"` ...

Források: [TypeScript SDK v2.4.0 regisztrációs példák](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
és [modern stdio belépési pont](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Próbáld ki ugyanazt a műveletet különböző nyelveken

Ha már beállítottál egy modern klienst, küldd el a következőt `server/discover`majd `tools/list`és hívd meg a következőt `add`
ezzel: `{"a": 2, "b": 3}`. Az eredménynek a következőt kell képviselnie: `5`. Az SDK-k eltérően csomagolhatják be a
primitív eredményt, ezért vizsgáld meg a `content` értékét, és ha van ilyen, a
`structuredContent` helyett, hogy feltételeznéd, hogy minden SDK ugyanazt a szöveget adja vissza.
Küldj egy nem numerikus argumentumot is, és ellenőrizd, hogy hibát jelez-e, ahelyett, hogy
sikeres összeget adna vissza. Vizsgáld meg a felderítés által támogatott verziókat és a tényleges kérés
metaadatait: egy futó folyamat önmagában nem bizonyítja, hogy milyen protokollt szolgál ki.

Mind a négy beágyazott szerver stdio-t használ, és megvárja a kliens bemenetét; ha egy
hagyományos terminálban futtatsz egyet, nem jelenik meg chatválasz. Hagyd a szabványos kimenetet kizárólag
az MCP-üzenetek számára, a diagnosztikát pedig irányítsd a szabványos hibakimenetre. Ha a kliens nem tudja elindítani a
szervert, ellenőrizd a futtatható fájlt és a szkript vagy DLL abszolút elérési útját, a munkakönyvtárat
és a telepített SDK verzióját. Ha a felderítés sikertelen, ellenőrizd, hogy a
kliens a következőt használja-e: `2026-07-28` a régebbi inicializálási kézfogás helyett.
Vizsgáld meg a szerver szabványos hibakimenetét, ne feltételezd, hogy a futó folyamat
válaszol. Irányított klienshez lásd a
[kliensleckét](../03-GettingStarted/02-client/README.md).

## Biztonság és engedélyezés

Az MCP számos beépített fogalmat és mechanizmust tartalmaz a biztonság és az engedélyezés kezelésére a protokoll egészében:

1. **Eszközengedélyek szabályozása**:  
  A kliensek minden kéréshez vagy munkafolyamathoz megadhatják, hogy a modell mely eszközöket használhatja.
  Ez csökkenti annak kockázatát, hogy a modell véletlenül hozzáférjen valamihez, de nem jelent szerveroldali hozzáférés-
  szabályozást. A szervernek minden kérésnél önállóan engedélyeznie kell a hívót.

2. **Hitelesítés**:  
  A védett távoli szerverek az MCP OAuth-engedélyezési specifikációját követik.
  Ellenőrizd, hogy a bearer tokenek a megfelelő erőforráshoz tartoznak-e, és különböztesd meg a
  hitelesítést (— vagyis hogy ki hívja a rendszert —) az engedélyezéstől (— vagyis hogy mit tehet —.).

3. **Ellenőrzés**:  
  Minden eszköz meghatározza az elvárt típusokat és korlátozásokat, a szervernek pedig végrehajtás előtt ellenőriznie kell
  az argumentumokat. A séma ellenőrzése önmagában nem akadályozza meg az injektálást:
  használj paraméterezett adatbázis-lekérdezéseket, biztonságos alfolyamat-API-kat és kifejezett elérésiút-
  korlátozásokat a megvalósításban.

4. **Sebességkorlátozás**:  
  A visszaélések megelőzése és a szerver erőforrásainak méltányos használata érdekében az MCP-szerverek
  sebességkorlátozást alkalmazhatnak az eszközhívásokra és az erőforrás-hozzáférésre. A korlátozások
  felhasználónként, hitelesítő adatonként, műveletenként vagy globálisan is érvényesíthetők.

E mechanizmusok kombinálásával az MCP biztonságos alapot nyújt a nyelvi modellek külső eszközökhöz és adatforrásokhoz való csatlakoztatásához, miközben részletes hozzáférés- és használatszabályozást tesz lehetővé a felhasználók és a fejlesztők számára.

## Protokollüzenetek és kommunikációs folyamat

Az MCP-kommunikáció strukturált **JSON-RPC 2.0** üzeneteket használ a gazdagépek, kliensek és szerverek közötti világos és megbízható interakciók elősegítésére. A protokoll különböző művelettípusokhoz meghatározott üzenetmintákat definiál:

### Alapvető üzenettípusok

#### Kérésmetaadatok és felderítés

- **Kérésenkénti metaadatok**: Minden `2026-07-28` kérés önálló egység.
  A protokollverzió és a kliens képességei a következőben `_meta` kötelezők. A kliens
  azonosítója (`clientInfo`) ajánlott, de nem kötelező: a tananyag példái konvencióként elküldik, és
  elfogadják az ezt nem tartalmazó kéréseket. Mindhárom saját maga által megadott
  kliensállítás, nem hitelesítés; soha ne engedélyezz kérést ezek alapján.
  A `identity-is-optional` lépést a
  [3.17-es protokollátviteli átiratban](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  teszteli ez.
- **`server/discover` Kérés**: Lekéri a támogatott protokollverziókat, a szerver
  azonosítóját, képességeit és bővítményeit, ha a kliensnek ezekre szüksége van.
- **Streamable HTTP-fejlécek**: A HTTP-kérések tartalmazzák a következőt: `MCP-Protocol-Version` és
  `Mcp-Method`; `tools/call`, `resources/read`, valamint a következőt is: `prompts/get` , a törzs
  `Mcp-Name`értékével, illetve az erőforrás `name` értékével összhangban. A protokollfejlécnek `uri`meg kell egyeznie a törzs verziómetaadatával.
  A protokollfejlécnek meg kell egyeznie a törzs verziómetaadatával.

A `initialize`/`notifications/initialized` kézfogás és a protokollszintű munkamenet-azonosítók a protokoll korábbi változataihoz tartoznak,
és nem részei az MCP-nek `2026-07-28`.

#### Felderítési üzenetek

- **`tools/list` Kérés**: Felderíti a szerveren elérhető eszközöket
- **`resources/list` Kérés**: Felsorolja az elérhető erőforrásokat (adatforrásokat)
- **`prompts/list` Kérés**: Lekéri az elérhető prompt sablonokat

#### Végrehajtási üzenetek

- **`tools/call` Kérés**: Végrehajt egy megadott eszközt a megadott paraméterekkel
- **`resources/read` Kérés**: Lekéri egy adott erőforrás tartalmát
- **`prompts/get` Kérés**: Lekér egy prompt sablont, opcionális paraméterekkel

#### Kliensoldali bemenetkérések

- **`elicitation/create`**: A szerver a kliensen keresztül kér bemenetet a felhasználótól
  a kliens kérésének feldolgozása közben.
- **`sampling/createMessage`**: Elavult szerverkérés LLM-kiegészítéshez.
- **`roots/list`**: Elavult szerverkérés a kliens fájlrendszer-gyökereihez.

A `2026-07-28`alatt a szerver–kliens bemenetkérések több oda-vissza fordulós
`InputRequiredResult` mintát használnak a tartós munkamenetre való támaszkodás helyett.

#### Értesítési üzenetek

A változásokról szóló értesítésekhez támogatott `subscriptions/listen` kérés szükséges, a megfelelő feliratkozási szűrővel
és visszaigazolással együtt. Ezeket nem küldi ki a rendszer
minden csatlakoztatott kliensnek:

- **`notifications/tools/list_changed`**: A szerver értesíti a klienst az eszközök változásáról
- **`notifications/resources/list_changed`**: A szerver értesíti a klienst az erőforrások változásáról  
- **`notifications/prompts/list_changed`**: A szerver értesíti a klienst a promptok változásáról

Kéréshez kötött `notifications/progress` folyamatjelző tokent igényel a
klienstől, és a létrehozó kéréshez kapcsolódik, nem a változásfeliratkozási
adatfolyamhoz. A gyorsítótárazható felderítési, listázási és erőforrás-
olvasási eredményekhez a következők szükségesek: `ttlMs` és `cacheScope`; használd a meghirdetett
frissességet, a privát gyorsítótárakat pedig az engedélyezési környezet szerint különítsd el, ne csupán
a felhasználó alapján. Ne gyorsítótárazz MRTR köztes eredményeket, illetve olyan újrapróbálkozások eredményeit, amelyek a következőt hordozzák:
`inputResponses` vagy `requestState`. Lásd:
[feliratkozások](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
és [gyorsítótárazás](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Üzenetstruktúra

Minden MCP-üzenet a JSON-RPC 2.0 formátumot követi, amely a következőket tartalmazza:

- **Kérésüzenetek**: Tartalmazzák a következőt: `id` és a következőt: `method`; a modern MCP-kérésekhez a következő is szükséges: `params._meta`, annak ellenére, hogy az alap JSON-RPC ezt `params` opcionálissá teszi
- **Válaszüzenetek**: Tartalmazzák a következőt: `id` és a következők egyikét: `result` vagy `error`  
- **Értesítési üzenetek**: Tartalmazzák a következőt: `method` és opcionálisan a következőt: `params` (nincs `id` és nem várható válasz)

A sikeres eredményobjektumokhoz a következő is szükséges: `resultType`: `"complete"` a végleges
eredményhez, vagy a következő: `"input_required"` MRTR köztes eredményhez. Ha a következő hiányzik:
`resultType` ezt `"complete"` csak a protokoll egy korábbi változatát használó szervertől fogadd el;
egy 2026-07-28-as szervernek kötelező elküldenie. A kliensnek érvénytelennek
`resultType` kell tekintenie az általa nem ismert értéket. A protokollhibák
JSON-RPC-hibát használnak `error`; az eszköz végrehajtásának sikertelensége ehelyett befejezett
eszközeredmény is lehet, a következővel: `isError: true`. Egyiket se kezeld sikeres kimenetként.

Ez a strukturált kommunikáció megbízható, nyomon követhető és bővíthető interakciókat biztosít, amelyek támogatják az olyan fejlett eseteket, mint a valós idejű frissítések, az eszközláncolás és a robusztus hibakezelés.

### Tasks-bővítmény

Az MCP-ben `2026-07-28`, a Tasks hivatalos bővítmény, nem pedig kísérleti
alapfunkció. Újratervezett `tasks/get`, `tasks/update`életciklust használ, és a
`tasks/cancel` eltávolításra került. A kísérleti `tasks/list` Tasks API nem kompatibilis visszafelé ezzel a bővítménnyel. Lásd:
`2025-11-25` Ami megváltozott az MCP-ben: a 2026-07-28-as specifikáció
[Ami megváltozott az MCP-ben: a 2026-07-28-as specifikáció](./mcp-2026-07-28.md).

**A Tasks** tartós végrehajtási burkolatot biztosít a késleltetett eredménylekéréshez és
az állapot nyomon követéséhez:

- **Hosszan futó műveletek**: Költséges számítások, munkafolyamat-automatizálás és kötegelt feldolgozás nyomon követése
- **Késleltetett eredmények**: Lekérdezheted a feladat állapotát, és lekérheted az eredményeket, amikor a műveletek befejeződnek
- **Állapotkövetés**: A feladat előrehaladásának figyelése meghatározott életciklus-állapotokon keresztül
- **Többlépéses műveletek**: Több interakción átívelő összetett munkafolyamatok támogatása

A Tasks a hagyományos MCP-kéréseket burkolja be, hogy lehetővé tegye azoknak a műveleteknek az aszinkron végrehajtását, amelyek nem fejeződhetnek be azonnal.

## Lényeges tudnivalók

- **Architektúra**: Az MCP kliens–szerver architektúrát használ, amelyben a gazdagépek több, szerverekhez irányuló klienskapcsolatot kezelnek
- **Résztvevők**: Az ökoszisztéma gazdagépekből (AI-alkalmazásokból), kliensekből (protokoll-összekötőkből)és szerverekből (képességszolgáltatókból)
- **Átviteli mechanizmusok**: A kommunikáció a stdio-t (helyi) és a Streamable
  HTTP-t (távoli); `2026-07-28` támogatja; ez utóbbi eltávolítja az önálló GET-eseményadatfolyamot
- **Alapvető primitívek**: A szerverek eszközöket (végrehajtható függvényeket), erőforrásokat (adatforrásokat)és promptokat (sablonokat)
- **tesznek elérhetővé**: Kliensprimitívek
  A felhasználói bemenetet kérő Elicitation, valamint a Sampling és a Roots csak elavult kompatibilitási funkcióként marad meg
- **Bővítmények**: A hivatalos Tasks-bővítmény tartós végrehajtási
  burkolatot biztosít a hosszan futó műveletekhez
- **Protokollalap**: A JSON-RPC 2.0-ra épül, dátumalapú verziózással
  (aktuális: `2026-07-28`)
- **Valós idejű képességek**: Támogatja az opcionális változásfeliratkozásokat és a kéréshez kötött folyamatjelző értesítéseket
- **Biztonság az első helyen**: Alapvető követelmény a kifejezett felhasználói beleegyezés, az adatvédelem és a biztonságos adatátvitel

## Gyakorlat

Gyakorlás telepítés nélkül:

1. Egy felhasználó arra kéri az asszisztenst, hogy adja össze a 2-t és a 3-at. Azonosítsd a gazdagépet, a klienst, a szervert,
   az eszközt, a bemenetet és az eredményt ebben a helyzetben.
2. Nevezz meg egy műveletet, amelyet a gazdagépnek egy jelentős következményekkel járó eszközhívás előtt el kell végeznie.
3. Tervezz egy, a saját területeden hasznos eszközt. Írd le a nevét, a bemeneti paramétereit,
   a várt kimenetét, valamint egy helyzetet, amikor a modell javasolhatja a használatát.

**Ellenőrizd a megoldásodat:** Az asszisztensalkalmazás a gazdagép, az MCP-komponense
a kliens, a számológépprogram pedig a szerver. Az `add` eszköz
bemenete `2` és `3` kimenete `5`. A gazdagépnek meg kell jelenítenie a műveletet, és megerősítést kell kérnie
ha az érzékeny vagy jelentős következményekkel jár; a szervernek ettől függetlenül
engedélyeznie kell a kérést. A saját eszközöd válasza eltérő lehet.

---

## Mi következik?

Folytasd [a 2026-07-28-as változattal](./mcp-2026-07-28.md) hogy megértsd
az aktuális kérésmodellt, és felismerd a régebbi példákat. Ezután készíts egy
[első szervert](../03-GettingStarted/01-first-server/README.md). A
[biztonsági lecke](../02-Security/README.md) az alapszintű gyakorlati
sorozat következő része.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->