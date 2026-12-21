# Ugyanazt a hívást futtatjuk két valódi replikán

> Ez a lecke a következőre épül: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ez a választható lecke a [10. labor: telepítési stratégiák](../README.md). Két
MCP-kiszolgálót indítasz külön operációsrendszer-folyamatként, eléjük teszel egy körkörös proxy-t,
és egy közös tárat adsz nekik. Ezután szándékosan leállítod az egyiket,
és ellenőrzöd, hogy a hívó fél észreveszi-e.

Képzelj el egy ruhatárat két ruhatárossal és egy közös fogassal. A sorszámod
a fogason van, nem az egyik ruhatáros emlékezetében, ezért bármelyikük ki tudja adni a
kabátodat. A ruhatáros azért ellenőrzi, hogy a sorszám a tiéd-e. Ha az egyik
szünetet tart, a másik ugyanarról a fogasról dolgozik tovább.

A helyi részre szánj 45–60 percet. Az Azure-rész opcionális.

## Amit megtanulsz

- Miért nincs szüksége egy 2026-07-28-as kiszolgálónak munkamenet-affinitásra, és mi veszi át ennek szerepét.
- Hogyan marad a kiszolgáló által kiadott fogantyú ahhoz a hívóhoz kötve, amely létrehozta,
  minden replikán.
- Hogyan lehet biztonságosan újrapróbálkozni, ha egy replika az írás végrehajtása után leáll: új JSON-RPC
  `id`, ugyanaz az alkalmazásszintű műveletkulcs, és nincs ismétlődő mellékhatás.
- Hogyan teszi lehetővé egy W3C `traceparent` - `_meta` -ban
  a különböző replikákból származó trace-ek összekapcsolását.
- Hogyan mérd a hideg és meleg késleltetést, a replikánkénti hívások és a tár
  műveleteinek számát, majd hogyan készíts ezekből költség *becslést*.
- Miért áll ellentétben egymással a hosszú `subscriptions/listen` adatfolyam és a kiszolgáló nélküli futtatási időkorlát
  .

## Előfeltételek

- Végezd el a következőt: [Állapot nélküli kérések és explicit fogantyúk](../../../03-GettingStarted/17-stateless-core/README.md).
  Ebben a laborban az alkalmazáson belüli replikák valódi folyamatokba kerülnek.
- Olvasd el a [Feliratkozások és változási események](../../../03-GettingStarted/19-subscriptions/README.md)
  részt a labor későbbi összehasonlító táblázatához.
- CPython 3.13.17 (a tanfolyam célverziója) és `mcp==2.3.0`. A rögzített futások
  alább Windows rendszeren, CPython 3.13.14-gyel készültek.
- A helyi részhez nem kell Docker, felhőfiók, modell-API vagy hitelesítő adat.

## Hogyan áll össze a tesztkörnyezet

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| Fájl | Szerep |
| --- | --- |
| `server.py` | Egy replika. Állapot nélküli Streamable HTTP `MCPServer` JSON-válaszokkal. Eszközök: `create_basket`, `add_item`, valamint `view_basket`. A bearer tokent egy principalhez rendeli, hozzáadja a `x-replica` és `x-replica-pid` válaszfejléceket, és elérhetővé teszi a következőt: `/healthz`. |
| `balancer.py` | Egy kis, körkörös fordított proxy. Soha nem rögzít egy hívót egy replikához. Ha nem tud csatlakozni, megpróbálja a következő replikát. Ha egy replika a kérés elküldése után áll le, a következőt adja vissza: `502` a következővel: `x-upstream-error: after-send`, mert nem tudhatja, hogy az eszköz végrehajtotta-e a műveletet. |
| `fleet.py` | Mindkét replikát és a terheléselosztót ideiglenes loopback portokon indítja el, megvárja a `/healthz` határidőn belüli megjelenését, és leállít vagy újraindít egy replikát. |
| `client.py` | Lefuttatja a forgatókönyvet, rögzíti, melyik replika szolgálta ki az egyes kéréseket, biztonságosan újrapróbálkozik, majd kiírja a méréseket. |
| `cost_estimate.py` | A mért értékekből címkézett költségbecslést készít. |
| `test_two_replicas.py` | Hét teszt, amelyek igazolják az invariánsokat. |
| `Dockerfile`, `../infra/` | Opcionális Azure Container Apps-telepítés. A tanfolyam szerzői nem futtatták. |

