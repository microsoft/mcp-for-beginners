# TypeScript stdio serveris

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Paleiskite vietinį MCP serverį, kuris palaiko ryšį per standartinę įvestį ir išvestį.
Pagrindinis procesas paleidžia serverį kaip antrinį procesą ir šiais srautais perduoda struktūrizuotas JSON-RPC
užklausas ir atsakymus.

## Ko išmoksite

Atrasti įrankius ir juos iškviesti naudojant stdio transportą.

## Būtinosios sąlygos

Naudokite Node.js 26.14.0 LTS ir modulinį SDK 2.4.0.
Šis pavyzdys papildo [stdio pamoką](../../README.md).

## Paruošimas ir paleidimas

Šiame kataloge:

```sh
npm ci
npm run build
npm run inspector
```

Inspector pasirinkite šiuolaikinę protokolo epochą. Jei norite patikrinti tik per CLI:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Įrankių sąraše yra `add`, `multiply`, `get_greeting`, ir `get_server_info`.
Pavyzdžiui, `add` kai `a` nustatyta į `2` ir `b` nustatyta į `3` grąžina
`2 + 3 = 5`.

Jei jūsų paketų registras neranda Inspector 2.18.0, vadovaukitės
[instrukcijomis, kaip sukurti iš pradinio kodo](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
kaip alternatyva, kai naudojamas tik CLI.

Iškvieskite `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, o `get_server_info()`.
`serveStdio(createServer)` tvarko aptikimą ir šiuolaikinius užklausų apvalkalus
(su kiekviena užklausa pateikiamą informaciją). SDK prideda perdavimo `resultType`
ir talpyklos laukus, apibūdinančius atsakymo išsamumą ir pakartotinį naudojimą; iškvietėjams nereikia
inicijuoti MCP seanso. Paleidimo diagnostika rašoma į stderr, niekada – į stdout.

`npm start` laukia JSON-RPC įvesties ir neatidaro HTTP prievado. Pagrindinis procesas
paprastai pats paleidžia šį procesą. Naudokite pagrindinį procesą, palaikantį `2026-07-28`
aptikimą, ir nurodykite konkrečią jo versiją, užuot pasikliovę numatytąja SDK versija.

## Trikčių šalinimas

Jei Inspector nepavyksta paleisti serverio, prieš bandydami dar kartą patikrinkite, ar `npm ci` ir `npm run build`
šiame kataloge užbaigti.

## Pasitikrinkite, ką išmokote

Ar `npm start` atidaro HTTP prievadą? Ne. Serveris laukia pranešimų per stdio.

## Santrauka

MCP pagrindinis procesas paleidžia serverį kaip antrinį procesą ir perduoda pranešimus per stdio.

## Kas toliau

Tęskite nuo temos [Srautinio perdavimo HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->