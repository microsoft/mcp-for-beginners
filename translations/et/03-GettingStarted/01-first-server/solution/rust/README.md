# Rusti esimene server

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

See näidis kasutab ametlikku Rusti SDK-d `rmcp` 3.12.1.

Käivita kohalik Rusti server, mis pakub liitmistööriista.

## Mida õpid

Käivita server stdio kaudu ja tutvu selle tööriistaga.

## Eeltingimused

Kasuta Rusti versiooni 1.100.1 (väljaannet 2024); vt [rustup](https://rustup.rs/). Inspector
käsud nõuavad samuti [Node.js-i](https://nodejs.org/).
Käivita allolevad käsud sellest kataloogist.
Tutvu [esimese serveri õppetunniga](../../README.md).

## -1- Sõltuvuste paigaldamine ja projekti koostamine

```bash
cargo build --locked
```

## -2- Näidise käivitamine

```bash
cargo run --locked
```

Server kasutab stdio-transporti ja ootab klienti standardse sisendi kaudu. Cargo võib
väljastada koostamise teavet. Selle peatamiseks vajuta `Ctrl+C` .

## -3- Näidise testimine

Käivita aritmeetika-, ametliku SDK kliendi ja toorprotokolli testid:

```bash
cargo test --locked
```

Klient kasutab `server/discover`, seejärel saadab igas päringus versiooni ja võimalused
päringu `_meta`. Initsialiseerimise käepigistus pole vajalik. Testid kontrollivad ka
`resultType`, loendi vahemälunäpunäiteid ja toetamata protokolliversiooni tagasilükkamist.

### Valmistu MCP Inspector 2.18.0 kasutamiseks

Allolevad käsud kasutavad CLI-d, mis on koostatud
[ametliku Inspector 2.18.0 lähtekoodi põhjal](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Kui vastav npm-pakett pole sinu registris saadaval, koosta see lähtekoodist.
Käivita eraldi tööriistade kataloogis:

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

PowerShellis järgi [lähtekoodist koostamise juhendit](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
ja määra seejärel `$env:INSPECTOR_CLI = $inspector`. Kasuta `$env:INSPECTOR_CLI` selle asemel
allpool `"$INSPECTOR_CLI"` ja asenda iga lõpus oleva `\` tagurpidi ülakomaga.
Enne Inspectori käskude käivitamist naase Rusti näidise kataloogi.
Inspector filtreerib serveri keskkonnamuutujaid. Seansipõhise Rusti
paigalduse korral edasta `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`ja
`CARGO_TARGET_DIR` selgesõnaliselt, kasutades korduvaid `-e KEY=VALUE` suvandeid enne `--`.

Inspector käivitab serveri oma koopia, seega ei pea sa sammu 2 serverit
töös hoidma.

Tööriistade loetlemiseks käivita:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Näed `add` tööriista koos selle `a` ja `b` arvuliste parameetritega.

Tööriista käivitamiseks käivita:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Tagastatud tööriista sisu peaks sisaldama `3` ja näitama, et tööriistavigu ei esinenud.

Inspector kuvab tööriista sisu, mitte kogu juhtümbrist. Toorprotokolli
testid kontrollivad eraldi `resultType: "complete"`.
`--protocol-era modern` suvand valib avastamisel põhineva protokolli.

## Mida õppisid

Paku stdio kaudu tüübistatud kalkulaatoritööriista ja leia see
iseseisva MCP-päringu abil.

## Tõrkeotsing

Kui Inspector ei saa serverit käivitada, kontrolli, kas Rust ja Cargo on installitud
ning kas `cargo build --locked` toimib selles kataloogis.

## Kontrolli oma arusaamist

Kas Inspector vajab töötamiseks sammus 2 käivitatud serverit? Ei. Näidatud
Inspectori käsud käivitavad oma serveri.

## Kokkuvõte

Inspector käivitab serveri ja kutsub selle liitmistööriista stdio kaudu.

## Järgmisena

Jätka teemaga [sinu esimene klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->