# MCP உடன் தொடங்குதல்

இந்தப் பாடம் குறிவைப்பது [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**நிலை:** தொடக்கநிலை. **திட்டமிட்ட நேரம்:** அமைப்பைத் தவிர்த்து 45–90 நிமிடங்கள்.
**முன்தேவை:** [அடிப்படைக் கருத்துகள்](../../01-CoreConcepts/README.md) மற்றும் அடிப்படை
நீங்கள் தேர்ந்தெடுத்த மொழியில் நிரலாக்கம்.

**கற்றல் பயணம்:** [முந்தையது: அடிப்படைக் கருத்துகள்](../../01-CoreConcepts/README.md) |
[அடுத்து: ஒரு கிளையண்டை உருவாக்குதல்](../02-client/README.md).

Model Context Protocol உடனான உங்கள் முதல் படிகளுக்கு வரவேற்கிறோம் (MCP)! நீங்கள் MCP-க்கு புதியவராக இருந்தாலும் அல்லது உங்கள் புரிதலை மேலும் ஆழப்படுத்த விரும்பினாலும், இந்த வழிகாட்டி அத்தியாவசியமான அமைப்பு மற்றும் மேம்பாட்டுச் செயல்முறையை விளக்கும். AI மாதிரிகளையும் செயலிகளையும் தடையின்றி ஒருங்கிணைக்க MCP எவ்வாறு உதவுகிறது என்பதைக் கண்டறிவதுடன், MCP-ஆல் இயக்கப்படும் தீர்வுகளை உருவாக்கவும் சோதிக்கவும் உங்கள் சூழலை விரைவாகத் தயாரிப்பது எப்படி என்பதையும் கற்றுக்கொள்வீர்கள்.

> சுருக்கமாக: AI செயலிகளை உருவாக்கினால், உங்கள் LLM-க்கு கருவிகளையும் பிற வளங்களையும் சேர்க்கலாம் ((பெரிய மொழி மாதிரி))என்பதன் மூலம், LLM-ஐ மேலும் அறிவுள்ளதாக்கலாம். இருப்பினும், அந்தக் கருவிகளையும் வளங்களையும் ஒரு சேவையகத்தில் வைத்தால், செயலியையும் சேவையகத்தின் திறன்களையும் எந்தக் கிளையண்டாலும் பயன்படுத்தலாம்/LLM இல்லாமலேயே.

## மேலோட்டம்

இந்தப் பாடம் ஒரு அடிப்படை MCP சேவையகத்தை உருவாக்கவும் சோதிக்கவும் உங்களுக்கு வழிகாட்டுகிறது. அடுத்த
பாடத்தில் அதனுடன் இணைக்கும் ஒரு கிளையண்டை அறிமுகப்படுத்துகிறோம்.

Model Context Protocol (MCP) என்பது, செயலிகள் LLM-களுக்கு எவ்வாறு சூழலை வழங்குகின்றன என்பதைத் தரப்படுத்தும் ஒரு திறந்த நெறிமுறையாகும். AI செயலிகளுக்கான USB-C இணைப்பைப் போன்றது MCP என்று கருதுங்கள் — AI மாதிரிகளைப் பல்வேறு தரவு மூலங்களுடனும் கருவிகளுடனும் இணைக்க இது ஒரு தரப்படுத்தப்பட்ட வழியை வழங்குகிறது.

## கற்றல் நோக்கங்கள்

இந்தப் பாடத்தின் முடிவில், உங்களால் முடியும்:

- MCP-க்கான மேம்பாட்டுச் சூழல்களை அமைக்கவும் C#, Java, Python, TypeScript, மற்றும் Rust-இல்
- மொழிக்கேற்ற கருவிகளும் வளங்களும் கொண்ட உள்ளூர் MCP சேவையகத்தை உருவாக்கவும்
- சேவையகத்தைச் சோதித்து, பொதுவான அமைப்புச் சிக்கல்களைக் கண்டறிந்து சரிசெய்யவும்

## உங்கள் MCP சூழலை அமைத்தல்

MCP-யுடன் பணிபுரியத் தொடங்குவதற்கு முன், உங்கள் மேம்பாட்டுச் சூழலைத் தயாரிப்பதும் அடிப்படைச் செயல்முறையைப் புரிந்துகொள்வதும் முக்கியம். MCP-யைச் சீராகத் தொடங்குவதை உறுதிசெய்ய, ஆரம்ப அமைப்புப் படிகள் குறித்து இந்தப் பகுதி வழிகாட்டும்.

### முன்தேவைகள்

MCP மேம்பாட்டில் இறங்குவதற்கு முன், பின்வருவன உங்களிடம் இருப்பதை உறுதிசெய்யுங்கள்:

- **மேம்பாட்டுச் சூழல்**: நீங்கள் தேர்ந்தெடுத்த மொழிக்கானது (C#, Java, Python, TypeScript அல்லது Rust)
- **IDE/எடிட்டர்**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm அல்லது ஏதேனும் நவீன குறியீட்டு எடிட்டர்
- **தொகுப்புப் மேலாளர்கள்**: NuGet, Maven/Gradle, pip, npm/yarn அல்லது Cargo
- **API விசைகள்**: உள்ளூர் சேவையகத்துக்கு இவை தேவையில்லை. AI சேவையை அழைக்கும் எடுத்துக்காட்டுகளுக்கு
  விசை தேவைப்படலாம்; அதை ஒருபோதும் மூலக் குறியீட்டுக் கட்டுப்பாட்டில் சேர்க்காதீர்கள்.

## அடிப்படை MCP சேவையக அமைப்பு

ஒரு MCP சேவையகத்தில் பொதுவாகப் பின்வருவன இருக்கும்:

- **சேவையக உள்ளமைவு**: துறைமுகம், அங்கீகாரம் மற்றும் பிற அமைப்புகளை நிறுவுதல்
- **வளங்கள்**: LLM-களுக்குக் கிடைக்கக்கூடிய தரவும் சூழலும்
- **கருவிகள்**: மாதிரிகள் அழைக்கக்கூடிய செயல்பாடுகள்
- **தூண்டுதல்கள்**: உரையை உருவாக்க அல்லது கட்டமைக்க உதவும் வார்ப்புருக்கள்

இந்தப் பயிற்சியில், நீங்கள் ஒரு சேவையகத்தை உருவாக்கி, ஒரு கருவியைப் பதிவுசெய்து, அதைத் தொடங்கி
கோரிக்கைகளைக் கையாள்வீர்கள். TypeScript எடுத்துக்காட்டு, ஒரு வாழ்த்து வளத்தையும்
குறியீட்டுத் திறனாய்வுத் தூண்டுதலையும் பதிவுசெய்கிறது.

### ஒரு கோரிக்கையும் பதிலும் எப்படித் தோன்றும்

SDK உங்களுக்காக JSON-RPC உறையை உருவாக்குகிறது; இருப்பினும், பதிவுகள் அல்லது Inspector தடயங்களைப் படிக்கும்போது அதை அடையாளம் காண்பது உதவியாக இருக்கும். இதோ, ஒரு
நீங்கள் உருவாக்கும் `tools/call` கருவிக்கான கோரிக்கை
`add` அதன் முடிவைத் தொடர்ந்து வருகிறது. இதன் வடிவம் பாடநெறியின்
பகிரப்பட்ட [wire உரைப்பதிவுடன் ஒத்துள்ளது](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "add",
    "arguments": { "a": 5, "b": 3 },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": { "name": "my-client", "version": "1.0.0" }
    }
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "result": {
    "resultType": "complete",
    "content": [{ "type": "text", "text": "8" }],
    "_meta": {
      "io.modelcontextprotocol/serverInfo": { "name": "Demo", "version": "1.0.0" }
    }
  }
}
```

| புலம் | அதன் பொருள் |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0 கட்டமைப்பு. பதிலும் கோரிக்கையின் `id` ஐ மீண்டும் கொண்டிருக்கும்; இதனால் கிளையண்ட் அவற்றைப் பொருத்திப் பார்க்க முடியும். மீண்டும் முயற்சிக்கும்போது புதிய `id`. |
| `method`, `params.name`, `params.arguments` | செய்ய வேண்டியது: இந்த வாதங்களுடன் `add` கருவியை அழைக்கவும். |
| `_meta` › `protocolVersion` | ஒவ்வொரு கோரிக்கையிலும் அவசியம். பதிப்பு ஆதரிக்கப்படாவிட்டால் சேவையகம் `-32022` எனப் பதிலளிக்கும். |
| `_meta` › `clientCapabilities` | காலியாக இருந்தாலும் ஒவ்வொரு கோரிக்கையிலும் அவசியம். முந்தைய கோரிக்கைகளிலிருந்து சேவையகங்கள் திறன்களை ஊகிக்கக் கூடாது. |
| `_meta` › `clientInfo` | விருப்பத்தேர்வு. கிளையண்டுகள் இதை அனுப்புவது நல்லது. இது தானாகத் தெரிவிக்கப்படுவது; சரிபார்க்கப்படாதது. எனவே, பாதுகாப்பு முடிவுகளுக்கு சேவையகங்கள் இதைப் பயன்படுத்தக் கூடாது. சான்றுகள் HTTP போன்ற போக்குவரத்து வழிமுறையின் `Authorization` தலைப்பில் செல்ல வேண்டும்; இங்கே ஒருபோதும் இடம்பெறக் கூடாது. |
| `result.resultType` | 2026-07-28 முடிவுகளில் அவசியம். `complete` என்பது இதுவே இறுதி பதில் என்பதைக் குறிக்கிறது. |
| `result.content` | கருவியின் வெளியீடு. கருவி அழைப்பு தோல்வியடைந்தாலும் அது ஒரு முடிவாகவே இருக்கும்; அதில் `isError: true`. |
| `result._meta` › `serverInfo` | விருப்பத்தேர்வு. சேவையகங்கள் இதை அனுப்புவது நல்லது; இது `clientInfo`. |

போலவே, தானாகத் தெரிவிக்கப்படுவது. `initialize` இந்தக் கோரிக்கைக்கு முன் கைபிடிப்பு
எதுவும் இல்லை; அமர்வு ID-யும் இல்லை: ஒவ்வொரு கோரிக்கையும் அதன் சொந்த பதிப்பையும் திறன்களையும் கொண்டிருக்கும். HTTP வழியாக, அதே மதிப்புகள்
மேலும் இவற்றிலும் பிரதிபலிக்கப்படுகின்றன: `Mcp-Method`, `Mcp-Name`, மற்றும் `MCP-Protocol-Version`
தலைப்புகள்; அவற்றைப் பற்றி [HTTP ஸ்ட்ரீமிங்](../06-http-streaming/README.md).
இல் காண்பீர்கள். ஒரு கோரிக்கைக்கான புலங்களின் முழுப் பட்டியலுக்கு, பார்க்கவும்
[பொதுப் புலங்கள்: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## சோதித்தலும் பிழைத்திருத்தமும்

உங்கள் MCP சேவையகத்தைச் சோதிக்கத் தொடங்குவதற்கு முன், கிடைக்கக்கூடிய கருவிகளையும் பிழைத்திருத்தத்திற்கான சிறந்த நடைமுறைகளையும் புரிந்துகொள்வது முக்கியம். பயனுள்ள சோதனை, உங்கள் சேவையகம் எதிர்பார்த்தபடி செயல்படுவதை உறுதிசெய்து, சிக்கல்களை விரைவாகக் கண்டறிந்து சரிசெய்ய உதவுகிறது. உங்கள் MCP செயலாக்கத்தைச் சரிபார்க்கப் பரிந்துரைக்கப்படும் வழிமுறைகளைப் பின்வரும் பகுதி விளக்குகிறது.

உங்கள் சேவையகங்களைச் சோதிக்கவும் பிழைத்திருத்தம் செய்யவும் MCP கருவிகளை வழங்குகிறது:

- **Inspector கருவி**, இந்த வரைகலை இடைமுகம், உங்கள் சேவையகத்துடன் இணைந்து கருவிகள், தூண்டுதல்கள் மற்றும் வளங்களைச் சோதிக்க உதவுகிறது.
- **curl**, curl போன்ற கட்டளை வரிக் கருவி அல்லது HTTP கட்டளைகளை உருவாக்கி இயக்கக்கூடிய பிற கிளையண்டுகளைப் பயன்படுத்தியும் உங்கள் சேவையகத்துடன் இணைக்கலாம்.

### MCP Inspector-ஐப் பயன்படுத்துதல்

இந்த [MCP Inspector](https://github.com/modelcontextprotocol/inspector) என்பது பின்வருவனவற்றுக்கு உதவும் ஒரு காட்சி சோதனைக் கருவியாகும்:

1. **சேவையகத் திறன்களைக் கண்டறிதல்**: கிடைக்கக்கூடிய வளங்கள், கருவிகள் மற்றும் தூண்டுதல்களைத் தானாகக் கண்டறிதல்
2. **கருவி இயக்கத்தைச் சோதித்தல்**: வெவ்வேறு அளவுருக்களை முயன்று, பதில்களை உடனுக்குடன் காணுதல்
3. **சேவையக மெட்டாடேட்டாவைக் காண்க**: சேவையகத் தகவல், ஸ்கீமாக்கள் மற்றும் உள்ளமைவுகளை ஆய்வு செய்யுங்கள்

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

உருவாக்கப்பட்ட [TypeScript தீர்விலிருந்து](./solution/typescript/README.md).
Inspector-இல் நவீன நெறிமுறைப் பதிப்பைத் தேர்ந்தெடுத்து, சேவையகத்துடன் இணைந்து அதன்
கருவிகளைப் பட்டியலிடுங்கள். உங்கள் npm பதிவகத்தில் 2.18.0 பதிப்பு கிடைக்கவில்லை என்றால்,
அதற்குப் பதிலாக [Inspector பாடத்தைப்](../13-mcp-inspector/README.md#installation) பார்த்து, அதிகாரப்பூர்வ வெளியீட்டுக்கான
மாற்று வழியைப் பயன்படுத்துங்கள்.

இந்தப் பழைய Inspector 0.8.0 திரைப்பிடிப்பு, இணைக்கப்பட்ட stdio சேவையகத்தைக் காட்டுகிறது:
பச்சை நிற **இணைக்கப்பட்டது** என்ற காட்டி தெரிகிறது. இதன் தளவமைப்பும் தாவல்களும்
Inspector 2.18.0-க்கான குறிப்பாகப் பயன்படுத்தப்படக் கூடாது.

![இணைக்கப்பட்ட stdio சேவையகத்தையும் பச்சை நிற இணைக்கப்பட்டது காட்டியையும் காட்டும் Inspector 0.8.0.](../../../../translated_images/ta/connected.73d1e042c24075d3.webp)

## பொதுவான அமைப்புச் சிக்கல்களும் தீர்வுகளும்

| சிக்கல் | சாத்தியமான தீர்வு |
|-------|-------------------|
| இணைப்பு மறுக்கப்பட்டது | சேவையகம் இயங்குகிறதா, சரியான போர்ட் பயன்படுத்தப்படுகிறதா எனச் சரிபார்க்கவும் |
| கருவியை இயக்குவதில் பிழைகள் | அளவுருச் சரிபார்ப்பையும் பிழை கையாளுதலையும் மதிப்பாய்வு செய்யவும் |
| அங்கீகாரத் தோல்விகள் | API விசைகளையும் அனுமதிகளையும் சரிபார்க்கவும் |
| ஸ்கீமா சரிபார்ப்புப் பிழைகள் | அளவுருக்கள் வரையறுக்கப்பட்ட ஸ்கீமாவுடன் பொருந்துவதை உறுதிசெய்யவும் |
| சேவையகம் தொடங்கவில்லை | போர்ட் முரண்பாடுகள் அல்லது விடுபட்ட சார்புகள் உள்ளனவா எனச் சரிபார்க்கவும் |
| CORS பிழைகள் | வேறு மூலங்களிலிருந்து வரும் கோரிக்கைகளுக்குச் சரியான CORS தலைப்புகளை உள்ளமைக்கவும் |
| அங்கீகாரச் சிக்கல்கள் | டோக்கன் செல்லுபடியாகிறதா, அனுமதிகள் சரியாக உள்ளனவா எனச் சரிபார்க்கவும் |

## உள்ளக உருவாக்கம்

உள்ளக உருவாக்கத்தின்போது, ஒரு கிளையண்ட் சேவையகத்தை துணைச் செயல்முறையாகத் தொடங்கி,
நிலையான உள்ளீடு மற்றும் வெளியீட்டின் வழியாகச் செய்திகளைப் பரிமாறிக்கொள்ளலாம் (stdio)ஐப் பயன்படுத்தலாம். இந்த
[TypeScript தீர்வு](./solution/typescript/README.md) அதை எவ்வாறு உருவாக்குவது என்பதை விளக்குகிறது
மேலும் இயக்குவதற்கான வழிமுறைகளையும் வழங்குகிறது. இது stdin வழியாக MCP செய்திகளுக்காகக் காத்திருக்கும்; HTTP போர்ட்டைத் திறக்காது.
உலாவி URL மூலம் இதனுடன் இணைக்க முயற்சிக்க வேண்டாம்.

## உங்கள் முதல் MCP சேவையகத்தை உருவாக்குதல்

முந்தைய பாடத்தில் [அடிப்படைக் கருத்துகளைப்](../../01-CoreConcepts/README.md) பார்த்தோம்; இப்போது அந்த அறிவைப் பயன்படுத்த வேண்டிய நேரம்.

### சேவையகத்தால் என்ன செய்ய முடியும்

குறியீடு எழுதத் தொடங்குவதற்கு முன், சேவையகத்தால் என்ன செய்ய முடியும் என்பதை நினைவுபடுத்திக் கொள்வோம்:

எடுத்துக்காட்டாக, MCP சேவையகம்:

- உள்ளகக் கோப்புகள் மற்றும் தரவுத்தளங்களை அணுகலாம்
- தொலைநிலை API-களுடன் இணைக்கலாம்
- கணக்கீடுகளைச் செய்யலாம்
- பிற கருவிகள் மற்றும் சேவைகளுடன் ஒருங்கிணைக்கலாம்
- பயனர் தொடர்புக்கான இடைமுகத்தை வழங்கலாம்

அருமை, இதை வைத்து என்ன செய்ய முடியும் என்பதை இப்போது அறிந்துகொண்டோம்; குறியீடு எழுதத் தொடங்குவோம்.

## பயிற்சி: ஒரு சேவையகத்தை உருவாக்குதல்

ஒரு மொழியைத் தேர்ந்தெடுத்து, ஒவ்வொரு படியிலும் அதற்குரிய பகுதியைப் பின்பற்றுங்கள். சேவையகத்தை உருவாக்க:

- MCP SDK-ஐ நிறுவவும்.
- ஒரு திட்டத்தை உருவாக்கி, அதன் கட்டமைப்பை அமைக்கவும்.
- சேவையகக் குறியீட்டை எழுதவும்.
- சேவையகத்தைச் சோதிக்கவும்.

### -1- திட்டத்தை உருவாக்குதல்

#### TypeScript

சேர்க்கப்பட்டுள்ள [TypeScript தீர்வைப்](solution/typescript/README.md)பயன்படுத்தவும் அல்லது புதிய ES module திட்டத்தை உருவாக்கவும்:

```sh
mkdir mcp-server
cd mcp-server
npm init -y
npm pkg set type=module
npm pkg set "scripts.build=tsc" "scripts.start=node build/index.js"
```

#### Python

```sh
# Create project dir
mkdir calculator-server
cd calculator-server
# Open the folder in Visual Studio Code - Skip this if you are using a different IDE
code .
```

#### .NET

```sh
dotnet new console -n McpCalculatorServer --framework net10.0
cd McpCalculatorServer
```

#### Java

Java-க்கு, Spring Boot திட்டத்தை உருவாக்கவும்:

```bash
curl https://start.spring.io/starter.zip \
  -d dependencies=web \
  -d javaVersion=25 \
  -d type=maven-project \
  -d groupId=com.example \
  -d artifactId=calculator-server \
  -d name=McpServer \
  -d packageName=com.microsoft.mcp.sample.server \
  -o calculator-server.zip
```

zip கோப்பைப் பிரித்தெடுக்கவும்:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

பின்வரும் முழுமையான உள்ளமைவை உங்கள் *pom.xml* கோப்பில் சேர்க்கவும்:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    
    <!-- Spring Boot parent for dependency management -->
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>4.1.2</version>
        <relativePath />
    </parent>

    <!-- Project coordinates -->
    <groupId>com.example</groupId>
    <artifactId>calculator-server</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>Calculator Server</name>
    <description>Basic calculator MCP service for beginners</description>

    <!-- Properties -->
    <properties>
        <java.version>25</java.version>
        <maven.compiler.source>25</maven.compiler.source>
        <maven.compiler.target>25</maven.compiler.target>
    </properties>

    <!-- Spring AI BOM for version management -->
    <dependencyManagement>
        <dependencies>
            <dependency>
                <groupId>org.springframework.ai</groupId>
                <artifactId>spring-ai-bom</artifactId>
                <version>2.1.0</version>
                <type>pom</type>
                <scope>import</scope>
            </dependency>
        </dependencies>
    </dependencyManagement>

    <!-- Dependencies -->
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-actuator</artifactId>
        </dependency>
        <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
    </dependencies>

    <!-- Build configuration -->
    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <configuration>
                    <release>25</release>
                </configuration>
            </plugin>
        </plugins>
    </build>
</project>
```

சேர்க்கப்பட்டுள்ள மாதிரி Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 மற்றும் Java 25 ஆகியவற்றைப் பயன்படுத்துகிறது. snapshot அல்லது milestone பதிவகங்கள் தேவையில்லை.

தனித்து இயங்கும் நவீன நெறிமுறையைத் தேர்ந்தெடுத்து, அதை `/mcp`முகவரியில் வழங்கவும்;
*src/main/resources/application.properties*. போக்குவரத்துக்கான
இயல்புநிலை அமைப்பை நம்பவோ, பழைய அமர்வு அடிப்படையிலான Streamable HTTP பயன்முறையை மாற்றாகப் பயன்படுத்தவோ வேண்டாம்:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

உள்ளக HTTP சேவையகத்துக்கு, சேர்க்கப்பட்டுள்ள
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
கோப்பை உங்கள் திட்டத்தில் அதே தொகுப்புப் பாதையில் நகலெடுக்கவும். இது loopback அணுகலுக்கான Host மற்றும் Origin தலைப்புகளைச் சரிபார்க்கிறது.
இந்தச் சேவையகம் உள்ளகப் பயன்பாட்டுக்கான எடுத்துக்காட்டு; பாதுகாப்பான தொலைநிலை
நிறுவல் அல்ல.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- சார்புகளைச் சேர்த்தல்

உங்கள் திட்டத்தை உருவாக்கிவிட்டதால், அடுத்து சார்புகளைச் சேர்ப்போம்:

#### TypeScript

Node.js 26.14.0 LTS-ஐப் பயன்படுத்தவும். பழைய ஒற்றைத் தொகுப்புக்குப் பதிலாக, பிரிக்கப்பட்ட SDK-ஐ நிறுவவும்:

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### Python

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

macOS அல்லது Linux-இல், சூழலைச் செயல்படுத்த `source venv/bin/activate`
என்பதற்குப் பதிலாக இதைப் பயன்படுத்தவும்.

#### Java

```bash
./mvnw clean install -DskipTests
```

#### Rust

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### -3- திட்டக் கோப்புகளை உருவாக்குதல்

#### TypeScript

இந்த [தீர்வுத் தொகுப்பில்](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) மீண்டும் உருவாக்கக்கூடிய lockfile மற்றும் உருவாக்கக் கட்டளைகள் உள்ளன. அதன் `tsconfig.json`ஐப் பயன்படுத்தி, `src/index.ts`ஐ உருவாக்கவும்; பின்னர் உருவாக்கத்தை இயக்கவும் `npm run build`.

#### Python

உங்கள் திருத்தியில் *server.py* என்ற பெயரில் ஒரு கோப்பை உருவாக்கவும்.

#### .NET

தேவையான NuGet தொகுப்புகளை நிறுவவும் (இந்தப் பாடம் .NET 10 SDK-ஐப் பயன்படுத்துகிறது):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Java Spring Boot திட்டங்களுக்கு, திட்டக் கட்டமைப்பு தானாக உருவாக்கப்படுகிறது.

#### Rust

Rust-இல், இயல்பாகவே *src/main.rs* என்ற கோப்பு உருவாக்கப்படும்; நீங்கள் `cargo init`இயக்கும்போது. கோப்பைத் திறந்து, இயல்புநிலைக் குறியீட்டை நீக்கவும்.

### -4- சேவையகக் குறியீட்டை உருவாக்குதல்

#### TypeScript

நவீன சேவையகத்தையும் சேவை வழங்கும் நுழைவுப் புள்ளியையும் இறக்குமதி செய்யவும். பதிவுகளை ஒரு factory-யில் வைக்கவும்; சேவை வழங்கும் நுழைவுப் புள்ளி கண்டறிதல், ஒவ்வொரு கோரிக்கைக்குமான மெட்டாடேட்டா மற்றும் wire முடிவு புலங்களைச் சேர்க்கிறது.

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" });
  // Add the registrations from the next step here.
  return server;
}
```

#### Python

```python
# server.py

