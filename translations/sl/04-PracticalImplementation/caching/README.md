# Predpomni katalog, ne da bi delil podatke med najemniki

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Srednja. **Predvideni čas:** 45–60 minut, brez časa za namestitev
in prenose. Uporabite CPython `3.13.17` in uradni `mcp` SDK `2.3.0`.

Pred začetkom dokončajte [lekcijo o paginaciji](../pagination/README.md).
Uporablja isto zamisel kataloga in iste ukaze.

Naučite se, kako strežnik odjemalcem sporoči, kako dolgo ostane rezultat svež in kdo ga lahko
znova uporabi. Nato si oglejte, kako odjemalec SDK ponudi ponavljajoče se branje iz svojega predpomnilnika. Zagnljiva
različica [strežnika](../../../../04-PracticalImplementation/caching/server.py) in [odjemalca](../../../../04-PracticalImplementation/caching/client.py) uporablja uradni SDK.
Vrata za [TypeScript](typescript/README.md) izvaja iste scenarije z
SDK-jem TypeScript.

## Učni cilji

- Nastavite `ttlMs` in `cacheScope` za rezultat ali pa ju izpolnite z namigom za celoten strežnik.
- Napovejte, kateri klici odjemalca dosežejo strežnik in kateri se postrežejo iz predpomnilnika,
  ter to dokažite s štetjem zahtev.
- Izberite vrednosti `cache_mode` za posamezen klic: `use`, `refresh`, ali `bypass`.
- Zasebne rezultate ohranite znotraj enega konteksta avtorizacije, kadar je shramba
  v skupni rabi.
- Ob prejemu obvestila o spremembi razveljavite svež vnos in nikoli ne predpomnite
  poskusa (MRTR) z več povratnimi potovanji.
- Merite stabilnost predpone poziva ločeno od stopnje zadetkov v predpomnilniku kataloga.

## Zakaj predpomniti?

Odjemalec pogosto večkrat zahteva isti seznam ali vir: pred vsakim
obratom modela, po ponovni povezavi ali ko uporabnik odpre podokno. Če se odgovor
ni spremenil, vsaka zahteva po nepotrebnem porablja čas in zmogljivost strežnika. Specifikacija
[za predpomnjenje](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) strežniku omogoča, da popolnemu rezultatu priloži dva namiga:

| Polje | Pomen | Primer v tej lekciji |
| --- | --- | --- |
| `ttlMs` | Koliko milisekund lahko odjemalec šteje, da je rezultat svež. `0` pomeni, da je takoj zastarel. | Seznam kataloga: `60000`. Stanje v živo: `0`. |
| `cacheScope` | `"public"` če rezultat ne vsebuje uporabniško specifičnih podatkov, `"private"` če jih vsebuje. | Elementi kataloga: `public`. Profil: `private`. |

Strežniki **morajo** te namige vključiti v popolne rezultate iz
`server/discover`, štirih metod za sezname, in `resources/read`. Rezultata
`input_required` iz
[izmenjave z več povratnimi potovanji](../../03-GettingStarted/18-multi-round-trip/README.md)
ni mogoče predpomniti.

### TTL ni interval anketiranja

Na `ttlMs` glejte kot na datum uporabe, ne kot na budilko. Odjemalec preveri
svežino, ko potrebuje podatke, in jih znova pridobi samo, če je kopija zastarela.
Specifikacija pravi, da odjemalci **NE SMEJO** obravnavati TTL kot intervala anketiranja,
ki sproži samodejno osveževanje v ozadju. Implementacije, ki se vseeno odločijo za
anketiranje, **MORAJO** uporabiti naključno odstopanje in eksponentno čakanje.

Preizkus hladnega, toplega in potečenega predpomnilnika preveri naslednje: ko vnos poteče,
se število zahtev ne spremeni, dokler vaša koda znova ne prebere vnosa.

## Zaženite celoten primer

V tem imeniku uporabite Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Odjemalec zažene strežnik kot podproces, večkrat prebere nekatere vire
in izpiše prejete rezultate. Vsak odgovor strežnika vsebuje številko, ki se
poveča z vsakim branjem, ki doseže strežnik. Če se številka ponovi, to pomeni, da je
odjemalec to branje postregel iz svojega predpomnilnika:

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

