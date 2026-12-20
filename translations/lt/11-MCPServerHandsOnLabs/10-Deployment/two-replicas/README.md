# Paleiskite tą patį iškvietimą dviejose realiose replikose

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Šis pasirenkamas modulis pratęsia [10 laboratorinį darbą apie diegimo strategijas](../README.md). Paleidžiate
du MCP serverius kaip atskirus operacinės sistemos procesus, priešais juos pastatote apkrovos balansavimo tarpinį serverį
ir suteikiate jiems vieną bendrą saugyklą. Tada tyčia sugadinate vieną iš jų
ir patikrinate, ar iškvietėjas to nepastebi.

Įsivaizduokite drabužinę su dviem darbuotojais ir viena kabykla. Jūsų bilieto numeris yra
ant kabyklos, o ne darbuotojo atmintyje, todėl bet kuris darbuotojas gali paimti jūsų
paltą. Darbuotojas vis tiek patikrina, ar bilietas priklauso jums. Jei vienas darbuotojas
išeina pertraukos, kitas toliau dirba su ta pačia kabykla.

Vietinei daliai skirkite 45–60 minučių. Azure dalis neprivaloma.

## Ko išmoksite

- Kodėl 2026-07-28 specifikaciją atitinkančiam serveriui nereikia sesijos susiejimo ir kas jį pakeičia.
- Kaip serverio išduota nuoroda lieka susieta su ją sukūrusiu iškvietėju
  kiekvienoje replikoje.
- Kaip saugiai pakartoti užklausą replikai nustojus veikti po įrašo patvirtinimo: naujas JSON-RPC
  `id`, tas pats programos operacijos raktas ir jokio pasikartojančio šalutinio poveikio.
- Kaip W3C `traceparent` kontekstas `_meta` leidžia sujungti skirtingų
  replikų sekimo duomenis.
- Kaip išmatuoti delsą šalto ir šilto paleidimo metu, kiekvienos replikos iškvietimų ir saugyklos
  operacijų skaičių, tada paversti šiuos skaičius išlaidų *įverčiu*.
- Kodėl ilgas `subscriptions/listen` srautas ir serverless laiko apribojimai veikia
  priešingomis kryptimis.

## Būtinos žinios

- Atlikite [būsenos neturinčių užklausų ir aiškių nuorodų](../../../03-GettingStarted/17-stateless-core/README.md).
  laboratorinį darbą. Šiame darbe jo procesų viduje veikiančios replikos perkeliamos į tikrus procesus.
- Perskaitykite [prenumeratas ir pakeitimų įvykius](../../../03-GettingStarted/19-subscriptions/README.md)
  kad vėliau šiame darbe galėtumėte pasinaudoti palyginimo lentele.
- CPython 3.13.17 (kuris yra kurse naudojamas tikslinis variantas) ir `mcp==2.3.0`. Įrašyti bandymai
  žemiau atlikti naudojant CPython 3.13.14 sistemoje Windows.
- Vietinei daliai nereikia Docker, debesijos paskyros, modelio API ar kredencialų.

## Kaip veikia šio bandymo aplinka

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

| Failas | Paskirtis |
| --- | --- |
| `server.py` | Viena replika. Būsenos neturintis Streamable HTTP `MCPServer` su JSON atsakymais. Įrankiai `create_basket`, `add_item`, ir `view_basket`. Susieja nešiklio žetoną su subjektu, prideda `x-replica` ir `x-replica-pid` atsakymo antraštes bei pateikia `/healthz`. |
| `balancer.py` | Nedidelis apkrovos balansavimo atvirkštinis tarpinis serveris. Jis niekada nepriskiria iškvietėjo konkrečiai replikai. Jei nepavyksta prisijungti, jis bando kitą repliką. Jei replika nustoja veikti išsiuntus užklausą, jis grąžina `502` su `x-upstream-error: after-send`, nes negali žinoti, ar įrankis patvirtino operaciją. |
| `fleet.py` | Paleidžia abi replikas ir balansavimo serverį laikinuose vietinio ryšio prievaduose, laukia `/healthz` su galutiniu terminu ir sustabdo arba iš naujo paleidžia repliką. |
| `client.py` | Paleidžia scenarijų, užrašo, kuri replika apdorojo kiekvieną užklausą, saugiai pakartoja užklausas ir pateikia matavimus. |
| `cost_estimate.py` | Išmatuotus skaičius paverčia pažymėtu išlaidų įverčiu. |
| `test_two_replicas.py` | Septyni testai, įrodantys invariantus. |
| `Dockerfile`, `../infra/` | Pasirenkamas diegimas į Azure Container Apps. Kurso autoriai jo nevykdė. |