from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")
```

#### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

// add features
```

#### Java

Java-வில், சேவையகத்தின் அடிப்படைக் கூறுகளை உருவாக்கவும். முதலில், பிரதான பயன்பாட்டு வகுப்பை மாற்றவும்:

*src/main/java/com/microsoft/mcp/sample/server/McpServerApplication.java*:

```java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

கால்குலேட்டர் சேவையை உருவாக்கவும் *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

```java
package com.microsoft.mcp.sample.server.service;

import org.springframework.ai.tool.annotation.Tool;
import org.springframework.stereotype.Service;

/**
 * Service for basic calculator operations.
 * This service provides simple calculator functionality through MCP.
 */
@Service
public class CalculatorService {

    /**
     * Add two numbers
     * @param a The first number
     * @param b The second number
     * @return The sum of the two numbers
     */
    @Tool(description = "Add two numbers together")
    public String add(double a, double b) {
        double result = a + b;
        return formatResult(a, "+", b, result);
    }

    /**
     * Subtract one number from another
     * @param a The number to subtract from
     * @param b The number to subtract
     * @return The result of the subtraction
     */
    @Tool(description = "Subtract the second number from the first number")
    public String subtract(double a, double b) {
        double result = a - b;
        return formatResult(a, "-", b, result);
    }

