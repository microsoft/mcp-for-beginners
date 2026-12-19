# लोकप्रिय MCP होस्ट क्लायंट सेट अप करणे

हा धडा यासाठी आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** नवशिक्यांसाठी; ऐच्छिक. **नियोजनाचा अंदाज:** 45–90 मिनिटे, वगळून
सेटअप. **पूर्वतयारी:** [तुमचा पहिला सर्व्हर](../01-first-server/README.md).

**ऐच्छिक मार्ग:** पासून [तुमचा पहिला सर्व्हर](../01-first-server/README.md);
त्यानंतर परत या [शिकण्याच्या मार्गावर](../README.md#your-learning-path).

> [!NOTE]
> या मार्गदर्शकातील HTTP उदाहरणांमध्ये **Streamable HTTP** ट्रान्सपोर्ट वापरले आहे, जो येथे उपलब्ध आहे
> सर्व्हरच्या `/mcp` एंडपॉइंटवर (उदाहरणार्थ `http://localhost:8080/mcp`).
> जुना HTTP+SSE ट्रान्सपोर्ट (`/sse` एंडपॉइंट) MCP specification मध्ये अवनत घोषित करण्यात आला
> `2025-03-26`; अद्याप स्थलांतरित न झालेल्या जुन्या सर्व्हरसाठीच त्याचा वापर करा.
> ही `localhost` उदाहरणे फक्त स्थानिक वापरासाठी आहेत. रिमोट सर्व्हरसाठी HTTPS आणि
> योग्य प्रमाणीकरण आणि प्राधिकरण आवश्यक आहे.

हे मार्गदर्शक लोकप्रिय AI होस्ट अनुप्रयोगांसह MCP सर्व्हर कसे कॉन्फिगर करायचे आणि वापरायचे हे सांगते
प्रत्येक होस्टची कॉन्फिगरेशन पद्धत वेगळी असते. सर्व्हरच्या प्रोटोकॉल आवृत्ती आणि वैशिष्ट्यांसाठी समर्थन आहे का, हे त्याच्या
दस्तऐवजीकरणात तपासा.

## तुम्ही काय शिकाल

होस्ट आणि त्याचे MCP क्लायंट ओळखणे, स्थानिक किंवा HTTP कनेक्शन निवडणे आणि
कनेक्ट करण्यापूर्वी सर्व्हरला आवश्यक असलेल्या परवानग्यांचा आढावा घेणे.

## MCP होस्ट म्हणजे काय?

एक **MCP होस्ट** हा असा AI अनुप्रयोग असतो जो कनेक्ट होणाऱ्या प्रत्येक
सर्व्हरसाठी MCP क्लायंट तयार करतो. तुम्ही वापरत असलेला इंटरफेस म्हणजे होस्ट; क्लायंट
सर्व्हरशी संदेशांची देवाणघेवाण करतात; सर्व्हर साधने आणि डेटा पुरवतात.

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

## पूर्वतयारी

- कनेक्ट करण्यासाठी MCP सर्व्हर (पहा [मॉड्यूल 3.1 - पहिला सर्व्हर](../01-first-server/README.md))
- तुमच्या सिस्टीमवर होस्ट अनुप्रयोग स्थापित केलेला असणे
- JSON कॉन्फिगरेशन फाइल्सची मूलभूत माहिती

---

## 1. Claude Desktop

**Claude Desktop** हा Anthropic चा अधिकृत डेस्कटॉप अनुप्रयोग आहे, जो मूळतः MCP ला समर्थन देतो.

### Claude Desktop स्थापित करा

1. येथून Claude Desktop डाउनलोड करा [claude.ai/डाउनलोड](https://claude.ai/download)
2. स्थापित करा आणि तुमच्या Anthropic खात्याने साइन इन करा

### Claude Desktop कॉन्फिगर करा

MCP सर्व्हर परिभाषित करण्यासाठी Claude Desktop JSON कॉन्फिगरेशन फाइल वापरते.
खालील पाथ आणि उदाहरणातील सर्व्हरची नावे ही केवळ जागा भरणारी उदाहरणे आहेत; ती
तुम्ही स्थापित केलेल्या सर्व्हरच्या कमांडने बदला. प्रत्येक कमांड चालवण्यापूर्वी तिचा आढावा घ्या.

**कॉन्फिगरेशन फाइलचे स्थान:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**कॉन्फिगरेशनचे उदाहरण:**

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

### कॉन्फिगरेशन पर्याय

| फील्ड | वर्णन | उदाहरण |
|-------|-------------|---------|
| `command` | चालवायचा एक्झिक्यूटेबल | `"python"`, `"node"`, `"npx"` |
| `args` | कमांड-लाइन आर्ग्युमेंट्स | `["-m", "my_server"]` |
| `env` | एन्व्हायर्नमेंट व्हेरिएबल्स | `{"API_KEY": "xxx"}` |
| `cwd` | कार्यरत निर्देशिका | `"/path/to/server"` |

> **रिमोट सर्व्हर:** `claude_desktop_config.json` स्थानिक (stdio)
> सर्व्हर सुरू करतो. Claude Desktop ला रिमोट Streamable HTTP सर्व्हरशी कनेक्ट करण्यासाठी उघडा
> **Settings → Connectors → Add custom connector** आणि सर्व्हरचा
> `https://.../mcp` URL प्रविष्ट करा. पहा [रिमोट MCP सर्व्हरशी कनेक्ट करा](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### तुमच्या सेटअपची चाचणी

1. कॉन्फिगरेशन फाइल जतन करा
2. Claude Desktop पूर्णपणे रीस्टार्ट करा (बंद करून पुन्हा उघडा)
3. नवीन संभाषण सुरू करा
4. कनेक्ट केलेले सर्व्हर दर्शवणारे 🔌 चिन्ह शोधा
5. Claude ला तुमच्या एखाद्या साधनाचा वापर करण्यास सांगा

### Claude Desktop मधील समस्यानिवारण

**सर्व्हर दिसत नाही:**
- JSON व्हॅलिडेटर वापरून कॉन्फिगरेशन फाइलची मांडणी तपासा
- कमांडचा पाथ योग्य असल्याची खात्री करा
- Claude Desktop लॉग तपासा: Help → Show Logs

**स्टार्टअपवेळी सर्व्हर क्रॅश होतो:**
- आधी टर्मिनलमध्ये तुमच्या सर्व्हरची स्वतः चाचणी करा
- एन्व्हायर्नमेंट व्हेरिएबल्स योग्यरीत्या सेट आहेत का ते तपासा
- सर्व अवलंबित्वे स्थापित असल्याची खात्री करा

---

## 2. GitHub Copilot सह VS Code

VS Code मध्ये GitHub Copilot Chat एक्स्टेंशन्सद्वारे MCP वापरता येते.

### VS Code साठी पूर्वतयारी

1. VS Code 1.99+ स्थापित असणे
2. GitHub Copilot एक्स्टेंशन स्थापित असणे
3. GitHub Copilot Chat एक्स्टेंशन स्थापित असणे

### VS Code कॉन्फिगर करा

नवीन Copilot सत्रासाठी, [VS Code धड्याचे](../04-vscode/README.md)
अनुसरण करा आणि मूळ Copilot कॉन्फिगरेशन वापरा. खालील उदाहरणांमध्ये जुन्या
deprecated Local harness साठी संपादक-व्यवस्थापित स्वरूप वापरले आहे; पात्र विद्यमान
नोंदी Copilot कडे पाठवता येतात. पहा [कॉन्फिगरेशन संदर्भ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
वेगवेगळ्या स्वरूपांची आणि मर्यादांची माहिती पाहण्यासाठी.

**लेगसी वर्कस्पेस कॉन्फिगरेशन** (`.vscode/mcp.json`):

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

वापरा `"type": "http"` Streamable HTTP ट्रान्सपोर्ट वापरणाऱ्या सर्व्हरसाठी, आणि `"type": "sse"` फक्त जुन्या HTTP+SSE ट्रान्सपोर्टचा वापर करणाऱ्या सर्व्हरसाठी.

**लेगसी वापरकर्ता कॉन्फिगरेशन:** संपादक-व्यवस्थापित वापरकर्ता नोंदींमध्ये तेच
`servers` स्वरूप वापरले जाते, उदाहरणार्थ:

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

पहा [VS Code मध्ये MCP सर्व्हर वापरा](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) सर्व पर्यायांसाठी.

### VS Code मध्ये MCP वापरणे

1. चॅट सत्र उघडा आणि निवडा **Copilot** सत्राचे लक्ष्य म्हणून.
2. निवडा **Configure Tools** चॅट इनपुटमध्ये MCP साधने पाहण्यासाठी आणि ती सक्षम किंवा अक्षम करण्यासाठी
3. साधने वापरण्यासाठी नैसर्गिक भाषेत विनंती करा: "कॅल्क्युलेटर वापरून 25 * 48 ची गणना करा"

### VS Code मधील समस्यानिवारण

**MCP सर्व्हर लोड होत नाहीत:**
- त्रुटी लॉगसाठी Output पॅनल → "MCP" तपासा
- विंडो रीलोड करा: Ctrl+Shift+P → "Developer: Reload Window"
- सर्व्हर स्वतंत्रपणे चालतो याची आधी खात्री करा

---

## 3. Cursor

**Cursor** हा अंगभूत MCP समर्थन असलेला AI-केंद्रित कोड संपादक आहे.

### Cursor स्थापित करा

1. येथून Cursor डाउनलोड करा [cursor.com](https://cursor.com)
2. स्थापित करा आणि साइन इन करा

### Cursor कॉन्फिगर करा

Cursor मध्ये Claude Desktop सारखेच कॉन्फिगरेशन स्वरूप वापरले जाते.

**कॉन्फिगरेशन फाइलचे स्थान:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**कॉन्फिगरेशनचे उदाहरण:**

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

ही `github` नोंद GitHub चा अधिकृत रिमोट MCP सर्व्हर वापरते ([github/github-mcp-server](https://github.com/github/github-mcp-server)); जुने `@modelcontextprotocol/server-github` npm पॅकेज संग्रहित असून त्याची देखभाल केली जात नाही. `${env:GITHUB_PAT}` पर्यावरणातून GitHub वैयक्तिक प्रवेश टोकन वाचते, त्यामुळे टोकन फाइलमध्ये साठवले जात नाही.

### Cursor मध्ये MCP वापरणे

1. Cursor चे AI चॅट उघडा (Ctrl+L / Cmd+L)
2. MCP साधने सूचनांमध्ये आपोआप दिसतात
3. कनेक्ट केलेल्या सर्व्हरचा वापर करून AI ला कामे करण्यास सांगा

---

## 4. Cline

**Cline** हा मुक्त-स्रोत कोडिंग एजंट आहे. तो VS Code एक्स्टेंशन, JetBrains प्लगइन आणि कमांड-लाइन साधन म्हणून चालतो. या सर्वांमध्ये MCP समर्थन समान आहे. खालील विभागांमध्ये CLI वापरले आहे.

### Cline स्थापित करा

```bash
npm install -g cline
```

### Cline कॉन्फिगर करा

आधी साइन इन करा किंवा मॉडेल प्रदाता कॉन्फिगर करा:

```bash
cline auth
```

परस्परसंवादी विझार्ड वापरून MCP सर्व्हर जोडा. stdio सर्व्हरसाठी, यानंतरचे सर्व काही `--` कमांड आणि तिचे आर्ग्युमेंट्स असतात; रिमोट सर्व्हरसाठी ट्रान्सपोर्ट आणि URL द्यावा लागतो:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

विझार्डसाठी परस्परसंवादी टर्मिनल आवश्यक आहे (TTY).

### Cline वापरणे

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

पहा `cline --help` आणि [cline.bot](https://cline.bot) सर्व पर्यायांसाठी.

---

## 5. Windsurf

**Windsurf** हा MCP समर्थन असलेला आणखी एक AI-चालित कोड संपादक आहे.

### Windsurf कॉन्फिगर करा

Windsurf आता Devin Desktop चा भाग आहे आणि त्याची MCP सेटअप पद्धत बदलली आहे. MCP सर्व्हर एका `mcp_config.json` फाइलमध्ये कॉन्फिगर केले जातात; ही फाइल प्रकल्पासाठी (रिपॉझिटरीमध्ये कमिट केलेली) किंवा तुमच्या वापरकर्त्यासाठी असू शकते. फाइलची ठिकाणे आणि स्वरूप यांचे वर्णन [MCP दस्तऐवजीकरणात](https://docs.windsurf.com/windsurf/cascade/mcp)आहे. हे stdio, Streamable HTTP आणि SSE ट्रान्सपोर्टना समर्थन देते.

---

## ट्रान्सपोर्ट प्रकारांची तुलना

समर्थित ट्रान्सपोर्ट आणि प्रोटोकॉल
आवृत्त्यांसाठी होस्टचे अद्ययावत दस्तऐवजीकरण तपासा. MCP मध्ये दोन मानक ट्रान्सपोर्ट परिभाषित आहेत:

- **stdio** (मानक इनपुट/आउटपुट) होस्टला त्याने सुरू केलेल्या स्थानिक प्रक्रियेशी जोडते.
- **Streamable HTTP** स्थानिक किंवा रिमोट सर्व्हरशी कनेक्ट करू शकते (एंडपॉइंट सामान्यतः
  `/mcp`).

लेगसी HTTP+SSE (`/sse`) अवनत घोषित केले आहे. काही होस्ट अजूनही जुन्या
सर्व्हरसाठी ते स्वीकारतात, परंतु नवीन सर्व्हरनी Streamable HTTP वापरावे.

---

## सामान्य समस्यानिवारण

### सर्व्हर सुरू होत नाही

1. **आधी सर्व्हरची स्वतः चाचणी करा:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **कमांडचा पाथ तपासा:**
   - शक्यतो पूर्ण पाथ वापरा
   - एक्झिक्यूटेबल तुमच्या PATH मध्ये असल्याची खात्री करा

3. **अवलंबित्वे तपासा:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### सर्व्हर कनेक्ट होतो, पण साधने काम करत नाहीत

1. **सर्व्हर लॉग तपासा** - बहुतांश होस्टमध्ये लॉगिंगचे पर्याय असतात
2. **साधनांची नोंदणी तपासा** - चाचणीसाठी MCP Inspector वापरा
3. **परवानग्या तपासा** - काही साधनांना फाइल किंवा/नेटवर्क प्रवेश आवश्यक असतो

### एन्व्हायर्नमेंट व्हेरिएबल्स पुढे पाठवली जात नाहीत

- काही होस्ट एन्व्हायर्नमेंट व्हेरिएबल्सचे निर्जंतुकीकरण करतात
- स्पष्टपणे `env` कॉन्फिगरेशन फील्ड वापरा
- कॉन्फिगरेशन फाइल्समध्ये संवेदनशील डेटा ठेवू नका (गुपिते व्यवस्थापन वापरा)

---

## सुरक्षा सर्वोत्तम पद्धती

1. **API की कधीही कमिट करू नका** कॉन्फिगरेशन फाइल्समध्ये
2. **एन्व्हायर्नमेंट व्हेरिएबल्स वापरा** संवेदनशील डेटासाठी
3. **सर्व्हरच्या परवानग्या मर्यादित ठेवा** फक्त आवश्यक तेवढ्याच
4. **सर्व्हर कोडचा आढावा घ्या** तुमच्या सिस्टीमचा प्रवेश देण्यापूर्वी
5. **अनुमत-सूची वापरा** फाइल सिस्टीम आणि नेटवर्क प्रवेशासाठी

## तुमची समज तपासा

होस्टमध्ये सर्व्हर जोडण्यापूर्वी त्याचा आढावा का घ्यावा? सर्व्हरची साधने
तुमच्या मशीनवर दिलेल्या परवानग्या वापरून फाइल्स किंवा नेटवर्कचा प्रवेश घेऊ शकतात.

## सारांश

MCP होस्ट प्रत्येक सर्व्हरशी क्लायंटद्वारे कनेक्ट होतो. दोन्ही बाजूंनी समर्थित असलेला ट्रान्सपोर्ट निवडा
आणि कनेक्ट करण्यापूर्वी सर्व्हरच्या परवानग्यांचा आढावा घ्या.

---

## पुढे काय

परत जा [शिकण्याच्या मार्गावर](../README.md#your-learning-path). संबंधित
माहितीसाठी, पहा [MCP Inspector](../13-mcp-inspector/README.md),
[तुमचा पहिला सर्व्हर](../01-first-server/README.md), किंवा
[प्रगत विषय](../../05-AdvancedTopics/README.md).

---

## अतिरिक्त संसाधने

- [Claude Desktop MCP दस्तऐवजीकरण](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [VS Code मध्ये MCP सर्व्हर वापरा](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP Specification - Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Cursor MCP दस्तऐवजीकरण](https://cursor.com/docs/context/mcp)
- [अधिकृत MCP सर्व्हर रजिस्ट्री](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->