Dejanski izpis je razdeljen v več zamaknjenih vrstic. Berite ga takole:

- Drugo branje elementa je zadetek v predpomnilniku, zato ponovi odgovor 1.
- Stanje v živo ima `ttlMs: 0`, zato obe branji dosežeta strežnik.
- Tretje branje profila uporablja `cache_mode="refresh"`. Pridobi odgovor 5
  in ga shrani, zato četrto branje znova uporabi odgovor 5.

Če PowerShell blokira aktivacijo, zaženite `.\.venv\Scripts\python.exe` namesto
za vsak ukaz. `python` za vsak ukaz.

## Spoznajte strežnik

[server.py](../../../../04-PracticalImplementation/caching/server.py) uporablja nizkonivojski SDK `Server` in namige nastavi na dva
načina:

- **Namig za celoten strežnik.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  izpolni obe polji na vsaki `resources/list` strani. Specifikacija zahteva, da
  vsaka stran enega seznama uporablja enako `cacheScope`, namig za celoten strežnik pa
  poskrbi za to.
- **Vrednosti za posamezne rezultate.** Upravljalnik `resources/read` vrne `ttl_ms` in
  `cache_scope` za vsak `ReadResourceResult`, ker vsak URI potrebuje
  različne vrednosti. Polje, ki ga nastavi upravljalnik, ima vedno prednost pred namigom
  za celoten strežnik.

| Vir | `ttlMs` | `cacheScope` | Zakaj |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Enak za vse in se redko spreminja. |
| `account://profile` | `30000` | `private` | Vsebina je odvisna od tega, kdo jo zahteva. |
| `status://live` | `0` | `private` | Spremeni se ob vsakem branju. |
| `report://export` | `30000` | `private` | Najprej zahteva obliko z izmenjavo z več povratnimi potovanji. Odjemalec je nikoli ne predpomni, ne glede na namige. |

`resources/list` vrne teh šest virov po tri naenkrat, zato ima druga
stran kazalec `catalog-v1:3`. Besedilo profila in poročila navaja
klicatelja, ki `build_server(caller=...)` prejme. Ta argument predstavlja
identiteto, ki jo razreši vaša vmesna programska oprema za preverjanje pristnosti; privzeto je to »
prijavljeni uporabnik«.

Izberite `public` samo, kadar rezultat ne vsebuje ničesar, kar bi bilo specifično za klicatelja.
Skupni prehod ali posrednik lahko javni rezultat posreduje kateremu koli uporabniku, tudi če je
izvirna zahteva preverila pristnost.

## Spoznajte odjemalca

SDK `Client` privzeto predpomni podatke. `Client(server, mode="2026-07-28")` uporablja
zasebno shrambno mesto v pomnilniku za ta odjemalec in upošteva namige strežnika. Ohranjajte
njegov kontekst avtorizacije nespremenjen skozi celotno življenjsko dobo odjemalca, tudi brez
skupne shrambe. Podajte `cache=None` za izklop predpomnjenja.

Odjemalec predpomni samo:

- Prvo stran **seznama** ter `tools/list`, `prompts/list`, `resources/list`in
  `resources/templates/list`. Nadaljevalne strani s kazalcem vedno dosežejo
  strežnik. Kazalec, ki je prazen niz, šteje kot kazalec in ne kot prva
  stran.
- `resources/read` rezultate, razvrščene po URI-ju.

Klic, ki poda `meta` vedno doseže strežnik, nato pa zamenja
predpomnjeni vnos.

### Nikoli ne predpomnite poskusa MRTR

Izmenjava [z več povratnimi potovanji](../../03-GettingStarted/18-multi-round-trip/README.md)
odgovori na zahtevo z `resultType: "input_required"`, nato pa odjemalec ponovi zahtevo
z `inputResponses` in `requestState`. Specifikacija pravi, da vmesni
rezultati z `resultType: "input_required"` niso primerni za predpomnjenje in ne vsebujejo namigov za
predpomnjenje. Prav tako določa, da rezultatov, ustvarjenih s ponovnim poskusom zahteve prek
mehanizma zahtev z več povratnimi potovanji, torej zahtev, ki vsebujejo
`inputResponses` ali `requestState`—**NI DOVOLJENO** predpomniti, saj so odvisni od
vhodov, ki niso del ključa predpomnilnika.