A terheléselosztó külön folyamat, nem a kliensoldali körkörös elosztás része. Egy
kliensoldali ciklus maga is kiválaszthatná a replikákat, de akkor a kliensnek tudnia
kellene a replikákról, éppen arról, amit egy valódi terheléselosztó elrejt. Proxy használatakor
a kliens egyetlen URL-t lát, ahogyan Azure-ban is látná.

## Futtatás

A tárház gyökeréből:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOS vagy Linux rendszeren használd a `python3` parancsot, ha a `python` nincs az elérési útvonalon.

### Várható kimenet

A folyamat-azonosítók, portok, trace-azonosítók és időmérések minden futtatáskor eltérnek. A replika
sorrendje a következővel is kezdődhet: `B`. Ez egy rögzített futásból származik:

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

Minden `[A#9:502 -> B#10:200]` nyomvonal felsorolja a replikát, a JSON-RPC `id`-t és
az egyes próbálkozások HTTP-állapotát. Egy leállított folyamat Windows-kilépési kódja
`1`. A kilépési kód `70` a teszthooktól származik, amely azután állítja le a replikát, hogy az
végrehajtotta a műveletet.

## Miért nincs szükség munkamenet-affinitásra

A specifikáció állapot nélküli protokollá teszi az MCP-t. A
[Állapot nélküliség](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
szerint a kiszolgálók **NEM** KELL, HOGY
megköveteljék, hogy a kliens ugyanazt a kapcsolatot vagy folyamatot használja újra, a kéréseken átívelő állapotot pedig **KELL** egy olyan explicit
azonosítóval hivatkozni, amelyet a kliens minden kérésben elküld. A
[Streamable HTTP átviteli mód](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
megszüntette a protokollszintű munkameneteket, így nincs olyan `Mcp-Session-Id` , amely alapján útvonalat kellene választani.

Ez két feladatot hagy a kódodra:

1. **Az állapotot a folyamaton kívül tárold.** Mindkét replika ugyanazt az SQLite-fájlt nyitja meg.
   Minden eszközhívás külön rövid tranzakciót nyit, az írások pedig a
   `BEGIN IMMEDIATE`használatával történnek, így a két folyamat soha nem keveri össze a félbemaradt írásokat.
2. **Minden fogantyú használatakor ellenőrizz jogosultságot.** `create_basket` egy
   kiszámíthatatlan `basket_id`értéket ad vissza, a tár pedig feljegyzi a tulajdonos principaljét.
   A tároló `view_basket` és `add_item` lekéri a kosarat *és* a tulajdonost. bob
   ugyanazt a `Basket unavailable` választ kapja más kosarára, mint egy nem létező
   kosárra, így a hiba nem erősíti meg, hogy a fogantyú
   valóban létezik.

Mivel mindkét feladatot a kód és az adatok kezelik, az Azure Container Apps munkamenet-affinitásának
[beállítása](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
az alapértelmezett értéken marad: `none`.

## Replika újraindítása az állapot megőrzésével

`fleet.kill("A")` befejezi az A replika folyamatát. A terheléselosztó csatlakozási kísérlete
meghiúsul, ezért a kérést a B replikához küldi, amely beolvassa a kosarat a tárból.
`fleet.restart("A")` új folyamatot indít új folyamat-azonosítóval és új
porttal, a terheléselosztó pedig megkapja az új címet. Az újraindított A ezután olyan
kosarat szolgál ki, amelynek létrehozását nem is látta. Ez a horizontális skálázás tulajdonsága: egyik replika
sem birtokol semmit.

## Újrapróbálkozás ismétlődő mellékhatás nélkül

A veszélyes hiba az, amikor egy replika végrehajtja a műveletet, majd azelőtt leáll, hogy
válaszolna. A teszthook pontosan ezt teszi a `cheese` hívással:

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

Két szabály teszi biztonságossá az újrapróbálkozást:

- **Minden próbálkozáshoz új JSON-RPC `id` azonosító.** Az `id` csak a válaszokat párosítja
  a kéréseikkel. A specifikáció előírja, hogy különbözzön minden olyan kéréstől,
  amelyre a küldő még választ vár, de nem mond semmit arról, hogy a művelet
  már megtörtént-e. Az SDK minden próbálkozáshoz új `id` azonosítót hoz létre, ezért ne
  használd az `id` értéket az ismétlődések felismerésére.
- **Ugyanaz a műveletkulcs ugyanahhoz a szándékhoz.** `add_item` tartozzon, és
  `create_basket` követelj meg egy `operation_key`értéket. A tár minden kulcsot principalenként elment, az argumentumok ujjlenyomatával és az eredménnyel együtt, ugyanabban a
  tranzakcióban, mint a módosítást. Az azonos argumentumokkal érkező ismétlés a
  tárolt eredményt adja vissza, a következővel:
  . Az olyan ismétlést, amelyben `replayed: true`eltérő *argumentumok vannak,* a rendszer
  visszautasítja ezzel: `Operation key already used for a different request`.

`client.py` csak olvasási eszközöknél vagy műveletkulcsot tartalmazó hívásoknál próbálkozik újra.
A kulcsok és a kosarak lejárnak, így a tár mérete korlátozott marad.

## Trace-ek összekapcsolása a replikák között

A specifikáció a `traceparent`, `tracestate`és a `baggage` kulcsokat tartja fenn
a [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context számára. `client.py` egy trace-azonosítót küld a teljes `cheese`
művelethez, és minden próbálkozáshoz új span-azonosítót:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

A terheléselosztó naplózza az általa továbbított trace-azonosítót, minden replika pedig egy JSON
`tool_call` naplósort ír a következőkkel: `trace_id`, `parent_span_id`, `jsonrpc_id`, valamint
`operation_key`. A várt kimenetben az A replika naplózza a végrehajtott
próbálkozást, a B replika pedig az újrajátszást, mindkettőt a következő trace-azonosító alatt:
`ba68082fee58d280957fa593d06a6a0d`. Keress rá erre az azonosítóra, és mindkét span-t megtalálod.
A hibás `traceparent` figyelmen kívül marad, a replika pedig új trace-et indít.

Ez a labor naplósorokat ír OpenTelemetry span-ek exportálása helyett, így
gyűjtő nélkül is elolvashatod őket. A mezőnevek megfelelnek azoknak, amelyeket egy
exportáló küldene.

## Késleltetés, hívások és tárolóműveletek mérése

A késleltetési táblázatban replikánként egy sor szerepel *folyamatonként,*, így az újraindított replika
új sort kap:

- **Indítási idő (ms)**: a folyamat indításától addig, amíg egészséges `/healthz`.
- **Hideg (ms)**: az első MCP-kérés, amelyet az adott folyamat kiszolgált.
- **Meleg p50 (ms)**: a többi kérés mediánja.
- **Kérések** és **tárolóműveletek**: száma, amelyet a kliens, az egyes replikák
  útvonala `/stats` és a naplósorok számolnak. A tesztek ellenőrzik, hogy ez a
  három érték egyezik.

Ezek egy gépen mért loopback értékek. Megmutatják, mire megy el az idő,
például az interpreter indulására, de nem felhőbeli késleltetést mérnek. A tesztek
invariánsokat, nem időkorlátokat ellenőriznek: mindkét replika kiszolgált kéréseket, az állapot pedig megmaradt.

## Költségbecslés a mért adatokból

`cost_estimate.py` egy **becslés,**, amelyet mérnöki gyakorlatként jelölünk. Ez
nem számla, árlista vagy protokollkövetelmény:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

A tanfolyam nem tartalmaz árakat, mert ezek változnak, és régiótól, valamint
pénznemtől függenek. Másold a `prices.example.json` fájlt a `prices.json`fájlba, töltsd ki az egységárakat a hivatkozott Azure-árazási oldalak alapján, majd futtasd:
A becslés olyan vCPU- és memóriaméretekkel számol, amelyek megfelelnek a

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

beállításnak. Nem `infra/main.bicep`vonja le a havi ingyenes keretet, mert azt az előfizetésed minden alkalmazása megosztja. Az egyenes arányú skálázás nagy terhelésű alkalmazásnál túlbecsüli a számítási költséget,
alábecsüli viszont akkor, amikor a
inaktív replikákat is futva tartja, ezért ha telepítesz, hasonlítsd össze
valós értékekkel. `minReplicas` Hosszú életű adatfolyamok és üzemeltetési korlátok
A rövid eszközhívások szinte bármilyen gazdagépen működnek. Egy

## adatfolyam

más: egyetlen kérésről van szó, amelynek válasza nyitva marad. `subscriptions/listen` Kérdés
Protokoll

| Azure Container Apps | `subscriptions/listen` (Azure Functions, HTTP-trigger) | Mennyi ideig tarthat egy kérés? | Nincs protokollszintű maximum. Az adatfolyam addig marad nyitva, amíg a kliens le nem mondja, a kiszolgáló le nem zárja, vagy az átviteli kapcsolat meg nem szakad. |
| --- | --- | --- | --- |
| Bejövő forgalom | kérések időkorlátja 240 másodperc | . A számlázott dedikált munkaterület-profilt használó Premium bejövő forgalom egy [4–30 perces inaktivitási időkorlátot biztosít](https://learn.microsoft.com/azure/container-apps/ingress-overview)(alapértelmezés szerint 4 perc). [A HTTP-triggerű függvénynek](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (230 másodpercen). | belül kell válaszolnia, bármelyik csomagban. Ezt követően a hívó fél [választ kap,](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) miközben a függvény tovább fut. `502` Külön végrehajtási korlát |
| Nincs. | Nincs kérésenkénti korlát a bejövő forgalom időkorlátján túl. A replikák addig futnak, amíg nem skálázódnak le. | Függvény-időkorlát: Consumption esetén alapértelmezés szerint 5 perc, legfeljebb 10 perc. Flex Consumption, Premium és Dedicated esetén alapértelmezés szerint 30 perc. | Mi történik, ha az adatfolyam váratlanul véget ér? |
| Az | átvitel befejezési eredmény nélkül lezárul [. A kliens újracsatlakozhat, ismét el kell küldenie a](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation)kérést, és le kell kérnie az aktuális állapotot, mert az elmulasztott értesítések nem játszódnak le újra. `subscriptions/listen` Ugyanazok a protokollszabályok. A leskálázás vagy egy új revízió is lezárhatja a nyitott adatfolyamokat. | Ugyanazok a protokollszabályok, de sokkal gyakrabban érvényesülnek. | Megfelelőség ehhez a laborhoz |
| Nincs használatban. A labor eszközei rövid hívások. | Jó választás rövid hívásokhoz. Hosszú adatfolyamokhoz újracsatlakozó és újralekérdező kliens kell. | Rövid hívásokhoz megfelelő. Egy hosszú életű figyelő adatfolyam nem fér bele a HTTP-időkorlátba. | Az üzemeltetési korlátok platformtulajdonságok. Az, hogy elfogadhatók-e a gyakori újracsatlakozások, |

mérnöki gyakorlat, nem protokollkövetelmény. Azt, hogy a Container Apps 240 másodperces
korlátja megszakít-e egy folyamatosan eseményeket küldő adatfolyamot, itt
nem ellenőriztük. Mielőtt erre támaszkodnál, teszteld a saját telepítéseden.
Opcionális: takarékos telepítés Azure Container Apps-be

## NEM ELLENŐRZÖTT telepítés

> [!IMPORTANT]
> **A tanfolyam szerzői lefordították és lintelték a.** fájlt
> `infra/main.bicep` a Bicep CLI 0.49.2-vel, de nem készítették el a konténerképet, és
> telepíted. A lépések számlázható erőforrásokat hoznak létre: egy Basic
> konténer-beállításjegyzéket, egy tárfiókot, egy Log Analytics-munkaterületet és egy
> konténeralkalmazást. A költségkeret riasztásokat küld, de nem állítja le a költést, a költségadatok
> pedig 8–24 órát is késhetnek. Ha végeztél, bonts le mindent.

`infra/main.bicep` kicsiben tartja a telepítést:

- `minReplicas: 0` alapértelmezés szerint, így az alkalmazás [nullára skálázódik](https://learn.microsoft.com/azure/container-apps/scale-app)
  és üresjáratban nincs használati díja.
- `maxReplicas: 2`, a sablon által megengedett legnagyobb érték.
- Munkamenet-affinitás `none`, egyetlen revíziós mód, valamint replikánként 0,25 vCPU és 0,5 GiB
  memória.
- Napi betöltési korlát és 30 napos megőrzés a Log Analyticsben.
- Havi költségkeret-riasztások a tényleges költség 50%-ánál és 90%-ánál, valamint az előre jelzett
  költség 100%-ánál.
- A lemezkép lekérése felügyelt identitással történik, a véletlenszerű bearer tokenek pedig
  titokként kerülnek átadásra. A kiszolgáló nem indul el loopback címen kívül a nyilvános teszt
  tokenekkel.

> [!WARNING]
> A sablon egy Azure Files-megosztásról csatolja az SQLite-fájlt. Így
> a gyakorlat csak egy mozgó alkatrészből áll, az SQLite hálózati fájlrendszeren keresztüli használata azonban
> csak alacsony párhuzamosság mellett biztonságos, lásd
> [az SQLite saját útmutatóját](https://www.sqlite.org/useovernet.html). Valódi
> forgalom esetén ugyanazt a tárolási szerződést egy felügyelt adatbázisban valósítsd meg.

Telepíts a PowerShell 7 és az Azure CLI használatával. `az acr build` a lemezképet az
Azure-ban készíti el, így nincs szükséged Dockerre:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

A szkript kiírja az MCP URL-címét, és beállítja a `TWO_REPLICAS_TOKEN` és a
`TWO_REPLICAS_BOB_TOKEN` értékét a PowerShell-munkamenetben anélkül, hogy kiírná őket.

Két bemelegített replika méréséhez csak a mérés idejére emeld meg a minimumot:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Hidegindítás méréséhez várd meg, amíg az alkalmazás nullára skálázódik. A visszaskálázás
egy várakozási idő után történik, ezért ellenőrizd a következővel:
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Ezután futtasd újra az ügyfelet. Az első kérés tartalmazza a replika indulási idejét.

A replikák nevei a `CONTAINER_APP_REPLICA_NAME` környezeti változóból származnak.
A tárolási műveletek és a nyomkövetési korreláció innen származnak:
[konzolnaplók a Log Analyticsben](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

A tényleges költséget az Azure Portalon mérd meg: nyisd meg a **Költségkezelést** > **Költség
elemzést**, állítsd be hatókörként az erőforráscsoportot, csoportosíts **mérőszám szerint**, és használj
napi részletességet. Hasonlítsd össze a `cost_estimate.py` kimenetével, és módosítsd
a feltételezéseidet. Várj egy napot, amíg megérkeznek az adatok.

Bontsd le az összes erőforrást:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

A második parancs kiírja, hogy `false` amikor a törlés befejeződik.

## Ellenőrzés

Futtasd a teszteket innen: `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Elvárt eredmény: `7 passed`. Minden teszt elindítja a replikák saját párját, ezért a
tesztcsomag egy-két percig tart. A késleltetési táblázat megjelenítéséhez add hozzá a `-s` kapcsolót.

| Kritérium | Teszt |
| --- | --- |
| A hívások felváltva két folyamatra érkeznek, és az egyik replikán létrehozott kezelő a másikon is használható munkamenet-fejléc nélkül | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Egy másik identitást a rendszer mindkét replikán elutasít, a token nélküli kérés pedig a következő hibát kapja: `401` | `test_other_principal_is_denied_on_either_replica` |
| Állítsd le azt a replikát, amelyik létrehozott egy kezelőt, folytasd a munkát a másikon, indítsd újra az elsőt, majd olvasd be ugyanazt az állapotot mindkettőn; a bob továbbra is tiltva van | `test_recycling_a_replica_preserves_authorized_state` |
| A véglegesítés utáni összeomlást a rendszer új JSON-RPC-vel `id` és ugyanazzal a műveleti kulccsal próbálja újra, így nem jön létre ismétlődő elem; a kulcs eltérő argumentumokkal való újbóli használata elutasításra kerül | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Egy nyomkövetési azonosító kapcsolja össze a terheléselosztót és mindkét replikát; egy hibás `traceparent` új nyomkövetést indít | `test_traceparent_correlates_spans_across_replicas` |
| A hideg és bemelegített késleltetés, a replikánkénti kérések és a tárolási műveletek mérése háromféle módon történik, majd egy feliratozott becslésbe kerül | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| A loopbackon kívül elérhető replika elutasítja a nyilvános teszttokeneket | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Ellenőrizd a tudásodat:

- Miért tud a terheléselosztó átállni kapcsolódási hiba esetén, de miért nem tudja ezt megtenni, ha már
  elküldte a kérést?
- Mi történne, ha az újrapróbálkozás során ugyanazt a műveleti kulcsot használnánk, de megváltoztatnánk az
  elemet?
- A táblázat mely értékei változnának meg az Azure-ban, és melyek maradnának
  ugyanazok?

## Források és eredet

Specifikáció (2026-07-28):

- [Állapotmentesség](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  és [`_meta` nyomkövetési környezet](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Streamable HTTP-átvitel](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Feliratkozások és megszakítás](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([kiadás](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, valamint `streamable_http_app()` a következővel:
  `stateless_http=True` és `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` továbbítja az ügyfél `_meta`adatait, beleértve a következőket:
  `traceparent`: `src/mcp/server/mcpserver/context.py` és
  `src/mcp/server/context.py`.
- Minden kéréshez új JSON-RPC `id` üzenet tartozik: `src/mcp/shared/jsonrpc_dispatcher.py`.
- A `502` a terheléselosztóból a következőként jelenik meg: `MCPError` hibakóddal `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, a Microsoft Learn oldalán:

- [Bejövő forgalom áttekintése](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [munkamenet-affinitás](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  és [környezeti bejövőforgalom-beállítások](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Skálázási szabályok és replikakorlátok](https://learn.microsoft.com/azure/container-apps/scale-app),
  [állapotellenőrző próbák](https://learn.microsoft.com/azure/container-apps/health-probes),
  és [Azure Files-tárhelycsatolások](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Számlázás és ingyenes keret](https://learn.microsoft.com/azure/container-apps/billing)
  és [beépített környezeti változók](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions időkorlátai](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  és [HTTP-triggerkorlátok](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Költségkeretek létrehozása](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  és [a Log Analytics napi korlátja](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Árak: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), valamint
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

A kurzus szerzői összeállították és lintelték a `infra/main.bicep` (Bicep CLI 0.49.2-t,
figyelmeztetés nélkül) és hibamentesen elemezték a `infra/deploy.ps1` fájlt. Nem ellenőrizték: a sablon
telepítését, a lemezkép összeállítását, a telepítési szkript futtatását,
az SQLite-zárolást az Azure Files szolgáltatásban, a költségkeret törlését, a KQL-lekérdezéseket, a tényleges költséget,
valamint azt, hogyan kezelik a Container Apps vagy a Functions a hosszú `subscriptions/listen`
adatfolyamot.

## Mi következik?

Térj vissza a [10. laborhoz, a telepítési stratégiákhoz](../README.md), vagy olvasd el, hogyan
[skálázható egy állapotmentes MCP-alkalmazás](../../../05-AdvancedTopics/mcp-scaling/README.md)
éles használatra szánt mintákért.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->