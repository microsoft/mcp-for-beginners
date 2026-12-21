# Kataloogi vahemällu salvestamine rentnike andmeid jagamata

See õppetund põhineb versioonil [MCP spetsifikatsioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Kesktase. **Eeldatav aeg:** 45–60 minutit, seadistamiseks kuluvat aega arvestamata
ja allalaadimisi. Kasuta CPythonit `3.13.17` ja ametlikku `mcp` SDK-d `2.3.0`.

Enne alustamist läbige [lehekülgede kaupa pärimise õppetund](../pagination/README.md).
Selles kasutatakse sama kataloogiideed ja samu käske.

Õpi, kuidas server annab klientidele teada, kui kaua tulemus värskena püsib ja kes võivad seda
uuesti kasutada. Seejärel vaata, kuidas SDK klient korduvad lugemised vahemälust teenindab. Käivitatavad
serveri [server](../../../../04-PracticalImplementation/caching/server.py) ja [klient](../../../../04-PracticalImplementation/caching/client.py) kasutavad ametlikku SDK-d.
Sama stsenaariumi korral töötab ka [TypeScripti port](typescript/README.md) koos
TypeScripti SDK-ga.

## Õpieesmärgid

- Määra tulemusele `ttlMs` ja `cacheScope` või täida need serveriülese vihje põhjal.
- Ennusta, millised kliendikutsed jõuavad serverisse ja millised teenindatakse vahemälust,
  ning tõesta seda päringuid loendades.
- Vali `cache_mode` väärtused ühe kutse jaoks: `use`, `refresh`, või `bypass`.
- Hoia privaatsed tulemused ühes autoriseerimiskontekstis, kui vahemäluhoidlat
  jagatakse.
- Tühista värske kirje kehtivus, kui saabub muudatusteatis, ja ära kunagi salvesta vahemällu
  mitme edasi-tagasi päringuga (MRTR-i) korduskatset.
- Mõõda viibaprefiksi stabiilsust kataloogi vahemälust tabamiste määrast eraldi.

## Miks vahemällu salvestada?

Klient küsib sageli sama loendit või ressurssi mitu korda: enne iga
mudelivooru, pärast taasühendumist või siis, kui kasutaja avab paneeli. Kui vastus
pole muutunud, kulutab iga päring asjatult aega ja serveriressursse. Vahemällu salvestamise
[spetsifikatsioon](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) lubab serveril lisada täielikule tulemusele kaks vihjet:

| Väli | Tähendus | Näide selles õppetunnis |
| --- | --- | --- |
| `ttlMs` | Mitu millisekundit võib klient tulemust värskena käsitleda. `0` tähendab, et tulemus on kohe aegunud. | Kataloogiloend: `60000`. Reaalajas olek: `0`. |
| `cacheScope` | `"public"` kui tulemus ei sisalda kasutajapõhiseid andmeid, `"private"` kui sisaldab. | Kataloogikirjed: `public`. Profiil: `private`. |

Serverid **peavad** lisama need vihjed meetodite
`server/discover`tulemustele, neljale loendimeetodile ja meetodi `resources/read`tulemustele. Tulemuse
`input_required` vahetus
[mitme edasi-tagasi päringuga](../../03-GettingStarted/18-multi-round-trip/README.md)
ei saa vahemällu salvestada.

### TTL ei ole küsitlusintervall

Käsitle `ttlMs` parim-enne-kuupäevana, mitte äratuskellana. Klient kontrollib
värskust siis, kui tal andmeid vaja läheb, ja hangib need uuesti ainult siis, kui koopia on aegunud.
Spetsifikatsiooni järgi **EI TOHI** käsitleda TTL-i küsitlusintervallina,
mis käivitab automaatse taustal uuesti pärimise. Teostused, mis siiski otsustavad
küsitlusi teha, **PEAVAD** rakendama juhuslikku viivitust ja viivituse suurendamist.

Aegunud, värske ja vahemälust võetud kirje test näitab seda: kui kirje aegub,
päringute arv ei muutu enne, kui sinu kood kirje uuesti läbi loeb.

## Käivita täielik näide

Kasuta sellest kataloogist Pythoni käsku `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Klient käivitab serveri alamprotsessina, loeb mõnda ressurssi rohkem kui
korra ja prindib saadud vastused. Igal serveri vastusel on number, mis
suureneb iga serverisse jõudva lugemisega. Korduv number tähendab, et
klient teenindas lugemise vahemälust:

```json
{
  "supported_versions": ["2026-07-28"],
  "catalog": {"ttl_ms": 60000, "cache_scope": "public"},
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ]
}
```

Tegelik väljund on rohkematele ridadele taandega vormindatud. Tõlgenda seda nii:

- Teise üksuse lugemine on vahemälust tabamine, seega kordub vastuse 1 number.
- Reaalajas olekul on `ttlMs: 0`, nii et mõlemad lugemised jõuavad serverisse.
- Kolmas profiili lugemine kasutab `cache_mode="refresh"`. See hangib vastuse 5
  ja salvestab selle, nii et neljas lugemine kasutab uuesti vastust 5.

Kui PowerShell blokeerib aktiveerimise, käivita `.\.venv\Scripts\python.exe` selle asemel
iga käsu puhul `python` .

## Tutvu serveriga

[server.py](../../../../04-PracticalImplementation/caching/server.py) kasutab madala taseme SDK-d `Server` ja määrab vihjed kahel
viisil:

- **Serveriülene vihje.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  täidab mõlemad väljad igal `resources/list` leheküljel. Spetsifikatsioon nõuab, et
  ühe loendi iga lehekülg kasutaks sama `cacheScope`, ja serveriülene vihje
  tagab selle.
- **Tulemuspõhised väärtused.** Käsitleja `resources/read` tagastab `ttl_ms` ja
  `cache_scope` iga `ReadResourceResult`kohta, sest igal URI-l on vaja
  eri väärtusi. Käsitleja määratud väli on alati serveriülesest vihjest
  ülimuslik.

| Ressurss | `ttlMs` | `cacheScope` | Põhjus |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Kõigile sama ja muutub harva. |
| `account://profile` | `30000` | `private` | Sisu sõltub sellest, kes päringu esitab. |
| `status://live` | `0` | `private` | Muutub iga lugemiskorraga. |
| `report://export` | `30000` | `private` | Küsib kõigepealt vormingut mitme edasi-tagasi päringuga. Klient ei salvesta seda kunagi vahemällu, ükskõik mida vihjed ütlevad. |

