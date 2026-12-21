# MCP serverio įgyvendinimas

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite CPython **3.13.17**, **mcp 2.3.0**, ir pasirinktinį Inspector **2.18.0**.
Bendrasis [šaltinio kodas](../../../../11-MCPServerHandsOnLabs/solution/server.py) naudoja oficialiojo SDK
aukšto lygio `MCPServer` klasę.
Skirkite 45–90 minučių, neįskaitant paruošimo. Užbaikite [04 laboratorinį darbą](../04-Database/README.md)
ir sukonfigūruokite ribotų teisių duomenų bazės prisijungimą, kad galėtumėte paleisti tikrą klientą. Neprisijungus vykdomiems protokolo testams reikia tik
vietinės aplinkos nustatymo [vietinės sąrankos](../solution/README.md#run-without-external-services).

## Mokymosi tikslai

- Sukurkite tvarkingą MCP serverį naudodami naujausią oficialų SDK.
- Integruokite ryšių telkinį ir aiškų klaidų apdorojimą.
- Sukurkite schemos introspekcijos ir užklausų vykdymo įrankius.
- Apribokite RLS kontekstą viena operacija.
- Pridėkite būsenos patikras ir stebimumą.
- Išbandykite vietoje ir prisijunkite prie suderinamos VS Code aplinkos.

## Peržiūrėkite kompozicijos šaknis

Serverio [gamykla](../../../../11-MCPServerHandsOnLabs/solution/server.py) priima `Repository`,
`Embedder`, ir patikimą `Principal`. Ji registruoja penkis įrankius nustatyta tvarka.
Gamybinis `main` sukuria šias priklausomybes per SDK gyvavimo ciklo kontekstą;
testai įterpia išorines ribas, bet vis tiek naudoja tikrąjį SDK maršrutizatorių.

Du pagrindiniai importai, nukopijuoti iš išbandyto šaltinio, yra šie:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` yra susietas su užklausa. Jame pateikiami dabartiniai protokolo metaduomenys ir MRTR
įvesties atsakymai. Tai nėra vieta, kurioje būtų saugomas naudotojo/parduotuvės pasirinkimas būsimiems
kvietimams, o jos protokolo žurnalo pranešimų pagalbinės funkcijos yra pasenusios nuo
žurnalo įrašus rašykite per Python `logging` modulį į stderr.

`dependencies` Faile [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) atveria ir uždaro asyncpg
telkinį, Entra kredencialą ir HTTP klientą. Paleidimo metu atmetami supernaudotojo ir
`BYPASSRLS` vykdymo aplinkos vaidmenys. Vadovaukitės [04 laboratoriniu darbu](../04-Database/README.md) kad įsitikintumėte,
jog vaidmuo taip pat nėra savininko vaidmuo ir turi tik numatytus leidimus.

## Prieš iškviesdami įrankius, atlikite aptikimą

Paleiskite [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), o ne pasenusią inicializavimo seką.
Jis naudoja `Client(..., mode="2026-07-28")` ir aiškiai siunčia
`client.session.send_discover("2026-07-28")` prieš `client.call_tool`.
Atsakymą jis patikrina naudodamas `types.DiscoverResult.model_validate`, priima
šį rezultatą ir patikrina, ar `client.session.protocol_version` yra `2026-07-28`.
SDK 2.3.0 versijoje fiksuotasis režimas iš anksto įkelia sintetinį aptikimą: vien
`client.session.discover()` gali grąžinti tą talpyklą, nesusisiekęs su
serveriu. Aiškiai išsiuntus užklausą patvirtinamas faktinis serverio palaikymas.

SDK kiekvienai užklausai sukuria rezervuotus metaduomenis ir serializuoja Python
snake_case laukus į protokolo pavadinimus. Sėkminguose protokolo atsakymuose yra
`resultType: "complete"`; MRTR atsakymuose yra `resultType: "input_required"`.
Nepalaikomos versijos atmetamos su `-32022`, kaip parodė protokolo testas.

Nepridėkite prisijungimo/seanso inicializavimo parinkčių. Parduotuvės ir datos argumentai
priklauso kiekvienai užklausai. Programėlė sąmoningai naudoja stdio vietinei užduočiai;
nuotoliniam Streamable HTTP reikalinga atskira
[autorizacijos riba](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Paleiskite programą

Užbaikite [sąranką](../solution/README.md) ir pirmiausia paruoškite duomenų bazę.
Iš `solution`, pateikę patikimas aplinkos reikšmes:

```powershell
.\.venv\Scripts\python.exe client.py
```

Taip serveris paleidžiamas kaip antrinis procesas, atliekamas aptikimas ir pateikiama užklausa gauti
Sietlo ataskaitą, skirtą `[2026-01-01, 2027-01-01)`. Naudojant sintetinius pradinius duomenis,
ataskaitoje pateikiama „Rain jacket“, du vienetai, pajamos `"160.00"`. Dėl klaidų
klientas pateikia klaidą, užuot išspausdinęs tuščią „sėkmingą“ rezultatą.

Kad kitas kompiuteris galėtų paleisti procesą, sukonfigūruokite jį vykdyti `server.py`
naudojant tą pačią virtualiąją aplinką. Nespausdinkite rankiniu būdu reklaminių antraščių ar diagnostinių
duomenų į stdout; stdio transportas valdo stdout. Žurnalai rašomi į stderr.

## Patikrinkite būseną ir klaidas

`health(store_id)` autorizuoja parduotuvę ir tikrina duomenų bazę naudodamas tą patį
operacijos apimtyje veikiantį kelią kaip ir duomenų įrankiai. Tai nėra viešas, neautentifikuotas
administravimo galinis punktas. `schema(store_id)` grąžina lentelių/stulpelių metaduomenis
prieinamus ribotų teisių vaidmeniui, o ne klientų įrašų turinį.

Prieš jungdami išorines paslaugas, paleiskite neprisijungus vykdomus protokolo testus:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Testai vykdo kiekvieną įrankį per oficialų SDK maršrutizatorių ir atskirai tikrina neapdorotą
stdio protokolą. Jie nepatvirtina, kad tiesioginė duomenų bazė paruošta naudoti.

## Praktikuokitės

Atsekite `sales_summary` dekoratorių, schemą, argumentų tikrinimą, pagrindinio naudotojo
patikrą, saugyklos kvietimą ir serializuotą rezultatą. Iš `solution`, paleiskite
esamą netinkamos užklausos testą:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Peržiūrėkite datų intervalo atvejį ir įsitikinkite, kad teste tikrinama, jog priklausomybės nekviečiamos.
Palyginkite įrankio klaidą su protokolo klaida dėl nepalaikomos versijos.

Pasitikrinkite, ką supratote: netinkamas datų intervalas yra įrankio klaida; nepalaikoma
protokolo versija atmetama protokolo riboje su `-32022`.

## Ko išmokote

SDK pateikia protokolo mechaniką; programos kodas pateikia apribotas
operacijas ir autorizaciją. [Ankstesnė: duomenų bazės projektavimas](../04-Database/README.md) |
[Kita: įrankių kūrimas](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->