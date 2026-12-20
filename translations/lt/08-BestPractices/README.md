# Geriausia MCP kūrimo praktika

[![Geriausios MCP kūrimo praktikos vaizdo pamoka](../../../translated_images/lt/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Vaizdo įrašas yra papildoma medžiaga. Vadovaukitės versijuotomis gairėmis ir vykdomais pavyzdžiais
toliau, kad sužinotumėte apie dabartinį protokolą.

## Apžvalga

Kurkite patikimus Model Context Protocol (MCP) įrankius, patikrindami tris dalykus:
pranešimus tarp kliento ir serverio, programos veikimą ir jos iškviečiamas
išorines paslaugas. Vien sėkmingas vienetinis testas neįrodo, kad klientas ir
serveris gali susisiekti arba kad diegimas paruoštas naudoti produkcinėje aplinkoje.

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Joje pateikiamas vietinis Python MCP serveris ir klientas bei pasirenkamas SQLite
patikimumo pratimas. Pavyzdžiuose naudojami išgalvoti duomenys, nereikia nei
debesijos paskyros, nei modelio API rakto.

**Lygis:** Vidutinis. **Trukmė:** 20–40 minučių, neskaičiuojant paruošimo ir atsisiuntimų.

## Prieš pradedant

Atlikite [Praktinio įgyvendinimo](../04-PracticalImplementation/README.md)
pamoką arba lygiavertį pirmojo MCP serverio ir kliento pratimą. Turėtumėte būti susipažinę
su Python funkcijomis, JSON objektais, komandų eilutės įrankiais ir MCP terminais
*klientas*, *serveris*, ir *įrankis*. Nebūtina turėti produkcinio diegimo patirties.

Pradėkite nuo toliau pateiktos dokumentų paieškos, tada naudodami jos testus susiekite kiekvieną
praktiką su stebimu rezultatu. Atlikę žinių patikrinimą, pasirinkite
pasirenkamą patikimumo pamoką arba tęskite atvejų analizes.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Kurti konkrečios paskirties įrankius su aiškiai apribotomis įvestimis ir struktūruotomis išvestimis.
- Atskirti protokolo klaidas nuo įrankio vykdymo nesėkmių.
- Derinti įrankius neslepiant klaidų ir nekartojant neaiškių rašymo operacijų.
- Atskirai testuoti programos veikimą, kliento ir serverio ryšį bei neapdorotus pranešimus
  atskirai.
- Planuoti prieigos valdiklius, stebėseną, spartinimą podėlyje ir našumo testus,
  nesupainiojant pratimo su produkciniu diegimu.

## Pagrindiniai MCP principai

MCP naudoja JSON-RPC 2.0 (užklausose nurodomas metodas ir ID, pagal kurį susiejamas
atsakymas), o ne standartizuotų REST maršrutų rinkinys, pvz.,
`GET /tools` arba `POST /mcp/execute`. Naudodami Streamable HTTP, siųskite JSON-RPC metodus
į serverio MCP POST galinį tašką. Naudodami stdio, keiskitės eilutėmis atskirtais
pranešimais su serverio procesu per jo standartinius įvesties ir išvesties srautus.

SDK (programinės įrangos kūrimo rinkinys) pateikia kliento arba serverio įgyvendinimo kodą.
Schema aprašo įvesties arba išvesties struktūrą ir apribojimus.
Autorizacija nustato, ar identifikuotas iškvietėjas gali atlikti veiksmą.
Operacija yra *idempotentinė* jei ją kartojant jos poveikis nepasikartoja.

### Pradėkite nuo aptikimo ir įrankio iškvietimo

Vietiniame šios pamokos pavyzdyje atliekami šie veiksmai:

1. Klientas klausia serverio, kokias protokolo versijas ir galimybes jis
   palaiko. Šis veiksmas vadinamas *aptikimu* ir naudoja `server/discover`.
2. Klientas patikrina, ar serveris palaiko `2026-07-28` ir iškviečia
   `search_documents`. Testais taip pat patikrinama, kokie įrankiai pasiekiami.
3. Serveris grąžina rezultatą; klientas patikrina, ar nėra įrankio klaidos, ir
   prieš naudodamas rezultatą jį patvirtina.

Kiekvienoje užklausoje metaduomenų objekte, pavadintame
, pateikiama protokolo versija, kliento tapatybė ir kliento `_meta`galimybės. Šie metaduomenys nepatvirtina
tapatybės: apsaugotoms operacijoms vis tiek būtinas autentifikavimas ir autorizacija.
Šioje redakcijoje užklausos nepriklauso nuo MCP pasisveikinimo ar protokolo seanso.

Naudodami Streamable HTTP, siųskite antraštes `MCP-Protocol-Version` ir `Mcp-Method` .
Taip pat siųskite `Mcp-Name` skirtą `tools/call`, `resources/read`, ir `prompts/get`.
Kiekvienos antraštės reikšmė turi sutapti su atitinkamu užklausos turinio lauku.
Vietiniame pratime naudojamas stdio, todėl šios HTTP antraštės netestuojamos.

### Funkcijos, kurias verta patikrinti, kai jų prireikia

Pavyzdyje naudojamas nedidelis MCP funkcijų poaibis. Jei programoje įdiegiate kitų
funkcijų, testuokite jas atskirai:

| Jei programai reikia... | Patikrinkite šį veikimą |
| --- | --- |
| Rezultatų arba pakartotinai naudojamų atsakymų | `resultType` reikšmė yra `"complete"` arba `"input_required"`, arba `"task"` jei buvo suderintas Tasks plėtinys. Atmeskite neatpažįstamą reikšmę. Aptikimo, sąrašų ir išteklių skaitymo atsakymuose pateikiamos podėlio užuominos: `ttlMs` nurodo, kiek laiko atsakymą galima naudoti pakartotinai, o `cacheScope` nurodo, kur jį galima naudoti pakartotinai. |
| Pakeitimų pranešimų | įjunkite naudodami `subscriptions/listen`. Pakeitimo pranešimas yra atskiras nuo atskiros užklausos eigos atnaujinimų. |
| Daugiau nei vieno apsikeitimo užklausai užbaigti | Kelių apsikeitimų užklausa (MRTR) tęsiama naudojant tą patį `requestState` ir naują JSON-RPC ID. Prieš pasitikėdamas šia būsena, serveris patikrina jos vientisumą, iškvietėją, pradinę užklausą ir galiojimo laiką. |
| Ilgai trunkančio darbo | atveju vietoj eksperimentinės Tasks API naudokite pasirenkamą Tasks plėtinį iš `2025-11-25`. Užduoties ID neapsaugo nuo pasikartojančių įrašymo operacijų. |

Naudokite pasirinktą redakciją įgyvendinantį SDK, tada testuokite per tikrąjį transportą siunčiamus
pranešimus. Vien sėkmingas importavimas arba versijos nustatymas
nepatvirtina suderinamumo. Senesnių klientų palaikymas yra atskiras
pasirinkimas, kuriam reikia savų testų. Išsami informacija pateikiama [versijavimo taisyklėse][versioning],
[transporto susiejime][http]ir [pakeitimų žurnale][changelog] .

## Oficiali MCP geriausia praktika

### Naudotojo kontrolė ir autorizacija

Specifikacijoje [įrankių][tools] rekomenduojama užtikrinti žmogaus priežiūrą, matomą įrankių
veiklą ir patvirtinimo raginimus, ypač jautrioms operacijoms. Joje
nėra **reikalaujama** vienos konkrečios naudotojo sąsajos ar naujo patvirtinimo
dialogo prieš kiekvieną įrankio iškvietimą. Pasirinkite programos patvirtinimo politiką,
atitinkančią operacijos riziką; niekada nenaudokite patvirtinimo vietoj serverio
autorizacijos.

Tapatybę ir teises tikrinkite kiekvienoje apsaugotoje užklausoje. Nustatykite
subjektą pagal patikimą transporto arba serverio kontekstą, o ne pagal modelio pateiktą
`caller_id`vaidmenį ar nuomininką. Grąžintas dokumento ID arba darbo eigos identifikatorius nurodo
būseną, bet nesuteikia prieigos prie jos.

Nuotolinio HTTP diegimo atveju laikykitės [autorizacijos specifikacijos][auth]
ir transporto reikalavimų, įskaitant Origin patvirtinimą, tinkamą
autentifikavimą, užklausų dažnio ribojimą ir užklausų dydžio apribojimą. Apribokite kredencialus
iki numatyto išdavėjo ir auditorijos. Nepersiųskite aukštesnės grandies
prieigos rakto kaip bendros paskirties kredencialo.

### Įvesties, išvesties ir funkcijų ribos

Aprašykite įvestis naudodami JSON Schema ir vykdymo metu taikykite tuos pačius apribojimus.
Rinkitės siaurą paskirtį turinčias operacijas, pvz., `search_documents(category, limit)` o ne
bendros paskirties SQL vykdymo įrankį. Duomenų bazės reikšmes perduokite naudodami vietaženklius;
nekonstruokite SQL sujungdami argumentus ir nepasikliaukite raktinių žodžių filtravimu.

Grąžinkite tik iškvietėjui reikalingus laukus. Kai įrankis apibrėžia `outputSchema`,
jo `structuredContent` turi atitikti schemą. Įrankių aprašymus, anotacijas,
išteklių tekstą ir žemesnės grandies turinį laikykite duomenimis, o ne nurodymais ar autoritetinga informacija.

Nediekite naujų priklausomybių nuo pasenusių Roots, Sampling, Logging ar Dynamic
Client Registration funkcijų. Registras [su pasenusiomis funkcijomis][deprecated] paaiškina
migravimo kelius ir suderinamumo laikotarpį.

## Praktinio įgyvendinimo pavyzdžiai

### Paleiskite dokumentų paiešką

Reikalavimai: **Python 3.13**, įskaitant `sqlite3`, ir interneto prieiga, kad galėtumėte
įdiegti užfiksuotas priklausomybes. Iš saugyklos šakninio katalogo sukurkite virtualią
aplinką ir ją aktyvinkite:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS arba Linux sistemoje naudokite `python3 -m venv .venv` ir
`source .venv/bin/activate` vietoj jų. Tada vykdykite toliau pateiktas komandas iš saugyklos
šakninio katalogo. Aplinkos kintamasis nustato, kad Python standartiniai srautai nebūtų buferizuojami kliento ir jo serverio antriniam procesui:
kliento ir serverio antriniam procesui:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

macOS arba Linux sistemoje nustatykite `export PYTHONUNBUFFERED=1` vietoj jo ir keliuose naudokite pasviruosius brūkšnius
.

Klientas pats paleidžia ir sustabdo savo stdio serverį. Standartinėje išvestyje pateikiamas JSON su dviem vadovais ir viena
nuoroda:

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

Testo komandos pabaigoje pateikiama `Ran 7 tests` ir `OK`. Norėdami patikrinti vieną ribinį atvejį,
atidarykite `test_practices.py` ir raskite
`test_workflow_does_not_report_partial_success`: nepavykusi privaloma paieška turi
nutraukti darbo eigą, o ne grąžinti neišsamų skaitinių sąrašą.

Jei `python` nerandama, įdiekite Python 3.13 ir iš naujo atidarykite terminalą. Jei rodoma
`No module named 'mcp'` , aktyvinkite tą pačią virtualią aplinką, kurią naudojote
diegdami, ir dar kartą vykdykite `pip install` komandą. Jei `server/discover`
baigiasi skirtasis laikas, įsitikinkite, kad terminale, kuriame veikia `PYTHONUNBUFFERED` klientas, nustatyta
. Windows sistemoje, net ir nustačius šį parametrą, gali baigtis skirtasis laikas. Jei
tai kartojasi, dar kartą vykdykite komandą ir peržiūrėkite klaidą. Kol aiškinatės priežastį, galite tęsti su
[patikimumo papildoma pamoka](./reliability-sidecars/README.md)
. Jei testas nepavyksta, patikrinkite, ar jis vykdomas iš saugyklos šakninio
katalogo su užfiksuotomis priklausomybėmis; nelaikykite dalinio rezultato sėkme.

Atidarykite visą išeities kodą, o ne bandykite atkurti SDK iš fragmentų:

- [Serverio ir duomenų bazės operacijos](../../../08-BestPractices/samples/python/server.py)
- [SDK klientas ir apribota darbo eiga](../../../08-BestPractices/samples/python/client.py)
- [Programos, SDK ir perdavimo testai](../../../08-BestPractices/samples/python/test_practices.py)
- [Užfiksuota priklausomybė](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Tai vietinis stdio pratimas su fiksuota demonstracine tapatybe ir
> laikina duomenų baze. Tai nėra nuotolinė, autentifikuota kelių naudotojų paslauga.
> Savininko filtras parodo, kaip patikima tapatybė apriboja užklausą; jis
> neįgyvendina autentifikavimo ar produkcinio užklausų dažnio ribojimo.

### Laikykite įrankį konkrečios paskirties

`search_documents` funkcija priima kategoriją ir rezultatų skaičiaus ribą. Jos Python tipo anotacijos
ir Pydantic apribojimai sukuria SDK įvesties schemą: kategorija yra
išvardijimas, o riba – griežtas sveikasis skaičius nuo 1 iki 20. Modelis negali pasirinkti
duomenų bazės kelio ar iškvietėjo per įrankio deklaruotus argumentus.

Apdorojimo funkcija perduoda darbą `query_documents`kuri nepriklausomai patikrina savo
programos įvestis. Todėl ją galima testuoti tiesiogiai, nepaleidžiant MCP
serverio. Ji atidaro sukonfigūruotą duomenų bazę tik skaitymo režimu ir atrenka aiškiai nurodytus
stulpelius deterministine tvarka, pritaikydama apribotą rezultatų skaičių:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Tai ištrauka iš `query_documents`, o ne savarankiška programa.
Žr. [SQLite parametrų susiejimo gaires][sqlite] apie naudojamą API.
Įdiegtoje paslaugoje gaukite `caller_id` iš patikrinto užklausos konteksto ir
naudokite duomenų bazės paskyrą su mažiausiomis būtinomis teisėmis.

### Aiškiai apibrėžkite rezultatų ir klaidų sutartis

`SearchResult` apibrėžia `matches` ir `returned_count`. SDK sugeneruoja savo
išvesties schemą ir pateikia struktūruotą turinį bei JSON teksto turinio
bloką. `returned_count` yra šio apriboto puslapio ilgis, o ne visų atitikmenų
skaičiaus įvertis.

Tuščias rezultatas reiškia sėkmingą užklausą be atitinkančių įrašų. Duomenų bazės
klaida nėra tuščias rezultatas: apdorojimo funkcija užregistruoja išimtį laukelyje `stderr`
ir iškelia SDK `ToolError` su kontroliuojamu, praktiškai pritaikomu pranešimu. Ji
negrąžina klientui duomenų bazės kelių ar išimties teksto.

Įrankių [klaidų sutartis][tools] atskiria protokolo klaidas (kai užklausos
negalima apdoroti kaip MCP pranešimo) nuo įrankio klaidų (kai prašoma
operacija nepavyko):

| Nesėkmė | Tikėtinas apdorojimas |
| --- | --- |
| Netaisyklingas JSON-RPC arba nežinomas metodas | Protokolo klaida; patikrinkite jos kodą. |
| Nepalaikoma protokolo versija | Pasirinkite abipusiai palaikomą versiją arba sustabdykite darbą. |
| Įrankio patvirtinimo arba vykdymo nesėkmė | Įrankio rezultatas su `isError: true`. |
| Nežinomas išteklius | Netinkami parametrai (`-32602`), o ne senesnis `-32002`. |
| Atsijungimas po rašymo užklausos išsiuntimo | Rezultatas nežinomas; pirmiausia sutikrinkite būseną. |

Nepalaikoma versija pateikia `UnsupportedProtocolVersionError` (`-32022`).
Niekada nelaikykite klaidos turinčio įrankio rezultato sėkminga verslo išvestimi.

Klientas patikrina `is_error` ir patvirtina `structured_content` pagal
`SearchResult` prieš jį naudodamas. Vien iš HTTP 200 nedarykite išvados, kad įrankio iškvietimas pavyko.

## Geriausia testavimo praktika

### Programos testai

Pavyzdžio `QueryTests` testai patikrina savininkui priskirtus rezultatus, deterministinę tvarką,
ribas, tinkamą tuščią puslapį, netinkamą įvestį, kabutėse pateiktas reikšmes ir trūkstamos duomenų bazės
veikimą. Laikini testavimo duomenys izoliuoja testus ir pašalinami po kiekvieno vykdymo.
Jiems nereikia debesijos paskyros ar LLM.

Išorinę paslaugą pakeiskite bandomuoju pakaitalu tik tada, kai reikia ją izoliuoti.
Pavyzdžiui, fiktyvus MCP klientas gali patikrinti darbo eigos klaidų apdorojimą, bet
negali įrodyti, kad veikia tikrieji pranešimai, aptikimas, schemos ar transportas.

### SDK ir perdavimo testai

`ProtocolTests` paleidžia tikrą serverio procesą ir naudoja įdiegtą MCP
klientą. Jie siunčia `server/discover`, patikrina palaikomą redakciją ir naudoja
atsakymą prieš išvardydami įrankius ir juos iškviesdami. Tai svarbu, nes testuojamas SDK
gali užpildyti aptikimo podėlį naudodamas `Client(..., mode="2026-07-28")` nepaklausęs
serverio. Vien versijos nustatymas neįrodo, kad serveris ją palaiko.

SDK testas patikrina įrankio schemą, struktūruotus ir JSON teksto rezultatus bei
netinkamus iškvietimus. Atskiru neapdoroto stdio testu tikrinami patys pranešimai,
įskaitant užklausos metaduomenis, `resultType`, podėlio užuominas, serverio tapatybę ir
nepalaikomos versijos klaidą. Taip galima atskleisti SDK paslėptus skirtumus.

Poprocesio testas paleidžia dokumentuotą kliento komandą ir išanalizuoja jos išvestį.
Darbo eigos nesėkmės testas patikrina, ar nepavykusi būtina užklausa nevirsta
sėkmingu daliniu skaitinių sąrašu.

Tai tiksliniai regresijos testai, **o ne visas MCP atitikties testų rinkinys**.
Jie netikrina HTTP antraščių, Origin patikrų, OAuth, prenumeratų, MRTR,
Tasks ar gamybinės apkrovos. Prieš teigdami, kad palaikote naudojamas funkcijas
ir diegimo aplinką, pridėkite joms skirtus testus.

### Testų automatizavimas

CI aplinkoje vykdykite dokumentuotas `unittest` komandas, įdiegę fiksuotos versijos
priklausomybę. Nenuliniai išėjimo kodai turi reikšti užduoties nesėkmę; kaip įrodymus išsaugokite vykdymo aplinkos versiją,
priklausomybių versijas, komandas ir jų išvestis.

Atskirai saugokite trijų rūšių įrodymus:

1. Programos testai patvirtina verslo logiką ir nesėkmių apdorojimą.
2. Protokolo testai patvirtina tikrinto perdavimo mechanizmo ir funkcijų veikimą.
3. Diegimo aplinkos testai patvirtina veikimą su jūsų tarpiniu serveriu, tapatybės teikėju,
   duomenų baze, išteklių ribomis ir stebėsenos konfigūracija.

Modelio valdomas galinis testas suteikia papildomų įrodymų apie įrankių pasirinkimą,
patvirtinimo procesą ir rezultatų pateikimą. Jis nepakeičia pakartojamų
protokolo testų.
Vietoj į kodą įrašyto turėtojo prieigos atpažinimo žetono naudokite išgalvotus testinius duomenis
ir testines tapatybes su minimaliomis būtinomis teisėmis.

## MCP darbo eigų projektavimo šablonai

### Grandinė ir kompozicija

Kaip nedidelį kompozicijos pavyzdį naudokite [kliento `reading_list`](../../../08-BestPractices/samples/python/client.py) . Jis atlieka dvi
nepriklausomas užklausas, patikrina abu rezultatus ir sukuria vieną išvestį,
kurios raktai yra kategorijos. Darbo eigai nustatytas
10 sekundžių terminas ir ji sukuria lygiai dvi antrines užduotis.

Pavyzdžiui, pakartotinai bandant idempotentiškai sukurti užklausos įrašą, neturėtų būti sukurtas antras
įrašas. Tik skaitymo užklausa yra paprastesnė, tačiau jai vis tiek reikia termino ir klaidų
apdorojimo.

Dokumentų apdorojimo grandinėje aiškiai apibrėžkite kiekvieną perėjimą:

| Etapas | Prieš kitą etapą tikrintinas kontraktas |
| --- | --- |
| Gavimas | Patvirtintas dokumento ID, ribojamas baitų skaičius ir palaikomas medijos tipas. |
| Ištraukimas | Tekstas ir ištraukimo būsena; nepavykus ištraukti, santrauka nekuriama. |
| Klasifikavimas | Reikšmė iš dokumentuoto kategorijų rinkinio ir jos kilmė. |
| Apibendrinimas | Santrauka, susieta su šaltinio ID ir turinio versija. |

Perduokite tik reikalingus laukus, o ne visą ankstesnio įrankio rezultatą. Jei reikia,
tarp iškvietimų išliekamą būseną saugokite naudodami aiškiai nurodytą nuorodą ir tikrinkite teisę
ją naudoti kiekvieną kartą. Nesitikėkite, kad ryšys prisimins ankstesnį iškvietimą.

### Skirstytuvas ir lygiagretus apdorojimas

Jei skirstytuvas pasirenka ištraukimo įrankį, naudokite leidžiamų formatų ir apdorojimo funkcijų
atitikmenų sąrašą. Nepalaikomus formatus atmeskite, užuot dinamiškai importavę kodą ar
kūrę įrankio pavadinimą iš savavališkos įvesties. Paskirties vietoje dar kartą patikrinkite teises:
nukreipimas teisių neperduoda.

Lygiagrečiai vykdykite tik nepriklausomus darbus. Pavyzdžio `TaskGroup` atšaukia kitos šakos
darbą, kai būtina šaka nepavyksta, ir nepraneša apie sėkmę, kol abi
šakos nebaigtos. Kai užduočių skaičius priklauso nuo įvesties dydžio, naudokite ribotą eilę ir vykdytojų skaičių,
užuot kiekvienam dokumentui kūrę po užduotį. Apibrėžkite, ar daliniai rezultatai
leidžiami, ir aiškiai juos pažymėkite.

### Atkūrimas po klaidų ir saugūs pakartotiniai bandymai

Tik skaitymo priklausomybės užklausas kartokite tik esant dokumentuotoms laikinoms klaidoms; nustatykite
ribotą bandymų skaičių, bendrą terminą, didėjančias ir atsitiktinai keičiamas delsas bei laikykitės taikomų
`Retry-After` nurodymų. Nekartokite bandymų įvykus validavimo ar teisių klaidoms.
Nurodykite patvirtintų atsarginių duomenų šaltinį ir aktualumą, užuot tyliai
pakeitę juos kitokią semantiką turinčiais duomenimis.

Rašymo operacijos skirtasis laikas arba atšaukimas neįrodo, kad veiksmas nebuvo
įvykdytas. Išlaikykite tą patį pastovų operacijos raktą, susiekite jį su iškvietėju, įrankio versija
ir poveikį apibrėžiančiais įvesties duomenimis, o prieš kitą bandymą sutikrinkite būseną su patikimu šaltiniu.
MRTR tęsiniai taip pat neužtikrina šalutinių poveikių idempotentiškumo.
Užtikrinkite tęsinio vientisumą ir serverio pusėje taikykite vienkartinį naudojimą arba
dubliavimosi šalinimą, kai to reikia programai.

## Papildoma įrankių projektavimo pamoka

[Kurkite įrankius, kuriuos modelis galėtų pasirinkti, o klientas – patikėti](./tool-design/README.md)
išsamiau nagrinėja struktūruotus rezultatus, JSON Schema 2020-12 ribas, išvesties schemos
pažeidimus, įrankių pavadinimų taisykles, pastovią `tools/list` tvarką ir peržiūrėtų
apibrėžčių versijų fiksavimą, kad pakeistas aprašas būtų atmestas prieš naudojimą. Jos testai vykdomi
neprisijungus prie tinklo, naudojant tame pačiame procese veikiantį klientą:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Papildoma patikimumo pamoka

[Saugūs pakartotiniai MCP įrankių bandymai: patikimumo pagalbinio komponento šablonas][sidecar] apima
šešis deterministinius klaidų injekcijos testus, tikrinančius prarastus atsakymus,
atkūrimą po paleidimo iš naujo, pakeistas įvestis, neapibrėžtas pretenzijas ir lygiagretų užklausų priėmimą.

Saugyklos šakniniame kataloge paleiskite:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Šios pagalbinės priemonės naudoja tik Python ir SQLite. Tai **įprastas programos
kodas, o ne MCP protokolo galiniai taškai**. Sėkmingi jų testai parodo atkūrimo
algoritmo veikimą, bet ne atitiktį protokolui. Papildomoje pamokoje siūloma įrankio apibrėžtis
iliustruoja adapterio kontraktą; pagalbinė priemonė jos neregistruoja ir nevaliduoja.

Operacijos kontrolinis taškas rodo, ką užregistravo jūsų programa.
Pakartotinai nuskaityta patikima paskirties vietos informacija patvirtina išorinį poveikį.
Jei šių įrodymų nėra arba jie prieštaringi, sustokite, užuot spėję, kad
kartoti bandymą saugu.

## Našumo optimizavimas

### Podėlis ir išteklių ribos

Prieš naudodami podėlį, atlikite matavimus. Dokumentų pavyzdys grąžina ne daugiau kaip 20 mažų įrašų,
neturi rezultatų podėlio ir naudoja SQLite užrakto laukimo skirtąjį laiką. Šis
skirtasis laikas **nėra** bendras užklausos vykdymo terminas. Kliento darbo eigos
terminas riboja jo laukimą; atšaukimas negarantuoja, kad blokuojanti
duomenų bazės operacija iškart sustojo.

Gamybinio rezultatų podėlio rakte nurodykite autorizacijos aprėptį, normalizuotus
argumentus, schemos versiją ir atitinkamą duomenų versiją.
Pakartotinai tikrinkite teisę pasiekti podėlį, ribokite saugojimo trukmę ir po pakeitimų panaikinkite pasenusius įrašus.
Niekada nenaudokite vieno nuomininko podėlyje saugomo rezultato kitam nuomininkui.

Protokolo podėlio nuorodos yra kitoks kontraktas. Laikykitės `ttlMs` ir
`cacheScope` nurodymų aptikdami elementus, gaudami sąrašus ir išteklius; jie savaime
neleidžia savavališkų įrankių rezultatų saugoti podėlyje. Įrankių sąrašus grąžinkite deterministine tvarka.

Ribokite lygiagretumą, eilės ilgį, duomenų dydį, ryšių telkinius ir tolesnių sistemų
terminus. Tinkamoje diegimo aplinkos riboje naudokite atominį dažnio ribotuvą;
vietinis proceso skaitiklis nėra bendra kelių replikų kvota.

### Stebėsena ir apkrovos testai

Stdio `stdout` naudokite tik MCP pranešimams. Diagnostiką siųskite į `stderr`
ir struktūruotam sekimui naudokite OpenTelemetry. Neįrašykite į žurnalus žetonų, dokumentų
turinio ar neapdorotų naudotojų identifikatorių. Metrikoms žymėti vietoj užklausų ID naudokite riboto
galimų reikšmių skaičiaus žymas, pavyzdžiui, įrankio pavadinimą ir rezultatą.

Registruokite delsos pasiskirstymą (pavyzdžiui, p50, p95 ir p99), pralaidumą, klaidų
dažnį, laukimo eilėje laiką, atminties bei CPU naudojimą ir tolesnių sistemų apkrovą. Atskirkite programos
klaidas nuo perdavimo sutrikimų. Priimtinumo ribas nustatykite pagal apibrėžtą
darbo krūvį ir paslaugos tikslą, o ne pagal nepaaiškintą vidurkį.

Atlikite tikrojo perdavimo mechanizmo apkrovos testus su galiojančiomis MCP užklausomis ir tikroviškais testiniais duomenimis.
Įtraukite apšilimo, apkrovos didinimo, pastovios apkrovos ir atkūrimo laikotarpius. Patikrinkite, ar
rezultatai išlieka teisingi esant lygiagretumui, dažnio ribojimui ir įterptoms klaidoms.
Bendras HTTP testas, atliekamas su pasirinktiniu `/execute` maršrutu, nepatvirtina MCP
sąveikumo ar pajėgumo.

## Su šaltiniu susietos SDK realizacijos

Lygindami SDK registravimą ir perdavimo mechanizmo sąranką skirtingomis kalbomis, naudokite išbaigtus projektus iš [04 modulio](../04-PracticalImplementation/README.md)
:

- [Python serveris](../../../04-PracticalImplementation/samples/python/server.py)
  ir [klientas](../../../04-PracticalImplementation/samples/python/client.py).
- [TypeScript serveris](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [JavaScript serveris](../../../04-PracticalImplementation/samples/javascript/index.js).
- [C# įrankis](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  ir [pagrindinė programa](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Java programa](../04-PracticalImplementation/samples/java/containerapp/README.md).

Šie projektai turi savas priklausomybes ir tikrinimo reikalavimus.
08 modulio testai šių projektų nekompiliuoja ir nesertifikuoja. Prieš paleisdami projektą,
patikrinkite jo README, kuriame nurodyta tikslinė versija ir sąranka.

Vietinis Python pavyzdys naudoja tas pačias tikras `MCPServer`, `@server.tool()`,
`Client`ir `StdioServerParameters` API kaip ir Python projektas. Jis nepateikia pakaitinės
sąsajos `ITool` , išgalvotų įrankio atsakymų klasių ar
pasirinktinių REST galinių taškų kaip MCP SDK API.

## Pratimas

Pirmiausia naudodamiesi esamais testais atsakykite į šiuos klausimus:

1. Kas nutinka, kai nepavyksta viena iš būtinų užklausų?
2. Kodėl sėkmingas vietinis testas neįrodo, kad nuotolinis naudotojas yra autorizuotas?
3. Jei užklausos įrašo sukūrimo atsakymas prarandamas, ar saugu kurti įrašą dar kartą?

Pasitikrinkite atsakymus: darbo eiga nutrūksta su klaida; pavyzdyje naudojama fiksuota demonstracinė
tapatybė, o ne nuotolinis tapatybės patvirtinimas; rašymo operacijos baigtis nežinoma,
todėl prieš kartodami bandymą ją sutikrinkite.

Kaip pasirenkamą plėtinį papildykite dokumentų darbo eigą, kad ji priimtų TXT, PDF
ir DOCX per aiškias,
autorizuotas dokumentų nuorodas. Pirmiausia įgyvendinkite vieną formatą, tada pridėkite:

1. Schemą su ribotomis įvestimis, dokumentuotomis išvestimis ir nepalaikomo formato klaidomis.
2. Ištraukimo ir klasifikavimo vienetų testus su išgalvotais testiniais duomenimis.
3. SDK integracijos testą, tikrinantį faktinį aptikimą ir struktūruotus rezultatus.
4. Nesėkmės testą, kuris neleidžia kurti santraukos nepavykus ištraukti turinio.
5. Riboto dydžio lygiagrečią paketinio apdorojimo operaciją su aiškia dalinės nesėkmės politika.
6. Atskirą idempotentiškumo ir būsenos sutikrinimo sprendinį prieš pridedant bet kokią rašymo operaciją.

Užrašykite tikslias komandas ir gautus rezultatus. Atskirkite, ką išbandėte, nuo to,
ko neišbandėte. Vietiniai testiniai duomenys neįrodo gamybinės aplinkos
tapatybės patvirtinimo, našumo ar diegimo debesijoje veikimo.

## Santrauka

Konkrečios paskirties, ribotų galimybių įrankiai ir aiškios klaidos palengvina darbo eigų testavimą.
Programos veikimą, faktinius MCP pranešimus ir diegimo aplinkos kontrolės priemones
testuokite atskirai. Jei rašymo operacijos baigtis neaiški, prieš kartodami bandymą patikrinkite paskirties vietą.

## Papildomos nuorodos

- [MCP `2026-07-28` specifikacija][spec]
- [Versijavimas ir suderinamumas][versioning]
- [Įrankiai, schemos, rezultatai ir klaidos][tools]
- [Srautinis HTTP][http]
- [Kelių apsikeitimų užklausos][mrtr]
- [Tasks plėtinys](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Neberekomenduojamos funkcijos][deprecated]
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Microsoft Foundry kūrėjų bendruomenė](https://aka.ms/foundrydevs)

## Kas toliau

Ankstesnė tema: [Praktinis įgyvendinimas](../04-PracticalImplementation/README.md).
Pasirinktinė tema: [Saugūs pakartotiniai bandymai ir patikimumo pagalbiniai komponentai][sidecar] išsamiau nagrinėja
neaiškios rašymo operacijos baigties atvejį ir grįžta prie šios pamokos.
Kita tema: [Atvejų analizės](../09-CaseStudy/README.md).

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
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->