# Spustite rovnaké volanie na dvoch skutočných replikách

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tento voliteľný modul rozširuje [laboratórium 10, stratégie nasadenia](../README.md). Začnete tým, že spustíte
dva servery MCP ako samostatné procesy operačného systému, pred ne umiestnite proxy s round-robin rozdeľovaním
a poskytnete im jedno spoločné úložisko. Potom jeden zo serverov zámerne
vypnete a overíte, že si to volajúci nevšimne.

Predstavte si šatňu s dvoma šatniarmi a jedným vešiakom. Číslo lístka je
na vešiaku, nie v pamäti šatníka, takže kabát môže vydať ktorýkoľvek z nich.
Šatník však stále kontroluje, či lístok patrí vám. Ak si jeden šatník
urobí prestávku, druhý pokračuje v práci s tým istým vešiakom.

Na lokálnu časť si vyhraďte 45 – 60 minút. Časť s Azure je voliteľná.

## Čo sa naučíte

- Prečo server z 2026-07-28 nepotrebuje pripútanie relácie a čo ho nahrádza.
- Ako zostáva identifikátor vydaný serverom naviazaný na volajúceho, ktorý ho vytvoril, na
  každej replike.
- Ako bezpečne opakovať požiadavku, keď replika zlyhá po potvrdení zmeny: nové JSON-RPC
  `id`, rovnaký kľúč operácie aplikácie a žiadny duplicitný vedľajší účinok.
- Ako stopa W3C `traceparent` v `_meta` umožňuje spájať rozsahy z rôznych
  replík.
- Ako merať latenciu pri studenom a opakovanom spustení, počet volaní na repliku a operácie úložiska a potom previesť tieto počty na
  odhady nákladov *nákladov*.
- Prečo dlhý prúd údajov `subscriptions/listen` a časové limity bezserverovej platformy ťahajú
  každý iným smerom.

## Predpoklady

- Dokončite časť [bezstavové požiadavky a explicitné identifikátory](../../../03-GettingStarted/17-stateless-core/README.md).
  V tomto laboratóriu presuniete repliky z procesov v pamäti do skutočných procesov.
- Prečítajte si časť [odbery a udalosti zmien](../../../03-GettingStarted/19-subscriptions/README.md)
  kvôli porovnávacej tabuľke neskôr v tomto laboratóriu.
- CPython 3.13.17 (cieľovú verziu kurzu) a `mcp==2.3.0`. Zaznamenané spustenia
  nižšie používali CPython 3.13.14 v systéme Windows.
- Na lokálnu časť nepotrebujete Docker, cloudový účet, API modelu ani prihlasovacie údaje.

## Ako do seba zapadajú súčasti testovacieho prostredia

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

| Súbor | Úloha |
| --- | --- |
| `server.py` | Jedna replika. Bezstavový Streamable HTTP `MCPServer` s odpoveďami JSON. Nástroje `create_basket`, `add_item`, a `view_basket`. Mapuje token nositeľa na identitu používateľa, pridáva `x-replica` a `x-replica-pid` hlavičky odpovedí a poskytuje `/healthz`. |
| `balancer.py` | Malá reverzná proxy s round-robin rozdeľovaním. Nikdy nepripúta volajúceho ku konkrétnej replike. Ak sa nedokáže pripojiť, skúsi ďalšiu repliku. Ak replika zlyhá po odoslaní požiadavky, vráti `502` s `x-upstream-error: after-send`, pretože nevie, či nástroj potvrdil zmenu. |
| `fleet.py` | Spustí obe repliky a vyvažovač na dočasných portoch loopback, čaká na `/healthz` s časovým limitom a repliku ukončí alebo reštartuje. |
| `client.py` | Spustí scenár, zaznamená, ktorá replika obslúžila každú požiadavku, bezpečne opakuje požiadavky a vypíše namerané hodnoty. |
| `cost_estimate.py` | Z nameraných počtov vytvorí označený odhad nákladov. |
| `test_two_replicas.py` | Sedem testov, ktoré overujú invarianty. |
| `Dockerfile`, `../infra/` | Voliteľné nasadenie do Azure Container Apps. Autori kurzu ho nespustili. |

Vyvažovač je samostatný proces, nie round-robin logika na strane klienta. Klientský
cyklus by si mohol vyberať repliky sám, ale klient by potom o replikách vedel,
čo práve skutočný vyvažovač záťaže pred klientom skrýva. Pri použití proxy
klient vidí jednu URL, rovnako ako v Azure.

## Spustenie

V koreňovom adresári repozitára spustite:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

