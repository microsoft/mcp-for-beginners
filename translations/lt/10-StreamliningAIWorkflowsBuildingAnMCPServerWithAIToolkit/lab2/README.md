# 2 laboratorinis darbas: prijunkite naršyklės agentą prie šiuolaikinių MCP įrankių

Sukurkite naršyklės automatizavimo agentą, kuris aptinka įrankius, naršo puslapį naudodamas
Playwright ir pasirinktinai siunčia įrankių rezultatus Microsoft Foundry modeliui.
Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Lygis:** Vidutinis. **Trukmė:** 45–90 minučių, neįskaitant parengimo, atsisiuntimų,
ir debesijos išteklių parengimo.

## Mokymosi tikslai

- Atskirti agento prieglobą, MCP klientą, serverį ir modelio teikėjo API.
- Aptikti serverio galimybes nenaudojant pasenusio inicijavimo pasikeitimo pranešimais.
- Naršyti puslapį ir išgauti matomą turinį naudojant tikrą begalvę naršyklę.
- Konvertuoti tipizuotas MCP įrankių schemas ir rezultatus į modelio teikėjo pranešimus.
- Apriboti teises, išlaidas ir įrankių iškvietimų ciklus.

## Būtinosios sąlygos

Užbaikite [1 laboratorinį darbą](../lab1/README.md), tada įdiekite CPython **3.13.17**.
Pavyzdyje užfiksuota MCP SDK versija **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
ir pasirenkamas debugpy **1.8.22**. Diegimo komandos, abu transportai ir testai
pateikti [vykdomame pavyzdyje](code/README.md).

## Kaip veikia naršyklės įrankis

Šis [naršyklės serveris](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) naudoja Python SDK ir apgaubia
Playwright Chromium API. Playwright valdo naršyklę iš Python. Vienintelis
serverio įrankis, `inspect_lesson_page`, įkelia kartu pateiktą puslapį
naudodamas Playwright užklausų perėmimą; visos kitos naršyklės užklausos
nutraukiamos. Nereikia jokios paskyros, svetainių duomenų rinkimo, failų įkėlimo ar tikrų svetainių keitimo.
Tai sąmoningai ribotos paskirties naršyklės adapteris, o ne
visų išorinio Playwright MCP projekto įrankių pakaitalas.

## Paleiskite ir patikrinkite agentą

1. Vadovaukitės [pavyzdžio parengimo instrukcijomis](code/README.md#install-and-run) ir paleiskite `agent.py`
   be `--model`.
2. Raskite `MCP 2026-07-28` ir `"resultType": "complete"` išvestyje.
   Struktūrizuotame rezultate pateikiamas pavadinimas `MCP browser lesson` ir trys
   antraštės: `Browser automation with MCP`, `Discover`, ir `Inspect`.
3. Palyginkite grąžintą tekstą su [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Pakeiskite
   tekstą savo vietinėje kopijoje, paleiskite agentą iš naujo ir stebėkite, kaip pasikeičia išvestis.
   Po to atkurkite pradinį tekstą.

Atidarykite [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Ryšys užfiksuoja
`mode="2026-07-28"` ir siunčia `client.session.send_discover("2026-07-28")`
aiškiai, tada patikrina atsakymą ir jį priima. Talpykloje esantis arba dirbtinai sukurtas
aptikimo rezultatas nėra pakankamas serverio atsakymo įrodymas.
SDK kiekvienai užklausai priskiria protokolo versiją ir kliento galimybes;
nėra nei inicijavimo pasikeitimo pranešimais, nei numanomos protokolo sesijos.

Modelio integracija išvardija įrankius, kiekvieną perduoda `input_schema` teikėjui,
užfiksuoja asistento įrankių iškvietimų ID, iškviečia pasirinktą įrankį ir grąžina
visą struktūrizuotą rezultatą atitinkamame įrankio pranešime. Nežinomi įrankiai ir
netaisyklingi argumentai aiškiai atmetami. Ciklą apriboja aštuoni modelio ėjimai.

## Prijunkite modelį arba vizualiąją prieglobą

Šis [pasirenkamas modelio naudojimo kelias](code/README.md#optional-microsoft-foundry-inference)
naudoja Azure OpenAI, pasiekiamą per Microsoft Foundry Models `/openai/v1/` API. Nurodykite savo
diegimo pavadinimą naudodami `AZURE_OPENAI_DEPLOYMENT`. Paleisdami su `--model`
pasirenkate patirti inferencijos išlaidas; numatytasis paleidimas jų nesukelia.

Jei naudojate darbalaukio vizualiąją prieglobą, paleiskite `browser_server.py http` ir pridėkite pasirinktinį
Streamable HTTP serverį adresu `http://127.0.0.1:3001/mcp`. Naudokite
[Inspector 2.18.0](../inspector/README.md) arba Toolkit versiją, palaikančią
dabartinį protokolą. Nesirinkite visų išorinio katalogo įrankių vien
tam, kad pavyktų užmegzti ryšį. Patikrinkite aptikimą ir įjunkite tik šiam
pratimui reikalingą įrankį.

Jei priegloba vis dar siunčia `initialize`, tai neįrodo, kad šioje laboratorijoje naudojamas dabartinis
protokolo kelias. Naudokite fiksuotą Python klientą, o ne tyliai grąžinkite senesnę versiją.
Nuotoliniai, Foundry priglobti agentai negali pasiekti šio vietinio galinio punkto.

## Išbandykite ir apmąstykite

Modulio kataloge naudokite [visą testavimo komandą](../README.md#install-and-test-the-complete-module).
Naršyklės testas paleidžia tikrą Chromium su kartu pateiktu bandomuoju puslapiu; teikėjo testuose
naudojamas tikras OpenAI SDK, tipizuoti HTTP atsakymai ir tikras MCP įrankių maršrutizavimas.
Debesijos kredencialai nenaudojami.

Paaiškinkite, kuri riba neleidžia puslapio turiniui tapti instrukcijomis,
kodėl šis įrankis neturi savavališko URL parametro ir kuo
`resultType`/`structuredContent` jo laukai skiriasi nuo teikėjo pokalbio pranešimų.

**Patikrinkite:** Modelis gauna puslapio tekstą kaip nepatikimus įrankio duomenis, o
serveris apriboja naršymą iki kartu pateikto puslapio. MCP rezultatas aprašo
įrankio iškvietimą, o teikėjo pranešimuose perduodamas pokalbis ir įrankio atsakymas.
Vien modelio instrukcijos neužtikrina vykdymo apribojimų.

Jei trūksta Chromium, iš naujo paleiskite naršyklės diegimo komandą pavyzdžio
aplinkoje. Jei kyla ryšio arba teikėjo klaidų, žr.
[pavyzdžio trikčių šalinimo instrukcijas](code/README.md#troubleshooting).

Aptikote serverį ir patikrinote ribotos paskirties puslapį. Grįžkite į
ankstesnį [laboratorinį darbą: 1 laboratorinį darbą](../lab1/README.md), arba tęskite toliau ir atlikite
[3 laboratorinį darbą: sukurkite ir derinkite orų serverį](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->