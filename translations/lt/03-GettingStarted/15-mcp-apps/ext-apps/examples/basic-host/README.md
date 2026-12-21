# Pavyzdys: paprastas hostas

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Vietiniam etaloniniam hostui, kuris jungiasi prie dabartinių MCP serverių ir atvaizduoja
įrankių sąsajas per atskiros kilmės iframe smėlio dėžę. Tai nėra gamybinė
saugumo riba savavališkoms nepatikimoms programoms.

Šį paprastą hostą taip pat galima naudoti MCP Apps testuoti kuriant vietoje.

## Ko išmoksite

Prijungti hostą prie vietinio programų serverio ir peržiūrėti, kaip jis atvaizduoja įrankio sąsają.

## Būtinosios sąlygos

Naudokite Node.js 26.14.0 LTS ir naršyklę. Pradėkite nuo visos saugyklos klono ir
peržiūrėkite [MCP Apps pamoką](../../../README.md).

## Pagrindiniai failai

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - React hostas
  įrankiams pasirinkti, parametrams nustatyti ir iframe valdyti.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Išorinis
  iframe tarpinis serveris su validavimu ir dvikrypčiu pranešimų persiuntimu.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) Serverio ryšio,
  įrankių iškvietimo ir AppBridge nustatymo.

## Darbo pradžia

Paleiskite `npm test` temos regresijos patikrai su Vitest 4, o
`npm run build` kad patikrintumėte tipus ir sukurtumėte abiejų hosto puslapių rinkinius.
Pirmiausia sukurkite ir paleiskite [programų serverį](../../../code/typescript/README.md).
Tada šiame kataloge paleiskite hostą:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Pagal numatytuosius nustatymus hostas jungiasi prie `http://127.0.0.1:3001/mcp` naudodamas prisegtą
`2026-07-28` aptikimą, be SSE ar senosios versijos atsarginio mechanizmo. Abu hosto prievadai
8080 ir 8081 turi būti laisvi. Serveriai klausosi tik adresu `127.0.0.1` ir atmeta
į sąrašą neįtrauktas Host ir Origin reikšmes. Skirtingus MCP galinius taškus sukonfigūruokite naudodami JSON
masyvą faile `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

Naršyklėje pasirinkite serverį ir `get-time` įrankį, tada pasirinkite **Iškviesti
įrankį**. Peržiūrėkite grąžintą laiko žymą ir atvaizduotą sąsają; laiko žyma
kinta.

## Architektūra

Šiame pavyzdyje sąsajai izoliuoti naudojamas dvigubos iframe smėlio dėžės šablonas:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Kodėl naudojami du iframe?**

- Išorinis iframe veikia atskiroje kilmėje (prievade 8081), taip užkertant kelią tiesioginei
  prieigai prie hosto.
- Vidinis iframe gauna HTML per `srcdoc` ir jo galimybes riboja smėlio dėžės
  atributai.
- Pranešimai perduodami per išorinį iframe, kuris juos patikrina ir persiunčia.

Kilmės atskyrimas ir smėlio dėžės apribojimai sumažina prieigą prie hosto DOM.
Prieš pasitikėdami išorinės programos turiniu, peržiūrėkite pranešimų tikrinimą, CSP, leidžiamus išteklių domenus, autorizavimą
ir diegimo konfigūraciją.

## Trikčių šalinimas

Jei hostui nepavyksta prisijungti, patikrinkite, ar programų serveris veikia adresu
`http://127.0.0.1:3001/mcp` ir ar prievadai 8080 bei 8081 yra laisvi.
Jei sąsaja nepasirodo, patikrinkite įrankio rezultatą ir iš naujo sukurkite programų serverio
sąsają.

## Pasitikrinkite, ar supratote

Ar iframe apribojimai atstoja programos saugos priemonių peržiūrą? Ne.
Taip pat peržiūrėkite pranešimų tikrinimą, leidimus ir diegimo nustatymus.

## Santrauka

Hostas prisijungia prie MCP serverio ir atvaizduoja su juo susietą programos išteklių.

## Kas toliau

Grįžkite į [MCP Apps pamoką](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->