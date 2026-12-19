# MCP Inspector से डिबगिंग

यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** शुरुआती। **अनुमानित समय:** सेटअप को छोड़कर 30–45 मिनट।
**पूर्वापेक्षा:** [आपका पहला सर्वर](../01-first-server/README.md) और
[Streamable HTTP](../06-http-streaming/README.md).

**क्रम:** [पिछला: Streamable HTTP](../06-http-streaming/README.md) |
[अगला: MCP सुरक्षा](../../02-Security/README.md).

> [!NOTE]
> इस गाइड में नेटवर्क उदाहरण **Streamable HTTP** ट्रांसपोर्ट
> (`--transport http`) और सर्वर के `/mcp` एंडपॉइंट का उपयोग करते हैं। पुराना HTTP+SSE
> ट्रांसपोर्ट (`/sse` एंडपॉइंट) को MCP विनिर्देश में बहिष्कृत किया गया था `2025-03-26`; इसका उपयोग
> `--transport sse` केवल उन पुराने सर्वरों को जाँचने के लिए करें, जो अभी तक माइग्रेट नहीं हुए हैं।

यह **MCP Inspector** एक आवश्यक डिबगिंग टूल है, जिसकी मदद से आप किसी पूर्ण AI होस्ट एप्लिकेशन की आवश्यकता के बिना अपने MCP सर्वरों से संवाद करके उनकी जाँच और समस्या-निवारण कर सकते हैं। इसे “MCP के लिए Postman” समझें—यह अनुरोध भेजने, प्रतिक्रियाएँ देखने और यह समझने के लिए एक दृश्य इंटरफ़ेस देता है कि आपका सर्वर कैसे काम करता है।

## आप क्या सीखेंगे

Inspector को सर्वर से कनेक्ट करना, उसके टूल और प्रतिक्रियाओं की जाँच करना, और त्रुटि
विवरणों की मदद से अनुरोध का समस्या-निवारण करना।

## MCP Inspector का उपयोग क्यों करें?

MCP सर्वर बनाते समय, आपको अक्सर इन चुनौतियों का सामना करना पड़ेगा:

- **"क्या मेरा सर्वर चल भी रहा है?"** - Inspector कनेक्शन की स्थिति दिखाता है
- **"क्या मेरे टूल सही ढंग से पंजीकृत हैं?"** - Inspector सभी उपलब्ध टूल सूचीबद्ध करता है
- **"प्रतिक्रिया का प्रारूप क्या है?"** - Inspector पूरा JSON उत्तर दिखाता है
- **"यह टूल काम क्यों नहीं कर रहा?"** - Inspector विस्तृत त्रुटि संदेश दिखाता है

## पूर्वापेक्षाएँ

- Node.js 26.14.0 LTS (कमांड-लाइन जाँचों के लिए उपयोग किया गया)
- npm (Node.js के साथ आता है)
- जाँचने के लिए एक MCP सर्वर (देखें [मॉड्यूल 3.1 - पहला सर्वर](../01-first-server/README.md))

## इंस्टॉलेशन

