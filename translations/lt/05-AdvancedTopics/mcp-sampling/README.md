# Tiesiogiai iškvieskite modelį

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Naudokite Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, ir
`azure-identity` **1.27.1**, nurodytas faile [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5 etapas · pažengusiesiems · numatoma trukmė 60–120 min.**, neįskaitant sąrankos, atsisiuntimų,
ir debesijos išteklių parengimo. Užbaikite [09 modulį](../../09-CaseStudy/README.md)
ir paruoškite [vietinę testavimo aplinką](../README.md#run-and-validate).
Modelio teikėjas suteikia paslaugą, kuri generuoja modelio atsakymus.
Responses API yra teikėjo sąsaja, naudojama generavimui užklausti.

## Mokymosi tikslai

- Parinkti generavimo parametrus duomenims išgauti, paaiškinti ir idėjoms generuoti.
- Apriboti įvesties dydį, išvesties dydį, delsą ir išlaidas.
- Tiesiogiai integruotis su teikėju, o ne naudoti nebenaudojamą MCP Sampling.
- Atskirkite atkuriamumo tikslus nuo garantijų, kurių modelio paslauga nesuteikia.
- Žmogaus patvirtinimą ir teikėjo kredencialus laikykite atskirai nuo nepatikimos modelio įvesties.

## Architektūra

Šis [generavimo serveris](../../../../05-AdvancedTopics/samples/generation_server.py) pateikia `generate`
įrankį per oficialų MCP SDK. Jis iškviečia sukonfigūruotą Microsoft Foundry
modelio diegimą per su OpenAI suderinamą Responses API. MCP perduoda
įrankio užklausą ir rezultatą; jis nepasirenka ir nepaleidžia modelio.

| Užduotis | Samprotavimo pastangų lygis | Didžiausias išvesties žetonų skaičius |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Tai programos išankstiniai nustatymai, o ne MCP laukai ar visuotinai palaikomi modelio
parametrai. Šiame pavyzdyje per Responses API naudojamas GPT-5 samprotavimo pastangų lygis;
pasirinkite diegimą, palaikantį abu parametrus. Didesnės pastangos gali padidinti delsą ir
samprotavimo žetonų naudojimą. Nustatyta `max_output_tokens` riba apima samprotavimo ir
matomą išvestį, todėl atsakymas gali būti neišsamus, jei biudžetas per mažas.
Nepalaikomi parametrai turi sukelti aiškiai matomą klaidą; nebandykite tyliai pakartoti užklausos su kitu
modeliu ar pašalinti apribojimų.

Samprotavimo pastangų lygis valdo, kiek modelis samprotauja; tai nėra atsitiktinumo
valdymo priemonė ir **negarantuoja deterministinės išvesties**. Teikėjo versijos
pokyčiai, infrastruktūra ir nedeterministinės operacijos gali pakeisti atsakymus.
Jei įmanoma, nurodykite konkrečią diegimo versiją, registruokite vertinimo įvestis ir teikėjo
identifikatorius, o kokybę lyginkite pagal metrikas, užuot žadėję tikslų atkūrimą
baitas į baitą.

## Paleidimas su jūsų diegimu

Sukonfigūruoto modelio iškvietimas gali kainuoti; naudokite įgaliotą diegimą
ir nustatykite biudžetą.

Iš `05-AdvancedTopics`, įdiekite nurodytas priklausomybes, prisijunkite naudodami
`az login`, tada nustatykite galinį tašką ir **tikrąjį diegimo pavadinimą**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Galinis taškas turi naudoti HTTPS ir baigtis `/openai/v1/`. `DefaultAzureCredential`
gauna prieigos raktą Foundry paslaugai; įrankio argumentuose nenurodomas nei API raktas, nei naudotojo prieigos raktas.
Suteikite tik būtiną modelio iškvietimo vaidmenį.
Paleiskite šį stdio procesą iš MCP pagrindinės programos arba sukonfigūruokite pagrindinę programą, kad ji jį paleistų.
Nesiųskite laisvos formos užklausų, kuriose yra kredencialų ar asmens duomenų.

Serveris patikrina įvesties ilgį ir užduoties reikšmę, persiunčia aiškiai nurodytą
diegimą ir apribotą išankstinį nustatymą, o neišsamius arba tuščius teikėjo
atsakymus atmeta. Teikėjo klaidos pateikiamos kaip MCP įrankio klaidos, o ne išgalvotas
atsakymas. Prieš įtraukdami automatinius pakartotinius bandymus į
mokamą operaciją, peržiūrėkite klaidų tvarkymo ir pakartojimo politiką.

## Testavimas be prieigos prie debesijos

```powershell
python -m pytest tests\test_providers.py -q
```

Testuose naudojamas imitacinis teikėjas ir tikrinami tikrieji SDK užklausos parametrai,
neišsamių atsakymų tvarkymas ir klaidų perdavimas. Juose netikrinamas gyvas
Foundry generavimas, kuriam reikia sukonfigūruoto diegimo ir kredencialų.
Imitaciniai testai nepatvirtina regioninio pasiekiamumo, modelio palaikymo ar
veikiančios autorizacijos.

## Žmogaus kontrolė

Generavimo nustatymai nėra sutikimas, o modelio iškvietimas nėra nemokamas. Atskirkite tris
aspektus:

| Aspektas | Kur tai aptariama |
| --- | --- |
| **Kaina**: apribokite žetonų skaičių, delsą, lygiagretumą ir išlaidas teikėjui | [Mastelio keitimas: teikėjo išlaidų ribos](../mcp-scaling/README.md) ir pirmiau pateikti išankstiniai nustatymai |
| **Sutikimas**: prieš siunčiant pranešimus, leidžiant pinigus ar keičiant duomenis, gaukite patvirtinimą | [Saugumo praktika: įvertinkite įrankio užklausą](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Trūkstama įvestis**: serveriui reikia iš naudotojo gauti neskelbtiną informaciją | [3.18 kelių etapų užklausos](../../03-GettingStarted/18-multi-round-trip/README.md) |

3.18 naudokite tik trūkstamai įvesčiai surinkti. Serveris grąžina
`resultType: "input_required"` su duomenų pateikimo užklausa, o klientas
pakartoja pradinį iškvietimą su naudotojo atsakymu. Šis atsakymas yra įvestis, o ne
leidimas leisti pinigus; tai taip pat nėra MCP Sampling: šioje pamokoje iškviečiamas
pats modelio teikėjas.
Veiklos žurnalams naudokite stderr arba OpenTelemetry; jei palaikote protokolo
žurnalavimą, laikykitės skambinančiojo kiekvienai užklausai nustatyto
`io.modelcontextprotocol/logLevel` ir be jo nerašykite protokolo žurnalo įrašų.

## Praktinė užduotis

Pridėkite išbandytą apibendrinimo išankstinį nustatymą su mažesniu išvesties biudžetu. Įvertinkite
jį naudodami tas pačias įvestis kaip ir `explain`, išmatuokite delsą ir atsakymų kokybę, o
diegimo versiją užregistruokite. Paaiškinkite, kodėl pakeitus samprotavimo pastangų lygį negarantuojamas
nei teisingumas, nei deterministiškumas.

## Pastaba apie senąją versiją

MCP Sampling nebenaudojamas nuo `2026-07-28`; naujos realizacijos turėtų tiesiogiai iškviesti
teikėjo API. Palaikant suderinamumą, atrankos užklausoms
naudokite MRTR, o ne neinicijuotus `sampling/createMessage` iškvietimus. Į pavyzdį neįtraukite
atrankos galimybės.

## Patikrinimas ir apibendrinimas

Ar nustačius samprotavimo pastangų lygį `none` garantuojama, kad atsakymas kaskart bus toks pats?
Ne. Diegimas ir teikėjas vis tiek gali pateikti skirtingus atsakymus. MCP perduoda
įrankio užklausą; sukonfigūruotas teikėjas generuoja atsakymą ir turi užtikrinti
savo prieigos bei išlaidų kontrolę.

## Nuorodos

- [Nebenaudojamos funkcijos](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Su Foundry suderinamas OpenAI galinis taškas](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Kas toliau

**Ankstesnė tema:** [maršrutizavimas](../mcp-routing/README.md) ·
**Kita tema:** [mastelio keitimas](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->