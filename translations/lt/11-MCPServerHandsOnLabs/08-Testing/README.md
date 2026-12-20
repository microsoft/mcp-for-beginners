# Testavimas ir derinimas

Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite CPython **3.13.17**, **mcp 2.3.0**, ir pasirenkamą Inspector **2.18.0**.
Šis [testų katalogas](../../../../11-MCPServerHandsOnLabs/solution/tests) yra vykdomasis pradinis kodas, o ne pseudokodas.
Skirkite 45–90 minučių, neskaitant paruošimo. Užbaikite
[įrankių kūrimą](../06-Tools/README.md) ir
[darbą neprisijungus](../solution/README.md#run-without-external-services).
tiesioginės duomenų bazės ir teikėjo patikroms reikia pasirenkamų paslaugų iš laboratorinių darbų 04
ir 07; vis tiek galite atlikti dalį, kuriai nereikia ryšio.

## Mokymosi tikslai

- Įdiegti vienetinių ir integracinių testų rinkinius.
- Pasirinkti tinkamas įrankių/ir duomenų bazės testavimo ribas.
- Derinti protokolo, programos, duomenų bazės ir teikėjo klaidas.
- Tikrinti našumą esant tikroviškai apkrovai.
- Stebėti rezultatus naudojant praktiškai pritaikomą telemetriją.
- Automatizuoti deterministines patikras CI aplinkoje.

## Paleisti neprisijungus vykdomą testų rinkinį

Įdiegę `solution`, paleiskite `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Testo failas | Ką įrodo | Ko neįrodo |
| --- | --- | --- |
| `test_protocol.py` | Tikras oficialus klientas/serverio maršrutizavimą, visus įrankius, deterministinę sąrašo tvarką, MRTR, validavimą, uždraustas saugyklas, priklausomybių klaidas | Duomenų bazės politikos vykdymą |
| `test_stdio.py` | Tikras JSON-RPC posistemio transportas, aptikimas, `resultType`, versijos klaida, trūkstamo ištekliaus klaida, MRTR, žurnalų rašymas į stderr be protokolo žurnalo pranešimų | HTTP autorizavimą arba sąveikumą su priegloba |
| `test_database.py` | Operacijos konteksto nustatymus, parametrų susiejimą, atšaukimą/leidimo sutartį | RLS vykdymą PostgreSQL |
| `test_embeddings.py` | Tikras HTTP klientas su įterptu transportu, diegimo/užklausos turinio/auditorijos sutartį, teikėjo klaidas | Tiesioginę Foundry užklausą |
| `test_documents.py` | Dabartinius tikslinius teiginius, Python/SQL sintaksę, JSON struktūras, pirminio kodo ištraukas, vietines nuorodas | Debesijos/konfigūracijos veikimą vykdymo metu |
| `test_live_database.py` | Tikros RLS patikros ribotų teisių vaidmeniu ir telkinio pakartotinio naudojimo, kai jis sukonfigūruotas | Debesijos HA arba produkcinės aplinkos mastelį |

Testų pakaitalai įgyvendina išorines saugyklos/ir teikėjo sąsajas. Programa
neturi imitavimo režimo ar apėjimo vėliavėlės. Ryšio bandymo priemonė paleidžia tik testams skirtą
kompozicijos šakninį elementą, kuriame registruojami tie patys įrankiai ir naudojamas tikras SDK.

## Išnagrinėti kelių užklausų veikimą

Rankinis MRTR testas patikrina tarpinį `InputRequiredResult`, patvirtina
metodo/schemos formą ir pakartoja bandymą naudodamas `ElicitResult`. Taip pat išbando
neautorizuotos saugyklos atsakymą ir atmetimo bei/atšaukimo rezultatus. JSON-RPC testas
stebi tą pačią eigą tikrame stdio kanale.

Testinis klientas naudoja dabartinį režimą ir aiškiai siunčia `server/discover`,
validuoja bei priima atsakymą ir patikrina pasirinktą protokolo versiją.
Regresijos testas paleidžia pavyzdinio kliento įvesties tašką per tikrą SDK maršrutizavimą
ir reikalauja aptikimo užklausos, nors fiksuoto režimo aptikimo talpykla yra sintetinė.
Jis neinicijuoja senosios sesijos ir nenustato protokolo palaikymo vien pagal paketo
versiją.
`input_required` yra tarpinis rezultatas, o ne sėkmingai užbaigta ataskaita.

## Atskirai patikrinkite tikrą PostgreSQL

Paruoškite ir užpildykite duomenimis tam skirtą duomenų bazę, kaip aprašyta
[04 laboratoriniame darbe](../04-Database/README.md). Nustatykite `TEST_DATABASE_URL` ribotų teisių
vykdymo aplinkos prisijungimo vardą, tada paleiskite:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Testas niekada nesukuria ir neištrina duomenų bazės. Jis nelaiko supervartotojo ar
`BYPASSRLS` duomenų bazės prisijungimo duomenų tinkamais įrodymais. Jis naudoja vieno ryšio telkinį, kad
patikrintų konteksto pakartotinį naudojimą, įsitikintų, kad žinomos Sietlo ir/Redmondo sumos yra teisingos, patikrintų
atsisakymą, kai nėra konteksto, priverstinį atšaukimą ir bandymą atlikti draudžiamą įrašymą.

Jei DSN nenurodytas, pytest praleidžia tiesioginę patikrą. Likusi testų rinkinio dalis
neįrodo, kad PostgreSQL vykdė RLS. Naudokite laikiną, užpildytą duomenimis duomenų bazę, o ne
produkcijos prisijungimo duomenis.

## Derinkite pagal ribas

Pradėkite nuo `test_protocol.py` verslo elgsenai tikrinti, tada pereikite prie `test_stdio.py` serializavimo
įrėminimo. Jei kyla tiesioginio ryšio klaidų, prieš paleisdami MCP prieglobą patikrinkite duomenų bazės ryšį naudodami/ribotų teisių prisijungimo vardą. Teikėjo konfigūraciją patikrinkite
atskirai, naudodami patvirtintas priemones ir nuasmenintus žurnalus.
Nepriklausomai patikrinkite teikėjo konfigūraciją naudodami patvirtintas priemones ir nuasmenintus žurnalus.

Naudokite stabdymo taškus faile `operation`, saugyklos operacijoje ir teikėjo
adapteryje. Žurnaluokite įrankio pavadinimą, rezultatą ir trukmę, bet ne įvesties reikšmes ar prieigos žetonus.
Užtikrinkite, kad operatorius matytų stderr; niekada nepridėkite diagnostinių `print` iškvietimų į
stdio serverio stdout.

Serveris žurnalus rašo naudodamas Python `logging` modulį į stderr. MCP protokolo
žurnalo įrašymas nebepalaikomas nuo 2026-07-28, todėl pavyzdyje nenaudojama SDK
žurnalo pranešimų funkcija. Ryšio testas patikrina, kad užklausa, kurioje pateikiamas
metaduomenų `io.modelcontextprotocol/logLevel` raktas, vis tiek negauna
`notifications/message`, kad operatoriaus žurnalo eilutė atsiranda stderr ir
kad stdout lieka grynas JSON-RPC. Testas nekviečia pašalinto nuolatinio
žurnalo lygio metodo. Paleiskite testų rinkinį taip, kad įspėjimai būtų laikomi klaidomis, ir įsitikinkite,
jog programa nenaudoja pasenusios SDK pagalbinės funkcijos:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Kurti prasmingus apkrovos testus

Užlaika – tai laikas, per kurį įvykdoma užklausa. p95 užlaika yra reikšmė, už kurią mažesnė arba jai lygi
yra 95 % stebėtų užklausų užlaikų. Nuolatinės integracijos (CI)
užduotis automatiškai paleidžia patikras atlikus pakeitimus.

Naudokite sintetinius duomenis ir atskiras apkrovos tapatybes. Didinkite lygiagretumą etapais,
išlaikydami nekintamą užklausų/aktualumo korpusą. Išmatuokite p50,/p95,/p99 užlaiką, skirtųjų laiko limitų
dažnį, laukimo eilę telkinyje, duomenų bazės CPU/įvesties ir/išvesties operacijas, teikėjo ribojimą ir skirtingų saugyklų
teisingumą. Įtraukite atšaukimą, teikėjo 429/ir 5xx klaidas, šaltas talpyklas ir vieną lėtą
užklausą, kai kita saugykla aktyviai naudojama.

Nurodykite duomenų rinkinio dydį, telkinio ribas, indeksų konfigūraciją, aparatinę įrangą,/paslaugos lygį,
užklausų derinį ir stebėjimo trukmę. Greita imituojamo įrankio ciklo patikra yra maršrutizavimo
mikroetalonas, o ne produkcinės aplinkos pralaidumo ar nuomininkų izoliavimo rezultatas.

## CI sutartis

CI turėtų naudoti CPython 3.13.17, įdiegti `solution/requirements-test.txt`, ir paleisti
`python -m pytest -q` iš `solution`. Jei išėjimo kodas nelygus nuliui, užduotis turi nepavykti.
Numatytosioms patikroms nereikia tiesioginės prieigos duomenų. Integravimo prieigos duomenų
naudojimą apribokite pasirenkama apsaugota užduotimi; neatskleiskite jų nepatikimam kodui.

Konteinerių kūrimas, diegimas į debesiją ir sąveika su vartotojo sąsaja yra atskiros patikros,
o ne prielaidos, siejamos su sėkmingu vienetiniu testu.

## Išbandykite

Į testinę užklausą įtraukite netinkamą saugyklą, o į imituojamą transportą – netinkamai suformuotą teikėjo
atsakymą. Patikrinkite, ar kiekvienu atveju klaida aptinkama numatytoje riboje.
Tada pašalinkite pakeitimus ir paleiskite testą iš naujo. Užrašykite, kokių įrodymų reikėtų
norint patikrinti kiekvieną išorinę priklausomybę tikroje aplinkoje.

Pasitikrinkite, ką išmokote: sėkmingas `test_database.py` rezultatas įrodo imituotos
operacijos sutarties laikymąsi, o ne tikrą RLS vykdymą. Pačiai politikai patikrinti būtinas
konfigūruotos tiesioginės duomenų bazės testas.

## Ką išmokote

Testai patvirtina tik tas savybes, kurios tikrinamos jų vykdomose ribose.
[Ankstesnė: semantinė paieška](../07-Semantic-Search/README.md) |
[Kita: VS Code integracija](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->