    /**
     * Multiply two numbers
     * @param a The first number
     * @param b The second number
     * @return The product of the two numbers
     */
    @Tool(description = "Multiply two numbers together")
    public String multiply(double a, double b) {
        double result = a * b;
        return formatResult(a, "*", b, result);
    }

    /**
     * Divide one number by another
     * @param a The numerator
     * @param b The denominator
     * @return The result of the division
     */
    @Tool(description = "Divide the first number by the second number")
    public String divide(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a / b;
        return formatResult(a, "/", b, result);
    }

    /**
     * Calculate the power of a number
     * @param base The base number
     * @param exponent The exponent
     * @return The result of raising the base to the exponent
     */
    @Tool(description = "Calculate the power of a number (base raised to an exponent)")
    public String power(double base, double exponent) {
        double result = Math.pow(base, exponent);
        return formatResult(base, "^", exponent, result);
    }

    /**
     * Calculate the square root of a number
     * @param number The number to find the square root of
     * @return The square root of the number
     */
    @Tool(description = "Calculate the square root of a number")
    public String squareRoot(double number) {
        if (number < 0) {
            return "Error: Cannot calculate square root of a negative number";
        }
        double result = Math.sqrt(number);
        return String.format("√%.2f = %.2f", number, result);
    }

    /**
     * Calculate the modulus (remainder) of division
     * @param a The dividend
     * @param b The divisor
     * @return The remainder of the division
     */
    @Tool(description = "Calculate the remainder when one number is divided by another")
    public String modulus(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a % b;
        return formatResult(a, "%", b, result);
    }

