# Paleiskite MCP App pavyzdį

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Paleiskite vietinį MCP serverį, kuris teikia interaktyvias programų sąsajas su suderinama
prieglobos aplinka.

## Ką išmoksite

Paleisti serverį, prisijungti prie prieglobos aplinkos ir peržiūrėti įrankio rezultatą bei jo sąsają.

## Būtinosios sąlygos

Užbaikite [MCP Apps pamoką](../../README.md), naudokite Node.js 26.14.0 LTS ir
pradėkite nuo visos saugyklos kopijos. Jums reikės VS Code su Copilot arba
įtraukto bazinio prieglobos įrankio ir naršyklės.

## Diegimas

1. Pereikite į *my-app* aplanką
1. Paleiskite `npm ci` kad įdiegtumėte užfiksuotas frontend ir backend priklausomybes.

Prieš paleisdami serverį, sukurkite backend deklaracijas ir frontend naudotojo sąsają:

```sh
npm run build
```

Kuriant projektą patikrinami backend tipai, o UI paketas įrašomas į `dist/mcp-app.html`.
Sugeneruota išvestis neįtraukiama į saugyklą. Paleiskite `npm test` kad iš naujo sukurtumėte ir išbandytumėte
serverį be UI palaikančios prieglobos aplinkos.

## Paleiskite backend

`npm start` paleidžia du procesus: Vite iš naujo sukuria programos UI (`mcp-app.html`)
pasikeitus failams, o `tsx` paleidžia serverį (`main.ts`). Scenarijus veikia ir
Windows sistemoje.

Šią programą sudaro dvi dalys: backend ir prieglobos dalis.

Paleiskite backend iškviesdami:

```sh
npm start
```

Taip backend paleidžiamas adresu `http://127.0.0.1:3001/mcp`. Jis pateikia `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`, o programos
įrankis, pavadintas `ping` ((tai ne pašalintasis protokolo ping metodas)). Visi, išskyrus `ping`
nukreipia į UI išteklių, (`ui://...`) kurį atvaizduoja prieglobos aplinka.

Pavyzdys pasiekiamas tik per loopback sąsają ir leidžia naršyklės kilmes `http://127.0.0.1:8080`
ir `http://localhost:8080`. Nedarykite persiųsto prievado viešo. Nuotoliniam
diegimui reikia aiškių patikimų Host/ir Origin nustatymų, HTTPS bei
autentifikavimo; diegimas nėra šio vietinio pratimo dalis.

## 1 parinktis: išbandykite programą Visual Studio Code

Kai backend veikia, pasirinkite **Copilot** kaip VS Code seanso paskirties vietą.
Paleiskite **MCP: Add Server**, pasirinkite **HTTP**, ir įveskite
`http://127.0.0.1:3001/mcp`. Pavadinkite serverį, pasirinkite **Global** >
**Copilot Global**, ir peržiūrėkite visus pasitikėjimo patvirtinimo pranešimus.

Paprašykite Copilot naudoti serverio `get-faq` įrankį ir peržiūrėkite įrankio rezultatą.
MCP Apps palaikanti prieglobos aplinka gali atvaizduoti susietą sąsają, kaip ši
ankstesniame VS Code pavyzdyje:

![DUK sąsaja, kurioje rodomas atsakymas apie garantiją ir užklausos laukas.](../../../../../../translated_images/lt/vscode-ui.f2771dcfce25ca0f.webp)

## 2 parinktis: išbandykite programą su prieglobos aplinka

Šioje pamokoje yra pagrindinės prieglobos aplinkos kopija iš
<https://github.com/modelcontextprotocol/ext-apps> aplanke
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Ji įdiegiama ir sukuriama atskirai, todėl nereikia klonuoti aukščiau nurodytos
saugyklos. Joje yra daugiau prieglobos aplinkų, jei norite išbandyti kitas.

Palikite ankstesniame žingsnyje paleistą backend veikti, tada atidarykite atskirą terminalą:

1. Pereikite į *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Įdiekite priklausomybes:

    ```sh
    npm ci
    ```

1. Sukurkite ir paleiskite prieglobos aplinką:

    ```sh
    npm start
    ```

    Taip prieglobos aplinka pateikiama adresu `http://localhost:8080` (o jos smėliadėžė veikia prievade
    8081). Atidarykite ją naršyklėje; ji prisijungia prie backend adresu
    `http://127.0.0.1:3001/mcp`. Prieglobos aplinkoje rodomi serverio ir įrankio parinkikliai:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/lt/mcp-app.50dd20a779bea32f.webp)

Įtrauktoje prieglobos aplinkoje užfiksuota `2026-07-28` ir nebandoma iš naujo naudoti senojo SSE
transporto. Naudokite Node.js 26.14.0 LTS ir MCP Apps prieglobos aplinką, palaikančią šią
protokolo versiją.

## Išbandykite programą

Išbandykite programą taip:

- Pasirinkite **Call Tool** mygtuką, kai pasirinkta `get-time` Grąžinama
  laiko žyma skiriasi:

    ![Įrankio rezultatas, kuriame rodoma laiko žyma ir sąsajos įkėlimo indikatorius.](../../../../../../translated_images/lt/tool-result.cfec4814ce8e0146.webp)

Prieš tęsdami patikrinkite įrankio rezultatą ir atvaizduotą sąsają.

## Trikčių šalinimas

Jei prieglobos aplinkai nepavyksta prisijungti, patikrinkite, ar backend vis dar veikia adresu
`http://127.0.0.1:3001/mcp`. Jei sąsaja nepasirodo, įsitikinkite, kad
jūsų prieglobos aplinka palaiko MCP Apps, ir patikrinkite įrankio rezultatą.

## Pasitikrinkite, ką išmokote

Ar vietinės programos pavyzdyje yra gamybinės aplinkos autentifikavimas? Ne. Jis susiejamas su
loopback sąsaja, o prieš diegiant nuotoliniu būdu reikia papildomų apsaugos priemonių.

## Santrauka

MCP Apps prieglobos aplinka gali atvaizduoti su įrankiu susietą UI išteklių.

## Kas toliau

Peržiūrėkite [basic host](../../ext-apps/examples/basic-host/README.md) kad sužinotumėte,
kaip ji atvaizduoja programų sąsajas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->