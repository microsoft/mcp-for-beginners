# Prvi strežnik v Rustu

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ta primer uporablja uradni SDK za Rust `rmcp` 3.12.1.

Zaženite lokalni strežnik v Rustu, ki ponuja orodje za seštevanje.

## Kaj se boste naučili

Zaženite strežnik prek stdio in preglejte njegovo orodje.

## Predpogoji

Uporabite Rust 1.100.1 (izdajo 2024); glejte [rustup](https://rustup.rs/). Inspector
Za ukaze potrebujete tudi [Node.js](https://nodejs.org/).
Spodnje ukaze zaženite iz tega imenika.
Oglejte si [lekcijo o prvem strežniku](../../README.md).

## -1- Namestite odvisnosti in zgradite projekt

```bash
cargo build --locked
```

## -2- Zaženite primer

```bash
cargo run --locked
```

Strežnik uporablja prenos stdio in čaka na odjemalca na standardnem vhodu. Cargo lahko
izpiše informacije o gradnji. Pritisnite `Ctrl+C` za zaustavitev.

## -3- Preizkusite primer

Zaženite teste za aritmetiko, odjemalca uradnega SDK-ja in surovi protokol:

```bash
cargo test --locked
```

Odjemalec uporabi `server/discover`, nato pa v parametrih vsake zahteve pošlje različico in zmožnosti
zahteve `_meta`. Začetno rokovanje ni potrebno. Testi preverijo tudi
`resultType`, namige za predpomnjenje na seznamu in zavrnitev nepodprte različice protokola.

### Pripravite MCP Inspector 2.18.0

Spodnji ukazi uporabljajo CLI, zgrajen iz
[uradne izvorne kode Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Če ustrezni paket npm ni na voljo v vašem registru, ga zgradite iz izvorne kode.
V ločenem imeniku za orodja zaženite:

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

V PowerShellu uporabite [navodila za gradnjo iz izvorne kode](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
in nato nastavite `$env:INSPECTOR_CLI = $inspector`. Uporabite `$env:INSPECTOR_CLI` namesto
spodaj in vsak zaključni `"$INSPECTOR_CLI"` zamenjajte `\` z naglasnim znamenjem za obratni poševnici.
Pred zagonom ukazov Inspector se vrnite v imenik vzorca Rust.
Inspector omeji okolje strežnika. Če je namestitev Rust namenjena samo trenutni seji,
posredujte `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`in
`CARGO_TARGET_DIR` izrecno z večkratnimi možnostmi `-e KEY=VALUE` pred `--`.

Inspector zažene lastno kopijo strežnika, zato vam ni treba pustiti delujočega strežnika
iz 2. koraka.

Če želite prikazati orodja, zaženite:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Prikazati bi se moralo orodje `add` z njegovima parametroma `a` in `b` za števila.

Če želite poklicati orodje, zaženite:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Vrnjena vsebina orodja bi morala vključevati `3` in označevati, da pri orodju ni prišlo do napake.

Inspector prikaže vsebino orodja, ne pa celotnega ovoja sporočila. Surovi
protokolni testi ločeno preverijo `resultType: "complete"`. Možnost
`--protocol-era modern` izbere protokol, ki temelji na odkrivanju.

## Kaj ste se naučili

Ponuja tipizirano orodje kalkulatorja prek stdio in ga odkrije z
samostojno zahtevo MCP.

## Odpravljanje težav

Če Inspector ne more zagnati strežnika, preverite, ali sta Rust in Cargo nameščena
in ali se `cargo build --locked` v tem imeniku uspešno izvede.

## Preverite svoje razumevanje

Ali mora strežnik iz 2. koraka ostati zagnan, da ga Inspector lahko uporablja? Ne. Prikazani ukazi
Inspector zaženejo svoj strežnik.

## Povzetek

Inspector zažene strežnik in prek stdio pokliče njegovo orodje za seštevanje.

## Kaj sledi

Nadaljujte z [svojim prvim odjemalcem](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->