Inspector 2.17.0 पर एक [अपस्ट्रीम सुरक्षा सलाह लागू होती है](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
इसके बजाय पैच की गई 2.18.0 रिलीज़ का उपयोग करें।

इन कमांड के लिए आवश्यक है कि Inspector 2.18.0 आपकी npm registry से उपलब्ध हो।
यदि registry को यह संस्करण नहीं मिलता है, तो इसके बजाय
[स्रोत से बिल्ड करने के निर्देशों](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
का उपयोग CLI-केवल विकल्प के रूप में करें; पुराने संस्करण का स्थानापन्न न करें।

### विकल्प 1: npx से चलाएँ (त्वरित जाँच के लिए सुझाया गया)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### विकल्प 2: वैश्विक रूप से इंस्टॉल करें

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### विकल्प 3: अपने प्रोजेक्ट में जोड़ें

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

जोड़ें `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## अपने सर्वर से कनेक्ट करना

प्रोटोकॉल का आधुनिक संस्करण चुनें **आधुनिक** UI में। CLI कमांड में इसे शामिल करना आवश्यक है
`--protocol-era modern`; तदर्थ लक्ष्य के लिए डिफ़ॉल्ट पुराना संस्करण हो सकता है।
ऊपर दिया गया स्रोत से बिल्ड करने का विकल्प CLI को कवर करता है, वेब UI को नहीं।

स्थानीय उदाहरण को शुरू से अंत तक देखने के लिए, इसका अनुसरण करें
[TypeScript के पहले-सर्वर की गाइड](../01-first-server/solution/typescript/README.md):
इसे इंस्टॉल और बिल्ड करें, फिर इसके Inspector CLI कमांड का उपयोग करके `add`
टूल सूचीबद्ध करें। नीचे दिए गए कमांड में सर्वर के लिए प्लेसहोल्डर पथ हैं; उनकी जगह अपने सर्वर के
पथ डालें।

### stdio सर्वर (स्थानीय प्रोसेस)

उन सर्वरों के लिए जो मानक इनपुट/और आउटपुट के माध्यम से संचार करते हैं:

Inspector सर्वर को न्यूनतम परिवेश के साथ शुरू करता है, इसलिए शेल वेरिएबल
अपने-आप आगे नहीं भेजे जाते। उपयोग करें `-e` केवल गैर-संवेदनशील मानों के लिए।
ऐसे सर्वरों के लिए जिन्हें क्रेडेंशियल की आवश्यकता होती है, अपने परिवेश के अनुकूल सुरक्षित क्रेडेंशियल व्यवस्था का उपयोग करें
कमांड आर्ग्युमेंट में गोपनीय जानकारी डालने के बजाय।

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

कमांड आर्ग्युमेंट प्रोसेस लिस्टिंग और शेल हिस्ट्री में दिखाई दे सकते हैं। वास्तविक
क्रेडेंशियल कमांड लाइन पर न डालें।

### Streamable HTTP सर्वर (नेटवर्क)

HTTP सेवाओं के रूप में चलने वाले सर्वरों के लिए:

1. पहले अपना सर्वर शुरू करें:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Inspector लॉन्च करें और कनेक्ट करें:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Inspector इंटरफ़ेस का परिचय

निम्नलिखित वैचारिक आरेख एक Inspector सत्र दिखाता है; यह मौजूदा UI का
सटीक स्क्रीनशॉट नहीं है:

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

## टूल की जाँच

### उपलब्ध टूल सूचीबद्ध करना

इनपुट स्कीमा उन पैरामीटरों का वर्णन करती है जिन्हें कोई टूल स्वीकार करता है।

1. क्लिक करें **टूल** टैब पर
2. Inspector अपने-आप कॉल करता है `tools/list`
3. आपको सभी पंजीकृत टूल इनके साथ दिखाई देंगे:
   - टूल का नाम
   - विवरण
   - इनपुट स्कीमा (पैरामीटर)

### टूल चलाना

1. सूची से कोई टूल चुनें
2. फ़ॉर्म में आवश्यक पैरामीटर भरें
3. क्लिक करें **टूल चलाएँ**
4. परिणाम पैनल में प्रतिक्रिया देखें

**उदाहरण: कैलकुलेटर टूल की जाँच**

यह एक उदाहरणात्मक परिणाम है; सटीक पाठ सर्वर पर निर्भर करता है।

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

### टूल की त्रुटियों को डिबग करना

टूल विफल होने पर, Inspector यह दिखाता है:

निम्नलिखित प्रोटोकॉल त्रुटि उदाहरणार्थ है। कुछ टूल विफलताएँ इसके बजाय
टूल परिणाम के साथ लौटाती हैं `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

सामान्य त्रुटि कोड:
| कोड | अर्थ |
|------|---------|
| -32700 | पार्स त्रुटि (अमान्य JSON) |
| -32600 | अमान्य अनुरोध |
| -32601 | विधि नहीं मिली |
| -32602 | अमान्य पैरामीटर |
| -32603 | आंतरिक त्रुटि |

---

## संसाधनों की जाँच

### संसाधन सूचीबद्ध करना

URI किसी संसाधन की पहचान करता है; उसका MIME प्रकार बताता है कि उसमें किस तरह की सामग्री
लौटाई जाती है, जैसे `application/json`.

1. क्लिक करें **संसाधन** टैब पर
2. Inspector कॉल करता है `resources/list`
3. आपको ये दिखाई देंगे:
   - संसाधन URI
   - नाम और विवरण
   - MIME प्रकार

### संसाधन पढ़ना

1. कोई संसाधन चुनें
2. क्लिक करें **संसाधन पढ़ें**
3. लौटाई गई सामग्री देखें

**उदाहरणात्मक आउटपुट:** आपके सर्वर का संसाधन और सामग्री अलग होंगे।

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

## प्रॉम्प्ट की जाँच

### प्रॉम्प्ट सूचीबद्ध करना

1. क्लिक करें **प्रॉम्प्ट** टैब पर
2. Inspector कॉल करता है `prompts/list`
3. उपलब्ध प्रॉम्प्ट टेम्पलेट देखें

### प्रॉम्प्ट प्राप्त करना

1. कोई प्रॉम्प्ट चुनें
2. आवश्यक आर्ग्युमेंट भरें
3. क्लिक करें **प्रॉम्प्ट प्राप्त करें**
4. रेंडर किए गए प्रॉम्प्ट संदेश देखें

---

## संदेश लॉग का विश्लेषण

संदेश लॉग MCP प्रोटोकॉल संदेश दिखाता है। `2026-07-28` में कोई
`initialize` हैंडशेक नहीं होता, और पहले कोई अनुरोध भेजना आवश्यक नहीं है। प्रत्येक सर्वर के लिए इसे
लागू करना अनिवार्य है `server/discover`; क्लाइंट इसे कॉल कर सकता है, या सामान्य
अनुरोध पहले भेज सकता है, क्योंकि प्रत्येक अनुरोध में अपना संस्करण और क्षमताएँ होती हैं
में `_meta`.

नीचे दिए गए दोनों ट्रांसक्रिप्ट **दो वैध क्रमों के उदाहरण हैं**, न कि कोई नियम
जिसका Inspector या कोई अन्य क्लाइंट पालन करता हो। ये संक्षिप्त हैं: पठनीयता के लिए इनमें
अनिवार्य अनुरोध मेटाडेटा और सामग्री शामिल नहीं हैं। कच्चे अनुरोधों के लिए पूरा
[मैन्युअल HTTP उदाहरण](../08-testing/README.md#manual-testing) देखें।

**उदाहरण A: यह क्लाइंट पहले खोज करता है.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**उदाहरण B: यह क्लाइंट खोज को छोड़ देता है.** `tools/list` पहला आधुनिक
अनुरोध है और सफल होता है:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

साझा `first-request-without-discovery` चरण
[3.17 वायर ट्रांसक्रिप्ट](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) जाँचता है
कि उदाहरण B वास्तविक सर्वर के साथ काम करता है। इसे चलाएँ
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### क्या देखना है

- **अनुरोध/प्रतिक्रिया के जोड़े**: प्रत्येक `→` का मेल खाने वाला होना चाहिए `←`
- **त्रुटि संदेश**: देखें `"error"` प्रतिक्रियाओं में
- **समय**: लंबे अंतराल प्रदर्शन संबंधी समस्याओं का संकेत हो सकते हैं
- **प्रोटोकॉल संस्करण**: प्रत्येक अनुरोध का `_meta` सर्वर के संस्करणों में से एक संस्करण घोषित करता है `supportedVersions`; असमर्थित संस्करण पर त्रुटि लौटती है `-32022`

---

## VS Code इंटीग्रेशन

आप Inspector को सीधे VS Code से चला सकते हैं:

### launch.json का उपयोग करना

बिल्ड किया हुआ [TypeScript का पहला-सर्वर नमूना](../01-first-server/solution/typescript/README.md)
VS Code वर्कस्पेस के रूप में खोलें। निम्न कॉन्फ़िगरेशन इसका
`build/index.js`उपयोग करते हैं; पहले नमूने को बिल्ड करें।

पहले एक नया यादृच्छिक `MCP_INSPECTOR_API_TOKEN` परिवेश में जनरेट करें
जिसका उपयोग VS Code शुरू करने के लिए किया जाएगा। उदाहरण के लिए, Node.js उपलब्ध वाले शेल में:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

उस परिवेश से VS Code शुरू करें, ताकि उसके टास्क और लॉन्च कॉन्फ़िगरेशन
उसी मान को प्राप्त करें। टोकन साझा न करें।

जोड़ें `.vscode/launch.json`:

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

### Tasks का उपयोग करना

जोड़ें `.vscode/tasks.json`:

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

टास्क और ब्राउज़र, परिवेश से मिले एक ही टोकन का उपयोग करते हैं। टास्क
Inspector की अपनी ब्राउज़र विंडो बंद कर देता है; उसका `endsPattern` वेब सेवा के तैयार होने के संदेश की प्रतीक्षा करता है।
टोकन और स्थानीय URL को निजी रखें।

---

## डिबगिंग की सामान्य स्थितियाँ

### स्थिति 1: सर्वर कनेक्ट नहीं होगा

**लक्षण:** Inspector “डिस्कनेक्टेड” दिखाता है या “कनेक्ट हो रहा है...” पर अटक जाता है

**जाँच-सूची:**
1. ✅ क्या सर्वर कमांड सही है?
2. ✅ क्या सभी निर्भरताएँ इंस्टॉल हैं?
3. ✅ क्या सर्वर पथ निरपेक्ष है या वर्तमान डायरेक्टरी के सापेक्ष है?
4. ✅ क्या आवश्यक परिवेश वेरिएबल सेट हैं?

**डिबगिंग के चरण:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### स्थिति 2: टूल दिखाई नहीं दे रहे

**लक्षण:** टूल टैब में खाली सूची दिखाई देती है

**संभावित कारण:**
1. सर्वर इनिशियलाइज़ेशन के दौरान टूल पंजीकृत नहीं हुए
2. शुरू होने के बाद सर्वर क्रैश हो गया
3. `tools/list` हैंडलर खाली ऐरे लौटा रहा है

**डिबगिंग के चरण:**
1. संदेश लॉग में जाँचें `tools/list` प्रतिक्रिया
2. अपने टूल पंजीकरण कोड में लॉगिंग जोड़ें
3. सत्यापित करें कि `@mcp.tool()` डेकोरेटर मौजूद हैं (Python)

### स्थिति 3: टूल त्रुटि लौटाता है

**लक्षण:** टूल कॉल त्रुटि प्रतिक्रिया लौटाती है

**डिबगिंग का तरीका:**
1. त्रुटि संदेश ध्यान से पढ़ें
2. जाँचें कि पैरामीटर के प्रकार स्कीमा से मेल खाते हैं
3. try/catch जोड़ें, जिसमें विस्तृत त्रुटि संदेश हों
4. स्टैक ट्रेस के लिए सर्वर लॉग देखें

**बेहतर त्रुटि प्रबंधन का उदाहरण:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### स्थिति 4: संसाधन की सामग्री खाली है

**लक्षण:** संसाधन लौटाया जाता है, लेकिन उसकी सामग्री खाली या null है

**जाँच-सूची:**
1. ✅ फ़ाइल पथ या URI सही है
2. ✅ सर्वर को संसाधन पढ़ने की अनुमति है
3. ✅ संसाधन की सामग्री सही ढंग से लौटाई जा रही है

---

## Inspector की उन्नत सुविधाएँ

### कस्टम हेडर (HTTP और SSE)

इन कमांड में एक प्लेसहोल्डर टोकन का उपयोग किया गया है। वास्तविक क्रेडेंशियल कमांड
लाइन पर देने से बचें, क्योंकि अन्य प्रोसेस या शेल हिस्ट्री उन्हें उजागर कर सकती है।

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

### Inspector की त्रुटियों के लिए स्टैक ट्रेस

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (या `DEBUG`) विफलता होने पर Inspector को पूरा स्टैक ट्रेस दिखाने के लिए कहता है। यह देखने के लिए कि आपका सर्वर क्या कर रहा है, उसके stderr आउटपुट को देखें, जिसे Inspector वेब UI में दिखाता है, और हिस्ट्री पैनल में मौजूद संदेशों को भी देखें।

### सत्र रिकॉर्ड करना

बाद में विश्लेषण के लिए Inspector संदेश लॉग निर्यात कर सकता है:
1. क्लिक करें **लॉग निर्यात करें** संदेश पैनल में
2. JSON फ़ाइल सहेजें
3. साझा करने से पहले, लॉग से क्रेडेंशियल, टोकन, व्यक्तिगत डेटा और अन्य
   संवेदनशील जानकारी हटा दें।

---

## सर्वोत्तम तरीके

1. **जल्दी और अक्सर जाँचें** - Inspector का उपयोग विकास के दौरान करें, केवल समस्या आने पर नहीं
2. **सरल शुरुआत करें** - जटिल टूल कॉल से पहले बुनियादी कनेक्टिविटी जाँचें
3. **स्कीमा जाँचें** - कई त्रुटियाँ पैरामीटर प्रकार के मेल न खाने से होती हैं
4. **त्रुटि संदेश पढ़ें** - MCP त्रुटियाँ आमतौर पर वर्णनात्मक होती हैं
5. **Inspector खुला रखें** - विकास के दौरान यह समस्याएँ पकड़ने में मदद करता है

---

## सारांश

Inspector सर्वर की सुविधाएँ खोजने और उन्हें कॉल करने तथा प्रतिक्रियाओं की
जाँच करने में मदद करता है। इस पाठ के उदाहरणों के लिए आधुनिक प्रोटोकॉल मोड का उपयोग करें।

## अपनी समझ जाँचें

1. टूल सूचीबद्ध करने पर Inspector क्या दिखाता है?
2. क्या स्थानीय टूल कॉल का सफल होना यह साबित करता है कि रिमोट डिप्लॉयमेंट सुरक्षित है?

टूल सूची सर्वर के उपलब्ध टूलों का वर्णन करती है। सफल कॉल से व्यवहार की जाँच करने में
मदद मिलती है, लेकिन इससे रिमोट डिप्लॉयमेंट की सुरक्षा स्थापित नहीं होती।

## आगे क्या

आगे बढ़ें [MCP सुरक्षा](../../02-Security/README.md)। फिर इनका अभ्यास करें:
[सामान्य प्रमाणीकरण](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), और
[Microsoft Entra सुरक्षा](../../05-AdvancedTopics/mcp-security-entra/README.md).
इसके बाद, वापस जाएँ [परीक्षण](../08-testing/README.md) और
[डिप्लॉयमेंट](../09-deployment/README.md).

---

## अतिरिक्त संसाधन

- [MCP Inspector GitHub रिपॉज़िटरी](https://github.com/modelcontextprotocol/inspector)
- [MCP विनिर्देश - प्रोटोकॉल संदेश](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0 विनिर्देश](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->