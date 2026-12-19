# Suorita sama kutsu kahdessa oikeassa replikassa

> Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tämä valinnainen osio syventää [labraa 10, käyttöönottostrategioita](../README.md). Aluksi käynnistät
kaksi MCP-palvelinta erillisinä käyttöjärjestelmäprosesseina, asetat niiden eteen
vuorottelevan välityspalvelimen
ja annat niille yhteisen tallennustilan. Sitten rikot tarkoituksella toisen niistä ja tarkistat, ettei kutsuja huomaa sitä.

Ajattele narikkaa, jossa on kaksi työntekijää ja yksi vaateteline. Numerosi on
telineessä, ei työntekijän muistissa, joten kumpi tahansa työntekijä voi hakea
takkisi. Työntekijä tarkistaa silti, että numero kuuluu sinulle. Jos toinen työntekijä
lähtee tauolle, toinen jatkaa työskentelyä saman telineen äärellä.

Varaa paikalliseen osuuteen 45–60 minuuttia. Azure-osuus on valinnainen.

## Mitä opit

- Miksi 2026-07-28-palvelin ei tarvitse istuntokiinnitystä ja mikä korvaa sen.
- Miten palvelimen myöntämä tunniste pysyy sidottuna sen luoneeseen kutsujaan
  jokaisessa replikassa.
- Miten uudelleenyritys tehdään turvallisesti, jos replika kuolee commitoinnin jälkeen: uusi JSON-RPC
  `id`, sama sovellustason operaation avain ja ei päällekkäisiä sivuvaikutuksia.
- Miten W3C:n `traceparent` -tunniste `_meta` mahdollistaa eri
  replikoiden jälkien yhdistämisen.
- Miten mitataan kylmä ja lämmin viive, kutsut replikaa kohden ja tallennusoperaatiot, ja muunnetaan määrät kustannus
  arvioksi *arvio*.
- Miksi pitkä `subscriptions/listen` virta ja palvelimettoman ympäristön aikarajat vetävät
  eri suuntiin.

## Edellytykset

- Suorita [tilattomat pyynnöt ja eksplisiittiset tunnisteet](../../../03-GettingStarted/17-stateless-core/README.md).
  Tässä laboratoriossa sen prosessin sisäiset replikat siirretään oikeisiin prosesseihin.
- Lue [tilauksista ja muutostapahtumista](../../../03-GettingStarted/19-subscriptions/README.md)
  vertailutaulukkoa varten, joka tulee vastaan myöhemmin tässä laboratoriossa.
- CPython 3.13.17 (kurssin kohdeversio) ja `mcp==2.3.0`. Tallennetut suoritukset
  alla on tehty Windowsissa CPython 3.13.14:llä.
- Paikalliseen osuuteen ei tarvita Dockeria, pilvitiliä, mallin API:a eikä tunnistetietoja.

## Miten testikokonaisuus toimii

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

| Tiedosto | Rooli |
| --- | --- |
| `server.py` | Yksi replika. Tilaton Streamable HTTP `MCPServer` JSON-vastauksilla. Työkalut `create_basket`, `add_item`, ja `view_basket`. Yhdistää bearer-tunnisteen käyttäjään, lisää `x-replica` - ja `x-replica-pid` vastausotsakkeet sekä tarjoaa `/healthz`. |
| `balancer.py` | Pieni vuorotteleva käänteinen välityspalvelin. Se ei koskaan kiinnitä kutsujaa tiettyyn replikaan. Jos yhteyttä ei saada, se yrittää seuraavaa replikaa. Jos replika kuolee pyynnön lähettämisen jälkeen, se palauttaa `502` -vastauksen `x-upstream-error: after-send`, koska se ei voi tietää, ehtikö työkalu tehdä commitin. |
| `fleet.py` | Käynnistää molemmat replikat ja kuormantasaajan dynaamisesti valituissa loopback-porteissa, odottaa `/healthz` määräaikaan asti ja sammuttaa tai käynnistää replikan uudelleen. |
| `client.py` | Suorittaa skenaarion, tallentaa kunkin pyynnön käsitelleen replikaan, yrittää turvallisesti uudelleen ja tulostaa mittaukset. |
| `cost_estimate.py` | Muuntaa mitatut määrät nimetyksi kustannusarvioksi. |
| `test_two_replicas.py` | Seitsemän testiä, jotka todistavat invariantit. |
| `Dockerfile`, `../infra/` | Valinnainen Azure Container Apps -käyttöönotto. Kurssin tekijät eivät suorittaneet sitä. |