V systéme macOS alebo Linux použite `python3` ak `python` nie je v ceste.

### Očakávaný výstup

ID procesov, porty, ID stôp a časy sa pri každom spustení líšia. Poradie replík
môže začínať na `B`. Toto je výstup zo zaznamenaného spustenia:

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

Každý `[A#9:502 -> B#10:200]` záznam uvádza repliku, požiadavku JSON-RPC `id`a
stavový kód HTTP pri každom pokuse. Kód ukončenia procesu v systéme Windows po jeho násilnom ukončení je
`1`. Kód ukončenia `70` pochádza z testovacieho háčika, ktorý zrúti repliku po tom, čo
potvrdí zmenu.

## Prečo nie je potrebné pripútanie relácie

Špecifikácia definuje MCP ako bezstavový protokol. V časti
[Bezstavovosť](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
servery **NEMAJÚ** vyžadovať, aby klient opätovne používal to isté pripojenie alebo
proces, a stav presahujúci jednu požiadavku **MUSÍ** byť označený explicitným
identifikátorom, ktorý klient posiela pri každej požiadavke. Prenos
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
odstránil relácie na úrovni protokolu, takže nie je k dispozícii žiadne `Mcp-Session-Id` na smerovanie.

Váš kód tak musí riešiť dve úlohy:

1. **Udržiavať stav mimo procesu.** Obe repliky otvárajú ten istý súbor SQLite.
   Každé volanie nástroja otvorí vlastnú krátku transakciu a pri zápisoch sa používa
   `BEGIN IMMEDIATE`, aby sa zápisy z dvoch procesov nikdy nepreplietli.
2. **Autorizovať každé použitie identifikátora.** `create_basket` vráti
   nepredvídateľný `basket_id`a úložisko zaznamená identitu používateľa, ktorému patrí
   . `view_basket` a `add_item` vyhľadajú košík *a* jeho vlastníka. Používateľ bob
   dostane rovnakú `Basket unavailable` odpoveď na cudzí košík ako na košík, ktorý
   neexistuje, takže chyba nepotvrdí, že identifikátor je
   skutočný.

Keďže obe úlohy sú riešené v kóde a dátach, nastavenie Azure Container Apps pre
[pripútanie relácie](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
zostáva na predvolenej hodnote, `none`.

## Reštartovanie repliky bez straty stavu

`fleet.kill("A")` ukončí proces repliky A. Pokus vyvažovača o pripojenie
zlyhá, takže požiadavku odošle replike B, ktorá načíta košík z úložiska.
`fleet.restart("A")` spustí nový proces s novým ID procesu a novým
portom a vyvažovaču sa oznámi nová adresa. Reštartovaná replika A potom obslúži
košík, ktorého vytvorenie nikdy nevidela. Práve v tom spočíva vlastnosť horizontálneho škálovania: žiadna replika
nič nevlastní.

## Opakovanie bez duplicitného vedľajšieho účinku

Nebezpečný prípad nastáva, keď replika potvrdí zmenu a potom zlyhá skôr, než
odošle odpoveď. Testovací háčik robí presne to pri volaní `cheese` :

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

Opakovanie zabezpečujú dve pravidlá:

- **Nové ID JSON-RPC `id` pre každý pokus.** ID `id` spája iba odpoveď
  s jej požiadavkou. Špecifikácia vyžaduje, aby sa líšilo od všetkých požiadaviek,
  na ktorých odpoveď odosielateľ ešte čaká, a nehovorí nič o tom, či sa práca
  už vykonala. Súprava SDK prideľuje nové `id` pri každom pokuse, preto nepoužívajte
  na `id` zisťovanie duplicít.
- **Rovnaký kľúč operácie pre rovnaký zámer.** `add_item` a
  `create_basket` vyžadujú `operation_key`. Úložisko ukladá každý kľúč pre každú
  identitu používateľa spolu s odtlačkom argumentov a výsledkom v tej istej
  transakcii ako zmenu. Opakovanie s rovnakými argumentmi vráti
  uložený výsledok so stavom `replayed: true`. Opakovanie s *odlišnými* argumentmi sa
  odmietne s chybou `Operation key already used for a different request`.

`client.py` opakuje iba nástroje určené len na čítanie alebo volania, ktoré obsahujú kľúč operácie.
Platnosť kľúčov a košíkov vyprší, takže veľkosť úložiska zostáva obmedzená.

## Korelovanie stôp medzi replikami

Špecifikácia vyhradzuje hlavičky `traceparent`, `tracestate`a `baggage` kľúče
v [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
pre W3C Trace Context. `client.py` odosiela jedno ID stopy pre celú `cheese`
operáciu a nové ID rozsahu pri každom pokuse:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Vyvažovač zaznamená ID stopy, ktoré preposlal, a každá replika zapíše riadok JSON
`tool_call` denníka s `trace_id`, `parent_span_id`, `jsonrpc_id`a
`operation_key`. V očakávanom výstupe replika A zaznamenala potvrdený
pokus a replika B zaznamenala opakované spracovanie; oba patria pod stopu
`ba68082fee58d280957fa593d06a6a0d`. Vyhľadajte toto ID a nájdete oba rozsahy.
Nesprávne formátovaný `traceparent` sa ignoruje a replika začne novú stopu.

Toto laboratórium zapisuje riadky do denníka namiesto exportovania rozsahov OpenTelemetry, takže si ich
môžete prečítať bez kolektora. Názvy polí zodpovedajú tým, ktoré by odoslal
exportér.

## Meranie latencie, volaní a operácií úložiska

Tabuľka latencie obsahuje jeden riadok na proces *repliky*, takže po reštarte
replika dostane nový riadok:

- **Čas spustenia v ms**: od spustenia procesu po stav, keď je `/healthz`.
- **Studená latencia v ms**: prvá požiadavka MCP obslúžená týmto procesom.
- **Teplá latencia p50 v ms**: medián zvyšných požiadaviek.
- **Požiadavky** a **operácie úložiska**: započítané klientom, každou
  trasou `/stats` repliky a riadkami denníka. Testy kontrolujú, či sa tieto
  tri počty zhodujú.

Ide o merania loopback na jednom počítači. Ukazujú, na čo sa spotrebúva čas,
napríklad na spustenie interpretera, nejde však o cloudovú latenciu. Testy overujú
invarianty, nie časové limity: obsluhovali obe repliky a stav sa zachoval.

## Odhad nákladov na základe nameraných hodnôt

`cost_estimate.py` je **odhad**, označený ako postup z praxe softvérového inžinierstva. Nie je to
faktúra, cenník ani požiadavka protokolu:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Kurz neobsahuje ceny, pretože sa menia a závisia od oblasti a
meny. Skopírujte `prices.example.json` do `prices.json`, doplňte jednotkové
ceny z odkazovaných stránok s cenami Azure a spustite:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

Odhad používa veľkosti vCPU a pamäte zodpovedajúce nastaveniu `infra/main.bicep`. Ne
odpočítava mesačný bezplatný príspevok, pretože tento príspevok zdieľajú všetky
aplikácie vo vašom predplatnom. Lineárne škálovanie nadhodnocuje výpočtové náklady pri vyťaženej aplikácii a
podhodnocuje ich, keď `minReplicas` ponecháva nečinné repliky spustené, preto odhad pri nasadení porovnajte
so skutočnými číslami.

## Dlho otvorené prúdy a limity hostiteľskej platformy

Krátke volania nástrojov fungujú takmer na každej hostiteľskej platforme. Prúd `subscriptions/listen` je
iný: ide o jednu požiadavku, ktorej odpoveď zostáva otvorená.

| Otázka | `subscriptions/listen` (protokol) | Azure Container Apps | Azure Functions, spúšťač HTTP |
| --- | --- | --- | --- |
| Ako dlho môže trvať jedna požiadavka? | Protokol neurčuje maximálnu dĺžku. Prúd zostáva otvorený, kým ho klient nezruší, server neukončí alebo sa nepreruší prenos. | Časový limit požiadavky na [prichádzajúcej prevádzke je 240 sekúnd](https://learn.microsoft.com/azure/container-apps/ingress-overview). Prichádzajúca prevádzka Premium, ktorá beží na spoplatnenom vyhradenom profile úloh, umožňuje [časový limit nečinnosti požiadavky 4 – 30 minút](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (predvolene 4 minúty). | Funkcia so spúšťačom HTTP musí odpovedať do [230 sekúnd](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) pri každom pláne. Potom volajúci dostane `502` , hoci funkcia pokračuje v behu. |
| Samostatný limit vykonávania | Žiadny. | Pri jednej požiadavke žiadny okrem limitu prichádzajúcej prevádzky. Repliky bežia, kým sa nezačnú zmenšovať. | Časový limit funkcie: pri pláne Consumption je predvolene 5 minút, maximum je 10. Pri plánoch Flex Consumption, Premium a Dedicated je predvolene 30 minút. |
| Čo sa stane, keď sa prúd neočakávane ukončí? | Prenos [sa ukončí bez výsledku dokončenia](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Klient sa môže znova pripojiť, musí opäť odoslať `subscriptions/listen` a mal by načítať aktuálny stav, pretože zmeškané upozornenia sa znova neodosielajú. | Rovnaké pravidlá protokolu. Zmenšenie počtu replík alebo nová revízia môžu tiež ukončiť otvorené prúdy. | Rovnaké pravidlá protokolu, no k tomu dochádza oveľa častejšie. |
| Vhodnosť pre toto laboratórium | Nepoužíva sa. Nástroje v tomto laboratóriu vykonávajú krátke volania. | Vhodné pre krátke volania. Dlhé prúdy vyžadujú klienta, ktorý sa znova pripojí a znovu načíta údaje. | Krátke volania sú vhodné. Dlhý prúd na počúvanie nespĺňa časový limit HTTP. |

Limity hostiteľskej platformy sú dané vlastnosťami platformy. Rozhodnutie, či akceptovať časté opätovné pripájanie, je
postup z praxe softvérového inžinierstva, nie požiadavka protokolu. Nie je overené, či limit 240 sekúnd v
Container Apps preruší prúd, ktorý naďalej odosiela udalosti
v tomto nastavení. Predtým, než sa na to spoľahnete, otestujte to vo vlastnom nasadení.

## Voliteľné: nasadenie do Azure Container Apps s obmedzeným rozpočtom

> [!IMPORTANT]
> **NEOVERENÉ nasadenie.** Autori kurzu skompilovali a skontrolovali pomocou lintera
> `infra/main.bicep` s Bicep CLI 0.49.2, ale nevytvorili obraz ani ho
> Nasaďte ho. Kroky vytvoria spoplatnené zdroje: Basic
> úložisko kontajnerov, účet úložiska, pracovný priestor Log Analytics a
> kontajnerovú aplikáciu. Rozpočet odosiela upozornenia, ale nezastaví míňanie a údaje o nákladoch
> môžu meškať o 8 až 24 hodín. Po dokončení všetko odstráňte.

`infra/main.bicep` udržiava nasadenie malé:

- `minReplicas: 0` predvolene, takže aplikácia [sa škáluje na nulu](https://learn.microsoft.com/azure/container-apps/scale-app)
  a počas nečinnosti sa za jej používanie neúčtujú poplatky.
- `maxReplicas: 2`, čo je maximum povolené šablónou.
- Afinita relácie `none`, režim jednej revízie a 0,25 vCPU s 0,5 GiB na
  repliku.
- Denný limit príjmu údajov v Log Analytics a ich uchovávanie počas 30 dní.
- Mesačný rozpočet s upozorneniami pri 50 % a 90 % skutočných nákladov a pri 100 %
  predpokladaných nákladov.
- Obraz sa stiahne pomocou spravovanej identity a náhodné nosné tokeny sa odovzdajú ako
  tajný údaj. Server odmietne spustiť sa mimo loopback rozhrania, ak použije verejné testovacie
  tokeny.

> [!WARNING]
> Šablóna pripája súbor SQLite z Azure Files. Vďaka tomu má toto cvičenie
> iba jednu pohyblivú časť, ale SQLite cez sieťový súborový systém je
> bezpečný iba pri nízkej súbežnosti, podľa
> [vlastných odporúčaní SQLite](https://www.sqlite.org/useovernet.html). Pri skutočnej
> prevádzke umiestnite rovnaké úložisko za spravovanú databázu.

Nasadenie vykonajte pomocou PowerShellu 7 a Azure CLI. `az acr build` zostaví obraz v
Azure, takže Docker nepotrebujete:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Skript vypíše URL MCP a nastaví `TWO_REPLICAS_TOKEN` a
`TWO_REPLICAS_BOB_TOKEN` vo vašej relácii PowerShell bez toho, aby ich vypísal.

Ak chcete zmerať dve zahriate repliky, počas merania zvýšte minimálny počet:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Ak chcete zmerať studený štart, počkajte, kým sa aplikácia neskáluje na nulu. Zmenšenie počtu replík
nastane až po uplynutí času na ochladenie, preto to skontrolujte pomocou
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Potom znova spustite klienta. Jeho prvá požiadavka zahŕňa spustenie repliky.

Názvy replík pochádzajú z `CONTAINER_APP_REPLICA_NAME` premennej prostredia.
Operácie úložiska a koreláciu trasovania nájdete v
[záznamoch konzoly v Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Skutočné náklady zmerajte na portáli Azure: otvorte **Správa nákladov** > **Analýza
nákladov**, nastavte rozsah na skupinu prostriedkov, zoskupte podľa **merača**, a použite
dennú podrobnosť. Porovnajte výsledok so svojím `cost_estimate.py` výstupom a upravte
svoje predpoklady. Počkajte deň, kým sa údaje zobrazia.

Všetko odstráňte:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Druhý príkaz po dokončení odstraňovania vypíše `false` .

## Overenie

Testy spustite z `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Očakávaný výsledok: `7 passed`. Každý test spustí vlastnú dvojicu replík, takže
celá sada trvá minútu alebo dve. Pridajte `-s` na zobrazenie tabuľky latencií.

| Kritérium | Test |
| --- | --- |
| Volania sa striedajú medzi dvoma procesmi a identifikátor z jednej repliky funguje aj v druhej bez hlavičky relácie | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Iný subjekt je na oboch replikách odmietnutý a požiadavka bez tokenu dostane `401` | `test_other_principal_is_denied_on_either_replica` |
| Ukončite repliku, ktorá vytvorila identifikátor, pokračujte v práci na druhej, reštartujte ju a prečítajte rovnaký stav na oboch; používateľ bob je stále odmietnutý | `test_recycling_a_replica_preserves_authorized_state` |
| Po páde po potvrdení sa požiadavka zopakuje s novou požiadavkou JSON-RPC `id` a rovnakým kľúčom operácie, bez duplicitnej položky; opätovné použitie kľúča s inými argumentmi sa odmietne | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Jedno ID trasovania prepája vyrovnávač záťaže a obe repliky; nesprávne naformátovaná `traceparent` spustí nové trasovanie | `test_traceparent_correlates_spans_across_replicas` |
| Meria sa studená a zahriata latencia, počty požiadaviek na repliku a operácie úložiska; počítajú sa tromi spôsobmi a používajú sa vo výslednom odhade s označením | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Replika naviazaná mimo loopback rozhrania odmieta verejné testovacie tokeny | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Overte si vedomosti:

- Prečo môže vyrovnávač záťaže prepnúť na inú repliku pri chybe pripojenia, ale nie po tom, ako už
  odoslal požiadavku?
- Čo by sa pokazilo, keby sa pri opakovaní použil rovnaký kľúč operácie, ale zmenila sa
  položka?
- Ktoré čísla v tabuľke by sa v Azure zmenili a ktoré by zostali
  rovnaké?

## Pôvod zdrojov

Špecifikácia (2026-07-28):

- [Bezstavovosť](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  a [`_meta` kontext trasovania](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Streamovateľný prenos HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Odbery a rušenie](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([vydanie](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, a `streamable_http_app()` s
  `stateless_http=True` a `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` nesie klientov `_meta`, vrátane
  `traceparent`: `src/mcp/server/mcpserver/context.py` a
  `src/mcp/server/context.py`.
- Nová požiadavka JSON-RPC `id` pri každej požiadavke: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Chyba `502` z vyrovnávača záťaže sa prejaví ako `MCPError` s kódom `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure v dokumentácii Microsoft Learn:

- [Prehľad prichádzajúcej prevádzky](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [afinita relácie](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  a [nastavenia prichádzajúcej prevádzky prostredia](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Pravidlá škálovania a limity počtu replík](https://learn.microsoft.com/azure/container-apps/scale-app),
  [kontroly stavu](https://learn.microsoft.com/azure/container-apps/health-probes),
  a [pripojenia úložiska Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Fakturácia a bezplatný kredit](https://learn.microsoft.com/azure/container-apps/billing)
  a [vstavané premenné prostredia](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [časové limity Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  a [limity spúšťača HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Vytváranie rozpočtov](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  a [denný limit Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Ceny: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), a
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

autori kurzu skompilovali a skontrolovali pomocou lintera `infra/main.bicep` (Bicep CLI 0.49.2,
bez upozornení) a analyzovali `infra/deploy.ps1` bez chýb. Nebolo overené:
nasadenie šablóny, zostavenie obrazu, spustenie skriptu nasadenia,
uzamykanie SQLite v Azure Files, odstránenie rozpočtu, dotazy KQL, skutočné náklady
ani to, ako Container Apps alebo Functions spracujú dlhý `subscriptions/listen`
prúd.

## Čo ďalej

Vráťte sa k [laboratóriu 10, stratégiám nasadzovania](../README.md), alebo si prečítajte, ako
[škálovať bezstavovú aplikáciu MCP](../../../05-AdvancedTopics/mcp-scaling/README.md)
a oboznámiť sa s postupmi pre produkčné prostredie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->