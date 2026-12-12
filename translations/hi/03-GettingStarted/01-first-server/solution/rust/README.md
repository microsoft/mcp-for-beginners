# Rust का पहला सर्वर

यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

इस उदाहरण में आधिकारिक Rust SDK का उपयोग किया गया है `rmcp` 3.12.1.

एक स्थानीय Rust सर्वर चलाएँ जो जोड़ का टूल उपलब्ध कराता है।

## आप क्या सीखेंगे

stdio पर सर्वर शुरू करें और उसके टूल की जाँच करें।

## आवश्यकताएँ

Rust 1.100.1 का उपयोग करें (एडिशन 2024); देखें [rustup](https://rustup.rs/). Inspector
कमांड के लिए [Node.js](https://nodejs.org/).
नीचे दिए गए कमांड इस डायरेक्टरी से चलाएँ।
देखें [पहले सर्वर का पाठ](../../README.md).

## -1- निर्भरताएँ स्थापित करें और प्रोजेक्ट बनाएँ

```bash
cargo build --locked
```

## -2- उदाहरण चलाएँ

```bash
cargo run --locked
```

सर्वर stdio ट्रांसपोर्ट का उपयोग करता है और stdin पर क्लाइंट की प्रतीक्षा करता है। Cargo बिल्ड की जानकारी
दिखा सकता है। इसे रोकने के लिए `Ctrl+C` दबाएँ।

## -3- उदाहरण का परीक्षण करें

अंकगणित, आधिकारिक SDK क्लाइंट और रॉ प्रोटोकॉल परीक्षण चलाएँ:

```bash
cargo test --locked
```

क्लाइंट उपयोग करता है `server/discover`, फिर हर अनुरोध में संस्करण और क्षमताएँ भेजता है
अनुरोध के `_meta`. किसी initialization हैंडशेक की आवश्यकता नहीं है। परीक्षण यह भी जाँचते हैं
`resultType`, सूची कैश संकेतों की जाँच करते हैं और असमर्थित प्रोटोकॉल संस्करण को अस्वीकार करते हैं।

### MCP Inspector 2.18.0 तैयार करें

नीचे दिए गए कमांड, इससे बनाए गए CLI का उपयोग करते हैं
[आधिकारिक Inspector 2.18.0 स्रोत](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
यदि संबंधित npm पैकेज आपकी रजिस्ट्री में उपलब्ध नहीं है, तो स्रोत से बिल्ड करें।
एक अलग tools डायरेक्टरी में, चलाएँ:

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
फिर सेट करें `$env:INSPECTOR_CLI = $inspector`. उपयोग करें `$env:INSPECTOR_CLI` के स्थान
पर `"$INSPECTOR_CLI"` नीचे, और हर अंतिम `\` को backtick से बदलें।
Inspector कमांड चलाने से पहले Rust उदाहरण वाली डायरेक्टरी में लौटें।
Inspector सर्वर के परिवेश को फ़िल्टर करता है। सेशन-स्थानीय Rust
इंस्टॉलेशन के लिए, आगे भेजें `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, और
`CARGO_TARGET_DIR` बार-बार दिए गए `-e KEY=VALUE` विकल्पों के साथ स्पष्ट रूप से, उससे पहले `--`.

Inspector सर्वर की अपनी प्रति शुरू करता है, इसलिए आपको चरण 2 वाला सर्वर चालू
रखने की ज़रूरत नहीं है।

टूल सूचीबद्ध करने के लिए चलाएँ:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

आपको `add` टूल इसके `a` और `b` संख्या पैरामीटर के साथ दिखना चाहिए।

टूल चलाने के लिए यह कमांड दें:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

लौटाई गई टूल सामग्री में `3` शामिल होना चाहिए और यह बताना चाहिए कि टूल में कोई त्रुटि नहीं हुई।

Inspector टूल की सामग्री दिखाता है, पूरा wire envelope नहीं। रॉ
प्रोटोकॉल परीक्षण अलग से इसकी पुष्टि करते हैं `resultType: "complete"`.
`--protocol-era modern` विकल्प खोज-आधारित प्रोटोकॉल चुनता है।

## आपने क्या सीखा

stdio पर एक टाइप किया हुआ कैलकुलेटर टूल उपलब्ध कराएँ और उसे खोजें—एक
स्व-निहित MCP अनुरोध के साथ।

## समस्या निवारण

यदि Inspector सर्वर शुरू नहीं कर पाता, तो जाँचें कि Rust और Cargo स्थापित हैं
और `cargo build --locked` इस डायरेक्टरी में सफल होता है।

## अपनी समझ जाँचें

क्या Inspector को चरण 2 वाला सर्वर चालू रखने की आवश्यकता है? नहीं। दिखाए गए
Inspector कमांड अपना सर्वर स्वयं शुरू करते हैं।

## सारांश

Inspector सर्वर शुरू करता है और stdio पर उसके जोड़ टूल को कॉल करता है।

## आगे क्या

आगे जारी रखें [आपका पहला क्लाइंट](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->