    /**
     * Calculate the absolute value of a number
     * @param number The number to find the absolute value of
     * @return The absolute value of the number
     */
    @Tool(description = "Calculate the absolute value of a number")
    public String absolute(double number) {
        double result = Math.abs(number);
        return String.format("|%.2f| = %.2f", number, result);
    }

    /**
     * Get help about available calculator operations
     * @return Information about available operations
     */
    @Tool(description = "Get help about available calculator operations")
    public String help() {
        return "Basic Calculator MCP Service\n\n" +
               "Available operations:\n" +
               "1. add(a, b) - Adds two numbers\n" +
               "2. subtract(a, b) - Subtracts the second number from the first\n" +
               "3. multiply(a, b) - Multiplies two numbers\n" +
               "4. divide(a, b) - Divides the first number by the second\n" +
               "5. power(base, exponent) - Raises a number to a power\n" +
               "6. squareRoot(number) - Calculates the square root\n" + 
               "7. modulus(a, b) - Calculates the remainder of division\n" +
               "8. absolute(number) - Calculates the absolute value\n\n" +
               "Example usage: add(5, 3) will return 5 + 3 = 8";
    }

    /**
     * Format the result of a calculation
     */
    private String formatResult(double a, String operator, double b, double result) {
        return String.format("%.2f %s %.2f = %.2f", a, operator, b, result);
    }
}
```

<details>
<summary>விருப்பத்திற்குரிய Java கண்டறிதல் கூறுகள்</summary>

இந்தக் கூடுதல் கூறுகள் சேவையகத்தைப்
உற்பத்திச் சூழலுக்குப் பாதுகாப்பானதாக மாற்றாது; தொலைநிலை நிறுவலுக்குக் கூடுதல் கட்டுப்பாடுகள் தேவை.

தொடக்க உள்ளமைவை உருவாக்கவும் *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

```java
package com.microsoft.mcp.sample.server.config;

