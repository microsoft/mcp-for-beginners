# Šio pavyzdžio vykdymas

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Paleiskite klientą, kuris paleidžia vietinį MCP serverį ir su juo palaiko ryšį.

## Ko išmoksite

Gauti raginimą, skaityti išteklių ir iškviesti įrankį.

## Būtinosios sąlygos

Jums reikia [Node.js](https://nodejs.org/) 26.14.0 LTS. Naudokite palaikomą LTS laidą.
Šis pavyzdys pateikiamas kartu su [kliento pamokos](../../README.md).
Toliau pateiktas komandas vykdykite šiame kataloge.

## -1- Įdiekite priklausomybes

```bash
npm ci
```

## -2- Sukurkite pavyzdį

```bash
npm run build
```

Taip sukompiliuojamas serveris (`src/index.ts`) ir klientas (`src/client.ts`)
į `build/`.

## -3- Paleiskite klientą

```sh
npm run client
```

Klientas paleidžia serverį per standartinę įvestį ir išvestį (stdio), todėl jums
nereikia atskiro serverio terminalo. Jis gauna raginimą (pakartotinai naudojamą pranešimą),
išvardija išteklių šablonus (išteklių adresų šablonus), nuskaito
`greeting://hello` išteklių, iškviečia `add` įrankį ir tada baigia darbą.

Turėtumėte matyti panašų rezultatą:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Įrankio rezultate gali būti papildomų metaduomenų.

## Trikčių šalinimas

Jei klientas neranda serverio, paleiskite `npm ci` ir `npm run build` šiame kataloge pirmiausia. Klientas paleidžia
pats. `build/index.js` pats.

## Pasitikrinkite, ar supratote

Ar reikia atskiro serverio terminalo? Ne. Klientas paleidžia stdio serverį.

## Santrauka

Klientas paleidžia serverį, naudoja jo raginimą, išteklių ir įrankį, tada jį uždaro.

## Kas toliau

Toliau pereikite prie [LLM kliento pamokos](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->