Kuormantasaaja on erillinen prosessi eikä asiakaspuolen vuorotteluratkaisu. Asiakaspuolen
silmukka voisi valita replikat itse, mutta silloin asiakkaasi tietäisi
replikoista, ja juuri tämän oikea kuormantasaaja piilottaa. Välityspalvelimen ansiosta
asiakas näkee yhden URL-osoitteen, kuten Azuressa.

## Suorita

Tee näin repositorion juuresta:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOS- tai Linux-järjestelmässä käytä komentoa `python3` jos `python` ei löydy hakupolustasi.

### Odotettu tuloste

Prosessitunnukset, portit, jälkitunnisteet ja ajoitukset vaihtelevat jokaisella suorituskerralla. Replikoiden
järjestys voi alkaa arvolla `B`. Tämä on tallennetusta suorituksesta:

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

Kukin `[A#9:502 -> B#10:200]` jälki luettelee yrityksen replikaan, JSON-RPC:n `id`ja
HTTP-tilan. Windowsissa tapetun prosessin poistumiskoodi on
`1`. Poistumiskoodi `70` tulee testikoukusta, joka kaataa replikan sen
tehtyä commitin.

## Miksi istuntokiinnitystä ei tarvita

Määritys määrittelee MCP:n tilattomaksi protokollaksi. Kohdassa
[Tilattomuus](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
palvelinten **EI PITÄISI** edellyttää, että asiakas käyttää uudelleen samaa yhteyttä tai
prosessia, ja useiden pyyntöjen yli ulottuva tila **TÄYTYY** ilmaista eksplisiittisellä
tunnisteella, jonka asiakas välittää jokaisessa pyynnössä. Streamable HTTP:n
[siirtotapa](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
poisti protokollatason istunnot, joten reititystä varten ei ole `Mcp-Session-Id` tunnistetta.

Koodillasi on siis kaksi tehtävää:

1. **Säilytä tila prosessin ulkopuolella.** Molemmat replikat avaavat saman SQLite-tiedoston.
   Jokainen työkalukutsu avaa oman lyhyen transaktionsa, ja kirjoituksissa käytetään
   `BEGIN IMMEDIATE`, jotta prosessit eivät koskaan lomita osittaisia kirjoituksia.
2. **Valtuuta tunnisteen jokainen käyttökerta.** `create_basket` palauttaa
   ennalta arvaamattoman `basket_id`tunnisteen, ja tallennustila kirjaa sen omistavan käyttäjän
   . `view_basket` ja `add_item` hakevat ostoskorin *sekä* omistajan. bob
   saa saman `Basket unavailable` vastauksen toisen omistamasta ostoskorista kuin sellaisesta
   ostoskorista, jota ei ole olemassa, joten virhe ei vahvista tunnisteen olevan
   todellinen.

Koska molemmat tehtävät hoidetaan koodissa ja datassa, Azure Container Apps -asetus
[istuntokiinnitykselle](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
jätetään oletusarvoonsa, `none`.

## Kierrätä replika ja säilytä tila

`fleet.kill("A")` päättää replika A:n prosessin. Kuormantasaajan yhteysyritys
epäonnistuu, joten se lähettää pyynnön B:lle, joka lukee ostoskorin tallennustilasta.
`fleet.restart("A")` käynnistää uuden prosessin, jolla on uusi prosessitunnus ja uusi
portti, ja kuormantasaajalle ilmoitetaan uusi osoite. Uudelleenkäynnistetty A käsittelee sitten
ostoskorin, jonka luomista se ei koskaan nähnyt. Tämä on skaalautuvuuden ominaisuus: mikään replika
ei omista mitään.

## Yritä uudelleen aiheuttamatta päällekkäistä sivuvaikutusta

Vaarallinen virhetilanne syntyy, kun replika tekee commitin ja kuolee ennen kuin
vastaa. Testikoukku tekee juuri näin `cheese` kutsulle:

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

Uudelleenyritys on turvallinen kahden säännön ansiosta:

- **Uusi JSON-RPC `id` jokaiselle yritykselle.** Tunniste `id` yhdistää vastauksen
  pyyntöön. Määritys edellyttää, että se eroaa kaikista pyynnöistä, joiden vastausta
  lähettäjä vielä odottaa, mutta se ei kerro, tapahtuiko työ
  jo. SDK luo uuden `id` tunnisteen jokaista yritystä varten, joten älä
  käytä `id` tunnistetta kaksoiskappaleiden havaitsemiseen.
- **Sama operaation avain samalle tarkoitukselle.** `add_item` ja
  `create_basket` edellyttävät `operation_key`avainta. Tallennustila tallentaa kunkin avaimen käyttäjäkohtaisesti
  argumenttien sormenjäljen ja tuloksen kanssa samassa
  transaktiossa kuin muutoksen. Uusinta samoilla argumenteilla palauttaa
  tallennetun tuloksen tilalla `replayed: true`. Uusinta *eri* argumenteilla
  hylätään virheellä `Operation key already used for a different request`.

`client.py` yrittää uudelleen vain vain luku -työkaluja tai kutsuja, joissa on operaation avain.
Avaimet ja ostoskorit vanhenevat, joten tallennustilan koko pysyy rajattuna.

## Yhdistä jäljet replikoiden välillä

Määritys varaa `traceparent`, `tracestate`- ja `baggage` avaimet
kohdassa [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Contextille. `client.py` lähettää yhden jälkitunnisteen koko `cheese`
operaatiolle ja uuden aikajännetunnisteen jokaiselle yritykselle:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Kuormantasaaja kirjaa välittämänsä jälkitunnisteen, ja jokainen replika kirjoittaa JSON-muotoisen
`tool_call` lokirivin, jossa on `trace_id`, `parent_span_id`, `jsonrpc_id`ja
`operation_key`. Odotetussa tulosteessa replika A kirjasi commitin tehneen
yrityksen ja replika B uusinnan, molemmat jälkitunnisteella
`ba68082fee58d280957fa593d06a6a0d`. Etsi tunnistetta, niin löydät molemmat aikajänteet.
Virheellisesti muotoiltu `traceparent` ohitetaan, ja replika aloittaa uuden jäljen.

Tässä laboratoriossa kirjoitetaan lokirivejä OpenTelemetry-aikajänteiden viennin sijaan, joten niitä
voi lukea ilman keräintä. Kenttien nimet vastaavat niitä, jotka
viejä lähettäisi.

## Mittaa viive, kutsut ja tallennusoperaatiot

Viivetaulukossa on yksi rivi replikan *prosessia*, kohden, joten uudelleenkäynnistetty replika
saa uuden rivin:

- **Käynnistys ms**: prosessin käynnistämisestä siihen, että se vastaa onnistuneesti `/healthz`.
- **Kylmä ms**: ensimmäinen kyseisen prosessin käsittelemä MCP-pyyntö.
- **Lämmin p50 ms**: muiden pyyntöjen mediaani.
- **Pyynnöt** ja **tallennusoperaatiot**: lasketaan asiakkaan, kunkin replikan
  reitin `/stats` ja lokirivien perusteella. Testit tarkistavat, että
  kaikki kolme täsmäävät.

Nämä ovat yhden koneen loopback-mittauksia. Ne osoittavat, mihin aika kuluu,
esimerkiksi tulkin käynnistykseen, mutta eivät kuvaa pilviviivettä. Testit tarkistavat
invariantteja, eivät ajoituksen raja-arvoja: molemmat replikat palvelivat pyyntöjä ja tila säilyi.

## Arvioi kustannukset mitattujen lukujen perusteella

`cost_estimate.py` on **arvio**, joka on merkitty tekniseksi käytännöksi. Se
ei ole lasku, hinnasto eikä protokollavaatimus:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Kurssimateriaali ei sisällä hintoja, sillä ne muuttuvat ja riippuvat alueesta ja
valuutasta. Kopioi `prices.example.json` tiedosto nimellä `prices.json`, täytä yksikköhinnat linkitetyiltä Azure-hinnoittelusivuilta ja suorita:
Arviossa käytetään vCPU- ja muistimääriä, jotka vastaavat

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

arvoja. Se `infra/main.bicep`ei vähennä kuukausittaista maksutonta osuutta, koska se on yhteinen kaikille
tilauksesi sovelluksille. Lineaarinen skaalaus yliarvioi kiireisen sovelluksen laskentatarpeen ja
aliarvioi sitä, kun
pitää käyttämättömiä replikoita käynnissä, joten vertaa arviota `minReplicas` todellisiin lukuihin, jos otat sen käyttöön.
Pitkäikäiset virrat ja isännöinnin rajoitukset

## Lyhyet työkalukutsut sopivat lähes mihin tahansa isäntäympäristöön. Sen sijaan

virta `subscriptions/listen` on
erilainen: kyseessä on yksi pyyntö, jonka vastaus pysyy avoinna.

| Kysymys | `subscriptions/listen` (protokolla) | Azure Container Apps | Azure Functions, HTTP-triggeri |
| --- | --- | --- | --- |
| Kuinka kauan yksi pyyntö voi kestää? | Protokollassa ei ole enimmäiskestoa. Virta pysyy avoinna, kunnes asiakas peruuttaa sen, palvelin päättää sen tai siirtotapa sulkeutuu. | Ingressin [pyynnön aikakatkaisu on 240 sekuntia](https://learn.microsoft.com/azure/container-apps/ingress-overview). Premium-ingress, joka toimii laskutettavassa dedikoidussa työkuvaprofiilissa, lisää [pyynnön toimettomuuden aikakatkaisun, jonka kesto on 4–30 minuuttia](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (oletusarvo 4). | HTTP-triggeröidyn funktion on vastattava [230 sekunnissa](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) kaikilla palvelupaketeilla. Sen jälkeen kutsuja saa vastauksen `502` kun funktio jatkaa toimintaansa. |
| Erillinen suoritusraja | Ei ole. | Ei pyyntökohtaista rajaa ingressin lisäksi. Replikat toimivat, kunnes ne skaalataan alas. | Funktion aikakatkaisu: Consumption-oletus 5 minuuttia, enintään 10. Flex Consumption-, Premium- ja Dedicated-palvelupaketeissa oletus on 30 minuuttia. |
| Mitä tapahtuu, kun virta päättyy odottamatta? | Siirtotapa [sulkeutuu ilman valmistumistulosta](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Asiakas voi muodostaa yhteyden uudelleen, sen on lähetettävä `subscriptions/listen` uudelleen, ja sen kannattaa hakea nykyinen tila, sillä väliin jääneitä ilmoituksia ei toisteta. | Samat protokollasäännöt. Skaalaus alas tai uusi versio voi myös päättää avoimet virrat. | Samat protokollasäännöt, mutta tämä tapahtuu paljon useammin. |
| Soveltuvuus tähän laboratorioon | Ei käytössä. Tämän laboratorion työkalukutsut ovat lyhyitä. | Sopii hyvin lyhyille kutsuille. Pitkät virrat edellyttävät asiakkaalta yhteyden uudelleenmuodostamista ja tietojen uudelleenhakua. | Lyhyet kutsut sopivat. Pitkäikäinen kuunteluvirta ei mahdu HTTP-rajaan. |

Isännöinnin rajoitukset ovat alustakohtaisia tosiasioita. Se, hyväksytäänkö tiheät yhteyden uudelleenmuodostamiset, on
tekninen käytäntö, ei protokollavaatimus. Sitä, katkeaako jatkuvasti tapahtumia lähettävä virta Container Appsin 240 sekunnin
rajan vuoksi, ei ole varmistettu
tässä. Testaa asia omassa käyttöönotossasi ennen kuin luotat siihen.

## Valinnainen: ota käyttöön Azure Container Appsissa edullisesti

> [!IMPORTANT]
> **KÄYTTÖÖNOTTOA EI OLE VARMISTETTU.** Kurssin tekijät käänsivät ja linttasivat
> `infra/main.bicep` Bicep CLI 0.49.2:lla, mutta eivät rakentaneet näköistiedostoa eivätkä
> ota se käyttöön. Vaiheet luovat laskutettavia resursseja: Basic-tason
> konttirekisterin, tallennustilin, Log Analytics -työtilan ja
> konttisovelluksen. Budjetti lähettää hälytyksiä, mutta ei pysäytä kulutusta, ja kustannus-
> tiedot voivat viivästyä 8–24 tuntia. Poista kaikki resurssit, kun olet valmis.

`infra/main.bicep` pitää käyttöönoton pienenä:

- `minReplicas: 0` oletusarvoisesti, joten sovellus [skaalautuu nollaan](https://learn.microsoft.com/azure/container-apps/scale-app)
  eikä sen käytöstä aiheudu maksuja joutoaikana.
- `maxReplicas: 2`, minkä verran mallipohja enintään sallii.
- Istunnon pysyvyys `none`, yhden revision tila sekä 0,25 vCPU:ta ja 0,5 GiB:tä kutakin
  replikaa kohti.
- Log Analyticsin päivittäinen tietojen sisäänoton enimmäismäärä ja 30 päivän säilytysaika.
- Kuukausibudjetti, jossa hälytykset lähetetään, kun toteutuneet kustannukset ovat 50 % ja 90 % tai
  ennustetut kustannukset 100 % budjetista.
- Näköistiedosto haetaan hallitulla identiteetillä, ja satunnaiset bearer-tunnukset välitetään
  salaisuutena. Palvelin kieltäytyy käynnistymästä loopback-osoitteen ulkopuolella julkisilla testitapauksen
  tunnuksilla.

> [!WARNING]
> Malli liittää SQLite-tiedoston Azure Files -jakoon. Näin tässä harjoituksessa on
> vain yksi liikkuva osa, mutta SQLitea on turvallista käyttää verkkotiedostojärjestelmässä
> vain vähäisessä samanaikaisessa käytössä, kuten
> [SQLiten omissa ohjeissa neuvotaan](https://www.sqlite.org/useovernet.html). Oikeaa
> liikennettä varten sijoita sama tallennussopimus hallittuun tietokantaan.

Ota käyttöön PowerShell 7:n ja Azure CLI:n avulla. `az acr build` luo näköistiedoston
Azuressa, joten et tarvitse Dockeria:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Skripti tulostaa MCP-URL-osoitteen ja asettaa `TWO_REPLICAS_TOKEN` sekä
`TWO_REPLICAS_BOB_TOKEN` PowerShell-istuntoosi tulostamatta niitä.

Jos haluat mitata kahta lämmintä replikaa, nosta vähimmäismäärää vain mittauksen ajaksi:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Jos haluat mitata kylmäkäynnistystä, odota, kunnes sovellus on skaalautunut nollaan. Skaalaus alas
tapahtuu jäähdytysajan jälkeen, joten tarkista asia komennolla
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Suorita sitten asiakasohjelma uudelleen. Sen ensimmäiseen pyyntöön sisältyy replikapalvelimen käynnistys.

Replikojen nimet saadaan `CONTAINER_APP_REPLICA_NAME` ympäristömuuttujasta.
Tallennustoiminnot ja jäljityksen korrelaatiotiedot saadaan
[Log Analyticsin konsolilokeista](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Mittaa todelliset kustannukset Azure-portaalissa: avaa **Kustannusten hallinta** > **Kustannusanalyysi
-näkymä**, aseta laajuudeksi resurssiryhmä, ryhmittele **mittarin**, mukaan ja valitse
päiväkohtainen tarkkuus. Vertaa sitä `cost_estimate.py` tulosteeseen ja säädä
oletuksiasi. Anna tietojen saapumiseen vuorokausi.

Poista kaikki resurssit:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Toinen komento tulostaa `false` poiston valmistuttua.

## Varmennus

Suorita testit komennolla `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Odotettu tulos: `7 passed`. Kukin testi käynnistää oman replikaparin, joten
testikokonaisuus kestää minuutin tai kaksi. Lisää valitsin `-s` nähdäksesi viiveiden taulukon.

| Kriteeri | Testi |
| --- | --- |
| Kutsut vuorottelevat kahden prosessin välillä, ja yhdestä replikasta saatu kahva toimii myös toisessa ilman istunto-otsaketta | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Toiselta pääkäyttäjältä evätään pääsy molemmissa replikoissa, ja pyyntö ilman tunnusta saa vastaukseksi `401` | `test_other_principal_is_denied_on_either_replica` |
| Lopeta replika, joka loi kahvan, jatka työskentelyä toisessa, käynnistä se uudelleen ja lue sama tila molemmista; bobilta evätään edelleen pääsy | `test_recycling_a_replica_preserves_authorized_state` |
| Vahvistuksen jälkeinen kaatuminen yritetään käsitellä uudelleen uudella JSON-RPC `id` -pyynnöllä ja samalla operaation avaimella ilman päällekkäistä kohdetta; avaimen käyttäminen uudelleen eri argumenteilla hylätään | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Yksi jäljitystunnus yhdistää kuormantasaajan ja molemmat replikoita; virheellinen `traceparent` käynnistää uuden jäljityksen | `test_traceparent_correlates_spans_across_replicas` |
| Kylmän ja lämpimän käynnistyksen viive, pyynnöt replikaa kohti ja tallennustoiminnot mitataan, lasketaan kolmella tavalla ja sisällytetään nimettyyn arvioon | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Loopback-osoitteen ulkopuolelle sidottu replika kieltäytyy hyväksymästä julkisia testitapauksen tunnuksia | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Testaa osaamisesi:

- Miksi kuormantasaaja voi siirtyä toiseen replikaaan yhteysvirheen jälkeen, mutta ei sen jälkeen, kun se on
  lähettänyt pyynnön?
- Mitä menisi pieleen, jos uudelleenyrityksessä käytettäisiin samaa operaation avainta mutta eri
  kohdetta?
- Mitkä taulukon luvut muuttuisivat Azuressa ja mitkä pysyisivät
  samoina?

## Lähdetietojen alkuperä

Määritys (2026-07-28):

- [Tilattomuus](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  ja [`_meta` jäljityksen konteksti](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Streamable HTTP -siirtotapa](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Tilaukset ja peruutukset](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([julkaisutiedot](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, sekä `streamable_http_app()` joka sisältää
  `stateless_http=True` ja `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` välittää asiakkaan `_meta`, mukaan lukien
  `traceparent`: `src/mcp/server/mcpserver/context.py` ja
  `src/mcp/server/context.py`.
- Uusi JSON-RPC `id` kutakin pyyntöä kohti: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Kuormantasaajasta tuleva `502` näkyy muodossa `MCPError` koodilla `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, Microsoft Learnissä:

- [Saapuvan liikenteen yleiskatsaus](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [istunnon pysyvyys](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  ja [ympäristön saapuvan liikenteen asetukset](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Skaalaussäännöt ja replikoiden enimmäismäärät](https://learn.microsoft.com/azure/container-apps/scale-app),
  [kuntotarkistukset](https://learn.microsoft.com/azure/container-apps/health-probes),
  ja [Azure Files -tallennustilan liitokset](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Laskutus ja maksuton hyvitys](https://learn.microsoft.com/azure/container-apps/billing)
  ja [sisäiset ympäristömuuttujat](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functionsin aikakatkaisut](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  ja [HTTP-käynnistimen rajoitukset](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Budjettien luominen](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  ja [Log Analyticsin päivittäinen enimmäismäärä](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Hinnat: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), ja
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Kurssin laatijat käänsivät ja linttasivat `infra/main.bicep` (Bicep CLI 0.49.2:lla,
eikä varoituksia ollut) sekä jäsensivät `infra/deploy.ps1` virheittä. Seuraavia asioita ei varmennettu: mallipohjan
käyttöönottoa, näköistiedoston luontia, käyttöönottoskriptin suoritusta,
SQLiten lukitusta Azure Filesissa, budjetin poistoa, KQL-kyselyitä, todellisia kustannuksia
eikä sitä, miten Container Apps tai Functions käsittelee pitkää `subscriptions/listen`
suoratoistoa.

## Mitä seuraavaksi

Palaa kohtaan [laboratorio 10, käyttöönottostrategiat](../README.md), tai lue
[tilattoman MCP-sovelluksen skaalaaminen](../../../05-AdvancedTopics/mcp-scaling/README.md)
tuotantokäytäntöjä varten.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->