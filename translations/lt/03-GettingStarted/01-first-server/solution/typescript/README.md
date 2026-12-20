# Šio pavyzdžio paleidimas

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Ko išmoksite

Paleiskite serverį ir patikrinkite jo įrankį, išteklių bei raginimą.

## Būtinosios sąlygos

Jums reikia [Node.js](https://nodejs.org/) 26.14.0 LTS, kuriame yra `npm` ir `npx`. Naudokite palaikomą LTS laidą.
Šis pavyzdys pateikiamas kartu su [pirmuoju serveriu](../../README.md). Jame pateikiamas
sudėties įrankis, pasisveikinimo išteklius ir kodo peržiūros raginimas. Vykdykite komandas
toliau iš šio katalogo.

## Sąvokos

Įrankis atlieka veiksmą, išteklius pateikia duomenis, o raginimas suteikia
pakartotinai naudojamą pranešimą. Stdio perduoda MCP pranešimus per proceso standartinę
įvestį ir išvestį.

## -1- Įdiekite priklausomybes

```bash
npm ci
```

## -2- Sukurkite pavyzdį

```bash
npm run build
```

Taip sukompiliuojamas `src/index.ts` į `build/index.js`.

## -3- Paleiskite pavyzdį

```bash
npm start
```

Serveris naudoja stdio transportą, todėl nieko neišveda ir laukia kliento įvesties sraute stdin. Paspauskite `Ctrl+C` kad jį sustabdytumėte.

## -4- Išbandykite pavyzdį

Nebūtina palikti veikti 3 veiksme paleisto serverio: inspektorius paleidžia savo serverio kopiją. Vykdykite šią komandą:

```bash
npm run inspector
```

Turėtų būti paleistas žiniatinklio serveris su vaizdine sąsaja, kurioje galėsite išbandyti pavyzdį.

Prisijungus prie serverio:

- pabandykite išvardyti įrankius ir paleisti `add`, nurodę argumentus 2 ir 4, rezultate turėtumėte matyti 6.
- eikite į išteklius ir išteklių šablonus bei pasirinkite `greeting`, įveskite vardą ir turėtumėte pamatyti pasisveikinimą su nurodytu vardu.
- eikite į raginimus ir pasirinkite `review-code`, įveskite kodą ir turėtumėte pamatyti raginimą jį peržiūrėti.

### Testavimas CLI režimu

Jūsų paleistas inspektorius yra Node.js programa. Taip pat galite ją paleisti CLI režimu, vykdydami šią komandą:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Taip išvardijami serverio įrankiai. Išvestyje yra `add` įrankis, kurio įvesties laukai yra skaitiniai:
`a` ir `b` , kaip parodyta toliau; gali būti rodoma ir papildomų metaduomenų:

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

Norėdami iškviesti įrankį, įveskite:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Grąžintame tekste yra `3`, panašiai kaip toliau; gali būti rodoma ir papildomų metaduomenų
:

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

Norėdami perskaityti pasisveikinimo išteklių, įveskite:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Grąžintame turinyje yra pasisveikinimas, panašus į pateiktą toliau; gali būti rodoma ir papildomų
metaduomenų:

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> Daugiau apie [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Trikčių šalinimas

Jei jūsų npm registras neranda Inspector 2.18.0, naudokite
[instrukcijas, kaip sukurti iš šaltinio](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ir taip sukurti CLI. Iš šaltinio sukurta CLI versija atskirta nuo žiniatinklio sąsajos.

## Pasitikrinkite, ar supratote

Ar Inspector reikia, kad 3 veiksme paleistas serveris liktų veikti? Ne. Inspector
paleidžia savo serverį.

## Santrauka

Serveris per stdio pateikia įrankį, išteklių šabloną ir raginimą.

## Kas toliau

Tęskite mokydamiesi apie [pirmąjį klientą](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->