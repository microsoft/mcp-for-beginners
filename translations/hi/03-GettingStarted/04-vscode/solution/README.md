# VS Code कॉन्फ़िगरेशन का उदाहरण

यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

VS Code में Copilot के लिए एक स्थानीय सर्वर कॉन्फ़िगर करें, फिर पुराने
एडिटर-प्रबंधित कॉन्फ़िगरेशन फ़ॉर्मेट से इसकी तुलना करें।

## आप क्या सीखेंगे

एक stdio सर्वर जोड़ें और टूल कॉल का परिणाम जाँचें।

## आवश्यकताएँ

Copilot के साथ VS Code और [TypeScript first server](../../01-first-server/solution/typescript/README.md)
का उपयोग करें, जिसे पूरे repository clone में बनाया गया है।

## Copilot का मौजूदा सेटअप

बनाएँ [TypeScript first server](../../01-first-server/solution/typescript/README.md).
Copilot सत्र में चलाएँ **MCP: Add Server**, चुनें **Command (stdio)**,
और दर्ज करें `node` इसके बाद बनाए गए फ़ाइल का निरपेक्ष पथ दें `build/index.js`.
इसका नाम `hello-mcp` और चुनें **Global** > **Copilot Global**. Copilot से कहें
कि वह इसका `add` टूल इस्तेमाल करे और टूल का परिणाम जाँचे। पूरे चरणों के लिए देखें [पाठ](../README.md)
।

## पुराने कॉन्फ़िगरेशन का उदाहरण

नीचे दिया गया कॉन्फ़िगरेशन, हटाए जा चुके
Local harness के लिए एक पुराना एडिटर-प्रबंधित उदाहरण है। पात्र प्रविष्टियाँ Copilot को फ़ॉरवर्ड की जा सकती हैं, लेकिन
.NET उदाहरण में Local-विशिष्ट इनपुट प्रॉम्प्ट को फ़ॉरवर्ड नहीं किया जा सकता। देखें
[कॉन्फ़िगरेशन संदर्भ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
इसका फिर से उपयोग करने से पहले।

### पुराना एडिटर-प्रबंधित mcp.json

संदर्भ के लिए यह फ़ाइल इस्तेमाल करें, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json)। इसे उस `.vscode` फ़ोल्डर में कॉपी करें, जिसे आप VS Code में खोलते हैं।

अपने सर्वर की ओर संकेत करने के लिए सर्वर प्रविष्टि को आवश्यकतानुसार बदलें, जिसमें उसे चलाने का पूरा कमांड भी शामिल हो। निरपेक्ष पथ या `${workspaceFolder}`: उदाहरण के लिए, सापेक्ष पथ जैसे `build/index.js` तभी काम करता है, जब आपने खोला गया workspace सर्वर का अपना फ़ोल्डर हो।

ऊपर संदर्भित उदाहरण फ़ाइल में सर्वर प्रविष्टि इस तरह दिखती है। यह मानती है कि आपने इस repository को workspace के रूप में खोला है और TypeScript सर्वर को [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript)से शुरू करती है, इसलिए पहले उस सर्वर को बनाएँ:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

आपको GitHub repository का रूट दर्ज करना पड़ सकता है, जिसे कमांड से प्राप्त किया जा सकता है, `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

node.js प्रविष्टि इसे चलाने के अनुरूप है `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`। .NET प्रविष्टि इसके बजाय `${workspaceFolder}` का उपयोग करने पर भी काम करती है `${input:repository-root}` जब आपने repository को workspace के रूप में खोला हो।

- इस सर्वर प्रविष्टि को अपने सर्वर की फ़ाइल के स्थान के अनुसार या अपने चुने हुए runtime और सर्वर के स्थान के आधार पर सर्वर शुरू करने के लिए आवश्यकतानुसार बदलें।

## पुराने सर्वर की सुविधाओं का उपयोग करें

- क्लिक करें `play` आइकन पर, जोड़ने के बाद *mcp.json* को *.vscode* फ़ोल्डर में,

    ध्यान दें कि उपलब्ध टूल की संख्या बढ़ने पर टूलिंग आइकन बदल जाता है। टूलिंग आइकन GitHub Copilot में चैट फ़ील्ड के ठीक ऊपर होता है।

## पुराने इंटरफ़ेस में कोई टूल चलाएँ

- अपनी चैट विंडो में ऐसा प्रॉम्प्ट टाइप करें, जो आपके टूल के विवरण से मेल खाता हो। उदाहरण के लिए, टूल चलाने के लिए `add` "add 3 to 20" जैसा कुछ टाइप करें।

    आपको चैट टेक्स्ट बॉक्स के ऊपर एक टूल दिखाई देना चाहिए, जिसे चुनकर चलाया जा सकता है, जैसा कि इस चित्र में दिखाया गया है:

    ![पहले के चैट इंटरफ़ेस में, add टूल चलाने की अनुमति माँगी जा रही है।](../../../../../translated_images/hi/vscode-agent.d5a0e0b897331060.webp)

    टूल चुनने पर संख्यात्मक परिणाम "23" आना चाहिए, यदि आपका प्रॉम्प्ट पहले बताए गए जैसा था।

## समस्या निवारण

यदि Copilot सर्वर शुरू नहीं कर सकता, तो जाँचें कि सर्वर बनाया गया है और
कॉन्फ़िगर किया गया निरपेक्ष पथ इस ओर संकेत करता है `build/index.js`.

## अपनी समझ जाँचें

किसे `${workspaceFolder}` एडिटर-प्रबंधित उदाहरण में संदर्भित करता है? यह वह
फ़ोल्डर है जिसे आपने VS Code में खोला था, इसलिए सर्वर का पथ उस
फ़ोल्डर के सापेक्ष होना चाहिए। Copilot का मूल कॉन्फ़िगरेशन एक अलग फ़ॉर्मेट इस्तेमाल करता है।

## सारांश

Copilot का मौजूदा सेटअप और पुराना एडिटर-प्रबंधित कॉन्फ़िगरेशन सर्वर पंजीकृत करने के लिए अलग-अलग
फ़ॉर्मेट इस्तेमाल करते हैं।

## आगे क्या करें

आगे बढ़ें [stdio ट्रांसपोर्ट](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->