# Najboljše prakse za razvoj MCP

[![Videoposnetek lekcije o najboljših praksah za razvoj MCP](../../../translated_images/sl/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Videoposnetek je dopolnilno gradivo. Za aktualni protokol uporabite različici prilagojena navodila in izvedljive primere
spodaj.

## Pregled

Zanesljiva orodja Model Context Protocol (MCP) zgradite tako, da preverite tri stvari:
sporočila med odjemalcem in strežnikom, vedenje vaše aplikacije ter
zunanje storitve, ki jih ta kliče. Uspešen preizkus enote sam po sebi ne dokazuje, da lahko
odjemalec in strežnik komunicirata ali da je uvedba pripravljena za produkcijo.

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Vključuje lokalni strežnik MCP in odjemalca v Pythonu ter izbirno vajo o
zanesljivosti SQLite. Primeri uporabljajo izmišljene podatke in ne potrebujejo
računa v oblaku ali ključa API za model.

**Raven:** Srednja. **Čas:** 20–40 minut, brez časa za namestitev in prenose.

## Preden začnete

Opravite lekcijo [Praktična implementacija](../04-PracticalImplementation/README.md)
ali enakovredno vajo s prvim strežnikom in odjemalcem MCP. Poznati morate
funkcije v Pythonu, objekte JSON, orodja ukazne vrstice in izraze MCP
*odjemalec*, *strežnik*, in *orodje*. Izkušnje s produkcijskimi uvedbami niso potrebne.

Najprej uporabite spodnje iskanje dokumentov, nato pa s testi povežite vsako
prakso z opazljivim rezultatom. Po preverjanju znanja izberite izbirno lekcijo o
zanesljivosti ali nadaljujte s študijami primerov.

## Učni cilji

Ob koncu te lekcije boste znali:

- Zasnovati namenska orodja z omejenimi vhodi in strukturiranimi izhodi.
- Razlikovati napake protokola od napak pri izvajanju orodja.
- Povezovati orodja, ne da bi skrivali napake ali ponavljali negotove zapise.
- Ločeno preizkusiti vedenje aplikacije, komunikacijo med odjemalcem in strežnikom ter surova sporočila
  .
- Načrtovati nadzor dostopa, spremljanje, predpomnjenje in preizkuse zmogljivosti, ne da bi
  vajo zamenjali za produkcijsko uvedbo.

## Osnovna načela MCP

MCP uporablja JSON-RPC 2.0 (zahteve določajo metodo in imajo ID za povezovanje z
odgovorom), ne pa standardizirane zbirke poti REST, kot so
`GET /tools` ali `POST /mcp/execute`. Pri Streamable HTTP pošiljajte metode JSON-RPC
na končno točko MCP POST strežnika. Pri stdio izmenjujte sporočila, ločena z znakom za novo vrstico,
s strežniškim procesom prek njegovih standardnih vhodnih in izhodnih tokov.

SDK (komplet za razvoj programske opreme) vsebuje kodo za implementacijo odjemalca ali
strežnika. Shema opisuje obliko in omejitve vhoda ali izhoda.
Avtorizacija določa, ali lahko identificirani klicatelj izvede dejanje.
Operacija je *idempotentna* kadar njeno ponavljanje ne ponovi učinka.

### Začnite z odkrivanjem in klicem orodja

Lokalni primer v nadaljevanju te lekcije sledi tem korakom:

1. Odjemalec vpraša strežnik, katere različice protokola in zmogljivosti
   ponuja. Ta korak se imenuje *odkrivanje* in uporablja `server/discover`.
2. Odjemalec preveri, ali strežnik ponuja `2026-07-28` in pokliče
   `search_documents`. Testi preverijo tudi, katera orodja so na voljo.
3. Strežnik vrne rezultat; odjemalec preveri, ali je prišlo do napake orodja, in
   pred uporabo potrdi veljavnost rezultata.

Vsaka zahteva v objektu metapodatkov z imenom
vsebuje različico protokola, identiteto odjemalca in njegove zmogljivosti. `_meta`. Ti metapodatki niso dokaz
identitete: zaščitene operacije še vedno zahtevajo preverjanje pristnosti in avtorizacijo.
V tej reviziji se zahteve ne zanašajo na rokovanje MCP ali protokolarno sejo.

Pri Streamable HTTP pošiljajte glavi `MCP-Protocol-Version` in `Mcp-Method` .
Pošljite tudi `Mcp-Name` za `tools/call`, `resources/read`, in `prompts/get`.
Vrednost vsake glave se mora ujemati z ustreznim poljem v telesu zahteve.
Lokalna vaja uporablja stdio, zato teh glav HTTP ne preizkuša.

### Funkcije, ki jih preverite po potrebi

Vzorec uporablja le manjši del MCP. Če vaša aplikacija vključuje druge
funkcije, jih preizkusite ločeno:

| Če vaša aplikacija potrebuje ... | Preverite to vedenje |
| --- | --- |
| Rezultati ali odzivi, ki jih je mogoče ponovno uporabiti | `resultType` je `"complete"` ali `"input_required"`, oziroma `"task"` če je bila dogovorjena razširitev Tasks. Zavrnite vrednost, ki je ne prepoznate. Odkrivanje, seznami in branje virov vključujejo namige za predpomnjenje: `ttlMs` opisuje, kako dolgo je mogoče ponovno uporabiti odgovor, `cacheScope` pa opisuje, kje ga je mogoče ponovno uporabiti. |
| Obvestila o spremembah | Omogočite z `subscriptions/listen`. Obvestilo o spremembi je ločeno od posodobitev napredka za posamezno zahtevo. |
| Več izmenjav za dokončanje zahteve | Zahteva z več krožnimi izmenjavami (MRTR) se nadaljuje z istim `requestState` in novim ID-jem JSON-RPC. Preden strežnik zaupa temu stanju, preveri njegovo celovitost, klicatelja, izvorno zahtevo in rok veljavnosti. |
| Dolgotrajno delo | Namesto eksperimentalnega API-ja Tasks iz `2025-11-25`uporabite izbirno razširitev Tasks. ID opravila ne preprečuje podvojenih zapisov. |

Uporabite SDK, ki implementira izbrano revizijo, nato pa preizkusite sporočila, poslana
prek dejanskega prenosa. Uspešen uvoz ali nastavitev različice sama po sebi
ne zagotavlja združljivosti. Podpora starejšim odjemalcem je ločena
odločitev, ki zahteva lastne teste. Podrobnosti so v razdelkih [pravila za različice][versioning],
[vezava prenosa][http]in [dnevnik sprememb][changelog] .

## Uradne najboljše prakse MCP

### Nadzor uporabnika in avtorizacija

Specifikacija [orodij][tools] priporoča sodelovanje človeka, vidno dejavnost orodij
in pozive za potrditev, zlasti pri občutljivih operacijah. Vendar
ne **predpisuje** določenega uporabniškega vmesnika ali novega pogovornega okna za potrditev
pred vsakim klicem orodja. Izberite politiko odobritve v aplikaciji, ki
odraža tveganje operacije; odobritve nikoli ne uporabljajte namesto
avtorizacije na strežniku.

Pri vsaki zaščiteni zahtevi preverite identiteto in dovoljenja. Identiteto
izpeljite iz zaupanja vrednega konteksta prenosa ali strežnika, ne iz modela podanega
`caller_id`, vloge ali najemnika. Vrnjeni ID dokumenta ali ročica poteka poimenuje
stanje, vendar ne podeljuje dostopa do njega.

Pri oddaljenih uvedbah HTTP upoštevajte [specifikacijo avtorizacije][auth]
in zahteve glede prenosa, vključno s preverjanjem Origin, ustreznim
preverjanjem pristnosti, omejitvami hitrosti in omejitvijo velikosti zahtev. Poverilnice
omejite na predvidenega izdajatelja in ciljno občinstvo. Žetona
iz zgornjega sistema ne posredujte kot splošno poverilnico.

### Omejitve vhodov, izhodov in funkcij

Opišite vhode s shemo JSON in pri izvajanju uveljavite enake omejitve.
Uporabljajte ozko opredeljene operacije, kot je `search_documents(category, limit)` namesto
splošnega orodja za izvajanje SQL. Vrednosti baze podatkov vežite z nadomestnimi mesti;
ne sestavljajte SQL z združevanjem argumentov in se ne zanašajte na filtriranje ključnih besed.

Vrnite samo polja, ki jih klicatelj potrebuje. Ko orodje deklarira `outputSchema`,
mora njegov `structuredContent` ustrezati. Opise orodij, opombe,
besedilo virov in vsebino nadaljnjih sistemov obravnavajte kot podatke, ne kot navodila ali pooblastila.

Ne dodajajte novih odvisnosti od zastarelih Roots, Sampling, Logging ali Dynamic
Client Registration. Register [zastarelih funkcij][deprecated] pojasnjuje
možnosti prehoda in obdobje združljivosti.

## Primeri praktične implementacije

### Zaženite iskanje dokumentov

Zahteve: **Python 3.13**, vključno z `sqlite3`, in dostop do interneta za
namestitev zaklenjenih odvisnosti. V korenski mapi repozitorija ustvarite
virtualno okolje in ga aktivirajte:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

V macOS ali Linuxu uporabite `python3 -m venv .venv` in
`source .venv/bin/activate` namesto tega. Nato izvedite naslednje iz korenske mape
repozitorija. Spremenljivka okolja omogoča nebufrirane standardne tokove Pythona za
odjemalca in njegov strežniški podrejeni proces:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

V macOS ali Linuxu namesto tega nastavite `export PYTHONUNBUFFERED=1` in v poteh uporabite poševnice
.

Odjemalec zažene in ustavi svoj strežnik stdio. JSON na standardnem izhodu vsebuje dva vodnika in en
referenčni dokument:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

Ukaz za testiranje se konča z `Ran 7 tests` in `OK`. Če želite preveriti eno mejo,
odprite `test_practices.py` in poiščite
`test_workflow_does_not_report_partial_success`: neuspešno obvezno iskanje mora
ustaviti potek dela, namesto da vrne nepopoln seznam za branje.

Če `python` ni najden, namestite Python 3.13 in znova odprite terminal. Če se prikaže
`No module named 'mcp'` , aktivirajte isto virtualno okolje, ki ste ga uporabili
za namestitev, in znova zaženite ukaz `pip install` . Če `server/discover`
poteče časovna omejitev, preverite, ali je v terminalu, v katerem se izvaja `PYTHONUNBUFFERED` odjemalec, nastavljeno
. V sistemu Windows se lahko časovna omejitev kljub tej nastavitvi še vedno pojavi. Če
se težava nadaljuje, znova zaženite ukaz in preglejte napako. Medtem lahko nadaljujete z
[dopolnilnim gradivom o zanesljivosti](./reliability-sidecars/README.md)
. Če test ne uspe, preverite, ali se izvaja iz korenske mape repozitorija
z zaklenjenimi odvisnostmi; delnega rezultata ne obravnavajte kot uspeh.

Odprite celotne izvorne datoteke, namesto da sestavljate SDK iz drobcev:

- [Delovanje strežnika in baze podatkov](../../../08-BestPractices/samples/python/server.py)
- [Odjemalec SDK in omejen potek dela](../../../08-BestPractices/samples/python/client.py)
- [Testi aplikacije, SDK-ja in sporočil na žici](../../../08-BestPractices/samples/python/test_practices.py)
- [Zaklenjena odvisnost](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> To je lokalna vaja stdio s fiksno predstavitveno identiteto in
> začasno bazo podatkov. Ne gre za oddaljeno storitev z avtentikacijo za več uporabnikov.
> Filter lastnika prikazuje, kje zaupanja vredna identiteta omejuje poizvedbo;
> ne implementira pa preverjanja pristnosti ali omejevalnika hitrosti za produkcijo.

### Ohranite osredotočenost orodja

`search_documents` sprejema kategorijo in omejitev števila rezultatov. Njegove opombe o vrstah v Pythonu
in omejitve Pydantic ustvarijo vhodno shemo SDK-ja: kategorija je
našteta vrednost, omejitev števila rezultatov pa strogo celo število od 1 do 20. Model ne more izbrati
poti do baze podatkov ali klicatelja prek deklariranih argumentov orodja.

Orodje preda izvajanje funkciji `query_documents`, ki neodvisno preveri svoje
vhodne podatke aplikacije. Tako je mogoče neposredne klice preizkusiti brez zagona
strežnika MCP. Bazo podatkov odpre samo za branje in izbere izrecno navedene
stolpce v determinističnem vrstnem redu z vezano omejitvijo števila rezultatov:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

To je odlomek iz `query_documents`, ne samostojen program.
Za podrobnosti o osnovnem API-ju glejte navodila za [vezavo parametrov SQLite][sqlite] .
V uvedeni storitvi pridobite `caller_id` iz preverjenega konteksta zahteve in
uporabite račun baze podatkov z najmanjšimi potrebnimi dovoljenji.

### Izrecno določite pogodbe za rezultate in napake

`SearchResult` določa `matches` in `returned_count`. SDK ustvari svojo
izhodno shemo in poleg vsebine JSON odda tudi strukturirano vsebino
. `returned_count` je dolžina te omejene strani, ne ocena
vseh zadetkov.

Prazen rezultat pomeni uspešno poizvedbo brez ujemajočih se zapisov. Napaka baze
podatkov ne pomeni praznega rezultata: orodje zabeleži izjemo pri `stderr`
in sproži SDK-jev `ToolError` z nadzorovanim, uporabnim sporočilom. Stranki
ne vrne poti do baze podatkov ali besedila izjeme.

Pogodba za napake [orodij][tools] razlikuje napake protokola (zahteve
ni mogoče obdelati kot sporočila MCP) od napak orodja (zahtevana
operacija ni uspela):

| Napaka | Pričakovano ravnanje |
| --- | --- |
| Neveljaven JSON-RPC ali neznana metoda | Napaka protokola; preverite njeno kodo. |
| Nepodprta različica protokola | Izberite različico, ki jo podpirata obe strani, ali ustavite izvajanje. |
| Napaka pri preverjanju ali izvajanju orodja | Rezultat orodja z `isError: true`. |
| Neznan vir | Neveljavni parametri (`-32602`), ne starejša napaka `-32002`. |
| Prekinitev povezave po pošiljanju zapisa | Izid ni znan; najprej ga uskladite. |

Nepodprta različica povzroči napako `UnsupportedProtocolVersionError` (`-32022`).
Napake v rezultatu orodja nikoli ne obravnavajte kot uspešen poslovni izhod.

Odjemalec preveri `is_error` in potrdi veljavnost `structured_content` glede na
`SearchResult` pred uporabo. Uspeha orodja ne sklepajte zgolj iz HTTP 200.

## Najboljše prakse testiranja

### Testi aplikacije

Preverijo `QueryTests` vzorca rezultate, omejene glede na lastnika, deterministični vrstni red,
omejitve, veljavno prazno stran, neveljaven vhod, vrednosti z narekovaji in vedenje ob manjkajoči bazi
podatkov. Začasni podatki za teste osamijo posamezne teste in se po vsakem zagonu odstranijo.
Račun v oblaku ali LLM nista potrebna.

Zunanje storitve nadomestite s testnimi dvojniki samo, kadar jih morate osamiti.
Na primer, navidezni odjemalec MCP lahko preizkusi obravnavo napak v poteku dela, vendar
ne more dokazati, da dejanska sporočila, odkrivanje, sheme ali prenos delujejo.

### Testi SDK-ja in sporočil na žici

`ProtocolTests` zaženejo dejanski strežniški proces in uporabijo nameščenega odjemalca
MCP. Pošljejo `server/discover`, preverijo ponujeno revizijo in uporabijo
odgovor pred naštevanjem in klicanjem orodij. To je pomembno, ker lahko preizkušeni SDK
izpolni predpomnilnik odkrivanja iz `Client(..., mode="2026-07-28")` ne da bi
vprašal strežnik. Sama nastavitev različice ni dokaz, da jo strežnik podpira.

Test SDK-ja preveri shemo orodja, strukturirane rezultate in rezultate z besedilom JSON ter
neveljavne klice. Ločen surovi test stdio pregleda sama sporočila,
vključno z metapodatki zahteve, `resultType`, namigi za predpomnjenje, identiteto strežnika in
napako za nepodprto različico. Tako je mogoče odkriti razlike, ki jih SDK skrije.

Preizkus podprocesa izvede dokumentirani ukaz odjemalca in razčleni njegov izhod.
Preizkus napake poteka preveri, da neuspešno obvezno iskanje ne postane
uspešen delni seznam za branje.

To so osredotočeni regresijski preizkusi, **ne pa celoten preizkus skladnosti z MCP**.
Ne preizkušajo glav HTTP, preverjanj izvora, OAutha, naročnin, MRTR-ja,
opravil ali obremenitve v produkciji. Preden trdite, da funkcije podpirate, dodajte preizkuse za funkcije in okolje, ki ju uporabljate
v produkciji.

### Avtomatizacija preizkusov

V CI izvajajte dokumentirane `unittest` ukaze z nameščeno pripeto odvisnostjo
in poskrbite, da bodo kode za izhod, ki niso nič, povzročile neuspeh opravila. Kot dokaz shranite različico izvajalnega okolja,
različice odvisnosti, ukaze in izhode.

Tri vrste dokazov obravnavajte ločeno:

1. Preizkusi aplikacije potrjujejo poslovno vedenje in obravnavo napak.
2. Preizkusi protokola potrjujejo preizkušeni prenos in vedenje funkcij.
3. Preizkusi uvedbe potrjujejo vedenje z vašim posredniškim strežnikom, ponudnikom identitete,
   podatkovno zbirko, omejitvami virov in nastavitvami opazljivosti.

Celovit preizkus, voden z modelom, doda dokaze o izbiri orodij, uporabniški izkušnji odobritve in
prikazu rezultatov. Ne nadomesti ponovljivih
preizkusov protokola.
Namesto žetona bearer, trdo kodiranega v kodi, uporabite izmišljene testne podatke in testne identitete z najmanjšimi potrebnimi pravicami.
žetona bearer, trdo kodiranega v kodi.

## Vzorci načrtovanja potekov dela MCP

### Veriženje in sestavljanje

Uporabite [odjemalčev `reading_list`](../../../08-BestPractices/samples/python/client.py) kot majhen primer sestavljanja. Izvede dve neodvisni iskanji, preveri oba
rezultata, nato pa sestavi en izhod, razvrščen po kategorijah. Potek dela ima
10-sekundni rok in ustvari natanko dve podrejeni opravili.
Za

ponazoritev: ponovni poskus ustvarjanja vstopnice, ki je idempotentno, ne bi smel ustvariti druge
vstopnice. Iskanje samo za branje je preprostejše, vendar še vedno potrebuje rok in
obravnavo napak.

Pri verigi obdelave dokumentov naj bo vsak prehod izrecen:

| Faza | Pogodba, ki jo je treba preveriti pred naslednjo fazo |
| --- | --- |
| Pridobivanje | Pooblaščen ID dokumenta, omejeno število bajtov in podprta vrsta medija. |
| Ekstrakcija | Besedilo in stanje ekstrakcije; brez povzetka neuspešne ekstrakcije. |
| Razvrščanje | Vrednost iz dokumentiranega nabora kategorij z navedbo izvora. |
| Povzemanje | Povzetek, povezan z ID-jem izvornega dokumenta in različico vsebine. |

Posredujte samo potrebna polja, ne celotnega rezultata prejšnjega orodja. Shranite
stanje med klici pod izrecno oznako, če je potrebno, in odobrite vsako uporabo
te oznake. Ne zanašajte se na to, da si povezava zapomni prejšnji klic.

### Dispečer in vzporedna obdelava

Če dispečer izbira med ekstraktorji, uporabite seznam dovoljenih preslikav formatov v obravnavalce.
Zavrnite nepodprte formate, namesto da bi dinamično uvažali kodo ali
iz poljubnega vnosa sestavljali ime orodja. Ponovno preverite dovoljenja na
cilju; usmerjanje ne prenese pooblastil.

Vzporedno izvajajte samo neodvisno delo. Vzorec `TaskGroup` prekliče sorodne
naloge, ko obvezna veja odpove, in ne poroča o uspehu, dokler se ne končata obe
veji. Pri razpršitvi dela glede na velikost vhoda uporabite omejeno čakalno vrsto in število delavcev
namesto ustvarjanja ene naloge na dokument. Določite, ali so delni rezultati
dovoljeni, in jih predstavite izrecno.

### Obnovitev po napakah in varni ponovni poskusi

Odvisnost, ki omogoča samo branje, ponovite le ob dokumentiranih prehodnih napakah, z
omejenim številom poskusov, skupnim rokom, zakasnitvijo, časovnim odmikom in vsemi ustreznimi
`Retry-After` navodili. Ne ponavljajte preverjanj veljavnosti ali dovoljenj.
Odobrenemu nadomestnemu viru pripišite izvor in aktualnost, namesto da bi tiho
zamenjali podatke s takimi, ki imajo drugačen pomen.

Pri zapisovanju časovna omejitev ali preklic ne dokazujeta, da dejanje ni bilo
izvedeno. Ohranite isti stabilni ključ operacije, povežite ga s klicateljem, različico orodja
in vhodi, ki določajo učinek, nato pa pred novim poskusom uskladite stanje v avtoritativnem viru.
Nadaljevanja MRTR prav tako ne zagotavljajo idempotentnosti stranskih učinkov.
Zavarujte celovitost nadaljevanja in uveljavite enkratno uporabo na strani strežnika ali
odstranjevanje dvojnikov, kadar to zahteva aplikacija.

## Dodatna lekcija o zasnovi orodij

[Oblikovanje orodij, ki jih model lahko izbere in jim odjemalec lahko zaupa](./tool-design/README.md)
podrobneje obravnava strukturirane rezultate, omejitve JSON Schema 2020-12,
kršitve izhodne sheme, pravila za imena orodij, stabilen `tools/list` vrstni red in pripenjanje pregledanih
definicij, tako da se spremenjen opis zavrne pred uporabo. Njeni preizkusi se izvajajo
brez povezave z odjemalcem v istem procesu:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Dodatna lekcija o zanesljivosti

[Varni ponovni poskusi za orodja MCP: vzorec spremljevalnega modula za zanesljivost][sidecar] vključuje
šest determinističnih preizkusov z vbrizgavanjem napak, ki pokrivajo izgubljene odgovore, obnovitev po
ponovnem zagonu, spremenjene vhode, negotove trditve in sočasno sprejemanje.

V korenskem imeniku repozitorija zaženite:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Ti pripomočki uporabljajo samo Python in SQLite. So **običajna aplikacijska
koda, ne končne točke protokola MCP**. Uspešno opravljeni preizkusi dokazujejo algoritem
obnovitve, ne skladnosti protokola. Predlagana definicija orodja v spremljevalnem modulu
ponazarja pogodbo adapterja; pripomoček je ne registrira ali preverja.

Kontrolna točka operacije je dokaz o tem, kaj je zabeležila vaša aplikacija.
Avtoritativni naknadni odčitek iz ciljnega sistema potrjuje zunanji učinek.
Če tak dokaz manjka ali je protisloven, se ustavite, namesto da bi ugibali, ali je
ponovni poskus varen.

## Optimizacija zmogljivosti

### Predpomnjenje in omejitve virov

Pred predpomnjenjem opravite meritve. Vzorec dokumenta vrne največ 20 majhnih zapisov,
ne vzdržuje predpomnilnika rezultatov in uporablja časovno omejitev čakanja na zaklep SQLite. Ta
časovna omejitev **ni** splošni rok za izvajanje poizvedb. Rok poteka dela odjemalca
omejuje čakanje; preklic ne zagotavlja, da se je blokirano delo s podatkovno zbirko
takoj ustavilo.

Vključite obseg pooblastil, normalizirane
argumente, različico sheme in ustrezno različico podatkov v ključ predpomnilnika.
Ponovno preverite dovoljenja za dostop do predpomnilnika, omejite čas hrambe in ga razveljavite po spremembah.
Nikoli ne uporabite predpomnjenega rezultata enega najemnika za drugega najemnika.

Namigi protokola o predpomnjenju so drugačna pogodba. Upoštevajte `ttlMs` in
`cacheScope` pri odkrivanju, seznamih in virih; ne omogočajo samodejno
predpomnjenja poljubnih rezultatov orodij. Sezname orodij vrnite v determinističnem vrstnem redu.

Omejite sočasnost, dolžino čakalne vrste, velikost vsebine, bazene povezav in roke
za nadaljnje sisteme. Uporabite atomski omejevalnik hitrosti na ustrezni meji uvedbe;
števec, ki deluje samo v enem procesu, ne predstavlja skupne kvote za več replik.

### Opazljivost in obremenitveni preizkusi

Za sporočila MCP uporabljajte izključno `stdout` stdio. Diagnostiko pošiljajte v `stderr`
in za strukturirano sledenje uporabljajte OpenTelemetry. Ne beležite žetonov, vsebine dokumentov
ali neobdelanih identifikatorjev uporabnikov. Uporabljajte oznake z omejenim številom vrednosti, na primer ime orodja
in izid, ne pa ID-jev zahtev kot oznak meritev.

Zabeležite porazdelitve zakasnitve (na primer p50, p95 in p99), prepustnost, stopnjo
napak, čas v čakalni vrsti, pomnilnik, procesor in zasičenost nadaljnjih sistemov. Razlikujte napake aplikacije
od napak prenosa. Pragove sprejemljivosti določite na podlagi opredeljene
obremenitve in cilja storitve, ne pa nepojasnjenega povprečja.

Preizkusite obremenitev dejanskega prenosa z veljavnimi zahtevami MCP in realističnimi testnimi podatki.
Vključite ogrevanje, postopno povečevanje obremenitve, obremenitev v ustaljenem stanju in obdobje obnovitve. Preverite, ali
rezultati ostanejo pravilni pri sočasnem izvajanju, omejevanju hitrosti in vbrizganih napakah.
Splošni preizkus HTTP za poljubno `/execute` pot ne dokazuje interoperabilnosti MCP
ali zmogljivosti.

## Implementacije SDK s povezavami do izvorne kode

Za primerjavo registracije SDK in nastavitve prenosa v različnih jezikih uporabite celotne projekte v [modulu 04](../04-PracticalImplementation/README.md)
:

- [strežnik Python](../../../04-PracticalImplementation/samples/python/server.py)
  in [odjemalec](../../../04-PracticalImplementation/samples/python/client.py).
- [strežnik TypeScript](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [strežnik JavaScript](../../../04-PracticalImplementation/samples/javascript/index.js).
- [aplikacija C# orodje](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  in [gostitelj](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [aplikacija Java](../04-PracticalImplementation/samples/java/containerapp/README.md).

Ti projekti imajo svoje odvisnosti in zahteve za preverjanje.
Preizkusi modula 08 teh projektov ne gradijo ali potrjujejo. V datoteki README posameznega projekta
pred zagonom preverite ciljno revizijo in navodila za nastavitev.

Lokalni primer v Pythonu uporablja iste prave `MCPServer`, `@server.tool()`,
`Client`, in `StdioServerParameters` API-je kot projekt v Pythonu. Ne
uvaja nadomestnega `ITool` vmesnika, izmišljenih razredov odgovorov orodij ali
lastnih končnih točk REST, kot da bi šlo za API-je SDK MCP.

## Naloge

Najprej z obstoječimi preizkusi odgovorite na ta vprašanja:

1. Kaj se zgodi, ko katero koli obvezno iskanje ne uspe?
2. Zakaj uspešen lokalni preizkus ne dokazuje, da je oddaljeni uporabnik pooblaščen?
3. Če se odgovor na ustvarjanje vstopnice izgubi, ali je varno vstopnico ustvariti znova?

Preverite svoje odgovore: potek dela ne uspe; vzorec uporablja fiksno predstavitveno
identiteto namesto oddaljenega preverjanja pristnosti; izid pisanja pa ni znan,
zato ga pred ponovnim poskusom uskladite.

Za neobvezno razširitev dopolnite potek dela z dokumenti tako, da sprejema TXT, PDF
in DOCX prek izrecnih,
pooblaščenih referenc na dokumente. Najprej implementirajte en format, nato pa dodajte:

1. Shemo z omejenimi vhodi, dokumentiranimi izhodi in napakami za nepodprte formate.
2. Enotske preizkuse ekstrakcije in razvrščanja z izmišljenimi testnimi podatki.
3. Integracijski preizkus SDK, ki preverja dejansko odkrivanje in strukturirane rezultate.
4. Preizkus napake, ki prepreči povzemanje po neuspešni ekstrakciji.
5. Omejeno vzporedno paketno obdelavo z izrecnim pravilnikom za delne napake.
6. Ločeno zasnovo idempotentnosti in usklajevanja pred dodajanjem kakršnega koli zapisovanja.

Zabeležite natančne ukaze in opažene rezultate. Razlikujte med tem, kar ste preizkusili, in
tem, česar niste. Lokalni testni podatki ne dokazujejo preverjanja pristnosti v produkciji,
zmogljivosti ali uvedbe v oblaku.

## Povzetek

Osredotočena orodja z omejenim obsegom in izrecne napake olajšajo preizkušanje potekov dela.
Vedenje aplikacije, dejanska sporočila MCP in nadzorne mehanizme uvedbe preizkušajte
ločeno. Pri negotovem zapisovanju pred ponovnim poskusom preverite ciljni sistem.

## Dodatni viri

- [Specifikacija `2026-07-28` MCP][spec]
- [Različice in združljivost][versioning]
- [Orodja, sheme, rezultati in napake][tools]
- [Pretakajoči se HTTP][http]
- [Zahteve z več krožnimi izmenjavami][mrtr]
- [Razširitev opravil](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Zastarele funkcije][deprecated]
- [SDK za Python](https://github.com/modelcontextprotocol/python-sdk)
- [Skupnost razvijalcev Microsoft Foundry](https://aka.ms/foundrydevs)

## Kaj sledi

Prejšnje: [Praktična implementacija](../04-PracticalImplementation/README.md).
Izbirno: [Varni ponovni poskusi in spremljevalni moduli za zanesljivost][sidecar] podrobneje obravnava
primer negotovega zapisovanja in se nato vrne k tej lekciji.
Naslednje: [Študije primerov](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->