# ម៉ាស៊ីនមេដំបូងដោយ Rust

មេរៀននេះផ្តោតលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

គំរូនេះប្រើ Rust SDK ផ្លូវការ `rmcp` 3.12.1.

ដំណើរការម៉ាស៊ីនមេ Rust ក្នុងមូលដ្ឋាន ដែលផ្តល់ឧបករណ៍បូក។

## អ្វីដែលអ្នកនឹងរៀន

ចាប់ផ្តើមម៉ាស៊ីនមេតាម stdio ហើយពិនិត្យឧបករណ៍របស់វា។

## តម្រូវការជាមុន

ប្រើ Rust 1.100.1 (edition 2024); សូមមើល [rustup](https://rustup.rs/). Inspector
ពាក្យបញ្ជាក៏ត្រូវការ [Node.js](https://nodejs.org/).
ដំណើរការពាក្យបញ្ជាខាងក្រោមពីថតនេះ។
មើល [មេរៀនម៉ាស៊ីនមេដំបូង](../../README.md).

## -1- ដំឡើងភាពអាស្រ័យ និងបង្កើតគម្រោង

```bash
cargo build --locked
```

## -2- ដំណើរការគំរូ

```bash
cargo run --locked
```

ម៉ាស៊ីនមេប្រើការដឹកជញ្ជូន stdio ហើយរង់ចាំម៉ាស៊ីនភ្ញៀវនៅលើ stdin។ Cargo អាច
បង្ហាញព័ត៌មានបង្កើត។ ចុច `Ctrl+C` ដើម្បីបញ្ឈប់វា។

## -3- សាកល្បងគំរូ

ដំណើរការតេស្តគណិតវិទ្យា តេស្តម៉ាស៊ីនភ្ញៀវ SDK ផ្លូវការ និងតេស្តពិធីការដើម៖

```bash
cargo test --locked
```

ម៉ាស៊ីនភ្ញៀវប្រើ `server/discover`, បន្ទាប់មកផ្ញើកំណែ និងសមត្ថភាពក្នុងរាល់
របស់សំណើ `_meta`. មិនចាំបាច់មានការចាប់ដៃចាប់ផ្តើមទេ។ តេស្តក៏ពិនិត្យ
`resultType`, ព័ត៌មានជំនួយឃ្លាំងសម្ងាត់នៃការរាយបញ្ជី និងការបដិសេធកំណែពិធីការដែលមិនគាំទ្រ។

### រៀបចំ MCP Inspector 2.18.0

ពាក្យបញ្ជាខាងក្រោមប្រើ CLI ដែលបានបង្កើតពី
[កូដប្រភព Inspector ផ្លូវការ 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
ប្រសិនបើកញ្ចប់ npm ដែលត្រូវគ្នាមិនមាននៅក្នុងបញ្ជីឈ្មោះកញ្ចប់របស់អ្នកទេ សូមបង្កើតពីកូដប្រភព។
ក្នុងថតឧបករណ៍ដាច់ដោយឡែកមួយ សូមដំណើរការ៖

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

ក្នុង PowerShell សូមប្រើ [មគ្គុទ្ទេសក៍បង្កើតពីកូដប្រភព](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
បន្ទាប់មកកំណត់ `$env:INSPECTOR_CLI = $inspector`. ប្រើ `$env:INSPECTOR_CLI` ជំនួស
ខាងក្រោម ហើយជំនួសរាល់ `"$INSPECTOR_CLI"` នៅខាងចុង `\` ដោយសញ្ញា backtick។
ត្រឡប់ទៅថតគំរូ Rust មុនពេលដំណើរការពាក្យបញ្ជា Inspector។
Inspector ត្រងបរិស្ថានរបស់ម៉ាស៊ីនមេ។ សម្រាប់ការដំឡើង Rust ក្នុងសម័យប្រើប្រាស់នីមួយៗ
បញ្ជូនបន្ត `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, និង
`CARGO_TARGET_DIR` យ៉ាងច្បាស់ដោយប្រើ `-e KEY=VALUE` ជម្រើសម្តងហើយម្តងទៀត មុន `--`.

Inspector ចាប់ផ្តើមច្បាប់ចម្លងម៉ាស៊ីនមេដោយខ្លួនឯង ដូច្នេះអ្នកមិនចាំបាច់ទុកម៉ាស៊ីនមេដែល
បានចាប់ផ្តើមក្នុងជំហានទី 2 ឱ្យដំណើរការទេ។

ដើម្បីរាយបញ្ជីឧបករណ៍ សូមដំណើរការ៖

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

អ្នកគួរតែឃើញឧបករណ៍ `add` ដែលមានប៉ារ៉ាម៉ែត្រ `a` និង `b` ជាលេខ។

ដើម្បីហៅឧបករណ៍ សូមដំណើរការ៖

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

ខ្លឹមសារឧបករណ៍ដែលបានត្រឡប់មកវិញគួរតែមាន `3` ហើយបញ្ជាក់ថាមិនមានកំហុសឧបករណ៍ទេ។

Inspector បង្ហាញខ្លឹមសារឧបករណ៍ មិនមែនស្រោមសំបុត្រទិន្នន័យទាំងមូលតាមខ្សែទំនាក់ទំនងទេ។ តេស្តពិធីការដើម
ផ្ទៀងផ្ទាត់ដាច់ដោយឡែកពីនេះ `resultType: "complete"`. ជម្រើស
`--protocol-era modern` ជ្រើសរើសពិធីការដែលផ្អែកលើការស្វែងរក។

## អ្វីដែលអ្នកបានរៀន

ផ្តល់ឧបករណ៍ម៉ាស៊ីនគិតលេខដែលមានប្រភេទទិន្នន័យកំណត់តាម stdio ហើយស្វែងរកវាដោយប្រើ
សំណើ MCP ដែលមានអ្វីៗគ្រប់យ៉ាងដោយខ្លួនឯង។

## ការដោះស្រាយបញ្ហា

ប្រសិនបើ Inspector មិនអាចចាប់ផ្តើមម៉ាស៊ីនមេបានទេ សូមពិនិត្យថាបានដំឡើង Rust និង Cargo ហើយ
ហើយថា `cargo build --locked` ដំណើរការជោគជ័យក្នុងថតនេះ។

## ពិនិត្យការយល់ដឹងរបស់អ្នក

តើ Inspector ត្រូវការឱ្យម៉ាស៊ីនមេពីជំហានទី 2 បន្តដំណើរការដែរឬទេ? ទេ។ ពាក្យបញ្ជា
Inspector ដែលបានបង្ហាញ ចាប់ផ្តើមម៉ាស៊ីនមេដោយខ្លួនឯង។

## សេចក្តីសង្ខេប

Inspector ចាប់ផ្តើមម៉ាស៊ីនមេ ហើយហៅឧបករណ៍បូករបស់វាតាម stdio។

## ជំហានបន្ទាប់

បន្តជាមួយ [ម៉ាស៊ីនភ្ញៀវដំបូងរបស់អ្នក](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->