`report://export` prikazuje zakaj. Njegov končni rezultat vsebuje `ttlMs: 30000` in
`cacheScope: "private"`, vendar je besedilo odvisno od oblike, ki jo izbere uporabnik.
Če bi ga odjemalec predpomnil samo pod URI-jem, bi naslednje branje znova uporabilo
prejšnji odgovor, ne da bi ponovno vprašalo.

Odjemalec Python SDK to pravilo upošteva namesto vas. Nikoli ne predpomni rezultata,
pridobljenega prek `input_required`, klic, ki mu vnaprej podate
`input_responses` ali `request_state` , pa vedno doseže strežnik, ne da bi
brskal po predpomnilniku ali vanj pisal. Vsako ponovitev šteje kot pravo zahtevo: dve
branji `report://export` dosežeta strežnik štirikrat.

### Izberite način predpomnilnika

Vsak klic, primeren za predpomnjenje, sprejme način `cache_mode`:

| `cache_mode` | Bere iz predpomnilnika? | Zapiše v predpomnilnik? | Kdaj uporabiti |
| --- | --- | --- | --- |
| `"use"` (privzeto) | Da | Da | Običajna branja. |
| `"refresh"` | Ne | Da | Veste, da so se podatki spremenili, na primer po lastnem zapisu. |
| `"bypass"` | Ne | Ne | Potrebujete enkraten svež odgovor, ne da bi posegli v predpomnilnik. |

### Ko se vnosi odstranijo

TTL ni edini razlog, da vnos zastara. Odjemalec odstrani tudi:

- Prvo stran seznama, ko nadaljevalni kazalec vrne `-32602`
  (`Invalid Params`). Specifikacija pravi, da mora odjemalec, če kazalec postane
  neveljaven, **MORAL** zavreči vse predpomnjene strani in znova pridobiti podatke od
  začetka.
- Seznam ali vir, ko na
  `subscriptions/listen` toku prispe ustrezni dogodek spremembe. Lekcija o
  [naročninah](../../03-GettingStarted/19-subscriptions/README.md)
  prikazuje sam tok.

### Razveljavite vnos ob obvestilu o spremembi

Specifikacija pravi, da ob prejemu ustreznega obvestila, ko je predpomnjeni odgovor še
svež, obvestilo **razveljavi** predpomnjeni
odgovor, ki ga je treba takoj obravnavati kot zastarelega. V `2026-07-28`obvestila o spremembah prispejo po
toku, zato jih prejemate `subscriptions/listen` samo, ko je odprt blok
za `client.listen(...)` poslušanje.

V Python SDK-ju je ta razveljavitev **samodejna**. Ne pišete nobene kode za
odstranjevanje. Ko je tok za poslušanje odprt, odjemalec odstrani ustrezne
vnose, še preden vaša zanka prejme dogodek:

| Dogodek | Vnosi, ki jih SDK odstrani |
| --- | --- |
| Seznam orodij se je spremenil | Predpomnjena `tools/list` prva stran. |
| Seznam pozivov se je spremenil | Predpomnjena `prompts/list` prva stran. |
| Seznam virov se je spremenil | Predpomnjeni `resources/list` in `resources/templates/list` prvi strani. Sprememba seznama ne odstrani `resources/read` vnosov. |
| Vir je posodobljen | Predpomnjeni `resources/read` vnos samo za ta URI. |

Tako naslednje branje po dogodku doseže strežnik natanko enkrat, naslednje
branje pa je spet toplo. Če za spremembo izveste kako drugače,
na primer prek spletnega kaveljčka, pri naslednjem branju sami podajte `cache_mode="refresh"` .

`build_server(bus=...)` poveže `subscriptions/listen` upravljalnik z
dogodkovnim vodilom v pomnilniku, da lahko testi objavijo spremembo, ko je vnos
še svež.

