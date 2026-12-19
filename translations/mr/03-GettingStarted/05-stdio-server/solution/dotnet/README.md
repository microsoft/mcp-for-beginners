# MCP stdio सर्व्हर - .NET सोल्यूशन

हा धडा यासाठी आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) अधिकृत C# SDK 2.4.1 सह.

## आढावा

ही सोल्यूशन HTTP लिसनर उघडण्याऐवजी मानक इनपुट आणि आउटपुटद्वारे संवाद साधते. SDK शोध, प्रत्येक विनंतीसाठी आवृत्ती आणि क्षमता मेटाडेटा, तसेच `resultType` फील्ड्सची अंमलबजावणी करते.

## तुम्ही काय शिकाल

stdio सर्व्हर सुरू करा आणि त्याची चार टूल्स तपासा.

## पूर्वअट

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (रनटाइम 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) Inspector 2.18.0 साठी
- .NET dependency injection ची मूलभूत समज
- पुनरावलोकन करा [stdio धडा](../../README.md).

## सेटअप सूचना

या डिरेक्टरीमधून या कमांड्स चालवा.

### पायरी 1: डिपेंडन्सीज पुनर्संचयित करा

```bash
dotnet restore
```

### पायरी 2: प्रोजेक्ट बिल्ड करा

```bash
dotnet build
```

## सर्व्हर चालवणे

stdio सर्व्हर जुन्या HTTP-आधारित सर्व्हरपेक्षा वेगळ्या पद्धतीने चालतो. वेब सर्व्हर सुरू करण्याऐवजी, तो stdin/stdout:

```bash
dotnet run
```

**महत्त्वाचे**: सर्व्हर अडकलेला दिसेल - हे सामान्य आहे! तो stdin कडून JSON-RPC संदेशांची वाट पाहत आहे.
सर्व्हर दिलेली नावे आणि संख्या stderr वर लॉग करतो. संवेदनशील नसलेली
उदाहरणे वापरा आणि लॉग शेअर करण्यापूर्वी त्यांचे पुनरावलोकन करा.

## सर्व्हरची चाचणी

स्वयंचलित तपासण्यांसाठी, अनुसरण करा [.NET चाचणी सूचनांचे](../../../tests/dotnet/README.md) पूर्ण repository clone मधील. त्या protocol आवृत्ती निश्चित करतात `2026-07-28` आणि शोध तसेच चारही टूल्सची चाचणी करतात.

### पद्धत 1: MCP Inspector वापरणे (शिफारस केलेली)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

यामुळे:
1. तुमचा सर्व्हर subprocess म्हणून सुरू होईल
2. चाचणीसाठी वेब इंटरफेस उघडेल
3. सर्व्हरच्या सर्व टूल्सची परस्परसंवादी पद्धतीने चाचणी करता येईल

### पद्धत 2: थेट कमांड लाइनद्वारे चाचणी

परस्परसंवादी UI न उघडता टूल्सची यादी दाखवा:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

तुमच्या npm registry मध्ये निश्चित केलेली Inspector आवृत्ती नसल्यास,
[.NET चाचणी सूचना](../../../tests/dotnet/README.md) ते source मधून कसे
बिल्ड करायचे ते स्पष्ट करतात. ठेवा `--protocol-era modern` CLI चे जुने
डीफॉल्ट टाळण्यासाठी.

### उपलब्ध टूल्स

सर्व्हर ही टूल्स उपलब्ध करून देतो:

- **add_numbers(a, b)**: दोन संख्यांची बेरीज करा
- **multiply_numbers(a, b)**: दोन संख्यांचा गुणाकार करा
- **get_greeting(name)**: वैयक्तिकृत शुभेच्छा तयार करा
- **get_server_info()**: सर्व्हरबद्दल माहिती मिळवा

C# पद्धतींची नावे अशी आहेत `AddNumbers`, `MultiplyNumbers`इत्यादी; MCP C# SDK त्यांना snake_case मध्ये प्रकाशित करते snake_caseम्हणून टूल्स कॉल करताना ही नावे वापरा.

### Claude Desktop सह चाचणी

हा सर्व्हर Claude Desktop सह वापरण्यासाठी, ही configuration तुमच्या `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

आधी बिल्ड करा आणि संकलित DLL चा पूर्ण path वापरा, कारण Claude
Desktop या फोल्डरमधून सर्व्हर सुरू करत नाही. यामुळे बिल्ड आउटपुटही
stdio protocol प्रवाहापासून वेगळे राहते.

## प्रोजेक्टची रचना

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## ट्रान्सपोर्टची निवड

हा console application वापरतो `Host.CreateApplicationBuilder()` आणि `WithStdioServerTransport()`. नेटवर्क सेवेसाठी, स्वतंत्र [Streamable HTTP नमुना](../../../06-http-streaming/solution/dotnet/README.md)वापरा, जो ASP.NET Core आणि `app.MapMcp()`.

**जुन्या पद्धतीबद्दल टीप:** HTTP+SSE नापसंत केले गेले आहे. Streamable HTTP अजूनही समर्थित आहे; तो नापसंत केलेल्या HTTP+SSE पद्धतीसारखा ट्रान्सपोर्ट नाही.

## विकास वैशिष्ट्ये

- **Dependency Injection**: सेवा आणि लॉगिंगसाठी पूर्ण DI समर्थन
- **संरचित लॉगिंग**: याचा वापर करून stderr वर योग्य लॉगिंग `ILogger<T>`
- **Tool Attributes**: वापरून स्वच्छ टूल व्याख्या `[McpServerTool]` attributes
- **Async समर्थन**: सर्व टूल्स async ऑपरेशन्सना समर्थन देतात
- **त्रुटी हाताळणी**: सौम्य त्रुटी हाताळणी आणि लॉगिंग

## विकासासाठीच्या टिपा

- वापरा `ILogger` लॉगिंगसाठी (stdout वर थेट कधीही लिहू नका)
- यासह बिल्ड करा `dotnet build` चाचणी करण्यापूर्वी
- दृश्य डीबगिंगसाठी Inspector वापरून चाचणी करा
- सर्व लॉगिंग stderr वर जाते: `Program.cs` सेट करते `LogToStandardErrorThreshold = LogLevel.Trace` console logger वर, ज्याचे डीफॉल्ट लक्ष्य stdout आहे
- सर्व्हर सुरक्षितपणे बंद होण्याचे सिग्नल हाताळतो

हे सोल्यूशन .NET आणि सध्याच्या MCP specification चा वापर करून stdio ट्रान्सपोर्ट दाखवते
ची.

## समस्यानिवारण

Inspector सर्व्हर सुरू करू शकत नसल्यास, तपासा की `dotnet build` पूर्ण झाले आहे आणि
संकलित DLL वर दाखवलेल्या path वर आहे.

## तुमची समज तपासा

सर्व्हरचे लॉग stderr वर का पाठवले पाहिजेत? Stdout मधून MCP संदेश क्लायंटकडे जातात.

## सारांश

सर्व्हर HTTP पोर्ट न उघडता stdio द्वारे टूल कॉल हाताळतो.

## पुढे काय

पुढे सुरू ठेवा [Streamable HTTP सह](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->