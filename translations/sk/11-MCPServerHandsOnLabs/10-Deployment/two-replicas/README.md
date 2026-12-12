# Spustite rovnaké volanie na dvoch skutočných replikách

> Táto lekcia sa zameriava na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto voliteľné cvičenie nadväzuje na [laboratórium 10, stratégie nasadenia](../README.md). Spustíte
dva servery MCP ako samostatné procesy operačného systému, pred ne umiestnite
round-robin proxy a poskytnete im jedno spoločné úložisko. Potom jeden z nich zámerne
vyradíte z prevádzky a overíte, že si to volajúci nevšimne.

Predstavte si šatňu s dvoma obsluhujúcimi a jedným stojanom. Číslo vášho lístka je
na stojane, nie v pamäti obsluhujúceho, takže vám kabát môže vydať ktorýkoľvek z nich.
Obsluhujúci si však stále overí, že lístok patrí vám. Keď si jeden z nich
odíde oddýchnuť, druhý pokračuje v práci s tým istým stojanom.

Na miestnu časť si vyhraďte 45–60 minút. Časť Azure je voliteľná.

## Čo sa naučíte

- Prečo server s verziou 2026-07-28 nepotrebuje afinitu relácie a čo ju nahrádza.
- Ako zostáva identifikátor vytvorený serverom naviazaný na volajúceho, ktorý ho vytvoril,
  na každej replike.
- Ako bezpečne zopakovať požiadavku, keď replika zlyhá po potvrdení: nové JSON-RPC
  `id`, rovnaký kľúč operácie aplikácie a žiadny duplicitný vedľajší účinok.
- Ako kontext `traceparent` W3C `_meta` umožňuje spojiť rozsahy z rôznych
  replík.
- Ako merať latenciu pri studenom a teplom štarte, počet volaní na repliku a operácie úložiska,
  a potom z týchto počtov vypočítať odhad *nákladov*.
- Prečo dlhý `subscriptions/listen` prúd a časové limity bezserverového prostredia smerujú
  opačnými smermi.

## Predpoklady

- Dokončite [bezstavové požiadavky a explicitné identifikátory](../../../03-GettingStarted/17-stateless-core/README.md).
  V tomto laboratóriu sa repliky v rámci procesu presunú do skutočných procesov.
- Prečítajte si [odbery a udalosti zmien](../../../03-GettingStarted/19-subscriptions/README.md)
  kvôli porovnávacej tabuľke neskôr v tomto laboratóriu.
- CPython 3.13.17 (cieľovú verziu kurzu) a `mcp==2.3.0`. Zaznamenané behy
  nižšie používali CPython 3.13.14 v systéme Windows.
- Na miestnu časť nepotrebujete Docker, cloudové konto, rozhranie API modelu ani prihlasovacie údaje.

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
| `server.py` | Jedna replika. Bezstavové Streamable HTTP `MCPServer` s odpoveďami JSON. Nástroje `create_basket`, `add_item`, a `view_basket`. Mapuje token nositeľa na subjekt, pridáva `x-replica` a `x-replica-pid` hlavičky odpovedí a sprístupňuje `/healthz`. |
| `balancer.py` | Malá round-robin reverzná proxy. Nikdy nepripája volajúceho ku konkrétnej replike. Ak sa nedokáže pripojiť, skúsi ďalšiu repliku. Ak replika zlyhá po odoslaní požiadavky, vráti `502` s `x-upstream-error: after-send`, pretože nemôže vedieť, či nástroj potvrdil operáciu. |
| `fleet.py` | Spustí obe repliky a vyvažovač na dočasných portoch loopback, čaká na `/healthz` s časovým limitom a ukončí alebo reštartuje repliku. |
| `client.py` | Spustí scenár, zaznamená, ktorá replika obslúžila každú požiadavku, bezpečne zopakuje požiadavky a vypíše merania. |
| `cost_estimate.py` | Z nameraných počtov vypočíta označený odhad nákladov. |
| `test_two_replicas.py` | Sedem testov, ktoré overujú invarianty. |
| `Dockerfile`, `../infra/` | Voliteľné nasadenie do Azure Container Apps. Autori kurzu ho nespúšťali. |

Vyvažovač je samostatný proces, nie round-robin mechanizmus na strane klienta. Slučka
na strane klienta by mohla sama vyberať repliky, no potom by váš klient vedel
o replikách, čo je presne to, čo skutočný vyvažovač záťaže skrýva. Pri použití proxy
klient vidí jednu URL, tak ako v Azure.