## Varno dajte v skupno rabo shrambo predpomnilnika

Prehod ali gostitelj za več uporabnikov, ki uporablja skupno shrambo, mora ločiti **kontekste
avtorizacije,**, ne samo uporabnike. Isti subjekt ima lahko različne obsege,
najemnike, poverilnice ali učinkovita dovoljenja. Specifikacija pravi, da zasebnih
predpomnilnikov **ni dovoljeno** deliti med konteksti avtorizacije, vključno z
različnimi dostopnimi žetoni.

Pomožna funkcija `AuthorizationContext` v [client.py](../../../../04-PracticalImplementation/caching/client.py) ustvari particijo
iz izdajatelja, subjekta, najemnika, ciljne skupine, učinkovitih obsegov, identitete poverilnice
in revizije pravilnika avtorizacije. Obsege pred zgoščevanjem polj razvrsti,
zato vrstni red obsegov ne vpliva na particijo.

Ta nastavljivi primer uporablja **preizkusne podatke,**, ne pa prave
preveritve pristnosti. V aplikaciji vsako polje izpolnite iz zaupanja vredne
vmesne programske opreme za preverjanje pristnosti in avtorizacijo, potem ko ta preveri poverilnico
in razreši učinkovita dovoljenja:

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

- `partition` je obvezno pri shrambi po meri. Nikoli ne uporabite samo ID-ja
  subjekta in ne zaupajte `clientInfo`, argumentu orodja ali nepreverjenim zahtevkom žetona, da bi
  izbrali vrednost. Zgoščevanje polj ne preverja poverilnic in ne podeljuje dovoljenj.
- `credential_id` je neprosojni identifikator, ki ga zaupanja vredna vmesna programska oprema dodeli
  eni preverjeni poverilnici. Spremenite ga ob zamenjavi žetona, tudi če se subjekt
  in obsegi ne spremenijo. Žetonov nosilca ne vključujte v ključe predpomnilnika ali dnevnike.
- `policy_revision` se spremeni, ko se spremeni učinkovita avtorizacija, na primer ob
  preklicu dovoljenja brez novega žetona. Ta primer uporablja pravilnik na podlagi obsegov; vključite
  vse dodatne vloge ali zahtevke, od katerih je odvisen vaš pravilnik, ali
  onemogočite ponovno uporabo predpomnilnika, če ne morete zanesljivo določiti enakovrednih kontekstov.
- Ustvarite nov `Client` z novo particijo vsakič, ko se spremeni **katero koli** od teh
  polj konteksta, vključno z zmanjšanimi obsegi za isti subjekt.
  Po spremembi avtorizacije ne uporabite znova starega odjemalca.
- `target_id` identificira strežnik&#46; Pri shrambi po meri je obvezen, kadar
  strežnik ni URL, na primer podproces stdio&#46;

Pred iskanjem predpomnjenih zasebnih podatkov izvedite avtentikacijo in avtorizacijo&#46; TTL
ne podaljša veljavnosti poverilnice in `cacheScope` ne nadomesti
nadzora dostopa za posamezne vire&#46; Besedilo profila in vrednosti konteksta v tej laboratorijski vaji so
testni podatki; vaja ne izvaja preverjanja žetonov ali storitve za upravljanje dovoljenj&#46;

> [!WARNING]
> `share_public=True` posreduje vnose, ki jih je strežnik označil `"public"` kot deljene
> particiji, ki to možnost prav tako omogoča&#46; Omogočite jo samo strežnikom, ki jim zaupate, da
> pravilno označujejo svoje rezultate&#46; Napačno označen zasebni rezultat bi ušel
> med uporabnike&#46; Zasebni vnosi se nikoli ne delijo, ne glede na to nastavitev&#46;

## Preštejte zahteve, ki dosežejo strežnik

Preizkus predpomnilnika, ki preverja samo stanje odjemalca, je lahko uspešen, čeprav odjemalec še vedno
kliče strežnik ali pa enemu klicatelju posreduje podatke drugega&#46; Strežnik v laboratorijski vaji
beleži vsako zahtevo, ki jo prejmejo njegovi obravnavalniki, kot `(method, cursor or
URI)` pare v `Counters.requests`&#46; Vrata TypeScript ohranijo enak zapis
v `RequestLog`&#46; Vsak preizkus preveri ta zapis in uporablja testno uro
namesto čakanja, da poteče TTL&#46;

