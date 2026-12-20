# Rust ile ilk sunucu

Bu ders şunları hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu örnek resmi Rust SDK'sını kullanır `rmcp` 3.12.1.

Toplama aracı sunan yerel bir Rust sunucusu çalıştırın.

## Öğrenecekleriniz

Sunucuyu stdio üzerinden başlatın ve aracını inceleyin.

## Ön koşullar

Rust 1.100.1 kullanın (2024 sürümü); bkz. [rustup](https://rustup.rs/). Inspector
komutları ayrıca şunları gerektirir: [Node.js](https://nodejs.org/).
Aşağıdaki komutları bu dizinden çalıştırın.
Şu dersi inceleyin: [ilk sunucu dersi](../../README.md).

## -1- Bağımlılıkları yükleyin ve projeyi derleyin

```bash
cargo build --locked
```

## -2- Örneği çalıştırın

```bash
cargo run --locked
```

Sunucu stdio aktarımını kullanır ve stdin üzerinden bir istemci bekler. Cargo derleme bilgilerini
yazdırabilir. Durdurmak için `Ctrl+C` tuşuna basın.

## -3- Örneği test edin

Aritmetik, resmi SDK istemcisi ve ham protokol testlerini çalıştırın:

```bash
cargo test --locked
```

İstemci şunu kullanır: `server/discover`ardından her birinde sürüm ve yetenekleri gönderir
isteğinin `_meta`. Başlatma el sıkışması gerekmez. Testler ayrıca
`resultType`seçeneğini, liste önbelleği ipuçlarını ve desteklenmeyen bir protokol sürümünün reddedilmesini kontrol eder.

### MCP Inspector 2.18.0'ı hazırlayın

Aşağıdaki komutlar, şu kaynaktan derlenen CLI'ı kullanır:
[resmi Inspector 2.18.0 kaynak kodu](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Eşleşen npm paketi kayıt deponuzda yoksa kaynaktan derleyin.
Ayrı bir araçlar dizininde şunu çalıştırın:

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

PowerShell'de şunu kullanın: [kaynak koddan derleme kılavuzu](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
ardından şunu ayarlayın: `$env:INSPECTOR_CLI = $inspector`. Şunu kullanın: `$env:INSPECTOR_CLI` yerine
şunun `"$INSPECTOR_CLI"` aşağıda, ayrıca sondaki her `\` öğesini ters tırnakla değiştirin.
Inspector komutlarını çalıştırmadan önce Rust örnek dizinine geri dönün.
Inspector, sunucunun ortam değişkenlerini filtreler. Yalnızca oturum için yapılan bir Rust
kurulumunda şunu aktarın: `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, ayrıca
`CARGO_TARGET_DIR` şunu yinelenen `-e KEY=VALUE` seçenekleriyle açıkça belirtin; bu seçenekleri şundan önce yazın: `--`.

Inspector sunucunun kendi kopyasını başlatır; bu nedenle 2. adımdakini çalışır durumda tutmanız gerekmez.
çalışır durumda tutmanız gerekmez.

Araçları listelemek için şunu çalıştırın:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Şunu görmeniz gerekir: `add` aracını; onun `a` ve `b` sayı parametreleriyle birlikte.

Aracı çağırmak için şunu çalıştırın:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Döndürülen araç içeriği şunları içermeli: `3` ve araç hatası olmadığını belirtmelidir.

Inspector, tüm tel zarfını değil, araç içeriğini görüntüler. Ham
protokol testleri ayrıca şunu doğrular: `resultType: "complete"`.
`--protocol-era modern` seçeneği, keşif tabanlı protokolü seçer.

## Öğrendikleriniz

stdio üzerinden türü belirlenmiş bir hesap makinesi aracı sunun ve bunu kendi kendine yeten bir
MCP isteğiyle keşfedin.

## Sorun giderme

Inspector sunucuyu başlatamıyorsa Rust ve Cargo'nun kurulu olduğunu
ve `cargo build --locked` komutunun bu dizinde başarıyla çalıştığını kontrol edin.

## Anladığınızı kontrol edin

Inspector'ın 2. adımdaki sunucunun çalışmaya devam etmesine ihtiyacı var mı? Hayır. Gösterilen
Inspector komutları kendi sunucularını başlatır.

## Özet

Inspector sunucuyu başlatır ve stdio üzerinden toplama aracını çağırır.

## Sırada ne var?

Şununla devam edin: [ilk istemciniz](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->