# पहला Rust सर्वर

यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

इस नमूने में आधिकारिक Rust SDK का उपयोग किया गया है `rmcp` 3.12.1.

एक स्थानीय Rust सर्वर चलाएँ जो जोड़ का एक टूल उपलब्ध कराता है।

## आप क्या सीखेंगे

stdio पर सर्वर शुरू करें और उसके टूल की जाँच करें।

## पूर्वापेक्षाएँ

Rust 1.100.1 का उपयोग करें (एडिशन 2024); देखें [rustup](https://rustup.rs/). Inspector
कमांड के लिए यह भी आवश्यक है [Node.js](https://nodejs.org/).
नीचे दिए गए कमांड इस डायरेक्टरी से चलाएँ।
देखें [पहला-सर्वर पाठ](../../README.md).

## -1- निर्भरताएँ इंस्टॉल करें और प्रोजेक्ट बनाएँ

```bash
cargo build --locked
```

## -2- नमूना चलाएँ

```bash
cargo run --locked
```

सर्वर stdio ट्रांसपोर्ट का उपयोग करता है और stdin पर क्लाइंट की प्रतीक्षा करता है। Cargo शायद
बिल्ड की जानकारी प्रिंट करे। इसे रोकने के लिए `Ctrl+C` दबाएँ।

## -3- नमूने का परीक्षण करें

अंकगणित, आधिकारिक SDK क्लाइंट और रॉ प्रोटोकॉल परीक्षण चलाएँ:

```bash
cargo test --locked
```

क्लाइंट उपयोग करता है `server/discover`, फिर प्रत्येक में संस्करण और क्षमताएँ भेजता है
अनुरोध के `_meta`। किसी initialization handshake की आवश्यकता नहीं है। परीक्षण यह भी जाँचते हैं
`resultType`, सूची के कैश संकेत, और असमर्थित प्रोटोकॉल संस्करण को अस्वीकार करना।

### MCP Inspector 2.18.0 तैयार करें

नीचे दिए गए कमांड, इससे बनाए गए CLI का उपयोग करते हैं
[आधिकारिक Inspector 2.18.0 स्रोत](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
यदि आपके रजिस्ट्री में मेल खाने वाला npm पैकेज उपलब्ध न हो, तो स्रोत से बिल्ड करें।
एक अलग tools डायरेक्टरी में यह चलाएँ:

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

PowerShell में, इसका उपयोग करें [स्रोत-बिल्ड मार्गदर्शिका](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
फिर सेट करें `$env:INSPECTOR_CLI = $inspector`। उपयोग करें `$env:INSPECTOR_CLI` की जगह
का `"$INSPECTOR_CLI"` नीचे, और अंत में आने वाले हर `\` की जगह बैकटिक लगाएँ।
Inspector कमांड चलाने से पहले Rust नमूना डायरेक्टरी में लौटें।
Inspector सर्वर के परिवेश को फ़िल्टर करता है। सत्र-स्थानीय Rust
इंस्टॉलेशन के लिए, आगे भेजें `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, और
`CARGO_TARGET_DIR` इसे बार-बार दिए गए `-e KEY=VALUE` विकल्पों के साथ स्पष्ट रूप से, इससे पहले कि `--`.

Inspector सर्वर की अपनी प्रति शुरू करता है, इसलिए आपको उस प्रति को
चरण 2 से चालू रखने की आवश्यकता नहीं है।

टूल सूचीबद्ध करने के लिए चलाएँ:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

आपको `add` टूल, उसके `a` और `b` संख्या वाले पैरामीटर दिखाई देने चाहिए।

टूल को चलाने के लिए यह कमांड चलाएँ:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

लौटाई गई टूल सामग्री में `3` शामिल होना चाहिए और यह बताना चाहिए कि कोई टूल त्रुटि नहीं हुई।

Inspector टूल सामग्री दिखाता है, पूरा वायर एनवेलप नहीं। रॉ
प्रोटोकॉल परीक्षण अलग से सत्यापित करते हैं `resultType: "complete"`।
`--protocol-era modern` विकल्प खोज-आधारित प्रोटोकॉल चुनता है।

## आपने क्या सीखा

stdio पर एक टाइपयुक्त कैलकुलेटर टूल उपलब्ध कराएँ और उसे एक
स्व-निहित MCP अनुरोध से खोजें।

## समस्या निवारण

यदि Inspector सर्वर शुरू नहीं कर पाता, तो जाँचें कि Rust और Cargo इंस्टॉल हैं
और `cargo build --locked` इस डायरेक्टरी में सफल होता है।

## अपनी समझ जाँचें

क्या Inspector को चरण 2 वाला सर्वर चालू रखना आवश्यक है? नहीं। दिखाए गए
Inspector कमांड अपना सर्वर स्वयं शुरू करते हैं।

## सारांश

Inspector सर्वर शुरू करता है और stdio पर उसका जोड़ वाला टूल चलाता है।

## आगे क्या

आगे बढ़ें [अपने पहले क्लाइंट के साथ](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->