`resources/list` tagastab need kuus ressurssi kolme kaupa, seega on teisel
leheküljel kursor `catalog-v1:3`. Profiili ja aruande tekst nimetavad
kutsuja, kes `build_server(caller=...)` selle saab. See argument tähistab
identiteeti, mille sinu autentimise vahevara tuvastab; vaikimisi on see „sisse
logitud kasutaja“.

Vali `public` ainult siis, kui tulemus ei sisalda midagi kutsujapõhist.
Jagatud lüüs või puhverserver võib avalikku tulemust teenindada igale kasutajale, isegi kui
algne päring oli autentitud.

## Tutvu kliendiga

SDK `Client` salvestab vaikimisi vahemällu. `Client(server, mode="2026-07-28")` kasutab
selle kliendi jaoks privaatset mälusisest hoidlat ja järgib serveri vihjeid. Hoia
kliendi kogu kasutusaja vältel autoriseerimiskontekst muutumatuna ka siis, kui
jagatud hoidlat ei kasutata. Vahemällu salvestamise väljalülitamiseks anna edasi `cache=None` .

Klient salvestab vahemällu ainult:

- Meetodi **esimest lehekülge** meetodist `tools/list`, `prompts/list`, `resources/list`ja meetodist
  `resources/templates/list`. Kursoriga jätkuleheküljed jõuavad alati
  serverisse. Tühi string kursorina loetakse kursoriks, mitte esimeseks
  leheküljeks.
- `resources/read` tulemused, URI järgi võtmega.

Kutse, millele antakse edasi `meta` , jõuab alati serverisse ning asendab seejärel
vahemällu salvestatud kirje.

### Ära kunagi salvesta MRTR-i korduskatset vahemällu

