# MCP Inspector के साथ डीबग करना

यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** शुरुआती। **अनुमानित समय:** सेटअप को छोड़कर 30–45 मिनट।
**आवश्यक पूर्वज्ञान:** [आपका पहला सर्वर](../01-first-server/README.md) और
[Streamable HTTP](../06-http-streaming/README.md).

**यात्रा:** [पिछला: Streamable HTTP](../06-http-streaming/README.md) |
[अगला: MCP सुरक्षा](../../02-Security/README.md).

> [!NOTE]
> इस गाइड में नेटवर्क उदाहरण **Streamable HTTP** ट्रांसपोर्ट का उपयोग करते हैं
> (`--transport http`) और सर्वर के `/mcp` एंडपॉइंट का। पुराना HTTP+SSE
> ट्रांसपोर्ट का (`/sse` एंडपॉइंट) MCP विनिर्देश में अप्रचलित घोषित किया गया था `2025-03-26`; उपयोग करें
> `--transport sse` केवल उन पुराने सर्वरों को जाँचने के लिए, जिन्होंने अभी तक माइग्रेट नहीं किया है।

यह **MCP Inspector** एक आवश्यक डीबगिंग टूल है, जो आपको पूर्ण AI होस्ट एप्लिकेशन की आवश्यकता के बिना अपने MCP सर्वरों को इंटरैक्टिव रूप से जाँचने और समस्याओं का निवारण करने देता है। इसे "MCP के लिए Postman" समझें - यह अनुरोध भेजने, प्रतिक्रियाएँ देखने और यह समझने के लिए विज़ुअल इंटरफ़ेस देता है कि आपका सर्वर कैसे काम करता है।

## आप क्या सीखेंगे

Inspector को सर्वर से कनेक्ट करना, उसके टूल और प्रतिक्रियाएँ जाँचना, और त्रुटि
विवरणों का उपयोग करके किसी अनुरोध की समस्या का निवारण करना।

## MCP Inspector का उपयोग क्यों करें?

MCP सर्वर बनाते समय, आपको अक्सर इन चुनौतियों का सामना करना पड़ेगा:

- **"क्या मेरा सर्वर चल भी रहा है?"** - Inspector कनेक्शन की स्थिति दिखाता है
- **"क्या मेरे टूल सही ढंग से पंजीकृत हैं?"** - Inspector सभी उपलब्ध टूल सूचीबद्ध करता है
- **"प्रतिक्रिया का प्रारूप क्या है?"** - Inspector पूरा JSON प्रतिसाद दिखाता है
- **"यह टूल काम क्यों नहीं कर रहा है?"** - Inspector विस्तृत त्रुटि संदेश दिखाता है

## आवश्यकताएँ

- Node.js 26.14.0 LTS (कमांड-लाइन जाँच के लिए उपयोग किया जाता है)
- npm (Node.js के साथ आता है)
- जाँचने के लिए एक MCP सर्वर (देखें [मॉड्यूल 3.1 - पहला सर्वर](../01-first-server/README.md))

## इंस्टॉलेशन

