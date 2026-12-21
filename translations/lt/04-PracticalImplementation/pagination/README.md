# Puslapiavimas ir dideli rezultatų rinkiniai

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Vidutinis. **Numatoma trukmė:** 45–90 minučių, neįskaitant paruošimo
ir atsisiuntimų. Naudokite CPython `3.13.17` ir oficialų `mcp` SDK `2.3.0`.

Prieš pradėdami, atlikite [praktinio įgyvendinimo pamoką](../README.md) arba būkite
įpratę paleisti Python klientą ir serverį per standartinę įvestį/ir išvestį
(`stdio`). Žymeklis – serverio pateikiama žymė, skirta kitam puslapiui;
nepermatomą žymeklį klientas traktuoja kaip reikšmę, kurios turinio neinterpretuoja.

Sužinokite, kaip grąžinti riboto dydžio puslapius, perduoti nepermatomą žymeklį, išlaikyti stabilią rikiavimo tvarką
ir atmesti netinkamus žymeklius. Veikiantis
[serveris](../../../../04-PracticalImplementation/pagination/server.py) ir [klientas](../../../../04-PracticalImplementation/pagination/client.py) naudoja oficialų SDK.

## Kodėl reikia puslapiuoti?

Grąžinant visą duomenų bazę ar katalogą gali pritrūkti atminties, vėluoti pirmas
naudingas atsakymas ir būti viršytas kliento konteksto ar užklausos limitas. Gaukite ir
apdorokite po vieną riboto dydžio puslapį.

MCP palaiko žymekliais grindžiamą puslapiavimą `tools/list`, `resources/list`,
`prompts/list`, ir `resources/templates/list`. Puslapį sudaro įrašai ir,
jei yra kitas puslapis, `nextCursor`. Klientas siunčia šią tikslią reikšmę
`cursor` kitoje užklausoje. Jei reikšmės nėra arba ji yra null, `nextCursor` perėjimas baigiamas.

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

## Paleiskite visą pavyzdį

Šiame kataloge naudokite Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Klientas paleidžia atskirą procesą ir išveda visų dvylikos elementų pavadinimus JSON formatu.
Testų rinkinys apima šį katalogą, tuščio žymeklio fikstūrą, podėliavimo laboratorinį darbą
ir praktinį Python pavyzdį.
Ieškokite `"items": ["Item 001", ... "Item 012"]` ir
`"supported_versions"` su `2026-07-28`. Tikslus JSON išvedamas
vienoje eilutėje. Jei norite sustabdyti anksčiau, paspauskite Ctrl+C.

Jei „PowerShell“ blokuoja aktyvinimą, vietoj to tiesiogiai naudokite interpretatorių:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
tada `.\.venv\Scripts\python.exe client.py` ir
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` po
įdiegimo. Jei nepavyksta importuoti, patikrinkite, ar diegimo komanda sėkmingai įvykdyta
aktyvioje aplinkoje.

**„Windows“ trikčių šalinimas:** Aptikimo užklausa gali baigtis skirtuoju laiku net ir naudojant
`PYTHONUNBUFFERED=1`. Jei klientas arba testai baigia laukti
`server/discover`, patikrinkite Python ir `mcp` versijas, užfiksuokite klaidą
ir nemanykite, kad katalogas buvo pereitas.

Katalogas yra viešas, nekintamas ir sąmoningai nedidelis: jame yra dvylika išteklių,
pateikiamų keturių elementų puslapiais. Jis neparodo duomenų bazės našumo ar
prieigos teisių. Abu galiniai taškai yra vietiniai stdio procesai, o ne nuotolinės paslaugos.

## Supraskite įgyvendinimą

### Serverio iškvietimai

[server.py](../../../../04-PracticalImplementation/pagination/server.py) naudoja žemo lygio SDK `on_list_resources` iškvietimą
nes reikia aiškiai valdyti puslapiavimą. Iškvietimas yra funkcija, kurią
SDK iškviečia gavęs užklausą. Šis iškvietimas gauna puslapiavimo
parametrus ir grąžina `ListResourcesResult`. SDK prideda serverio
detales ir podėlio nuorodas: „private“ reiškia, kad rezultatas neskirtas bendram podėliui,
o nulinė galiojimo trukmė reiškia, kad jo nereikėtų pakartotinai naudoti kaip naujo rezultato.

Serveris atpažįsta tik tikslias žymes, kurias gali išduoti katalogo
versijai `v1`. Jis niekada nepaverčia savavališkos įvesties nepatikrintu sąrašo poslinkiu.
Tuščias, netinkamai suformuotas, už leistinų ribų esantis arba pasenęs žymeklis grąžina `-32602`
(`Invalid Params`), o ne tyliai iš naujo pradeda pirmą puslapį. Šis
serveris niekada neišduoda `""`, todėl čia tuščias žymeklis tiesiog reiškia žymeklį, kurio jis neišdavė
. Kitas serveris gali išduoti `""` kaip tikrą žymeklį; žr.
[Atskirkite tuščią žymeklį nuo nepateikto](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` išsprendžia tik tame pačiame kataloge esančius URI; nežinomas
elementas taip pat grąžina `-32602`.

