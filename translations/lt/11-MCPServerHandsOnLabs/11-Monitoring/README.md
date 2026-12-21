# Stebėsena ir stebimumas

Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite CPython **3.13.17**, **mcp 2.3.0**, ir pasirenkamą Inspector **2.18.0**.
Pradėkite nuo telemetrijos, kurią jau generuoja
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) ir [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Skirkite 45–90 minučių, neįskaitant parengimo ir išteklių parūpinimo. Užbaikite
[testavimą](../08-Testing/README.md); pasirenkamam debesijos pratimui taip pat reikia
patvirtinto Azure Monitor ištekliaus ir atskirai sukonfigūruoto eksportuotojo.

## Mokymosi tikslai

- Suplanuoti integraciją su Application Insights.
- Sukurti struktūrizuotus, privatumą užtikrinančius žurnalus.
- Rinkti prasmingą našumo metriką.
- Sukonfigūruoti pritaikomus įspėjimus.
- Kurti operacines ataskaitų sritis.
- Parengti incidentų trikčių šalinimo instrukcijas.

## Stebėkite įgyvendintą vietinį kelią

Įrankio operacijos apvalkalas matuoja praėjusį laiką naudodamas monotonišką laikrodį ir
į stderr įrašo pastovų įrankio pavadinimą bei trukmę. Tikėtinos klaidos žurnale nurodomas klaidos
tipas; duomenų bazės/tiekėjų adapteriai iš įrankiui skirtos klaidos pašalina privačią atsakymo informaciją. Procesas niekada nerašo diagnostikos į MCP stdout
kanalą.
Šis

`tool_finished` reiškia, kad operacija baigėsi, **o ne** kad ji pavyko. Susiekite
su `tool_failed` ir įrankio rezultatu; nenaudokite užbaigtų įvykių skaičiaus
kaip sėkmės metrikos. Gamybinis eksportuotojas turėtų įrašyti aiškią, ribotą
baigties žymą ir užklausos koreliacijos informaciją viename įvykyje/sekimo intervale.

Ataskaitų įrankis taip pat į stderr įrašo nuasmenintą eilučių skaičių (`sales_summary row_count=N`)
naudodamas tą patį operatoriaus žurnalų registratorių. Jis nesiunčia protokolo žurnalo
pranešimų, nes MCP žurnalų registravimo galimybė pasenusi nuo 2026-07-28.
Užklausa, kurioje pateikiamas `io.modelcontextprotocol/logLevel` metaduomenų raktas
vis tiek nieko negauna, ir niekas nepakeičia operatoriaus žurnalų registravimo ar nesukuria
nuolatinės žurnalų registravimo būsenos.

Paleiskite laidinio protokolo testą ir stebėkite tokį elgesį. Jis fiksuoja serverio stderr
ir tikrina, ar stdout perduoda tik JSON-RPC:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Tai operaciniai signalai, o ne patikima ilgalaikė audito įvykių saugykla ar
nepriklausomas įgaliojimų patvirtinimas. Niekada neįtraukite į telemetriją SQL reikšmių, neapdorotų užklausų tekstų,
vektorių, prieigos raktų, DSN, klientų duomenų ar jautrių įrankių rezultatų.

## Pridėkite Application Insights kaip atskirą praktinę užduotį

Eksportuotojas **siunčia** telemetriją iš programos į stebimumo paslaugą.
Šiai pasirenkamai užduočiai naudojama Azure paslauga yra Application Insights.
Histograma **sugrupuoja matavimus į intervalus ir padeda parodyti jų pasiskirstymą.** Patvirtintoje Azure aplinkoje vadovaukitės naujausiomis

rekomendacijomis, skirtomis Azure Monitor OpenTelemetry Python
[Pasirinkite ir užfiksuokite suderinamą Azure Monitor distribuciją atskirame, peržiūrėtame](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
priklausomybių pakeitime, tada vieną kartą ją sukonfigūruokite proceso paleidimo metu. Ši vietinė programa
neįdiegia debesijos eksportuotojo ir neapsimeta, kad išsiuntė telemetriją.
Nustatykite patvirtintą Application Insights išteklių ir duomenų saugojimo

1. prieigos/politiką. Eksportuotojo konfigūraciją pateikite per apsaugotus proceso nustatymus.
   Instrumentuokite įrankio iškvietimą
1. ir užbaigimą, jungčių telkinio užklausą, SQL vykdymą ir tiekėjo/iškvietimus, naudodami pagrindinius ir
   vidinius sekimo intervalus. Neįrašykite duomenų bazės sakinių ar užklausų/turinių, kuriuose yra jautrių reikšmių.
   Vietinius baigties
1. ir trukmės įvykius paverskite skaitikliais ir histogramomis su ribotomis/įrankio
   būsenos žymomis. Į metrikų žymas neįtraukite saugyklų/klientų/ir produktų ID./Patikrinkite konteksto perdavimą lygiagrečiose užklausose ir jas atšaukiant; joks naudotojo
1. arba nuomininko kontekstas neturėtų likti susietas su pakartotinai naudojama jungtimi
   ar užduotimi./Sugeneruokite sintetinius sėkmės, uždraustos saugyklos, skirtojo laiko pabaigos ir tiekėjo klaidos atvejus.
1. Patikrinkite įvykių gavimą, duomenų slėpimą, ėminių ėmimą ir išsiuntimo
   išjungiant procesą veikimą./Šiai užduočiai reikia įdiegti ir sukonfigūruoti eksportuotoją bei patvirtinti,

kad Application Insights gauna įvykius. Vadovaukitės įdiegto
SDK
eksportuotojo dabartinėmis API, o ne kopijuokite spėjamą instrumentavimo kodą./Pasirinkite metriką, padedančią atsakyti į operacinius klausimus

## Klausimas

| Signalas | Ką patikrinti prieš įjungiant įspėjimą | Ar naudotojai gauna ataskaitas? |
| --- | --- | --- |
| Iškvietimai pagal įrankį | baigtį ir klaidų santykį/Mažiausias užklausų skaičius ir trūkstama telemetrija | Ar duomenų bazė perkrauta? |
| Laukimo prie jungčių telkinio trukmė ir komandų vykdymo trukmė | Replikų skaičius, maksimalus jungčių telkinio dydis ir DB jungčių limitas | Ar paieška lėtėja? |
| Tiekėjo delsa | 429 atsakymai ir užklausų vykdymo trukmė/Kvota, vektorių korpuso dydis ir indekso planas | Ar bandoma patikrinti apsaugos ribas? |
| Uždraustos saugyklos | prieigos raktų/ir kilmės įvykiai/Koreliacija ir klaidingai teigiami rezultatai neatskleidžiant paslapčių | Ar dėl leidimo pablogėjo veikimas? |
| Delsos | ir klaidų palyginimas pagal peržiūrą/Panašus užklausų derinys, laikotarpis ir imties dydis | Ataskaitų srityje turėtų būti rodomas užklausų skaičius, klaidos, delsos procentiliai, duomenų bazės |

laukimo trukmė, tiekėjo užklausų ribojimas ir įdiegtos versijos peržiūra. Atskirti nulinį aktyvumą
nuo trūkstamos telemetrijos. Naudokite išmatuotas bazines reikšmes ir paslaugos lygio tikslus,
o ne išgalvotus procentinius
delsos slenksčius, nukopijuotus iš pavyzdžio./Parenkite pritaikomą veiksmų instrukciją

## Kiekvienam įspėjimui nurodykite paveiktą paslaugą, rimtumą, atsakingą asmenį, trikčių diagnostikos užklausą,

saugų švelninimo veiksmą, eskalavimo kelią ir atkūrimo patvirtinimo būdą.
Jei įrankio klaidų padaugėja, palyginkite įrankių baigtis su jungčių telkinio

ir tiekėjo klaidomis./Jei atsakymai lėti, atskirkite jungčių telkinio užklausos, duomenų bazės, įterpinių generavimo
ir pagrindinio kompiuterio
šliuzo trukmę. Kilus izoliavimo problemų, apribokite prieigą naudodami/patvirtintą procesą ir išsaugokite nuasmenintus įrodymus; niekada neišjunkite RLS, kad atkurtumėte
paslaugos pasiekiamumą.
Eksportuotojo klaida neturi būti tyliai laikoma sveiku neveiklumu. Stebėkite

eksporto
išsiuntimo klaidas atskirai ir apibrėžkite ribotą buferizavimo/praleidimo politiką./Audito ir stebėsenos kredencialams turi būti suteiktos tik mažiausios būtinos teisės ir nustatytas ribotas saugojimo laikas.
Praktinė užduotis

## Užfiksuokite vietinę sėkmingą ataskaitą, uždraustą saugyklą ir priklausomybės klaidą

neįrašydami privačių argumentų. Pagal šių įvykių laukus parenkite ataskaitų sritį ir įspėjimo taisyklę.
Atlikdami debesijos užduotį, stebėkite tuos pačius sintetinius atvejus
numatytame ištekliuje.
Pasitikrinkite, ką išmokote:

apima ir sėkmingas, ir nesėkmingas `tool_finished` operacijas. Vien to nepakanka sėkmės skaitikliui sudaryti.
Ką išmokote

## Telemetrija naudinga, kai išsaugo užklausų ribas, privatumą ir baigties

prasmę.
Ankstesnė: diegimas [Kita: geroji praktika](../10-Deployment/README.md) |
[Kita: geroji praktika](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->