import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class StartupConfig {
    
    @Bean
    public CommandLineRunner startupInfo() {
        return args -> {
            System.out.println("\n" + "=".repeat(60));
            System.out.println("Calculator MCP Server is starting...");
            System.out.println("MCP endpoint (Streamable HTTP): http://localhost:8080/mcp");
            System.out.println("Health check: http://localhost:8080/actuator/health");
            System.out.println("=".repeat(60) + "\n");
        };
    }
}
```

நலநிலை கட்டுப்படுத்தியை உருவாக்கவும் *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

```java
package com.microsoft.mcp.sample.server.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.Map;

@RestController
public class HealthController {
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> healthCheck() {
        Map<String, Object> response = new HashMap<>();
        response.put("status", "UP");
        response.put("timestamp", LocalDateTime.now().toString());
        response.put("service", "Calculator MCP Server");
        return ResponseEntity.ok(response);
    }
}
```

விதிவிலக்குக் கையாளியை உருவாக்கவும் *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

```java
package com.microsoft.mcp.sample.server.exception;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<ErrorResponse> handleIllegalArgumentException(IllegalArgumentException ex) {
        ErrorResponse error = new ErrorResponse(
            "Invalid_Input", 
            "Invalid input parameter: " + ex.getMessage());
        return new ResponseEntity<>(error, HttpStatus.BAD_REQUEST);
    }

    public static class ErrorResponse {
        private String code;
        private String message;

        public ErrorResponse(String code, String message) {
            this.code = code;
            this.message = message;
        }

        // Getters
        public String getCode() { return code; }
        public String getMessage() { return message; }
    }
}
```

தனிப்பயன் பதாகையை உருவாக்கவும் *src/main/resources/banner.txt*:

```text
_____      _            _       _             
 / ____|    | |          | |     | |            
