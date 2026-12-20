# 3 laboratorinis darbas: sukurkite ir derinkite orų serverį

Paskelbkite tipizuotą orų įrankį, išteklių ir raginimą naudodami MCP SDK **2.3.0**,
tada išnagrinėkite jų veikimą per stdio ir Streamable HTTP.
Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Lygis:** Vidutinis. **Trukmė:** 45–90 minučių, neįskaitant sąrankos, atsisiuntimų,
ir debesijos išteklių parengimo.

## Mokymosi tikslai

- Apibrėžti įvesties apribojimus ir struktūrizuotus įrankių rezultatus.
- Atskirti įrankio vykdymo klaidas nuo JSON-RPC protokolo klaidų.
- Kartu su įrankiu pateikti išteklių ir raginimą.
- Derinti dabartinio protokolo serverį nenaudojant pasenusio rankos paspaudimo.
- Prisijungti prie suderinamo darbalaukio pagrindinio įrenginio nedarant prielaidos, kad sugeneruoti Toolkit failai yra.

## Būtinos žinios

Atlikite [2 laboratorinį darbą](../lab2/README.md). Naudokite CPython **3.13.17**, pasirinktinai
debugpy **1.8.22**, ir pasirinktinai Inspector **2.18.0** su Node.js **26.14.0 LTS**.
Visos diegimo/ir vykdymo komandos pateiktos [orų pavyzdžio faile README](code/weather_mcp/README.md).

## Išnagrinėkite serverį

MCP **įrankis** vykdo operaciją, **išteklius** pateikia duomenis, identifikuojamus pagal
URI, o **raginimas** yra daugkartinio naudojimo pranešimo šablonas. Schema aprašo
laukus ir apribojimus, kuriuos klientas gali peržiūrėti prieš iškviesdamas įrankį.

Atidarykite [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` yra aukšto lygio serverio klasė SDK 2.x versijoje; ji pakeičia 1.x versijos
`FastMCP` pavadinimą. Funkcija `get_weather` priima nenušalinamą tuščių reikšmių ir ilgio apribojimų neatitinkančią
vietovę ir grąžina Pydantic `Weather` modelį. SDK sugeneruoja ir įvesties
ir išvesties schemas bei pateikia `structuredContent`.

Įrankis grąžina deterministinius mokomuosius duomenis, o ne atsitiktinę orų prognozę.
Jo `source` lauke nurodoma, kad rezultatas nėra tiesioginiai orų duomenys. Tuščios arba vien iš tarpų sudarytos
vietovių reikšmės sukelia klaidas; klaida negrąžinama kaip sėkmingas tekstas.

Išteklius `weather://guide` aprašo šį apribojimą. Raginimas prašo modelio apie jį pranešti. Naudodami Inspector išvardykite ir iškvieskite visų trijų tipų galimybes; nepainiokite raginimo šablono su nurodymu automatiškai vykdyti `weather_report`
įrankį.
Nepainiokite raginimo šablono su nurodymu automatiškai vykdyti įrankį.
automatiškai.

## Paleiskite ir prisijunkite

Vadovaukitės [pavyzdžio sąrankos instrukcijomis](code/weather_mcp/README.md#install-and-run).
Įvesties taškas palaiko `stdio`, `http`, taip pat `streamable-http` pseudonimą.
HTTP klausosi adresu `http://127.0.0.1:3001/mcp`, su aiškiomis Host/ir Origin patikromis,
JSON atsakymais ir būsenos nesaugančiomis užklausomis.

Dabartinio protokolo Toolkit Agent Builder aplinkoje pridėkite šį galinį punktą kaip pasirinktinį
Streamable HTTP MCP serverį ir pasirinkite pasiekiamą modelio diegimą. Paklauskite:
`What does the Seattle weather fixture say, and is it a live forecast?`
Patikrinkite, ar atsakyme nurodoma, kad duomenys yra sintetiniai.

Jei neturite patvirtinto diegimo, praleiskite Agent Builder ir naudokite
Inspector arba toliau pateiktus automatinius testus. Pavyzdyje nėra
automatinio Agent Builder paleidimo profilio.

## Derinkite ir patikrinkite

Naudokite [Inspector šaltinio sąrankos ir CLI komandas](../inspector/README.md).
Aptikite serverį, išvardykite įrankius/ir išteklius/bei raginimus, iškvieskite `get_weather`, perskaitykite
`weather://guide`ir gaukite `weather_report` nurodydami vietovės argumentą.
Peržiūrėkite struktūrizuotą įrankio turinį ir galimas podėlio užuominas. Inspector
CLI gali praleisti perdavimo apvalkalą, kuriame yra `resultType: "complete"`.
Seattle atveju tikėkitės `temperature_c` 21, `condition` `Sunny`ir `source`
kuri nurodo, kad rezultatas yra mokomasis pavyzdys. Tos pačios reikšmės nėra
jokio miesto orų prognozė.

Pavyzdžio [derinimo instrukcijose](code/weather_mcp/README.md#debug-and-test)
nurodoma paleisti debugpy tik per loopback sąsają. Nustatykite lūžio tašką faile `get_weather`, prijunkite
VS Code ir iškvieskite jį iš kliento. Derintuvo proceso paleidimas neįrodo, kad
vizualioji aplinka prisijungė.

Modulio šakninio katalogo tikrinimo aplinkoje paleiskite:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Tai tikri SDK maršrutai, o ne vien Python funkcijos iškvietimai. Testai tikrina
dabartinius metaduomenis ir maršrutizavimo antraštes, išteklius/ir raginimus, netinkamas įvestis,
trūkstamo ištekliaus klaidą `-32602`, taip pat nepriklausomas HTTP užklausas be
inicializavimo ar seanso ID.

## Tikrinimas ir trikčių šalinimas

Kam pateikti ir įrankį, ir išteklių? Įrankis grąžina struktūrizuotą
vietovės stebėjimo rezultatą, o išteklius paaiškina, kaip jį interpretuoti. Raginimas
yra šablonas ir pats įrankio neiškviečia. Tuščia vietovės reikšmė yra
klaida, o ne orų prognozė.

Jei HTTP prievadas užimtas arba Inspector nepavyksta prisijungti, sustabdykite kitą klausytoją
ir patikrinkite URL bei transportą, nurodytus
[pavyzdžio trikčių šalinimo instrukcijose](code/weather_mcp/README.md#troubleshooting).

Išbandėte visų trijų tipų galimybes ir jų apribojimus. Grįžkite į
[ankstesnę pamoką: 2 laboratorinis darbas](../lab2/README.md)arba pereikite prie
[4 laboratorinis darbas: automatizuokite kūrimo darbo eigą](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->