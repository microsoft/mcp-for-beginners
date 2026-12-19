# Rust-এর প্রথম সার্ভার

এই পাঠটি লক্ষ্য করে [MCP স্পেসিফিকেশন 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

এই নমুনায় অফিসিয়াল Rust SDK ব্যবহার করা হয়েছে `rmcp` 3.12.1.

একটি স্থানীয় Rust সার্ভার চালান, যা একটি যোগের টুল প্রকাশ করে।

## আপনি যা শিখবেন

stdio ট্রান্সপোর্টের মাধ্যমে সার্ভার চালু করুন এবং এর টুল পরীক্ষা করুন।

## পূর্বশর্ত

Rust 1.100.1 ব্যবহার করুন (এডিশন ২০২৪); দেখুন [rustup](https://rustup.rs/). Inspector
কমান্ডের জন্য আরও প্রয়োজন [Node.js](https://nodejs.org/).
নিচের কমান্ডগুলো এই ডিরেক্টরি থেকে চালান।
পর্যালোচনা করুন [প্রথম-সার্ভার পাঠ](../../README.md).

## -1- নির্ভরতাগুলো ইনস্টল করুন এবং প্রজেক্টটি বিল্ড করুন

```bash
cargo build --locked
```

## -2- নমুনাটি চালান

```bash
cargo run --locked
```

সার্ভারটি stdio ট্রান্সপোর্ট ব্যবহার করে এবং stdin-এ কোনো ক্লায়েন্টের অপেক্ষায় থাকে। Cargo বিল্ড-সংক্রান্ত তথ্য
এটি থামাতে `Ctrl+C` চাপুন।

## -3- নমুনাটি পরীক্ষা করুন

গাণিতিক, অফিসিয়াল SDK ক্লায়েন্ট এবং raw protocol পরীক্ষা চালান:

```bash
cargo test --locked
```

ক্লায়েন্টটি ব্যবহার করে `server/discover`, এরপর প্রতিটি অনুরোধে সংস্করণ ও সক্ষমতা পাঠায়
অনুরোধে `_meta`. কোনো initialization handshake-এর প্রয়োজন নেই। পরীক্ষাগুলো আরও যাচাই করে
`resultType`, তালিকার ক্যাশে-সংক্রান্ত ইঙ্গিত এবং অসমর্থিত protocol version প্রত্যাখ্যান করা হয় কি না।

### MCP Inspector 2.18.0 প্রস্তুত করুন

নিচের কমান্ডগুলো CLI ব্যবহার করে, যা তৈরি করা হয়েছে
[অফিসিয়াল Inspector 2.18.0 সোর্স থেকে](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
আপনার রেজিস্ট্রিতে উপযুক্ত npm প্যাকেজটি না থাকলে, সোর্স থেকে বিল্ড করুন।
আলাদা একটি tools ডিরেক্টরিতে চালান:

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

PowerShell-এ, ব্যবহার করুন [সোর্স-বিল্ড নির্দেশিকা](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
তারপর সেট করুন `$env:INSPECTOR_CLI = $inspector`. এর জায়গায় ব্যবহার করুন `$env:INSPECTOR_CLI` এর পরিবর্তে
নিচের `"$INSPECTOR_CLI"` এবং প্রতিটি শেষের `\` একটি ব্যাকটিক দিয়ে প্রতিস্থাপন করুন।
Inspector-এর কমান্ড চালানোর আগে Rust নমুনার ডিরেক্টরিতে ফিরে যান।
Inspector সার্ভারের পরিবেশ ফিল্টার করে। সেশন-নির্দিষ্ট Rust
ইনস্টলেশনের জন্য, ফরোয়ার্ড করুন `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, এবং
`CARGO_TARGET_DIR` বারবার ব্যবহৃত `-e KEY=VALUE` অপশন দিয়ে স্পষ্টভাবে, `--`.

Inspector সার্ভারের নিজস্ব কপি চালায়, তাই আপনাকে ধাপ 2-এ চালু করা সার্ভারটি
চালু রাখতে হবে না।

টুলগুলোর তালিকা পেতে চালান:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

আপনার দেখা উচিত `add` টুলটি, যার আছে `a` এবং `b` সংখ্যাসূচক প্যারামিটার।

টুলটি চালু করতে চালান:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

ফেরত আসা টুলের কনটেন্টে থাকা উচিত `3` এবং এতে কোনো টুল-ত্রুটি নেই বলে নির্দেশ করা উচিত।

Inspector সম্পূর্ণ wire envelope নয়, টুলের কনটেন্ট দেখায়। raw
protocol পরীক্ষাগুলো আলাদাভাবে যাচাই করে `resultType: "complete"`.
`--protocol-era modern` অপশনটি discovery-ভিত্তিক protocol নির্বাচন করে।

## আপনি যা শিখেছেন

stdio-এর মাধ্যমে একটি টাইপযুক্ত ক্যালকুলেটর টুল প্রকাশ করুন এবং এটি খুঁজে বের করুন একটি
স্বয়ংসম্পূর্ণ MCP অনুরোধ দিয়ে।

## সমস্যা সমাধান

Inspector সার্ভার চালু করতে না পারলে, Rust ও Cargo ইনস্টল করা আছে কি না যাচাই করুন
এবং `cargo build --locked` এই ডিরেক্টরিতে সফলভাবে চলে কি না দেখুন।

## আপনার বোধগম্যতা যাচাই করুন

Inspector চালানোর জন্য কি ধাপ 2-এর সার্ভারটি চালু রাখা দরকার? না। দেখানো
Inspector কমান্ডগুলো নিজস্ব সার্ভার চালু করে।

## সারসংক্ষেপ

Inspector সার্ভার চালু করে এবং stdio-এর মাধ্যমে এর যোগের টুল চালায়।

## এরপর কী

এগিয়ে যান [আপনার প্রথম ক্লায়েন্ট](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->