# Lehekülgede kaupa päringud ja suured tulemikogumid

See õppetund lähtub [MCP spetsifikatsioonist 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Kesktase. **Hinnanguline kestus:** 45–90 minutit, seadistamise aega arvestamata
ja allalaadimisi. Kasutage CPythonit `3.13.17` ja ametlikku `mcp` SDK-d `2.3.0`.

Enne alustamist läbige [praktilise teostuse](../README.md) või osake
mugavalt käivitada Pythoni klienti ja serverit standardse sisendi/ja väljundi kaudu
(`stdio`). Kursor on serveri antud järjehoidja järgmise lehe jaoks;
läbipaistmatut kursorit käsitleb klient väärtusena, mille sisu ta ei tõlgenda.

Õppige tagastama piiratud suurusega lehti, edastama läbipaistmatut kursorit, säilitama stabiilset järjestust
ja lükkama tagasi vigased kursorid. Käivitatav
[server](../../../../04-PracticalImplementation/pagination/server.py) ja [klient](../../../../04-PracticalImplementation/pagination/client.py) kasutavad ametlikku SDK-d.

## Miks kasutada lehekülgede kaupa päringuid?

Kogu andmebaasi või kataloogi tagastamine võib mälu ammendada, esimese
kasuliku vastuse saabumist edasi lükata ning ületada kliendi konteksti- või päringueelarve. Hankige ja
töödelge korraga üks piiratud suurusega leht.

MCP toetab kursoriga lehekülgede kaupa päringuid järgmistel meetoditel: `tools/list`, `resources/list`,
`prompts/list`ja `resources/templates/list`. Leht sisaldab kirjeid ja,
kui on veel üks leht, `nextCursor`. Klient saadab selle täpse väärtuse
`cursor` järgmises päringus. Puuduv või nullväärtusega `nextCursor` lõpetab läbimise.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Käivitage terviklik näide

Kasutage selles kataloogis Pythoni `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Klient käivitab oma alamprotsessi ja väljastab kõigi kaheteistkümne üksuse nimed JSON-vormingus.
Testikomplekt katab selle kataloogi, tühja kursori testjuhtumi, vahemällu salvestamise labori
ja praktilise Pythoni näite.
Otsige `"items": ["Item 001", ... "Item 012"]` ja
`"supported_versions"` mis sisaldab `2026-07-28`. Täpne JSON väljastatakse
ühele reale. Ennetähtaegseks lõpetamiseks vajutage Ctrl+C.

Kui PowerShell blokeerib aktiveerimise, kasutage selle asemel otse interpretaatorit:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
seejärel `.\.venv\Scripts\python.exe client.py` ja
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` pärast
paigaldamist. Kui importimine ebaõnnestub, kontrollige, kas paigalduskäsk õnnestus
aktiivses keskkonnas.

**Windowsi tõrkeotsing:** Avastamise päring võib aeguda isegi siis, kui
`PYTHONUNBUFFERED=1`. Kui klient või testid jäävad ootama ja aeguvad
`server/discover`, kontrollige Pythoni ja `mcp` versioone ning salvestage veateade,
ja ärge eeldage, et kogu kataloog läbiti.

Kataloog on avalik, muutumatu ja sihilikult väike: kaksteist ressurssi
nelja kaupa lehtedel. See ei näita andmebaasi jõudlust ega
autoriseerimist. Mõlemad otspunktid on kohalikud stdio-protsessid, mitte kaugteenused.

## Teostuse mõistmine

### Serveri tagasihelistusfunktsioonid

[server.py](../../../../04-PracticalImplementation/pagination/server.py) kasutab madala taseme SDK `on_list_resources` tagasihelistusfunktsiooni
kuna peab lehekülgede kaupa päringute tegemist selgesõnaliselt juhtima. Tagasihelistusfunktsioon on funktsioon, mida
SDK päringu saabumisel kutsub. See tagasihelistusfunktsioon saab lehekülgede kaupa päringu
parameetrid ja tagastab `ListResourcesResult`. SDK lisab serveri
üksikasjad ja vahemäluvihjed: privaatne tähendab, et tulemus pole mõeldud ühiskasutatava vahemälu jaoks,
ning null kestus tähendab, et seda ei tohiks uue tulemusena uuesti kasutada.

Server tunneb ära ainult täpsed järjehoidjad, mida saab väljastada kataloogi
versiooni `v1`jaoks. See ei teisenda suvalist sisendit kontrollimata loendi nihkeks.
Tühi, vigane, lubatud vahemikust väljas või aegunud kursor tagastab `-32602`
(`Invalid Params`), selle asemel et esimest lehte vaikimisi uuesti alustada. See
server ei väljasta kunagi `""`, seega on tühi kursor siin lihtsalt selline, mida server ei
väljastanud. Teine server võib väljastada `""` päris kursorina; vt
[Erista tühja kursorit puuduva kursori asemel](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` lahendab ainult URI-d, mis on samas kataloogis; tundmatu
üksus tagastab samuti `-32602`.

Nende järjehoidjate tekstiline esitus ei ole kliendi API. Kliendid
ei tohi seda parsida, suurendada ega ise järjehoidjaid luua.

### Kliendi tehtav läbimine

[client.py](../../../../04-PracticalImplementation/pagination/client.py) valib praeguse protokolli ja saadab
`server/discover` päringu, et teada saada, mida server toetab. Valitud versiooni korral kasutab SDK ka
eeltäidetud avastamistulemust. Ainuüksi see kohalik tulemus
ei tõenda, et server päringu sai, seega klient kontrollib ja
kasutab tegelikku vastust.

Seejärel toimub läbimine nii:

1. Esimest lehte küsitakse ilma kursorita.
2. Tagastatud kirjeid töödeldakse ja nende ressursse loetakse.
3. Edastab `next_cursor` muutmatult tagasi.
4. Lõpetab ainult siis, kui järgmist kursorit pole. Kontroll on `cursor is None`, nii et
   tühja stringi väärtusega kursoriga läbimine jätkub.
5. Lükkab korduva kursori lõputu tsükli vältimiseks tagasi.

Funktsioon `iter_pages(client)` abil [client.py](../../../../04-PracticalImplementation/pagination/client.py) teostab sammud 1,
3, 4 ja 5 ning väljastab ühe lehe korraga.

See väike näide kogub hõlpsamini loetava väljundi jaoks kokku kaheteistkümne üksuse nimed.
Suurte andmekogumite korral töödelge või väljastage iga leht tsükli sees, selle asemel et
kõiki kirjeid alles hoida. Piirake ka lehtede koguarvu, kulunud aega ja allavoolu
ressursside lugemist vastavalt oma rakenduse eelarvele.

## Erista tühja kursorit puuduvast kursorist

Päring ilma `cursor` küsib esimest lehte. Päring koos
`cursor: ""` küsib lehte, mille server määras tühja stringiga.
Need on erinevad päringud, seega käsitlege neid erinevalt.

Lehekülgede kaupa päringute [spetsifikatsioon](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
ütleb järgmist:

- Kliendid **PEAVAD** käsitlema kursoreid läbipaistmatute tunnustena.
- Tühi string on kehtiv kursor ja seetõttu **EI TOHI** seda käsitleda tulemite
  lõpuna.
- Kliendid **PEAKSID** käsitlema puuduvaid `nextCursor` tulemuste lõpuna.
- Vigased kursorid **PEAKSID** andma veakoodiga vea `-32602`.
- Kliendid **EI TOHI** eeldada kindlat lehe suurust.

Vahemällu salvestamise [spetsifikatsioon](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
lisab, et serverid **PEAVAD** rakendama sama `cacheScope` kõigile sama loendipäringu vastuse lehtedele
.

Harjutus: võrrelge Pythonis kursorit väärtusega `None`. `if not cursor` ja
`if cursor:` käsitlevad mõlemad väärtust `""` nii, nagu see tähendaks „rohkem lehti pole”, mistõttu läbimine peatub liiga vara
ja ülejäänud loend jääb vaikselt kõrvale. TypeScriptis võrrelge väärtusega
`undefined` selle asemel, et kontrollida tõesust.

Lehekülgede kaupa päringute [testides](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) kasutatakse väikest
testserverit, mille esimese lehe `nextCursor` on `""`. Iga juhtumit kontrollitakse
eraldi:

| Test | Päring | Mida see tõendab |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Kursor puudub | Server tagastab esimese lehe ja selle `nextCursor` on `""`, mis tähendab, et tulemas on veel tulemusi. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Server tagastab teise lehe, mitte esimest. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Läbimine ei saada algul kursorit, seejärel saadab `""`, siis `page-3`, tagastab kõik viis üksust ja igal lehel on sama `ttlMs` ning `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Vahemällu salvestatud esimene leht, seejärel `cursor: ""` | SDK klient salvestas vahemällu ainult kursorita lehe. Järgnev `""` päring jõudis siiski serverini. |

Testide ise kontrollimiseks muutke `if cursor is None` failis `iter_pages` väärtuseks
`if not cursor` ja käivitage testid. Läbimistest ebaõnnestub, sest päritakse ainult esimene
leht. Pärast seda võtke muudatus tagasi.

## Valige kursori strateegia

| Andmed | Sobiv lähenemisviis | Oluline piirang |
| --- | --- | --- |
| Muutumatu kataloog | Täpsed, versiooniga järjehoidjad | Aegunud versioonide tagasilükkamine |
| Muutuv tabel | Stabiilne võti koos viigimurdjaga | Määratlege lisamise/ja kustutamise käitumine |
| Aruande hetktõmmis, kindlal ajahetkel | Hetktõmmise ID ja viimane võti | Säilitatud hetktõmmiste aegumine |
| Privaatne päring | Kaitstud olek, mis on seotud päringu tegijaga | Autoriseerige iga lehe puhul uuesti |

Kui ridadel on sama sortimisväärtus, on viigimurdja täiendav kordumatu väärtus,
näiteks üksuse ID, mis tagab ühtlase järjestuse.

Läbipaistmatus ei tähenda krüptimist ega äraarvamatust. Kursor ei ole autentimine
ega anna õigust üksust lugeda. Base64 kodeerib andmed tekstiks ja seda on lihtne
dekodeerida; see ei ole krüptimine. Ainuüksi Base64 ei taga terviklust ega
konfidentsiaalsust. Tundlike andmete korral siduge kursori olek kontrollitud
päringu tegija, päringu, sortimisjärjestuse, andmekogumi versiooni ja aegumisajaga. Lükake võltsitud või
aegunud olek tagasi ning vältige saladuste lisamist kursoritesse.

Andmebaaside puhul rakendage järjestamist, filtreerimist ja lehepiiranguid andmeallikas.
Kõigi ridade laadimine ja seejärel osadeks jagamine ei lahenda mälukoormuse probleemi.
Ärge eeldage, et kataloogi läbimisjärjestus püsib lehepäringute vahel samana.

## Käitumise valideerimine

Protokolli [testides](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) kasutatakse tegelikke SDK
kliente ja alamprotsesse. Nendega kontrollitakse järgmist:

- Kõik kolm lehte on piiratud suurusega, järjestatud, täielikud ega kattu.
- Viimasel lehel puudub jätkukursor.
- Esimese lehe korduspäring annab deterministliku tulemuse.
- Vigaste ja aegunud kursorite korral tekib tõrge, mitte eduna näiv leht.
- Loetletud ressursse saab lugeda; tundmatute ressursside korral tekib tõrge.
- Kasutusel on praegused tulemitüübid ja vahemäluväljad.

Lehekülgede kaupa päringute [testides](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) kontrollitakse
puuduvat ja tühja stringi väärtusega kursorit eraldi, nagu kirjeldatud jaotises
[Erista tühja kursorit puuduva kursori asemel](#tell-an-empty-cursor-from-an-omitted-one).
Käivitage selles kataloogis mõlemad failid:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Kasutades [Inspectori CLI seadistust](../README.md#inspector-cli-setup), käivitage:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Inspectori loendikäsk oskab kursoreid automaatselt järgida ja kuvada kõik
kaksteist kirjet. Kasutage SDK teste, et uurida üksikuid nelja kirjega lehti.

## Jätkake õppimist

**Mõelge:** Miks peab klient `nextCursor` muutmatult tagasi saatma? Järjehoidja tähenduse
määrab server; selle loomine või muutmine võib valida
vale lehe või põhjustada vigase kursori vea.

Olete läbinud kolm piiratud suurusega lehte ja õppinud, et kursor ei anna
autoriseerimisõigust. Naaske jaotise [praktiline teostus](../README.md)juurde või
jätkake jaotisega [head tavad](../../08-BestPractices/README.md) ja
[juhtumiuuringud](../../09-CaseStudy/README.md). Sügavama kontekstihalduse kohta
lugege valikulist [konteksti kujundamise](../../05-AdvancedTopics/mcp-contextengineering/README.md) õppetundi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->