# Rust क्याल्कुलेटर नमुना

यो पाठ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यो वैकल्पिक नमुना [तपाईंको पहिलो सर्भर](../../01-first-server/README.md)
र आधिकारिक Rust SDK प्रयोग गर्छ `rmcp` 3.12.1.

Rust 1.100.1 (edition 2024).

## तपाईंले के सिक्नुहुनेछ

स्थानीय क्याल्कुलेटर चलाउनुहोस् र यसले अमान्य भागलाई कसरी जनाउँछ भनेर पहिचान गर्नुहोस्।

## पूर्वापेक्षाहरू

माथिको पहिलो-सर्भर पाठ दोहोर्‍याउनुहोस् र Rust 1.100.1 प्रयोग गर्नुहोस्। Inspector लाई पनि
Node.js आवश्यक पर्छ।

यहाँ [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## स्थापना गर्नुहोस्

बाट `03-GettingStarted/samples/rust`, चलाउनुहोस्:

```bash
cargo build --locked
```

## चलाउनुहोस्

```bash
cargo run --locked
```

सर्भरले stdin मा क्लाइन्टको प्रतीक्षा गर्छ र stdout लाई प्रोटोकल सन्देशहरूका लागि राख्छ।
Stdio भनेको क्लाइन्टले प्रयोग गर्ने मानक-इनपुट र मानक-आउटपुट जडान हो।
क्लाइन्टहरूले प्रत्येक अनुरोधमा प्रोटोकल संस्करण र क्लाइन्टका क्षमताहरू समावेश गर्छन्,
त्यसैले प्रारम्भिक ह्यान्डशेक आवश्यक पर्दैन। क्लाइन्टले `server/discover`
सर्भरले के समर्थन गर्छ भनेर जान्न पहिले कल गर्न सक्छ, वा
`tools/list` पहिले साधारण अनुरोध पठाउन सक्छ; दुवै मान्य छन्।

## परीक्षण गर्नुहोस्

```bash
cargo test --locked
```

परीक्षणहरूले अंकगणित, शून्यले भाग, र
सर्भर पत्ता लगाउने, उपकरणहरूलाई निश्चित क्रममा सूचीबद्ध गर्ने र प्रत्येक उपकरणलाई कल गर्ने आधिकारिक SDK क्लाइन्ट समेट्छन्।
शून्यले भाग गर्दा उपकरण त्रुटि हुन्छ (`isError: true`), सफल पाठ परिणाम होइन।

स्रोतबाट बनाइएको Inspector 2.18.0 CLI तयार गर्नुहोस्,
[पहिलो सर्भरका निर्देशनहरू](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
उपकरण कल निरीक्षण गर्न, आधुनिक प्रोटोकल मोडमा चलाउनुहोस्:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

PowerShell मा, `$env:INSPECTOR_CLI` को सट्टा `"$INSPECTOR_CLI"` प्रयोग गर्नुहोस् र
अन्त्यको `\` लाई ब्याकटिकले बदल्नुहोस्।
जोडको परिणाममा यो समावेश हुनुपर्छ `5`.

## तपाईंले के सिक्नुभयो

stdio मार्फत विभिन्न प्रकारका धेरै उपकरणहरू उपलब्ध गराउनुहोस् र गणना त्रुटिहरू स्पष्ट रूपमा जनाउनुहोस्।

## आफ्नो बुझाइ जाँच्नुहोस्

भाजक शून्य हुँदा के हुन्छ? उपकरणले त्रुटि परिणाम फर्काउँछ।

## समस्या निवारण

सर्भर बिल्ड भएन भने, Rust र Cargo स्थापना भएका छन् कि छैनन् र
तपाईंले यस डाइरेक्टरीमा बिल्ड आदेश चलाउनुभएको छ कि छैन जाँच्नुहोस्।

## सारांश

स्थानीय सर्भरले अंकगणितीय उपकरणहरू उपलब्ध गराउँछ र शून्यले भाग गर्न दिँदैन।

## अब के गर्ने

जारी राख्नुहोस्: [तपाईंको पहिलो क्लाइन्ट](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->