A [mitme edasi-tagasi päringuga vahetus](../../03-GettingStarted/18-multi-round-trip/README.md)
vastab päringule tulemusega `resultType: "input_required"`, seejärel proovib klient uuesti
kasutades `inputResponses` ja `requestState`. Spetsifikatsioon ütleb, et vahetulemused
koos `resultType: "input_required"` ei ole vahemällu salvestatavad ega sisalda vahemällu salvestamise
vihjeid. Samuti ütleb see, et tulemusi, mis saadakse päringu kordamisel
mitme edasi-tagasi päringu mehhanismi kaudu, st päringuid, mis sisaldavad
`inputResponses` või `requestState`—**EI TOHI** vahemällu salvestada, sest need sõltuvad
sisenditest, mida vahemälu võti ei hõlma.

`report://export` näitab, miks. Selle lõpptulemus sisaldab `ttlMs: 30000` ja
`cacheScope: "private"`, kuid tekst sõltub kasutaja valitud vormingust.
Kui klient salvestaks selle ainult URI alusel vahemällu, kasutaks järgmine lugemine
eelmist vastust uuesti, ilma uut päringut tegemata.

Pythoni SDK klient järgib seda reeglit sinu eest. See ei salvesta kunagi vahemällu tulemust,
mis saadi `input_required`kaudu, ja kutse, millele annad ette
`input_responses` või `request_state` , jõuab alati serverisse vahemälu lugemata või sinna kirjutamata.
Iga voor läheb arvesse päris päringuna: kaks
lugemist meetodist `report://export` jõuavad serverisse neli korda.

### Vahemälurežiimi valimine

Iga vahemällu salvestatav kutse aktsepteerib väärtust `cache_mode`:

| `cache_mode` | Loeb vahemälust? | Kirjutab vahemällu? | Kasuta siis, kui |
| --- | --- | --- | --- |
| `"use"` (vaikimisi) | Jah | Jah | Tavalised lugemised. |
| `"refresh"` | Ei | Jah | Tead, et andmed on muutunud, näiteks pärast enda tehtud kirjutamist. |
| `"bypass"` | Ei | Ei | Vajad ühekordset värsket vastust vahemälu mõjutamata. |

### Kui kirjed eemaldatakse

TTL pole ainus põhjus, miks kirje aegunuks muutub. Klient eemaldab kirjeid ka järgmistel juhtudel:

- Loendi esimene lehekülg, kui jätkukursor tagastab `-32602`
  (`Invalid Params`). Spetsifikatsioon ütleb, et kui kursor muutub
  kehtetuks, **PEAKS** klient eemaldama kõik vahemällu salvestatud leheküljed ja hankima need uuesti
  algusest peale.
- Loend või ressurss, kui sobiv muutmissündmus saabub
  `subscriptions/listen` voo kaudu. Õppetund
  [tellimuste kohta](../../03-GettingStarted/19-subscriptions/README.md)
  tutvustab voogu ennast.

### Kehtetuks muutmine muutmisteatise saabumisel

Spetsifikatsioon ütleb, et kui asjakohane teatis saabub ajal, mil
vahemällu salvestatud vastus on endiselt värske, siis teatis **muudab** vahemällu salvestatud
vastuse kehtetuks ja seda tuleb käsitleda kohe aegununa. Jaotises `2026-07-28`saabuvad muutmisteatised
voo kaudu, seega saad neid ainult siis, `subscriptions/listen` kui
plokk on avatud. `client.listen(...)` Lõpeta plokk

Pythoni SDK-s on see kehtetuks muutmine **automaatne**. Sa ei pea ise kirjutama ühtegi
eemaldamiskoodi. Kuulamisvoo avatuna hoidmise ajal eemaldab klient sobivad kirjed
enne, kui sinu tsükkel sündmuse kätte saab:

| Sündmus | Kirjed, mille SDK eemaldab |
| --- | --- |
| Tööriistade loend muutus | Vahemällu salvestatud `tools/list` esimene lehekülg. |
| Viipade loend muutus | Vahemällu salvestatud `prompts/list` esimene lehekülg. |
| Ressursside loend muutus | Vahemällu salvestatud `resources/list` ja `resources/templates/list` esimesed leheküljed. Loendi muutus ei eemalda `resources/read` kirjeid. |
| Ressurssi uuendati | Vahemällu salvestatud `resources/read` kirje ainult selle URI kohta. |

