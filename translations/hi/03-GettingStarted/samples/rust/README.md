# Rust कैलकुलेटर नमूना

यह पाठ इनके लिए है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यह वैकल्पिक नमूना इनके साथ है [आपका पहला सर्वर](../../01-first-server/README.md)
और आधिकारिक Rust SDK का उपयोग करता है `rmcp` 3.12.1.

Rust 1.100.1 का उपयोग करें (edition 2024).

## आप क्या सीखेंगे

एक स्थानीय कैलकुलेटर चलाएँ और पहचानें कि वह अमान्य भाग की सूचना कैसे देता है।

## पूर्वापेक्षाएँ

ऊपर दिए गए पहले-सर्वर पाठ की समीक्षा करें और Rust 1.100.1 का उपयोग करें। Inspector को भी
Node.js की आवश्यकता है।

यहाँ कैलकुलेटर वाला हिस्सा है [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

#[tool_router]
impl Calculator {
    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }

    #[tool(description = "Subtracts b from a")]
    async fn subtract(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a - b).to_string()
    }

    #[tool(description = "Multiply a with b")]
    async fn multiply(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a * b).to_string()
    }

    #[tool(description = "Divides a by b")]
    async fn divide(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> CallToolResult {
        if b == 0.0 {
            CallToolResult::error(vec![ContentBlock::text("Division by zero")])
        } else {
            CallToolResult::success(vec![ContentBlock::text((a / b).to_string())])
        }
    }
}
```

## इंस्टॉल करें

से `03-GettingStarted/samples/rust`, चलाएँ:

```bash
cargo build --locked
```

## चलाएँ

```bash
cargo run --locked
```

सर्वर stdin पर किसी क्लाइंट की प्रतीक्षा करता है और stdout को प्रोटोकॉल संदेशों के लिए सुरक्षित रखता है।
Stdio, क्लाइंट द्वारा उपयोग किया जाने वाला मानक-इनपुट और मानक-आउटपुट कनेक्शन है।
क्लाइंट हर अनुरोध में प्रोटोकॉल संस्करण और क्लाइंट की क्षमताएँ शामिल करते हैं,
इसलिए इनिशियलाइज़ेशन हैंडशेक की आवश्यकता नहीं होती। क्लाइंट यह कॉल कर सकता है `server/discover`
पहले यह जानने के लिए कि सर्वर किन चीज़ों का समर्थन करता है, या ऐसा सामान्य अनुरोध भेज सकता है, जैसे
`tools/list` पहले; दोनों मान्य हैं।

## परीक्षण करें

```bash
cargo test --locked
```

परीक्षणों में अंकगणित, शून्य से भाग देना, और आधिकारिक SDK क्लाइंट शामिल हैं, जो
सर्वर को खोजता है, टूल को निश्चित क्रम में सूचीबद्ध करता है, और हर टूल को कॉल करता है।
शून्य से भाग देना एक टूल त्रुटि है (`isError: true`), सफल टेक्स्ट परिणाम नहीं।

स्रोत से निर्मित Inspector 2.18.0 CLI तैयार करने के लिए, इनका उपयोग करें
[पहले सर्वर के निर्देश](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
किसी टूल कॉल की जाँच करने के लिए, आधुनिक प्रोटोकॉल मोड में चलाएँ:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

PowerShell में, इसके बजाय `$env:INSPECTOR_CLI` का उपयोग करें `"$INSPECTOR_CLI"` और
अंतिम `\` की जगह बैकटिक रखें।
जोड़ के परिणाम में यह शामिल होना चाहिए `5`.

## आपने क्या सीखा

stdio पर कई टाइप किए गए टूल उपलब्ध कराएँ और गणना की त्रुटियों की स्पष्ट सूचना दें।

## अपनी समझ जाँचें

जब भाजक शून्य हो, तो क्या होता है? टूल एक त्रुटि परिणाम लौटाता है।

## समस्या निवारण

यदि सर्वर बिल्ड नहीं होता, तो जाँचें कि Rust और Cargo इंस्टॉल हैं और
आपने बिल्ड कमांड इसी डायरेक्टरी में चलाया है।

## सारांश

स्थानीय सर्वर अंकगणित के टूल उपलब्ध कराता है और शून्य से भाग देने को अस्वीकार करता है।

## आगे क्या

जारी रखें [आपका पहला क्लाइंट](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->