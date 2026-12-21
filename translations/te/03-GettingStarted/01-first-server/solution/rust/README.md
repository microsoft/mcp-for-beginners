# Rust మొదటి సర్వర్

ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఈ నమూనా అధికారిక Rust SDKను ఉపయోగిస్తుంది `rmcp` 3.12.1.

స్థానిక Rust సర్వర్‌ను నడిపి, అది కూడిక సాధనాన్ని అందుబాటులో ఉంచేలా చేయండి.

## మీరు నేర్చుకునేది

సర్వర్‌ను stdio ద్వారా ప్రారంభించి, దాని సాధనాన్ని పరిశీలించండి.

## ముందస్తు అవసరాలు

Rust 1.100.1 ఉపయోగించండి (edition 2024); చూడండి [rustup](https://rustup.rs/). Inspector
ఆదేశాలకు కూడా అవసరం [Node.js](https://nodejs.org/).
ఈ డైరెక్టరీ నుంచి దిగువ ఆదేశాలను అమలు చేయండి.
సమీక్షించండి [మొదటి-సర్వర్ పాఠం](../../README.md).

## -1- ఆధారితాలను ఇన్‌స్టాల్ చేసి ప్రాజెక్ట్‌ను బిల్డ్ చేయండి

```bash
cargo build --locked
```

## -2- నమూనాను అమలు చేయండి

```bash
cargo run --locked
```

సర్వర్ stdio రవాణాను ఉపయోగిస్తుంది, stdinలో క్లయింట్ కోసం వేచి ఉంటుంది. Cargo బహుశా
బిల్డ్ సమాచారాన్ని ముద్రిస్తుంది. దాన్ని ఆపడానికి `Ctrl+C` నొక్కండి.

## -3- నమూనాను పరీక్షించండి

గణితం, అధికారిక SDK క్లయింట్, మరియు raw protocol పరీక్షలను అమలు చేయండి:

```bash
cargo test --locked
```

క్లయింట్ ఉపయోగించేది `server/discover`, ఆపై ప్రతి
అభ్యర్థనలోని `_meta`. ప్రారంభీకరణ హ్యాండ్‌షేక్ అవసరం లేదు. పరీక్షలు వీటినీ తనిఖీ చేస్తాయి
`resultType`, జాబితా కాష్ సూచనలు, మరియు మద్దతు లేని protocol సంస్కరణను తిరస్కరించడం.

### MCP Inspector 2.18.0ను సిద్ధం చేయండి

దిగువ ఆదేశాలు దీనితో బిల్డ్ చేసిన CLIను ఉపయోగిస్తాయి
[అధికారిక Inspector 2.18.0 సోర్స్](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
సరిపోలే npm ప్యాకేజీ మీ రిజిస్ట్రీలో అందుబాటులో లేకపోతే, సోర్స్ నుంచి బిల్డ్ చేయండి.
ప్రత్యేక tools డైరెక్టరీలో, అమలు చేయండి:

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

PowerShellలో, ఉపయోగించండి [సోర్స్-బిల్డ్ గైడ్](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
ఆపై సెట్ చేయండి `$env:INSPECTOR_CLI = $inspector`. వీటి `$env:INSPECTOR_CLI` బదులుగా
ను ఉపయోగించండి `"$INSPECTOR_CLI"` కింద, ప్రతి చివర ఉన్న `\` ను backtickతో భర్తీ చేయండి.
Inspector ఆదేశాలను అమలు చేయడానికి ముందు Rust నమూనా డైరెక్టరీకి తిరిగి వెళ్లండి.
Inspector సర్వర్ యొక్క environmentను ఫిల్టర్ చేస్తుంది. సెషన్‌కు మాత్రమే చెందిన Rust
ఇన్‌స్టాలేషన్ కోసం, ఫార్వర్డ్ చేయండి `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, మరియు
`CARGO_TARGET_DIR` పునరావృత `-e KEY=VALUE` ఎంపికలతో స్పష్టంగా, ముందు `--`.

Inspector సర్వర్ యొక్క స్వంత కాపీని ప్రారంభిస్తుంది, కాబట్టి మీరు దశ 2లోని సర్వర్‌ను నడుస్తూనే
ఉంచాల్సిన అవసరం లేదు.

సాధనాలను జాబితా చేయడానికి అమలు చేయండి:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

మీరు చూడాల్సింది `add` సాధనం, దాని `a` మరియు `b` సంఖ్యా పరామితులతో.

సాధనాన్ని పిలవడానికి అమలు చేయండి:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

తిరిగి వచ్చిన సాధన కంటెంట్‌లో `3` ఉండాలి మరియు సాధన లోపం లేదని సూచించాలి.

Inspector సాధన కంటెంట్‌ను చూపిస్తుంది, పూర్తి wire envelopeను కాదు. raw
protocol పరీక్షలు విడిగా ధృవీకరిస్తాయి `resultType: "complete"`. ఆ
`--protocol-era modern` ఎంపిక discovery-based protocolను ఎంచుకుంటుంది.

## మీరు నేర్చుకున్నది

stdio ద్వారా రకం నిర్దేశించిన calculator సాధనాన్ని అందించి, దాన్ని ఒక
స్వయం-పూర్తి MCP అభ్యర్థనతో కనుగొనండి.

## సమస్య పరిష్కారం

Inspector సర్వర్‌ను ప్రారంభించలేకపోతే, Rust మరియు Cargo ఇన్‌స్టాల్ అయ్యాయో లేదో తనిఖీ చేయండి
మరియు `cargo build --locked` ఈ డైరెక్టరీలో విజయవంతంగా నడుస్తుందో లేదో తనిఖీ చేయండి.

## మీ అవగాహనను తనిఖీ చేసుకోండి

Inspectorకు దశ 2లోని సర్వర్ నడుస్తూనే ఉండాలా? లేదు. చూపిన
Inspector ఆదేశాలు వాటి స్వంత సర్వర్‌ను ప్రారంభిస్తాయి.

## సారాంశం

Inspector సర్వర్‌ను ప్రారంభించి, stdio ద్వారా దాని కూడిక సాధనాన్ని పిలుస్తుంది.

## తర్వాత ఏమిటి

కొనసాగించండి [మీ మొదటి క్లయింట్](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->