Seega jõuab järgmine lugemine pärast sündmust serverisse täpselt ühe korra ja sellele
järgnev lugemine saab taas vahemälust vastuse. Kui saad muutusest teada muul viisil,
näiteks veebikonksu kaudu, anna järgmisel lugemisel ise edasi `cache_mode="refresh"` .

`build_server(bus=...)` seob `subscriptions/listen` käsitleja
mälusisese sündmuste siiniga, et testid saaksid avaldada muutuse ajal, mil kirje on
endiselt värske.

## Vahemäluhoidla turvaline jagamine

Lüüs või mitme kasutajaga host, mis jagab hoidlat, peab eraldama **autoriseerimis-
kontekstid,**, mitte ainult kasutajad. Samal subjektil võivad olla erinevad õigused,
rentnikud, mandaadid või tegelikud õigused. Spetsifikatsioon ütleb, et privaatsed
vahemälud **ei tohi** olla jagatud eri autoriseerimiskontekstide vahel, sealhulgas
eri pääsutõendite korral.

Abifunktsioon `AuthorizationContext` failis [client.py](../../../../04-PracticalImplementation/caching/client.py) loob partitsiooni
väljastaja, subjekti, rentniku, sihtrühma, tegelike õiguste, mandaadi
identiteedi ja autoriseerimispoliitika versiooni põhjal. See sorteerib õigused enne väljade
räsimist, nii et õiguste järjestus partitsiooni ei muuda.

See käivitatav seadistusnäide kasutab **testandmeid,**, mitte päris
autentimist. Rakenduses täida kõik väljad usaldusväärse
autentimise ja autoriseerimise vahevara kaudu pärast mandaadi valideerimist
ja tegelike õiguste tuvastamist:

```python
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from client import AuthorizationContext

context = AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://contoso.example/mcp",
    scopes=frozenset({"profile:read"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)
store = InMemoryResponseCacheStore()
cache = CacheConfig(
    store=store,
    partition=context.cache_partition(),
    target_id="https://contoso.example/mcp",
)
```

- `partition` on kohustuslik kohandatud hoidlaga. Ära kunagi kasuta ainult põhisubjekti
  ID-d ega usalda `clientInfo`, tööriista argumenti või valideerimata pääsutõendi väiteid selle
  valimiseks. Väljade räsimine ei valideeri mandaate ega anna õigusi.
- `credential_id` on usaldusväärse vahevara määratud läbipaistmatu identifikaator
  ühele valideeritud mandaadile. Muuda seda pääsutõendi vahetamisel ka siis, kui subjekt
  ja õigused ei muutu. Ära lisa vahemälu võtmetesse ega logidesse esitaja pääsutõendeid.
- `policy_revision` muutub, kui tegelik autoriseerimine muutub, näiteks
  õiguse tühistamisel ilma uue pääsutõendita. Selles näites kasutatakse õigustepõhist
  poliitikat; lisa kõik muud rollid või väited, millest sinu poliitika sõltub, või
  keela vahemälu taaskasutamine, kui sa ei saa samaväärseid kontekste usaldusväärselt tuvastada.
- Loo uus `Client` uue partitsiooniga alati, kui **mõni** neist
  kontekstiväljadest muutub, sealhulgas kui sama subjekti õigusi vähendatakse.
  Ära kasuta pärast autoriseerimise muutumist vana klienti uuesti.
- `target_id` tuvastab serveri. See on kohandatud salvestusruumi korral vajalik, kui
  server ei ole URL, näiteks stdio-alamprotsess.

Autendi ja autoriseeri enne vahemällu salvestatud privaatandmete otsimist. TTL
ei pikenda mandaadi kehtivusaega ega `cacheScope` asenda
ressursipõhiseid juurdepääsukontrolle. Selle labori profiilitekst ja konteksti väärtused on
testandmed; labor ei rakenda loa valideerijat ega õiguste teenust.

> [!WARNING]
> `share_public=True` pakub kirjeid, mille server on märkinud `"public"` kõigile
> partitsioonidele, kus see on samuti lubatud. Luba see ainult serverite puhul, mille puhul usaldad, et nad
> märgistavad tulemused õigesti. Valesti märgistatud privaatne tulemus lekiks
> kasutajate vahel. Privaatkirjeid ei jagata kunagi, olenemata sellest sättest.

