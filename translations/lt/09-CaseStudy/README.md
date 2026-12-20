# MCP praktikoje: realių atvejų analizės

[![MCP praktikoje: realių atvejų analizės](../../../translated_images/lt/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Spustelėkite aukščiau esantį vaizdą, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

Modelio konteksto protokolas (MCP) keičia tai, kaip DI programos sąveikauja su duomenimis, įrankiais ir paslaugomis. Šiame skyriuje pateikiamos realių atvejų analizės, parodančios praktinį MCP taikymą įvairiuose įmonių scenarijuose.

## Apžvalga

Šiame skyriuje pateikiami konkretūs MCP diegimo pavyzdžiai ir parodoma, kaip organizacijos pasitelkia šį protokolą sudėtingoms verslo problemoms spręsti. Išnagrinėję šias atvejų analizes, geriau suprasite MCP universalumą, mastelio keitimo galimybes ir praktinę naudą realiomis sąlygomis.

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Išoriniai serveriai gali palaikyti kitą versiją, todėl prieš prisijungdami patikrinkite
suderinamumą. Vietinės dokumentacijos pavyzdys palaiko tikslinę versiją.

## Kaip nagrinėti atvejus

Baigę [8 modulį](../08-BestPractices/README.md), pradėkite nuo
[dokumentacijos atvejo](./docs-mcp/README.md): jo neprisijungus atliekamam pratimui reikia „Python“,
bet nereikia debesijos paskyros. Tada pasirinkite jus dominantį atvejį. Kiti atvejai
daugiausia skirti architektūros sprendimams nagrinėti; jų pasirenkamoms realiojo laiko eigoms reikia
išorinių paslaugų, už kurias gali būti taikomi mokesčiai.

| Atvejis | Ko išmoksite | Sudėtingumas ir trukmė |
|---|---|---|
| [Dokumentacijos paieška](./docs-mcp/README.md) | Paleiskite vietinį klientą ir palyginkite neprisijungus gautus rezultatus su tiesiogine dokumentacija. | Vidutinis, 45–90 min. |
| [Kelionių agentai](./travelagentsample.md) | Stebėkite užklausą, keliaujančią per programą ir MCP įrankius. | Vidutinis, 20–40 min. |
| [Azure DevOps ir „YouTube“](./UpdateADOItemsFromYT.md) | Suprojektuokite patvirtintą atnaujinimą, patikrinę protokolo versiją. | Vidutinis, 20–40 min. |
| [API valdymas](./apimsample.md) | Pateikite REST operaciją kaip įrankį ir apsvarstykite prieigos kontrolę. | Vidutinis, 20–40 min. |
| [Skelbimas socialiniuose tinkluose](./publora-social-publishing.md) | Suprojektuokite įrankio, keičiančio išorinius duomenis, apsaugos priemones. | Vidutinis, 20–40 min. |
| [„GitHub“ MCP katalogas](#7-github-mcp-registry--accelerating-agentic-integration) | Prieš pasitikėdami integracija, ją įvertinkite. | Vidutinis, 20–40 min. |

Į trukmės įverčius neįtrauktas diegimas, atsisiuntimai, paskyros nustatymas ir debesijos
išteklių parengimas. Rodyklė skirta navigacijai, o ne papildomai nustatytos trukmės pamokai.
Prieš pradėdami atlikite pagrindinius serverio ir kliento pratimus iš
[3 modulio](../03-GettingStarted/README.md) ir pakartokite
[saugumo temas](../02-Security/README.md). MCP *pagrindinė programa* yra programa, kuri
naudoja MCP klientą ryšiui su serveriu; *įrankis* yra operacija, kurią
pateikia serveris. Priminti padės [pagrindinės sąvokos](../01-CoreConcepts/README.md) .

## Pagrindiniai mokymosi tikslai

Nagrinėdami šias atvejų analizes, jūs:

- Suprasite, kaip MCP galima taikyti konkrečioms verslo problemoms spręsti
- Sužinosite apie įvairius integravimo šablonus ir architektūrinius metodus
- Atpažinsite geriausią MCP diegimo praktiką įmonių aplinkoje
- Suprasite iššūkius ir sprendimus, su kuriais susiduriama diegiant MCP realiomis sąlygomis
- Nustatysite galimybes panašius šablonus pritaikyti savo projektuose

## Atrinktos atvejų analizės

### 1. [„Azure AI“ kelionių agentai – pavyzdinis įgyvendinimas](./travelagentsample.md)

Stebėkite kelionės užklausą, keliaujančią per programos orkestratorių ir atskirai
talpinamus MCP įrankius. Orkestratorius koordinuoja agentų darbą; MCP apibrėžia
kliento ir serverio sąveikos su įrankiais ribą.

### 2. [„Azure DevOps“ elementų atnaujinimas pagal „YouTube“ duomenis](./UpdateADOItemsFromYT.md)

Suplanuokite „Azure DevOps“ darbo elemento atnaujinimą pagal „YouTube“ peržiūrų
skaičių. Prieš atlikdami bet kokį įrašymą peržiūrėkite šaltinį, skaičių, laiko žymą ir elemento versiją.

### 3. [Dokumentacijos paieška realiuoju laiku naudojant MCP](./docs-mcp/README.md)

Paleiskite „Python“ klientą su vietiniu kuruojamu dokumentacijos serveriu. Pasirinktinai
palyginkite rezultatą su tiesiogine „Microsoft Learn“ paieška, naudodami aiškiai nurodytą
senųjų versijų suderinamumą.

### 4. [Interaktyvus mokymosi plano generatorius su MCP](./docs-mcp/README.md)

Tame pačiame dokumentacijos atvejyje įveskite temą ir trukmę, kad pagal paieškos rezultatus
sudarytumėte savaitinius skyrius. Tai nėra LLM sugeneruotas atsakymas ar
patikrinta sertifikavimo programa.

### 5. [Dokumentacija redaktoriuje naudojant MCP serverį „VS Code“](./docs-mcp/README.md)

Tame pačiame dokumentacijos atvejyje pateikiama pasirenkama „VS Code“ instrukcija. Sukonfigūruokite
nuotolinį serverį, pateikite tik skaitymo paieškos užklausą ir patikrinkite jos šaltinius.

### 6. [APIM MCP serverio sukūrimas](./apimsample.md)

Pasirinkite API operaciją, kurią pateiksite kaip įrankį, ir apsvarstykite prieigos kontrolę.
Pasirenkamoje instrukcijoje naudojama „Azure API Management“ (APIM), už kurios naudojimą gali būti taikomi mokesčiai.

### 7. [„GitHub“ MCP registras – spartesnis agentų integravimas](https://github.com/mcp)

„GitHub“ MCP katalogas padeda rasti serverių integracijas.

#### Apžvalga
Serveriai jungia programas su išoriniais įrankiais ir duomenimis. Katalogas gali padėti
rasti galimus variantus, bet negarantuoja jų saugumo ar suderinamumo.

#### Problemos aprašymas
Serveriai skiriasi leidėju, leidimais, kokybe ir palaikoma protokolo versija.
Nežinomą integraciją reikia patikrinti prieš prie jos prisijungiant.

#### Sprendimo architektūra
Peržiūrėkite įrašą, leidėjo šaltinį ir sąrankos instrukcijas. Prieš prisijungdami patikrinkite
prašomus leidimus ir suderinamumą su savo klientu.

#### Galima nauda
Įrašuose gali būti lengviau rasti konfigūracijos informaciją. Jie yra pradiniai
vertinimo taškai, o ne rekomendacijos.

#### Strateginė vertė
Užsirašykite peržiūrėtą versiją ir leidimus, kad kitas asmuo galėtų
pakartoti vertinimą.

#### Išbandykite: įvertinkite įrašą

Atidarykite [„GitHub“ MCP katalogą](https://github.com/mcp), pasirinkite vieną įrašą,
ir užsirašykite jo leidėją, šaltinio saugyklą, prašomus leidimus ir
dokumentuotą protokolo versiją. Šiam pratimui jo nediekite. Jei kurios nors
iš šių detalių trūksta, pažymėkite ją kaip nežinomą ir peržiūrėkite leidėjo
dokumentaciją prieš prisijungdami. Katalogo įrašas padeda rasti serverį, bet
neįrodo, kad serveris yra saugus ar palaiko konkrečią protokolo versiją.

### 8. [Skelbimas socialiniuose tinkluose naudojant agentą](./publora-social-publishing.md)

Šioje atvejo analizėje nagrinėjamas **nuotolinis MCP serveris, galintis įrašyti duomenis** – toks, kurio įrankiai
gali atlikti išorinius veiksmus. Pavyzdžiu pasirinktas skelbimas socialiniuose tinkluose. Nagrinėjami
juodraščio kūrimas, žmogaus patvirtinimas ir planavimas, nereikalaujant paskelbti tikro įrašo.

Apsvarstykite autorizavimą, žmogaus patvirtinimą, saugius pakartotinius bandymus ir izoliuotą testavimą.
Įrankių anotacijos yra tik gairės, jos neužtikrina leidimų vykdymo.

## Išvada

Šie atvejai parodo įvairius MCP panaudojimo būdus: dokumentacijos skaitymą,
esamų API prijungimą ir darbo, galinčio pakeisti išorinius duomenis, koordinavimą. Naudokite šiuos
šablonus kaip atspirties tašką, o ne kaip patvirtinimą, kad sprendimas paruoštas naudoti produkcinėje aplinkoje.
Patikrinkite pasirinktoje aplinkoje naudojamą protokolo versiją, SDK, teikėjo veikimą ir autorizavimą
kiekvienai integracijai, kurią ketinate paleisti.

## Papildomi ištekliai

- [„Azure AI“ kelionių agentų „GitHub“ saugykla](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [„Azure DevOps“ MCP įrankis](https://github.com/microsoft/azure-devops-mcp)
- [„Playwright“ MCP įrankis](https://github.com/microsoft/playwright-mcp)
- [„Microsoft Docs“ MCP serveris](https://github.com/MicrosoftDocs/mcp)
- [„GitHub“ MCP registras – spartesnis agentų integravimas](https://github.com/mcp)
- [MCP bendruomenės pavyzdžiai](https://github.com/microsoft/mcp)

## Pasitikrinkite, kaip supratote

Pasirinkite vieną atvejį ir paaiškinkite, kuri programa koordinuoja darbą, kuri
operacija yra MCP įrankis ir kokio leidimo reikia įrankiui. Pavyzdžiui,
dokumentacijos atvejyje „Python“ klientas iškviečia tik skaitymo paieškos įrankį;
serveris nekoordinuoja mokymosi plano sudarymo.

## Kas toliau

- Ankstesnis: [8 modulis: geriausia praktika](../08-BestPractices/README.md)
- Pradžia: [Dokumentacijos paieška](./docs-mcp/README.md)
- Išnagrinėję atvejus: [5 modulis: išplėstinės temos](../05-AdvancedTopics/README.md)
- Pasirenkamas vėlesnis praktinis darbas: [10 modulis: DI darbo eigos](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->