| Scenarij | Zahteve, ki dosežejo strežnik | Test Python | Test TypeScript |
| --- | --- | --- | --- |
| Branje ob praznem predpomnilniku | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Ponovno branje znotraj TTL | še 0 | Isti test | Isti test |
| Branje po poteku | 1 več pri naslednjem branju&#46; Sam potek ne pošlje ničesar&#46; | Isti test | Isti test |
| Različni kazalci | 1 za prvo stran, nato 1 za vsak klic za nadaljevanje, tudi za ponovljen kazalec | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Prazen kazalec `""` | 1, poslan kot kazalec&#46; Ne uporabi prve strani iz predpomnilnika&#46; | Isti test Python in [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Menjava klicatelja v shrambi v skupni rabi | 1 za vsak kontekst avtorizacije zasebnega profila, torej 2 za dva klicatelja&#46; Nobeden nikoli ne vidi vnosa drugega&#46; | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Seznam virov se spremeni, ko je seznam še svež | 1 več, samo enkrat&#46; Poznejša branja so spet iz predpomnilnika, prebrani vnosi pa ostanejo predpomnjeni&#46; | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Vir je posodobljen | 1 več, samo za ta URI | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| Izmenjava MRTR ali ponovni poskus s predhodno vstavljenim zapisom | Vsak krog, vsakič&#58; 2 za vsako dokončano branje, 1 za vsak ponovni poskus s predhodno vstavljenim zapisom | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

Vrata [TypeScript](typescript/README.md) imajo nekaj razlik, ki jih lahko
opazite v številih&#46; Njihov odjemalec pri klicu brez kazalca prehodi vse strani
`listResources()` in predpomni združeni seznam, zato branje praznega seznama pošlje dve
zahtevi&#46; Predpomnjenih strani ob `-32602`ne odstrani, zato jih laboratorijska vaja osveži
sama&#46; Prav tako `readResource()` predpomni tudi rezultat, pridobljen prek
`input_required`, zato laboratorijska vaja TypeScript izvaja kroge MRTR zunaj predpomnilnika&#46;

### Stabilnost predpone poziva merite ločeno

Zadetek v predpomnilniku kataloga prihrani zahtevo MCP&#46; Predpomnilnik pozivov ponudnika modela
prihrani nekaj drugega&#58; delo ponovno uporabi samo, če je začetek poziva
bit za bitom enak kot zadnjič&#46; To sta dve različni števili, zato
ju merite ločeno&#46;

[client.py](../../../../04-PracticalImplementation/caching/client.py) pripravi katalog za poziv modela z uporabo
`catalog_prompt_prefix()`&#46; Ohrani vrstni red strežnika in izpusti
vse, kar se spreminja pri vsakem pridobivanju&#46; V petih krogih modela (hladnem, toplem, po poteku,
po spremembi seznama in nato znova toplem),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
zabeleži obe števili&#58;

| Meritev | Rezultat v petih krogih | Razlog |
| --- | --- | --- |
| Delež zadetkov v predpomnilniku kataloga | 2 od 5 branj prve strani | Potek in sprememba seznama oba zahtevata ponovno pridobivanje&#46; |
| Stabilna predpona poziva | 1 različna predpona | Vsebina kataloga se ni spremenila, zato ponovno pridobivanje ustvari enake bajte&#46; |
| Predpona s časovnim žigom pridobivanja | 5 različnih predpon | Ena spremenljiva vrednost prepreči ponovno uporabo predpomnilnika pozivov, tudi ob zadetku v predpomnilniku&#46; |

Nizek delež zadetkov v predpomnilniku kataloga ne pomeni nujno, da izgubite možnost ponovne uporabe predpomnilnika pozivov, visok delež pa
je ne zagotavlja&#46; Vaja&#58; besedilo, namenjeno modelu, ustvarite samo iz vsebine
kataloga, v nespremenljivem vrstnem redu, časovne žige in ID&#45;je zahtev pa
izpustite iz predpone poziva&#46; Predpomnjenje pozivov upravlja ponudnik modela,
ne MCP, ta laboratorijska vaja pa ne kliče modela in ne meri predpomnilnika ponudnika&#46;