Šių žymių tekstinė išraiška nėra kliento API. Klientai
neturi jos analizuoti, didinti ar kurti savo žymių.

### Kliento puslapių perėjimas

[client.py](../../../../04-PracticalImplementation/pagination/client.py) pasirenka dabartinę protokolo versiją ir siunčia
`server/discover` kad sužinotų, ką serveris palaiko. Pasirinkus versiją, SDK taip pat turi
iš anksto užpildytą aptikimo rezultatą. Vien šis vietinis rezultatas
neįrodo, kad serveris gavo užklausą, todėl klientas patikrina ir
naudoja tikrąjį atsakymą.

Toliau puslapiai pereinami taip:

1. Prašoma pirmo puslapio nenurodant žymeklio.
2. Apdorojami grąžinti įrašai ir nuskaitomi jų ištekliai.
3. Perduodamas `next_cursor` nepakitęs.
4. Sustojama tik tada, kai nėra kito žymeklio. Tikrinama `cursor is None`, todėl
   tuščios eilutės žymeklis leidžia tęsti perėjimą.
5. Pasikartojantis žymeklis atmetamas, kad nebūtų sukamas begalinis ciklas.

Funkcija `iter_pages(client)` iš [client.py](../../../../04-PracticalImplementation/pagination/client.py) įgyvendina 1,
3, 4 ir 5 veiksmus ir po vieną pateikia puslapius.

Šioje nedidelėje demonstracijoje, kad išvestį būtų lengva skaityti, sukaupiama dvylika elementų pavadinimų.
Dirbdami su dideliais duomenų rinkiniais, kiekvieną puslapį apdorokite arba pateikite ciklo viduje, užuot
laikę visus įrašus atmintyje. Taip pat apribokite bendrą puslapių skaičių, vykdymo laiką ir tolesnių
išteklių nuskaitymų skaičių pagal savo programos limitus.

## Atskirkite tuščią žymeklį nuo nepateikto

Užklausa be `cursor` prašo pirmo puslapio. Užklausa su
`cursor: ""` prašo to puslapio, kurį serveris nurodė tuščia eilute.
Tai skirtingos užklausos, todėl jas reikia traktuoti skirtingai.