Inspector 2.17.0 पर एक [अपस्ट्रीम सुरक्षा सलाह](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
का प्रभाव है। इसके बजाय पैच किया हुआ 2.18.0 रिलीज़ उपयोग करें।

इन कमांड के लिए आवश्यक है कि Inspector 2.18.0 आपके npm रजिस्ट्री से उपलब्ध हो।
अगर रजिस्ट्री को यह संस्करण नहीं मिलता है, तो
[सोर्स-बिल्ड निर्देशों](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
का उपयोग CLI-केवल विकल्प के रूप में करें; इसके बजाय कोई पुराना संस्करण न लें।

### विकल्प 1: npx के साथ चलाएँ (त्वरित परीक्षण के लिए अनुशंसित)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### विकल्प 2: ग्लोबल रूप से इंस्टॉल करें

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

प्रोटोकॉल का युग चुनें **आधुनिक** UI में। CLI कमांड में यह शामिल होना चाहिए
`--protocol-era modern`; किसी तात्कालिक लक्ष्य के लिए डिफ़ॉल्ट पुराना मोड हो सकता है।
ऊपर दिया गया सोर्स-बिल्ड विकल्प CLI के लिए है, वेब UI के लिए नहीं।

स्थानीय उदाहरण को पूरा करने के लिए, यह मार्गदर्शिका अपनाएँ
[TypeScript का पहला-सर्वर गाइड](../01-first-server/solution/typescript/README.md):
इसे इंस्टॉल और बिल्ड करें, फिर इसके Inspector CLI कमांड का उपयोग करके `add`
टूल सूचीबद्ध करें। नीचे दिए गए कमांड में सर्वर पथ प्लेसहोल्डर हैं; उनकी जगह अपने सर्वर के पथ
रखें।

### stdio सर्वर (स्थानीय प्रक्रिया)

उन सर्वरों के लिए जो मानक इनपुट/आउटपुट के माध्यम से संचार करते हैं:

Inspector सर्वर को न्यूनतम परिवेश के साथ शुरू करता है, इसलिए शेल वेरिएबल
अपने-आप फ़ॉरवर्ड नहीं होते। उपयोग करें `-e` केवल गैर-संवेदनशील मानों के लिए।
जिन सर्वरों को क्रेडेंशियल की आवश्यकता होती है, उनके लिए अपने परिवेश के अनुसार उपयुक्त सुरक्षित क्रेडेंशियल तंत्र
का उपयोग करें; सीक्रेट को आर्ग्युमेंट में न रखें।

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

कमांड आर्ग्युमेंट प्रक्रिया सूची और शेल इतिहास में दिखाई दे सकते हैं। वास्तविक क्रेडेंशियल
कमांड लाइन पर न रखें।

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

## Inspector इंटरफ़ेस का अवलोकन

निम्नलिखित वैचारिक आरेख Inspector सत्र दर्शाता है; यह वर्तमान UI का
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

## टूल का परीक्षण

### उपलब्ध टूल की सूची देखना

इनपुट स्कीमा उन पैरामीटरों का वर्णन करता है जिन्हें टूल स्वीकार करता है।

1. क्लिक करें **टूल** टैब पर
2. Inspector अपने-आप कॉल करता है `tools/list`
3. आपको सभी पंजीकृत टूल इनके साथ दिखेंगे:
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

### टूल की त्रुटियों को डीबग करना

टूल विफल होने पर, Inspector यह दिखाता है:

निम्नलिखित एक उदाहरणात्मक प्रोटोकॉल त्रुटि है। कुछ टूल विफलताएँ इसके बजाय
टूल परिणाम लौटाती हैं, जिसमें `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

आम त्रुटि कोड:
| कोड | अर्थ |
|------|---------|
| -32700 | पार्स त्रुटि (अमान्य JSON) |
| -32600 | अमान्य अनुरोध |
| -32601 | विधि नहीं मिली |
| -32602 | अमान्य पैरामीटर |
| -32603 | आंतरिक त्रुटि |

---

## संसाधनों का परीक्षण

### संसाधनों की सूची देखना

URI किसी संसाधन की पहचान करता है; उसका MIME प्रकार बताता है कि किस तरह की सामग्री
वह लौटाता है, जैसे `application/json`.

1. क्लिक करें **संसाधन** टैब पर
2. Inspector कॉल करता है `resources/list`
3. आपको ये दिखेंगे:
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

## प्रॉम्प्ट का परीक्षण

### प्रॉम्प्ट की सूची देखना

1. क्लिक करें **प्रॉम्प्ट** टैब पर
2. Inspector कॉल करता है `prompts/list`
3. उपलब्ध प्रॉम्प्ट टेम्पलेट देखें

### प्रॉम्प्ट प्राप्त करना

1. कोई प्रॉम्प्ट चुनें
2. आवश्यक तर्क भरें
3. क्लिक करें **प्रॉम्प्ट प्राप्त करें**
4. रेंडर किए गए प्रॉम्प्ट संदेश देखें

---

## संदेश लॉग का विश्लेषण

संदेश लॉग MCP प्रोटोकॉल संदेश दिखाता है। `2026-07-28` में कोई
`initialize` हैंडशेक नहीं होता, और पहले कोई अनुरोध करना आवश्यक नहीं है। हर सर्वर को इसे
लागू करना अनिवार्य है `server/discover`; क्लाइंट इसे कॉल कर सकता है, या एक सामान्य
अनुरोध पहले भेज सकता है, क्योंकि प्रत्येक अनुरोध में अपना संस्करण और क्षमताएँ होती हैं
में `_meta`.

नीचे दिए गए दो ट्रांसक्रिप्ट **दो वैध क्रमों के उदाहरण हैं**, नियम नहीं
जिसका पालन Inspector या कोई अन्य क्लाइंट करता हो। इन्हें संक्षिप्त किया गया है: पठनीयता के लिए इनमें
अनिवार्य अनुरोध मेटाडेटा और सामग्री शामिल नहीं हैं। संपूर्ण जानकारी के लिए
[मैन्युअल HTTP उदाहरण](../08-testing/README.md#manual-testing) का उपयोग कच्चे अनुरोधों के लिए करें।

**उदाहरण A: यह क्लाइंट पहले खोज करता है.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**उदाहरण B: यह क्लाइंट खोज छोड़ देता है.** `tools/list` पहला आधुनिक
अनुरोध है, और सफल होता है:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

साझा `first-request-without-discovery` चरण
[3.17 वायर ट्रांसक्रिप्ट में](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) जाँचता है
उदाहरण B को वास्तविक सर्वर के विरुद्ध। इसे इसके साथ चलाएँ
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### किन बातों पर ध्यान दें

- **अनुरोध/प्रतिक्रिया के जोड़े**: हर `→` के अनुरूप एक प्रतिक्रिया होनी चाहिए `←`
- **त्रुटि संदेश**: देखें `"error"` प्रतिक्रियाओं में
- **समय**: लंबे अंतराल प्रदर्शन संबंधी समस्याओं का संकेत हो सकते हैं
- **प्रोटोकॉल संस्करण**: हर अनुरोध का `_meta` सर्वर के `supportedVersions`से एक संस्करण घोषित करता है; असमर्थित संस्करण पर त्रुटि लौटती है `-32022`

---

## VS Code एकीकरण

आप Inspector को सीधे VS Code से चला सकते हैं:

### launch.json का उपयोग करना

बिल्ड किया हुआ [TypeScript का पहला-सर्वर नमूना](../01-first-server/solution/typescript/README.md)
VS Code वर्कस्पेस के रूप में खोलें। निम्न कॉन्फ़िगरेशन इसका उपयोग करते हैं
`build/index.js`; पहले नमूने को बिल्ड करें।

पहले एक नया यादृच्छिक `MCP_INSPECTOR_API_TOKEN` परिवेश में जनरेट करें
जिसका उपयोग VS Code शुरू करने के लिए किया जाएगा। उदाहरण के लिए, Node.js उपलब्ध वाले शेल में:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

उस परिवेश से VS Code शुरू करें, ताकि उसके टास्क और लॉन्च कॉन्फ़िगरेशन
को वही मान मिले। टोकन साझा न करें।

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

### टास्क का उपयोग करना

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
Inspector की अपनी ब्राउज़र विंडो बंद करता है; इसका `endsPattern` वेब सेवा के तैयार होने के संदेश की प्रतीक्षा करता है।
टोकन और स्थानीय URL को निजी रखें।

---

## डीबगिंग के आम परिदृश्य

### परिदृश्य 1: सर्वर कनेक्ट नहीं होगा

**लक्षण:** Inspector "डिस्कनेक्ट" दिखाता है या "कनेक्ट हो रहा है..." पर अटक जाता है

**जाँच-सूची:**
1. ✅ क्या सर्वर कमांड सही है?
2. ✅ क्या सभी निर्भरताएँ इंस्टॉल हैं?
3. ✅ क्या सर्वर पथ पूर्ण है या वर्तमान डायरेक्टरी के सापेक्ष है?
4. ✅ क्या आवश्यक परिवेश वेरिएबल सेट हैं?

**डीबग करने के चरण:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### परिदृश्य 2: टूल दिखाई नहीं दे रहे

**लक्षण:** टूल टैब में खाली सूची दिखती है

**संभावित कारण:**
1. सर्वर आरंभीकरण के दौरान टूल पंजीकृत नहीं किए गए
2. स्टार्टअप के बाद सर्वर क्रैश हो गया
3. `tools/list` हैंडलर खाली ऐरे लौटा रहा है

**डीबग करने के चरण:**
1. संदेश लॉग में `tools/list` प्रतिक्रिया देखें
2. अपने टूल पंजीकरण कोड में लॉगिंग जोड़ें
3. जाँचें कि `@mcp.tool()` डेकोरेटर मौजूद हैं (Python)

### परिदृश्य 3: टूल त्रुटि लौटाता है

**लक्षण:** टूल कॉल त्रुटि प्रतिक्रिया लौटाता है

**डीबग करने का तरीका:**
1. त्रुटि संदेश ध्यान से पढ़ें
2. जाँचें कि पैरामीटर के प्रकार स्कीमा से मेल खाते हैं
3. try/और विस्तृत त्रुटि संदेशों वाला catch जोड़ें
4. स्टैक ट्रेस के लिए सर्वर लॉग जाँचें

**बेहतर त्रुटि प्रबंधन का उदाहरण:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### परिदृश्य 4: संसाधन की सामग्री खाली है

**लक्षण:** संसाधन लौटता है, लेकिन सामग्री खाली या null है

**जाँच-सूची:**
1. ✅ फ़ाइल पथ या URI सही है
2. ✅ सर्वर को संसाधन पढ़ने की अनुमति है
3. ✅ संसाधन की सामग्री सही ढंग से लौटाई जा रही है

---

## Inspector की उन्नत सुविधाएँ

### कस्टम हेडर (HTTP और SSE)

इन कमांड में एक प्लेसहोल्डर टोकन का उपयोग होता है। वास्तविक क्रेडेंशियल कमांड लाइन पर देने से बचें,
जहाँ अन्य प्रक्रियाएँ या शेल इतिहास उन्हें उजागर कर सकते हैं।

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

### Inspector त्रुटियों के लिए स्टैक ट्रेस

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (या `DEBUG`) विफल होने पर Inspector को पूरा स्टैक ट्रेस प्रिंट करने देता है। यह देखने के लिए कि आपका सर्वर क्या कर रहा है, उसका stderr आउटपुट देखें, जिसे Inspector वेब UI में दिखाता है, और इतिहास पैनल में मौजूद संदेश देखें।

### सत्र रिकॉर्ड करना

बाद में विश्लेषण के लिए Inspector संदेश लॉग निर्यात कर सकता है:
1. क्लिक करें **लॉग निर्यात करें** संदेश पैनल में
2. JSON फ़ाइल सहेजें
3. साझा करने से पहले, लॉग से क्रेडेंशियल, टोकन, व्यक्तिगत डेटा और अन्य
   संवेदनशील जानकारी हटा दें।

---

## सर्वोत्तम तरीके

1. **जल्दी और बार-बार परीक्षण करें** - विकास के दौरान Inspector का उपयोग करें, केवल चीज़ें बिगड़ने पर नहीं
2. **सरल शुरुआत करें** - जटिल टूल कॉल से पहले बुनियादी कनेक्टिविटी जाँचें
3. **स्कीमा जाँचें** - कई त्रुटियाँ पैरामीटर प्रकारों के मेल न खाने से होती हैं
4. **त्रुटि संदेश पढ़ें** - MCP त्रुटियाँ आम तौर पर स्पष्ट जानकारी देती हैं
5. **Inspector खुला रखें** - विकास के दौरान समस्याएँ पकड़ने में यह मदद करता है

---

## सारांश

Inspector आपको सर्वर की सुविधाएँ खोजने और कॉल करने तथा
प्रतिक्रियाओं की जाँच करने में मदद करता है। इस पाठ के उदाहरणों के लिए आधुनिक प्रोटोकॉल मोड का उपयोग करें।

## अपनी समझ जाँचें

1. टूल सूचीबद्ध करने पर Inspector क्या दिखाता है?
2. क्या स्थानीय टूल कॉल का सफल होना साबित करता है कि रिमोट डिप्लॉयमेंट सुरक्षित है?

टूल सूची सर्वर के उपलब्ध टूल का वर्णन करती है। सफल कॉल से व्यवहार की जाँच करने में मदद
मिलती है, लेकिन इससे रिमोट डिप्लॉयमेंट की सुरक्षा स्थापित नहीं होती।

## आगे क्या है

आगे बढ़ें [MCP सुरक्षा](../../02-Security/README.md). फिर इनका अभ्यास करें
[सरल प्रमाणीकरण](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), और
[Microsoft Entra सुरक्षा](../../05-AdvancedTopics/mcp-security-entra/README.md).
इसके बाद वापस आएँ [परीक्षण](../08-testing/README.md) और
[डिप्लॉयमेंट](../09-deployment/README.md).

---

## अतिरिक्त संसाधन

- [MCP Inspector GitHub Repository](https://github.com/modelcontextprotocol/inspector)
- [MCP Specification - Protocol Messages](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0 Specification](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->