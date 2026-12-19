# MCP Inspector वापरून डीबग करणे

हा धडा [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** नवशिक्यांसाठी. **नियोजनाचा अंदाज:** सेटअपचा वेळ वगळून ३०–४५ मिनिटे.
**पूर्वतयारी:** [तुमचा पहिला सर्व्हर](../01-first-server/README.md) आणि
[Streamable HTTP](../06-http-streaming/README.md).

**प्रवास:** [मागील: Streamable HTTP](../06-http-streaming/README.md) |
[पुढील: MCP सुरक्षा](../../02-Security/README.md).

> [!NOTE]
> या मार्गदर्शकातील नेटवर्क उदाहरणांमध्ये **Streamable HTTP** वाहतूक पद्धत
> (`--transport http`) आणि सर्व्हरचा `/mcp` एंडपॉइंट वापरला आहे. जुनी HTTP+SSE
> वाहतूक पद्धत (`/sse` एंडपॉइंट) MCP स्पेकमध्ये नापसंत करण्यात आली `2025-03-26`; वापरा
> `--transport sse` अद्याप स्थलांतरित न झालेल्या जुन्या सर्व्हरची चाचणी घेण्यासाठीच.

हा **MCP Inspector** एक आवश्यक डीबगिंग साधन आहे. पूर्ण AI होस्ट अनुप्रयोगाची गरज न पडता, याच्या मदतीने तुम्ही तुमच्या MCP सर्व्हरशी संवाद साधून त्यांची चाचणी आणि समस्या-निवारण करू शकता. याला "MCP साठी Postman" समजा—विनंत्या पाठवण्यासाठी, प्रतिसाद पाहण्यासाठी आणि तुमचा सर्व्हर कसा वागतो हे समजून घेण्यासाठी हे दृश्य इंटरफेस उपलब्ध करून देते.

## तुम्ही काय शिकाल

Inspector ला सर्व्हरशी जोडणे, त्याची साधने आणि प्रतिसाद तपासणे, तसेच त्रुटींचे
तपशील वापरून विनंतीतील समस्यांचे निवारण करणे.

## MCP Inspector का वापरावे?

MCP सर्व्हर तयार करताना, तुम्हाला अनेकदा पुढील आव्हानांना सामोरे जावे लागते:

- **"माझा सर्व्हर सुरू तरी आहे का?"** - Inspector जोडणीची स्थिती दाखवतो
- **"माझी साधने योग्यरीत्या नोंदवली आहेत का?"** - Inspector उपलब्ध असलेली सर्व साधने दाखवतो
- **"प्रतिसादाचे स्वरूप काय आहे?"** - Inspector संपूर्ण JSON प्रतिसाद दाखवतो
- **"हे साधन का काम करत नाही?"** - Inspector तपशीलवार त्रुटी संदेश दाखवतो

## पूर्वतयारी

- Node.js 26.14.0 LTS (कमांड-लाइन तपासण्यांसाठी वापरलेले)
- npm (Node.js सोबत येते)
- चाचणीसाठी एक MCP सर्व्हर (पाहा [मॉड्यूल 3.1 - पहिला सर्व्हर](../01-first-server/README.md))

## स्थापना

Inspector 2.17.0 वर [अपस्ट्रीम सुरक्षा सूचना](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
चा परिणाम झाला आहे. त्याऐवजी पॅच केलेले 2.18.0 प्रकाशन वापरा.

या कमांडसाठी तुमच्या npm रजिस्ट्रीमध्ये Inspector 2.18.0 उपलब्ध असणे आवश्यक आहे.
रजिस्ट्रीमध्ये ती आवृत्ती सापडत नसल्यास, जुनी आवृत्ती वापरण्याऐवजी
[स्रोत-बिल्ड सूचनांचा](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
CLI-पुरता पर्याय म्हणून वापर करा.

### पर्याय 1: npx सह चालवा (जलद चाचणीसाठी शिफारस केलेले)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### पर्याय 2: जागतिक स्तरावर स्थापित करा

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### पर्याय 3: तुमच्या प्रोजेक्टमध्ये जोडा

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

यात जोडा `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## तुमच्या सर्व्हरशी जोडणे

प्रोटोकॉलचा कालखंड निवडा **आधुनिक** UI मध्ये. CLI कमांडमध्ये
`--protocol-era modern`समाविष्ट असणे आवश्यक आहे; तात्पुरत्या लक्ष्याकरिता डीफॉल्ट जुना कालखंड असू शकतो.
वरील स्रोत-बिल्ड पर्याय CLI साठी आहे, वेब UI साठी नाही.

संपूर्ण स्थानिक उदाहरणासाठी,
[TypeScript पहिला-सर्व्हर मार्गदर्शकाचे](../01-first-server/solution/typescript/README.md):
अनुसरण करा; ते स्थापित करून बिल्ड करा, नंतर त्याची Inspector CLI कमांड वापरून `add`
साधन यादीत आहे का ते पाहा. खालील कमांडमध्ये सर्व्हरचे जागी ठेवलेले पथ वापरले आहेत; ते
तुमच्या स्वतःच्या सर्व्हरच्या पथांनी बदला.

### stdio सर्व्हर (स्थानिक प्रक्रिया)

मानक इनपुटद्वारे संवाद साधणाऱ्या सर्व्हरसाठी/आउटपुट:

Inspector सर्व्हर किमान वातावरणासह सुरू करतो, त्यामुळे शेलमधील व्हेरिएबल्स
आपोआप पुढे पाठवले जात नाहीत. वापरा `-e` फक्त संवेदनशील नसलेल्या मूल्यांसाठी.
ज्या सर्व्हरना क्रेडेन्शियल्स आवश्यक आहेत, त्यांच्यासाठी कमांड आर्ग्युमेंटमध्ये गुपिते ठेवण्याऐवजी
तुमच्या वातावरणाला अनुरूप सुरक्षित क्रेडेन्शियल पद्धत वापरा.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

कमांड आर्ग्युमेंट्स प्रक्रिया-सूचीत आणि शेल इतिहासात दिसू शकतात. खरी
क्रेडेन्शियल्स कमांड लाइनवर ठेवू नका.

### Streamable HTTP सर्व्हर (नेटवर्क)

HTTP सेवा म्हणून चालणाऱ्या सर्व्हरसाठी:

1. आधी तुमचा सर्व्हर सुरू करा:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Inspector सुरू करा आणि जोडा:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Inspector इंटरफेसचा आढावा

पुढील संकल्पनात्मक आकृती Inspector सत्र दाखवते; ती सध्याच्या UI चा
अचूक स्क्रीनशॉट नाही:

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## साधनांची चाचणी

### उपलब्ध साधनांची यादी

इनपुट स्कीमा साधन स्वीकारत असलेल्या पॅरामीटर्सचे वर्णन करते.

1. क्लिक करा **साधने** टॅब
2. Inspector आपोआप कॉल करतो `tools/list`
3. नोंदवलेली सर्व साधने आणि पुढील माहिती तुम्हाला दिसेल:
   - साधनाचे नाव
   - वर्णन
   - इनपुट स्कीमा (पॅरामीटर्स)

### साधन चालवणे

1. यादीतून एखादे साधन निवडा
2. फॉर्ममध्ये आवश्यक पॅरामीटर्स भरा
3. क्लिक करा **साधन चालवा**
4. निकाल पॅनेलमध्ये प्रतिसाद पाहा

**उदाहरण: कॅल्क्युलेटर साधनाची चाचणी**

हा केवळ उदाहरणार्थ निकाल आहे; नेमका मजकूर सर्व्हरवर अवलंबून असतो.

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### साधनातील त्रुटी डीबग करणे

एखादे साधन अयशस्वी झाल्यास, Inspector पुढील गोष्टी दाखवतो:

खालील प्रोटोकॉल त्रुटी उदाहरणार्थ आहे. काही साधन-विफलता त्याऐवजी
यासह साधनाचा निकाल परत करतात `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

सामान्य त्रुटी कोड:
| कोड | अर्थ |
|------|---------|
| -32700 | पार्स त्रुटी (अवैध JSON) |
| -32600 | अवैध विनंती |
| -32601 | पद्धत सापडली नाही |
| -32602 | अवैध पॅरामीटर्स |
| -32603 | अंतर्गत त्रुटी |

---

## संसाधनांची चाचणी

### संसाधनांची यादी

URI संसाधन ओळखतो; त्याचा MIME प्रकार त्यातील मजकुराचा प्रकार
दाखवतो, उदाहरणार्थ `application/json`.

1. क्लिक करा **संसाधने** टॅब
2. Inspector कॉल करतो `resources/list`
3. तुम्हाला पुढील गोष्टी दिसतील:
   - संसाधन URI
   - नावे आणि वर्णने
   - MIME प्रकार

### संसाधन वाचणे

1. एखादे संसाधन निवडा
2. क्लिक करा **संसाधन वाचा**
3. परत आलेला मजकूर पाहा

**उदाहरणार्थ आउटपुट:** तुमच्या सर्व्हरचे संसाधन आणि मजकूर वेगळे असतील.

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## प्रॉम्प्टची चाचणी

### प्रॉम्प्टची यादी

1. क्लिक करा **प्रॉम्प्ट्स** टॅब
2. Inspector कॉल करतो `prompts/list`
3. उपलब्ध प्रॉम्प्ट टेम्पलेट्स पाहा

### प्रॉम्प्ट मिळवणे

1. एखादा प्रॉम्प्ट निवडा
2. आवश्यक असलेले आर्ग्युमेंट्स भरा
3. क्लिक करा **प्रॉम्प्ट मिळवा**
4. तयार झालेले प्रॉम्प्ट संदेश पाहा

---

## संदेश लॉगचे विश्लेषण

संदेश लॉगमध्ये MCP प्रोटोकॉल संदेश दिसतात. `2026-07-28` मध्ये नाही
`initialize` हँडशेक, आणि आधी कोणतीही विनंती पाठवण्याची गरज नाही. प्रत्येक सर्व्हरने MUST
अंमलात आणणे आवश्यक आहे `server/discover`; क्लायंट ते कॉल MAY करू शकतो, किंवा सामान्य
विनंती आधी पाठवू MAY शकतो, कारण प्रत्येक विनंतीसोबत तिची आवृत्ती आणि क्षमता असतात
मध्ये `_meta`.

खालील दोन ट्रान्सक्रिप्ट्स **दोन वैध क्रमांची उदाहरणे आहेत**, नियम नाहीत
जे Inspector किंवा अन्य कोणताही क्लायंट पाळतो. वाचनीयतेसाठी त्या संक्षिप्त आहेत: त्यात
अनिवार्य विनंती मेटाडेटा आणि मजकूर वगळले आहेत. संपूर्ण उदाहरणासाठी
[मॅन्युअल HTTP उदाहरण](../08-testing/README.md#manual-testing) कच्च्या विनंत्यांसाठी वापरा.

**उदाहरण A: हा क्लायंट आधी शोध घेतो.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**उदाहरण B: हा क्लायंट शोध टाळतो.** `tools/list` ही पहिली आधुनिक
विनंती आहे, आणि ती यशस्वी होते:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

सामायिक `first-request-without-discovery` मधील पायरी
[3.17 वायर ट्रान्सक्रिप्ट](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) तपासते
उदाहरण B खऱ्या सर्व्हरविरुद्ध. ते चालवा
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### काय पाहावे

- **विनंती/प्रतिसाद जोड्या**: प्रत्येक `→` ला जुळणारा प्रतिसाद असावा `←`
- **त्रुटी संदेश**: पाहा `"error"` प्रतिसादांमध्ये
- **वेळ**: मोठे अंतर कार्यक्षमतेच्या समस्या दर्शवू शकतात
- **प्रोटोकॉल आवृत्ती**: प्रत्येक विनंतीतील `_meta` सर्व्हरच्या आवृत्तीपैकी एक घोषित करते `supportedVersions`; असमर्थित आवृत्तीमुळे त्रुटी परत येते `-32022`

---

## VS Code एकत्रीकरण

तुम्ही Inspector थेट VS Code मधून चालवू शकता:

### launch.json वापरणे

तयार केलेला [TypeScript पहिला-सर्व्हर नमुना](../01-first-server/solution/typescript/README.md)
VS Code वर्कस्पेस म्हणून उघडा. पुढील कॉन्फिगरेशन त्याचा
`build/index.js`वापर करतात; आधी नमुना बिल्ड करा.

सर्वप्रथम नवीन यादृच्छिक `MCP_INSPECTOR_API_TOKEN` वातावरणात तयार करा
जे VS Code सुरू करण्यासाठी वापरले जाईल. उदाहरणार्थ, Node.js उपलब्ध असलेल्या शेलमध्ये:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

त्या वातावरणातून VS Code सुरू करा, म्हणजे त्याची कार्ये आणि लॉन्च कॉन्फिगरेशन
तेच मूल्य वापरतील. टोकन शेअर करू नका.

यात जोडा `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### Tasks वापरणे

यात जोडा `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

Task आणि ब्राउझर वातावरणातून मिळालेला तोच टोकन वापरतात. Task
Inspector ची स्वतःची ब्राउझर विंडो बंद करतो; त्याचा `endsPattern` वेबची तयार असल्याची सूचना येईपर्यंत थांबतो
सेवा. टोकन आणि स्थानिक URL खाजगी ठेवा.

---

## सामान्य डीबगिंग परिस्थिती

### परिस्थिती 1: सर्व्हरशी जोडणी होत नाही

**लक्षणे:** Inspector मध्ये "Disconnected" दिसते किंवा "Connecting..." स्थितीत अडकतो

**तपासणीसूची:**
1. ✅ सर्व्हरची कमांड योग्य आहे का?
2. ✅ सर्व अवलंबित्वे स्थापित केली आहेत का?
3. ✅ सर्व्हरचा पथ निरपेक्ष आहे की सध्याच्या डिरेक्टरीच्या तुलनेत आहे?
4. ✅ आवश्यक पर्यावरणीय व्हेरिएबल्स सेट केले आहेत का?

**डीबग करण्याच्या पायऱ्या:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### परिस्थिती 2: साधने दिसत नाहीत

**लक्षणे:** साधने टॅबमध्ये रिकामी यादी दिसते

**संभाव्य कारणे:**
1. सर्व्हर सुरू होताना साधनांची नोंदणी झाली नाही
2. सुरू झाल्यानंतर सर्व्हर क्रॅश झाला
3. `tools/list` हँडलर रिकामा अ‍ॅरे परत करत आहे

**डीबग करण्याच्या पायऱ्या:**
1. संदेश लॉगमध्ये `tools/list` प्रतिसाद
2. तुमच्या साधन नोंदणी कोडमध्ये लॉगिंग जोडा
3. तपासा की `@mcp.tool()` डेकोरेटर्स आहेत (Python)

### परिस्थिती 3: साधन त्रुटी परत करते

**लक्षणे:** साधन कॉलमधून त्रुटी प्रतिसाद परत येतो

**डीबग करण्याची पद्धत:**
1. त्रुटी संदेश काळजीपूर्वक वाचा
2. पॅरामीटरचे प्रकार स्कीमाशी जुळतात का ते तपासा
3. try/तपशीलवार त्रुटी संदेशांसह catch जोडा
4. स्टॅक ट्रेससाठी सर्व्हर लॉग तपासा

**सुधारित त्रुटी हाताळणीचे उदाहरण:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### परिस्थिती 4: संसाधनाचा मजकूर रिकामा

**लक्षणे:** संसाधन परत येते, पण मजकूर रिकामा किंवा null असतो

**तपासणीसूची:**
1. ✅ फाइलचा पथ किंवा URI योग्य आहे
2. ✅ सर्व्हरला संसाधन वाचण्याची परवानगी आहे
3. ✅ संसाधनाचा मजकूर योग्यरीत्या परत केला जात आहे

---

## Inspector ची प्रगत वैशिष्ट्ये

### सानुकूल हेडर्स (HTTP आणि SSE)

या कमांडमध्ये जागी ठेवलेला टोकन वापरला आहे. खरी क्रेडेन्शियल्स कमांड
लाइनवर देणे टाळा; इतर प्रक्रिया किंवा शेल इतिहासातून ती उघड होऊ शकतात.

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Inspector त्रुटींसाठी स्टॅक ट्रेसेस

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (किंवा `DEBUG`) Inspector अयशस्वी झाल्यावर संपूर्ण स्टॅक ट्रेसेस दाखवतो. तुमचा सर्व्हर काय करत आहे हे पाहण्यासाठी त्याचे stderr आउटपुट पहा; Inspector ते वेब UI मध्ये दाखवतो. तसेच इतिहास पॅनेलमधील संदेशही पाहा.

### सत्रांची नोंद करणे

नंतर विश्लेषण करण्यासाठी Inspector संदेश लॉग निर्यात करू शकतो:
1. क्लिक करा **लॉग निर्यात करा** संदेश पॅनेलमध्ये
2. JSON फाइल जतन करा
3. शेअर करण्यापूर्वी लॉगमधून क्रेडेन्शियल्स, टोकन्स, वैयक्तिक माहिती आणि इतर
   संवेदनशील माहिती काढून टाका.

---

## सर्वोत्तम पद्धती

1. **लवकर आणि वारंवार चाचणी करा** - गोष्टी बिघडल्यावरच नव्हे, तर विकासादरम्यान Inspector वापरा
2. **सोप्या गोष्टींपासून सुरुवात करा** - गुंतागुंतीचे साधन कॉल करण्यापूर्वी मूलभूत जोडणी तपासा
3. **स्कीमा तपासा** - अनेक त्रुटी पॅरामीटरच्या प्रकारांतील विसंगतीमुळे होतात
4. **त्रुटी संदेश वाचा** - MCP त्रुटी सहसा स्पष्ट वर्णन देतात
5. **Inspector उघडाच ठेवा** - विकास करताना समस्या लवकर लक्षात येण्यास मदत होते

---

## सारांश

Inspector तुम्हाला सर्व्हरची वैशिष्ट्ये शोधण्यात आणि कॉल करण्यात, तसेच
प्रतिसादांची तपासणी करण्यात मदत करतो. या धड्यातील उदाहरणांसाठी आधुनिक प्रोटोकॉल मोड वापरा.

## तुमची समज तपासा

1. साधनांची यादी दाखवल्यावर Inspector काय दाखवतो?
2. स्थानिक साधन कॉल यशस्वी झाल्याने रिमोट डिप्लॉयमेंट सुरक्षित असल्याचे सिद्ध होते का?

साधनांची यादी सर्व्हरवर उपलब्ध साधनांचे वर्णन करते. यशस्वी कॉलमुळे
वर्तन तपासण्यास मदत होते, पण रिमोट डिप्लॉयमेंटची सुरक्षा सिद्ध होत नाही.

## पुढे काय

पुढे सुरू ठेवा [MCP सुरक्षा](../../02-Security/README.md). त्यानंतर
[साधे प्रमाणीकरण](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), आणि
[Microsoft Entra सुरक्षा](../../05-AdvancedTopics/mcp-security-entra/README.md).
यांचा अभ्यास करा. त्यानंतर [चाचणीकडे](../08-testing/README.md) आणि
[डिप्लॉयमेंटकडे](../09-deployment/README.md).

---

## अतिरिक्त संसाधने

- [MCP Inspector GitHub Repository](https://github.com/modelcontextprotocol/inspector)
- [MCP Specification - Protocol Messages](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0 Specification](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->