Puslapiavimo [specifikacijoje](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
nurodyta:

- Klientai **PRIVALO** žymeklius laikyti nepermatomais žetonais.
- Tuščia eilutė yra tinkamas žymeklis, todėl **DRAUDŽIAMA** ją laikyti
  rezultatų pabaiga.
- Klientams **REKOMENDUOJAMA** trūkstamą `nextCursor` laikyti rezultatų pabaiga.
- Netinkami žymekliai **TURĖTŲ** sukelti klaidą su kodu `-32602`.
- Klientams **DRAUDŽIAMA** daryti prielaidą apie fiksuotą puslapio dydį.

Podėliavimo [specifikacijoje](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
papildomai nurodyta, kad serveriai **PRIVALO** taikyti tą patį `cacheScope` visiems konkrečios sąrašo užklausos atsakymų puslapiams
.

Praktika: Python kalba palyginkite žymeklį su `None`. `if not cursor` ir
`if cursor:` abu laiko `""` reikšme „daugiau puslapių nėra“, todėl perėjimas sustoja per anksti
ir tyliai praleidžia likusią sąrašo dalį. TypeScript kalba lyginkite su
`undefined` užuot tikrinę reikšmės tikrumą.

Puslapiavimo [testuose](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) naudojamas nedidelis
fikstūros serveris, kurio pirmojo `nextCursor` reikšmė yra `""`. Kiekvienas atvejis tikrinamas
atskirai:

| Testas | Užklausa | Ką įrodo |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Be žymeklio | Serveris grąžina pirmą puslapį, o jo `nextCursor` reikšmė yra `""`, vadinasi, yra daugiau rezultatų. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Serveris grąžina antrą puslapį, o ne pirmą. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Perėjimas siunčia užklausą be žymeklio, tada `""`, tada `page-3`, grąžina visus penkis elementus, o kiekviename puslapyje yra tas pats `ttlMs` ir `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Podėlyje esantis pirmas puslapis, tada `cursor: ""` | SDK klientas podėliavo tik puslapį be žymeklio. Užklausa su `""` vis tiek pasiekė serverį. |

Norėdami patys patikrinti testus, pakeiskite `if cursor is None` faile `iter_pages` į
`if not cursor` ir paleiskite testus. Perėjimo testas nepraeina, nes gaunamas tik pirmas
puslapis. Po to atšaukite pakeitimą.

## Pasirinkite žymeklio strategiją

| Duomenys | Tinkamas metodas | Svarbus apribojimas |
| --- | --- | --- |
| Nekintamas katalogas | Tikslios versijuotos žymės | Atmesti pasenusias versijas |
| Kintanti lentelė | Stabilus raktas ir papildomas rikiavimo kriterijus | Apibrėžti įterpimo/ir trynimo elgseną |
| Ataskaita, užfiksuota konkrečiu laiko momentu | Momentinės kopijos ID ir paskutinis raktas | Pasibaigus galiojimo laikui, pašalinti saugomas momentines kopijas |
| Privati užklausa | Apsaugoti būseną ir susieti ją su iškvietėju | Iš naujo patikrinti teises kiekviename puslapyje |

Kai eilučių rikiavimo reikšmė vienoda, papildomas rikiavimo kriterijus yra dar viena unikali reikšmė,
pavyzdžiui, elemento ID, kuri užtikrina nuoseklią jų tvarką.

Nepermatomumas nereiškia, kad duomenys užšifruoti ar jų neįmanoma atspėti. Žymeklis nėra autentifikavimo
priemonė ir nesuteikia teisės skaityti elemento. Base64 pateikia duomenis tekstu, kurį lengva
dekoduoti; tai nėra šifravimas. Vien Base64 neužtikrina nei vientisumo, nei
konfidencialumo. Jei duomenys jautrūs, susiekite žymeklio būseną su patikrintu
iškvietėju, užklausa, rikiavimo tvarka, duomenų rinkinio versija ir galiojimo pabaigos laiku. Atmeskite pakeistą arba
nebegaliojančią būseną ir nedėkite į žymeklius paslapčių.

Dirbdami su duomenų bazėmis, rikiavimą, filtravimą ir puslapių limitus taikykite duomenų šaltinyje.
Įkėlus visas eilutes ir tik tada atrinkus reikiamą dalį, atminties apkrovos problema neišsprendžiama.
Nedarykite prielaidos, kad katalogo elementų iteravimo tvarka išlieka stabili tarp puslapių užklausų.

## Patikrinkite elgseną

Protokolo [testuose](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) naudojami tikri SDK
klientai ir antriniai procesai. Tikrinama, ar:

- Visi trys puslapiai yra riboto dydžio, surikiuoti, išsamūs ir nepersidengia.
- Paskutinis puslapis neturi tęsinio žymeklio.
- Pakartotinė pirmojo puslapio užklausa duoda deterministinį rezultatą.
- Netinkami ir pasenę žymekliai sukelia klaidą, o ne sėkmę imituojantį puslapį.
- Išvardytus išteklius galima nuskaityti; nežinomų išteklių nuskaityti nepavyksta.
- Pateikiami dabartiniai rezultatų tipai ir podėlio laukai.

Puslapiavimo [testuose](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) atskirai tikrinami
nepateiktas ir tuščios eilutės žymekliai, kaip aprašyta skiltyje
[Atskirkite tuščią žymeklį nuo nepateikto](#tell-an-empty-cursor-from-an-omitted-one).
Šiame kataloge paleiskite abu failus:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Naudodami [„Inspector“ CLI sąranką](../README.md#inspector-cli-setup), paleiskite:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

„Inspector“ sąrašo komanda gali automatiškai pereiti žymeklius ir pateikti visus
dvylika elementų. Norėdami peržiūrėti atskirus keturių elementų puslapius, naudokite SDK testus.

## Tęskite mokymąsi

**Patikrinkite::** Kodėl klientas turi perduoti `nextCursor` nepakitusį? Žymeklio reikšmę nustato serveris;
sukūrus jį iš naujo arba pakeitus, galima pasirinkti
neteisingą puslapį arba gauti klaidą dėl netinkamo žymeklio.

Jūs perėjote tris riboto dydžio puslapius ir sužinojote, kad žymeklis nėra
prieigos teisių suteikimas. Grįžkite į [praktinio įgyvendinimo pamoką](../README.md), arba
tęskite [geriausios praktikos](../../08-BestPractices/README.md) ir
[atvejų analizės](../../09-CaseStudy/README.md). Jei norite išsamiau susipažinti su konteksto valdymu,
žr. pasirenkamą [konteksto inžinerijos](../../05-AdvancedTopics/mcp-contextengineering/README.md) pamoką.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->