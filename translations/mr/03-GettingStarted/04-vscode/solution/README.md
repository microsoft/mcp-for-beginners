# VS Code कॉन्फिगरेशनचे उदाहरण

हा धडा याला लक्ष्य करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

VS Code मध्ये Copilot साठी स्थानिक सर्व्हर कॉन्फिगर करा, नंतर जुन्या
संपादक-व्यवस्थापित कॉन्फिगरेशन स्वरूपाशी तुलना करा.

## तुम्ही काय शिकाल

stdio सर्व्हर जोडा आणि टूल कॉलचा परिणाम तपासा.

## पूर्वअट

Copilot सह VS Code आणि [TypeScript first server](../../01-first-server/solution/typescript/README.md)
पूर्ण repository clone मध्ये तयार केलेला.

## Copilot चे सध्याचे सेटअप

तयार करा [TypeScript first server](../../01-first-server/solution/typescript/README.md).
Copilot सत्रात, चालवा **MCP: Add Server**, निवडा **Command (stdio)**,
आणि प्रविष्ट करा `node` त्यानंतर तयार केलेल्या `build/index.js`.
त्याला नाव द्या `hello-mcp` आणि निवडा **Global** > **Copilot Global**. Copilot ला विचारा
त्याचे `add` टूल वापरण्यास आणि टूलचा परिणाम तपासण्यास. संपूर्ण पायऱ्यांसाठी [धडा](../README.md)
पहा.

## जुन्या कॉन्फिगरेशनचे उदाहरण

खालील कॉन्फिगरेशन हे नापसंत केलेल्या
Local harness साठीचे जुने संपादक-व्यवस्थापित उदाहरण आहे. पात्र नोंदी Copilot कडे पाठवता येतात, परंतु
.NET उदाहरणातील Local-विशिष्ट इनपुट प्रॉम्प्ट पाठवता येत नाही. पहा
[कॉन्फिगरेशन संदर्भ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
ते पुन्हा वापरण्यापूर्वी.

### जुने संपादक-व्यवस्थापित mcp.json

संदर्भासाठी वापरायची ही फाइल आहे, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). ती एका `.vscode` VS Code मध्ये उघडलेल्या workspace मधील folder मध्ये कॉपी करा.

सर्व्हरची नोंद आवश्यकतेनुसार बदला, त्यात तो चालवण्यासाठीची संपूर्ण कमांड समाविष्ट करा. निरपेक्ष पथ वापरा किंवा `${workspaceFolder}`: यासारखा सापेक्ष पथ `build/index.js` फक्त तेव्हाच कार्य करतो जेव्हा तुम्ही उघडलेला workspace हा सर्व्हरचा स्वतःचा folder असतो.

वर उल्लेख केलेल्या उदाहरणातील फाइलमध्ये सर्व्हरची नोंद अशी दिसते. यात तुम्ही हे repository workspace म्हणून उघडले आहे असे गृहीत धरले आहे आणि TypeScript सर्व्हर येथून सुरू होतो [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), म्हणून तो सर्व्हर आधी build करा:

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

तुम्हाला GitHub repository चे root प्रविष्ट करावे लागू शकते; ते या कमांडद्वारे मिळवता येते, `git rev-parse --show-toplevel`.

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

node.js नोंद खालीलप्रमाणे चालवण्याशी संबंधित आहे `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`.NET नोंद याऐवजी `${workspaceFolder}` वापरूनही कार्य करते `${input:repository-root}` जेव्हा तुम्ही repository workspace म्हणून उघडले असेल.

- तुमची सर्व्हर फाइल कुठे आहे किंवा निवडलेल्या runtime आणि सर्व्हरच्या स्थानानुसार सर्व्हर सुरू करण्यासाठी काय आवश्यक आहे, त्यानुसार ही सर्व्हर नोंद बदला.

## जुन्या सर्व्हरमधील वैशिष्ट्ये वापरा

- क्लिक करा `play` चिन्ह, तुम्ही *mcp.json* हे *.vscode* folder मध्ये जोडल्यानंतर,

    उपलब्ध टूल्सची संख्या वाढल्याचे दाखवण्यासाठी टूलिंग चिन्हातील बदल पाहा. GitHub Copilot मधील चॅट फील्डच्या अगदी वर टूलिंग चिन्ह असते.

## जुन्या इंटरफेसमध्ये टूल चालवा

- तुमच्या टूलच्या वर्णनाशी जुळणारा प्रॉम्प्ट चॅट विंडोमध्ये टाइप करा. उदाहरणार्थ, टूल सुरू करण्यासाठी `add` "add 3 to 20" सारखे काहीतरी टाइप करा.

    चॅट मजकूर बॉक्सच्या वर टूल दाखवलेले दिसेल; ते चालवण्यासाठी निवडता येईल, जसे या दृश्यात दाखवले आहे:

    ![add टूल चालवण्यास मंजुरी मागणारा जुना चॅट इंटरफेस.](../../../../../translated_images/mr/vscode-agent.d5a0e0b897331060.webp)

    टूल निवडल्यावर, आधी सांगितल्याप्रमाणे तुमचा प्रॉम्प्ट दिल्यास, "23" असा संख्यात्मक परिणाम दिसेल.

## समस्यानिवारण

Copilot सर्व्हर सुरू करू शकत नसल्यास, सर्व्हर build झाला आहे आणि
कॉन्फिगर केलेला निरपेक्ष पथ येथे निर्देश करतो याची खात्री करा `build/index.js`.

## तुमची समज तपासा

याचा अर्थ काय `${workspaceFolder}` संपादक-व्यवस्थापित उदाहरणात? याचा संदर्भ आहे
तुम्ही VS Code मध्ये उघडलेल्या folder शी; त्यामुळे सर्व्हरचा पथ त्या
folder च्या सापेक्ष असला पाहिजे. Copilot चे मूळ कॉन्फिगरेशन वेगळे स्वरूप वापरते.

## सारांश

Copilot चे सध्याचे सेटअप आणि जुने संपादक-व्यवस्थापित कॉन्फिगरेशन सर्व्हर नोंदणीसाठी वेगवेगळी
स्वरूपे वापरतात.

## पुढे काय

पुढे सुरू ठेवा [stdio transport](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->