### Preverite, ali lahko preizkus izolacije ne uspe

Vaja&#58; ko napišete preizkus izolacije, pokvarite kodo, ki jo ta ščiti, in
preverite, ali preizkus ne uspe iz pričakovanega razloga&#46; V
[client.py](../../../../04-PracticalImplementation/caching/client.py), spremenite `cache_partition()` tako, da za
vsak kontekst vrne isti niz, nato pa zaženite&#58;

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob zdaj prejme Alicein profil iz predpomnilnika in preizkus ne uspe&#46; Izhod
vključuje&#58;

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Razveljavite spremembo in znova zaženite preizkus, preden nadaljujete&#46; Preizkus, ki še vedno
uspe z nespremenljivo particijo, ne dokazuje, da so klicatelji ločeni&#46;

## Preverite delovanje

Preizkusi [predpomnjenja](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) uporabljajo prave odjemalce SDK
za ta strežnik&#46; Namesto čakanja uporabljajo testno uro&#46; Preverjajo, da&#58;
&#45;

- Namig za seznam se upošteva do trenutka, ko poteče `ttlMs` , nato pa se seznam znova pridobi&#46;
- Strani za nadaljevanje vedno dosežejo strežnik, zastarel kazalec pa odstrani
  prvo stran iz predpomnilnika&#46;
- `ttlMs: 0`, `refresh`, in `bypass` delujejo, kot je opisano v zgornji tabeli&#46;
- V shrambi v skupni rabi drugi principal znova pridobi zasebne rezultate&#46; Če je pri obeh odjemalcih omogočeno
  `share_public` , se javni rezultati ponovno uporabijo,
  zasebni pa ne&#46;
- Isti subjekt znova uporabi zasebni vnos samo z enakim kontekstom
  avtorizacije&#46; Zmanjšan obseg, zamenjana poverilnica, spremenjena revizija pravilnika
  ali drug najemnik vsakič sproži novo branje, tudi če je omogočeno `share_public=True`.
- Hladna, topla in potekla branja, različni kazalci, menjava klicatelja, sprememba
  seznama, posodobitev vira in krogi MRTR pošljejo natanko toliko zahtev, kot je navedeno v
  [tabeli števila zahtev](#count-the-requests-that-reach-the-server).
- Stabilnost predpone poziva se meri ločeno od deleža zadetkov v predpomnilniku
  kataloga&#58; ena predpona v petih krogih, pri čemer sta samo dva zadela predpomnilnik&#46;
- Dokumentirani odjemalec izpiše prej prikazani rezultat&#46;

Preizkusi [oštevilčenja strani](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) preverjajo, da se
prazen kazalec in izpuščeni kazalec obravnavata ločeno&#46;

V tem imeniku zaženite zbirko testov Python&#58;

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Za izvajanje istih scenarijev v TypeScriptu upoštevajte navodila za
[vrata TypeScript](typescript/README.md).

## Nadaljujte z učenjem

**Preverjanje:** Strežnik vrne `ttlMs: 300000` za `tools/list`&#46; Ali naj vaš
odjemalec kliče `tools/list` vsakih pet minut? Ne&#46; TTL odjemalcu pove, kako
dolgo njegova kopija ostane sveža&#46; Seznam znova pridobite, ko ga naslednjič potrebujete in je
kopija zastarela&#46;

Nato spoznajte, kako dogodki sprememb nadomestijo periodično preverjanje, v lekciji o
[naročninah](../../03-GettingStarted/19-subscriptions/README.md)ali pa
se vrnite k [praktični implementaciji](../README.md).

## Izvorni viri

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`, in `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` ter `@modelcontextprotocol/server@2.4.0`
  za [vrata TypeScript](typescript/README.md).
- [Specifikacija predpomnjenja](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  in [dnevnik sprememb z dne 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Specifikacija oštevilčenja strani](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->