# लोकप्रिय MCP होस्ट क्लाइंट सेट अप करना

यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** शुरुआती; वैकल्पिक। **अनुमानित समय:** 45–90 मिनट, छोड़कर
सेटअप। **पूर्वापेक्षा:** [आपका पहला सर्वर](../01-first-server/README.md).

**वैकल्पिक पथ:** से [आपका पहला सर्वर](../01-first-server/README.md);
फिर लौटें [सीखने के पथ पर](../README.md#your-learning-path).

> [!NOTE]
> इस गाइड में HTTP उदाहरणों में **Streamable HTTP** ट्रांसपोर्ट का उपयोग किया गया है, जो यहाँ उपलब्ध है
> सर्वर के `/mcp` एंडपॉइंट पर (उदाहरण के लिए `http://localhost:8080/mcp`)।
> पुराना HTTP+SSE ट्रांसपोर्ट (`/sse` एंडपॉइंट) MCP specification में पदावनत किया गया था
> `2025-03-26`; इसका उपयोग केवल उन पुराने सर्वरों के लिए करें जिन्होंने अभी तक माइग्रेट नहीं किया है।
> ये `localhost` उदाहरण केवल स्थानीय हैं। दूरस्थ सर्वरों के लिए HTTPS और
> उचित प्रमाणीकरण और प्राधिकरण आवश्यक हैं।

यह गाइड बताती है कि लोकप्रिय AI होस्ट
एप्लिकेशन के साथ MCP सर्वरों को कैसे कॉन्फ़िगर और उपयोग करें। हर होस्ट का कॉन्फ़िगरेशन तरीका अलग होता है। इसके
दस्तावेज़ देखें कि सर्वर के प्रोटोकॉल संशोधन और सुविधाओं के लिए समर्थन उपलब्ध है या नहीं।

## आप क्या सीखेंगे

होस्ट और उसके MCP क्लाइंट पहचानें, स्थानीय या HTTP कनेक्शन चुनें, और
कनेक्ट करने से पहले सर्वर को आवश्यक अनुमतियों की समीक्षा करें।

## MCP होस्ट क्या है?

एक **MCP होस्ट** एक AI एप्लिकेशन है जो हर उस
सर्वर के लिए MCP क्लाइंट बनाता है जिससे वह कनेक्ट होता है। होस्ट वह इंटरफ़ेस है जिसका आप उपयोग करते हैं; क्लाइंट
सर्वरों के साथ संदेशों का आदान-प्रदान करते हैं, जो टूल और डेटा उपलब्ध कराते हैं।

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## पूर्वापेक्षाएँ

- कनेक्ट करने के लिए एक MCP सर्वर (देखें [मॉड्यूल 3.1 - पहला सर्वर](../01-first-server/README.md))
- आपके सिस्टम पर होस्ट एप्लिकेशन इंस्टॉल होना चाहिए
- JSON कॉन्फ़िगरेशन फ़ाइलों से बुनियादी परिचय

---

## 1. Claude Desktop

**Claude Desktop** Anthropic का आधिकारिक डेस्कटॉप एप्लिकेशन है, जिसमें MCP का मूल समर्थन है।

### Claude Desktop इंस्टॉल करें

1. यहाँ से Claude Desktop डाउनलोड करें [claude.ai/डाउनलोड](https://claude.ai/download)
2. इंस्टॉल करें और अपने Anthropic खाते से साइन इन करें

### Claude Desktop कॉन्फ़िगर करें

Claude Desktop, MCP सर्वरों को परिभाषित करने के लिए JSON कॉन्फ़िगरेशन फ़ाइल का उपयोग करता है।
नीचे दिए गए पथ और सर्वर नाम के उदाहरण केवल स्थानापन्न हैं; उनकी जगह
आपके इंस्टॉल किए हुए सर्वरों के कमांड डालें। चलाने से पहले हर कमांड की समीक्षा करें।

**कॉन्फ़िगरेशन फ़ाइल का स्थान:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**कॉन्फ़िगरेशन का उदाहरण:**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### कॉन्फ़िगरेशन विकल्प

| फ़ील्ड | विवरण | उदाहरण |
|-------|-------------|---------|
| `command` | चलाया जाने वाला एक्ज़ीक्यूटेबल | `"python"`, `"node"`, `"npx"` |
| `args` | कमांड-लाइन तर्क | `["-m", "my_server"]` |
| `env` | पर्यावरण वेरिएबल | `{"API_KEY": "xxx"}` |
| `cwd` | कार्यशील डायरेक्टरी | `"/path/to/server"` |

> **दूरस्थ सर्वर:** `claude_desktop_config.json` स्थानीय (stdio)
> सर्वर शुरू करता है। Claude Desktop को किसी दूरस्थ Streamable HTTP सर्वर से कनेक्ट करने के लिए खोलें
> **सेटिंग्स → कनेक्टर्स → कस्टम कनेक्टर जोड़ें** और सर्वर का
> `https://.../mcp` URL दर्ज करें। देखें [दूरस्थ MCP सर्वरों से कनेक्ट करें](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### अपने सेटअप की जाँच करें

1. कॉन्फ़िगरेशन फ़ाइल सेव करें
2. Claude Desktop को पूरी तरह रीस्टार्ट करें (बंद करके फिर खोलें)
3. नई बातचीत शुरू करें
4. कनेक्ट किए गए सर्वरों को दर्शाने वाले 🔌 आइकन को देखें
5. Claude से अपने किसी टूल का उपयोग करने को कहकर देखें

### Claude Desktop की समस्या-निवारण

**सर्वर दिखाई नहीं दे रहा:**
- JSON वैलिडेटर से कॉन्फ़िगरेशन फ़ाइल के सिंटैक्स की जाँच करें
- सुनिश्चित करें कि कमांड का पथ सही है
- Claude Desktop के लॉग देखें: मदद → लॉग दिखाएँ

**स्टार्टअप के समय सर्वर क्रैश हो जाता है:**
- पहले टर्मिनल में अपने सर्वर को मैन्युअल रूप से जाँचें
- जाँचें कि पर्यावरण वेरिएबल सही ढंग से सेट हैं
- सुनिश्चित करें कि सभी निर्भरताएँ इंस्टॉल हैं

---

## 2. GitHub Copilot के साथ VS Code

VS Code, GitHub Copilot Chat एक्सटेंशन के माध्यम से MCP का समर्थन करता है।

### VS Code की पूर्वापेक्षाएँ

1. VS Code 1.99+ इंस्टॉल होना चाहिए
2. GitHub Copilot एक्सटेंशन इंस्टॉल होना चाहिए
3. GitHub Copilot Chat एक्सटेंशन इंस्टॉल होना चाहिए

### VS Code कॉन्फ़िगर करें

नए Copilot सत्र के लिए, निर्देशों का पालन करें [VS Code पाठ](../04-vscode/README.md)
और मूल Copilot कॉन्फ़िगरेशन का उपयोग करें। नीचे दिए गए उदाहरण पुराने
एडिटर-प्रबंधित, पदावनत Local harness प्रारूप का उपयोग करते हैं; पात्र मौजूदा
प्रविष्टियाँ Copilot को भेजी जा सकती हैं। देखें [कॉन्फ़िगरेशन संदर्भ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
विभिन्न प्रारूपों और सीमाओं के लिए।

**पुराना वर्कस्पेस कॉन्फ़िगरेशन** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

उन सर्वरों के लिए उपयोग करें `"type": "http"` जो Streamable HTTP ट्रांसपोर्ट का उपयोग करते हैं, और `"type": "sse"` केवल उन सर्वरों के लिए जो अब भी पुराना HTTP+SSE ट्रांसपोर्ट उपयोग करते हैं।

**पुराना उपयोगकर्ता कॉन्फ़िगरेशन:** एडिटर-प्रबंधित उपयोगकर्ता प्रविष्टियाँ उसी
`servers` प्रारूप का उपयोग करती हैं, उदाहरण के लिए:

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

देखें [VS Code में MCP सर्वरों का उपयोग करें](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) सभी विकल्पों के लिए।

### VS Code में MCP का उपयोग

1. चैट सत्र खोलें और चुनें **Copilot** सत्र के लक्ष्य के रूप में।
2. चुनें **टूल कॉन्फ़िगर करें** चैट इनपुट में, ताकि MCP टूल देखें और उन्हें चालू या बंद कर सकें
3. टूल चलाने के लिए सामान्य भाषा का उपयोग करें: "कैलकुलेटर से 25 * 48 की गणना करें"

### VS Code की समस्या-निवारण

**MCP सर्वर लोड नहीं हो रहे:**
- त्रुटि लॉग के लिए आउटपुट पैनल → "MCP" देखें
- विंडो रीलोड करें: Ctrl+Shift+P → "Developer: Reload Window"
- पहले सत्यापित करें कि सर्वर स्वतंत्र रूप से चलता है

---

## 3. Cursor

**Cursor** एक AI-केंद्रित कोड एडिटर है, जिसमें MCP का अंतर्निर्मित समर्थन है।

### Cursor इंस्टॉल करें

1. यहाँ से Cursor डाउनलोड करें [cursor.com](https://cursor.com)
2. इंस्टॉल करें और साइन इन करें

### Cursor कॉन्फ़िगर करें

Cursor, Claude Desktop के समान कॉन्फ़िगरेशन प्रारूप का उपयोग करता है।

**कॉन्फ़िगरेशन फ़ाइल का स्थान:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**कॉन्फ़िगरेशन का उदाहरण:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

यह `github` प्रविष्टि GitHub के आधिकारिक दूरस्थ MCP सर्वर का उपयोग करती है ([github/github-mcp-server](https://github.com/github/github-mcp-server)); पुराना `@modelcontextprotocol/server-github` npm पैकेज संग्रहित है और अब इसका रखरखाव नहीं किया जाता। `${env:GITHUB_PAT}` यह पर्यावरण से GitHub का व्यक्तिगत एक्सेस टोकन पढ़ता है, इसलिए टोकन फ़ाइल में संग्रहीत नहीं होता।

### Cursor में MCP का उपयोग

1. Cursor की AI चैट खोलें (Ctrl+L / Cmd+L)
2. MCP टूल सुझावों में अपने-आप दिखाई देते हैं
3. कनेक्ट किए गए सर्वरों का उपयोग करके AI से काम करने को कहें

---

## 4. Cline

**Cline** एक ओपन-सोर्स कोडिंग एजेंट है, जो VS Code एक्सटेंशन, JetBrains प्लगइन और कमांड-लाइन टूल के रूप में चलता है। इन सभी में MCP का समान समर्थन है। नीचे दिए गए अनुभाग CLI का उपयोग करते हैं।

### Cline इंस्टॉल करें

```bash
npm install -g cline
```

### Cline कॉन्फ़िगर करें

पहले साइन इन करें या मॉडल प्रदाता कॉन्फ़िगर करें:

```bash
cline auth
```

इंटरैक्टिव विज़ार्ड से MCP सर्वर जोड़ें। stdio सर्वर के लिए `--` के बाद का पूरा हिस्सा कमांड और उसके तर्क हैं; दूरस्थ सर्वरों के लिए ट्रांसपोर्ट और URL दें:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

विज़ार्ड के लिए एक इंटरैक्टिव टर्मिनल आवश्यक है (TTY).

### Cline का उपयोग

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

देखें `cline --help` और [cline.bot](https://cline.bot) सभी विकल्पों के लिए।

---

## 5. Windsurf

**Windsurf** एक अन्य AI-संचालित कोड एडिटर है, जिसमें MCP का समर्थन है।

### Windsurf कॉन्फ़िगर करें

Windsurf अब Devin Desktop का हिस्सा है, और इसका MCP सेटअप बदल गया है। MCP सर्वर एक `mcp_config.json` फ़ाइल में कॉन्फ़िगर किए जाते हैं, जो किसी प्रोजेक्ट के लिए हो सकती है (और रिपॉज़िटरी में कमिट की गई हो) या आपके उपयोगकर्ता खाते के लिए। फ़ाइल के स्थान और प्रारूप का विवरण [MCP दस्तावेज़ों](https://docs.windsurf.com/windsurf/cascade/mcp)में दिया गया है। यह stdio, Streamable HTTP और SSE ट्रांसपोर्ट का समर्थन करता है।

---

## ट्रांसपोर्ट प्रकारों की तुलना

समर्थित ट्रांसपोर्ट और प्रोटोकॉल
संस्करणों के लिए होस्ट के मौजूदा दस्तावेज़ देखें। MCP दो मानक ट्रांसपोर्ट परिभाषित करता है:

- **stdio** (मानक इनपुट/आउटपुट) होस्ट को उसके द्वारा शुरू की गई स्थानीय प्रक्रिया से कनेक्ट करता है।
- **Streamable HTTP** स्थानीय या दूरस्थ सर्वर से कनेक्ट हो सकता है (एंडपॉइंट आम तौर पर
  `/mcp`).

पुराना HTTP+SSE (`/sse`) पदावनत है। कुछ होस्ट अब भी पुराने
सर्वरों के लिए इसे स्वीकार करते हैं, लेकिन नए सर्वरों को Streamable HTTP का उपयोग करना चाहिए।

---

## आम समस्या-निवारण

### सर्वर शुरू नहीं होता

1. **पहले सर्वर को मैन्युअल रूप से जाँचें:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **कमांड का पथ जाँचें:**
   - जहाँ संभव हो, पूर्ण पथों का उपयोग करें
   - सुनिश्चित करें कि एक्ज़ीक्यूटेबल आपके PATH में है

3. **निर्भरताओं की पुष्टि करें:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### सर्वर कनेक्ट होता है, लेकिन टूल काम नहीं करते

1. **सर्वर लॉग देखें** - ज़्यादातर होस्ट में लॉगिंग के विकल्प होते हैं
2. **टूल पंजीकरण की पुष्टि करें** - जाँच के लिए MCP Inspector का उपयोग करें
3. **अनुमतियाँ जाँचें** - कुछ टूल को फ़ाइलों या/नेटवर्क तक पहुँच चाहिए

### पर्यावरण वेरिएबल पास नहीं किए गए

- कुछ होस्ट पर्यावरण वेरिएबल को फ़िल्टर करते हैं
- का उपयोग करें `env` कॉन्फ़िगरेशन फ़ील्ड स्पष्ट रूप से
- कॉन्फ़िगरेशन फ़ाइलों में संवेदनशील डेटा रखने से बचें (सीक्रेट प्रबंधन का उपयोग करें)

---

## सुरक्षा के सर्वोत्तम तरीके

1. **API कुंजियाँ कभी कमिट न करें** कॉन्फ़िगरेशन फ़ाइलों में
2. **पर्यावरण वेरिएबल का उपयोग करें** संवेदनशील डेटा के लिए
3. **सर्वर की अनुमतियाँ सीमित रखें** केवल आवश्यक चीज़ों तक
4. **सर्वर कोड की समीक्षा करें** अपने सिस्टम तक पहुँच देने से पहले
5. **अनुमति-सूचियों का उपयोग करें** फ़ाइल सिस्टम और नेटवर्क तक पहुँच के लिए

## अपनी समझ जाँचें

होस्ट में जोड़ने से पहले सर्वर की समीक्षा क्यों करें? सर्वर के टूल उन
फ़ाइलों या नेटवर्क तक पहुँच सकते हैं, जिनकी अनुमतियाँ आपकी मशीन पर उन्हें दी गई हैं।

## सारांश

MCP होस्ट क्लाइंट के माध्यम से हर सर्वर से कनेक्ट होता है। ऐसा ट्रांसपोर्ट चुनें
जिसका दोनों पक्ष समर्थन करते हों, और कनेक्ट करने से पहले सर्वर की अनुमतियों की समीक्षा करें।

---

## आगे क्या

लौटें [सीखने के पथ पर](../README.md#your-learning-path). संबंधित
सामग्री के लिए देखें [MCP Inspector](../13-mcp-inspector/README.md),
[आपका पहला सर्वर](../01-first-server/README.md), या
[उन्नत विषय](../../05-AdvancedTopics/README.md).

---

## अतिरिक्त संसाधन

- [Claude Desktop MCP दस्तावेज़](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [VS Code में MCP सर्वरों का उपयोग करें](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP Specification - Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Cursor MCP दस्तावेज़](https://cursor.com/docs/context/mcp)
- [आधिकारिक MCP सर्वर रजिस्ट्री](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->