## Loenda serverisse jõudvaid päringuid

Vahemälu test, mis kontrollib ainult kliendi olekut, võib läbida ka siis, kui klient endiselt
kutsub serverit või pakub ühe helistaja andmeid teisele. Labori
server salvestab iga päringu, mille selle käsitlejad saavad, kujul `(method, cursor or
URI)` paaridena failis `Counters.requests`. TypeScripti port kasutab sama kirjet
failis `RequestLog`. Iga test kontrollib seda kirjet ja kasutab testkella
selle asemel, et oodata TTL-i aegumist.

| Stsenaarium | Serverisse jõudvad päringud | Pythoni test | TypeScripti test |
| --- | --- | --- | --- |
| Külm lugemine | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Soe lugemine TTL-i jooksul | veel 0 | Sama test | Sama test |
| Aegunud lugemine | Järgmisel lugemisel 1 juurde. Aegumine iseenesest päringut ei saada. | Sama test | Sama test |
| Eri kursorid | Esimese lehe jaoks 1, seejärel 1 iga jätkupäringu kohta, ka korduva kursori korral | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Tühi kursor `""` | 1, saadetakse kursorina. Vahemällu salvestatud esimest lehte ei tagastata. | Sama Pythoni test ja [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Helistaja vahetamine ühisel salvestusruumil | Privaatse profiili puhul 1 iga autoriseerimiskonteksti kohta, seega kahe helistaja korral 2. Kumbki helistaja ei näe kunagi teise kirjet. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Ressursside loend muutus loendi kehtivusajal | 1 juurde, ühe korra. Järgmised lugemised on taas soojad ja loetud kirjed jäävad vahemällu. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Ressurssi värskendati | Ainult selle URI kohta 1 päring juurde | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR-vahetus või etteantud korduskatse | Iga voor, iga kord: 2 iga lõpetatud lugemise kohta, 1 iga etteantud korduskatse kohta | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

TypeScripti [port](typescript/README.md) erineb mõnes kohas, mida saad
päringute arvust näha. Selle klient läbib kursorita päringu korral kõik lehed
`listResources()` ja salvestab koondloendi vahemällu, seega saadab külm loend kaks
päringut. See ei eemalda vahemällu salvestatud lehti `-32602`korral, nii et labor värskendab
neid ise. Samuti `readResource()` salvestab vahemällu tulemuse, mille saab kätte
`input_required`abil, seega käivitab TypeScripti labor MRTR-i voorud väljaspool vahemälu.

### Mõõda viiba eesliite stabiilsust eraldi

Kataloogi vahemälu tabamus säästab MCP-päringu. Mudelipakkuja viiba vahemälu
säästab midagi muud: see taaskasutab tehtud tööd ainult siis, kui viiba algus on
eelmise korraga bait-baidilt identne. Need on kaks eri näitajat, seega
mõõda neid eraldi.

[client.py](../../../../04-PracticalImplementation/caching/client.py) koostab mudeli viiba jaoks kataloogi, kasutades
`catalog_prompt_prefix()`. See säilitab serveri järjestuse ja jätab välja
kõik, mis muutub iga laadimisega. Viie mudelivooru jooksul (külm, soe, aegunud,
pärast loendi muutmist ja seejärel taas soe),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
salvestab see mõlemad näitajad:

| Mõõdik | Tulemus viie vooru kohta | Põhjus |
| --- | --- | --- |
| Kataloogi vahemälu tabamuste määr | 2 viiest esimese lehe lugemisest | Aegumine ja loendi muutus sunnivad mõlemad andmeid uuesti laadima. |
| Stabiilne viiba eesliide | 1 erinev eesliide | Kataloogi sisu ei muutunud, seega annab uuesti laadimine sama baidijada. |
| Eesliide laadimisaja ajatempliga | 5 erinevat eesliidet | Üks muutuv väärtus takistab viiba vahemälu taaskasutamist isegi vahemälu tabamuse korral. |

Kataloogi väike tabamuste määr ei pea tingimata viiba vahemälu taaskasutamist takistama ja
suur tabamuste määr ei taga seda. Harjutus: koosta mudelile nähtav tekst ainult
kataloogi sisust, stabiilses järjestuses, ning jäta ajatemplid ja päringute
ID-d viiba eesliitest välja. Viipade vahemällu salvestamine kuulub mudelipakkujale,
mitte MCP-le, ja see labor ei kutsu mudelit ega mõõda pakkuja vahemälu.

### Tõesta, et eraldatuse test võib läbi kukkuda

Harjutus: pärast eraldatuse testi kirjutamist riku ära kood, mida see kaitseb, ja
kontrolli, kas test kukub läbi oodatud põhjusel. Failis
[client.py](../../../../04-PracticalImplementation/caching/client.py)muuda `cache_partition()` nii, et see tagastaks kõigi kontekstide puhul sama stringi,
seejärel käivita:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Nüüd saab Bob Alice'i vahemällu salvestatud profiili ja test kukub läbi. Väljund
sisaldab järgmist:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Võta muudatus tagasi ja käivita test enne jätkamist uuesti. Test, mis läbib katse ka
konstantse partitsiooni korral, ei tõesta, et helistajad on üksteisest eraldatud.

## Käitumise valideerimine

Vahemällu salvestamise [testid](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) käivitavad selle serveri vastu päris SDK
kliente. Need kasutavad ootamise asemel testkella. Nendega kontrollitakse, et:
järgmised tingimused oleksid täidetud:

- Loendi vihjet järgitakse täpselt kuni `ttlMs` möödumiseni, seejärel laaditakse loend uuesti.
- Jätkulehed jõuavad alati serverisse ja aegunud kursor eemaldab vahemällu salvestatud
  esimese lehe.
- `ttlMs: 0`, `refresh`ja `bypass` toimivad nii, nagu ülaltoodud tabelis kirjeldatud.
- Ühise salvestusruumi korral laadib teine põhimõte privaatseid tulemusi uuesti. Kui
  `share_public` on mõlemas kliendis lubatud, kasutatakse avalikke tulemusi uuesti, kuid
  privaatseid mitte.
- Sama subjekt kasutab privaatkirjet uuesti ainult sama autoriseerimiskonteksti korral. Vähendatud õigused, pööratud mandaat, muutunud poliitika versioon
  või teine rentnik sunnib iga kord andmeid uuesti lugema, isegi siis, kui
  on lubatud. `share_public=True`.
- Külm, soe ja aegunud lugemine, eri kursorid, helistaja vahetamine, loendi
  muutus, ressursi värskendamine ja MRTR-i voorud saadavad täpselt tabelis
  [päringute arvu kohta näidatud päringud](#count-the-requests-that-reach-the-server).
- Viiba eesliite stabiilsust mõõdetakse kataloogi vahemälu tabamuste määrast eraldi:
  viie vooru jooksul üks eesliide, samal ajal tabas vahemälu neist vaid kahel korral.
- Dokumenteeritud klient prindib eespool näidatud väljundi.

Lehekülgede läbimise [testid](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) kontrollivad, et
tühja kursori ja kursori puudumist käsitletakse eraldi.

Käivita sellest kataloogist Pythoni testikomplekt:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Samade stsenaariumide käivitamiseks TypeScriptis järgi
[TypeScripti porti](typescript/README.md).

## Jätka õppimist

**Kontrolli:** Server tagastab `ttlMs: 300000` väärtuseks `tools/list`. Kas sinu
klient peaks kutsuma `tools/list` seda iga viie minuti järel? Ei. TTL ütleb kliendile, kui kaua
selle koopia värskena püsib. Laadi loend uuesti siis, kui seda järgmisel korral vajad ja
koopia on aegunud.

Järgmisena õpi, kuidas muudatuste sündmused asendavad küsitluse
[tellimuste õppetunnis](../../03-GettingStarted/19-subscriptions/README.md)või
naase [praktilise teostuse juurde](../README.md).

## Lähteallikad

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`ja `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` ning `@modelcontextprotocol/server@2.4.0`
  TypeScripti pordi [kohta](typescript/README.md).
- [Vahemällu salvestamise spetsifikatsioon](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  ja [2026-07-28 muudatuste logi](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Lehekülgede läbimise spetsifikatsioon](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->