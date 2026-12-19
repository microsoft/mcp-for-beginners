# Rust ਪਹਿਲਾ ਸਰਵਰ

ਇਹ ਪਾਠ ਇਸ ਲਈ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਇਹ ਨਮੂਨਾ ਅਧਿਕਾਰਤ Rust SDK ਵਰਤਦਾ ਹੈ `rmcp` 3.12.1.

ਇੱਕ ਸਥਾਨਕ Rust ਸਰਵਰ ਚਲਾਓ ਜੋ ਜੋੜ ਕਰਨ ਵਾਲਾ ਟੂਲ ਉਪਲਬਧ ਕਰਵਾਉਂਦਾ ਹੈ।

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

ਸਰਵਰ ਨੂੰ stdio ਰਾਹੀਂ ਸ਼ੁਰੂ ਕਰੋ ਅਤੇ ਇਸਦੇ ਟੂਲ ਦੀ ਜਾਂਚ ਕਰੋ।

## ਪੂਰਵ-ਲੋੜਾਂ

Rust 1.100.1 ਵਰਤੋ (ਐਡੀਸ਼ਨ 2024); ਵੇਖੋ [rustup](https://rustup.rs/). Inspector
ਕਮਾਂਡਾਂ ਲਈ ਇਹ ਵੀ ਲੋੜੀਂਦਾ ਹੈ [Node.js](https://nodejs.org/).
ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਕਮਾਂਡਾਂ ਇਸ ਡਾਇਰੈਕਟਰੀ ਤੋਂ ਚਲਾਓ।
ਸਮੀਖਿਆ ਕਰੋ [ਪਹਿਲੇ-ਸਰਵਰ ਵਾਲਾ ਪਾਠ](../../README.md).

## -1- ਨਿਰਭਰਤਾਵਾਂ ਸਥਾਪਤ ਕਰੋ ਅਤੇ ਪ੍ਰੋਜੈਕਟ ਬਣਾਓ

```bash
cargo build --locked
```

## -2- ਨਮੂਨਾ ਚਲਾਓ

```bash
cargo run --locked
```

ਸਰਵਰ stdio ਟ੍ਰਾਂਸਪੋਰਟ ਵਰਤਦਾ ਹੈ ਅਤੇ stdin ਉੱਤੇ ਕਲਾਇੰਟ ਦੀ ਉਡੀਕ ਕਰਦਾ ਹੈ। Cargo ਸ਼ਾਇਦ
ਬਿਲਡ ਜਾਣਕਾਰੀ ਛਾਪੇ। ਇਸਨੂੰ ਰੋਕਣ ਲਈ ਦਬਾਓ `Ctrl+C` ।

## -3- ਨਮੂਨੇ ਦੀ ਜਾਂਚ ਕਰੋ

ਅੰਕਗਣਿਤ, ਅਧਿਕਾਰਤ SDK ਕਲਾਇੰਟ ਅਤੇ ਕੱਚੇ ਪ੍ਰੋਟੋਕੋਲ ਟੈਸਟ ਚਲਾਓ:

```bash
cargo test --locked
```

ਕਲਾਇੰਟ ਵਰਤਦਾ ਹੈ `server/discover`, ਫਿਰ ਹਰੇਕ
ਬੇਨਤੀ ਦੇ `_meta`ਵਿੱਚ ਵਰਜਨ ਅਤੇ ਸਮਰੱਥਾਵਾਂ ਭੇਜਦਾ ਹੈ। ਸ਼ੁਰੂਆਤੀ ਹੈਂਡਸ਼ੇਕ ਦੀ ਲੋੜ ਨਹੀਂ। ਟੈਸਟ ਇਹ ਵੀ ਜਾਂਚਦੇ ਹਨ
`resultType`, ਸੂਚੀ ਕੈਸ਼ ਸੰਕੇਤ, ਅਤੇ ਅਸਮਰਥਿਤ ਪ੍ਰੋਟੋਕੋਲ ਵਰਜਨ ਦੀ ਅਸਵੀਕ੍ਰਿਤੀ।

### MCP Inspector 2.18.0 ਤਿਆਰ ਕਰੋ

ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਕਮਾਂਡਾਂ ਇਸ ਤੋਂ ਬਣੇ CLI ਦੀ ਵਰਤੋਂ ਕਰਦੀਆਂ ਹਨ
[ਅਧਿਕਾਰਤ Inspector 2.18.0 ਸਰੋਤ](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
ਜੇ ਮੇਲ ਖਾਂਦਾ npm ਪੈਕੇਜ ਤੁਹਾਡੀ ਰਜਿਸਟਰੀ ਵਿੱਚ ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ ਸਰੋਤ ਤੋਂ ਬਣਾਓ।
ਇੱਕ ਵੱਖਰੀ tools ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ, ਚਲਾਓ:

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

PowerShell ਵਿੱਚ, ਵਰਤੋ [ਸਰੋਤ-ਬਿਲਡ ਗਾਈਡ](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
ਫਿਰ ਸੈੱਟ ਕਰੋ `$env:INSPECTOR_CLI = $inspector`. ਇਸ ਦੀ ਵਰਤੋਂ ਕਰੋ `$env:INSPECTOR_CLI` ਦੀ ਥਾਂ
ਹੇਠਾਂ `"$INSPECTOR_CLI"` ਅਤੇ ਅੰਤ ਵਿੱਚ ਆਉਣ ਵਾਲੇ ਹਰ `\` ਨੂੰ ਬੈਕਟਿਕ ਨਾਲ ਬਦਲੋ।
Inspector ਕਮਾਂਡਾਂ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ Rust ਨਮੂਨਾ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਵਾਪਸ ਜਾਓ।
Inspector ਸਰਵਰ ਦੇ ਵਾਤਾਵਰਣ ਨੂੰ ਫਿਲਟਰ ਕਰਦਾ ਹੈ। ਸੈਸ਼ਨ-ਸਥਾਨਕ Rust
ਇੰਸਟਾਲੇਸ਼ਨ ਲਈ, ਅੱਗੇ ਭੇਜੋ `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, ਅਤੇ
`CARGO_TARGET_DIR` ਨੂੰ ਵਾਰ-ਵਾਰ `-e KEY=VALUE` ਵਿਕਲਪਾਂ ਨਾਲ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ, ਇਸ ਤੋਂ ਪਹਿਲਾਂ `--`.

Inspector ਸਰਵਰ ਦੀ ਆਪਣੀ ਨਕਲ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਤੁਹਾਨੂੰ ਕਦਮ 2 ਵਾਲੇ ਸਰਵਰ ਨੂੰ ਚਲਦਾ ਰੱਖਣ ਦੀ ਲੋੜ ਨਹੀਂ
ਹੈ।

ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਵੇਖਣ ਲਈ ਚਲਾਓ:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

ਤੁਹਾਨੂੰ `add` ਟੂਲ ਇਸਦੇ `a` ਅਤੇ `b` ਨੰਬਰ ਪੈਰਾਮੀਟਰਾਂ ਨਾਲ ਦਿਖਣਾ ਚਾਹੀਦਾ ਹੈ।

ਟੂਲ ਚਲਾਉਣ ਲਈ ਇਹ ਚਲਾਓ:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

ਵਾਪਸ ਆਏ ਟੂਲ ਦੀ ਸਮੱਗਰੀ ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ `3` ਅਤੇ ਇਹ ਦਰਸਾਉਣਾ ਚਾਹੀਦਾ ਹੈ ਕਿ ਕੋਈ ਟੂਲ ਗਲਤੀ ਨਹੀਂ ਹੋਈ।

Inspector ਪੂਰੇ ਵਾਇਰ ਐਨਵਲਪ ਦੀ ਬਜਾਏ ਟੂਲ ਦੀ ਸਮੱਗਰੀ ਦਿਖਾਉਂਦਾ ਹੈ। ਕੱਚੇ
ਪ੍ਰੋਟੋਕੋਲ ਟੈਸਟ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਤਸਦੀਕ ਕਰਦੇ ਹਨ `resultType: "complete"`।
`--protocol-era modern` ਵਿਕਲਪ ਖੋਜ-ਅਧਾਰਿਤ ਪ੍ਰੋਟੋਕੋਲ ਚੁਣਦਾ ਹੈ।

## ਤੁਸੀਂ ਕੀ ਸਿੱਖਿਆ

stdio ਉੱਤੇ ਇੱਕ ਕਿਸਮ-ਨਿਰਧਾਰਤ ਕੈਲਕੁਲੇਟਰ ਟੂਲ ਉਪਲਬਧ ਕਰਵਾਓ ਅਤੇ ਇਸਨੂੰ
ਸਵੈ-ਨਿਹਿਤ MCP ਬੇਨਤੀ ਨਾਲ ਖੋਜੋ।

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

ਜੇ Inspector ਸਰਵਰ ਸ਼ੁਰੂ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਤਾਂ ਜਾਂਚੋ ਕਿ Rust ਅਤੇ Cargo ਸਥਾਪਤ ਹਨ
ਅਤੇ ਇਹ ਕਿ `cargo build --locked` ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਸਫਲਤਾਪੂਰਵਕ ਚਲਦਾ ਹੈ।

## ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

ਕੀ Inspector ਨੂੰ ਕਦਮ 2 ਵਾਲੇ ਸਰਵਰ ਦਾ ਚੱਲਦਾ ਰਹਿਣਾ ਲੋੜੀਂਦਾ ਹੈ? ਨਹੀਂ। ਦਿਖਾਈਆਂ ਗਈਆਂ
Inspector ਕਮਾਂਡਾਂ ਆਪਣੇ ਸਰਵਰ ਨੂੰ ਸ਼ੁਰੂ ਕਰਦੀਆਂ ਹਨ।

## ਸਾਰ

Inspector ਸਰਵਰ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ ਅਤੇ stdio ਉੱਤੇ ਇਸਦੇ ਜੋੜ ਟੂਲ ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ।

## ਅੱਗੇ ਕੀ

ਜਾਰੀ ਰੱਖੋ [ਆਪਣੇ ਪਹਿਲੇ ਕਲਾਇੰਟ ਨਾਲ](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->