Balansavimo serveris yra atskiras procesas, o ne kliento pusėje vykdomas apkrovos balansavimas. Kliento pusėje veikiantis
ciklas galėtų pats parinkti replikas, tačiau tuomet jūsų klientas žinotų
apie replikas – būtent tai tikras apkrovos balansavimo įrenginys paslepia. Naudojant tarpinį serverį,
klientas mato vieną URL, kaip ir Azure aplinkoje.

## Paleidimas

Iš saugyklos šakninio katalogo:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOS arba Linux sistemoje naudokite `python3` jei `python` nėra jūsų PATH kelyje.

### Numatoma išvestis

Procesų ID, prievadai, sekimo ID ir trukmės kiekvieno paleidimo metu skiriasi. Replikų
eiliškumas gali prasidėti nuo `B`. Šis pavyzdys iš įrašyto paleidimo:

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

Kiekviename `[A#9:502 -> B#10:200]` pėdsake nurodoma replika, JSON-RPC `id`ir
kiekvieno bandymo HTTP būsena. Sistemoje Windows užbaigus procesą grąžinamas išėjimo kodas
`1`. Išėjimo kodas `70` gaunamas iš bandomojo kabliuko, kuris sugadina repliką po to, kai ji
patvirtina operaciją.

## Kodėl nereikia sesijos susiejimo

