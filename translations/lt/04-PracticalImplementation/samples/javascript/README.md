# Praktinis JavaScript serveris

Ši pamoka skirta [2026-07-28 m. MCP specifikacijai](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite Node.js `26.14.0`, `@modelcontextprotocol/server` ir testavimo klientą `2.4.0`,
ir Zod `4.6.7`. Tai vienas iš variantų
[praktinės įgyvendinimo pamokos](../../README.md), kurios trukmė apie 60–120
minučių, neįskaitant parengimo ir atsisiuntimų. Žinokite JavaScript pagrindus ir MCP įrankius.
Paleisite serverį, išbandysite įrankį ir išteklių bei nustatysite, kurie
atsakymai yra imituojami.
SDK yra biblioteka, naudojama serveriui kurti. Ištekliaus šablonas apibrėžia
adresus su kintama dalimi; schemos tikrinimas patvirtina, kad įrankio argumentai
yra numatytos struktūros. Stebėjimo įvykis yra programos siunčiamas pranešimas
įvykusiam veiksmui užfiksuoti.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) rodo užbaigimo įrankį, šabloninį
`search://{query}` išteklių, schemos tikrinimą ir vietinius stebėjimo įvykius.
Modelio identifikatorius yra `demo-model`: atsakymai, žetonų skaičiai ir delsos yra
imituojami. Nesusisiekiama su jokiu DI ar paieškos paslaugos teikėju, ir tai nėra srautinis
generavimo pavyzdys. Žetonai yra modelio naudojamos teksto dalys; šiame pavyzdyje pateikti
žetonų skaičiai yra imituoti, o ne modelio naudojimo matavimai.

## Įdiegimas ir paleidimas

Iš šio katalogo:

```powershell
npm ci
npm start
```

Serveris laukia kliento per standartinę įvestį/išvestį (stdio). Nerašykite
į jį apvalkalo komandų. Žurnalai siunčiami į standartinį klaidų srautą (stderr); standartinė išvestis
(stdout) skirta MCP pranešimams.
Paspauskite Ctrl+C, kad sustabdytumėte serverį. Norėdami išbandyti jį be Inspector, sustabdykite jį
ir paleiskite toliau pateiktą bendrą testų rinkinį; rinkinys paleidžia atskirą serverį.

Įgyvendinime naudojami SDK `registerTool` ir `registerResource`
metodai. `serveStdio` pradeda ryšį naudodamas dabartinį protokolą ir
atmeta senesnius ryšio užmezgimo būdus. Vien palaikomų versijų sąrašas
nepasirenka, kaip siunčiami pranešimai.

## Paleiskite bendrus protokolo testus

Rinkinys paleidžia ir šį serverį, ir sukompiliuotą TypeScript variantą:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Aptikimas leidžia klientui sužinoti, ką serveris palaiko. Keturi testai
tikrina tikrąjį aptikimą, užbaigimo įrankį, neteisingą modelio
įvestį, išteklių šablonus ir skaitymą, nuoseklų įrankių sąrašą, užklausos ir
talpyklos metaduomenis, nepalaikomas versijas ir senesnių suderinimo procedūrų nebuvimą. Talpyklos
metaduomenys nurodo, ar rezultatą galima išsaugoti ir naudoti pakartotinai.
Jie naudoja tikrą oficialųjį SDK ir neapdorotus stdio pranešimus, o ne imituojamą protokolą.
Tikimasi, kad visi keturi testai praeis ir nebus nesėkmių. Jei `npm ci` nepavyksta, patikrinkite Node
versiją ir ryšį su paketų registru. Jei rinkinys neranda
TypeScript kompiliacijos, prieš paleisdami pakartokite jos įdiegimo ir kompiliavimo veiksmus `npm test`.

## Serverio apžiūra

Pirmiausia atlikite [Inspector CLI sąranką](../../README.md#inspector-cli-setup) pirmiausia.
Iš šio katalogo:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Ad hoc Inspector komandos kitu atveju pagal numatytuosius nustatymus naudoja senąjį protokolą.
Šiame pavyzdyje nėra nuotolinio klausyklio ar OAuth realizacijos. OAuth yra
sistema, skirta suteikti prieigą prie paslaugų; čia pasitikėjimo riba yra
vietinis serverį paleidžiantis procesas.

## Patikrinkite ir tęskite

Raskite `completion` registraciją faile [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Ką ji
grąžina nesusisiekdama su modeliu?

Serveris tikrina įrankio įvestis ir pateikia ištekliaus šabloną; tiek jo
užbaigimo, tiek paieškos atsakymai yra imituojami. Grįžkite į
[pamokos užduotį](../../README.md#exercise) arba išbandykite
[puslapiavimą](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->