# Žaidimo „Akmuo, popierius, žirklės“ programėlės užduotis

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tai pradinis stdio projektas, o ne failų rinkinys, kurį reikia nukopijuoti į kitą projektą.

## Ko išmoksite

Išplėsti įrankio rezultato pateikimą MCP programėlėje.

## Būtinosios sąlygos

Peržiūrėkite [MCP Apps pamoką](../../README.md) ir naudokite Node.js 26.14.0 LTS
su visu saugyklos klonu.

## Sukūrimas ir paleidimas

Šiame kataloge:

```sh
cd my-app
npm ci
npm run build
```

Iš `my-app`, sukonfigūruokite šiuolaikinę MCP Apps palaikančią pagrindinę programą, kad ji paleistų serverį
naudodami `node --import tsx main.ts`, arba naudokite Inspector, kad jį paleistumėte ir iškviestumėte:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Rezultatas nurodo pergalę, pralaimėjimą arba lygiąsias; serverio pasirinkimas atsitiktinis.
Pagrindinė programa arba Inspector paleidžia serverį naudodama standartinę įvestį ir išvestį
(stdio), todėl nepaleiskite atskiro `npm start` šiam ryšiui.

## Programėlės išplėtimas

Šis `play-rps` įrankis susieja su komplekte esančiu `ui://get-time/mcp-app.html` ištekliumi.
Išplėskite rezultato pateikimą faile `src/mcp-app.ts`, tada iš naujo sukurkite. Naudokite
[visą HTTP pavyzdį](../../code/typescript/README.md) kad prisijungtumėte prie
įtrauktos naršyklės pagrindinės programos, užuot konfigūravę darbalaukio stdio pagrindinę programą.

## Trikčių šalinimas

Jei nepavyksta įkelti sąsajos ištekliaus, iš naujo sukurkite iš `my-app` kad būtų sugeneruotas jo HTML.
Jei nepavyksta įdiegti Inspector iš jūsų paketų registro, žr.
[alternatyvų šaltinio kodo kompiliavimo būdą](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Pasitikrinkite, ar supratote

Ar šiame stdio pradiniame projekte yra naršyklės pagrindinė programa? Ne. Naršyklėje išbandyti naudokite susietą HTTP
pavyzdį ir jame pateiktą pagrindinę programą.

## Santrauka

Pagrindinė programa atvaizduoja su `play-rps` susietą programos išteklių.

## Kas toliau

Palyginkite savo pakeitimus su [visu HTTP pavyzdžiu.](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->