# Spusťte stejné volání na dvou skutečných replikách

> Tato lekce vychází z [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tento volitelný modul rozšiřuje [laboratoř 10, strategie nasazení](../README.md). Začnete tím, že spustíte
dva servery MCP jako samostatné procesy operačního systému, před ně umístíte proxy s algoritmem round-robin
a oběma poskytnete jedno společné úložiště. Pak jeden z nich záměrně vyřadíte z provozu
a ověříte, že si toho volající nevšimne.

Představte si šatnu se dvěma šatnáři a jedním věšákem. Číslo vašeho lístku je
na věšáku, ne v paměti šatnáře, takže vám kabát může vydat kterýkoli z nich.
Šatnář přesto ověří, že lístek patří vám. Když si jeden šatnář
odejde na přestávku, druhý dál pracuje se stejným věšákem.

Na místní část si vyhraďte 45–60 minut. Část pro Azure je volitelná.

## Co se naučíte

- Proč server z 2026-07-28 nepotřebuje afinitu relace a co ji nahrazuje.
- Jak zůstává handle vydaný serverem svázán s volajícím, který jej vytvořil, na
  každé replice.
- Jak bezpečně opakovat požadavek, když replika zemře po potvrzení změny: nový JSON-RPC
  `id`, stejný klíč operace aplikace a žádný duplicitní vedlejší efekt.
- Jak hlavička W3C `traceparent` v `_meta` umožňuje propojit spany z různých
  replik.
- Jak měřit latenci při studeném a zahřátém běhu, počet volání na repliku a operace úložiště a pak z těchto počtů vypočítat
  odhad nákladů *nákladů*.
- Proč dlouhý `subscriptions/listen` stream a časové limity bezserverového hostingu jdou
  proti sobě.

## Předpoklady

- Dokončete [bezstavové požadavky a explicitní handly](../../../03-GettingStarted/17-stateless-core/README.md).
  Tato laboratoř přesune repliky zpracovávané v rámci procesu do skutečných procesů.
- Přečtěte si [odběry a události změn](../../../03-GettingStarted/19-subscriptions/README.md)
  kvůli srovnávací tabulce dále v této laboratoři.
- CPython 3.13.17 (cílová verze kurzu) a `mcp==2.3.0`. Zaznamenané běhy
  níže používaly CPython 3.13.14 ve Windows.
- Pro místní část nepotřebujete Docker, cloudový účet, API modelu ani přihlašovací údaje.

## Jak do sebe jednotlivé části zapadají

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

| Soubor | Úloha |
| --- | --- |
| `server.py` | Jedna replika. Bezstavový Streamable HTTP `MCPServer` s odpověďmi JSON. Nástroje `create_basket`, `add_item`, a `view_basket`. Mapuje token bearer na identitu uživatele, přidává `x-replica` a `x-replica-pid` hlavičky odpovědí a zpřístupňuje `/healthz`. |
| `balancer.py` | Malá reverzní proxy s algoritmem round-robin. Nikdy nepřiřazuje volajícího napevno k replice. Pokud se nemůže připojit, zkusí další repliku. Pokud replika zemře po odeslání požadavku, vrátí `502` s `x-upstream-error: after-send`, protože nemůže vědět, zda nástroj změnu potvrdil. |
| `fleet.py` | Spouští obě repliky i balancer na dočasných portech loopback, čeká na `/healthz` s časovým limitem a repliku ukončí nebo restartuje. |
| `client.py` | Spouští scénář, zaznamenává, která replika obsloužila jednotlivé požadavky, bezpečně opakuje volání a vypisuje naměřené hodnoty. |
| `cost_estimate.py` | Převádí naměřené počty na odhad nákladů s jasným označením. |
| `test_two_replicas.py` | Sedm testů, které ověřují invarianty. |
| `Dockerfile`, `../infra/` | Volitelné nasazení do Azure Container Apps. Autoři kurzu ho neprováděli. |

Balancer je samostatný proces, nikoli round-robin logika na straně klienta. Smyčka
na straně klienta by mohla repliky vybírat sama, ale klient by pak o replikách věděl,
což je přesně to, co skutečný nástroj pro vyvažování zátěže skrývá. S proxy
klient vidí jednu URL, stejně jako v Azure.

## Spuštění

Z kořenového adresáře repozitáře:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

V systému macOS nebo Linux použijte `python3` pokud `python` není ve vaší cestě PATH.

### Očekávaný výstup

ID procesů, porty, ID trasování a časy se při každém spuštění liší. Pořadí replik
může začínat replikou `B`. Toto je výstup ze zaznamenaného běhu:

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

Každý `[A#9:502 -> B#10:200]` záznam pokusů uvádí repliku, JSON-RPC `id`a
stav HTTP pro každý pokus. Ve Windows je kód ukončení zabitého procesu
`1`. Kód ukončení `70` pochází z testovacího háčku, který repliku ukončí poté, co
potvrdí změnu.

## Proč není potřeba afinita relace

Specifikace definuje MCP jako bezstavový protokol. V rámci
[bezstavovosti](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
by servery **NEMĚLY** vyžadovat, aby klient znovu použil stejné připojení nebo
proces, a stav přesahující jednotlivé požadavky **MUSÍ** odkazovat pomocí explicitního
identifikátoru, který klient předává v každém požadavku. Přenos
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
odstranil relace na úrovni protokolu, takže není co `Mcp-Session-Id` použít pro směrování.

Ve vašem kódu tak zůstávají dva úkoly:

1. **Udržovat stav mimo proces.** Obě repliky otevírají stejný soubor SQLite.
   Každé volání nástroje otevře vlastní krátkou transakci a zápisy používají
   `BEGIN IMMEDIATE`, takže oba procesy nikdy neprokládají části zápisu.
2. **Autorizovat každé použití handlu.** `create_basket` vrací
   nepředvídatelný `basket_id`, a úložiště zaznamená uživatele, kterému
   patří. `view_basket` a `add_item` vyhledají košík *a* jeho vlastníka. Uživatel bob
   dostane stejnou `Basket unavailable` odpověď pro cizí košík jako pro
   neexistující košík, takže chyba nepotvrdí, zda je handle
   skutečný.

Protože oba úkoly řeší kód a data, nastavení Azure Container Apps pro
[afinitu relace](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
zůstává na výchozí hodnotě, `none`.

## Restartujte repliku a zachovejte stav

`fleet.kill("A")` ukončí proces repliky A. Pokus balanceru o připojení
selže, takže odešle požadavek replice B, která načte košík z úložiště.
`fleet.restart("A")` spustí nový proces s novým ID procesu a novým
portem a balancer dostane novou adresu. Restartovaná replika A pak obslouží
košík, u jehož vytvoření nebyla. To je vlastnost horizontálního škálování: žádná replika
nic nevlastní.

## Opakujte požadavek bez duplicitního vedlejšího efektu

Nebezpečným scénářem je situace, kdy replika potvrdí změnu a pak zemře dřív, než
odpoví. Testovací háček to provede právě pro volání `cheese` :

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

Bezpečné opakování zajišťují dvě pravidla:

- **Nový identifikátor JSON-RPC `id` pro každý pokus.** Identifikátor `id` pouze přiřazuje odpověď
  k požadavku. Specifikace vyžaduje, aby se lišil od všech požadavků, na jejichž
  odpověď odesílatel stále čeká, ale neříká nic o tom, zda už byla práce
  provedena. SDK pro každý pokus vytvoří nový `id` , proto nepoužívejte
  tento identifikátor `id` k rozpoznávání duplicit.
- **Stejný klíč operace pro stejný záměr.** `add_item` a
  `create_basket` vyžadují `operation_key`. Úložiště ukládá každý klíč pro každého
  uživatele společně s otiskem argumentů a výsledkem, a to v rámci stejné
  transakce jako změnu. Při opakování se stejnými argumenty se vrátí
  uložený výsledek se stavem `replayed: true`. Opakování s *odlišnými* argumenty se
  odmítne pomocí `Operation key already used for a different request`.

`client.py` opakuje pouze volání nástrojů určená jen ke čtení nebo volání s klíčem operace.
Platnost klíčů a košíků vyprší, takže velikost úložiště zůstává omezená.

## Propojte trasování napříč replikami

Specifikace vyhrazuje `traceparent`, `tracestate`, a `baggage` klíče
pro [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context. `client.py` odesílá jedno ID trasování pro celou `cheese`
operaci a nové ID spanu pro každý pokus:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Balancer zaznamenává ID trasování, které předal dál, a každá replika zapisuje řádek protokolu JSON
`tool_call` s `trace_id`, `parent_span_id`, `jsonrpc_id`a
`operation_key`. V očekávaném výstupu replika A zaznamenala potvrzený
pokus a replika B jeho opakování, obojí pod trasováním
`ba68082fee58d280957fa593d06a6a0d`. Vyhledejte toto ID a zobrazí se oba spany.
Neplatné `traceparent` se ignoruje a replika zahájí nové trasování.

Tato laboratoř zapisuje řádky protokolu místo exportu spanů OpenTelemetry, takže si je
můžete přečíst bez kolektoru. Názvy polí odpovídají tomu, co by
odeslal exporter.

## Měření latence, volání a operací úložiště

Tabulka latence obsahuje jeden řádek pro každý proces *repliky*, , takže restartovaná replika
dostane nový řádek:

- **Spuštění (ms)**: od spuštění procesu do stavu, kdy je `/healthz`.
- **Studený běh (ms)**: první požadavek MCP obsloužený tímto procesem.
- **Zahřátý p50 (ms)**: medián zbývajících požadavků.
- **Požadavky** a **operace úložiště**: počítané klientem, jednotlivými
  trasami replik `/stats` a řádky protokolu. Testy ověřují, že se
  tyto tři údaje shodují.

Jde o měření přes loopback na jednom počítači. Ukazují, kde se spotřebovává čas,
například při spuštění interpretu, ale nejde o latenci v cloudu. Testy ověřují
invarianty, nikoli časové limity: požadavky obsloužily obě repliky a stav přetrval.

## Odhad nákladů podle naměřených hodnot

`cost_estimate.py` je **odhad**, označený jako osvědčený postup v inženýrství. Nejde
o fakturu, ceník ani požadavek protokolu:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Kurz neobsahuje ceny, protože se mění a závisí na oblasti a
měně. Zkopírujte `prices.example.json` do `prices.json`, doplňte jednotkové
ceny z odkazovaných cenových stránek Azure a spusťte:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

Odhad používá velikosti vCPU a paměti odpovídající `infra/main.bicep`. Neodečítá
měsíční bezplatný limit, protože tento limit sdílejí všechny
aplikace ve vašem předplatném. Lineární škálování nadhodnocuje výpočetní náklady u vytížené aplikace a
podhodnocuje je, když `minReplicas` ponechává nečinné repliky spuštěné, proto odhad při nasazení porovnejte
se skutečnými hodnotami.

## Dlouhotrvající streamy a limity hostingu

Krátká volání nástrojů zvládne téměř jakýkoli hostitel. Stream `subscriptions/listen` je
jiný: jde o jediný požadavek, jehož odpověď zůstává otevřená.

| Otázka | `subscriptions/listen` (Protokol) | Azure Container Apps | Azure Functions, trigger HTTP |
| --- | --- | --- | --- |
| Jak dlouho může trvat jeden požadavek? | Protokol nestanovuje maximum. Stream zůstává otevřený, dokud ho klient nezruší, server neukončí nebo se neuzavře přenos. | Příchozí přenos [má časový limit požadavku 240 sekund](https://learn.microsoft.com/azure/container-apps/ingress-overview). Příchozí přenos Premium, který běží na zpoplatněném vyhrazeném profilu úloh, přidává [časový limit nečinného požadavku 4–30 minut](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (výchozí hodnota je 4). | Funkce spouštěná požadavkem HTTP musí odpovědět do [230 sekund](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) u každého plánu. Poté volající obdrží `502` , zatímco funkce dál běží. |
| Samostatný limit provádění | Žádný. | Žádný limit na požadavek nad rámec příchozího přenosu. Repliky běží, dokud nejsou zmenšeny. | Časový limit funkce: u plánu Consumption je výchozí hodnota 5 minut a maximum 10 minut. U plánů Flex Consumption, Premium a Dedicated je výchozí hodnota 30 minut. |
| Co se stane, když stream neočekávaně skončí? | Přenos [se uzavře bez výsledku dokončení](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Klient se může znovu připojit, musí znovu odeslat `subscriptions/listen` a načíst aktuální stav, protože zmeškaná oznámení se znovu neposílají. | Platí stejná pravidla protokolu. Škálování dovnitř nebo nová revize mohou také ukončit otevřené streamy. | Platí stejná pravidla protokolu, ale k tomu dochází mnohem častěji. |
| Vhodnost pro tuto laboratoř | Nepoužívá se. Nástroje v této laboratoři používají krátká volání. | Vhodné pro krátká volání. Dlouhé streamy vyžadují klienta, který se znovu připojí a znovu načte data. | Krátká volání jsou vhodná. Dlouhotrvající stream pro naslouchání se do limitu HTTP nevejde. |

Limity hostingu jsou vlastnosti platformy. Rozhodnutí, zda přijmout časté opětovné připojování, je
inženýrská praxe, nikoli požadavek protokolu. Není ověřeno, zda limit 240 sekund v
Container Apps ukončí stream, který dál odesílá události.
Ověřte si to ve vlastním nasazení, než se na něj spolehnete.

## Volitelné: nasaďte do Azure Container Apps s omezeným rozpočtem

> [!IMPORTANT]
> **NASAZENÍ NEOVĚŘENO.** Autoři kurzu zkompilovali a zkontrolovali pomocí linteru
> `infra/main.bicep` pomocí Bicep CLI 0.49.2, ale obraz nevytvořili ani
> nasaďte ji. Kroky vytvoří zpoplatněné prostředky: Basic
> registr kontejnerů, účet úložiště, pracovní prostor Log Analytics a aplikaci kontejneru. Rozpočet posílá upozornění, ale nezastaví utrácení a údaje o nákladech
> se mohou zpozdit o 8–24 hodin. Až skončíte, všechno odstraňte.
> udržuje nasazení malé:

`infra/main.bicep` ve výchozím nastavení, takže se aplikace

- `minReplicas: 0` škáluje na nulu [a v nečinnosti se za ni neplatí.](https://learn.microsoft.com/azure/container-apps/scale-app)
  , což je nejvyšší hodnota, kterou šablona povoluje.
- `maxReplicas: 2`Připoutání relace
- , režim jediné revize a 0,25 vCPU s 0,5 GiB na `none`replici.
  Omezení denního příjmu dat v Log Analytics a uchovávání po dobu 30 dnů.
- Měsíční rozpočet s upozorněními při 50 % a 90 % skutečných nákladů a při 100 % předpokládaných
- nákladů.
  Obraz stažený pomocí spravované identity a náhodné tokeny typu bearer předávané jako
- tajný klíč. Server odmítne spuštění mimo loopback, pokud jsou použity veřejné testovací
  tokeny.
  Šablona připojí soubor SQLite ze sdílené složky Azure Files. Tím se

> [!WARNING]
> toto cvičení omezuje na jednu pohyblivou součást, ale SQLite přes síťový souborový systém je
> bezpečný pouze při nízké souběžnosti, jak uvádějí
> vlastní pokyny SQLite
> [. Pro skutečný](https://www.sqlite.org/useovernet.html)provoz umístěte stejné úložiště za spravovanou databázi.
> Nasaďte pomocí PowerShellu 7 a Azure CLI.

sestaví obraz v `az acr build` Azure, takže nepotřebujete Docker:
Skript vypíše adresu URL MCP a nastaví

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

a `TWO_REPLICAS_TOKEN` v relaci PowerShellu, aniž by je vypisoval.
`TWO_REPLICAS_BOB_TOKEN` Chcete-li změřit dvě zahřáté repliky, zvyšte minimální počet pouze po dobu měření:

Chcete-li změřit studený start, počkejte, až se aplikace škáluje na nulu. Počet replik se začne snižovat

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

po uplynutí prodlevy, proto to ověřte pomocí
Poté znovu spusťte klienta. Jeho první požadavek zahrnuje spuštění repliky.
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Názvy replik pocházejí z proměnné prostředí

. `CONTAINER_APP_REPLICA_NAME` Operace úložiště a korelace tras pocházejí z
protokolů konzole v Log Analytics
[Skutečné náklady změřte na webu Azure Portal: otevřete](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Správa nákladů **Analýza** > **nákladů
nastavte obor na skupinu prostředků, seskupte podle**, Měřidlo **a použijte**, denní podrobnost. Porovnejte je se svým
výstupem a upravte `cost_estimate.py` své předpoklady. Počkejte jeden den, než dorazí data.
Všechno odstraňte:

Druhý příkaz vypíše

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

po dokončení odstranění. `false` Ověření

## Spusťte testy z

Očekávaný výsledek: `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

. Každý test spustí vlastní dvojici replik, takže `7 passed`sada trvá minutu nebo dvě. Přidejte
pro zobrazení tabulky latencí. `-s` Kritérium

| Test | Volání se střídají mezi dvěma procesy a popisovač z jedné repliky funguje i v druhé bez hlavičky relace |
| --- | --- |
| Jiná identita je na obou replikách odmítnuta a požadavek bez tokenu obdrží | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Ukončete repliku, která vytvořila popisovač, pokračujte v práci na druhé, restartujte ji a přečtěte stejný stav na obou; bob je stále odmítnut `401` | `test_other_principal_is_denied_on_either_replica` |
| Po pádu po potvrzení transakce se požadavek opakuje s novým JSON-RPC | `test_recycling_a_replica_preserves_authorized_state` |
| a stejným klíčem operace bez duplicitní položky; opětovné použití klíče s jinými argumenty je odmítnuto `id` Jedno ID trasování propojuje vyrovnávač zátěže a obě repliky; chybně formátovaný | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| požadavek zahájí novou trasu `traceparent` Měří se latence při studeném i zahřátém stavu, počet požadavků na repliku a operace úložiště; tyto údaje se počítají třemi způsoby a používají v označeném odhadu | `test_traceparent_correlates_spans_across_replicas` |
| Replika přístupná mimo loopback odmítá veřejné testovací tokeny | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Ověřte si své znalosti: | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Proč může vyrovnávač zátěže při chybě připojení přepnout na jinou repliku, ale ne poté, co už

- odeslal požadavek?
  Co by se pokazilo, kdyby opakovaný pokus použil stejný klíč operace, ale změnil
- položku?
  Která čísla v tabulce by se v Azure změnila a která by zůstala
- stejná?
  Původ zdrojů

## Specifikace

Bezstavovost (2026-07-28):

- [a](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  kontext trasování [`_meta` Přenos Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Odběry a rušení](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

vydání `mcp==2.3.0`
([, a](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`s `streamable_http_app()` a
  `stateless_http=True` přenáší klientovo `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` , včetně `_meta`a
  `traceparent`: `src/mcp/server/mcpserver/context.py` Nové JSON-RPC
  `src/mcp/server/context.py`.
- pro každý požadavek: `id` Chyba `src/mcp/shared/jsonrpc_dispatcher.py`.
- z vyrovnávače zátěže se projeví jako `502` s kódem `MCPError` Azure na webu Microsoft Learn: `-32603`:
  `src/mcp/client/streamable_http.py`.

Přehled příchozího provozu

- [připoutání relace](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [a](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  nastavení příchozího provozu prostředí [Pravidla škálování a limity replik](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [sondy stavu](https://learn.microsoft.com/azure/container-apps/scale-app),
  [a](https://learn.microsoft.com/azure/container-apps/health-probes),
  připojení úložiště Azure Files [Fakturace a bezplatný grant](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [a](https://learn.microsoft.com/azure/container-apps/billing)
  předdefinované proměnné prostředí [Časové limity Azure Functions](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [a](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  limity aktivačních událostí HTTP [Vytváření rozpočtů](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [a](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  denní limit Log Analytics [Ceny:](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Container Apps [Azure Files](https://azure.microsoft.com/pricing/details/container-apps/),
  [a](https://azure.microsoft.com/pricing/details/storage/files/)Azure Monitor
  [Autoři kurzu zkompilovali a zkontrolovali pomocí linteru](https://azure.microsoft.com/pricing/details/monitor/)

Bicep CLI 0.49.2, `infra/main.bicep` (bez upozornění
a analyzovali) bez chyb. Nebylo ověřeno: `infra/deploy.ps1` nasazení šablony, sestavení obrazu, spuštění skriptu nasazení,
zamykání SQLite v Azure Files, odstranění rozpočtu, dotazy KQL, skutečné náklady
ani způsob, jakým Container Apps nebo Functions zpracovávají dlouhý
proud. `subscriptions/listen`
Co dál

## Vraťte se k

laboratorní úloze 10 o strategiích nasazování [, nebo si přečtěte](../README.md)škálování bezstavové aplikace MCP
[a seznamte se s postupy pro produkční prostředí.](../../../05-AdvancedTopics/mcp-scaling/README.md)
a seznamte se s postupy pro produkční prostředí.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->