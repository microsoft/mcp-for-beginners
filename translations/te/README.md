# ప్రారంభకుల కోసం మోడల్ కాంటెక్స్ట్ ప్రోటోకాల్ (MCP) ప్రారంభకుల కోసం

![ప్రారంభకుల కోసం-MCP](../../translated_images/te/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub సహకారులు](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub సమస్యలు](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub పుల్ రిక్వెస్ట్‌లు](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![పుల్ రిక్వెస్ట్‌లను స్వాగతిస్తున్నాం](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP అగ్ర జాబితా](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub వీక్షకులు](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub ఫోర్క్‌లు](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub స్టార్‌లు](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

ఈ ఓపెన్-సోర్స్ పాఠ్యక్రమం మోడల్ కాంటెక్స్ట్ ప్రోటోకాల్ ప్రాథమికాలను పరిచయం చేస్తుంది (MCP) .NETలో వాస్తవ ప్రపంచ, బహుభాషా ఉదాహరణల ద్వారా (C#), Java, TypeScript, JavaScript, Rust, Python భాషల్లో. ఇది డెవలపర్‌ల కోసం రూపొందించబడింది. మొదటి అభ్యర్థన-ఆధారిత సర్వర్ నుంచి డిస్కవరీ, ఆథరైజేషన్, పరీక్ష, డిప్లాయ్‌మెంట్, రూటింగ్, స్కేలింగ్ వరకు మాడ్యులర్, స్కేలబుల్, సురక్షిత AI వర్క్‌ఫ్లోలను నిర్మించడానికి అవసరమైన ఆచరణాత్మక పద్ధతులపై దృష్టి పెడుతుంది.

## మీరు నేర్చుకునేవి

- MCP హోస్ట్‌లు, క్లయింట్లు, సర్వర్లు, వాటి సామర్థ్యాలను వివరించండి.
- MCP యొక్క స్థితిలేని, అభ్యర్థన-ఆధారిత నమూనా ఎలా పనిచేస్తుందో వివరించండి: సెషన్‌ను ఏర్పాటు చేయాల్సిన అవసరం లేదు; సర్వర్లు తమను తాము `server/discover`తో వివరిస్తాయి, ప్రతి అభ్యర్థనలో దాని స్వంత మెటాడేటా ఉంటుంది.
- MCP సర్వర్‌ను నిర్మించి పరీక్షించండి; క్లయింట్‌ను కనెక్ట్ చేయండి.
- MCP అప్లికేషన్‌లకు భద్రతా పద్ధతులను వర్తింపజేయండి.
- ఆచరణాత్మక ప్రాజెక్టుల్లో MCPని ఉపయోగించి, అధునాతన నమూనాలను అన్వేషించండి.

## త్వరిత ప్రారంభం

మీకు ప్రాథమిక ప్రోగ్రామింగ్ పరిజ్ఞానం, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/), అలాగే [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/)అవసరం; ఇందులో npm కూడా ఉంటుంది.

1. రిపోజిటరీని క్లోన్ చేసి VS Codeలో తెరవండి:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   అనువాదాలు లేకుండా డౌన్‌లోడ్ చేయడానికి, ఇందులోని స్పార్స్-చెకౌట్ సూచనలను ఉపయోగించండి [బహుభాషా మద్దతు](#multi-language-support).
2. ఇన్‌స్టాల్ చేసి బిల్డ్ చేయండి [TypeScript మొదటి-సర్వర్ నమూనా](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. నమూనాలో వివరించిన విధంగా `npm run inspector` Patch చేసిన Inspector 2.18.0 విడుదలను ఉపయోగించండి, ఆధునిక ప్రోటోకాల్‌ను ఎంచుకుని, కనెక్ట్ చేసి, అమలు చేయండి `add` తో `1` మరియు `2`; ఫలితం ఇలా ఉండాలి `3`. ఈ [Inspector మార్గదర్శి](./03-GettingStarted/13-mcp-inspector/README.md) ఈ సాధనాన్ని, 2.17.0 భద్రతా సూచనను వివరిస్తుంది.

   మీ రిజిస్ట్రీలో Inspector ప్యాకేజీ అందుబాటులో లేకపోతే, ఈ [సోర్స్-బిల్డ్ సూచనలను](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)అనుసరించి, నమూనా డైరెక్టరీ నుంచి ఈ ఆదేశాన్ని అమలు చేయండి; నిర్మించిన CLI పాత్‌తో భర్తీ చేయండి: `<inspector-cli-path>` తో భర్తీ చేయండి:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. కొనసాగించండి [మొదటి-సర్వర్ పాఠంతో](./03-GettingStarted/01-first-server/README.md) మరియు [నేర్చుకునే ప్రయాణంతో](#your-learning-journey). మరో భాషను ఉపయోగించాలంటే, ఒక [కాలిక్యులేటర్ నమూనాను](#basic-mcp-calculator-samples)ఎంచుకోండి; ఉదాహరణకు [Python కాలిక్యులేటర్](./03-GettingStarted/samples/python/README.md).

## MCP సంచిక

ఈ పాఠ్యక్రమం లక్ష్యంగా పెట్టుకున్నది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP ప్రోటోకాల్ సంచికలకు తేదీలను ఉపయోగిస్తుంది; వివరాలకు చూడండి [స్పెసిఫికేషన్ సంచికల విధానం](https://modelcontextprotocol.io/specification/versioning) మరియు [MCPలో ఏమి మారింది](./01-CoreConcepts/mcp-2026-07-28.md) .

సంచిక `2026-07-28` తొలగిస్తుంది `initialize` హ్యాండ్‌షేక్‌ను, అలాగే `Mcp-Session-Id` ప్రోటోకాల్ సెషన్‌ను. సాధనాన్ని పిలిచే ముందు మీరు సెషన్‌ను ప్రారంభించరు: ప్రతి అభ్యర్థనలో ప్రోటోకాల్ సంచిక, క్లయింట్ సామర్థ్యాలు ఉంటాయి; సర్వర్ ఏమేమి మద్దతు ఇస్తుందో తెలుసుకోవడానికి క్లయింట్ ముందుగా `server/discover` ను పిలవగలదు. అప్లికేషన్‌లు తమ స్వంత స్థితిని ఇప్పటికీ నిర్వహించగలవు; ప్రోటోకాల్ ఆ స్థితిని కలిగి ఉండాలని మాత్రమే MCP తప్పనిసరి చేయదు. పాత ప్రవర్తనను ఉద్దేశపూర్వకంగా కొనసాగించే పాఠాలు దాన్ని లెగసీగా గుర్తిస్తాయి.

## ప్రస్తుత స్థితి

డిసెంబర్ 4, 2026 నాటికి, 00-12 మాడ్యూళ్లలోని పాఠాలు, మొదటి-పక్ష నమూనాలు MCPని లక్ష్యంగా చేసుకుంటాయి `2026-07-28`. పాఠాల్లో ప్రస్తావించిన బాహ్య సర్వర్లు, హోస్ట్‌లు, ప్రొవైడర్‌లు ఇతర సంచికలకు మద్దతు ఇవ్వవచ్చు.

- **ఆటోమేటెడ్ తనిఖీలు:** ఈ [నమూనా ధృవీకరణ వర్క్‌ఫ్లో](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([నిర్వచనం](../../.github/workflows/samples-ci.yml)) లో 60 జాబ్‌లను విజయవంతంగా పూర్తి చేసింది `main` కమిట్‌లో `7977ad14`; ఒక షరతులతో కూడిన జాబ్ దాటవేయబడింది. ఇందులో Rust, Java, JavaScript మరియు TypeScript, .NET, Python ఉన్నాయి. కొన్ని జాబ్‌లు అనేక నమూనాలను కవర్ చేసే భాగస్వామ్య పరీక్షా సూట్‌లు. తదుపరి మార్పులు వాటి స్వంత పుల్ రిక్వెస్ట్‌లలో ధృవీకరించబడతాయి.
- **ఈ తనిఖీలు నిరూపించనివి:** ఇవి ఆఫ్‌లైన్ బిల్డ్‌లు, పరీక్షలను నడుపుతాయి. పాఠాల్లోని ప్రతి కోడ్ స్నిపెట్‌ను ఇవి నడపవు; ప్రత్యక్ష మోడల్ లేదా క్లౌడ్ ప్రొవైడర్‌లు, సైన్-ఇన్ ప్రక్రియలు, గ్రాఫికల్ సాధనాలను కూడా పరీక్షించవు. మీ స్వంత ఖాతాలు లేదా వనరులు అవసరమైన దశల కోసం ప్రతి పాఠంలోని ముందస్తు అవసరాలను చూడండి.
- **వివరాలు, చరిత్ర:** ఈ [మార్పుల జాబితా](./changelog.md) పాఠ్యక్రమ మార్పులను తేదీ వారీగా చూపుతుంది. ఈ [పరిష్కార నివేదిక](./REMEDIATION_REPORT.md) ధృవీకరణ పరిధి, మిగిలిన లోపాలను నమోదు చేస్తుంది; ఈ [ఆడిట్ నివేదిక](./AUDIT_REPORT.md) డిసెంబర్ 2 నాటి చారిత్రక ప్రాథమిక స్థితిని చూపుతుంది.
- **అనువాదాలు:** ఆంగ్ల ఫైళ్లను మాత్రమే చేతితో నవీకరిస్తారు. అనువదించిన ప్రతులు స్వయంచాలకంగా రూపొందించబడతాయి; ఇటీవలి ఆంగ్ల మార్పులకంటే వెనుకబడి ఉండవచ్చు.

## మీ అభ్యాస ప్రయాణం

ఈ దశలను క్రమంగా అనుసరించండి లేదా అంశాన్ని ఎంచుకోవడానికి పాఠ్యక్రమ పట్టికను ఉపయోగించండి.

1. **అర్థం చేసుకోండి:** దీనితో ప్రారంభించండి [పరిచయం](./00-Introduction/README.md) మరియు [ప్రధాన భావనలు](./01-CoreConcepts/README.md).
2. **నిర్మించండి:** సృష్టించండి [మొదటి సర్వర్](./03-GettingStarted/01-first-server/README.md), [క్లయింట్](./03-GettingStarted/02-client/README.md), మరియు [LLM క్లయింట్](./03-GettingStarted/03-llm-client/README.md). ఆపై అన్వేషించండి [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [స్ట్రీమబుల్ HTTP](./03-GettingStarted/06-http-streaming/README.md), అలాగే [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). ఐచ్ఛికంగా ప్రయత్నించండి [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) మరియు ఇతర [MCP హోస్ట్‌లు](./03-GettingStarted/12-mcp-hosts/README.md).
3. **సురక్షితం చేయండి:** అధ్యయనం చేయండి [భద్రత](./02-Security/README.md), [సాధారణ ఆథ్](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md), మరియు [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **అన్వయించండి:** అన్వేషించండి [పరీక్ష](./03-GettingStarted/08-testing/README.md), [డిప్లాయ్‌మెంట్](./03-GettingStarted/09-deployment/README.md), [ఆచరణాత్మక అమలు](./04-PracticalImplementation/README.md), [ఉత్తమ పద్ధతులు](./08-BestPractices/README.md), మరియు [కేస్ స్టడీలు](./09-CaseStudy/README.md).
5. **మరింత ముందుకు వెళ్లండి:** మిగిలిన వాటిలో ఎంచుకోండి [అధునాతన అంశాలు](./05-AdvancedTopics/README.md), [సముదాయ సహకారాలు](./06-CommunityContributions/README.md), [ప్రారంభ స్వీకరణ పాఠాలు](./07-LessonsfromEarlyAdoption/README.md), [వర్క్‌షాప్](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [డేటాబేస్ ల్యాబ్‌లు](./11-MCPServerHandsOnLabs/README.md), మరియు [సాధనాలు](./12-tooling/README.md). ఐచ్ఛికంగా అన్వేషించండి [అధునాతన సర్వర్ వినియోగం](./03-GettingStarted/10-advanced/README.md), [MRTR ఎలిసిటేషన్](./05-AdvancedTopics/mcp-protocol-features/README.md), మరియు [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## పూర్తి పాఠ్యక్రమం

సమయాలు సుమారు ప్రణాళిక అంచనాలు మాత్రమే; కొలిచిన వ్యవధులు కావు. సెటప్, డౌన్‌లోడ్‌లు, క్లౌడ్ ప్రొవిజనింగ్ వీటిలో లెక్కించబడవు. సూచికలు నావిగేషన్ కోసం మాత్రమే; అదనపు సమయబద్ధ పాఠాలు కావు. **ప్రారంభ స్థాయి** కు MCP అనుభవం లేదని భావించబడుతుంది; **మధ్యంతర స్థాయి** స్థానిక సాధనాన్ని నిర్మించగలరని భావించబడుతుంది; **అధునాతన స్థాయి** దాన్ని సురక్షితం చేసి పరీక్షించగలరని భావించబడుతుంది. లింక్ చేసిన ప్రతి పాఠంలో దాని స్వంత ముందస్తు అవసరాలు ఉంటాయి.

| మాడ్యూల్ | అంశం | వివరణ | లింక్ | స్థాయి | అంచనా సమయం |
|--------|-------|-------------|------|-------|----------------|
| 00 | MCP పరిచయం | మోడల్ కాంటెక్స్ట్ ప్రోటోకాల్, AI పైప్‌లైన్‌లలో దాని ప్రాముఖ్యతపై అవలోకనం | [మరింత చదవండి](./00-Introduction/README.md) | ప్రారంభ స్థాయి | 20–40 నిమిషాలు |
| 0.1 | MCP పదకోశం | హోస్ట్‌లు, క్లయింట్లు, సర్వర్లు, డిస్కవరీ, ఆథరైజేషన్, ఇతర ప్రధాన పదాలకు సరళమైన నిర్వచనాలు | [పదకోశం](./00-Introduction/glossary.md) | ప్రారంభ స్థాయి | సూచన |
| 01 | ప్రధాన భావనల వివరణ | MCP ప్రధాన భావనలను లోతుగా అన్వేషించడం | [మరింత చదవండి](./01-CoreConcepts/README.md) | ప్రారంభ స్థాయి | 20–40 నిమిషాలు |
| 1.1 | MCPలో ఏమి మారింది (2026-07-28) | ప్రస్తుత స్పెసిఫికేషన్‌లో స్థితిలేని ప్రోటోకాల్, Extensions ఫ్రేమ్‌వర్క్, ఫీచర్ల నిలిపివేతలు | [మార్గదర్శి](./01-CoreConcepts/mcp-2026-07-28.md) | ప్రారంభ స్థాయి | 20–40 నిమిషాలు |
| 02 | MCPలో భద్రత | భద్రతా ముప్పులు, ఉత్తమ పద్ధతులు; ఎంటర్‌ప్రైజ్ చెక్‌లిస్ట్‌లు ఐచ్ఛికం | [మరింత చదవండి](./02-Security/README.md) | ప్రారంభ స్థాయి | 20–40 నిమిషాలు |
| 2.1 | CIMD మరియు DCR ఆథరైజేషన్ | రక్షిత MCP సర్వర్‌ను ఉపయోగించి, ప్రాధాన్యమున్న CIMD నమోదు విధానాన్ని నిలిపివేసిన DCR ఫాల్‌బ్యాక్‌తో పోల్చండి | [నమూనా](./02-Security/samples/cimd-dcr-auth/README.md) | అధునాతన | 60–120 నిమిషాలు |
| 03 | MCPతో ప్రారంభించడం | పరిసరాల సెటప్, ప్రాథమిక సర్వర్లు/క్లయింట్లు, ఇంటిగ్రేషన్ | [మరింత చదవండి](./03-GettingStarted/README.md) | ప్రారంభ స్థాయి | నావిగేషన్ |
| 3.1 | మొదటి సర్వర్ | మీ మొదటి MCP సర్వర్‌ను సృష్టించండి | [మార్గదర్శి](./03-GettingStarted/01-first-server/README.md) | ప్రారంభ స్థాయి | 45–90 నిమిషాలు |
| 3.2 | మొదటి క్లయింట్ | ప్రాథమిక MCP క్లయింట్‌ను అభివృద్ధి చేయండి | [మార్గదర్శి](./03-GettingStarted/02-client/README.md) | ప్రారంభ స్థాయి | 45–90 నిమిషాలు |
| 3.3 | LLMతో క్లయింట్ | పెద్ద భాషా మోడళ్లను అనుసంధానించండి | [మార్గదర్శి](./03-GettingStarted/03-llm-client/README.md) | ప్రారంభ స్థాయి | 45–90 నిమిషాలు |
| 3.4 | VS Code ఇంటిగ్రేషన్ | VS Codeలో MCP సర్వర్‌లను ఉపయోగించండి | [మార్గదర్శి](./03-GettingStarted/04-vscode/README.md) | ప్రారంభ స్థాయి | 45–90 నిమిషాలు |
| 3.5 | stdio సర్వర్ | stdio ట్రాన్స్‌పోర్ట్‌ను ఉపయోగించి సర్వర్‌లను సృష్టించండి | [మార్గదర్శి](./03-GettingStarted/05-stdio-server/README.md) | ప్రారంభ స్థాయి | 45–90 నిమిషాలు |
| 3.6 | HTTP స్ట్రీమింగ్ | MCPలో HTTP స్ట్రీమింగ్‌ను అమలు చేయండి | [మార్గదర్శి](./03-GettingStarted/06-http-streaming/README.md) | ప్రారంభ స్థాయి | 45–90 నిమిషాలు |
| 3.7 | Microsoft Foundry Toolkit | MCPతో Microsoft Foundry Toolkitను ఉపయోగించండి | [మార్గదర్శి](./03-GettingStarted/07-aitk/README.md) | ప్రారంభ స్థాయి | 45–90 నిమిషాలు |
| 3.8 | పరీక్ష | మీ MCP సర్వర్ అమలును పరీక్షించండి | [మార్గదర్శి](./03-GettingStarted/08-testing/README.md) | మధ్యంతర | 45–90 నిమిషాలు |
| 3.9 | డిప్లాయ్‌మెంట్ | MCP సర్వర్‌లను ప్రొడక్షన్‌కు డిప్లాయ్ చేయండి | [మార్గదర్శి](./03-GettingStarted/09-deployment/README.md) | మధ్యంతర | 60–120 నిమిషాలు |
| 3.10 | అధునాతన సర్వర్ వినియోగం | అధునాతన ఫీచర్‌లను ఉపయోగించడానికి, ఆర్కిటెక్చర్‌ను మెరుగుపరచడానికి అధునాతన సర్వర్‌లను ఉపయోగించండి | [మార్గదర్శి](./03-GettingStarted/10-advanced/README.md) | అధునాతన | 60–120 నిమిషాలు |
| 3.11 | సాధారణ ఆథ్ | మొదటి నుంచే ఆథ్, RBAC గురించి బోధించే అధ్యాయం | [మార్గదర్శి](./03-GettingStarted/11-simple-auth/README.md) | మధ్యంతర | 60–120 నిమిషాలు |
| 3.12 | MCP హోస్ట్‌లు | Claude Desktop, Cursor, Cline, ఇతర MCP హోస్ట్‌లను కాన్ఫిగర్ చేయండి | [మార్గదర్శి](./03-GettingStarted/12-mcp-hosts/README.md) | ప్రారంభ స్థాయి | 45–90 నిమిషాలు |
| 3.13 | MCP Inspector | Inspector సాధనంతో MCP సర్వర్‌లను డీబగ్ చేసి పరీక్షించండి | [మార్గదర్శి](./03-GettingStarted/13-mcp-inspector/README.md) | ప్రారంభ స్థాయి | 30–45 నిమిషాలు |
| 3.14 | వినియోగదారుని లేదా మోడల్‌ను అడగండి (తరలించబడింది) | పాత బుక్‌మార్క్‌ల కోసం ఉంచబడింది: 3.18లో వినియోగదారుని అడగండి; 5.6 లేదా 3.3లో మోడల్‌ను అడగండి | [ఇప్పుడు ఎక్కడికి వెళ్లాలి](./03-GettingStarted/14-sampling/README.md) | సూచన | 5 నిమిషాలు |
| 3.15 | MCP Apps | MCP Appsను నిర్మించండి | [మార్గదర్శి](./03-GettingStarted/15-mcp-apps/README.md) | అధునాతన | 60–120 నిమిషాలు |
| 3.16 | Foundry Toolbox అంటే ఏమిటి? | **ఐచ్ఛికం – క్లౌడ్ అవసరం.** MCP Inspector, Pythonతో Microsoft Foundry toolboxలోని సాధనాలను జాబితా చేయండి; Azure అవసరం (చెల్లింపు వనరులు) | [మార్గదర్శి](./03-GettingStarted/16-foundry-toolbox/README.md) | మధ్యంతర | 30–45 నిమిషాలు |
| 3.17 | స్థితిలేని అభ్యర్థనలు మరియు స్పష్టమైన హ్యాండిల్స్ | డిస్కవరీ, మెటాడేటా, కాలర్‌కు కట్టుబడిన బాస్కెట్లు, రౌండ్-రాబిన్ రూటింగ్ వెనుక రెండు ప్రతిరూపాలు; Python, TypeScript, C#, అలాగే కోర్ ఎక్స్ఛేంజ్‌కు Java మరియు Rust పోర్ట్‌లు | [మార్గదర్శిని](./03-GettingStarted/17-stateless-core/README.md) | మధ్యస్థ | 45–60 నిమిషాలు |
| 3.18 | బహుళ రౌండ్-ట్రిప్‌లతో వినియోగదారు ఇన్‌పుట్ | ఎలిసిటేషన్, స్పష్టమైన సమ్మతి, రక్షిత కొనసాగింపు స్థితి, సురక్షిత రీట్రైలు; URL మోడ్ బ్రౌజర్‌లో అడుగుతుంది, ఆధారాలను బయటపెట్టదు; Python, TypeScript, C#, అలాగే Java URL-మోడ్ సమానత్వ క్లయింట్ | [మార్గదర్శిని](./03-GettingStarted/18-multi-round-trip/README.md) | మధ్యస్థ | 45–60 నిమిషాలు |
| 3.19 | సబ్‌స్క్రిప్షన్‌లు మరియు మార్పు ఈవెంట్‌లు | మార్పులను వినండి, అంగీకరించండి, ఫిల్టర్ చేయండి, స్ట్రీమ్ పడిపోయిన తర్వాత మళ్లీ వినండి, ఆపరేషన్ కీతో రీట్రైలను డూప్లికేట్ కాకుండా చేయండి; Python | [మార్గదర్శిని](./03-GettingStarted/19-subscriptions/README.md) | మధ్యస్థ | 30–45 నిమిషాలు |
| 3.20 | నవంబర్ పీర్‌కు మైగ్రేట్ చేయండి | పాత, కొత్త పీర్‌లను పరిశీలించండి; అనుమతించినప్పుడే ఫాల్‌బ్యాక్ చేయండి, అధీకరణ లోపం వచ్చినప్పుడు ఎప్పుడూ కాదు; ఏ రివిజన్ అమలైందో వైర్ ట్రేస్‌తో నిరూపించండి; Python ల్యాబ్‌తో పాటు Python, TypeScript, C కోసం మైగ్రేషన్ కార్డ్‌లు#, Java మరియు Rust | [మార్గదర్శిని](./03-GettingStarted/20-migrate-legacy-peer/README.md) | ఉన్నత | 60–75 నిమిషాలు |
| 04 | ప్రాక్టికల్ అమలు | SDKలు, డీబగ్గింగ్, పరీక్షలు, తిరిగి ఉపయోగించగల ప్రాంప్ట్ టెంప్లేట్‌లు | [మరింత చదవండి](./04-PracticalImplementation/README.md) | మధ్యస్థ | 60–120 నిమిషాలు |
| 4.1 | పేజినేషన్ | కర్సర్ ఆధారిత పేజినేషన్‌తో పెద్ద ఫలిత సమూహాలను నిర్వహించండి | [మార్గదర్శిని](./04-PracticalImplementation/pagination/README.md) | మధ్యస్థ | 45–90 నిమిషాలు |
| 4.2 | క్యాషింగ్ | టెనెంట్ డేటాను పంచుకోకుండా కేటలాగ్‌ను క్యాష్ చేయండి: `ttlMs`, `cacheScope`, ప్రతి అధీకరణ సందర్భానికి ప్రైవేట్ క్యాష్‌లు, మార్పు వచ్చినప్పుడు చెల్లుబాటు రద్దు | [మార్గదర్శిని](./04-PracticalImplementation/caching/README.md) | మధ్యస్థ | 30–45 నిమిషాలు |
| 05 | MCPలో అధునాతన అంశాలు | బహుళ-మాధ్యమ AI, స్కేలింగ్, ఎంటర్‌ప్రైజ్ వినియోగం | [మరింత చదవండి](./05-AdvancedTopics/README.md) | ఉన్నత | నావిగేషన్ |
| 5.1 | Azure ఇంటిగ్రేషన్ | Azureతో MCP ఇంటిగ్రేషన్ | [మార్గదర్శిని](./05-AdvancedTopics/mcp-integration/README.md) | ఉన్నత | 60–120 నిమిషాలు |
| 5.2 | బహుళ-మాధ్యమ సామర్థ్యం | బహుళ మాధ్యమాలతో పని చేయడం | [మార్గదర్శిని](./05-AdvancedTopics/mcp-multi-modality/README.md) | ఉన్నత | 60–120 నిమిషాలు |
| 5.3 | OAuth2 డెమో | OAuth2 అధీకరణను అమలు చేయండి | [మార్గదర్శిని](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | మధ్యస్థ | 60–120 నిమిషాలు |
| 5.4 | స్పష్టమైన సందర్భం | ఆర్గ్యుమెంట్‌లు, రిసోర్స్ URIలు, సర్వర్ రూపొందించిన హ్యాండిల్స్ ఉపయోగించండి; MCPలో పాత Roots నిలిపివేయబడుతున్నాయి `2026-07-28` | [మార్గదర్శిని](./05-AdvancedTopics/mcp-root-contexts/README.md) | ఉన్నత | 60–120 నిమిషాలు |
| 5.5 | రూటింగ్ | MCP రూటింగ్ వ్యూహాలు | [మార్గదర్శిని](./05-AdvancedTopics/mcp-routing/README.md) | ఉన్నత | 60–120 నిమిషాలు |
| 5.6 | మోడల్‌ను నేరుగా కాల్ చేయండి | ఖర్చు పరిమితులు, ప్రత్యేక సమ్మతితో మోడల్ ప్రొవైడర్ ద్వారా నేరుగా రూపొందించండి; MCPలో పాత Sampling నిలిపివేయబడుతోంది `2026-07-28` | [మార్గదర్శిని](./05-AdvancedTopics/mcp-sampling/README.md) | ఉన్నత | 60–120 నిమిషాలు |
| 5.7 | స్కేలింగ్ | MCP అమలులను స్కేల్ చేయండి | [మార్గదర్శిని](./05-AdvancedTopics/mcp-scaling/README.md) | ఉన్నత | 60–120 నిమిషాలు |
| 5.8 | భద్రత | అధునాతన భద్రతా అంశాలు | [మార్గదర్శిని](./05-AdvancedTopics/mcp-security/README.md) | ఉన్నత | 60–120 నిమిషాలు |
| 5.9 | వెబ్ శోధన | వెబ్ శోధన సామర్థ్యాలను అమలు చేయండి | [మార్గదర్శిని](./05-AdvancedTopics/web-search-mcp/README.md) | ఉన్నత | 60–120 నిమిషాలు |
| 5.10 | రియల్‌టైమ్ స్ట్రీమింగ్ | రియల్‌టైమ్ స్ట్రీమింగ్ కార్యాచరణను రూపొందించండి | [మార్గదర్శిని](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | ఉన్నత | 60–120 నిమిషాలు |
| 5.11 | రియల్‌టైమ్ శోధన | రియల్‌టైమ్ శోధనను అమలు చేయండి | [మార్గదర్శిని](./05-AdvancedTopics/mcp-realtimesearch/README.md) | ఉన్నత | 60–120 నిమిషాలు |
| 5.12 | Entra ID అధీకరణ | Microsoft Entra IDతో అధీకరణ | [మార్గదర్శిని](./05-AdvancedTopics/mcp-security-entra/README.md) | మధ్యస్థ | 60–120 నిమిషాలు |
| 5.13 | Foundry ఇంటిగ్రేషన్ | Microsoft Foundryతో ఇంటిగ్రేట్ చేయండి | [మార్గదర్శిని](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | ఉన్నత | 60–120 నిమిషాలు |
| 5.14 | సందర్భ ఇంజినీరింగ్ | సమర్థవంతమైన సందర్భ ఇంజినీరింగ్ పద్ధతులు | [మార్గదర్శిని](./05-AdvancedTopics/mcp-contextengineering/README.md) | ఉన్నత | 60–120 నిమిషాలు |
| 5.15 | MCP కస్టమ్ ట్రాన్స్‌పోర్ట్ | కస్టమ్ ట్రాన్స్‌పోర్ట్ అమలులు | [మార్గదర్శిని](./05-AdvancedTopics/mcp-transport/README.md) | ఉన్నత | 60–120 నిమిషాలు |
| 5.16 | ప్రోటోకాల్ ఫీచర్‌లు | ప్రోగ్రెస్ నోటిఫికేషన్‌లు, రద్దు, రిసోర్స్ టెంప్లేట్‌లు | [మార్గదర్శిని](./05-AdvancedTopics/mcp-protocol-features/README.md) | ఉన్నత | 60–120 నిమిషాలు |
| 5.17 | విరోధాత్మక బహుళ-ఏజెంట్ తర్కం | భాగస్వామ్య MCP సాధనాలను ఉపయోగించి రెండు ఏజెంట్‌లు వ్యతిరేక పక్షాలను వాదిస్తాయి; జడ్జి ఏజెంట్ వాటిని మూల్యాంకనం చేస్తుంది | [మార్గదర్శిని](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | ఉన్నత | 60–120 నిమిషాలు |
| 5.18 | Foundry Toolboxతో హోస్ట్ చేసిన ఏజెంట్ | **ఐచ్ఛికం – క్లౌడ్ అవసరం.** Foundry toolboxను ఉపయోగించే Python లేదా .NET హోస్ట్ చేసిన ఏజెంట్; కాలర్ వైపు ఆమోద తనిఖీ, వెర్షన్ పిన్ చేయడం, టూల్ శోధనతో; Azure అవసరం (చెల్లింపు వనరులు) | [మార్గదర్శిని](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | ఉన్నత | 60–90 నిమిషాలు |
| 5.19 | బీటా ఎక్స్‌టెన్షన్‌లు | **ఐచ్ఛికం.** జీవితచక్ర దశల ఆధారంగా Skills, Server Cards, Events‌ను పోల్చండి; స్థానిక poll-mode Events ఫిక్చర్‌ను అమలు చేయండి | [మార్గదర్శిని](./05-AdvancedTopics/mcp-beta-extensions/README.md) | ఉన్నత | 45–60 నిమిషాలు |
| 5.20 | Tasks ఎక్స్‌టెన్షన్ | హామీ కాదు, ఒక టాస్క్‌ను తిరిగి ఇవ్వండి: ఎంపిక చేసుకోండి, పోలింగ్ చేయండి, ఇన్‌పుట్ ఇవ్వండి, రద్దు చేయండి, పునఃప్రారంభం తర్వాత కొనసాగించండి (బీటా ఎక్స్‌టెన్షన్); Python, C# | [మార్గదర్శిని](./05-AdvancedTopics/mcp-tasks/README.md) | ఉన్నత | 60–75 నిమిషాలు |
| 5.21 | గేట్‌వే పాలసీ | గేట్‌వే నిజంగా ఫార్వర్డ్ చేసే అభ్యర్థనకు అధీకరణ ఇవ్వండి: రూటింగ్ మరియు `Mcp-Param-*` హెడర్‌లను బాడీతో సరిపోల్చి తనిఖీ చేయండి, టోకెన్ ఆధారంగా అధీకరణ ఇవ్వండి, స్కోప్‌లను ఉన్నత స్థాయికి తీసుకెళ్లండి, W3C ట్రేస్ సందర్భాన్ని ముందుకు పంపండి, పోయిన రైటులను సురక్షితంగా మళ్లీ ప్రయత్నించండి; Python, TypeScript; ఐచ్ఛిక APIM పాలసీ | [మార్గదర్శిని](./05-AdvancedTopics/mcp-gateway-policy/README.md) | ఉన్నత | 75–90 నిమిషాలు |
| 5.22 | ఎంటర్‌ప్రైజ్ అధీకరణ (ఐచ్ఛికం) | ఈ టోకెన్‌ను ఎవరు జారీ చేశారు, ఇది ఎవరి కోసం? వినియోగదారు ప్రతినిధీకరణను, క్లయింట్ ఆధారాలను పోల్చండి (M2M) మరియు Enterprise-Managed Authorization ID-JAG మార్పిడిని జారీదారు, ఆడియన్స్ ఆధారంగా పోల్చండి; స్థానిక జారీదారులనే ఉపయోగించండి; Python, TypeScript | [మార్గదర్శిని](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | ఉన్నత | 60–90 నిమిషాలు |
| 06 | కమ్యూనిటీ సహకారాలు | MCP పర్యావరణ వ్యవస్థకు ఎలా సహకరించాలి | [మార్గదర్శిని](./06-CommunityContributions/README.md) | మధ్యస్థ | 20–40 నిమిషాలు |
| 6.1 | డిస్కవరీ అంటే నమ్మకం కాదు | రిజిస్ట్రీ జాబితాను ధృవీకరించండి, టూల్ నిర్వచనాలను పిన్ చేయండి, డిస్కవరీని అనుమతుల నుంచి వేరుగా ఉంచండి | [మార్గదర్శిని](./06-CommunityContributions/discover-vs-trust/README.md) | మధ్యస్థ | 45–60 నిమిషాలు |
| 07 | ప్రారంభ స్వీకరణ నుంచి అంతర్దృష్టులు | వాస్తవ ప్రపంచ అమలు కథనాలు | [మార్గదర్శిని](./07-LessonsfromEarlyAdoption/README.md) | మధ్యస్థ | 20–40 నిమిషాలు |
| 7.1 | Microsoft MCP సర్వర్‌లు | Microsoft MCP సర్వర్ ఉదాహరణలను అన్వేషించండి | [మార్గదర్శిని](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | మధ్యస్థ | 20–40 నిమిషాలు |
| 08 | MCP ఉత్తమ పద్ధతులు | పనితీరు, లోప సహనం, స్థైర్యం | [మార్గదర్శిని](./08-BestPractices/README.md) | మధ్యస్థ | 20–40 నిమిషాలు |
| 8.1 | విశ్వసనీయత సైడ్‌కార్‌లు | విశ్వసనీయత నమూనాలను అన్వేషించండి | [మార్గదర్శిని](./08-BestPractices/reliability-sidecars/README.md) | మధ్యస్థ | 60–120 నిమిషాలు |
| 8.2 | టూల్ రూపకల్పన | మోడల్ ఎంచుకోగలిగేలా, క్లయింట్ నమ్మగలిగేలా టూల్‌లను రూపొందించండి: నిర్మిత ఫలితాలు, స్కీమా పరిమితులు, పిన్ చేసిన నిర్వచనాలు | [మార్గదర్శిని](./08-BestPractices/tool-design/README.md) | మధ్యస్థ | 60–90 నిమిషాలు |
| 09 | MCP కేస్ స్టడీలు | ప్రాక్టికల్ అమలు ఉదాహరణలు | [మార్గదర్శిని](./09-CaseStudy/README.md) | మధ్యస్థ | 20–40 నిమిషాలు |
| 9.1 | డాక్యుమెంటేషన్ MCP కేస్ స్టడీ | డాక్యుమెంటేషన్ సర్వర్ సందర్భాన్ని అన్వేషించండి | [మార్గదర్శిని](./09-CaseStudy/docs-mcp/README.md) | మధ్యస్థ | 45–90 నిమిషాలు |
| 10 | ప్రయోగాత్మక వర్క్‌షాప్ | Microsoft Foundry Toolkitతో MCP సర్వర్‌ను రూపొందించడం | [వర్క్‌షాప్](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | మధ్యస్థ | నావిగేషన్ |
| 10.1 | మోడల్‌లు మరియు ఏజెంట్‌లు | మోడల్‌లు మరియు ఏజెంట్‌లను అన్వేషించండి | [ల్యాబ్ 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | మధ్యస్థ | 45–90 నిమిషాలు |
| 10.2 | బ్రౌజర్ ఏజెంట్ | బ్రౌజర్ ఏజెంట్‌ను కనెక్ట్ చేయండి | [ల్యాబ్ 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | మధ్యస్థ | 45–90 నిమిషాలు |
| 10.3 | వాతావరణ సర్వర్ | వాతావరణ సర్వర్‌ను రూపొందించండి | [ల్యాబ్ 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | మధ్యస్థ | 45–90 నిమిషాలు |
| 10.4 | అభివృద్ధి వర్క్‌ఫ్లో | Git మరియు ఎడిటర్ వర్క్‌ఫ్లోను ఆటోమేట్ చేయండి | [ల్యాబ్ 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | మధ్యస్థ | 45–90 నిమిషాలు |
| 11 | MCP సర్వర్ డేటాబేస్ ఇంటిగ్రేషన్ | PostgreSQL ఇంటిగ్రేషన్ కోసం 13 ల్యాబ్‌ల సమగ్ర ప్రయోగాత్మక అభ్యాస మార్గం | [ల్యాబ్‌లు](./11-MCPServerHandsOnLabs/README.md) | ఉన్నత | నావిగేషన్ |
| 11.1 | పరిచయం | డేటాబేస్ ఇంటిగ్రేషన్‌తో MCP అవలోకనం మరియు రిటైల్ అనలిటిక్స్ వినియోగ సందర్భం | [ల్యాబ్ 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | ఉన్నత | ఒక్కొక్కటి 45–90 నిమిషాలు |
| 11.2 | కోర్ ఆర్కిటెక్చర్ | MCP సర్వర్ ఆర్కిటెక్చర్, డేటాబేస్ లేయర్‌లు, భద్రతా నమూనాలను అర్థం చేసుకోవడం | [ల్యాబ్ 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | ఉన్నత | ఒక్కొక్కటి 45–90 నిమిషాలు |
| 11.3 | భద్రత మరియు బహుళ-టెనెన్సీ | Row Level Security, అధీకరణ, బహుళ-టెనెంట్ డేటా యాక్సెస్ | [ల్యాబ్ 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | ఉన్నత | ఒక్కొక్కటి 45–90 నిమిషాలు |
| 11.4 | పరిసరాల సెటప్ | అభివృద్ధి పరిసరం, Docker, Azure వనరులను సెటప్ చేయడం | [ల్యాబ్ 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | ఉన్నత | ఒక్కొక్కటి 45–90 నిమిషాలు |
| 11.5 | డేటాబేస్ రూపకల్పన | PostgreSQL సెటప్, రిటైల్ స్కీమా రూపకల్పన, నమూనా డేటా | [ల్యాబ్ 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | ఉన్నత | ఒక్కొక్కటి 45–90 నిమిషాలు |
| 11.6 | MCP సర్వర్ అమలు | డేటాబేస్ ఇంటిగ్రేషన్‌తో సర్వర్‌ను రూపొందించడం | [ల్యాబ్ 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | ఉన్నత | ఒక్కొక్కటి 45–90 నిమిషాలు |
| 11.7 | టూల్ అభివృద్ధి | డేటాబేస్ క్వెరీ టూల్‌లు, స్కీమా ఇంట్రోస్పెక్షన్‌ను సృష్టించడం | [ల్యాబ్ 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | ఉన్నత | ఒక్కొక్కటి 45–90 నిమిషాలు |
| 11.8 | సెమాంటిక్ శోధన | Azure OpenAI మరియు pgvectorతో వెక్టర్ ఎంబెడ్డింగ్‌లను అమలు చేయడం | [ల్యాబ్ 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | ఉన్నత | ఒక్కొక్కటి 45–90 నిమిషాలు |
| 11.9 | పరీక్షలు మరియు డీబగ్గింగ్ | పరీక్షా వ్యూహాలు, డీబగ్గింగ్ టూల్‌లు, ధృవీకరణ విధానాలు | [ల్యాబ్ 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | ఉన్నత | ఒక్కొక్కటి 45–90 నిమిషాలు |
| 11.10 | VS Code ఇంటిగ్రేషన్ | VS Code MCP ఇంటిగ్రేషన్, AI Chat వినియోగాన్ని కాన్ఫిగర్ చేయడం | [ల్యాబ్ 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | ఉన్నత | ఒక్కొక్కటి 45–90 నిమిషాలు |
| 11.11 | డిప్లాయ్‌మెంట్ వ్యూహాలు | Docker డిప్లాయ్‌మెంట్, Azure Container Apps, స్కేలింగ్ అంశాలు | [ల్యాబ్ 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | ఉన్నత | ఒక్కొక్కటి 45–90 నిమిషాలు |
| 11.11a | రెండు వాస్తవ ప్రతిరూపాలు | **ఐచ్ఛికం.** భాగస్వామ్య స్టోర్‌తో రెండు ప్రతిరూప ప్రాసెస్‌లపై ఒకే కాల్‌ను అమలు చేయండి, ఒకదాన్ని రీసైకిల్ చేయండి, సురక్షితంగా మళ్లీ ప్రయత్నించండి, ట్రేస్‌లను పరస్పరం అనుసంధానించండి; ఐచ్ఛిక బడ్జెట్-పరిమిత Azure టెంప్లేట్ | [మార్గదర్శిని](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | ఉన్నత | 45–60 నిమిషాలు |
| 11.12 | మానిటరింగ్ | Application Insights, లాగింగ్, పనితీరు పర్యవేక్షణ | [ల్యాబ్ 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | ఉన్నత | ఒక్కొక్కటి 45–90 నిమిషాలు |
| 11.13 | ఉత్తమ పద్ధతులు | పనితీరు ఆప్టిమైజేషన్, భద్రత బలోపేతం, ప్రొడక్షన్ చిట్కాలు | [ల్యాబ్ 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | ఉన్నత | ఒక్కొక్కటి 45–90 నిమిషాలు |
| 12 | టూలింగ్ | MCP సర్వర్‌లను హోస్ట్ అప్లికేషన్‌లకు కనెక్ట్ చేయండి | [మార్గదర్శిని](./12-tooling/README.md) | మధ్యస్థ | 20–40 నిమిషాలు |
| 12.1 | Copilot యాప్ | Copilot యాప్‌లో MCP సర్వర్‌లను ఉపయోగించండి | [మార్గదర్శిని](./12-tooling/01-copilot-app/README.md) | మధ్యస్థ | 45–90 నిమిషాలు |

## నమూనా కోడ్ ప్రాజెక్ట్‌లు

ప్రారంభించడానికి ఒక కాలిక్యులేటర్ నమూనాను ఎంచుకుని, ఆపై ప్రాక్టికల్ అమలులను అన్వేషించండి.

### ప్రాథమిక MCP కాలిక్యులేటర్ నమూనాలు

| భాష | వివరణ | లింక్ |
|----------|-------------|------|
| C# | MCP సర్వర్ ఉదాహరణ | [కోడ్‌ను చూడండి](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP కాలిక్యులేటర్ | [కోడ్‌ను చూడండి](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP డెమో | [కోడ్‌ను వీక్షించండి](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP సర్వర్ | [కోడ్‌ను వీక్షించండి](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP ఉదాహరణ | [కోడ్‌ను వీక్షించండి](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP ఉదాహరణ | [కోడ్‌ను వీక్షించండి](./03-GettingStarted/samples/rust/README.md) |

### అధునాతన MCP అమలులు

| భాష | వివరణ | లింక్ |
|----------|-------------|------|
| C# | అధునాతన నమూనా | [కోడ్‌ను వీక్షించండి](./04-PracticalImplementation/samples/csharp/README.md) |
| Java with Spring | కంటైనర్ యాప్ ఉదాహరణ | [కోడ్‌ను వీక్షించండి](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | అధునాతన నమూనా | [కోడ్‌ను వీక్షించండి](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | సంక్లిష్ట అమలు | [కోడ్‌ను వీక్షించండి](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | కంటైనర్ నమూనా | [కోడ్‌ను వీక్షించండి](./04-PracticalImplementation/samples/typescript/README.md) |

## అవసరమైన నేపథ్య పరిజ్ఞానం

MCP అనేది ఒక ప్రోటోకాల్: సమాచారాన్ని మార్పిడి చేసుకోవడానికి ఉపయోగించే ఉమ్మడి నియమాల సమితి. ఒక MCP **హోస్ట్** అనేది మోడల్‌తో జరిగే పరస్పర చర్యలను నిర్వహించి, అది అనుసంధానమయ్యే ప్రతి MCP **క్లయింట్‌** ను సృష్టించే అప్లికేషన్. ప్రతి క్లయింట్ ఖచ్చితంగా ఒక MCP **సర్వర్‌** తో మాత్రమే కమ్యూనికేట్ చేస్తుంది. సర్వర్లు టూల్స్, వనరులు, ప్రాంప్ట్‌లు వంటి సామర్థ్యాలను అందిస్తాయి. మోడల్ స్వయంగా MCP క్లయింట్ కాదు.

## సహాయం మరియు వనరులు

- దృశ్యరూప మ్యాప్ మరియు సూచించిన అభ్యాస మార్గాల కోసం [అభ్యాస మార్గదర్శిని](./study_guide.md) ను, తెలియని పదాల కోసం [పదకోశాన్ని](./00-Introduction/glossary.md) ను, పాఠ్యాంశాల నవీకరణల కోసం [మార్పుల చిట్టాను](./changelog.md) ఉపయోగించండి.
- MCP గురించి చర్చించడానికి [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) లో చేరండి లేదా ఉత్పత్తిపై అభిప్రాయాలు, లోపాల కోసం [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum) ను సందర్శించండి.
- MCP డాక్యుమెంటేషన్‌ [ను మరియు](https://modelcontextprotocol.io/) MCP కమ్యూనిటీని [అన్వేషించండి.](https://modelcontextprotocol.io/community/communication).

### బహుభాషా మద్దతు

#### అనువాదాలను నిర్వహిస్తున్నది [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[అరబిక్](../ar/README.md) | [బెంగాలీ](../bn/README.md) | [బల్గేరియన్](../bg/README.md) | [బర్మీస్ (మయన్మార్)](../my/README.md) | [చైనీస్ (సరళీకృత)](../zh-CN/README.md) | [చైనీస్ (సాంప్రదాయ, హాంకాంగ్)](../zh-HK/README.md) | [చైనీస్ (సాంప్రదాయ, మకావు)](../zh-MO/README.md) | [చైనీస్ (సాంప్రదాయ, తైవాన్)](../zh-TW/README.md) | [క్రొయేషియన్](../hr/README.md) | [చెక్](../cs/README.md) | [డానిష్](../da/README.md) | [డచ్](../nl/README.md) | [ఎస్టోనియన్](../et/README.md) | [ఫిన్నిష్](../fi/README.md) | [ఫ్రెంచ్](../fr/README.md) | [జర్మన్](../de/README.md) | [గ్రీక్](../el/README.md) | [హీబ్రూ](../he/README.md) | [హిందీ](../hi/README.md) | [హంగేరియన్](../hu/README.md) | [ఇండోనేషియన్](../id/README.md) | [ఇటాలియన్](../it/README.md) | [జపనీస్](../ja/README.md) | [కన్నడ](../kn/README.md) | [ఖ్మేర్](../km/README.md) | [కొరియన్](../ko/README.md) | [లిథువేనియన్](../lt/README.md) | [మలయ్](../ms/README.md) | [మలయాళం](../ml/README.md) | [మరాఠీ](../mr/README.md) | [నేపాలీ](../ne/README.md) | [నైజీరియన్ పిడ్జిన్](../pcm/README.md) | [నార్వేజియన్](../no/README.md) | [పర్షియన్ (ఫార్సీ)](../fa/README.md) | [పోలిష్](../pl/README.md) | [పోర్చుగీస్ (బ్రెజిల్)](../pt-BR/README.md) | [పోర్చుగీస్ (పోర్చుగల్)](../pt-PT/README.md) | [పంజాబీ (గుర్ముఖి)](../pa/README.md) | [రోమేనియన్](../ro/README.md) | [రష్యన్](../ru/README.md) | [సెర్బియన్ (సిరిలిక్)](../sr/README.md) | [స్లోవాక్](../sk/README.md) | [స్లోవేనియన్](../sl/README.md) | [స్పానిష్](../es/README.md) | [స్వాహిలి](../sw/README.md) | [స్వీడిష్](../sv/README.md) | [టగాలాగ్ (ఫిలిపినో)](../tl/README.md) | [తమిళం](../ta/README.md) | [తెలుగు](./README.md) | [థాయ్](../th/README.md) | [టర్కిష్](../tr/README.md) | [ఉక్రేనియన్](../uk/README.md) | [ఉర్దూ](../ur/README.md) | [వియత్నామీస్](../vi/README.md)

> **స్థానికంగా క్లోన్ చేయాలనుకుంటున్నారా??**
>
> ఈ రిపాజిటరీలో 50కి పైగా భాషల అనువాదాలు ఉన్నాయి, దీనివల్ల డౌన్‌లోడ్ పరిమాణం గణనీయంగా పెరుగుతుంది. అనువాదాలు లేకుండా క్లోన్ చేయడానికి, sparse checkout ఉపయోగించండి:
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
> దీంతో, చాలా వేగంగా డౌన్‌లోడ్ చేసుకుంటూ కోర్సును పూర్తి చేయడానికి అవసరమైనవన్నీ మీకు లభిస్తాయి.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 అభ్యాసకుల సంఘానికి సహకరించడం

మీలాంటి అభ్యాసకుల సహకారంతో ఈ పాఠ్యాంశం మరింత మెరుగవుతుంది! అక్షర దోషాన్ని సరిచేసినా, వివరణను మరింత స్పష్టంగా చేయమని సూచించినా లేదా కొత్త ఉదాహరణను జోడించినా, మీ సహకారం ఇతర కొత్త అభ్యాసకులు విజయవంతం కావడానికి తోడ్పడుతుంది.

కోడ్ నమూనాలను అందించిన Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) కు ధన్యవాదాలు.

సహకార ప్రక్రియ అందరికీ స్వాగతం పలికేలా, సహాయకరంగా రూపొందించబడింది. చాలా సహకారాలకు Contributor License Agreement (CLA)అవసరం; అయితే ఆటోమేటెడ్ టూల్స్ ఈ ప్రక్రియను సులభంగా పూర్తి చేయడానికి మీకు మార్గనిర్దేశం చేస్తాయి.

## 📜 ఓపెన్ సోర్స్ అభ్యాసం

ఈ మొత్తం పాఠ్యాంశం MIT [లైసెన్స్‌](../../LICENSE)కింద అందుబాటులో ఉంది. అంటే మీరు దీన్ని స్వేచ్ఛగా ఉపయోగించవచ్చు, మార్చవచ్చు, పంచుకోవచ్చు. ప్రపంచవ్యాప్తంగా ఉన్న డెవలపర్‌లకు MCP పరిజ్ఞానాన్ని అందుబాటులోకి తేవాలనే మా లక్ష్యానికి ఇది మద్దతు ఇస్తుంది.
## 🤝 సహకార మార్గదర్శకాలు

ఈ ప్రాజెక్ట్ సహకారాలు మరియు సూచనలను స్వాగతిస్తుంది. చాలా సహకారాలకు మీరు అంగీకరించాల్సి ఉంటుంది:
Contributor License Agreement (CLA) ద్వారా, మీకు ఆ హక్కు ఉందని, అలాగే మీరు మాకు
మీ సహకారాన్ని ఉపయోగించుకునే హక్కులను ఇస్తున్నారని ప్రకటించాలి. వివరాల కోసం సందర్శించండి <https://cla.opensource.microsoft.com>.

మీరు పుల్ రిక్వెస్ట్‌ను సమర్పించినప్పుడు, మీరు
CLA అందించాల్సి ఉందో లేదో CLA బాట్ స్వయంచాలకంగా నిర్ధారించి, PR‌కు తగిన వివరాలను జోడిస్తుంది (ఉదా., స్థితి తనిఖీ, వ్యాఖ్య). బాట్ అందించే సూచనలను అనుసరించండి
. మా CLAను ఉపయోగించే అన్ని రిపోలలో మీరు దీన్ని ఒక్కసారి మాత్రమే చేయాల్సి ఉంటుంది.

ఈ ప్రాజెక్ట్ స్వీకరించినది [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/).
మరింత సమాచారం కోసం చూడండి [Code of Conduct FAQ](https://opensource.microsoft.com/codeofconduct/faq/) లేదా
సంప్రదించండి [opencode@microsoft.com](mailto:opencode@microsoft.com) అదనపు ప్రశ్నలు లేదా వ్యాఖ్యలతో.

---

*మీ MCP ప్రయాణాన్ని ప్రారంభించడానికి సిద్ధంగా ఉన్నారా? దీనితో మొదలుపెట్టండి [మాడ్యూల్ 00 - MCP పరిచయం](./00-Introduction/README.md) మరియు Model Context Protocol అభివృద్ధి ప్రపంచంలోకి మీ తొలి అడుగులు వేయండి!*



## 🎒 ఇతర కోర్సులు
మా బృందం ఇతర కోర్సులను రూపొందిస్తుంది! వీటిని చూడండి:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![ప్రారంభకుల కోసం LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![ప్రారంభకుల కోసం LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![ప్రారంభకుల కోసం LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / ఏజెంట్లు
[![ప్రారంభకుల కోసం AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ప్రారంభకుల కోసం Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ప్రారంభకుల కోసం MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ప్రారంభకుల కోసం AI ఏజెంట్లు](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### ఉత్పాదక AI సిరీస్
[![ప్రారంభకుల కోసం ఉత్పాదక AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ఉత్పాదక AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![ఉత్పాదక AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![ఉత్పాదక AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### ప్రధాన అభ్యాస కోర్సులు
[![ప్రారంభకుల కోసం ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![ప్రారంభకుల కోసం డేటా సైన్స్](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![ప్రారంభకుల కోసం AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![ప్రారంభకుల కోసం సైబర్ భద్రత](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![ప్రారంభకుల కోసం వెబ్ అభివృద్ధి](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![ప్రారంభకుల కోసం IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![ప్రారంభకుల కోసం XR అభివృద్ధి](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot సిరీస్
[![AI జత ప్రోగ్రామింగ్ కోసం Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C కోసం Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot అడ్వెంచర్](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->