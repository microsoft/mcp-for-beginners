# MCP Inspector बाट डिबग गर्ने

यो पाठको लक्ष्य [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** सुरुआती। **अनुमानित समय:** सेटअपबाहेक ३०–४५ मिनेट।
**पूर्वापेक्षा:** [तपाईंको पहिलो सर्भर](../01-first-server/README.md) र
[Streamable HTTP](../06-http-streaming/README.md).

**यात्रा:** [अघिल्लो: Streamable HTTP](../06-http-streaming/README.md) |
[अर्को: MCP सुरक्षा](../../02-Security/README.md).

> [!NOTE]
> यस मार्गदर्शिकाका नेटवर्क उदाहरणहरूले **Streamable HTTP** ट्रान्सपोर्ट
> (`--transport http`) र सर्भरको `/mcp` एन्डपोइन्ट प्रयोग गर्छन्। पुरानो HTTP+SSE
> ट्रान्सपोर्ट (`/sse` एन्डपोइन्ट) MCP spec मा बहिष्कृत गरिएको थियो `2025-03-26`; प्रयोग गर्नुहोस्
> `--transport sse` अहिलेसम्म माइग्रेट नभएका पुराना सर्भरहरू परीक्षण गर्न मात्र।

यो **MCP Inspector** एउटा अत्यावश्यक डिबगिङ उपकरण हो, जसले पूर्ण AI होस्ट एप्लिकेसन आवश्यक नपारी तपाईंका MCP सर्भरहरूसँग अन्तर्क्रियात्मक रूपमा परीक्षण र समस्या समाधान गर्न दिन्छ। यसलाई “MCP का लागि Postman” जस्तै सम्झनुहोस्—यसले अनुरोध पठाउन, प्रतिक्रियाहरू हेर्न र तपाईंको सर्भरले कसरी व्यवहार गर्छ बुझ्न दृश्य इन्टरफेस उपलब्ध गराउँछ।

## तपाईंले के सिक्नुहुनेछ

Inspector लाई सर्भरसँग जडान गर्ने, यसका टुल र प्रतिक्रियाहरू निरीक्षण गर्ने, र अनुरोधको समस्या समाधान गर्न त्रुटि
विवरणहरू प्रयोग गर्ने।

## MCP Inspector किन प्रयोग गर्ने?

MCP सर्भरहरू बनाउँदा तपाईंले प्रायः यस्ता चुनौतीहरू सामना गर्नुहुनेछ:

- **"के मेरो सर्भर चलिरहेको पनि छ?"** - Inspector ले जडानको स्थिति देखाउँछ
- **"के मेरा टुलहरू सही रूपमा दर्ता भएका छन्?"** - Inspector ले उपलब्ध सबै टुलहरू सूचीबद्ध गर्छ
- **"प्रतिक्रियाको ढाँचा कस्तो छ?"** - Inspector ले पूरा JSON प्रतिक्रियाहरू देखाउँछ
- **"यो टुल किन काम गरिरहेको छैन?"** - Inspector ले विस्तृत त्रुटि सन्देशहरू देखाउँछ

## पूर्वापेक्षाहरू

- Node.js 26.14.0 LTS (कमाण्ड-लाइन जाँचका लागि प्रयोग गरिन्छ)
- npm (Node.js सँगै आउँछ)
- परीक्षण गर्न एउटा MCP सर्भर (हेर्नुहोस् [मोड्युल ३.१ - पहिलो सर्भर](../01-first-server/README.md))

## स्थापना

Inspector 2.17.0 मा [अपस्ट्रिम सुरक्षा सल्लाह](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
को असर परेको छ। यसको सट्टा प्याच गरिएको 2.18.0 संस्करण प्रयोग गर्नुहोस्।

यी कमाण्डहरूका लागि तपाईंको npm रजिस्ट्रीबाट Inspector 2.18.0 उपलब्ध हुनुपर्छ।
यदि रजिस्ट्रीले त्यो संस्करण फेला पार्न सकेन भने,
[स्रोतबाट बिल्ड गर्ने निर्देशनहरू](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
प्रयोग गरेर पुरानो संस्करणको सट्टा CLI-मात्र विकल्प अपनाउनुहोस्।

### विकल्प १: npx मार्फत चलाउनुहोस् (छिटो परीक्षणका लागि सिफारिस गरिएको)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### विकल्प २: विश्वव्यापी रूपमा स्थापना गर्नुहोस्

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### विकल्प ३: आफ्नो परियोजनामा थप्नुहोस्

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

थप्नुहोस् `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## आफ्नो सर्भरसँग जडान गर्ने

प्रोटोकलको युग चयन गर्नुहोस् **आधुनिक** UI मा। CLI कमाण्डहरूमा
`--protocol-era modern`समावेश हुनुपर्छ; तत्काल प्रयोगको लक्ष्यका लागि पूर्वनिर्धारित रूपमा पुरानो मोड हुन सक्छ।
माथिको स्रोतबाट बिल्ड गर्ने विकल्पले CLI लाई समेट्छ, वेब UI लाई होइन।

स्थानीय रूपमा पूरा उदाहरणका लागि,
[TypeScript को पहिलो सर्भरसम्बन्धी मार्गदर्शिका](../01-first-server/solution/typescript/README.md):
अनुसरण गरी बिल्ड गर्नुहोस्, त्यसपछि यसको Inspector CLI कमाण्ड प्रयोग गरेर `add`
टुल सूचीबद्ध गर्नुहोस्। तलका कमाण्डहरूमा नमुना सर्भर पथहरू छन्; तिनलाई आफ्नै सर्भरका
पथहरूले बदल्नुहोस्।

### stdio सर्भरहरू (स्थानीय प्रक्रिया)

मानक इनपुट/आउटपुटमार्फत सञ्चार गर्ने सर्भरहरूका लागि:

Inspector ले सर्भरलाई न्यूनतम वातावरणमा सुरु गर्छ, त्यसैले शेलका भेरिएबलहरू
स्वतः पठाइँदैनन्। प्रयोग गर्नुहोस् `-e` गोप्य नभएका मानहरूका लागि मात्र।
प्रमाणपत्र आवश्यक पर्ने सर्भरहरूका लागि, आर्गुमेन्टमा गोप्य जानकारी राख्नुको सट्टा
आफ्नो वातावरणअनुसार उपयुक्त सुरक्षित प्रमाणपत्र संयन्त्र प्रयोग गर्नुहोस्।

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

कमाण्डका आर्गुमेन्टहरू प्रक्रिया सूची र शेल इतिहासमा देखिन सक्छन्। वास्तविक
प्रमाणपत्रहरू कमाण्ड लाइनमा नराख्नुहोस्।

### Streamable HTTP सर्भरहरू (नेटवर्क)

HTTP सेवाका रूपमा चलिरहेका सर्भरहरूका लागि:

1. पहिले आफ्नो सर्भर सुरु गर्नुहोस्:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Inspector सुरु गरेर जडान गर्नुहोस्:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Inspector इन्टरफेसको परिचय

तलको अवधारणात्मक रेखाचित्रले Inspector सत्र देखाउँछ; यो हालको UI को
ठ्याक्कै स्क्रिनसट भने होइन:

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

## टुलहरू परीक्षण गर्ने

### उपलब्ध टुलहरू सूचीबद्ध गर्ने

इनपुट स्किमाले टुलले स्वीकार गर्ने प्यारामिटरहरू वर्णन गर्छ।

1. क्लिक गर्नुहोस् **टुलहरू** ट्याब
2. Inspector ले स्वतः कल गर्छ `tools/list`
3. तपाईंले दर्ता भएका सबै टुलहरू र तिनका यी विवरणहरू देख्नुहुनेछ:
   - टुलको नाम
   - विवरण
   - इनपुट स्किमा (प्यारामिटरहरू)

### टुल आह्वान गर्ने

1. सूचीबाट एउटा टुल चयन गर्नुहोस्
2. फर्ममा आवश्यक प्यारामिटरहरू भर्नुहोस्
3. क्लिक गर्नुहोस् **टुल चलाउनुहोस्**
4. नतिजा प्यानलमा प्रतिक्रिया हेर्नुहोस्

**उदाहरण: क्यालकुलेटर टुल परीक्षण गर्ने**

यो उदाहरणका लागि देखाइएको नतिजा हो; ठ्याक्कै पाठ सर्भरमा निर्भर हुन्छ।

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

### टुलका त्रुटिहरू डिबग गर्ने

टुल असफल हुँदा Inspector ले यी कुरा देखाउँछ:

तलको उदाहरण प्रोटोकल त्रुटिको हो। केही टुल असफल हुँदा यसको सट्टा
टुल नतिजा फर्काउँछन्, जसमा `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

सामान्य त्रुटि कोडहरू:
| कोड | अर्थ |
|------|---------|
| -32700 | पार्स त्रुटि (अमान्य JSON) |
| -32600 | अमान्य अनुरोध |
| -32601 | विधि फेला परेन |
| -32602 | अमान्य प्यारामिटरहरू |
| -32603 | आन्तरिक त्रुटि |

---

## स्रोतहरू परीक्षण गर्ने

### स्रोतहरू सूचीबद्ध गर्ने

URI ले स्रोत पहिचान गर्छ; यसको MIME प्रकारले यसले फर्काउने
सामग्रीको प्रकार, जस्तै `application/json`.

1. क्लिक गर्नुहोस् **स्रोतहरू** ट्याब
2. Inspector ले कल गर्छ `resources/list`
3. तपाईंले यी कुरा देख्नुहुनेछ:
   - स्रोत URI हरू
   - नाम र विवरणहरू
   - MIME प्रकारहरू

### स्रोत पढ्ने

1. एउटा स्रोत चयन गर्नुहोस्
2. क्लिक गर्नुहोस् **स्रोत पढ्नुहोस्**
3. फर्काइएको सामग्री हेर्नुहोस्

**उदाहरणका लागि देखाइएको आउटपुट:** तपाईंको सर्भरको स्रोत र सामग्री फरक हुनेछन्।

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

## प्रम्प्टहरू परीक्षण गर्ने

### प्रम्प्टहरू सूचीबद्ध गर्ने

1. क्लिक गर्नुहोस् **प्रम्प्टहरू** ट्याब
2. Inspector ले कल गर्छ `prompts/list`
3. उपलब्ध प्रम्प्ट टेम्प्लेटहरू हेर्नुहोस्

### प्रम्प्ट प्राप्त गर्ने

1. एउटा प्रम्प्ट चयन गर्नुहोस्
2. आवश्यक आर्गुमेन्टहरू भर्नुहोस्
3. क्लिक गर्नुहोस् **प्रम्प्ट प्राप्त गर्नुहोस्**
4. रेन्डर गरिएका प्रम्प्ट सन्देशहरू हेर्नुहोस्

---

## सन्देश लग विश्लेषण

सन्देश लगले MCP प्रोटोकलका सन्देशहरू देखाउँछ। `2026-07-28` मा कुनै
`initialize` ह्यान्डशेक हुँदैन, र कुनै अनुरोध पहिले आउनुपर्दैन। प्रत्येक सर्भरले अनिवार्य रूपमा
कार्यान्वयन गर्नुपर्छ `server/discover`; क्लाइन्टले यसलाई कल गर्न सक्छ, वा सामान्य
अनुरोध पहिले पठाउन सक्छ, किनकि प्रत्येक अनुरोधमा आफ्नै संस्करण र क्षमता हुन्छन्
। `_meta`.

तलका दुई ट्रान्सक्रिप्टहरू **दुई मान्य क्रमका उदाहरण हुन्**, नियम होइनन्
जसलाई Inspector वा अन्य कुनै क्लाइन्टले पालना गर्छ। तिनीहरू संक्षिप्त गरिएका छन्: पढ्न सजिलो होस् भनेर अनिवार्य अनुरोध मेटाडेटा र सामग्री हटाइएको छ। पूर्ण विवरणका लागि
कच्चा अनुरोधहरूको
[म्यानुअल HTTP उदाहरण](../08-testing/README.md#manual-testing) प्रयोग गर्नुहोस्।

**उदाहरण A: यो क्लाइन्टले पहिले खोज गर्छ.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**उदाहरण B: यो क्लाइन्टले खोजी चरण छोड्छ.** `tools/list` पहिलो आधुनिक
अनुरोध हो, र सफल हुन्छ:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

यो `first-request-without-discovery` चरण साझा
[3.17 वायर ट्रान्सक्रिप्टमा](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) जाँच गर्छ
वास्तविक सर्भरमा उदाहरण B लाई। यसलाई चलाउनुहोस्
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### के कुरामा ध्यान दिने

- **अनुरोध/प्रतिक्रिया जोडीहरू**: प्रत्येक `→` सँग मिल्दो एउटा हुनुपर्छ `←`
- **त्रुटि सन्देशहरू**: खोज्नुहोस् `"error"` प्रतिक्रियाहरूमा
- **समय**: लामो अन्तरालले कार्यसम्पादन समस्या जनाउन सक्छ
- **प्रोटोकल संस्करण**: प्रत्येक अनुरोधको `_meta` ले सर्भरको संस्करण घोषणा गर्छ `supportedVersions`; असमर्थित संस्करणले त्रुटि फर्काउँछ `-32022`

---

## VS Code एकीकरण

तपाईं Inspector लाई सिधै VS Code बाट चलाउन सक्नुहुन्छ:

### launch.json प्रयोग गर्ने

बिल्ड गरिएको [TypeScript को पहिलो सर्भर नमुना](../01-first-server/solution/typescript/README.md)
लाई VS Code कार्यक्षेत्रका रूपमा खोल्नुहोस्। तलका कन्फिगरेसनहरूले यसको
`build/index.js`प्रयोग गर्छन्; पहिले नमुना बिल्ड गर्नुहोस्।

पहिले नयाँ, अनियमित `MCP_INSPECTOR_API_TOKEN` वातावरणमा
बनाउनुहोस्, जुन VS Code सुरु गर्न प्रयोग हुनेछ। उदाहरणका लागि, Node.js उपलब्ध भएको शेलमा:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

त्यही वातावरणबाट VS Code सुरु गर्नुहोस्, ताकि यसका टास्क र लन्च कन्फिगरेसनले
उही मान प्राप्त गरून्। टोकन साझा नगर्नुहोस्।

थप्नुहोस् `.vscode/launch.json`:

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

### टास्कहरू प्रयोग गर्ने

थप्नुहोस् `.vscode/tasks.json`:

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

टास्क र ब्राउजरले वातावरणबाट प्राप्त उही टोकन प्रयोग गर्छन्। टास्कले
Inspector को आफ्नै ब्राउजर विन्डो बन्द गर्छ; यसको `endsPattern` ले वेब
सेवाको तयार भएको सन्देश पर्खन्छ। टोकन र स्थानीय URL गोप्य राख्नुहोस्।

---

## डिबग गर्ने सामान्य अवस्थाहरू

### अवस्था १: सर्भर जडान हुँदैन

**लक्षणहरू:** Inspector ले “जडान विच्छेद भयो” देखाउँछ वा “जडान हुँदैछ...” मा अड्किन्छ

**जाँचसूची:**
1. ✅ सर्भर कमाण्ड सही छ?
2. ✅ सबै निर्भरताहरू स्थापना भएका छन्?
3. ✅ सर्भरको पथ निरपेक्ष छ वा हालको डाइरेक्टरीअनुसार छ?
4. ✅ आवश्यक वातावरणीय भेरिएबलहरू सेट गरिएका छन्?

**डिबग गर्ने चरणहरू:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### अवस्था २: टुलहरू देखिँदैनन्

**लक्षणहरू:** टुलहरू ट्याबमा खाली सूची देखिन्छ

**सम्भावित कारणहरू:**
1. सर्भर सुरु हुँदा टुलहरू दर्ता भएनन्
2. सुरु भएपछि सर्भर क्र्यास भयो
3. `tools/list` ह्यान्डलरले खाली एरे फर्कायो

**डिबग गर्ने चरणहरू:**
1. सन्देश लगमा `tools/list` प्रतिक्रिया
2. आफ्नो टुल दर्ता गर्ने कोडमा लगिङ थप्नुहोस्
3. पुष्टि गर्नुहोस् कि `@mcp.tool()` डेकोरेटरहरू छन् (Python)

### अवस्था ३: टुलले त्रुटि फर्काउँछ

**लक्षणहरू:** टुल कलले त्रुटि प्रतिक्रिया फर्काउँछ

**डिबग गर्ने तरिका:**
1. त्रुटि सन्देश ध्यानपूर्वक पढ्नुहोस्
2. प्यारामिटरका प्रकारहरू स्किमासँग मेल खान्छन् कि जाँच्नुहोस्
3. थप्नुहोस् try/विस्तृत त्रुटि सन्देशसहित catch
4. स्ट्याक ट्रेसका लागि सर्भर लगहरू जाँच्नुहोस्

**सुधारिएको त्रुटि व्यवस्थापनको उदाहरण:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### अवस्था ४: स्रोतको सामग्री खाली छ

**लक्षणहरू:** स्रोत फर्किन्छ तर सामग्री खाली वा null हुन्छ

**जाँचसूची:**
1. ✅ फाइल पथ वा URI सही छ
2. ✅ सर्भरसँग स्रोत पढ्ने अनुमति छ
3. ✅ स्रोतको सामग्री सही रूपमा फर्काइँदै छ

---

## Inspector का उन्नत सुविधाहरू

### अनुकूल हेडरहरू (HTTP र SSE)

यी कमाण्डहरूले नमुना टोकन प्रयोग गर्छन्। वास्तविक प्रमाणपत्रहरू कमाण्ड
लाइनमा नराख्नुहोस्, जहाँ अन्य प्रक्रियाले वा शेल इतिहासले तिनलाई सार्वजनिक गर्न सक्छ।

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

### Inspector त्रुटिका लागि स्ट्याक ट्रेसहरू

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (वा `DEBUG`) ले असफल हुँदा Inspector लाई पूरा स्ट्याक ट्रेस छाप्न लगाउँछ। तपाईंको सर्भरले के गरिरहेको छ हेर्न, यसको stderr आउटपुट हेर्नुहोस्, जुन Inspector ले वेब UI मा देखाउँछ; साथै इतिहास प्यानलका सन्देशहरू पनि हेर्नुहोस्।

### सत्रहरू रेकर्ड गर्ने

Inspector ले पछि विश्लेषण गर्न सन्देश लगहरू निर्यात गर्न सक्छ:
1. क्लिक गर्नुहोस् **लग निर्यात गर्नुहोस्** सन्देश प्यानलमा
2. JSON फाइल सुरक्षित गर्नुहोस्
3. साझा गर्नुअघि लगबाट प्रमाणपत्र, टोकन, व्यक्तिगत डेटा र अन्य
   संवेदनशील जानकारी हटाउनुहोस्।

---

## उत्तम अभ्यासहरू

1. **चाँडै र बारम्बार परीक्षण गर्नुहोस्** - केही बिग्रिएपछि मात्र होइन, विकासका क्रममा Inspector प्रयोग गर्नुहोस्
2. **सरलबाट सुरु गर्नुहोस्** - जटिल टुल कल गर्नुअघि आधारभूत जडान परीक्षण गर्नुहोस्
3. **स्किमा जाँच्नुहोस्** - धेरै त्रुटिहरू प्यारामिटरका प्रकार नमिल्दा आउँछन्
4. **त्रुटि सन्देशहरू पढ्नुहोस्** - MCP त्रुटिहरू सामान्यतया वर्णनात्मक हुन्छन्
5. **Inspector खुला राख्नुहोस्** - यसले विकास गर्दै गर्दा समस्या पत्ता लगाउन मद्दत गर्छ

---

## सारांश

Inspector ले सर्भरका सुविधाहरू पत्ता लगाउन र कल गर्न तथा
प्रतिक्रियाहरू जाँच्न मद्दत गर्छ। यस पाठका उदाहरणहरूका लागि आधुनिक प्रोटोकल मोड प्रयोग गर्नुहोस्।

## आफ्नो बुझाइ जाँच्नुहोस्

1. टुलहरू सूचीबद्ध गर्दा Inspector ले के देखाउँछ?
2. के सफल स्थानीय टुल कलले टाढाको डिप्लोयमेन्ट सुरक्षित छ भन्ने प्रमाणित गर्छ?

टुल सूचीले सर्भरमा उपलब्ध टुलहरू वर्णन गर्छ। सफल कलले
व्यवहार जाँच्न मद्दत गर्छ, तर टाढाको डिप्लोयमेन्टको सुरक्षा पुष्टि गर्दैन।

## अब के गर्ने

जारी राख्नुहोस् [MCP सुरक्षा](../../02-Security/README.md). त्यसपछि यी विषयहरू पूरा गर्नुहोस्:
[सरल प्रमाणीकरण](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), र
[Microsoft Entra सुरक्षा](../../05-AdvancedTopics/mcp-security-entra/README.md).
त्यसपछि फर्कनुहोस् [परीक्षण](../08-testing/README.md) र
[डिप्लोयमेन्ट](../09-deployment/README.md).

---

## थप स्रोतहरू

- [MCP Inspector GitHub रिपोजिटरी](https://github.com/modelcontextprotocol/inspector)
- [MCP Specification - प्रोटोकल सन्देशहरू](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0 Specification](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->