# Rust ಮೊದಲ ಸರ್ವರ್

ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಈ ಮಾದರಿ ಅಧಿಕೃತ Rust SDK ಅನ್ನು ಬಳಸುತ್ತದೆ `rmcp` 3.12.1.

ಸಂಕಲನ ಸಾಧನವನ್ನು ಒದಗಿಸುವ ಸ್ಥಳೀಯ Rust ಸರ್ವರ್ ಅನ್ನು ರನ್ ಮಾಡಿ.

## ನೀವು ಕಲಿಯುವ ವಿಷಯಗಳು

stdio ಮೂಲಕ ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ, ಅದರ ಸಾಧನವನ್ನು ಪರಿಶೀಲಿಸಿ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

Rust 1.100.1 ಬಳಸಿ (edition 2024); ನೋಡಿ [rustup](https://rustup.rs/). Inspector
ಆಜ್ಞೆಗಳಿಗೂ [Node.js](https://nodejs.org/).
ಕೆಳಗಿನ ಆಜ್ಞೆಗಳನ್ನು ಈ ಡೈರೆಕ್ಟರಿಯಿಂದ ರನ್ ಮಾಡಿ.
ಪರಿಶೀಲಿಸಿ [ಮೊದಲ ಸರ್ವರ್ ಪಾಠ](../../README.md).

## -1- ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ, ಪ್ರಾಜೆಕ್ಟ್ ಅನ್ನು ನಿರ್ಮಿಸಿ

```bash
cargo build --locked
```

## -2- ಮಾದರಿಯನ್ನು ರನ್ ಮಾಡಿ

```bash
cargo run --locked
```

ಸರ್ವರ್ stdio ಸಾರಿಗೆಯನ್ನು ಬಳಸುತ್ತದೆ ಮತ್ತು stdin ನಲ್ಲಿ ಕ್ಲೈಂಟ್‌ಗಾಗಿ ಕಾಯುತ್ತದೆ. Cargo ನಿರ್ಮಾಣದ ಮಾಹಿತಿಯನ್ನು
ಮುದ್ರಿಸಬಹುದು. ಅದನ್ನು ನಿಲ್ಲಿಸಲು `Ctrl+C` ಒತ್ತಿ.

## -3- ಮಾದರಿಯನ್ನು ಪರೀಕ್ಷಿಸಿ

ಅಂಕಗಣಿತ, ಅಧಿಕೃತ SDK ಕ್ಲೈಂಟ್ ಮತ್ತು ಕಚ್ಚಾ ಪ್ರೋಟೋಕಾಲ್ ಪರೀಕ್ಷೆಗಳನ್ನು ರನ್ ಮಾಡಿ:

```bash
cargo test --locked
```

ಕ್ಲೈಂಟ್ ಬಳಸುವುದು `server/discover`, ನಂತರ ಪ್ರತಿ
ವಿನಂತಿಯ `_meta`ಯಲ್ಲಿ ಆವೃತ್ತಿ ಮತ್ತು ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಕಳುಹಿಸುತ್ತದೆ. ಆರಂಭಿಕ ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಅಗತ್ಯವಿಲ್ಲ. ಪರೀಕ್ಷೆಗಳು ಇದನ್ನೂ ಪರಿಶೀಲಿಸುತ್ತವೆ:
`resultType`, ಕ್ಯಾಶ್ ಸೂಚನೆಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವುದು ಮತ್ತು ಬೆಂಬಲಿಸದ ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿಯ ನಿರಾಕರಣೆ.

### MCP Inspector 2.18.0 ಅನ್ನು ಸಿದ್ಧಪಡಿಸಿ

ಕೆಳಗಿನ ಆಜ್ಞೆಗಳು ಬಳಸುವ CLI ಅನ್ನು ನಿರ್ಮಿಸಿದ
[ಅಧಿಕೃತ Inspector 2.18.0 ಮೂಲ](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
ನಿಮ್ಮ ರಿಜಿಸ್ಟ್ರಿಯಲ್ಲಿ ಹೊಂದಾಣಿಕೆಯ npm ಪ್ಯಾಕೇಜ್ ಲಭ್ಯವಿಲ್ಲದಿದ್ದರೆ, ಮೂಲದಿಂದ ನಿರ್ಮಿಸಿ.
ಪ್ರತ್ಯೇಕ tools ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ, ಈ ಆಜ್ಞೆಯನ್ನು ರನ್ ಮಾಡಿ:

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

PowerShell ನಲ್ಲಿ, ಈ [ಮೂಲದಿಂದ ನಿರ್ಮಿಸುವ ಮಾರ್ಗದರ್ಶಿಯನ್ನು](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
ಬಳಸಿ, ನಂತರ ಹೊಂದಿಸಿ `$env:INSPECTOR_CLI = $inspector`. ಇದನ್ನು `$env:INSPECTOR_CLI` ಇದರ ಬದಲಿಗೆ
ಕೆಳಗೆ ಬಳಸಿ, ಮತ್ತು ಕೊನೆಯಲ್ಲಿ ಇರುವ ಪ್ರತಿಯೊಂದು `"$INSPECTOR_CLI"` ಅನ್ನು `\` ಬ್ಯಾಕ್‌ಟಿಕ್‌ನಿಂದ ಬದಲಾಯಿಸಿ.
Inspector ಆಜ್ಞೆಗಳನ್ನು ರನ್ ಮಾಡುವ ಮೊದಲು Rust ಮಾದರಿಯ ಡೈರೆಕ್ಟರಿಗೆ ಹಿಂತಿರುಗಿ.
Inspector ಸರ್ವರ್‌ನ ಪರಿಸರವನ್ನು ಫಿಲ್ಟರ್ ಮಾಡುತ್ತದೆ. ಸೆಷನ್‌ಗೆ ಮಾತ್ರ ಸೀಮಿತವಾದ Rust
ಸ್ಥಾಪನೆಗಾಗಿ, ರವಾನಿಸಿ `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, ಮತ್ತು
`CARGO_TARGET_DIR` ಆಯ್ಕೆಗಳನ್ನು ಪುನರಾವರ್ತಿಸಿ `-e KEY=VALUE` ಮೊದಲು `--`.

Inspector ಸರ್ವರ್‌ನ ತನ್ನದೇ ಪ್ರತಿಯನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ ನೀವು
ಹಂತ 2ರ ಸರ್ವರ್ ಅನ್ನು ಚಾಲನೆಯಲ್ಲಿಡುವ ಅಗತ್ಯವಿಲ್ಲ.

ಸಾಧನಗಳ ಪಟ್ಟಿಯನ್ನು ನೋಡಲು ಈ ಆಜ್ಞೆಯನ್ನು ರನ್ ಮಾಡಿ:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

ನೀವು `add` ಸಾಧನವನ್ನು ಅದರ `a` ಮತ್ತು `b` ಸಂಖ್ಯಾ ನಿಯತಾಂಕಗಳೊಂದಿಗೆ ನೋಡಬೇಕು.

ಸಾಧನವನ್ನು ಚಲಾಯಿಸಲು ಈ ಆಜ್ಞೆಯನ್ನು ರನ್ ಮಾಡಿ:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

ಹಿಂತಿರುಗಿಸಿದ ಸಾಧನದ ವಿಷಯದಲ್ಲಿ `3` ಇರಬೇಕು ಮತ್ತು ಯಾವುದೇ ಸಾಧನದ ದೋಷವಿಲ್ಲ ಎಂದು ಸೂಚಿಸಬೇಕು.

Inspector ಸಂಪೂರ್ಣ wire envelope ಅಲ್ಲ, ಸಾಧನದ ವಿಷಯವನ್ನು ತೋರಿಸುತ್ತದೆ. ಕಚ್ಚಾ
ಪ್ರೋಟೋಕಾಲ್ ಪರೀಕ್ಷೆಗಳು ಪ್ರತ್ಯೇಕವಾಗಿ ಇದನ್ನು ಪರಿಶೀಲಿಸುತ್ತವೆ `resultType: "complete"`.
`--protocol-era modern` ಆಯ್ಕೆಯು ಕಂಡುಹಿಡಿಯುವಿಕೆ ಆಧಾರಿತ ಪ್ರೋಟೋಕಾಲ್ ಅನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ.

## ನೀವು ಕಲಿತ ವಿಷಯಗಳು

stdio ಮೂಲಕ ಟೈಪ್ ಮಾಡಿದ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಸಾಧನವನ್ನು ಬಹಿರಂಗಪಡಿಸಿ, ಅದನ್ನು
ಸ್ವಯಂಪೂರ್ಣ MCP ವಿನಂತಿಯ ಮೂಲಕ ಪತ್ತೆಹಚ್ಚಿ.

## ದೋಷನಿವಾರಣೆ

Inspector ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಲಾಗದಿದ್ದರೆ, Rust ಮತ್ತು Cargo ಸ್ಥಾಪಿತವಾಗಿವೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ
ಮತ್ತು `cargo build --locked` ಈ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ಯಶಸ್ವಿಯಾಗಿ ನಡೆಯುತ್ತದೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ.

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

Inspector ಗೆ ಹಂತ 2ರ ಸರ್ವರ್ ಚಾಲನೆಯಲ್ಲಿರುವ ಅಗತ್ಯವಿದೆಯೇ? ಇಲ್ಲ. ತೋರಿಸಿರುವ
Inspector ಆಜ್ಞೆಗಳು ತಮ್ಮದೇ ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತವೆ.

## ಸಾರಾಂಶ

Inspector ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ, stdio ಮೂಲಕ ಅದರ ಸಂಕಲನ ಸಾಧನವನ್ನು ಕರೆಯುತ್ತದೆ.

## ಮುಂದೇನು

ಮುಂದುವರಿಯಿರಿ [ನಿಮ್ಮ ಮೊದಲ ಕ್ಲೈಂಟ್](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->