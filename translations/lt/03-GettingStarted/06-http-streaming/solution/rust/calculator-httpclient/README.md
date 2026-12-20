# Rust Streamable HTTP klientas

Ši pamoka skirta [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Paleiskite Rust klientą, kuris prisijungia prie atskiro vietinio skaičiuotuvo serverio.

## Ko išmoksite

Aptikti MCP įrankį per Streamable HTTP ir jį iškviesti.

## Būtinosios sąlygos

Naudokite oficialų Rust SDK `rmcp` 3.12.1 ir visą saugyklos kloną, kuriame yra
gretutinis serveris.
Naudokite Rust 1.100.1 (2024 leidimą).
Peržiūrėkite [Streamable HTTP pamoką](../../../README.md).

## -1- Paleiskite Streamable HTTP serverį

Šiame kliento kataloge atidarykite terminalą ir paleiskite:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Palikite serverio terminalą atidarytą. Atidarykite kitą terminalą šiame kliento kataloge
ir atlikite tolesnius veiksmus.

## -2- Įdiekite priklausomybes ir sukurkite projektą

```bash
cargo build --locked
```

## -3- Paleiskite pavyzdį

```bash
cargo run --locked
```

Klientas pateikia `add` įrankį ir nurodo `Result: 5`. Kita aptikimo
informacija priklauso nuo serverio.

Numatytasis galinis punktas yra `http://127.0.0.1:8000/mcp`. Norėdami pasirinkti kitą vietinį
serverį, nurodykite jo URL: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

Klientas aiškiai pasirenka aptikimo režimą. SDK siunčia protokolo
versiją ir kliento galimybes kiekvienos užklausos `_meta`, taip pat standartines
`Mcp-Method` ir `Mcp-Name` antraštes. Joks inicializavimo rankų paspaudimas ar seanso ID
nenaudojamas.

## -4- Išbandykite pavyzdį

```bash
cargo test --locked
```

Testas paleidžia šį klientą su vietine grįžtamojo ryšio testine aplinka ir patikrina tikruosius
užklausų metaduomenis ir antraštes, aptikimą, sąrašo sudarymą bei sudėtį.

## Ko išmokote

Aptikti įrankius per būsenos neturintį Streamable HTTP ir juos iškviesti.

## Trikčių šalinimas

Jei klientui nepavyksta prisijungti, patikrinkite, ar gretutinis serveris veikia URL adresu, kuris
nurodytas klientui, ir ar prievado nenaudoja kitas procesas.

## Pasitikrinkite, ar supratote

Ar HTTP klientas paleidžia serverį? Ne. Prieš paleisdami klientą, paleiskite serverį atskirame
terminale.

## Santrauka

Klientas aptinka skaičiuotuvo serverį per HTTP ir iškviečia jo įrankius.

## Kas toliau

Tęskite su [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->