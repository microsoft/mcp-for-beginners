# Žemo lygio įrankių tvarkyklės

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Paleiskite vietinį serverį su tipizuotu įrankių registru ir žemo lygio užklausų tvarkyklėmis.

## Ko išmoksite

Išvardyti įrankius ir patikrinti jų argumentus prieš iškviečiant tvarkyklę.

## Būtinosios sąlygos

Naudokite Node.js 26.14.0 LTS ir modulinį SDK 2.4.0. Šiame pavyzdyje paliekamas tipizuotas
įrankių registras ir įdiegiamos žemo lygio eilučių metodų tvarkyklės, skirtos `tools/list`
ir `tools/call` per `McpServer.server`. Zod patikrina argumentus prieš
vykdant atgalinio iškvietimo funkcijas; SDK prideda šiuolaikinį užklausos ir atsakymo apvalkalą.
Pirmiausia peržiūrėkite [išplėstinio serverio pamoką](../../README.md) .

## Įdiegimas, komponavimas ir paleidimas

Šiame kataloge vykdykite:

```sh
npm ci
npm run build
npm start
```

Serveris į stderr išveda paleidimo diagnostikos pranešimus ir laukia JSON-RPC užklausų per
stdin. Tyla stdout sraute nėra klaida. Sustabdykite jį paspausdami **Ctrl+C**.

## Testavimas

```sh
npm test
```

Testas sukomponuoja pavyzdį, patikrina aritmetinių operacijų atgalinio iškvietimo funkcijas ir JSON schemas,
o tada iškviečia abu įrankius per oficialų SDK klientą, prisegtą prie versijos `2026-07-28`.

Naudojant Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Sąraše yra `add` ir `subtract`, kiekvienam reikia skaitinių `a` ir `b`.
Iškvietus grąžinamas tekstinis rezultatas su atgalinio iškvietimo atsakymu `3`.
Įrankio rezultate taip pat pateikiami perduoti argumentai; bandydami pavyzdį naudokite ne
jautrias reikšmes.

Naudokite `--tool-name add2` norėdami išbandyti nežinomą įrankį, arba `--tool-arg a=1 c=2`
norėdami praleisti privalomą `b`. Inspector gali atmesti nežinomus pavadinimus prieš perduodant užklausą;
tiesioginis iškvietimas pasiekia serverio `isError: true` Netinkami
argumentai grąžina įrankio klaidą su Zod diagnostikos pranešimu, o ne sėkmingą
aritmetinį rezultatą.

Žr. [bendrą protokolo testų rinkinį](../../../tests/javascript/README.md) ir
neapdorotų duomenų perdavimo patikras bei oficialių šaltinių Inspector atsarginį variantą, kai registre
nėra prisegtos versijos.

## Trikčių šalinimas

Jei komanda neranda sukomponuoto failo ar paketo, šiame kataloge vykdykite `npm ci` ir
`npm run build` prieš bandydami dar kartą.

## Pasitikrinkite, ką išmokote

Kas nutinka, kai iškvietėjas nenurodo privalomo argumento? Tikrintuvas pateikia
įrankio klaidą, užuot grąžinęs aritmetinį rezultatą.

## Santrauka

Registras aprašo įrankius ir patikrina jų argumentus prieš perduodant užklausą.

## Kas toliau

Grįžkite į [išplėstinio serverio pamoką](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->