| |     __ _| | ___ _   _| | __ _| |_ ___  _ __ 
| |    / _` | |/ __| | | | |/ _` | __/ _ \| '__|
| |___| (_| | | (__| |_| | | (_| | || (_) | |   
 \_____\__,_|_|\___|\__,_|_|\__,_|\__\___/|_|   
                                                
Calculator MCP Server v1.0
Spring Boot MCP Application
```

</details>

#### Rust

பின்வரும் குறியீட்டை கோப்பின் தொடக்கத்தில் சேர்க்கவும் *src/main.rs* இந்தக் கோப்பு உங்கள் MCP சேவையகத்துக்குத் தேவையான நூலகங்களையும் தொகுதிகளையும் இறக்குமதி செய்கிறது.

```rust
use rmcp::{
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
    ServerHandler, ServiceExt,
};
use std::error::Error;
```

கால்குலேட்டர் சேவையகம் இரண்டு எண்களைக் கூட்டும் எளிய ஒன்றாக இருக்கும். கால்குலேட்டர் கோரிக்கையைக் குறிக்க ஒரு struct உருவாக்குவோம்.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

அடுத்து, கால்குலேட்டர் சேவையகத்தைக் குறிக்க ஒரு struct உருவாக்கவும். கருவிகளைப் பதிவு செய்யப் பயன்படும் கருவி திசைவியை இந்த struct கொண்டிருக்கும்.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

இப்போது, `Calculator` புதிய சேவையக நிகழ்வை உருவாக்க struct-ஐ செயல்படுத்தவும்; சேவையகத் தகவலை வழங்க, சேவையகக் கையாளியையும் செயல்படுத்தவும்.

```rust
#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}
```

இறுதியாக, சேவையகத்தைத் தொடங்க main செயல்பாட்டைச் செயல்படுத்த வேண்டும். இந்தச் செயல்பாடு `Calculator` struct-இன் நிகழ்வை உருவாக்கி, நிலையான உள்ளீடு/மற்றும் வெளியீடு வழியாக அதைச் சேவையாற்றும்.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

சேவையகம் இப்போது தன்னைப் பற்றிய அடிப்படைத் தகவலை வழங்கத் தயாராக உள்ளது. அடுத்து, கூட்டலைச் செய்யும் கருவியைச் சேர்ப்போம்.

### -5- கருவியையும் வளத்தையும் சேர்த்தல்

பின்வரும் குறியீட்டைச் சேர்ப்பதன் மூலம் ஒரு கருவியையும் வளத்தையும் சேர்க்கவும்:

#### TypeScript

ஃபேக்டரிக்குள், முழுமையான திட்டவிவரத்துடன் ஒரு கருவியையும் வள வார்ப்புருவையும் பதிவு செய்யவும்:

```typescript
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);
```

கருவி முடிவுகளில் `content`; வள முடிவுகளில் `contents`. SDK `resultType: "complete"` கம்பி நெறிமுறை எல்லையில் இதைச் சேர்க்கிறது.

#### Python

```python
# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"
```

மேலே உள்ள குறியீட்டில் நாம் செய்தவை:

- ஒரு கருவியை வரையறுத்தோம் `add` அளவுருக்களைப் பெறும் `a` மற்றும் `b`இரண்டும் முழு எண்கள்.
- என்று அழைக்கப்படும் ஒரு வளத்தை உருவாக்கினோம் `greeting` அளவுருவைப் பெறும் `name`.

#### .NET

இதை உங்கள் Program.cs கோப்பில் சேர்க்கவும்:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

முந்தைய படியிலேயே கருவிகள் உருவாக்கப்பட்டுள்ளன.

#### Rust

இதற்குள் ஒரு புதிய கருவியைச் சேர்க்கவும் `impl Calculator` தொகுதி:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- இறுதிக் குறியீடு

சேவையகம் தொடங்குவதற்குத் தேவையான இறுதிக் குறியீட்டைச் சேர்ப்போம்:

#### TypeScript

பழைய இணைப்பை கைமுறையாக இணைப்பதற்குப் பதிலாக ஃபேக்டரியைச் சேவையாற்றவும். முழுமையாக்கவும் `src/index.ts`:

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

#### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


# Main execution block - this is required to run the server
if __name__ == "__main__":
    mcp.run()
```

#### .NET

பின்வரும் உள்ளடக்கத்துடன் Program.cs கோப்பை உருவாக்கவும்:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

உங்கள் முழுமையான முதன்மைப் பயன்பாட்டு வகுப்பு இவ்வாறு இருக்க வேண்டும்:

```java
// McpServerApplication.java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

#### Rust

Rust சேவையகத்துக்கான இறுதிக் குறியீடு இவ்வாறு இருக்க வேண்டும்:

```rust
use rmcp::{
    ServerHandler, ServiceExt,
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
};
use std::error::Error;

#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}

#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

impl Default for Calculator {
    fn default() -> Self {
        Self::new()
    }
}

#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }

    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

### -7- சேவையகத்தைச் சோதித்தல்

பின்வரும் கட்டளையுடன் சேவையகத்தைத் தொடங்கவும்:

#### TypeScript

கிளையண்டை இணைக்கும் முன் கட்டமைக்கவும்:

```sh
npm run build
```

`npm start` stdin-இல் JSON-RPC-க்காகக் காத்திருக்கிறது. கிளையண்ட் அல்லது Inspector பொதுவாக இந்தச் செயல்முறையைத் தானாகவே தொடங்கும்.

#### Python

```sh
mcp run server.py
```

சேவையகம் stdio வழியாகக் கிளையண்டுக்காகக் காத்திருக்கிறது. தொடங்குவதற்கு முன் Ctrl+C அழுத்தி அதை நிறுத்தவும்
Inspector-ஐ; அது தனக்கென ஒரு சேவையகச் செயல்முறையைத் தொடங்கும்.

#### .NET

திட்டக் கோப்பகத்திலிருந்து:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

சேவையகத்தை வடிவமைத்து இயக்க, பின்வரும் கட்டளைகளை இயக்கவும்:

```sh
cargo fmt
cargo run
```

### -8- Inspector-ஐப் பயன்படுத்தி இயக்குதல்

Inspector என்பது உங்கள் சேவையகத்தைத் தொடங்கி, அது சரியாகச் செயல்படுகிறதா எனச் சோதிக்க அதனுடன் தொடர்புகொள்ள உதவும் சிறந்த கருவியாகும். அதைத் தொடங்குவோம்:

> [!NOTE]
> உங்கள் குறிப்பிட்ட இயக்கநேரத்தைக் கொண்டு சேவையகத்தை இயக்குவதற்கான கட்டளை அதில் இருப்பதால், "command" புலத்தில் உள்ள உரை வேறுபட்டிருக்கலாம்/

#### TypeScript

நவீன கண்டறிதல் இயக்கப்பட்ட நிலையில் Inspector 2.18.0-ஐ இயக்கவும்:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

நெறிமுறை காலகட்டத்தைத் தேர்ந்தெடுக்கவும் **நவீன** என்பதையும் Inspector UI-இல் தேர்ந்தெடுக்கவும். ஒரு கிளையண்ட் பின்வருவதைத் துல்லியமாகக் குறிப்பிட வேண்டும்: `2026-07-28`; SDK கிளையண்டின் இயல்புநிலை பழைய முறையாகும்.

#### Python

இதைக் கொண்டுள்ள கோப்பகத்திலிருந்து `server.py`, குறிப்பிட்ட Inspector-ஐத் தொடங்கவும்:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

ஸ்கிரிப்டுகளை இயக்குவதற்கான கட்டளைகளையும் வாதங்களையும் உள்ளமைக்க அனுமதிக்கும் கருவி அல்லது IDE-ஐப் பயன்படுத்தினால், 
இதனை அமைக்கவும் `python` உள்ள `Command` புலத்தில், மேலும் `server.py` என அமைக்கவும் `Arguments`. இதனால் ஸ்கிரிப்ட் சரியாக இயங்கும்.

#### .NET

திட்டக் கோப்பகத்திலிருந்து:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

உங்கள் கால்குலேட்டர் சேவையகம் இயங்குகிறதா என உறுதிசெய்து, பின்னர் Inspector-ஐத் தொடங்கவும்:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Inspector இணைய இடைமுகத்தில்:

1. போக்குவரத்து வகையாக "Streamable HTTP"-ஐத் தேர்ந்தெடுக்கவும்
2. URL-ஐ இவ்வாறு அமைக்கவும்: `http://127.0.0.1:8080/mcp`
3. "Connect" என்பதைக் கிளிக் செய்யவும்

பின்வரும் பழைய Inspector 0.10.2 திரைப்பிடிப்பு, கருவி முடிவைக் காட்டுகிறது. இது
தற்போதைய Java அமைப்பைக் காட்டாமல், நீக்கப்பட்ட HTTP+SSE போக்குவரத்தைக் காட்டுகிறது.

![பழைய HTTP+SSE வழியாக வகுத்தல் முடிவைக் காட்டும் Inspector 0.10.2.](../../../../translated_images/ta/tool.163d33e3ee307e20.webp)

அடுத்து, சேவையகத்துடன் தொடர்புகொள்ளவும்.

அடுத்த இரண்டு திரைப்பிடிப்புகள், வேறுபட்ட stdio சேவையகத்துடன் Inspector 0.8.0-ஐக் காட்டுகின்றன.
அவை இணைப்பு நிலையை மட்டுமே காட்டுகின்றன; Java அமைப்பையோ
தற்போதைய Inspector தளவமைப்பையோ காட்டவில்லை.

![இணைக்கப்படாத stdio சேவையகத்தையும் Connect பொத்தானையும் காட்டும் Inspector 0.8.0.](../../../../translated_images/ta/connect.141db0b2bd05f096.webp)

1. சேவையகத்துடன் இணைக்கவும். கீழே உள்ள பழைய திரைப்பிடிப்பு பச்சை நிற
   **இணைக்கப்பட்டது** குறியீட்டைக் காட்டுகிறது.

   ![இணைக்கப்பட்ட stdio சேவையகத்தையும் பச்சை நிற Connected குறியீட்டையும் காட்டும் Inspector 0.8.0.](../../../../translated_images/ta/connected.73d1e042c24075d3.webp)

1. தேர்ந்தெடுக்கவும் **கருவிகள்**, கருவிகளின் பட்டியலைக் காண்பிக்கவும், தேர்ந்தெடுக்கவும் `add`, பின்னர் அளவுரு மதிப்புகளை நிரப்பவும்.

   கீழே உள்ள பழைய stdio திரைப்பிடிப்பு ஒரு `add` முடிவைக் காட்டுகிறது:

   ![7 மற்றும் 9 ஆகிய உள்ளீடுகளையும் 16 என்ற முடிவையும் காட்டும் Inspector 0.8.0.](../../../../translated_images/ta/ran-tool.a5a6ee878c1369ec.webp)

வாழ்த்துகள், உங்கள் முதல் சேவையகத்தை உருவாக்கி இயக்கிவிட்டீர்கள்!

#### Rust

MCP Inspector CLI மூலம் Rust சேவையகத்தை இயக்க, பின்வரும் கட்டளையைப் பயன்படுத்தவும்:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### அதிகாரப்பூர்வ SDK-கள்

பல மொழிகளுக்கான அதிகாரப்பூர்வ SDK-களை MCP வழங்குகிறது:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoft உடன் இணைந்து பராமரிக்கப்படுகிறது
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Spring AI உடன் இணைந்து பராமரிக்கப்படுகிறது
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - அதிகாரப்பூர்வ TypeScript செயலாக்கம்
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - அதிகாரப்பூர்வ Python செயலாக்கம்
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - அதிகாரப்பூர்வ Kotlin செயலாக்கம்
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AI உடன் இணைந்து பராமரிக்கப்படுகிறது
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - அதிகாரப்பூர்வ Rust செயலாக்கம்

## முக்கிய குறிப்புகள்

- மொழிக்கேற்ற SDK-களைப் பயன்படுத்துவதால் MCP மேம்பாட்டு சூழலை அமைப்பது எளிது
- MCP சேவையகங்களை உருவாக்குவதில் தெளிவான திட்டவிவரங்களுடன் கருவிகளை உருவாக்கிப் பதிவு செய்வது அடங்கும்
- நம்பகமான MCP செயலாக்கங்களுக்கு சோதனையும் பிழைத்திருத்தமும் அவசியம்

## உங்கள் புரிதலைச் சரிபார்க்கவும்

ஒரு கிளையண்ட் சேவையகக் கருவியை அழைக்கும்போது என்ன நடக்கும்? சேவையகம் கருவியின்
கையாளியை இயக்கி, அதன் முடிவை கிளையண்டுக்குத் திருப்பி அனுப்பும். பாதுகாப்பான கையாளி, அதன் உள்ளீடுகளை
சரிபார்க்க வேண்டும்.

## மாதிரிகள்

- [Java கால்குலேட்டர்](../samples/java/calculator/README.md)
- [.NET கால்குலேட்டர்](../../../../03-GettingStarted/samples/csharp)
- [JavaScript கால்குலேட்டர்](../samples/javascript/README.md)
- [TypeScript கால்குலேட்டர்](../samples/typescript/README.md)
- [Python கால்குலேட்டர்](../../../../03-GettingStarted/samples/python)
- [Rust கால்குலேட்டர்](../../../../03-GettingStarted/samples/rust)

## பயிற்சிப் பணி

உங்கள் விருப்பமான கருவியைக் கொண்ட எளிய MCP சேவையகத்தை உருவாக்கவும்:

1. விருப்பமான மொழியில் கருவியைச் செயல்படுத்தவும் (.NET, Java, Python, TypeScript அல்லது Rust).
2. உள்ளீட்டு அளவுருக்களையும் திரும்ப வழங்கப்படும் மதிப்புகளையும் வரையறுக்கவும்.
3. சேவையகம் திட்டமிட்டபடி செயல்படுவதை உறுதிசெய்ய Inspector கருவியை இயக்கவும்.
4. பல்வேறு உள்ளீடுகளைக் கொண்டு செயலாக்கத்தைச் சோதிக்கவும்.

## தீர்வு

[தீர்வு](./solution/README.md)

## கூடுதல் வளங்கள்

- [Azure-இல் Model Context Protocol மூலம் முகவர்களை உருவாக்குதல்](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## அடுத்து என்ன

அடுத்து: [MCP கிளையண்டுகளுடன் தொடங்குதல்](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->