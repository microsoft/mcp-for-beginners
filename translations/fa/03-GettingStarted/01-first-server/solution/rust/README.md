# سرور اول Rust

این درس مربوط به [مشخصات MCP نسخهٔ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

این نمونه از SDK رسمی Rust استفاده می‌کند `rmcp` 3.12.1.

یک سرور محلی Rust اجرا کنید که ابزاری برای جمع‌کردن ارائه می‌دهد.

## آنچه یاد می‌گیرید

سرور را از طریق stdio اجرا کنید و ابزار آن را بررسی کنید.

## پیش‌نیازها

از Rust نسخهٔ 1.100.1 استفاده کنید (نسخهٔ ۲۰۲۴)؛ به [rustup](https://rustup.rs/). بازرس
دستورها همچنین به [Node.js](https://nodejs.org/).
دستورهای زیر را از این پوشه اجرا کنید.
درس [سرور اول](../../README.md).

## -1- وابستگی‌ها را نصب و پروژه را بسازید

```bash
cargo build --locked
```

## -2- نمونه را اجرا کنید

```bash
cargo run --locked
```

سرور از انتقال stdio استفاده می‌کند و در stdin منتظر اتصال یک کلاینت می‌ماند. Cargo ممکن است
اطلاعات ساخت را چاپ کند. برای متوقف‌کردن آن، `Ctrl+C` را فشار دهید.

## -3- نمونه را آزمایش کنید

آزمایش‌های حسابی، کلاینت SDK رسمی و پروتکل خام را اجرا کنید:

```bash
cargo test --locked
```

کلاینت از `server/discover`استفاده می‌کند و سپس در هر
درخواست، `_meta`را می‌فرستد. به دست‌دهی اولیه‌سازی نیازی نیست. این آزمایش‌ها همچنین
`resultType`را بررسی می‌کنند، راهنمایی‌های حافظهٔ پنهان فهرست را می‌سنجند و ردشدن نسخهٔ پروتکل پشتیبانی‌نشده را بررسی می‌کنند.

### MCP Inspector نسخهٔ 2.18.0 را آماده کنید

دستورهای زیر از CLI ساخته‌شده از
[منبع رسمی Inspector نسخهٔ 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
استفاده می‌کنند. اگر بستهٔ npm متناظر در مخزن شما موجود نیست، آن را از کد منبع بسازید.
در پوشه‌ای جداگانه برای ابزارها، اجرا کنید:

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

در PowerShell، از [راهنمای ساخت از کد منبع](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
استفاده کنید و سپس `$env:INSPECTOR_CLI = $inspector`را تنظیم کنید. به‌جای `$env:INSPECTOR_CLI` در
زیر، از `"$INSPECTOR_CLI"` استفاده کنید و هر `\` انتهایی را با یک بک‌تیک جایگزین کنید.
پیش از اجرای دستورهای Inspector، به پوشهٔ نمونهٔ Rust برگردید.
Inspector محیط سرور را فیلتر می‌کند. برای نصب Rust محدود به نشست،
را منتقل کنید `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`و
`CARGO_TARGET_DIR` را نیز با استفاده از گزینه‌های تکرارشوندهٔ `-e KEY=VALUE` به‌طور صریح، پیش از `--`.

Inspector نسخهٔ خودش از سرور را اجرا می‌کند؛ بنابراین لازم نیست سروری را که
در مرحلهٔ ۲ اجرا کردید، همچنان روشن نگه دارید.

برای فهرست‌کردن ابزارها، اجرا کنید:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

باید ابزار `add` را با پارامترهای `a` و `b` ببینید.

برای فراخوانی ابزار، اجرا کنید:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

محتوای ابزار بازگشتی باید شامل `3` باشد و نشان دهد که خطایی در ابزار رخ نداده است.

Inspector محتوای ابزار را نمایش می‌دهد، نه پاکت کامل روی سیم را. آزمایش‌های خام
پروتکل، جداگانه `resultType: "complete"`را بررسی می‌کنند. گزینهٔ
`--protocol-era modern` پروتکل مبتنی بر کشف را انتخاب می‌کند.

## آنچه یاد گرفتید

یک ابزار ماشین‌حسابِ دارای نوع را از طریق stdio ارائه دهید و آن را با یک
درخواست MCP مستقل کشف کنید.

## عیب‌یابی

اگر Inspector نمی‌تواند سرور را اجرا کند، بررسی کنید که Rust و Cargo نصب شده باشند
و اینکه `cargo build --locked` در این پوشه با موفقیت اجرا شود.

## درک خود را بسنجید

آیا لازم است سرور مرحلهٔ ۲ همچنان در حال اجرا باشد؟ خیر. دستورهای
نمایش‌داده‌شدهٔ Inspector سرور خودشان را اجرا می‌کنند.

## خلاصه

Inspector سرور را اجرا می‌کند و ابزار جمع‌کردن آن را از طریق stdio فراخوانی می‌کند.

## گام بعدی

با [کلاینت اول خود](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->