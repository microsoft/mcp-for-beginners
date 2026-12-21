# Seva ya kwanza ya Rust

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mfano huu unatumia SDK rasmi ya Rust `rmcp` 3.12.1.

Endesha seva ya Rust ya ndani inayotoa zana ya kujumlisha.

## Utajifunza nini

Anzisha seva kupitia stdio na ukague zana yake.

## Mahitaji ya awali

Tumia Rust 1.100.1 (edition 2024); tazama [rustup](https://rustup.rs/). Inspector
amri zake pia zinahitaji [Node.js](https://nodejs.org/).
Endesha amri zilizo hapa chini kutoka kwenye saraka hii.
Pitia [somo la seva ya kwanza](../../README.md).

## -1- Sakinisha vitegemezi na ujenge mradi

```bash
cargo build --locked
```

## -2- Endesha mfano

```bash
cargo run --locked
```

Seva hutumia usafirishaji wa stdio na husubiri mteja kwenye stdin. Cargo inaweza
kuchapisha maelezo ya ujenzi. Bonyeza `Ctrl+C` ili kuisimamisha.

## -3- Jaribu mfano

Endesha majaribio ya hesabu, ya mteja rasmi wa SDK, na ya itifaki ghafi:

```bash
cargo test --locked
```

Mteja hutumia `server/discover`, kisha hutuma toleo na uwezo katika kila
ombi `_meta`. Hakuna mazungumzo ya kuanzisha yanayohitajika. Majaribio pia hukagua
`resultType`, vidokezo vya akiba ya orodha, na kukataliwa kwa toleo la itifaki lisilotumika.

### Andaa MCP Inspector 2.18.0

Amri zilizo hapa chini hutumia CLI iliyojengwa kutoka kwenye
[msimbo chanzo rasmi wa Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Ikiwa kifurushi kinacholingana cha npm hakipatikani kwenye sajili yako, jenga kutoka kwenye msimbo chanzo.
Katika saraka tofauti ya zana, endesha:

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

Katika PowerShell, tumia [mwongozo wa kujenga kutoka kwenye msimbo chanzo](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
kisha weka `$env:INSPECTOR_CLI = $inspector`. Tumia `$env:INSPECTOR_CLI` badala ya
ya `"$INSPECTOR_CLI"` iliyo hapa chini, na ubadilishe kila `\` kwa alama ya backtick.
Rudi kwenye saraka ya mfano wa Rust kabla ya kuendesha amri za Inspector.
Inspector huchuja mazingira ya seva. Kwa usakinishaji wa Rust unaotumika kwenye kipindi hiki, pitisha
pitisha `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, na
`CARGO_TARGET_DIR` waziwazi kwa kutumia chaguo za `-e KEY=VALUE` kabla ya `--`.

Inspector huanzisha nakala yake yenyewe ya seva, kwa hivyo huhitaji kuiacha ile
ya hatua ya 2 ikiendelea kufanya kazi.

Ili kuorodhesha zana, endesha:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Unapaswa kuona zana ya `add` iliyo na vigezo vyake vya `a` na `b` nambari.

Ili kuita zana, endesha:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Maudhui ya zana yaliyorejeshwa yanapaswa kujumuisha `3` na kuonyesha kuwa hakuna hitilafu ya zana.

Inspector huonyesha maudhui ya zana, si bahasha kamili ya mawasiliano ya itifaki. Majaribio ya itifaki ghafi huthibitisha kando
Majaribio ya itifaki ghafi huthibitisha kando `resultType: "complete"`. Chaguo la
`--protocol-era modern` huchagua itifaki inayotegemea ugunduzi.

## Umejifunza nini

Toa zana ya kikokotoo chenye aina maalum kupitia stdio na uigundue kwa kutumia ombi la MCP
linalojitosheleza.

## Utatuzi wa matatizo

Ikiwa Inspector haiwezi kuanzisha seva, hakikisha kwamba Rust na Cargo zimesakinishwa
na kwamba `cargo build --locked` inafanikiwa katika saraka hii.

## Jipime

Je, Inspector inahitaji seva ya hatua ya 2 iendelee kufanya kazi? Hapana. Amri za Inspector zilizoonyeshwa
huanzisha seva yao wenyewe.

## Muhtasari

Inspector huanzisha seva na kuita zana yake ya kujumlisha kupitia stdio.

## Nini kinafuata

Endelea na [mteja wako wa kwanza](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->