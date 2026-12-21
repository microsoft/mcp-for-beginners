# Rust कॅल्क्युलेटर नमुना

हा धडा लक्ष्य करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

हा पर्यायी नमुना [तुमच्या पहिल्या सर्व्हरच्या धड्यासोबत येतो](../../01-first-server/README.md)
आणि अधिकृत Rust SDK वापरतो `rmcp` 3.12.1.

Rust 1.100.1 वापरा (आवृत्ती 2024).

## तुम्ही काय शिकाल

स्थानिक कॅल्क्युलेटर चालवा आणि चुकीच्या भागाकाराची नोंद तो कशी करतो ते ओळखा.

## पूर्वतयारी

वरील पहिल्या-सर्व्हरचा धडा पाहा आणि Rust 1.100.1 वापरा. Inspector साठी
Node.js आवश्यक आहे.

येथे कॅल्क्युलेटरचा भाग आहे [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## इन्स्टॉल करा

पासून `03-GettingStarted/samples/rust`, हे चालवा:

```bash
cargo build --locked
```

## चालवा

```bash
cargo run --locked
```

सर्व्हर stdin वर क्लायंटची वाट पाहतो आणि stdout प्रोटोकॉल संदेशांसाठी राखून ठेवतो.
Stdio हे क्लायंटद्वारे वापरले जाणारे standard-input आणि standard-output कनेक्शन आहे.
क्लायंट प्रत्येक विनंतीमध्ये प्रोटोकॉल आवृत्ती आणि क्लायंटची क्षमता समाविष्ट करतात,
त्यामुळे initialization handshake ची गरज नसते. क्लायंट `server/discover`
सर्व्हर काय समर्थित करतो हे जाणून घेण्यासाठी आधी कॉल करू शकतो किंवा यासारखी सामान्य विनंती पाठवू शकतो
`tools/list` आधी; दोन्ही वैध आहेत.

## चाचणी करा

```bash
cargo test --locked
```

चाचण्यांमध्ये अंकगणित, शून्याने भागाकार आणि अधिकृत SDK क्लायंट समाविष्ट आहेत. हा क्लायंट
सर्व्हर शोधतो, साधनांची क्रमवार यादी दाखवतो आणि प्रत्येक साधनाला कॉल करतो.
शून्याने भागाकार ही साधनातील त्रुटी आहे (`isError: true`)यशस्वी मजकूर परिणाम नाही.

स्रोतापासून तयार केलेला Inspector 2.18.0 CLI तयार करा; यासाठी वापरा
[पहिल्या सर्व्हरच्या सूचना](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
साधनाचा कॉल तपासण्यासाठी, आधुनिक प्रोटोकॉल मोडमध्ये हे चालवा:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

PowerShell मध्ये, वापरा `$env:INSPECTOR_CLI` ऐवजी `"$INSPECTOR_CLI"` आणि
शेवटचा `\` बॅकटिकने बदला.
बेरीजच्या परिणामात हे असावे `5`.

## तुम्ही काय शिकलात

stdio वर अनेक प्रकार-निर्दिष्ट साधने उपलब्ध करा आणि गणनेतील त्रुटी स्पष्टपणे नोंदवा.

## तुमची समज तपासा

भाजक शून्य असल्यास काय होते? साधन त्रुटीचा परिणाम परत करते.

## समस्या निवारण

सर्व्हर तयार होत नसल्यास, Rust आणि Cargo इन्स्टॉल आहेत आणि
तुम्ही बिल्ड कमांड या डिरेक्टरीमध्ये चालवली आहे याची खात्री करा.

## सारांश

स्थानिक सर्व्हर अंकगणिताची साधने उपलब्ध करतो आणि शून्याने भागाकार नाकारतो.

## पुढे काय

पुढे सुरू ठेवा [तुमच्या पहिल्या क्लायंटसह](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->