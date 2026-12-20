# Pirmasis Rust serveris

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Šiame pavyzdyje naudojamas oficialus Rust SDK `rmcp` 3.12.1.

Paleiskite vietinį Rust serverį, kuriame pateikiamas sudėties įrankis.

## Ko išmoksite

Paleiskite serverį per stdio ir patikrinkite jo įrankį.

## Būtinosios sąlygos

Naudokite Rust 1.100.1 (2024 m. leidimą); žr. [rustup](https://rustup.rs/). Inspector
komandoms taip pat reikia [Node.js](https://nodejs.org/).
Vykdykite toliau pateiktas komandas iš šio katalogo.
Peržiūrėkite [pirmojo serverio pamoką](../../README.md).

## -1- Įdiekite priklausomybes ir sukurkite projektą

```bash
cargo build --locked
```

## -2- Paleiskite pavyzdį

```bash
cargo run --locked
```

Serveris naudoja stdio transportą ir laukia kliento stdin įvesties sraute. Cargo gali
pateikti kūrimo informaciją. Paspauskite `Ctrl+C` kad jį sustabdytumėte.

## -3- Išbandykite pavyzdį

Paleiskite aritmetikos, oficialaus SDK kliento ir neapdoroto protokolo testus:

```bash
cargo test --locked
```

Klientas naudoja `server/discover`, tada kiekvienos
užklausos `_meta`. Inicializavimo rankos paspaudimo nereikia. Testai taip pat patikrina
`resultType`, talpyklos užuominas ir nepalaikomos protokolo versijos atmetimą.

### Paruoškite MCP Inspector 2.18.0

Toliau pateiktose komandose naudojama CLI, sukurta iš
[oficialaus Inspector 2.18.0 pradinio kodo](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Jei atitinkamo npm paketo nėra jūsų registre, sukurkite jį iš pradinio kodo.
Atskirame įrankių kataloge vykdykite:

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

PowerShell aplinkoje naudokite [kūrimo iš pradinio kodo vadovą](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
tada nustatykite `$env:INSPECTOR_CLI = $inspector`. Naudokite `$env:INSPECTOR_CLI` vietoj
už `"$INSPECTOR_CLI"` toliau, o kiekvieną pabaigoje esantį `\` pakeiskite kabute.
Prieš vykdydami Inspector komandas, grįžkite į Rust pavyzdžio katalogą.
Inspector filtruoja serverio aplinką. Jei naudojate konkrečiai sesijai skirtą Rust
diegimą, perduokite `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, taip pat
`CARGO_TARGET_DIR` aiškiai, naudodami kelias `-e KEY=VALUE` parinktis prieš `--`.

Inspector paleidžia atskirą serverio egzempliorių, todėl nereikia palikti veikiančio egzemplioriaus
iš 2 veiksmo.

Norėdami išvardyti įrankius, vykdykite:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Turėtumėte matyti `add` įrankį su jo `a` ir `b` skaitiniais parametrais.

Norėdami iškviesti įrankį, vykdykite:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Grąžintame įrankio turinyje turėtų būti `3` ir nurodoma, kad įrankio klaidų nėra.

Inspector rodo įrankio turinį, o ne visą perdavimo apvalkalą. Neapdoroti
protokolo testai atskirai patikrina `resultType: "complete"`.
`--protocol-era modern` parinktis pasirenka aptikimu pagrįstą protokolą.

## Ko išmokote

Pateikite tipizuotą skaičiuotuvo įrankį per stdio ir aptikite jį naudodami
savarankišką MCP užklausą.

## Trikčių šalinimas

Jei Inspector nepavyksta paleisti serverio, patikrinkite, ar įdiegti Rust ir Cargo,
ir ar `cargo build --locked` šiame kataloge veikia.

## Pasitikrinkite, ką išmokote

Ar Inspector reikia, kad 2 veiksmo serveris veiktų? Ne. Pateiktos
Inspector komandos paleidžia savo serverį.

## Santrauka

Inspector paleidžia serverį ir per stdio iškviečia jo sudėties įrankį.

## Kas toliau

Tęskite su [savo pirmuoju klientu](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->