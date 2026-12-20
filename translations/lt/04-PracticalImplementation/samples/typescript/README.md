# Praktinis TypeScript serveris

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`, ir Zod
`4.6.7`. Tai viena iš parinkčių šioje
[praktinio įgyvendinimo pamokoje](../../README.md), kurios trukmė – 60–120
minučių, neįskaitant sąrankos ir atsisiuntimų. Išmanykite TypeScript pagrindus ir MCP įrankius.
Sukursite ir paleisite serverį, išbandysite jo tipuotą įrankį ir išteklių bei
nustatysite, kurie atsakymai yra imituojami.
SDK yra biblioteka, naudojama serveriui kurti. Išteklių šablonas apibrėžia
adresus su kintamąja dalimi, o tikrinant patvirtinami įrankio argumentų tipai.
Stebėjimo įvykiai – tai programos siunčiami pranešimai, kuriais užfiksuojama, kas įvyko.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) parodo, kaip registruoti tipuotus įrankius ir tikrinti duomenis,
stebėjimo įvykius ir `test://{query}` išteklių šabloną. Jo `demo-model`
užbaigimo ir paieškos rezultatai yra imituojami; teikėjo prisijungimo duomenų
nereikia. Užbaigimo parinktys nėra tikras srautinio perdavimo ar modelio
generavimo įgyvendinimas.

## Įdiegimas, kompiliavimas ir paleidimas

Šiame kataloge:

```powershell
npm ci
npm run build
npm start
```

Serveris laukia kliento per standartinę įvestį/ir išvestį (stdio). Jis naudoja
`serveStdio` dabartiniam protokolui paleisti ir senesniems prisijungimo
bandymams atmesti. Žurnalai siunčiami į standartinę klaidų išvestį (stderr), o ne į standartinę išvestį (stdout),
, kuria perduodami protokolo pranešimai.
Paspauskite Ctrl+C, kad jį sustabdytumėte. Norėdami išbandyti be Inspector, sustabdykite jį ir paleiskite
toliau pateiktus bendruosius testus; jie paleidžia atskirą serverį.

## Išbandykite abi Node realizacijas

Bendras testų rinkinys yra faile
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Taip pat įdiekite jo kliento priklausomybę:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Atradimo funkcija leidžia klientui sužinoti, ką serveris palaiko. Keturi patikrinimai paleidžia
abu serverius ir apima atradimą, įrankių bei išteklių operacijas, netinkamus modelius
ir nepalaikomas versijas. Taip pat tikrinami
rezultato ir talpyklos metaduomenys: talpyklos metaduomenys nurodo, ar rezultatą galima
išsaugoti ir naudoti pakartotinai.
Tikimasi keturių sėkmingų testų ir jokių klaidų. Jei trūksta priklausomybės, patikrinkite,
ar `npm ci` pavyko abiejuose kataloguose. Jei trūksta kompiliavimo rezultato, iš naujo paleiskite
`npm run build` šiame kataloge.

## Patikrinkite sukompiliuotą serverį

Pirmiausia atlikite [Inspector CLI sąranką](../../README.md#inspector-cli-setup) :

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Pavyzdyje nėra HTTP klausytojo ar OAuth realizacijos. OAuth yra
prieigos prie paslaugų suteikimo sistema. Neatskleiskite šio antrinio proceso
transporto kaip nuotolinės paslaugos be autentifikavimo.

## Patikrinkite ir tęskite

Raskite tipuotų įrankių `completion` registravimą faile [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Ką jis grąžina nesusisiekęs su modeliu?

Serveris naudoja tipuotą įrankių registravimą ir tikrina įvestis. Jo užbaigimo
ir ištekliaus rezultatai yra imituojami; su jokiu teikėju nesusisiekiama. Grįžkite į
[pamokos užduotį](../../README.md#exercise) arba išbandykite
[puslapiavimą](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->