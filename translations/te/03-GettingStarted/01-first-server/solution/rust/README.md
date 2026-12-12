# Rust మొదటి సర్వర్

ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఈ నమూనా అధికారిక Rust SDKను ఉపయోగిస్తుంది `rmcp` 3.12.1.

కూడిక సాధనాన్ని అందించే స్థానిక Rust సర్వర్‌ను అమలు చేయండి.

## మీరు ఏమి నేర్చుకుంటారు

సర్వర్‌ను stdio ద్వారా ప్రారంభించి, దాని సాధనాన్ని పరిశీలించండి.

## అవసరమైనవి

Rust 1.100.1ను ఉపయోగించండి (ఎడిషన్ 2024); చూడండి [rustup](https://rustup.rs/). Inspector
ఆదేశాలకు కూడా అవసరం [Node.js](https://nodejs.org/).
ఈ డైరెక్టరీ నుండి దిగువ ఆదేశాలను అమలు చేయండి.
సమీక్షించండి [మొదటి సర్వర్ పాఠం](../../README.md).

## -1- డిపెండెన్సీలను ఇన్‌స్టాల్ చేసి ప్రాజెక్ట్‌ను బిల్డ్ చేయండి

```bash
cargo build --locked
```

## -2- నమూనాను అమలు చేయండి

```bash
cargo run --locked
```

సర్వర్ stdio ట్రాన్స్‌పోర్ట్‌ను ఉపయోగిస్తుంది; stdinలో క్లయింట్ కోసం వేచి ఉంటుంది. Cargo బిల్డ్ సమాచారాన్ని
ముద్రించవచ్చు. దాన్ని ఆపడానికి `Ctrl+C` నొక్కండి.

## -3- నమూనాను పరీక్షించండి

అంకగణిత, అధికారిక SDK క్లయింట్, అలాగే ముడి ప్రోటోకాల్ పరీక్షలను అమలు చేయండి:

```bash
cargo test --locked
```

క్లయింట్ ఉపయోగించేది `server/discover`, ఆపై ప్రతి
అభ్యర్థనలోని `_meta`లో వెర్షన్, సామర్థ్యాలను పంపుతుంది. ప్రారంభీకరణ హ్యాండ్‌షేక్ అవసరం లేదు. పరీక్షలు వీటినీ తనిఖీ చేస్తాయి:
`resultType`, జాబితా కాష్ సూచనలు, అలాగే మద్దతు లేని ప్రోటోకాల్ వెర్షన్‌ను తిరస్కరించడం.

### MCP Inspector 2.18.0ను సిద్ధం చేయండి

దిగువ ఆదేశాలు దీని నుండి బిల్డ్ చేసిన CLIని ఉపయోగిస్తాయి
[అధికారిక Inspector 2.18.0 సోర్స్](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
మీ రిజిస్ట్రీలో సరిపోలే npm ప్యాకేజ్ అందుబాటులో లేకపోతే, సోర్స్ నుండి బిల్డ్ చేయండి.
వేరే tools డైరెక్టరీలో, ఇలా అమలు చేయండి:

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

PowerShellలో, దీన్ని ఉపయోగించండి [సోర్స్-బిల్డ్ మార్గదర్శి](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
తర్వాత సెట్ చేయండి `$env:INSPECTOR_CLI = $inspector`. దీనికి బదులుగా `$env:INSPECTOR_CLI` ఉపయోగించండి
క్రిందివాటికి `"$INSPECTOR_CLI"` మరియు చివరన ఉన్న ప్రతి `\` ను బ్యాక్‌టిక్‌తో భర్తీ చేయండి.
Inspector ఆదేశాలను అమలు చేయడానికి ముందు Rust నమూనా డైరెక్టరీకి తిరిగి వెళ్లండి.
Inspector సర్వర్ పర్యావరణాన్ని ఫిల్టర్ చేస్తుంది. సెషన్‌కు మాత్రమే వర్తించే Rust
ఇన్‌స్టాలేషన్ కోసం, ఫార్వర్డ్ చేయండి `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, మరియు
`CARGO_TARGET_DIR` ప్రత్యేకంగా, పునరావృత `-e KEY=VALUE` ఎంపికలతో, దీనికి ముందు `--`.

Inspector సర్వర్‌కి చెందిన మరో ప్రతిని స్వయంగా ప్రారంభిస్తుంది కాబట్టి, దశ 2లో ప్రారంభించిన దాన్ని
అమలులో ఉంచాల్సిన అవసరం లేదు.

సాధనాలను జాబితా చేయడానికి ఇలా అమలు చేయండి:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

మీకు `add` సాధనం, దాని `a` మరియు `b` సంఖ్యా పరామితులు కనిపించాలి.

సాధనాన్ని అమలు చేయడానికి ఇలా అమలు చేయండి:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

తిరిగి వచ్చిన సాధన కంటెంట్‌లో `3` ఉండాలి; అలాగే సాధనంలో ఎలాంటి లోపం లేదని సూచించాలి.

Inspector పూర్తి వైర్ ఎన్వలప్‌ను కాకుండా, సాధన కంటెంట్‌ను చూపుతుంది. ముడి
ప్రోటోకాల్ పరీక్షలు విడిగా దీన్ని ధృవీకరిస్తాయి `resultType: "complete"`.
`--protocol-era modern` ఎంపిక డిస్కవరీ-ఆధారిత ప్రోటోకాల్‌ను ఎంచుకుంటుంది.

## మీరు నేర్చుకున్నది

stdio ద్వారా టైప్ చేసిన కాలిక్యులేటర్ సాధనాన్ని అందించి, దాన్ని ఒక
స్వయం-సమగ్ర MCP అభ్యర్థనతో కనుగొనడం.

## సమస్య పరిష్కారం

Inspector సర్వర్‌ను ప్రారంభించలేకపోతే, Rust మరియు Cargo ఇన్‌స్టాల్ అయ్యాయో లేదో తనిఖీ చేయండి
మరియు `cargo build --locked` ఈ డైరెక్టరీలో విజయవంతంగా అమలవుతుందో లేదో చూడండి.

## మీ అవగాహనను తనిఖీ చేయండి

Inspectorకు దశ 2లోని సర్వర్‌ను అమలులో ఉంచాల్సిన అవసరముందా? లేదు. చూపించిన
Inspector ఆదేశాలు తమ సొంత సర్వర్‌ను ప్రారంభిస్తాయి.

## సారాంశం

Inspector సర్వర్‌ను ప్రారంభించి, stdio ద్వారా దాని కూడిక సాధనాన్ని పిలుస్తుంది.

## తర్వాత ఏమిటి

కొనసాగించండి [మీ మొదటి క్లయింట్](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->