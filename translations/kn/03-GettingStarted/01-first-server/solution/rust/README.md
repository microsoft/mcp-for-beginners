# Rust ಮೊದಲ ಸರ್ವರ್

ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸಿಕೊಳ್ಳುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಈ ಮಾದರಿಯಲ್ಲಿ ಅಧಿಕೃತ Rust SDK ಬಳಸಲಾಗಿದೆ `rmcp` 3.12.1.

ಸಂಕಲನ ಉಪಕರಣವನ್ನು ಒದಗಿಸುವ ಸ್ಥಳೀಯ Rust ಸರ್ವರ್ ಅನ್ನು ಚಲಾಯಿಸಿ.

## ನೀವು ಕಲಿಯುವ ವಿಷಯಗಳು

ಸರ್ವರ್ ಅನ್ನು stdio ಮೂಲಕ ಪ್ರಾರಂಭಿಸಿ, ಅದರ ಉಪಕರಣವನ್ನು ಪರಿಶೀಲಿಸಿ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

Rust 1.100.1 ಬಳಸಿ (ಆವೃತ್ತಿ 2024); ನೋಡಿ [rustup](https://rustup.rs/). ಇನ್‌ಸ್ಪೆಕ್ಟರ್
ಆಜ್ಞೆಗಳಿಗೂ ಅಗತ್ಯವಿದೆ [Node.js](https://nodejs.org/).
ಈ ಡೈರೆಕ್ಟರಿಯಿಂದ ಕೆಳಗಿನ ಆಜ್ಞೆಗಳನ್ನು ಚಲಾಯಿಸಿ.
ಪರಿಶೀಲಿಸಿ [first-server ಪಾಠವನ್ನು](../../README.md).

## -1- ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ, ಪ್ರಾಜೆಕ್ಟ್ ನಿರ್ಮಿಸಿ

```bash
cargo build --locked
```

## -2- ಮಾದರಿಯನ್ನು ಚಲಾಯಿಸಿ

```bash
cargo run --locked
```

ಸರ್ವರ್ stdio ಸಾರಿಗೆಯನ್ನು ಬಳಸುತ್ತದೆ ಮತ್ತು stdin ನಲ್ಲಿ ಕ್ಲೈಂಟ್‌ಗಾಗಿ ಕಾಯುತ್ತದೆ. Cargo ನಿರ್ಮಾಣದ ಮಾಹಿತಿಯನ್ನು
ಮುದ್ರಿಸಬಹುದು. ಅದನ್ನು ನಿಲ್ಲಿಸಲು `Ctrl+C` ಒತ್ತಿರಿ.

## -3- ಮಾದರಿಯನ್ನು ಪರೀಕ್ಷಿಸಿ

ಅಂಕಗಣಿತ, ಅಧಿಕೃತ SDK ಕ್ಲೈಂಟ್ ಮತ್ತು ಕಚ್ಚಾ ಪ್ರೋಟೋಕಾಲ್ ಪರೀಕ್ಷೆಗಳನ್ನು ಚಲಾಯಿಸಿ:

```bash
cargo test --locked
```

ಕ್ಲೈಂಟ್ ಬಳಸುವುದು `server/discover`ನಂತರ ಪ್ರತಿ
ವಿನಂತಿಯ `_meta`. ಪ್ರಾರಂಭಿಕ ಹಸ್ತಲಾಘವದ ಅಗತ್ಯವಿಲ್ಲ. ಪರೀಕ್ಷೆಗಳು ಇದನ್ನೂ ಪರಿಶೀಲಿಸುತ್ತವೆ:
`resultType`, ಪಟ್ಟಿಯ ಸಂಗ್ರಹ ಸೂಚನೆಗಳು ಮತ್ತು ಬೆಂಬಲಿಸದ ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿಯ ನಿರಾಕರಣೆ.

### MCP Inspector 2.18.0 ಅನ್ನು ಸಿದ್ಧಪಡಿಸಿ

ಕೆಳಗಿನ ಆಜ್ಞೆಗಳು ಇದರಿಂದ ನಿರ್ಮಿಸಲಾದ CLI ಅನ್ನು ಬಳಸುತ್ತವೆ
[ಅಧಿಕೃತ Inspector 2.18.0 ಮೂಲ ಕೋಡ್](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
ಹೊಂದಾಣಿಕೆಯಾಗುವ npm ಪ್ಯಾಕೇಜ್ ನಿಮ್ಮ ರಿಜಿಸ್ಟ್ರಿಯಲ್ಲಿ ಲಭ್ಯವಿಲ್ಲದಿದ್ದರೆ, ಮೂಲ ಕೋಡ್‌ನಿಂದ ನಿರ್ಮಿಸಿ.
ಪ್ರತ್ಯೇಕ tools ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ಈ ಆಜ್ಞೆಯನ್ನು ಚಲಾಯಿಸಿ:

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

PowerShell ನಲ್ಲಿ, ಇದನ್ನು ಬಳಸಿ [ಮೂಲ-ನಿರ್ಮಾಣ ಮಾರ್ಗದರ್ಶಿ](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
ನಂತರ ಹೊಂದಿಸಿ `$env:INSPECTOR_CLI = $inspector`. ಬದಲಿಗೆ ಬಳಸಿ `$env:INSPECTOR_CLI` ಸ್ಥಾನದಲ್ಲಿ
ಇದರ `"$INSPECTOR_CLI"` ಕೆಳಗೆ, ಮತ್ತು ಕೊನೆಯಲ್ಲಿ ಬರುವ ಪ್ರತಿಯೊಂದು `\` ಅನ್ನು ಬ್ಯಾಕ್‌ಟಿಕ್‌ನಿಂದ ಬದಲಾಯಿಸಿ.
Inspector ಆಜ್ಞೆಗಳನ್ನು ಚಲಾಯಿಸುವ ಮೊದಲು Rust ಮಾದರಿ ಡೈರೆಕ್ಟರಿಗೆ ಹಿಂತಿರುಗಿ.
Inspector ಸರ್ವರ್‌ನ ಪರಿಸರವನ್ನು ಫಿಲ್ಟರ್ ಮಾಡುತ್ತದೆ. ಸೆಷನ್‌ಗೆ ಮಾತ್ರ ಅನ್ವಯಿಸುವ Rust
ಸ್ಥಾಪನೆಗಾಗಿ, ಮುಂದಕ್ಕೆ ಕಳುಹಿಸಿ `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, ಮತ್ತು
`CARGO_TARGET_DIR` ಪುನರಾವರ್ತಿತ ಆಯ್ಕೆಗಳೊಂದಿಗೆ ಸ್ಪಷ್ಟವಾಗಿ `-e KEY=VALUE` ಆಯ್ಕೆಗಳ ಮೊದಲು `--`.

Inspector ಸರ್ವರ್‌ನ ತನ್ನದೇ ಪ್ರತಿಯನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ ಹಂತ 2ರಲ್ಲಿ ಪ್ರಾರಂಭಿಸಿದ ಸರ್ವರ್ ಅನ್ನು
ಚಾಲನೆಯಲ್ಲಿಡುವ ಅಗತ್ಯವಿಲ್ಲ.

ಉಪಕರಣಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಲು ಈ ಆಜ್ಞೆಯನ್ನು ಚಲಾಯಿಸಿ:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

ನೀವು ಇದನ್ನು ನೋಡಬೇಕು: `add` ಉಪಕರಣ, ಅದರ `a` ಮತ್ತು `b` ಸಂಖ್ಯಾ ನಿಯತಾಂಕಗಳು.

ಉಪಕರಣವನ್ನು ಕರೆಯಲು ಈ ಆಜ್ಞೆಯನ್ನು ಚಲಾಯಿಸಿ:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

ಹಿಂದಿರುಗಿದ ಉಪಕರಣದ ವಿಷಯದಲ್ಲಿ ಇದು ಇರಬೇಕು: `3` ಮತ್ತು ಯಾವುದೇ ಉಪಕರಣದ ದೋಷವಿಲ್ಲ ಎಂದು ಸೂಚಿಸಬೇಕು.

Inspector ಸಂಪೂರ್ಣ wire envelope ಅನ್ನು ಅಲ್ಲ, ಉಪಕರಣದ ವಿಷಯವನ್ನು ತೋರಿಸುತ್ತದೆ. ಕಚ್ಚಾ
ಪ್ರೋಟೋಕಾಲ್ ಪರೀಕ್ಷೆಗಳು ಪ್ರತ್ಯೇಕವಾಗಿ ಇದನ್ನು ಪರಿಶೀಲಿಸುತ್ತವೆ: `resultType: "complete"`.
`--protocol-era modern` ಆಯ್ಕೆಯು ಅನ್ವೇಷಣೆ-ಆಧಾರಿತ ಪ್ರೋಟೋಕಾಲ್ ಅನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ.

## ನೀವು ಕಲಿತದ್ದು

stdio ಮೂಲಕ ಟೈಪ್ ಮಾಡಲಾದ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಉಪಕರಣವನ್ನು ಒದಗಿಸಿ, ಅದನ್ನು ಸ್ವಯಂ ಒಳಗೊಂಡ
MCP ವಿನಂತಿಯೊಂದಿಗೆ ಅನ್ವೇಷಿಸಿ.

## ದೋಷನಿವಾರಣೆ

Inspector ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಲು ಸಾಧ್ಯವಾಗದಿದ್ದರೆ, Rust ಮತ್ತು Cargo ಸ್ಥಾಪಿತವಾಗಿವೆ ಎಂದು ಪರಿಶೀಲಿಸಿ
ಮತ್ತು `cargo build --locked` ಈ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ಯಶಸ್ವಿಯಾಗಿ ಚಲಾಯಿಸಲ್ಪಡುತ್ತದೆ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ.

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಹಂತ 2ರ ಸರ್ವರ್ ಅನ್ನು ಚಾಲನೆಯಲ್ಲಿಡಬೇಕೇ Inspector ಗೆ? ಇಲ್ಲ. ತೋರಿಸಿರುವ
Inspector ಆಜ್ಞೆಗಳು ತಮ್ಮದೇ ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತವೆ.

## ಸಾರಾಂಶ

Inspector ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ, stdio ಮೂಲಕ ಅದರ ಸಂಕಲನ ಉಪಕರಣವನ್ನು ಕರೆಯುತ್ತದೆ.

## ಮುಂದೇನು

ಮುಂದುವರಿಯಿರಿ [ನಿಮ್ಮ ಮೊದಲ ಕ್ಲೈಂಟ್‌ನೊಂದಿಗೆ](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->