Specifikacijoje MCP apibrėžiamas kaip būsenos neturintis protokolas. Skiltyje
[Būsenos neturėjimas](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
serveriai **NETURĖTŲ** reikalauti, kad klientas pakartotinai naudotų tą patį ryšį ar
procesą, o užklausas apimanti būsena **TURI** būti nurodoma aiškiu
identifikatoriumi, kurį klientas perduoda su kiekviena užklausa. Per
[Streamable HTTP transportą](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
protokolo lygmens sesijos pašalintos, todėl nėra jokio `Mcp-Session-Id` pagal kurį reikėtų parinkti maršrutą.

Taigi jūsų kodui lieka dvi užduotys:

1. **Laikykite būseną ne proceso viduje.** Abi replikos atidaro tą patį SQLite failą.
   Kiekvienas įrankio iškvietimas atidaro atskirą trumpą operaciją, o įrašams naudojama
   `BEGIN IMMEDIATE`, kad abu procesai niekada neįterptų įrašo dalių vienas į kito operaciją.
2. **Kiekvieną kartą autorizuokite nuorodos naudojimą.** `create_basket` grąžina
   nenuspėjamą `basket_id`, o saugykloje įrašomas ją turinčio subjekto identifikatorius
   nuorodos. `view_basket` ir `add_item` ieško krepšelio *ir* savininko. bob
   gauna tokį patį `Basket unavailable` atsakymą apie kito asmens krepšelį kaip ir apie
   neegzistuojantį krepšelį, todėl klaida nepatvirtina, kad nuoroda yra
   tikra.

Kadangi abi užduotys įgyvendinamos kode ir duomenyse, Azure Container Apps nuostata
[sesijos susiejimas](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
paliekama numatytoji, `none`.

## Perkraukite repliką ir išsaugokite būseną

`fleet.kill("A")` užbaigia A replikos procesą. Balansavimo serveriui nepavyksta
prisijungti, todėl jis siunčia užklausą B replikai, kuri iš saugyklos nuskaito krepšelį.
`fleet.restart("A")` paleidžia naują procesą su nauju proceso ID ir nauju
prievadu, o balansavimo serveriui pranešamas naujas adresas. Iš naujo paleista A replika aptarnauja
krepšelį, kurio sukūrimo ji nematė. Tai mastelio didinimo ypatybė: nė viena replika
nieko nevaldo.

## Pakartokite užklausą nesukeldami pasikartojančio šalutinio poveikio

Pavojingas gedimo atvejis – replika, kuri patvirtina operaciją, bet nustoja veikti dar prieš
atsakydama. Bandomasis kabliukas būtent taip elgiasi su `cheese` iškvietimu:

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

Saugų pakartojimą užtikrina dvi taisyklės:

- **Naujas JSON-RPC `id` kiekvienam bandymui.** ID `id` susieja tik atsakymą
  su jo užklausa. Specifikacijoje reikalaujama, kad jis skirtųsi nuo visų užklausų,
  kurių siuntėjas vis dar laukia atsakymo, tačiau nieko nesakoma apie tai, ar darbas
  jau atliktas. SDK kiekvienam bandymui priskiria naują `id` , todėl nenaudokite
  ID `id` pasikartojantiems veiksmams aptikti.
- **Tas pats operacijos raktas tai pačiai intencijai.** `add_item` pridėkite
  `create_basket` ir reikalaukite `operation_key`. Saugykla išsaugo kiekvieną raktą, pagal
  subjektą, kartu su argumentų piršto atspaudu ir rezultatu toje pačioje
  operacijoje kaip ir pakeitimą. Pakartotinai pateikus tuos pačius argumentus, grąžinamas
  išsaugotas rezultatas su `replayed: true`. Pakartotinai pateikus *kitokius* argumentus, užklausa
  atmetama su `Operation key already used for a different request`.

`client.py` pakartoja tik tik skaitomų įrankių iškvietimus arba iškvietimus su operacijos raktu.
Raktai ir krepšeliai nustoja galioti, todėl saugyklos dydis išlieka ribotas.

## Susiekite sekimo duomenis tarp replikų

Specifikacijoje rezervuoti `traceparent`, `tracestate`, taip pat `baggage` raktai
W3C Trace Context standartui [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
. `client.py` siunčia vieną sekimo ID visai `cheese`
operacijai ir naują intervalo ID kiekvienam bandymui:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Balansavimo serveris užrašo persiųstą sekimo ID, o kiekviena replika įrašo JSON
`tool_call` žurnalo eilutę su `trace_id`, `parent_span_id`, `jsonrpc_id`, ir
`operation_key`. Numatomoje išvestyje A replika užregistravo patvirtintą
bandymą, o B replika – pakartojimą; abu pažymėti tuo pačiu sekimo ID
`ba68082fee58d280957fa593d06a6a0d`. Ieškokite šio ID ir rasite abu intervalus.
Netinkamai suformuotas `traceparent` ignoruojamas, o replika pradeda naują sekimą.

Šiame laboratoriniame darbe įrašomos žurnalo eilutės, o ne eksportuojami OpenTelemetry intervalai, todėl jas
galite skaityti nenaudodami rinkiklio. Laukų pavadinimai atitinka tuos, kuriuos
siųstų eksportuotojas.

## Matuokite delsą, iškvietimus ir saugyklos operacijas

Delsos lentelėje pateikiama po vieną eilutę kiekvienam replikos *procesui*, , todėl iš naujo paleista replika
gauna naują eilutę:

- **Paleidimo trukmė, ms**: nuo proceso paleidimo iki to momento, kai jis tampa veiksnus `/healthz`.
- **Šaltasis paleidimas, ms**: pirmoji šio proceso aptarnauta MCP užklausa.
- **Šiltasis p50, ms**: likusių užklausų mediana.
- **Užklausos** ir **saugyklos operacijos**: skaičiuojamos kliento, kiekvienos
  replikos `/stats` maršruto ir žurnalo eilučių. Testai patikrina, ar šie
  trys skaičiai sutampa.

Tai vieno kompiuterio vietinio ryšio matavimai. Jie parodo, kur prarandamas laikas,
pavyzdžiui, paleidžiant interpretatorių, tačiau neatspindi delsos debesijoje. Testais tikrinami
invariantai, o ne laiko slenksčiai: abi replikos aptarnavo užklausas ir būsena išliko.

## Įvertinkite išlaidas pagal atliktus matavimus

`cost_estimate.py` yra **įvertis**, , pažymėtas kaip inžinerinė praktika. Tai
nėra sąskaita, kainoraštis ar protokolo reikalavimas:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Kurse kainos nepateikiamos, nes jos keičiasi ir priklauso nuo regiono bei
valiutos. Nukopijuokite `prices.example.json` į `prices.json`, įrašykite vieneto
kainas iš susietų Azure kainodaros puslapių ir paleiskite:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

Įvertis pagrįstas vCPU ir atminties dydžiais, atitinkančiais `infra/main.bicep`. Jis
neatskaičiuoja mėnesinio nemokamo limito, nes juo dalijasi visos jūsų
prenumeratos programos. Linijinis mastelio keitimo skaičiavimas užimtai programai pervertina skaičiavimo išteklių išlaidas, o
nepakankamai jas įvertina, kai `minReplicas` palieka veikti neveikiančias replikas, todėl diegdami palyginkite jį
su tikraisiais skaičiais.

## Ilgai trunkantys srautai ir prieglobos apribojimai

Trumpi įrankių iškvietimai tinka beveik bet kuriai prieglobos platformai. Tačiau `subscriptions/listen` srautas yra
kitoks: tai viena užklausa, kurios atsakymas lieka atviras.

| Klausimas | `subscriptions/listen` (Protokolas) | Azure Container Apps | Azure Functions, HTTP aktyviklis |
| --- | --- | --- | --- |
| Kiek gali trukti viena užklausa? | Protokolas trukmės neriboja. Srautas lieka atviras, kol klientas atšaukia užklausą, serveris ją užbaigia arba ryšys nutrūksta. | Įėjimo taško [užklausos laiko limitas yra 240 sekundžių](https://learn.microsoft.com/azure/container-apps/ingress-overview). Aukščiausiosios pakopos įėjimo taškas, veikiantis apmokestinamame dedikuotame apkrovos profilyje, numato [4–30 minučių neveiklos limitą užklausai](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (pagal numatytąją nuostatą – 4). | HTTP aktyvikliu paleista funkcija turi atsakyti per [230 sekundžių](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) pagal bet kurį planą. Vėliau iškvietėjas gauna `502` , nors funkcija toliau veikia. |
| Atskiras vykdymo laiko limitas | Nėra. | Užklausai nėra jokio kito limito, išskyrus įėjimo taško limitą. Replikos veikia tol, kol sumažinamas mastelis. | Funkcijos laiko limitas: pagal numatytąją nuostatą Consumption plane – 5 minutės, daugiausia 10. Flex Consumption, Premium ir Dedicated planuose – pagal numatytąją nuostatą 30 minučių. |
| Kas nutinka netikėtai nutrūkus srautui? | Ryšio [transportas nutrūksta nepateikęs užbaigimo rezultato](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Klientas gali prisijungti iš naujo, turi dar kartą siųsti `subscriptions/listen` užklausą ir turėtų iš naujo gauti dabartinę būseną, nes praleisti pranešimai neatkuriami. | Taikomos tos pačios protokolo taisyklės. Mastelio mažinimas arba nauja versija taip pat gali nutraukti atvirus srautus. | Taikomos tos pačios protokolo taisyklės, tačiau tai nutinka gerokai dažniau. |
| Tinkamumas šiam laboratoriniam darbui | Nenaudojama. Šio darbo įrankiai atlieka trumpus iškvietimus. | Tinka trumpiems iškvietimams. Ilgiems srautams reikia kliento, kuris prisijungia iš naujo ir vėl gauna duomenis. | Trumpi iškvietimai tinka. Ilgai veikiantis klausymosi srautas netelpa į HTTP laiko limitą. |

Prieglobos apribojimai yra platformos ypatybės. Sprendimas, ar priimtini dažni pakartotiniai prisijungimai, yra
inžinerinė praktika, o ne protokolo reikalavimas. Čia nepatikrinta, ar 240 sekundžių
Container Apps limitas nutraukia srautą, kuris ir toliau siunčia įvykius.
Prieš pasikliaudami tuo, išbandykite savo diegimo aplinkoje.

## Pasirinktinai: įdiekite į Azure Container Apps neišleisdami daug lėšų

> [!IMPORTANT]
> **NEPATIKRINTAS diegimas.** Kurso autoriai sukompiliavo ir patikrino lint įrankiu
> `infra/main.bicep` naudodami Bicep CLI 0.49.2, tačiau nesukūrė atvaizdo ir
> ją įdiekite. Atliekant šiuos veiksmus sukuriami apmokestinami ištekliai: Basic
> konteinerių registras, saugyklos paskyra, Log Analytics darbo sritis ir
> konteinerio programa. Biudžetas siunčia įspėjimus, bet nesustabdo išlaidų, o išlaidų
> duomenys gali vėluoti 8–24 valandas. Baigę viską pašalinkite.

`infra/main.bicep` padeda sumažinti diegimo apimtį:

- `minReplicas: 0` pagal numatytuosius nustatymus, todėl programa [sumažinama iki nulio](https://learn.microsoft.com/azure/container-apps/scale-app)
  ir neveikdama nesukuria naudojimo mokesčių.
- `maxReplicas: 2`, didžiausia reikšmė, kurią leidžia šablonas.
- Seanso išlaikymas `none`, vienos redakcijos režimas ir 0,25 vCPU bei 0,5 GiB kiekvienai
  replikai.
- Log Analytics dienos duomenų įkėlimo riba ir 30 dienų saugojimo laikotarpis.
- Mėnesio biudžetas su įspėjimais pasiekus 50 % ir 90 % faktinių išlaidų bei 100 %
  prognozuojamų išlaidų.
- Atvaizdas atsisiunčiamas naudojant valdomąją tapatybę, o atsitiktiniai nešiklio žetonai perduodami kaip
  paslaptis. Serveris atsisako paleisti ne per loopback sąsają su viešaisiais pavyzdiniais
  žetonais.

> [!WARNING]
> Šablonas prijungia SQLite failą iš Azure Files bendrinamo katalogo. Taip
> šioje užduotyje paliekamas tik vienas kintamasis, tačiau SQLite naudojimas per tinklo failų sistemą
> saugus tik esant mažam lygiagretumui; žr.
> [pačios SQLite gaires](https://www.sqlite.org/useovernet.html). Tikram
> srautui tą pačią saugyklos sąsają naudokite su valdoma duomenų baze.

Diekite naudodami PowerShell 7 ir Azure CLI. `az acr build` sukuria atvaizdą
Azure, todėl Docker nereikia:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Scenarijus išveda MCP URL ir nustato `TWO_REPLICAS_TOKEN` bei
`TWO_REPLICAS_BOB_TOKEN` jūsų PowerShell sesijoje jų neišvesdamas.

Norėdami išmatuoti dviejų įšilusių replikų veikimą, matavimo metu padidinkite tik minimalų replikų skaičių:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Norėdami išmatuoti šalto paleidimo laiką, palaukite, kol programa bus sumažinta iki nulio. Replikų skaičius sumažinamas
pasibaigus laukimo laikotarpiui, todėl patikrinkite naudodami
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Tada vėl paleiskite klientą. Pirmoji jo užklausa apima ir replikos paleidimą.

Replikų pavadinimai gaunami iš `CONTAINER_APP_REPLICA_NAME` aplinkos kintamojo.
Saugyklos operacijos ir sekimo koreliacija pateikiamos
[konsolės žurnaluose, esančiuose Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Faktines išlaidas išmatuokite Azure portale: atidarykite **Išlaidų valdymas** > **Išlaidų
analizę**, nustatykite išteklių grupės aprėptį, grupuokite pagal **matuoklį**, ir pasirinkite
dienos detalumą. Palyginkite rezultatus su savo `cost_estimate.py` išvestimi ir pakoreguokite
prielaidas. Palaukite parą, kol duomenys bus gauti.

Pašalinkite visus išteklius:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Antroji komanda išveda `false` kai šalinimas baigiamas.

## Patikra

Paleiskite testus iš `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Tikėtinas rezultatas: `7 passed`. Kiekvienas testas paleidžia atskirą replikų porą, todėl
rinkinys veikia minutę ar dvi. Pridėkite `-s` jei norite matyti delsos lentelę.

| Kriterijus | Testas |
| --- | --- |
| Užklausos pakaitomis apdorojamos dviejuose procesuose, o vienos replikos sukurta nuoroda veikia ir kitoje, nenaudojant seanso antraštės | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Kitas subjektas abiejose replikose neturi prieigos, o užklausa be žetono gauna `401` | `test_other_principal_is_denied_on_either_replica` |
| Sustabdykite repliką, kuri sukūrė nuorodą, tęskite darbą kitoje, paleiskite sustabdytą repliką iš naujo ir abiejose perskaitykite tą pačią būseną; bob vis dar neturi prieigos | `test_recycling_a_replica_preserves_authorized_state` |
| Po įvykdymo įvykusi avarija pakartojama naudojant naują JSON-RPC `id` ir tą patį operacijos raktą, todėl nesukuriamas pasikartojantis elementas; pakartotinai panaudoti raktą su kitais argumentais neleidžiama | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Viena sekimo ID susieja balansavimo priemonę ir abi replikas; netaisyklingas `traceparent` pradeda naują sekimą | `test_traceparent_correlates_spans_across_replicas` |
| Išmatuojama šalto ir įšilusio veikimo delsa, užklausos kiekvienai replikai ir saugyklos operacijos; jos suskaičiuojamos trimis būdais ir panaudojamos paženklintam įverčiui | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Replika, susieta su sąsaja už loopback ribų, atsisako viešųjų pavyzdinių žetonų | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Pasitikrinkite:

- Kodėl balansavimo priemonė gali perjungti į kitą serverį nutrūkus ryšiui, bet negali to padaryti po to, kai jau
  išsiuntė užklausą?
- Kas nutiktų, jei pakartojant užklausą būtų panaudotas tas pats operacijos raktas, bet pakeistas
  elementas?
- Kurie lentelėje pateikti skaičiai Azure aplinkoje pasikeistų, o kurie liktų
  tokie patys?

## Šaltinių kilmė

Specifikacija (2026-07-28):

- [Būsenos neturėjimas](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  ir [`_meta` sekimo kontekstas](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Srautinio HTTP perdavimo protokolas](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Prenumeratos ir atšaukimas](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([versija](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`ir `streamable_http_app()` su
  `stateless_http=True` ir `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` perduoda kliento `_meta`, įskaitant
  `traceparent`: `src/mcp/server/mcpserver/context.py` ir
  `src/mcp/server/context.py`.
- Naujas JSON-RPC `id` kiekvienai užklausai: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Klaida `502` iš balansavimo priemonės pateikiama kaip `MCPError` su kodu `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure dokumentacija svetainėje Microsoft Learn:

- [Įeinančio srauto apžvalga](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [seanso išlaikymas](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  ir [aplinkos įeinančio srauto parametrai](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Mastelio keitimo taisyklės ir replikų ribos](https://learn.microsoft.com/azure/container-apps/scale-app),
  [būklės tikrinimo užklausos](https://learn.microsoft.com/azure/container-apps/health-probes),
  ir [Azure Files saugyklos prijungimai](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Atsiskaitymas ir nemokamas kreditas](https://learn.microsoft.com/azure/container-apps/billing)
  ir [įtaisytieji aplinkos kintamieji](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions skirtasis laikas](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  ir [HTTP aktyviklio apribojimai](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Biudžetų kūrimas](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  ir [Log Analytics dienos riba](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Kainos: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), ir
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Kurso autoriai sukompiliavo ir patikrino naudodami `infra/main.bicep` (Bicep CLI 0.49.2,
be įspėjimų) bei išanalizavo naudodami `infra/deploy.ps1` be klaidų. Nebuvo patikrinta: šablono
diegimas, atvaizdo kūrimas, diegimo scenarijaus vykdymas,
SQLite užrakinimas Azure Files, biudžeto šalinimas, KQL užklausos, faktinės išlaidos
ir tai, kaip Container Apps arba Functions apdoroja ilgą `subscriptions/listen`
srautą.

## Kas toliau

Grįžkite į [10 laboratorinį darbą apie diegimo strategijas](../README.md)arba skaitykite, kaip
[keisti būsenos neturinčios MCP programos mastelį](../../../05-AdvancedTopics/mcp-scaling/README.md)
ir taikyti gamybinės aplinkos šablonus.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->