## Spustenie

V koreňovom adresári repozitára spustite:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

V systéme macOS alebo Linux použite `python3` ak `python` nie je v ceste PATH.

### Očakávaný výstup

ID procesov, porty, ID sledovania a časy sa pri každom spustení líšia. Poradie replík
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

Každý `[A#9:502 -> B#10:200]` záznam uvádza repliku, JSON-RPC `id`a
stav HTTP pri každom pokuse. Kód ukončenia procesu v systéme Windows po jeho vynútenom ukončení je
`1`. Kód ukončenia `70` pochádza z testovacieho háku, ktorý po potvrdení operácie
spôsobí pád repliky.

## Prečo nie je potrebná afinita relácie

Špecifikácia definuje MCP ako bezstavový protokol. V časti
[Bezstavovosť](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
servery **NEMALI BY** vyžadovať, aby klient opakovane používal to isté spojenie alebo
proces, a stav presahujúci jednotlivé požiadavky **MUSÍ** byť označený explicitným
identifikátorom, ktorý klient odovzdá pri každej požiadavke. Transport
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
odstránil relácie na úrovni protokolu, takže neexistuje žiadna `Mcp-Session-Id` podľa ktorej by sa dalo smerovať.

Váš kód teda musí riešiť dve úlohy:

1. **Ukladať stav mimo procesu.** Obe repliky otvárajú ten istý súbor SQLite.
   Každé volanie nástroja otvorí vlastnú krátku transakciu a zápisy používajú
   `BEGIN IMMEDIATE`, aby sa zápisy z oboch procesov nikdy neprelínali.
2. **Autorizovať každé použitie identifikátora.** `create_basket` vráti nepredvídateľný
   identifikátor `basket_id`, pričom úložisko zaznamená subjekt, ktorému patrí
   tento identifikátor. `view_basket` a `add_item` vyhľadajú košík *aj* vlastníka. Používateľ bob
   dostane rovnakú `Basket unavailable` odpoveď pre košík niekoho iného ako pre
   neexistujúci košík, takže chyba nepotvrdí, že identifikátor je
   skutočný.

Keďže obe úlohy rieši kód a údaje, nastavenie Azure Container Apps pre
[afinitu relácie](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
zostáva na predvolenej hodnote, `none`.

## Reštartujte repliku a zachovajte stav

`fleet.kill("A")` ukončí proces repliky A. Pokus vyvažovača o pripojenie
zlyhá, takže požiadavku odošle replike B, ktorá načíta košík z úložiska.
`fleet.restart("A")` spustí nový proces s novým ID procesu a novým
portom a vyvažovač dostane novú adresu. Reštartovaná replika A potom obslúži
košík, ktorého vytvorenie nikdy nevidela. Takto funguje škálovanie do šírky: žiadna replika
nič nevlastní.

## Bezpečne zopakujte požiadavku bez duplicitného vedľajšieho účinku

Nebezpečným zlyhaním je situácia, keď replika potvrdí operáciu a potom zlyhá skôr, než
odošle odpoveď. Testovací hák to urobí presne pri volaní `cheese` :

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

Bezpečné zopakovanie požiadavky zabezpečujú dve pravidlá:

- **Nové JSON-RPC `id` pri každom pokuse.** Pole `id` spája iba odpoveď
  s jej požiadavkou. Špecifikácia vyžaduje, aby sa líšilo od každej požiadavky,
  na ktorú odosielateľ ešte čaká, a nehovorí nič o tom, či sa operácia
  už vykonala. SDK prideľuje nové `id` pri každom pokuse, preto na
  nepoužívajte `id` zisťovanie duplicít.
- **Rovnaký kľúč operácie pre rovnaký zámer.** `add_item` a
  `create_basket` vyžadujú `operation_key`. Úložisko ukladá každý kľúč pre
  daný subjekt spolu s odtlačkom argumentov a výsledkom, v rámci tej istej
  transakcie ako zmena. Opakovanie s rovnakými argumentmi vráti
  uložený výsledok s `replayed: true`. Opakovanie s *odlišnými* argumentmi sa
  odmietne pomocou `Operation key already used for a different request`.

`client.py` opakuje iba volania nástrojov určené len na čítanie alebo volania s kľúčom operácie.
Platnosť kľúčov a košíkov vyprší, takže veľkosť úložiska zostáva obmedzená.

## Prepojenie sledovaní naprieč replikami

Špecifikácia vyhradzuje `traceparent`, `tracestate`, a `baggage` kľúče
v [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
pre W3C Trace Context. `client.py` odosiela jedno ID sledovania pre celú `cheese`
operáciu a nové ID rozsahu pri každom pokuse:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Vyvažovač zaznamenáva ID sledovania, ktoré preposlal, a každá replika zapisuje riadok JSON
`tool_call` s `trace_id`, `parent_span_id`, `jsonrpc_id`a
`operation_key`. V očakávanom výstupe replika A zaznamenala potvrdený
pokus a replika B zaznamenala opakované prehratie, oboje pod ID sledovania
`ba68082fee58d280957fa593d06a6a0d`. Vyhľadajte toto ID a nájdete oba rozsahy.
Neplatný `traceparent` sa ignoruje a replika začne nové sledovanie.

Toto laboratórium zapisuje riadky do protokolu namiesto exportovania rozsahov OpenTelemetry, takže ich
môžete čítať bez kolektora. Názvy polí zodpovedajú tomu, čo by odoslal
exportér.

## Meranie latencie, volaní a operácií úložiska

V tabuľke latencie je jeden riadok na každý proces *repliky*, , takže reštartovaná replika
dostane nový riadok:

- **Čas spustenia v ms**: od spustenia procesu po jeho uvedenie do zdravého stavu `/healthz`.
- **Studený štart v ms**: prvá požiadavka MCP obslúžená daným procesom.
- **Teplý štart, p50 v ms**: medián zvyšných požiadaviek.
- **Požiadavky** a **operácie úložiska**: započítané klientom, každou
  trasou repliky `/stats` a riadkami protokolu. Testy overujú, že sa tieto
  tri údaje zhodujú.

Ide o merania loopback na jednom počítači. Ukazujú, kam smeruje čas,
napríklad na spustenie interpretera, nejde však o cloudovú latenciu. Testy overujú
invarianty, nie časové limity: požiadavky obslúžili obe repliky a stav sa zachoval.

## Odhad nákladov na základe meraní

`cost_estimate.py` je **odhad**, označený ako inžinierska prax. Nie je to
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
ceny zo stránok s cenami Azure uvedených v odkazoch a spustite:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

Odhad používa veľkosti vCPU a pamäte zodpovedajúce `infra/main.bicep`. Neodpočítava
mesačný bezplatný príspevok, pretože sa delí medzi všetky
aplikácie vo vašom predplatnom. Lineárne škálovanie nadhodnocuje výpočtové náklady pri vyťaženej aplikácii a
podhodnocuje ich, keď `minReplicas` ponecháva nečinné repliky spustené, preto odhad porovnajte
so skutočnými údajmi, ak aplikáciu nasadíte.

## Dlhodobé prúdy a limity hostiteľského prostredia

Krátke volania nástrojov vyhovujú takmer každému hostiteľskému prostrediu. Prúd `subscriptions/listen` je
iný: ide o jednu požiadavku, ktorej odpoveď zostáva otvorená.

| Otázka | `subscriptions/listen` (protokol) | Azure Container Apps | Azure Functions, spúšťač HTTP |
| --- | --- | --- | --- |
| Ako dlho môže trvať jedna požiadavka? | Protokol nestanovuje maximálny čas. Prúd zostáva otvorený, kým ho klient nezruší, server neukončí alebo sa neuzavrie transport. | Vstupná brána: [časový limit požiadavky je 240 sekúnd](https://learn.microsoft.com/azure/container-apps/ingress-overview). Prémiová vstupná brána, ktorá beží na účtovanom vyhradenom profile úloh, pridáva [časový limit nečinnosti požiadavky 4–30 minút](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (predvolene 4). | Funkcia spúšťaná požiadavkou HTTP musí odpovedať do [230 sekúnd](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) pri každom pláne. Potom volajúci dostane `502` , kým funkcia pokračuje v behu. |
| Samostatný limit vykonávania | Žiadny. | Žiadny limit na požiadavku okrem vstupnej brány. Repliky bežia až do zmenšenia počtu replík. | Časový limit funkcie: v pláne Consumption predvolene 5 minút, maximálne 10. V plánoch Flex Consumption, Premium a Dedicated je predvolených 30 minút. |
| Čo sa stane pri neočakávanom ukončení prúdu? | Transport [sa uzavrie bez výsledku dokončenia](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Klient sa môže znova pripojiť, musí opätovne odoslať `subscriptions/listen` a mal by načítať aktuálny stav, pretože zmeškané oznámenia sa znova neprehrávajú. | Platia rovnaké pravidlá protokolu. Zmenšenie počtu replík alebo nová revízia môže tiež ukončiť otvorené prúdy. | Platia rovnaké pravidlá protokolu, no k tomu dochádza oveľa častejšie. |
| Vhodnosť pre toto laboratórium | Nepoužíva sa. Nástroje v tomto laboratóriu vykonávajú krátke volania. | Vhodné pre krátke volania. Dlhé prúdy vyžadujú klienta, ktorý sa znovu pripojí a opäť načíta údaje. | Krátke volania sú vhodné. Dlhodobý prúd na počúvanie sa do limitu HTTP nezmestí. |

Limity hostiteľského prostredia sú vlastnosťou platformy. Rozhodnutie, či akceptovať časté opätovné pripájanie, je
inžinierska prax, nie požiadavka protokolu. Nie je overené, či limit 240 sekúnd v
Container Apps ukončí prúd, ktorý naďalej odosiela udalosti.
Predtým, než sa na to spoľahnete, otestujte to vo vlastnom nasadení.

## Voliteľné: nasadenie do Azure Container Apps s obmedzeným rozpočtom

> [!IMPORTANT]
> **NEOVERENÉ nasadenie.** Autori kurzu skompilovali a skontrolovali
> `infra/main.bicep` pomocou Bicep CLI 0.49.2, ale nevytvorili obraz ani
> Nasaďte ho. Kroky vytvoria zdroje, za ktoré sa účtuje: Basic
> register kontajnerov, účet úložiska, pracovný priestor Log Analytics a aplikáciu
> Container App. Rozpočet odosiela upozornenia, ale nezastaví výdavky, a údaje o nákladoch
> sa môžu oneskoriť o 8 až 24 hodín. Po dokončení všetko odstráňte.

`infra/main.bicep` udržiava rozsah nasadenia malý:

- `minReplicas: 0` predvolene, takže aplikácia [sa škáluje na nulu](https://learn.microsoft.com/azure/container-apps/scale-app)
  a počas nečinnosti sa za jej používanie neúčtuje.
- `maxReplicas: 2`, čo je maximum povolené šablónou.
- Afinita relácie `none`, režim jednej revízie a 0,25 vCPU s 0,5 GiB na
  repliku.
- Denný limit prijímania údajov v Log Analytics a uchovávanie po dobu 30 dní.
- Mesačný rozpočet s upozorneniami pri 50 % a 90 % skutočných nákladov a pri 100 %
  predpokladaných nákladov.
- Obraz stiahnutý pomocou spravovanej identity a náhodné nosné tokeny odovzdané ako
  tajný údaj. Server odmietne spustiť sa mimo loopback rozhrania s verejnými ukážkovými
  tokenmi.

> [!WARNING]
> Šablóna pripája súbor SQLite z Azure Files. Vďaka tomu má toto cvičenie
> iba jednu pohyblivú časť, no SQLite cez sieťový súborový systém je
> bezpečné len pri nízkej súbežnosti, podľa
> [vlastných pokynov SQLite](https://www.sqlite.org/useovernet.html). Pri skutočnej
> prevádzke umiestnite rovnakú zmluvu úložiska do spravovanej databázy.

Nasaďte pomocou PowerShellu 7 a Azure CLI. `az acr build` zostaví obraz v
Azure, takže nepotrebujete Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Skript vypíše URL adresu MCP a nastaví `TWO_REPLICAS_TOKEN` a
`TWO_REPLICAS_BOB_TOKEN` vo vašej relácii PowerShell bez toho, aby ich vypísal.

Ak chcete zmerať dve zahriate repliky, zvýšte minimálny počet iba počas merania:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Ak chcete zmerať studený štart, počkajte, kým sa aplikácia neškáluje na nulu. Zmenšenie
prebehne po uplynutí ochladzovacej doby, preto to overte pomocou
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Potom znova spustite klienta. Jeho prvá požiadavka zahŕňa spustenie repliky.

Názvy replík pochádzajú z premennej `CONTAINER_APP_REPLICA_NAME` prostredia.
Operácie úložiska a korelácia trás pochádzajú z
[konzolových záznamov v Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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
dennú podrobnosť. Porovnajte výsledok s výstupom `cost_estimate.py` a upravte
svoje predpoklady. Počkajte deň, kým dorazia údaje.

Odstráňte všetko:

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
testovacia sada potrvá minútu alebo dve. Pridajte `-s` na zobrazenie tabuľky latencií.

| Kritérium | Test |
| --- | --- |
| Volania sa striedajú medzi dvoma procesmi a popisovač z jednej repliky funguje aj na druhej bez hlavičky relácie | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Inému princípalu sa prístup zamietne na oboch replikách a požiadavka bez tokenu dostane `401` | `test_other_principal_is_denied_on_either_replica` |
| Ukončite repliku, ktorá vytvorila popisovač, pokračujte v práci na druhej, reštartujte ju a prečítajte rovnaký stav na oboch; používateľovi bob sa prístup stále zamietne | `test_recycling_a_replica_preserves_authorized_state` |
| Po páde po potvrdení sa požiadavka zopakuje s novým JSON-RPC `id` a rovnakým kľúčom operácie bez vytvorenia duplicitnej položky; opätovné použitie kľúča s inými argumentmi sa odmietne | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Jedno ID stopy prepája vyrovnávač záťaže a obe repliky; nesprávne naformátovaná `traceparent` spustí novú stopu | `test_traceparent_correlates_spans_across_replicas` |
| Meria sa studená a zahriata latencia, počet požiadaviek na repliku a operácie úložiska, ktoré sa započítajú tromi spôsobmi a použijú v odhade s označením | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Replika naviazaná mimo loopback rozhrania odmietne verejné ukážkové tokeny | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Overte si svoje znalosti:

- Prečo môže vyrovnávač záťaže pri chybe pripojenia prepnúť na inú repliku, ale nie po tom, čo už
  odoslal požiadavku?
- Čo by sa pokazilo, keby opakovanie požiadavky použilo rovnaký kľúč operácie, ale zmenilo
  položku?
- Ktoré čísla v tabuľke by sa v Azure zmenili a ktoré by zostali
  rovnaké?

## Pôvod zdrojov

Špecifikácia (2026-07-28):

- [Bezstavovosť](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  a [`_meta` kontext stopy](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Prenos Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Odbery a zrušenie](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK, verzia `mcp==2.3.0`
([vydanie](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, a `streamable_http_app()` s
  `stateless_http=True` a `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` obsahuje klientov `_meta`, vrátane
  `traceparent`: `src/mcp/server/mcpserver/context.py` a
  `src/mcp/server/context.py`.
- Nové JSON-RPC `id` na požiadavku: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Chyba `502` z vyrovnávača záťaže sa prejaví ako `MCPError` s kódom `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure v dokumentácii Microsoft Learn:

- [Prehľad vstupných pripojení](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [afinita relácie](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  a [nastavenia vstupných pripojení prostredia](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Pravidlá škálovania a limity replík](https://learn.microsoft.com/azure/container-apps/scale-app),
  [sondy stavu](https://learn.microsoft.com/azure/container-apps/health-probes),
  a [pripojenia úložiska Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Fakturácia a bezplatný kredit](https://learn.microsoft.com/azure/container-apps/billing)
  a [vstavané premenné prostredia](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Časové limity Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  a [limity spúšťača HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Vytváranie rozpočtov](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  a [denný limit Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Ceny: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), a
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Autori kurzu skompilovali a skontrolovali pomocou lint nástroja `infra/main.bicep` (Bicep CLI 0.49.2,
bez upozornení) a analyzovali `infra/deploy.ps1` bez chýb. Nebolo overené:
nasadenie šablóny, zostavenie obrazu, spustenie skriptu nasadenia,
uzamykanie SQLite v Azure Files, odstránenie rozpočtu, dotazy KQL, skutočné náklady
ani to, ako Container Apps alebo Functions spracúvajú dlhý `subscriptions/listen`
prúd.

## Čo ďalej

Vráťte sa na [laboratórne cvičenie 10, stratégie nasadzovania](../README.md), alebo si prečítajte, ako
[škálovať bezstavovú aplikáciu MCP](../../../05-AdvancedTopics/mcp-scaling/README.md)
a používať produkčné vzory.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->