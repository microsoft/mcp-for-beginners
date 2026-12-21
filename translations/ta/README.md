# மாதிரி சூழல் நெறிமுறை (MCP) தொடக்கநிலையாளர்களுக்காக

![MCP-க்கான-தொடக்கநிலையாளர்கள்](../../translated_images/ta/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub பங்களிப்பாளர்கள்](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub சிக்கல்கள்](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub புல் கோரிக்கைகள்](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![புல் கோரிக்கைகள் வரவேற்கப்படுகின்றன](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP முதன்மைப் பட்டியல்](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub பார்வையாளர்கள்](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub ஃபோர்க்குகள்](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub நட்சத்திரங்கள்](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

இந்தத் திறந்த மூலப் பாடத்திட்டம், மாதிரி சூழல் நெறிமுறையின் அடிப்படைகளை அறிமுகப்படுத்துகிறது (MCP) உண்மையான, பல மொழி எடுத்துக்காட்டுகள் மூலம் .NET (C#), Java, TypeScript, JavaScript, Rust மற்றும் Python ஆகியவற்றில். இது உருவாக்குநர்களுக்காக வடிவமைக்கப்பட்டுள்ளது; உங்கள் முதல் கோரிக்கை அடிப்படையிலான சேவையகத்திலிருந்து கண்டறிதல், அங்கீகாரம், சோதனை, வரிசைப்படுத்தல், வழிமாற்றம் மற்றும் அளவிடுதல் வரை, மாடுலர், அளவிடக்கூடிய, பாதுகாப்பான AI பணிப்பாய்வுகளை உருவாக்குவதற்கான நடைமுறை நுட்பங்களில் கவனம் செலுத்துகிறது.

## நீங்கள் கற்றுக்கொள்வது

- MCP ஹோஸ்ட்கள், கிளையன்ட்கள், சேவையகங்கள் மற்றும் அவற்றின் திறன்களை விளக்குங்கள்.
- MCP-இன் நிலையற்ற, கோரிக்கை அடிப்படையிலான மாதிரி எவ்வாறு செயல்படுகிறது என்பதை விளக்குங்கள்: அமைப்பதற்கு அமர்வு எதுவும் இல்லை; சேவையகங்கள் தங்களை `server/discover`மூலம் விவரிக்கின்றன; மேலும் ஒவ்வொரு கோரிக்கையும் அதற்கான மெட்டாடேட்டாவைக் கொண்டிருக்கும்.
- MCP சேவையகத்தை உருவாக்கிச் சோதித்து, கிளையன்ட்டை இணைக்கவும்.
- MCP பயன்பாடுகளுக்கான பாதுகாப்பு நடைமுறைகளைப் பின்பற்றவும்.
- நடைமுறைத் திட்டங்களில் MCP-ஐப் பயன்படுத்தி, மேம்பட்ட வடிவமைப்பு முறைகளை ஆராயவும்.

## விரைவுத் தொடக்கம்

உங்களுக்கு அடிப்படை நிரலாக்க அறிவும், [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)உம், npm-ஐ உள்ளடக்கிய [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/)உம் தேவை.

1. களஞ்சியத்தை நகலெடுத்து VS Code-இல் திறக்கவும்:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   மொழிபெயர்ப்புகள் இல்லாமல் பதிவிறக்க, இதில் உள்ள sparse-checkout வழிமுறைகளைப் பயன்படுத்தவும்: [பல மொழி ஆதரவு](#multi-language-support).
2. நிறுவி உருவாக்கவும் [TypeScript முதல்-சேவையக மாதிரி](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. இயக்கவும் `npm run inspector` மாதிரியில் விவரிக்கப்பட்டுள்ளபடி. திருத்தப்பட்ட Inspector 2.18.0 வெளியீட்டைப் பயன்படுத்தி, நவீன நெறிமுறையைத் தேர்ந்தெடுத்து, இணைத்து, இதை அழைக்கவும் `add` உடன் `1` மற்றும் `2`; முடிவு இவ்வாறு இருக்க வேண்டும் `3`. [Inspector வழிகாட்டி](./03-GettingStarted/13-mcp-inspector/README.md) கருவியையும் 2.17.0 பாதுகாப்பு அறிவிப்பையும் விளக்குகிறது.

   உங்கள் பதிவகத்திலிருந்து Inspector தொகுப்பைப் பெற முடியாவிட்டால், [மூலக் குறியீட்டிலிருந்து உருவாக்கும் வழிமுறைகளைப்](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)பின்பற்றி, மாதிரி அடைவிலிருந்து இந்தக் கட்டளையை இயக்கவும்; உருவாக்கப்பட்ட CLI பாதையைக் கொண்டு இதை மாற்றவும்: `<inspector-cli-path>` உருவாக்கப்பட்ட CLI பாதை

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. தொடர்ந்து செல்லவும்: [முதல்-சேவையகப் பாடம்](./03-GettingStarted/01-first-server/README.md) மற்றும் [கற்றல் பயணம்](#your-learning-journey). வேறொரு மொழியைப் பயன்படுத்த, ஒரு [கால்குலேட்டர் மாதிரியைத்](#basic-mcp-calculator-samples)தேர்ந்தெடுக்கவும்; எடுத்துக்காட்டாக, [Python கால்குலேட்டர்](./03-GettingStarted/samples/python/README.md).

## MCP பதிப்பு

இந்தப் பாடத்திட்டம் இலக்காகக் கொண்டது [MCP விவரக்குறிப்பு 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP-இல் நெறிமுறைப் பதிப்புகள் தேதியை அடிப்படையாகக் கொண்டவை; விவரங்களுக்கு [விவரக்குறிப்புப் பதிப்பாக்கம்](https://modelcontextprotocol.io/specification/versioning) மற்றும் [MCP-இல் என்ன மாறியுள்ளது](./01-CoreConcepts/mcp-2026-07-28.md) ஆகியவற்றைப் பார்க்கவும்.

பதிப்பு `2026-07-28` நீக்குகிறது `initialize` கைகுலுக்கலையும் `Mcp-Session-Id` நெறிமுறை அமர்வையும். கருவியை அழைப்பதற்கு முன் அமர்வைத் தொடங்க வேண்டியதில்லை: ஒவ்வொரு கோரிக்கையிலும் நெறிமுறைப் பதிப்பும் கிளையன்ட் திறன்களும் அடங்கும்; சேவையகம் எதை ஆதரிக்கிறது என்பதை அறிய கிளையன்ட் முதலில் `server/discover` ஐ அழைக்கலாம். பயன்பாடுகள் தங்களுடைய நிலையைத் தொடர்ந்து வைத்திருக்கலாம்; அதை நெறிமுறையில் எடுத்துச் செல்ல MCP கட்டாயப்படுத்துவதில்லை. பழைய நடத்தையைத் திட்டமிட்டுப் பயன்படுத்தும் பாடங்கள், அவை மரபுவழி அம்சங்கள் எனக் குறிப்பிடும்.

## தற்போதைய நிலை

2026 டிசம்பர் 4 நிலவரப்படி, 00–12 தொகுதிகளில் உள்ள பாடங்களும் முதல் தரப்பு மாதிரிகளும் MCP-ஐ இலக்காகக் கொண்டுள்ளன `2026-07-28`. பாடங்களில் குறிப்பிடப்படும் வெளிப்புற சேவையகங்கள், ஹோஸ்ட்கள் மற்றும் வழங்குநர்கள் வேறு பதிப்புகளை ஆதரிக்கக்கூடும்.

- **தானியக்கச் சரிபார்ப்புகள்:** இந்த [மாதிரி சரிபார்ப்புப் பணிப்பாய்வு](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([வரையறை](../../.github/workflows/samples-ci.yml)) இல் 60 பணிகளைத் தாண்டியது `main` இந்த கமிட்டில் `7977ad14`; நிபந்தனைக்குட்பட்ட ஒரு பணி தவிர்க்கப்பட்டது. இதில் Rust, Java, JavaScript மற்றும் TypeScript, .NET, Python ஆகியவை அடங்கும். சில பணிகள் பல மாதிரிகளை உள்ளடக்கும் பகிரப்பட்ட சோதனைத் தொகுப்புகளாகும். அடுத்தடுத்த மாற்றங்கள் அவற்றுக்கெனத் திறக்கப்படும் புல் கோரிக்கைகளில் சரிபார்க்கப்படுகின்றன.
- **சரிபார்ப்புகள் நிரூபிக்காதவை:** இவை ஆஃப்லைன் உருவாக்கங்களையும் சோதனைகளையும் இயக்குகின்றன. பாடங்களில் உள்ள ஒவ்வொரு குறியீட்டுத் துண்டையும் இயக்குவதில்லை; நேரடி மாதிரி அல்லது கிளவுட் வழங்குநர்கள், உள்நுழைவு செயல்முறைகள் அல்லது வரைகலைக் கருவிகளையும் சோதிப்பதில்லை. உங்கள் சொந்தக் கணக்குகள் அல்லது வளங்கள் தேவைப்படும் படிகளுக்கு ஒவ்வொரு பாடத்தின் முன்தேவைகளையும் சரிபார்க்கவும்.
- **விவரங்களும் வரலாறும்:** இந்த [மாற்றப் பதிவு](./changelog.md) பாடத்திட்ட மாற்றங்களைத் தேதிவாரியாகப் பட்டியலிடுகிறது. இந்த [திருத்த அறிக்கை](./REMEDIATION_REPORT.md) சரிபார்ப்பின் வரம்பையும் மீதமுள்ள குறைபாடுகளையும் பதிவு செய்கிறது; மேலும் இந்த [தணிக்கை அறிக்கை](./AUDIT_REPORT.md) 2026 டிசம்பர் 2-ஆம் தேதியின் வரலாற்று அடிப்படைக் குறிப்பாகும்.
- **மொழிபெயர்ப்புகள்:** ஆங்கிலக் கோப்புகள் மட்டுமே கைமுறையாகப் புதுப்பிக்கப்படுகின்றன. மொழிபெயர்க்கப்பட்ட பிரதிகள் தானாக உருவாக்கப்படுவதால், அண்மைய ஆங்கில மாற்றங்களை விடப் பின்தங்கியிருக்கலாம்.

## உங்கள் கற்றல் பயணம்

இந்த நிலைகளை வரிசையாகப் பின்பற்றவும் அல்லது தலைப்பைத் தேர்ந்தெடுக்கப் பாடத்திட்ட அட்டவணையைப் பயன்படுத்தவும்.

1. **புரிந்துகொள்ளுங்கள்:** இதிலிருந்து தொடங்குங்கள்: [அறிமுகம்](./00-Introduction/README.md) மற்றும் [முக்கியக் கருத்துகள்](./01-CoreConcepts/README.md).
2. **உருவாக்குங்கள்:** உருவாக்கவும்: [முதல் சேவையகம்](./03-GettingStarted/01-first-server/README.md), [கிளையன்ட்](./03-GettingStarted/02-client/README.md)மற்றும் [LLM கிளையன்ட்](./03-GettingStarted/03-llm-client/README.md). பின்னர் இவற்றை ஆராயுங்கள்: [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [ஸ்ட்ரீம் செய்யக்கூடிய HTTP](./03-GettingStarted/06-http-streaming/README.md)மற்றும் [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). விருப்பமாக, [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) மற்றும் பிற [MCP ஹோஸ்டுகள்](./03-GettingStarted/12-mcp-hosts/README.md).
3. **பாதுகாக்குங்கள்:** கற்றுக்கொள்ளுங்கள்: [பாதுகாப்பு](./02-Security/README.md), [எளிய அங்கீகாரம்](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)மற்றும் [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **செயல்படுத்துங்கள்:** ஆராயுங்கள்: [சோதனை](./03-GettingStarted/08-testing/README.md), [வரிசைப்படுத்தல்](./03-GettingStarted/09-deployment/README.md), [நடைமுறைச் செயலாக்கம்](./04-PracticalImplementation/README.md), [சிறந்த நடைமுறைகள்](./08-BestPractices/README.md)மற்றும் [வழக்குக் கற்றல்கள்](./09-CaseStudy/README.md).
5. **மேலும் கற்றுக்கொள்ளுங்கள்:** மீதமுள்ளவற்றிலிருந்து தேர்ந்தெடுக்கவும்: [மேம்பட்ட தலைப்புகள்](./05-AdvancedTopics/README.md), [சமூகப் பங்களிப்புகள்](./06-CommunityContributions/README.md), [தொடக்கநிலைப் பயன்பாட்டுப் பாடங்கள்](./07-LessonsfromEarlyAdoption/README.md), [பட்டறை](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [தரவுத்தளப் பயிற்சிகள்](./11-MCPServerHandsOnLabs/README.md)மற்றும் [கருவிகள்](./12-tooling/README.md). விருப்பமாக, இவற்றையும் ஆராயுங்கள்: [மேம்பட்ட சேவையகப் பயன்பாடு](./03-GettingStarted/10-advanced/README.md), [MRTR தூண்டல்](./05-AdvancedTopics/mcp-protocol-features/README.md)மற்றும் [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## முழுப் பாடத்திட்டம்

நேரங்கள் தோராயமான திட்டமிடல் மதிப்பீடுகள்; அவை அளவிடப்பட்ட கால அளவுகள் அல்ல. அமைத்தல், பதிவிறக்கங்கள் மற்றும் கிளவுட் வளங்களைத் தயார் செய்தல் ஆகியவை இதில் சேர்க்கப்படவில்லை. குறியீடுகள் வழிசெலுத்தலுக்கானவை; கூடுதல் நேரமுள்ள பாடங்களைக் குறிக்கவில்லை. **தொடக்கநிலை** என்பது MCP அனுபவம் இல்லை எனக் கருதுகிறது; **இடைநிலை** உள்ளூர்க் கருவியை உருவாக்க முடியும் எனக் கருதுகிறது; **மேம்பட்ட நிலை** கருவியைப் பாதுகாத்துச் சோதிக்க முடியும் எனக் கருதுகிறது. இணைக்கப்பட்ட ஒவ்வொரு பாடத்திற்கும் அதற்கென முன்தேவைகள் உள்ளன.

| தொகுதி | தலைப்பு | விளக்கம் | இணைப்பு | நிலை | மதிப்பிடப்பட்ட நேரம் |
|--------|-------|-------------|------|-------|----------------|
| 00 | MCP அறிமுகம் | மாதிரி சூழல் நெறிமுறையின் மேலோட்டமும் AI பைப்லைன்களில் அதன் முக்கியத்துவமும் | [மேலும் படிக்க](./00-Introduction/README.md) | தொடக்கநிலை | 20–40 நிமிடம் |
| 0.1 | MCP சொற்களஞ்சியம் | ஹோஸ்ட்கள், கிளையன்ட்கள், சேவையகங்கள், கண்டறிதல், அங்கீகாரம் மற்றும் பிற முக்கியச் சொற்களுக்கான எளிய விளக்கங்கள் | [சொற்களஞ்சியம்](./00-Introduction/glossary.md) | தொடக்கநிலை | குறிப்புத் தகவல் |
| 01 | முக்கியக் கருத்துகளின் விளக்கம் | MCP-இன் முக்கியக் கருத்துகள் பற்றிய ஆழமான ஆய்வு | [மேலும் படிக்க](./01-CoreConcepts/README.md) | தொடக்கநிலை | 20–40 நிமிடம் |
| 1.1 | MCP-இல் என்ன மாறியுள்ளது (2026-07-28) | நிலையற்ற நெறிமுறை, Extensions கட்டமைப்பு, தற்போதைய விவரக்குறிப்பில் அம்சங்கள் நீக்கப்படுதல் | [வழிகாட்டி](./01-CoreConcepts/mcp-2026-07-28.md) | தொடக்கநிலை | 20–40 நிமிடம் |
| 02 | MCP-இல் பாதுகாப்பு | பாதுகாப்பு அச்சுறுத்தல்களும் சிறந்த நடைமுறைகளும்; நிறுவனச் சரிபார்ப்புப் பட்டியல்கள் விருப்பத்தேர்வு | [மேலும் படிக்க](./02-Security/README.md) | தொடக்கநிலை | 20–40 நிமிடம் |
| 2.1 | CIMD மற்றும் DCR அங்கீகாரம் | பாதுகாக்கப்பட்ட MCP சேவையகத்தைப் பயன்படுத்தி, பரிந்துரைக்கப்படும் CIMD பதிவையும் நீக்கப்பட்ட DCR மாற்றுவழியையும் ஒப்பிடுங்கள் | [மாதிரி](./02-Security/samples/cimd-dcr-auth/README.md) | மேம்பட்ட நிலை | 60–120 நிமிடம் |
| 03 | MCP-உடன் தொடங்குதல் | சூழல் அமைத்தல், அடிப்படைச் சேவையகங்கள்/கிளையன்ட்கள், ஒருங்கிணைப்பு | [மேலும் படிக்க](./03-GettingStarted/README.md) | தொடக்கநிலை | வழிசெலுத்தல் |
| 3.1 | முதல் சேவையகம் | உங்கள் முதல் MCP சேவையகத்தை உருவாக்குங்கள் | [வழிகாட்டி](./03-GettingStarted/01-first-server/README.md) | தொடக்கநிலை | 45–90 நிமிடம் |
| 3.2 | முதல் கிளையன்ட் | அடிப்படை MCP கிளையன்ட்டை உருவாக்குங்கள் | [வழிகாட்டி](./03-GettingStarted/02-client/README.md) | தொடக்கநிலை | 45–90 நிமிடம் |
| 3.3 | LLM உடனான கிளையன்ட் | பெரிய மொழி மாதிரிகளை ஒருங்கிணைக்கவும் | [வழிகாட்டி](./03-GettingStarted/03-llm-client/README.md) | தொடக்கநிலை | 45–90 நிமிடம் |
| 3.4 | VS Code ஒருங்கிணைப்பு | VS Code-இல் MCP சேவையகங்களைப் பயன்படுத்துங்கள் | [வழிகாட்டி](./03-GettingStarted/04-vscode/README.md) | தொடக்கநிலை | 45–90 நிமிடம் |
| 3.5 | stdio சேவையகம் | stdio போக்குவரத்தைப் பயன்படுத்திச் சேவையகங்களை உருவாக்குங்கள் | [வழிகாட்டி](./03-GettingStarted/05-stdio-server/README.md) | தொடக்கநிலை | 45–90 நிமிடம் |
| 3.6 | HTTP ஸ்ட்ரீமிங் | MCP-இல் HTTP ஸ்ட்ரீமிங்கைச் செயல்படுத்துங்கள் | [வழிகாட்டி](./03-GettingStarted/06-http-streaming/README.md) | தொடக்கநிலை | 45–90 நிமிடம் |
| 3.7 | Microsoft Foundry Toolkit | MCP உடன் Microsoft Foundry Toolkit-ஐப் பயன்படுத்துங்கள் | [வழிகாட்டி](./03-GettingStarted/07-aitk/README.md) | தொடக்கநிலை | 45–90 நிமிடம் |
| 3.8 | சோதனை | உங்கள் MCP சேவையகச் செயலாக்கத்தைச் சோதியுங்கள் | [வழிகாட்டி](./03-GettingStarted/08-testing/README.md) | இடைநிலை | 45–90 நிமிடம் |
| 3.9 | வரிசைப்படுத்தல் | MCP சேவையகங்களை உற்பத்திச் சூழலில் வரிசைப்படுத்துங்கள் | [வழிகாட்டி](./03-GettingStarted/09-deployment/README.md) | இடைநிலை | 60–120 நிமிடம் |
| 3.10 | மேம்பட்ட சேவையகப் பயன்பாடு | மேம்பட்ட அம்சங்களைப் பயன்படுத்தவும் கட்டமைப்பை மேம்படுத்தவும் மேம்பட்ட சேவையகங்களைப் பயன்படுத்துங்கள் | [வழிகாட்டி](./03-GettingStarted/10-advanced/README.md) | மேம்பட்ட நிலை | 60–120 நிமிடம் |
| 3.11 | எளிய அங்கீகாரம் | தொடக்கத்திலிருந்தே அங்கீகாரத்தையும் RBAC-ஐயும் கற்பிக்கும் அத்தியாயம் | [வழிகாட்டி](./03-GettingStarted/11-simple-auth/README.md) | இடைநிலை | 60–120 நிமிடம் |
| 3.12 | MCP ஹோஸ்ட்கள் | Claude Desktop, Cursor, Cline மற்றும் பிற MCP ஹோஸ்டுகளை உள்ளமைக்கவும் | [வழிகாட்டி](./03-GettingStarted/12-mcp-hosts/README.md) | தொடக்கநிலை | 45–90 நிமிடம் |
| 3.13 | MCP Inspector | Inspector கருவியைக் கொண்டு MCP சேவையகங்களைப் பிழைத்திருத்தி சோதியுங்கள் | [வழிகாட்டி](./03-GettingStarted/13-mcp-inspector/README.md) | தொடக்கநிலை | 30–45 நிமிடம் |
| 3.14 | ஒரு பயனரிடமோ மாதிரியிடமோ கேளுங்கள் (இடமாற்றப்பட்டது) | பழைய புத்தகக்குறிகளுக்காக வைத்திருக்கப்படுகிறது: 3.18-இல் பயனரிடம் கேளுங்கள்; 5.6 அல்லது 3.3-இல் மாதிரியிடம் கேளுங்கள் | [அடுத்து எங்கு செல்வது](./03-GettingStarted/14-sampling/README.md) | குறிப்புத் தகவல் | 5 நிமிடம் |
| 3.15 | MCP Apps | MCP Apps உருவாக்குங்கள் | [வழிகாட்டி](./03-GettingStarted/15-mcp-apps/README.md) | மேம்பட்ட நிலை | 60–120 நிமிடம் |
| 3.16 | Foundry Toolbox என்றால் என்ன? | **விருப்பத்தேர்வு – கிளவுட் தேவை.** MCP Inspector மற்றும் Python மூலம் Microsoft Foundry toolbox-இல் உள்ள கருவிகளைப் பட்டியலிடுங்கள்; Azure தேவை (கட்டணம் செலுத்த வேண்டிய வளங்கள்) | [வழிகாட்டி](./03-GettingStarted/16-foundry-toolbox/README.md) | இடைநிலை | 30–45 நிமிடம் |
| 3.17 | நிலையற்ற கோரிக்கைகளும் வெளிப்படையான கைப்பிடிகளும் | கண்டறிதல், மெட்டாடேட்டா, அழைப்பாளருடன் பிணைக்கப்பட்ட கூடைகள், ரவுண்ட்-ராபின் வழிமுறையாக்கத்தின் பின்னால் உள்ள இரண்டு பிரதிகள்; Python, TypeScript, C#, மேலும் முக்கிய பரிமாற்றத்திற்கான Java மற்றும் Rust பதிப்புகள் | [வழிகாட்டி](./03-GettingStarted/17-stateless-core/README.md) | இடைநிலை | 45–60 நிமிடம் |
| 3.18 | பல சுற்றுகளைக் கொண்ட பயனர் உள்ளீடு | விருப்பத் தெரிவிப்பு, வெளிப்படையான ஒப்புதல், பாதுகாக்கப்பட்ட தொடர்ச்சி நிலை, பாதுகாப்பான மறுமுயற்சிகள்; URL பயன்முறை நற்சான்றுகளை வெளிப்படுத்தாமல் உலாவியில் கேட்கும்; Python, TypeScript, C#, மேலும் Java URL பயன்முறை இணக்கத்தன்மைக் கிளையன்ட் | [வழிகாட்டி](./03-GettingStarted/18-multi-round-trip/README.md) | இடைநிலை | 45–60 நிமிடம் |
| 3.19 | சந்தாக்களும் மாற்ற நிகழ்வுகளும் | மாற்றங்களைக் கவனித்தல், ஒப்புதல் அளித்தல், வடிகட்டுதல், துண்டிக்கப்பட்ட ஸ்ட்ரீமுக்குப் பிறகு மீண்டும் கேட்பது, செயல்பாட்டு விசையுடன் மறுமுயற்சிகளை நீக்குதல்; Python | [வழிகாட்டி](./03-GettingStarted/19-subscriptions/README.md) | இடைநிலை | 30–45 நிமிடம் |
| 3.20 | நவம்பர் மாத இணை அமைப்பை மாற்றுதல் | பழைய மற்றும் புதிய இணை அமைப்புகளை ஆய்வு செய்தல், அனுமதிக்கப்பட்டால் மட்டுமே மாற்று வழியைப் பயன்படுத்துதல், அங்கீகாரப் பிழையின்போது ஒருபோதும் மாற்று வழியைப் பயன்படுத்தாமை, வயர் டிரேஸ் மூலம் எந்தத் திருத்தம் இயங்கியது என்பதை நிரூபித்தல்; Python ஆய்வகம், Python, TypeScript, C#, Java, மற்றும் Rust-க்கான மாற்ற அட்டைகளுடன் | [வழிகாட்டி](./03-GettingStarted/20-migrate-legacy-peer/README.md) | மேம்பட்ட | 60–75 நிமிடம் |
| 04 | நடைமுறைச் செயலாக்கம் | SDKகள், பிழைத்திருத்தம், சோதனை, மீண்டும் பயன்படுத்தக்கூடிய prompt வார்ப்புருக்கள் | [மேலும் படிக்க](./04-PracticalImplementation/README.md) | இடைநிலை | 60–120 நிமிடம் |
| 4.1 | பக்கமிடல் | கர்சர் அடிப்படையிலான பக்கமிடல் மூலம் பெரிய முடிவுத் தொகுப்புகளைக் கையாளுதல் | [வழிகாட்டி](./04-PracticalImplementation/pagination/README.md) | இடைநிலை | 45–90 நிமிடம் |
| 4.2 | தேக்ககப்படுத்தல் | வாடிக்கையாளர் தரவைப் பகிராமல் பட்டியலைத் தேக்ககப்படுத்துதல்: `ttlMs`, `cacheScope`, ஒவ்வொரு அங்கீகாரச் சூழலுக்கும் தனிப்பட்ட தேக்ககங்கள், மாற்றம் ஏற்பட்டால் செல்லாததாக்குதல் | [வழிகாட்டி](./04-PracticalImplementation/caching/README.md) | இடைநிலை | 30–45 நிமிடம் |
| 05 | MCP-இல் மேம்பட்ட தலைப்புகள் | பலமாதிரி AI, அளவீடு, நிறுவனப் பயன்பாடு | [மேலும் படிக்க](./05-AdvancedTopics/README.md) | மேம்பட்ட | வழிசெலுத்தல் |
| 5.1 | Azure ஒருங்கிணைப்பு | Azure உடனான MCP ஒருங்கிணைப்பு | [வழிகாட்டி](./05-AdvancedTopics/mcp-integration/README.md) | மேம்பட்ட | 60–120 நிமிடம் |
| 5.2 | பல்மாதிரித்தன்மை | பல மாதிரிகளுடன் பணிபுரிதல் | [வழிகாட்டி](./05-AdvancedTopics/mcp-multi-modality/README.md) | மேம்பட்ட | 60–120 நிமிடம் |
| 5.3 | OAuth2 செயல்விளக்கம் | OAuth2 அங்கீகாரத்தைச் செயல்படுத்துதல் | [வழிகாட்டி](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | இடைநிலை | 60–120 நிமிடம் |
| 5.4 | வெளிப்படையான சூழல் | வாதங்கள், வள URIகள், சேவையகம் உருவாக்கிய கைப்பிடிகளைப் பயன்படுத்துதல்; பழைய Roots, MCP-இல் நீக்கப்படுவதாக அறிவிக்கப்பட்டுள்ளது `2026-07-28` | [வழிகாட்டி](./05-AdvancedTopics/mcp-root-contexts/README.md) | மேம்பட்ட | 60–120 நிமிடம் |
| 5.5 | வழிமுறையாக்கம் | MCP வழிமுறையாக்க உத்திகள் | [வழிகாட்டி](./05-AdvancedTopics/mcp-routing/README.md) | மேம்பட்ட | 60–120 நிமிடம் |
| 5.6 | ஒரு மாதிரியை நேரடியாக அழைத்தல் | செலவுக் கட்டுப்பாடுகள் மற்றும் தனி ஒப்புதலுடன், மாதிரி வழங்குநரைக் கொண்டு நேரடியாக உருவாக்குதல்; பழைய Sampling, MCP-இல் நீக்கப்படுவதாக அறிவிக்கப்பட்டுள்ளது `2026-07-28` | [வழிகாட்டி](./05-AdvancedTopics/mcp-sampling/README.md) | மேம்பட்ட | 60–120 நிமிடம் |
| 5.7 | அளவீடு | MCP செயலாக்கங்களை அளவிடுதல் | [வழிகாட்டி](./05-AdvancedTopics/mcp-scaling/README.md) | மேம்பட்ட | 60–120 நிமிடம் |
| 5.8 | பாதுகாப்பு | மேம்பட்ட பாதுகாப்புக் கருத்துகள் | [வழிகாட்டி](./05-AdvancedTopics/mcp-security/README.md) | மேம்பட்ட | 60–120 நிமிடம் |
| 5.9 | வலைத் தேடல் | வலைத் தேடல் திறன்களைச் செயல்படுத்துதல் | [வழிகாட்டி](./05-AdvancedTopics/web-search-mcp/README.md) | மேம்பட்ட | 60–120 நிமிடம் |
| 5.10 | நிகழ்நேர ஸ்ட்ரீமிங் | நிகழ்நேர ஸ்ட்ரீமிங் செயல்பாட்டை உருவாக்குதல் | [வழிகாட்டி](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | மேம்பட்ட | 60–120 நிமிடம் |
| 5.11 | நிகழ்நேரத் தேடல் | நிகழ்நேரத் தேடலைச் செயல்படுத்துதல் | [வழிகாட்டி](./05-AdvancedTopics/mcp-realtimesearch/README.md) | மேம்பட்ட | 60–120 நிமிடம் |
| 5.12 | Entra ID அங்கீகாரம் | Microsoft Entra ID மூலம் அங்கீகாரம் | [வழிகாட்டி](./05-AdvancedTopics/mcp-security-entra/README.md) | இடைநிலை | 60–120 நிமிடம் |
| 5.13 | Foundry ஒருங்கிணைப்பு | Microsoft Foundry உடன் ஒருங்கிணைத்தல் | [வழிகாட்டி](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | மேம்பட்ட | 60–120 நிமிடம் |
| 5.14 | சூழல் பொறியியல் | பயனுள்ள சூழல் பொறியியலுக்கான நுட்பங்கள் | [வழிகாட்டி](./05-AdvancedTopics/mcp-contextengineering/README.md) | மேம்பட்ட | 60–120 நிமிடம் |
| 5.15 | MCP தனிப்பயன் போக்குவரத்து | தனிப்பயன் போக்குவரத்து செயலாக்கங்கள் | [வழிகாட்டி](./05-AdvancedTopics/mcp-transport/README.md) | மேம்பட்ட | 60–120 நிமிடம் |
| 5.16 | நெறிமுறை அம்சங்கள் | முன்னேற்ற அறிவிப்புகள், ரத்துசெய்தல், வள வார்ப்புருக்கள் | [வழிகாட்டி](./05-AdvancedTopics/mcp-protocol-features/README.md) | மேம்பட்ட | 60–120 நிமிடம் |
| 5.17 | எதிர்மறை பல்முக முகவர் பகுத்தறிதல் | பகிரப்பட்ட MCP கருவிகளைப் பயன்படுத்தி இரண்டு முகவர்கள் எதிரெதிர் தரப்புகளை வாதிடுகின்றனர்; நடுவர் முகவர் மதிப்பிடுகிறார் | [வழிகாட்டி](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | மேம்பட்ட | 60–120 நிமிடம் |
| 5.18 | Foundry Toolbox உடனான ஹோஸ்ட் செய்யப்பட்ட முகவர் | **விருப்பத் தேர்வு – மேகம் தேவை.** Foundry toolbox-ஐப் பயன்படுத்தும் Python அல்லது .NET ஹோஸ்ட் செய்யப்பட்ட முகவர்; அழைப்பாளர் தரப்பு ஒப்புதல் சரிபார்ப்பு, பதிப்பு நிலைநிறுத்தல், கருவித் தேடல் ஆகியவற்றுடன்; Azure தேவை (கட்டண வளங்கள்) | [வழிகாட்டி](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | மேம்பட்ட | 60–90 நிமிடம் |
| 5.19 | பீட்டா நீட்டிப்புகள் | **விருப்பப் பாடம்.** வாழ்க்கைச் சுழற்சி நிலைகளின்படி Skills, Server Cards, Events ஆகியவற்றை ஒப்பிடுதல்; உள்ளூர் poll-mode Events சோதனை அமைப்பை இயக்குதல் | [வழிகாட்டி](./05-AdvancedTopics/mcp-beta-extensions/README.md) | மேம்பட்ட | 45–60 நிமிடம் |
| 5.20 | Tasks நீட்டிப்பு | வாக்குறுதியை அல்ல, ஒரு பணியைத் திருப்பியளித்தல்: விருப்பத் தேர்வு செய்தல், வாக்கெடுப்பு செய்தல், உள்ளீடு வழங்குதல், ரத்துசெய்தல், மறுதொடக்கத்திற்குப் பிறகு தொடர்தல் (பீட்டா நீட்டிப்பு); Python, C# | [வழிகாட்டி](./05-AdvancedTopics/mcp-tasks/README.md) | மேம்பட்ட | 60–75 நிமிடம் |
| 5.21 | நுழைவாயில் கொள்கை | நுழைவாயில் உண்மையில் முன்னனுப்பும் கோரிக்கைக்கு அங்கீகாரம் வழங்குதல்: வழிமுறையாக்கத்தையும் `Mcp-Param-*` தலைப்புகளையும் உடலுடன் ஒப்பிட்டு சரிபார்த்தல், டோக்கனிலிருந்து அங்கீகரித்தல், கூடுதல் அனுமதி வரம்புகளைக் கோருதல், W3C trace context-ஐப் பரப்புதல், இழந்த எழுத்துகளைப் பாதுகாப்பாக மீண்டும் முயற்சித்தல்; Python, TypeScript; விருப்பமான APIM கொள்கை | [வழிகாட்டி](./05-AdvancedTopics/mcp-gateway-policy/README.md) | மேம்பட்ட | 75–90 நிமிடம் |
| 5.22 | நிறுவன அங்கீகாரம் (விருப்பப் பாடம்) | இந்த டோக்கனை யார் வழங்கினார், அது யாருக்கானது? பயனர் பிரதிநிதித்துவம், கிளையன்ட் நற்சான்றுகள் (M2M) மற்றும் Enterprise-Managed Authorization ID-JAG பரிமாற்றத்தை வழங்குநர் மற்றும் பெறுநர் அடிப்படையில் ஒப்பிடுதல்; உள்ளூர் வழங்குநர்கள் மட்டுமே; Python, TypeScript | [வழிகாட்டி](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | மேம்பட்ட | 60–90 நிமிடம் |
| 06 | சமூகப் பங்களிப்புகள் | MCP சூழலமைப்பிற்குப் பங்களிப்பது எப்படி | [வழிகாட்டி](./06-CommunityContributions/README.md) | இடைநிலை | 20–40 நிமிடம் |
| 6.1 | கண்டறிதல் என்பது நம்பிக்கைக்கு இணையானதல்ல | பதிவகப் பட்டியலைச் சரிபார்த்தல், கருவி வரையறைகளை நிலைநிறுத்துதல், கண்டறிதலை அனுமதியிலிருந்து தனியாக வைத்தல் | [வழிகாட்டி](./06-CommunityContributions/discover-vs-trust/README.md) | இடைநிலை | 45–60 நிமிடம் |
| 07 | ஆரம்பகாலத் தத்தெடுப்பிலிருந்து கிடைத்த நுண்ணறிவுகள் | நிஜ உலகச் செயலாக்கக் கதைகள் | [வழிகாட்டி](./07-LessonsfromEarlyAdoption/README.md) | இடைநிலை | 20–40 நிமிடம் |
| 7.1 | Microsoft MCP சேவையகங்கள் | Microsoft MCP சேவையக எடுத்துக்காட்டுகளை ஆராய்தல் | [வழிகாட்டி](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | இடைநிலை | 20–40 நிமிடம் |
| 08 | MCP-க்கான சிறந்த நடைமுறைகள் | செயல்திறன், பிழைத் தாங்குதிறன், மீள்திறன் | [வழிகாட்டி](./08-BestPractices/README.md) | இடைநிலை | 20–40 நிமிடம் |
| 8.1 | நம்பகத்தன்மை துணைச் செயலிகள் | நம்பகத்தன்மை வடிவங்களை ஆராய்தல் | [வழிகாட்டி](./08-BestPractices/reliability-sidecars/README.md) | இடைநிலை | 60–120 நிமிடம் |
| 8.2 | கருவி வடிவமைப்பு | மாதிரி தேர்ந்தெடுக்கக்கூடியதும் கிளையன்ட் நம்பக்கூடியதுமான கருவிகளை வடிவமைத்தல்: கட்டமைக்கப்பட்ட முடிவுகள், ஸ்கீமா வரம்புகள், நிலைநிறுத்தப்பட்ட வரையறைகள் | [வழிகாட்டி](./08-BestPractices/tool-design/README.md) | இடைநிலை | 60–90 நிமிடம் |
| 09 | MCP பயன்பாட்டு ஆய்வுகள் | நடைமுறைச் செயலாக்க எடுத்துக்காட்டுகள் | [வழிகாட்டி](./09-CaseStudy/README.md) | இடைநிலை | 20–40 நிமிடம் |
| 9.1 | ஆவணப்படுத்தல் MCP பயன்பாட்டு ஆய்வு | ஆவணப்படுத்தல் சேவையகச் சூழலை ஆராய்தல் | [வழிகாட்டி](./09-CaseStudy/docs-mcp/README.md) | இடைநிலை | 45–90 நிமிடம் |
| 10 | செய்முறைப் பயிலரங்கம் | Microsoft Foundry Toolkit மூலம் MCP சேவையகத்தை உருவாக்குதல் | [பயிலரங்கம்](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | இடைநிலை | வழிசெலுத்தல் |
| 10.1 | மாதிரிகளும் முகவர்களும் | மாதிரிகளையும் முகவர்களையும் ஆராய்தல் | [ஆய்வகம் 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | இடைநிலை | 45–90 நிமிடம் |
| 10.2 | உலாவி முகவர் | உலாவி முகவரை இணைத்தல் | [ஆய்வகம் 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | இடைநிலை | 45–90 நிமிடம் |
| 10.3 | வானிலைச் சேவையகம் | வானிலைச் சேவையகத்தை உருவாக்குதல் | [ஆய்வகம் 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | இடைநிலை | 45–90 நிமிடம் |
| 10.4 | மேம்பாட்டுப் பணிச்சுற்று | Git மற்றும் எடிட்டர் பணிச்சுற்றைத் தானியக்கமாக்குதல் | [ஆய்வகம் 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | இடைநிலை | 45–90 நிமிடம் |
| 11 | MCP சேவையகத் தரவுத்தள ஒருங்கிணைப்பு | PostgreSQL ஒருங்கிணைப்புக்கான 13 ஆய்வகங்களைக் கொண்ட முழுமையான செய்முறை கற்றல் பாதை | [ஆய்வகங்கள்](./11-MCPServerHandsOnLabs/README.md) | மேம்பட்ட | வழிசெலுத்தல் |
| 11.1 | அறிமுகம் | தரவுத்தள ஒருங்கிணைப்பு மற்றும் சில்லறை பகுப்பாய்வுப் பயன்பாட்டுச் சூழலுடன் MCP பற்றிய மேலோட்டம் | [ஆய்வகம் 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | மேம்பட்ட | ஒவ்வொன்றும் 45–90 நிமிடம் |
| 11.2 | மையக் கட்டமைப்பு | MCP சேவையகக் கட்டமைப்பு, தரவுத்தள அடுக்குகள், பாதுகாப்பு வடிவங்களைப் புரிந்துகொள்ளுதல் | [ஆய்வகம் 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | மேம்பட்ட | ஒவ்வொன்றும் 45–90 நிமிடம் |
| 11.3 | பாதுகாப்பும் பல்குடியிருப்புத் தன்மையும் | வரிசை நிலைப் பாதுகாப்பு, அங்கீகாரம், பல்குடியிருப்புத் தரவு அணுகல் | [ஆய்வகம் 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | மேம்பட்ட | ஒவ்வொன்றும் 45–90 நிமிடம் |
| 11.4 | சூழல் அமைப்பு | மேம்பாட்டுச் சூழல், Docker, Azure வளங்களை அமைத்தல் | [ஆய்வகம் 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | மேம்பட்ட | ஒவ்வொன்றும் 45–90 நிமிடம் |
| 11.5 | தரவுத்தள வடிவமைப்பு | PostgreSQL அமைப்பு, சில்லறை விற்பனை ஸ்கீமா வடிவமைப்பு, மாதிரித் தரவு | [ஆய்வகம் 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | மேம்பட்ட | ஒவ்வொன்றும் 45–90 நிமிடம் |
| 11.6 | MCP சேவையகச் செயலாக்கம் | தரவுத்தள ஒருங்கிணைப்புடன் சேவையகத்தை உருவாக்குதல் | [ஆய்வகம் 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | மேம்பட்ட | ஒவ்வொன்றும் 45–90 நிமிடம் |
| 11.7 | கருவி மேம்பாடு | தரவுத்தள வினவல் கருவிகளையும் ஸ்கீமா ஆய்வையும் உருவாக்குதல் | [ஆய்வகம் 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | மேம்பட்ட | ஒவ்வொன்றும் 45–90 நிமிடம் |
| 11.8 | பொருள்சார் தேடல் | Azure OpenAI மற்றும் pgvector மூலம் திசையன் உட்பொதிவுகளைச் செயல்படுத்துதல் | [ஆய்வகம் 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | மேம்பட்ட | ஒவ்வொன்றும் 45–90 நிமிடம் |
| 11.9 | சோதனையும் பிழைத்திருத்தமும் | சோதனை உத்திகள், பிழைத்திருத்தக் கருவிகள், சரிபார்ப்பு அணுகுமுறைகள் | [ஆய்வகம் 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | மேம்பட்ட | ஒவ்வொன்றும் 45–90 நிமிடம் |
| 11.10 | VS Code ஒருங்கிணைப்பு | VS Code MCP ஒருங்கிணைப்பையும் AI Chat பயன்பாட்டையும் அமைத்தல் | [ஆய்வகம் 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | மேம்பட்ட | ஒவ்வொன்றும் 45–90 நிமிடம் |
| 11.11 | பயன்படுத்தல் உத்திகள் | Docker பயன்படுத்தல், Azure Container Apps, அளவீட்டுக் கருத்துகள் | [ஆய்வகம் 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | மேம்பட்ட | ஒவ்வொன்றும் 45–90 நிமிடம் |
| 11.11a | இரண்டு உண்மையான பிரதிகள் | **விருப்பப் பாடம்.** பகிரப்பட்ட சேமிப்பகத்துடன் இரண்டு பிரதி செயல்முறைகளில் ஒரே அழைப்பை இயக்கி, ஒன்றை மறுசுழற்சி செய்து, பாதுகாப்பாக மீண்டும் முயற்சி செய்து, தடங்களைத் தொடர்புபடுத்துதல்; விருப்பமான பட்ஜெட் வரம்புள்ள Azure வார்ப்புரு | [வழிகாட்டி](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | மேம்பட்ட | 45–60 நிமிடம் |
| 11.12 | கண்காணிப்பு | Application Insights, பதிவு செய்தல், செயல்திறன் கண்காணிப்பு | [ஆய்வகம் 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | மேம்பட்ட | ஒவ்வொன்றும் 45–90 நிமிடம் |
| 11.13 | சிறந்த நடைமுறைகள் | செயல்திறன் மேம்படுத்தல், பாதுகாப்பு வலுப்படுத்தல், தயாரிப்பு பயன்பாட்டுக் குறிப்புகள் | [ஆய்வகம் 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | மேம்பட்ட | ஒவ்வொன்றும் 45–90 நிமிடம் |
| 12 | கருவிகள் | MCP சேவையகங்களை ஹோஸ்ட் பயன்பாடுகளுடன் இணைத்தல் | [வழிகாட்டி](./12-tooling/README.md) | இடைநிலை | 20–40 நிமிடம் |
| 12.1 | Copilot செயலி | Copilot செயலியில் MCP சேவையகங்களைப் பயன்படுத்துதல் | [வழிகாட்டி](./12-tooling/01-copilot-app/README.md) | இடைநிலை | 45–90 நிமிடம் |

## மாதிரிக் குறியீட்டுத் திட்டங்கள்

தொடங்குவதற்கு ஒரு கால்குலேட்டர் மாதிரியைத் தேர்ந்தெடுத்து, பின்னர் நடைமுறைச் செயலாக்கங்களை ஆராயுங்கள்.

### அடிப்படை MCP கால்குலேட்டர் மாதிரிகள்

| மொழி | விளக்கம் | இணைப்பு |
|----------|-------------|------|
| C# | MCP சேவையக எடுத்துக்காட்டு | [குறியீட்டைப் பார்](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP கால்குலேட்டர் | [குறியீட்டைப் பார்](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP டெமோ | [குறியீட்டைக் காண்க](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP சர்வர் | [குறியீட்டைக் காண்க](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP எடுத்துக்காட்டு | [குறியீட்டைக் காண்க](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP எடுத்துக்காட்டு | [குறியீட்டைக் காண்க](./03-GettingStarted/samples/rust/README.md) |

### மேம்பட்ட MCP செயலாக்கங்கள்

| மொழி | விளக்கம் | இணைப்பு |
|----------|-------------|------|
| C# | மேம்பட்ட எடுத்துக்காட்டு | [குறியீட்டைக் காண்க](./04-PracticalImplementation/samples/csharp/README.md) |
| Spring உடன் Java | கண்டெய்னர் செயலி எடுத்துக்காட்டு | [குறியீட்டைக் காண்க](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | மேம்பட்ட எடுத்துக்காட்டு | [குறியீட்டைக் காண்க](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | சிக்கலான செயலாக்கம் | [குறியீட்டைக் காண்க](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | கண்டெய்னர் எடுத்துக்காட்டு | [குறியீட்டைக் காண்க](./04-PracticalImplementation/samples/typescript/README.md) |

## அத்தியாவசியப் பின்னணி

MCP என்பது தகவல் பரிமாற்றத்திற்கான பகிரப்பட்ட விதிகளின் தொகுப்பான ஒரு நெறிமுறை. ஒரு MCP **ஹோஸ்ட்** என்பது ஒரு மாதிரியுடனான தொடர்புகளை நிர்வகித்து, அது இணைக்கும் ஒவ்வொரு MCP **கிளையண்டையும்** ஒவ்வொரு MCP **சர்வருக்கும்** உருவாக்கும் பயன்பாடாகும். ஒவ்வொரு கிளையண்டும் துல்லியமாக ஒரு சர்வருடன் மட்டுமே தொடர்புகொள்கிறது. சர்வர்கள் கருவிகள், வளங்கள் மற்றும் ப்ராம்ப்ட்கள் போன்ற திறன்களை வழங்குகின்றன. மாதிரியே MCP கிளையண்ட் அல்ல.

## உதவியும் வளங்களும்

- படங்களுடன் கூடிய வரைபடத்தையும் பரிந்துரைக்கப்பட்ட கற்றல் பாதைகளையும் பெற [கற்றல் வழிகாட்டியை](./study_guide.md) யும், அறிமுகமில்லாத சொற்களுக்கான [சொற்களஞ்சியத்தையும்](./00-Introduction/glossary.md) யும், பாடத்திட்டப் புதுப்பிப்புகளுக்கான [மாற்றப் பதிவையும்](./changelog.md) பயன்படுத்துங்கள்.
- MCP பற்றிக் கலந்துரையாட [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) இல் இணையுங்கள்; அல்லது தயாரிப்பைப் பற்றிய கருத்துகளையும் பிழைகளையும் தெரிவிக்க [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum) ஐப் பார்வையிடுங்கள்.
- MCP ஆவணங்களையும் [MCP ஆவணங்கள்](https://modelcontextprotocol.io/) மற்றும் [MCP சமூகத்தையும்](https://modelcontextprotocol.io/community/communication).

### பல மொழி ஆதரவு

#### மொழிபெயர்ப்புகள் பராமரிக்கப்படுகின்றன: [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[அரபு](../ar/README.md) | [வங்காளம்](../bn/README.md) | [பல்கேரியன்](../bg/README.md) | [பர்மியம் (மியான்மர்)](../my/README.md) | [சீனம் (எளிமைப்படுத்தப்பட்ட)](../zh-CN/README.md) | [சீனம் (பாரம்பரிய, ஹாங்காங்)](../zh-HK/README.md) | [சீனம் (பாரம்பரிய, மக்காவ்)](../zh-MO/README.md) | [சீனம் (பாரம்பரிய, தைவான்)](../zh-TW/README.md) | [குரோஷியன்](../hr/README.md) | [செக்](../cs/README.md) | [டேனிஷ்](../da/README.md) | [டச்சு](../nl/README.md) | [எஸ்டோனியன்](../et/README.md) | [ஃபின்னிஷ்](../fi/README.md) | [பிரெஞ்சு](../fr/README.md) | [ஜெர்மன்](../de/README.md) | [கிரேக்கம்](../el/README.md) | [ஹீப்ரு](../he/README.md) | [இந்தி](../hi/README.md) | [ஹங்கேரியன்](../hu/README.md) | [இந்தோனேசியன்](../id/README.md) | [இத்தாலியன்](../it/README.md) | [ஜப்பானியம்](../ja/README.md) | [கன்னடம்](../kn/README.md) | [கெமர்](../km/README.md) | [கொரியன்](../ko/README.md) | [லிதுவேனியன்](../lt/README.md) | [மலாய்](../ms/README.md) | [மலையாளம்](../ml/README.md) | [மராத்தி](../mr/README.md) | [நேபாளி](../ne/README.md) | [நைஜீரியன் பிட்ஜின்](../pcm/README.md) | [நார்வேஜியன்](../no/README.md) | [பாரசீகம் (ஃபார்சி)](../fa/README.md) | [போலிஷ்](../pl/README.md) | [போர்த்துகீசியம் (பிரேசில்)](../pt-BR/README.md) | [போர்த்துகீசியம் (போர்ச்சுகல்)](../pt-PT/README.md) | [பஞ்சாபி (குர்முகி)](../pa/README.md) | [ருமேனியன்](../ro/README.md) | [ரஷ்யன்](../ru/README.md) | [செர்பியன் (சிரிலிக்)](../sr/README.md) | [ஸ்லோவாக்](../sk/README.md) | [ஸ்லோவேனியன்](../sl/README.md) | [ஸ்பானிஷ்](../es/README.md) | [ஸ்வாஹிலி](../sw/README.md) | [ஸ்வீடிஷ்](../sv/README.md) | [டாகலாக் (ஃபிலிப்பினோ)](../tl/README.md) | [தமிழ்](./README.md) | [தெலுங்கு](../te/README.md) | [தாய்](../th/README.md) | [துருக்கியம்](../tr/README.md) | [உக்ரைனியன்](../uk/README.md) | [உருது](../ur/README.md) | [வியட்நாமியம்](../vi/README.md)

> **உள்ளூரில் க்ளோன் செய்ய விரும்புகிறீர்களா??**
>
> இந்தக் களஞ்சியத்தில் 50-க்கும் மேற்பட்ட மொழிபெயர்ப்புகள் உள்ளதால் பதிவிறக்க அளவு கணிசமாக அதிகரிக்கிறது. மொழிபெயர்ப்புகள் இல்லாமல் க்ளோன் செய்ய, sparse checkout-ஐப் பயன்படுத்துங்கள்:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> இதன் மூலம், மிக விரைவான பதிவிறக்கத்துடன் பாடநெறியை முடிக்கத் தேவையான அனைத்தும் கிடைக்கும்.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 கற்றல் சமூகத்திற்கு பங்களித்தல்

உங்களைப் போன்ற கற்றவர்களின் பங்களிப்புகளால் இந்தப் பாடத்திட்டம் மேலும் வலுப்பெறுகிறது! எழுத்துப்பிழையைச் சரிசெய்தாலும், தெளிவான விளக்கத்தைப் பரிந்துரைத்தாலும், புதிய எடுத்துக்காட்டைச் சேர்த்தாலும், உங்கள் பங்களிப்புகள் பிற தொடக்கநிலையாளர்கள் வெற்றிபெற உதவுகின்றன.

பங்களித்த Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) அவர்களுக்கு குறியீட்டு எடுத்துக்காட்டுகளை வழங்கியதற்கு நன்றி.

பங்களிப்பு செயல்முறை வரவேற்புடனும் ஆதரவுடனும் அமையும் வகையில் வடிவமைக்கப்பட்டுள்ளது. பெரும்பாலான பங்களிப்புகளுக்கு பங்களிப்பாளர் உரிம ஒப்பந்தம் (CLA)தேவைப்படும்; தானியங்கிக் கருவிகள் செயல்முறையில் உங்களுக்கு எளிதாக வழிகாட்டும்.

## 📜 திறந்த மூலக் கற்றல்

இந்த முழுப் பாடத்திட்டமும் MIT [உரிமத்தின்](../../LICENSE)கீழ் வழங்கப்படுகிறது; எனவே இதை நீங்கள் சுதந்திரமாகப் பயன்படுத்தலாம், மாற்றலாம், பகிரலாம். எல்லா இடங்களிலும் உள்ள உருவாக்குநர்களுக்கு MCP அறிவை எளிதில் அணுகக்கூடியதாக்கும் எங்கள் நோக்கத்திற்கு இது ஆதரவளிக்கிறது.
## 🤝 பங்களிப்பு வழிகாட்டுதல்கள்

இந்தத் திட்டம் பங்களிப்புகளையும் பரிந்துரைகளையும் வரவேற்கிறது. பெரும்பாலான பங்களிப்புகளுக்கு, நீங்கள்
பங்களிப்பாளர் உரிம ஒப்பந்தத்தை (CLA) ஏற்று, எங்களுக்கு வழங்குவதற்கான உரிமை உங்களிடம் இருப்பதையும், உண்மையில் அந்த உரிமையை வழங்குவதையும் உறுதிப்படுத்த வேண்டும்:
உங்கள் பங்களிப்பைப் பயன்படுத்தும் உரிமைகள். விவரங்களுக்கு, பார்வையிடவும் <https://cla.opensource.microsoft.com>.

நீங்கள் pull request சமர்ப்பிக்கும்போது, உங்களுக்கு வழங்க வேண்டிய தேவை உள்ளதா என்பதை CLA bot தானாகத் தீர்மானிக்கும்
CLA ஒன்றை, PR-ஐ அதற்கேற்பக் குறியிட்டு (எ.கா., நிலைச் சரிபார்ப்பு, கருத்து)விடும். நீங்கள் செய்ய வேண்டியது, bot வழங்கும் வழிமுறைகளைப் பின்பற்றுவதுதான்.
எங்கள் CLA-ஐப் பயன்படுத்தும் எல்லா களஞ்சியங்களிலும் இதை ஒருமுறை மட்டுமே செய்ய வேண்டியிருக்கும்.

இந்தத் திட்டம் ஏற்றுக்கொண்டுள்ளது [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/).
மேலும் தகவலுக்கு, பார்க்கவும் [Code of Conduct FAQ](https://opensource.microsoft.com/codeofconduct/faq/) அல்லது
தொடர்புகொள்ளவும் [opencode@microsoft.com](mailto:opencode@microsoft.com) கூடுதல் கேள்விகள் அல்லது கருத்துகள் ஏதேனும் இருந்தால்.

---

*உங்கள் MCP பயணத்தைத் தொடங்கத் தயாரா? இதிலிருந்து தொடங்குங்கள்: [தொகுதி 00 - MCP அறிமுகம்](./00-Introduction/README.md) பின்னர் Model Context Protocol மேம்பாட்டு உலகில் உங்கள் முதல் அடிகளை எடுத்து வையுங்கள்!*



## 🎒 பிற பாடநெறிகள்
எங்கள் குழு பிற பாடநெறிகளையும் உருவாக்குகிறது! இவற்றைப் பாருங்கள்:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![தொடக்கநிலையாளர்களுக்கான LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![தொடக்கநிலையாளர்களுக்கான LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![தொடக்கநிலையாளர்களுக்கான LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agents
[![தொடக்கநிலையாளர்களுக்கான AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![தொடக்கநிலையாளர்களுக்கான Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![தொடக்கநிலையாளர்களுக்கான MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![தொடக்கநிலையாளர்களுக்கான AI முகவர்கள்](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### உருவாக்கும் AI தொடர்
[![தொடக்கநிலையாளர்களுக்கான உருவாக்கும் AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![உருவாக்கும் AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![உருவாக்கும் AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![உருவாக்கும் AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### அடிப்படைக் கற்றல்
[![தொடக்கநிலையாளர்களுக்கான ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![தொடக்கநிலையாளர்களுக்கான தரவு அறிவியல்](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![தொடக்கநிலையாளர்களுக்கான AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![தொடக்கநிலையாளர்களுக்கான இணையப் பாதுகாப்பு](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![தொடக்கநிலையாளர்களுக்கான வலை மேம்பாடு](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![தொடக்கநிலையாளர்களுக்கான IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![தொடக்கநிலையாளர்களுக்கான XR மேம்பாடு](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot தொடர்
[![AI இணை நிரலாக்கத்திற்கான Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot for C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot சாகசம்](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->