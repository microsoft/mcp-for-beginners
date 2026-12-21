# മോഡൽ കോൺടെക്സ്റ്റ് പ്രോട്ടോക്കോൾ (MCP) തുടക്കക്കാർക്കായി

![MCP-for-beginners](../../translated_images/ml/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub സംഭാവകർ](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub പ്രശ്നങ്ങൾ](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub പുൾ റിക്വസ്റ്റുകൾ](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![പുൾ റിക്വസ്റ്റുകൾ സ്വാഗതം](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP ടോപ്‌ലിസ്റ്റ്](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub നിരീക്ഷകർ](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub ഫോർക്കുകൾ](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub നക്ഷത്രങ്ങൾ](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

ഈ ഓപ്പൺ-സോഴ്‌സ് പാഠ്യപദ്ധതി മോഡൽ കോൺടെക്സ്റ്റ് പ്രോട്ടോക്കോളിന്റെ അടിസ്ഥാനതത്വങ്ങൾ പരിചയപ്പെടുത്തുന്നു (MCP) .NET-ലെ യഥാർഥ ലോക, വിവിധ ഭാഷകളിലുടനീളമുള്ള ഉദാഹരണങ്ങളിലൂടെ (C#), Java, TypeScript, JavaScript, Rust, Python എന്നിവയിലൂടെ. ഡെവലപ്പർമാർക്കായി രൂപകൽപ്പന ചെയ്ത ഇത്, ആദ്യത്തെ അഭ്യർത്ഥനാധിഷ്ഠിത സെർവറിൽനിന്ന് കണ്ടെത്തൽ, അംഗീകാരം, പരിശോധന, വിന്യാസം, റൂട്ടിംഗ്, സ്കെയിലിംഗ് വരെ മോഡുലാർ, സ്കെയിലബിൾ, സുരക്ഷിതമായ AI വർക്ക്ഫ്ലോകൾ നിർമ്മിക്കുന്നതിനുള്ള പ്രായോഗിക സാങ്കേതികവിദ്യകളിൽ ശ്രദ്ധ കേന്ദ്രീകരിക്കുന്നു.

## നിങ്ങൾ പഠിക്കുന്നത്

- MCP ഹോസ്റ്റുകൾ, ക്ലയന്റുകൾ, സെർവറുകൾ, അവയുടെ കഴിവുകൾ എന്നിവ വിശദീകരിക്കുക.
- MCP-യുടെ സ്റ്റേറ്റ്ലെസ്, അഭ്യർത്ഥനാധിഷ്ഠിത മാതൃക എങ്ങനെ പ്രവർത്തിക്കുന്നുവെന്ന് വിശദീകരിക്കുക: സജ്ജീകരിക്കേണ്ട സെഷനില്ല, സെർവറുകൾ തങ്ങളെത്തന്നെ വിവരിക്കുന്നത് `server/discover`ഉപയോഗിച്ചാണ്, ഓരോ അഭ്യർത്ഥനയും അതിന്റേതായ മെറ്റാഡാറ്റ വഹിക്കുന്നു.
- ഒരു MCP സെർവർ നിർമ്മിക്കുകയും പരിശോധിക്കുകയും ഒരു ക്ലയന്റിനെ ബന്ധിപ്പിക്കുകയും ചെയ്യുക.
- MCP ആപ്ലിക്കേഷനുകളിൽ സുരക്ഷാ രീതികൾ പ്രയോഗിക്കുക.
- പ്രായോഗിക പ്രോജക്റ്റുകളിൽ MCP ഉപയോഗിക്കുകയും വിപുലമായ പാറ്റേണുകൾ പര്യവേക്ഷണം ചെയ്യുകയും ചെയ്യുക.

## ദ്രുതാരംഭം

നിങ്ങൾക്ക് അടിസ്ഥാന പ്രോഗ്രാമിങ് പരിജ്ഞാനവും, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)ഉം, [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/)ഉം ആവശ്യമാണ്; അതിൽ npm ഉൾപ്പെടുന്നു.

1. റിപ്പോസിറ്ററി ക്ലോൺ ചെയ്ത് VS Code-ൽ തുറക്കുക:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   വിവർത്തനങ്ങളില്ലാതെ ഡൗൺലോഡ് ചെയ്യാൻ, ഇതിലെ sparse-checkout നിർദ്ദേശങ്ങൾ ഉപയോഗിക്കുക [ബഹുഭാഷാ പിന്തുണ](#multi-language-support).
2. ഇൻസ്റ്റാൾ ചെയ്ത് ബിൽഡ് ചെയ്യുക [TypeScript ആദ്യ-സെർവർ സാമ്പിൾ](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. പ്രവർത്തിപ്പിക്കുക `npm run inspector` സാമ്പിളിൽ വിവരിച്ചിരിക്കുന്നതുപോലെ. പാച്ച് ചെയ്ത Inspector 2.18.0 പതിപ്പ് ഉപയോഗിച്ച്, ആധുനിക പ്രോട്ടോക്കോൾ തിരഞ്ഞെടുക്കുക, കണക്റ്റ് ചെയ്ത് അഭ്യർത്ഥിക്കുക `add` ഉപയോഗിച്ച് `1` ഉം `2`ഉം; ഫലം ഇങ്ങനെയായിരിക്കണം `3`. [Inspector ഗൈഡ്](./03-GettingStarted/13-mcp-inspector/README.md) ടൂളിനെയും 2.17.0 സുരക്ഷാ അറിയിപ്പിനെയും കുറിച്ച് വിശദീകരിക്കുന്നു.

   നിങ്ങളുടെ രജിസ്ട്രിയിൽ Inspector പാക്കേജ് ലഭ്യമല്ലെങ്കിൽ, [സോഴ്‌സ് ബിൽഡ് നിർദ്ദേശങ്ങൾ](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)പിന്തുടരുക; തുടർന്ന് സാമ്പിൾ ഡയറക്ടറിയിൽനിന്ന് ഈ കമാൻഡ് പ്രവർത്തിപ്പിക്കുക, ബിൽഡ് ചെയ്ത CLI പാത്ത് ഉപയോഗിച്ച് മാറ്റിസ്ഥാപിക്കുക: `<inspector-cli-path>` ബിൽഡ് ചെയ്ത CLI പാത്ത്

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. തുടർന്ന് [ആദ്യ-സെർവർ പാഠം](./03-GettingStarted/01-first-server/README.md) യും [പഠനയാത്ര](#your-learning-journey)യും തുടരുക. മറ്റൊരു ഭാഷ ഉപയോഗിക്കാനായി, [കാൽക്കുലേറ്റർ സാമ്പിൾ](#basic-mcp-calculator-samples)തിരഞ്ഞെടുക്കുക; ഉദാഹരണത്തിന് [Python കാൽക്കുലേറ്റർ](./03-GettingStarted/samples/python/README.md).

## MCP പതിപ്പ്

ഈ പാഠ്യപദ്ധതി ലക്ഷ്യമിടുന്നത് [MCP സ്പെസിഫിക്കേഷൻ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)ആണ്. MCP-യിൽ പ്രോട്ടോക്കോൾ പതിപ്പുകൾ തീയതി അടിസ്ഥാനമാക്കിയുള്ളതാണ്; കാണുക [സ്പെസിഫിക്കേഷൻ പതിപ്പീകരണം](https://modelcontextprotocol.io/specification/versioning) കൂടാതെ [MCP-യിൽ എന്താണ് മാറിയത്](./01-CoreConcepts/mcp-2026-07-28.md) എന്നിവയിൽ വിശദാംശങ്ങളുണ്ട്.

പതിപ്പ് `2026-07-28` നീക്കം ചെയ്യുന്നു `initialize` ഹാൻഡ്‌ഷേക്കും `Mcp-Session-Id` പ്രോട്ടോക്കോൾ സെഷനും. ഒരു ടൂൾ വിളിക്കുന്നതിന് മുമ്പ് സെഷൻ തുറക്കേണ്ടതില്ല: ഓരോ അഭ്യർത്ഥനയിലും പ്രോട്ടോക്കോൾ പതിപ്പും ക്ലയന്റ് കഴിവുകളും ഉൾപ്പെടുന്നു; സെർവർ എന്താണ് പിന്തുണയ്ക്കുന്നതെന്ന് അറിയാൻ ക്ലയന്റിന് ആദ്യം `server/discover` വിളിക്കാം. ആപ്ലിക്കേഷനുകൾക്ക് ഇപ്പോഴും സ്വന്തം നില നിലനിർത്താം; പ്രോട്ടോക്കോളിലൂടെ അത് കൈമാറണമെന്ന് MCP നിർബന്ധിക്കുന്നില്ല. പഴയ പെരുമാറ്റം മനഃപൂർവം നിലനിർത്തുന്ന പാഠങ്ങൾ അതിനെ ലെഗസിയായി അടയാളപ്പെടുത്തുന്നു.

## നിലവിലെ സ്ഥിതി

2026 ഡിസംബർ 4-ലെ നിലപ്രകാരം, 00-12 മൊഡ്യൂളുകളിലെ പാഠങ്ങളും ആദ്യകക്ഷി സാമ്പിളുകളും MCP-യെ ലക്ഷ്യമിടുന്നു `2026-07-28`. പാഠങ്ങളിൽ പരാമർശിക്കുന്ന ബാഹ്യ സെർവറുകൾ, ഹോസ്റ്റുകൾ, ദാതാക്കൾ എന്നിവ മറ്റ് പതിപ്പുകളെ പിന്തുണച്ചേക്കാം.

- **ഓട്ടോമേറ്റഡ് പരിശോധനകൾ:** ഈ [സാമ്പിൾ സാധൂകരണ വർക്ക്ഫ്ലോ](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([നിർവചനം](../../.github/workflows/samples-ci.yml)) 60 ജോലികൾ വിജയകരമായി പൂർത്തിയാക്കി `main` ഈ കമ്മിറ്റിൽ `7977ad14`; ഒരു നിബന്ധനാപരമായ ജോലി ഒഴിവാക്കി. ഇതിൽ Rust, Java, JavaScript, TypeScript, .NET, Python എന്നിവ ഉൾപ്പെടുന്നു. ചില ജോലികൾ ഒന്നിലധികം സാമ്പിളുകൾ പരിശോധിക്കുന്ന പങ്കിട്ട ടെസ്റ്റ് സ്യൂട്ടുകളാണ്. തുടർന്നുള്ള മാറ്റങ്ങൾ അവയുടെ പുൾ റിക്വസ്റ്റുകളിൽ സാധൂകരിക്കുന്നു.
- **പരിശോധനകൾ തെളിയിക്കാത്ത കാര്യങ്ങൾ:** ഇവ ഓഫ്‌ലൈൻ ബിൽഡുകളും പരിശോധനകളും നടത്തുന്നു. പാഠങ്ങളിലെ എല്ലാ കോഡ് സ്നിപ്പെറ്റുകളും പ്രവർത്തിപ്പിക്കുകയോ, തത്സമയ മോഡൽ അല്ലെങ്കിൽ ക്ലൗഡ് സേവനദാതാക്കൾ, സൈൻ-ഇൻ പ്രക്രിയകൾ, ഗ്രാഫിക്കൽ ടൂളുകൾ എന്നിവ പരിശോധിക്കുകയോ ചെയ്യുന്നില്ല. നിങ്ങളുടെ സ്വന്തം അക്കൗണ്ടുകളോ ഉറവിടങ്ങളോ ആവശ്യമായ ഘട്ടങ്ങൾക്കായി ഓരോ പാഠത്തിന്റെയും മുൻവ്യവസ്ഥകൾ പരിശോധിക്കുക.
- **വിശദാംശങ്ങളും ചരിത്രവും:** ഈ [മാറ്റപ്പട്ടിക](./changelog.md) പാഠ്യപദ്ധതിയിലെ മാറ്റങ്ങൾ തീയതി പ്രകാരം പട്ടികപ്പെടുത്തുന്നു. ഈ [പരിഹാര റിപ്പോർട്ട്](./REMEDIATION_REPORT.md) പരിശോധനയുടെ പരിധിയും ശേഷിക്കുന്ന വിടവുകളും രേഖപ്പെടുത്തുന്നു; [ഓഡിറ്റ് റിപ്പോർട്ട്](./AUDIT_REPORT.md) 2026 ഡിസംബർ 2-ലെ ചരിത്രപരമായ അടിസ്ഥാനരേഖയാണ്.
- **വിവർത്തനങ്ങൾ:** ഇംഗ്ലീഷ് ഫയലുകൾ മാത്രമാണ് കൈകൊണ്ട് പുതുക്കുന്നത്. വിവർത്തനം ചെയ്ത പകർപ്പുകൾ സ്വയമേവ സൃഷ്ടിക്കുന്നതിനാൽ, ഏറ്റവും പുതിയ ഇംഗ്ലീഷ് മാറ്റങ്ങളെക്കാൾ പിന്നിലായേക്കാം.

## നിങ്ങളുടെ പഠനയാത്ര

ഈ ഘട്ടങ്ങൾ ക്രമത്തിൽ പിന്തുടരുക, അല്ലെങ്കിൽ ഒരു വിഷയം തിരഞ്ഞെടുക്കാൻ പാഠ്യപദ്ധതി പട്ടിക ഉപയോഗിക്കുക.

1. **മനസ്സിലാക്കുക:** ഇതിൽ നിന്ന് ആരംഭിക്കുക [ആമുഖം](./00-Introduction/README.md) ഒപ്പം [അടിസ്ഥാന ആശയങ്ങൾ](./01-CoreConcepts/README.md).
2. **നിർമ്മിക്കുക:** സൃഷ്ടിക്കുക [ആദ്യ സെർവർ](./03-GettingStarted/01-first-server/README.md), [ക്ലയന്റ്](./03-GettingStarted/02-client/README.md)ഒപ്പം [LLM ക്ലയന്റ്](./03-GettingStarted/03-llm-client/README.md)എന്നിവ. തുടർന്ന് പര്യവേക്ഷണം ചെയ്യുക [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)ഉം [Inspector](./03-GettingStarted/13-mcp-inspector/README.md)വും. ഐച്ഛികമായി പരീക്ഷിക്കുക [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) മറ്റ് [MCP ഹോസ്റ്റുകളും](./03-GettingStarted/12-mcp-hosts/README.md).
3. **സുരക്ഷിതമാക്കുക:** പഠിക്കുക [സുരക്ഷ](./02-Security/README.md), [ലളിതമായ പ്രാമാണീകരണം](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)ഉം [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **പ്രയോഗിക്കുക:** പര്യവേക്ഷണം ചെയ്യുക [പരിശോധന](./03-GettingStarted/08-testing/README.md), [വിന്യാസം](./03-GettingStarted/09-deployment/README.md), [പ്രായോഗിക നടപ്പാക്കൽ](./04-PracticalImplementation/README.md), [മികച്ച രീതികൾ](./08-BestPractices/README.md)ഉം [കേസ് പഠനങ്ങൾ](./09-CaseStudy/README.md).
5. **കൂടുതൽ മുന്നോട്ട് പോകുക:** ശേഷിക്കുന്നവയിൽ നിന്ന് തിരഞ്ഞെടുക്കുക [വിപുലമായ വിഷയങ്ങൾ](./05-AdvancedTopics/README.md), [സമൂഹ സംഭാവനകൾ](./06-CommunityContributions/README.md), [ആദ്യകാല സ്വീകരണ പാഠങ്ങൾ](./07-LessonsfromEarlyAdoption/README.md), [വർക്ക്‌ഷോപ്പ്](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [ഡാറ്റാബേസ് ലാബുകൾ](./11-MCPServerHandsOnLabs/README.md)ഉം [ടൂളിംഗും](./12-tooling/README.md). ഐച്ഛികമായി പര്യവേക്ഷണം ചെയ്യുക [വിപുലമായ സെർവർ ഉപയോഗം](./03-GettingStarted/10-advanced/README.md), [MRTR എലിസിറ്റേഷൻ](./05-AdvancedTopics/mcp-protocol-features/README.md)ഉം [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## പൂർണ്ണ പാഠ്യപദ്ധതി

സമയങ്ങൾ ഏകദേശ ആസൂത്രണ കണക്കുകളാണ്; അളന്ന ദൈർഘ്യങ്ങളല്ല. സജ്ജീകരണം, ഡൗൺലോഡുകൾ, ക്ലൗഡ് പ്രൊവിഷനിംഗ് എന്നിവ ഇതിൽ ഉൾപ്പെടുന്നില്ല. സൂചികകൾ നാവിഗേഷനുള്ളതാണ്; അധികമായി സമയം നിശ്ചയിച്ച പാഠങ്ങളല്ല. **തുടക്കനില** MCP പരിചയം ഇല്ലെന്ന് കരുതുന്നു; **ഇടത്തരം** ഒരു ലോക്കൽ ടൂൾ നിർമ്മിക്കാൻ കഴിയുമെന്ന് കരുതുന്നു; **വിപുലമായ** ഒരു ടൂൾ സുരക്ഷിതമാക്കാനും പരിശോധിക്കാനും കഴിയുമെന്ന് കരുതുന്നു. ലിങ്ക് ചെയ്ത ഓരോ പാഠത്തിലും അതിന്റേതായ മുൻവ്യവസ്ഥകൾ നൽകിയിട്ടുണ്ട്.

| മൊഡ്യൂൾ | വിഷയം | വിവരണം | ലിങ്ക് | നില | കണക്കാക്കിയ സമയം |
|--------|-------|-------------|------|-------|----------------|
| 00 | MCP-യിലേക്കുള്ള ആമുഖം | മോഡൽ കോൺടെക്സ്റ്റ് പ്രോട്ടോക്കോളിന്റെയും AI പൈപ്പ്‌ലൈനുകളിലെ അതിന്റെ പ്രാധാന്യത്തിന്റെയും അവലോകനം | [കൂടുതൽ വായിക്കുക](./00-Introduction/README.md) | തുടക്കനില | 20–40 മിനിറ്റ് |
| 0.1 | MCP പദാവലി | ഹോസ്റ്റുകൾ, ക്ലയന്റുകൾ, സെർവറുകൾ, കണ്ടെത്തൽ, അംഗീകാരം, മറ്റ് അടിസ്ഥാന പദങ്ങൾ എന്നിവയുടെ ലളിതമായ നിർവചനങ്ങൾ | [പദാവലി](./00-Introduction/glossary.md) | തുടക്കനില | റഫറൻസ് |
| 01 | അടിസ്ഥാന ആശയങ്ങളുടെ വിശദീകരണം | പ്രധാന MCP ആശയങ്ങളുടെ വിശദമായ പര്യവേക്ഷണം | [കൂടുതൽ വായിക്കുക](./01-CoreConcepts/README.md) | തുടക്കനില | 20–40 മിനിറ്റ് |
| 1.1 | MCP-യിൽ എന്താണ് മാറിയത് (2026-07-28) | സ്റ്റേറ്റ്ലെസ് പ്രോട്ടോക്കോൾ, Extensions ഫ്രെയിംവർക്ക്, നിലവിലെ സ്പെസിഫിക്കേഷനിലെ സവിശേഷതകൾ ഒഴിവാക്കൽ | [ഗൈഡ്](./01-CoreConcepts/mcp-2026-07-28.md) | തുടക്കനില | 20–40 മിനിറ്റ് |
| 02 | MCP-യിലെ സുരക്ഷ | സുരക്ഷാ ഭീഷണികളും മികച്ച രീതികളും; എന്റർപ്രൈസ് ചെക്ക്‌ലിസ്റ്റുകൾ ഐച്ഛികമാണ് | [കൂടുതൽ വായിക്കുക](./02-Security/README.md) | തുടക്കനില | 20–40 മിനിറ്റ് |
| 2.1 | CIMD, DCR അംഗീകാരം | സംരക്ഷിത MCP സെർവർ ഉപയോഗിച്ച്, മുൻഗണനയുള്ള CIMD രജിസ്ട്രേഷനും ഒഴിവാക്കിയ DCR ബദൽ മാർഗവും താരതമ്യം ചെയ്യുക | [സാമ്പിൾ](./02-Security/samples/cimd-dcr-auth/README.md) | വിപുലമായ | 60–120 മിനിറ്റ് |
| 03 | MCP ഉപയോഗിച്ച് തുടങ്ങുക | പരിസരം സജ്ജീകരിക്കൽ, അടിസ്ഥാന സെർവറുകൾ/ക്ലയന്റുകൾ, സംയോജനം | [കൂടുതൽ വായിക്കുക](./03-GettingStarted/README.md) | തുടക്കനില | നാവിഗേഷൻ |
| 3.1 | ആദ്യ സെർവർ | നിങ്ങളുടെ ആദ്യ MCP സെർവർ സൃഷ്ടിക്കുക | [ഗൈഡ്](./03-GettingStarted/01-first-server/README.md) | തുടക്കനില | 45–90 മിനിറ്റ് |
| 3.2 | ആദ്യ ക്ലയന്റ് | ഒരു അടിസ്ഥാന MCP ക്ലയന്റ് വികസിപ്പിക്കുക | [ഗൈഡ്](./03-GettingStarted/02-client/README.md) | തുടക്കനില | 45–90 മിനിറ്റ് |
| 3.3 | LLM ഉള്ള ക്ലയന്റ് | വലിയ ഭാഷാ മോഡലുകൾ സംയോജിപ്പിക്കുക | [ഗൈഡ്](./03-GettingStarted/03-llm-client/README.md) | തുടക്കനില | 45–90 മിനിറ്റ് |
| 3.4 | VS Code സംയോജനം | VS Code-ൽ MCP സെർവറുകൾ ഉപയോഗിക്കുക | [ഗൈഡ്](./03-GettingStarted/04-vscode/README.md) | തുടക്കനില | 45–90 മിനിറ്റ് |
| 3.5 | stdio സെർവർ | stdio ട്രാൻസ്പോർട്ട് ഉപയോഗിച്ച് സെർവറുകൾ സൃഷ്ടിക്കുക | [ഗൈഡ്](./03-GettingStarted/05-stdio-server/README.md) | തുടക്കനില | 45–90 മിനിറ്റ് |
| 3.6 | HTTP സ്ട്രീമിങ് | MCP-യിൽ HTTP സ്ട്രീമിങ് നടപ്പാക്കുക | [ഗൈഡ്](./03-GettingStarted/06-http-streaming/README.md) | തുടക്കനില | 45–90 മിനിറ്റ് |
| 3.7 | Microsoft Foundry Toolkit | MCP-യോടൊപ്പം Microsoft Foundry Toolkit ഉപയോഗിക്കുക | [ഗൈഡ്](./03-GettingStarted/07-aitk/README.md) | തുടക്കനില | 45–90 മിനിറ്റ് |
| 3.8 | പരിശോധന | നിങ്ങളുടെ MCP സെർവർ നടപ്പാക്കൽ പരിശോധിക്കുക | [ഗൈഡ്](./03-GettingStarted/08-testing/README.md) | ഇടത്തരം | 45–90 മിനിറ്റ് |
| 3.9 | വിന്യാസം | MCP സെർവറുകൾ പ്രൊഡക്ഷനിലേക്ക് വിന്യസിക്കുക | [ഗൈഡ്](./03-GettingStarted/09-deployment/README.md) | ഇടത്തരം | 60–120 മിനിറ്റ് |
| 3.10 | വിപുലമായ സെർവർ ഉപയോഗം | വിപുലമായ സവിശേഷതകൾ ഉപയോഗിക്കാനും ആർക്കിടെക്ചർ മെച്ചപ്പെടുത്താനും വിപുലമായ സെർവറുകൾ ഉപയോഗിക്കുക | [ഗൈഡ്](./03-GettingStarted/10-advanced/README.md) | വിപുലമായ | 60–120 മിനിറ്റ് |
| 3.11 | ലളിതമായ പ്രാമാണീകരണം | ആരംഭം മുതൽ പ്രാമാണീകരണവും RBAC-യും പരിചയപ്പെടുത്തുന്ന അധ്യായം | [ഗൈഡ്](./03-GettingStarted/11-simple-auth/README.md) | ഇടത്തരം | 60–120 മിനിറ്റ് |
| 3.12 | MCP ഹോസ്റ്റുകൾ | Claude Desktop, Cursor, Cline, മറ്റ് MCP ഹോസ്റ്റുകൾ എന്നിവ കോൺഫിഗർ ചെയ്യുക | [ഗൈഡ്](./03-GettingStarted/12-mcp-hosts/README.md) | തുടക്കനില | 45–90 മിനിറ്റ് |
| 3.13 | MCP Inspector | Inspector ടൂൾ ഉപയോഗിച്ച് MCP സെർവറുകൾ ഡീബഗ് ചെയ്ത് പരിശോധിക്കുക | [ഗൈഡ്](./03-GettingStarted/13-mcp-inspector/README.md) | തുടക്കനില | 30–45 മിനിറ്റ് |
| 3.14 | ഒരു ഉപയോക്താവിനോടോ മോഡലിനോടോ ചോദിക്കുക (മാറ്റി) | പഴയ ബുക്ക്‌മാർക്കുകൾക്കായി നിലനിർത്തിയത്: ഉപയോക്താവിനോട് ചോദിക്കുന്നത് 3.18-ലും മോഡലിനോട് ചോദിക്കുന്നത് 5.6-ലോ 3.3-ലോ | [ഇനി എവിടേക്ക് പോകണം](./03-GettingStarted/14-sampling/README.md) | റഫറൻസ് | 5 മിനിറ്റ് |
| 3.15 | MCP Apps | MCP Apps നിർമ്മിക്കുക | [ഗൈഡ്](./03-GettingStarted/15-mcp-apps/README.md) | വിപുലമായ | 60–120 മിനിറ്റ് |
| 3.16 | Foundry Toolbox എന്താണ്? | **ഐച്ഛികം – ക്ലൗഡ് ആവശ്യമാണ്.** MCP Inspector-ഉം Python-ഉം ഉപയോഗിച്ച് Microsoft Foundry toolbox-ലുള്ള ടൂളുകൾ പട്ടികപ്പെടുത്തുക; Azure ആവശ്യമാണ് (പണമടച്ചുള്ള ഉറവിടങ്ങൾ) | [ഗൈഡ്](./03-GettingStarted/16-foundry-toolbox/README.md) | ഇടത്തരം | 30–45 മിനിറ്റ് |
| 3.17 | സംസ്ഥാനരഹിത അഭ്യർത്ഥനകളും വ്യക്തമായ ഹാൻഡിലുകളും | കണ്ടെത്തൽ, മെറ്റാഡാറ്റ, വിളിക്കുന്നയാളുമായി ബന്ധിപ്പിച്ച ബാസ്‌കറ്റുകൾ, റൗണ്ട്-റോബിൻ റൂട്ടിംഗിന് പിന്നിലെ രണ്ട് പകർപ്പുകൾ; Python, TypeScript, C#, കൂടാതെ കോർ എക്സ്ചേഞ്ചിന്റെ Java, Rust പോർട്ടുകളും | [ഗൈഡ്](./03-GettingStarted/17-stateless-core/README.md) | ഇടത്തരം | 45–60 മിനിറ്റ് |
| 3.18 | ഒന്നിലധികം റൗണ്ട്-ട്രിപ്പ് ഉപയോക്തൃ ഇൻപുട്ട് | Elicitation, വ്യക്തമായ സമ്മതം, സംരക്ഷിത തുടർനില, സുരക്ഷിതമായ റിട്രൈകൾ; URL മോഡ് ക്രെഡൻഷ്യലുകൾ വെളിപ്പെടുത്താതെ ബ്രൗസറിൽ ചോദിക്കുന്നു; Python, TypeScript, C#, കൂടാതെ Java URL-മോഡ് സമാനതാ ക്ലയന്റും | [ഗൈഡ്](./03-GettingStarted/18-multi-round-trip/README.md) | ഇടത്തരം | 45–60 മിനിറ്റ് |
| 3.19 | സബ്‌സ്‌ക്രിപ്ഷനുകളും മാറ്റ ഇവന്റുകളും | മാറ്റങ്ങൾക്കായി കേൾക്കുക, അംഗീകരിക്കുക, ഫിൽട്ടർ ചെയ്യുക, സ്ട്രീം നഷ്ടപ്പെട്ടാൽ വീണ്ടും കേൾക്കുക, ഓപ്പറേഷൻ കീ ഉപയോഗിച്ച് റിട്രൈകൾ ഡ്യൂപ്ലിക്കേറ്റ് ഒഴിവാക്കുക; Python | [ഗൈഡ്](./03-GettingStarted/19-subscriptions/README.md) | ഇടത്തരം | 30–45 മിനിറ്റ് |
| 3.20 | നവംബറിലെ ഒരു പിയർ മൈഗ്രേറ്റ് ചെയ്യുക | പഴയതും പുതിയതുമായ പിയറുകൾ പരിശോധിക്കുക, അനുവദിക്കപ്പെട്ടാൽ മാത്രം ഫാൾബാക്ക് ചെയ്യുക, അംഗീകാര പിശകുണ്ടെങ്കിൽ ഒരിക്കലും ചെയ്യരുത്, വയർ ട്രേസ് ഉപയോഗിച്ച് ഏത് റിവിഷനാണ് പ്രവർത്തിച്ചതെന്ന് തെളിയിക്കുക; Python ലാബിനൊപ്പം Python, TypeScript, C#, Java, Rust എന്നിവയ്ക്കുള്ള മൈഗ്രേഷൻ കാർഡുകൾ | [ഗൈഡ്](./03-GettingStarted/20-migrate-legacy-peer/README.md) | ഉന്നതം | 60–75 മിനിറ്റ് |
| 04 | പ്രായോഗിക നടപ്പാക്കൽ | SDK-കൾ, ഡീബഗ്ഗിംഗ്, പരിശോധന, വീണ്ടും ഉപയോഗിക്കാവുന്ന പ്രോംപ്റ്റ് ടെംപ്ലേറ്റുകൾ | [കൂടുതൽ വായിക്കുക](./04-PracticalImplementation/README.md) | ഇടത്തരം | 60–120 മിനിറ്റ് |
| 4.1 | പേജിനേഷൻ | കർസർ അടിസ്ഥാനമാക്കിയുള്ള പേജിനേഷൻ ഉപയോഗിച്ച് വലിയ ഫലസമുച്ചയങ്ങൾ കൈകാര്യം ചെയ്യുക | [ഗൈഡ്](./04-PracticalImplementation/pagination/README.md) | ഇടത്തരം | 45–90 മിനിറ്റ് |
| 4.2 | കാഷിംഗ് | ഒരു ടെനന്റിന്റെ ഡാറ്റ പങ്കിടാതെ കാറ്റലോഗ് കാഷ് ചെയ്യുക: `ttlMs`, `cacheScope`അംഗീകാര സന്ദർഭം അനുസരിച്ചുള്ള സ്വകാര്യ കാഷുകൾ, മാറ്റമുണ്ടാകുമ്പോഴുള്ള അസാധുവാക്കൽ | [ഗൈഡ്](./04-PracticalImplementation/caching/README.md) | ഇടത്തരം | 30–45 മിനിറ്റ് |
| 05 | MCP-യിലെ ഉന്നത വിഷയങ്ങൾ | മൾട്ടി-മോഡൽ AI, സ്കെയിലിംഗ്, എന്റർപ്രൈസ് ഉപയോഗം | [കൂടുതൽ വായിക്കുക](./05-AdvancedTopics/README.md) | ഉന്നതം | നാവിഗേഷൻ |
| 5.1 | Azure ഇന്റഗ്രേഷൻ | Azure-യുമായുള്ള MCP ഇന്റഗ്രേഷൻ | [ഗൈഡ്](./05-AdvancedTopics/mcp-integration/README.md) | ഉന്നതം | 60–120 മിനിറ്റ് |
| 5.2 | മൾട്ടി-മോഡാലിറ്റി | ഒന്നിലധികം മോഡാലിറ്റികളുമായി പ്രവർത്തിക്കുക | [ഗൈഡ്](./05-AdvancedTopics/mcp-multi-modality/README.md) | ഉന്നതം | 60–120 മിനിറ്റ് |
| 5.3 | OAuth2 ഡെമോ | OAuth2 പ്രാമാണീകരണം നടപ്പാക്കുക | [ഗൈഡ്](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | ഇടത്തരം | 60–120 മിനിറ്റ് |
| 5.4 | വ്യക്തമായ സന്ദർഭം | ആർഗ്യുമെന്റുകൾ, റിസോഴ്‌സ് URI-കൾ, സെർവർ സൃഷ്ടിച്ച ഹാൻഡിലുകൾ എന്നിവ ഉപയോഗിക്കുക; ലെഗസി Roots MCP-യിൽ ഒഴിവാക്കിയിരിക്കുന്നു `2026-07-28` | [ഗൈഡ്](./05-AdvancedTopics/mcp-root-contexts/README.md) | ഉന്നതം | 60–120 മിനിറ്റ് |
| 5.5 | റൂട്ടിംഗ് | MCP റൂട്ടിംഗ് തന്ത്രങ്ങൾ | [ഗൈഡ്](./05-AdvancedTopics/mcp-routing/README.md) | ഉന്നതം | 60–120 മിനിറ്റ് |
| 5.6 | ഒരു മോഡലിനെ നേരിട്ട് വിളിക്കുക | ചെലവ് പരിധികളും വേറിട്ട സമ്മതവും ഉപയോഗിച്ച് മോഡൽ പ്രൊവൈഡർ വഴി നേരിട്ട് സൃഷ്ടിക്കുക; ലെഗസി Sampling MCP-യിൽ ഒഴിവാക്കിയിരിക്കുന്നു `2026-07-28` | [ഗൈഡ്](./05-AdvancedTopics/mcp-sampling/README.md) | ഉന്നതം | 60–120 മിനിറ്റ് |
| 5.7 | സ്കെയിലിംഗ് | MCP നടപ്പാക്കലുകൾ സ്കെയിൽ ചെയ്യുക | [ഗൈഡ്](./05-AdvancedTopics/mcp-scaling/README.md) | ഉന്നതം | 60–120 മിനിറ്റ് |
| 5.8 | സുരക്ഷ | ഉന്നത സുരക്ഷാ പരിഗണനകൾ | [ഗൈഡ്](./05-AdvancedTopics/mcp-security/README.md) | ഉന്നതം | 60–120 മിനിറ്റ് |
| 5.9 | വെബ് തിരയൽ | വെബ് തിരയൽ ശേഷികൾ നടപ്പാക്കുക | [ഗൈഡ്](./05-AdvancedTopics/web-search-mcp/README.md) | ഉന്നതം | 60–120 മിനിറ്റ് |
| 5.10 | തത്സമയ സ്ട്രീമിംഗ് | തത്സമയ സ്ട്രീമിംഗ് പ്രവർത്തനം നിർമ്മിക്കുക | [ഗൈഡ്](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | ഉന്നതം | 60–120 മിനിറ്റ് |
| 5.11 | തത്സമയ തിരയൽ | തത്സമയ തിരയൽ നടപ്പാക്കുക | [ഗൈഡ്](./05-AdvancedTopics/mcp-realtimesearch/README.md) | ഉന്നതം | 60–120 മിനിറ്റ് |
| 5.12 | Entra ID പ്രാമാണീകരണം | Microsoft Entra ID ഉപയോഗിച്ചുള്ള പ്രാമാണീകരണം | [ഗൈഡ്](./05-AdvancedTopics/mcp-security-entra/README.md) | ഇടത്തരം | 60–120 മിനിറ്റ് |
| 5.13 | Foundry ഇന്റഗ്രേഷൻ | Microsoft Foundry-യുമായി സംയോജിപ്പിക്കുക | [ഗൈഡ്](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | ഉന്നതം | 60–120 മിനിറ്റ് |
| 5.14 | സന്ദർഭ എഞ്ചിനീയറിംഗ് | ഫലപ്രദമായ സന്ദർഭ എഞ്ചിനീയറിംഗിനുള്ള സാങ്കേതികവിദ്യകൾ | [ഗൈഡ്](./05-AdvancedTopics/mcp-contextengineering/README.md) | ഉന്നതം | 60–120 മിനിറ്റ് |
| 5.15 | MCP കസ്റ്റം ട്രാൻസ്‌പോർട്ട് | കസ്റ്റം ട്രാൻസ്‌പോർട്ട് നടപ്പാക്കലുകൾ | [ഗൈഡ്](./05-AdvancedTopics/mcp-transport/README.md) | ഉന്നതം | 60–120 മിനിറ്റ് |
| 5.16 | പ്രോട്ടോക്കോൾ സവിശേഷതകൾ | പുരോഗതി അറിയിപ്പുകൾ, റദ്ദാക്കൽ, റിസോഴ്‌സ് ടെംപ്ലേറ്റുകൾ | [ഗൈഡ്](./05-AdvancedTopics/mcp-protocol-features/README.md) | ഉന്നതം | 60–120 മിനിറ്റ് |
| 5.17 | പ്രതികൂല മൾട്ടി-ഏജന്റ് യുക്തിവിചാരം | പങ്കിട്ട MCP ടൂളുകൾ ഉപയോഗിച്ച് രണ്ട് ഏജന്റുകൾ വിപരീത വശങ്ങൾ വാദിക്കുന്നു; ഒരു ജഡ്ജ് ഏജന്റ് അവയെ വിലയിരുത്തുന്നു | [ഗൈഡ്](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | ഉന്നതം | 60–120 മിനിറ്റ് |
| 5.18 | Foundry Toolbox ഉപയോഗിച്ചുള്ള ഹോസ്റ്റുചെയ്ത ഏജന്റ് | **ഐച്ഛികം – ക്ലൗഡ് ആവശ്യമാണ്.** വിളിക്കുന്നയാളുടെ അംഗീകാര പരിശോധന, പതിപ്പ് പിൻ ചെയ്യൽ, ടൂൾ തിരയൽ എന്നിവയുള്ള Foundry toolbox ഉപയോഗിക്കുന്ന Python അല്ലെങ്കിൽ .NET ഹോസ്റ്റുചെയ്ത ഏജന്റ്; Azure ആവശ്യമാണ് (പണമടച്ചുള്ള റിസോഴ്‌സുകൾ) | [ഗൈഡ്](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | ഉന്നതം | 60–90 മിനിറ്റ് |
| 5.19 | ബീറ്റ വിപുലീകരണങ്ങൾ | **ഐച്ഛിക വിഷയം.** ലൈഫ്‌സൈക്കിൾ ഘട്ടം അനുസരിച്ച് Skills, Server Cards, Events എന്നിവ താരതമ്യം ചെയ്യുക; പ്രാദേശിക poll-mode Events ഫിക്‌ചർ പ്രവർത്തിപ്പിക്കുക | [ഗൈഡ്](./05-AdvancedTopics/mcp-beta-extensions/README.md) | ഉന്നതം | 45–60 മിനിറ്റ് |
| 5.20 | Tasks വിപുലീകരണം | വാഗ്ദാനം ചെയ്യുന്നതിന് പകരം ഒരു ടാസ്‌ക് നൽകുക: ഓപ്റ്റ് ഇൻ ചെയ്യുക, പോൾ ചെയ്യുക, ഇൻപുട്ട് നൽകുക, റദ്ദാക്കുക, പുനരാരംഭത്തിനുശേഷം തുടർന്നു പ്രവർത്തിക്കുക (ബീറ്റ വിപുലീകരണം); Python, C# | [ഗൈഡ്](./05-AdvancedTopics/mcp-tasks/README.md) | ഉന്നതം | 60–75 മിനിറ്റ് |
| 5.21 | ഗേറ്റ്‌വേ നയം | ഗേറ്റ്‌വേ യഥാർത്ഥത്തിൽ ഫോർവേഡ് ചെയ്യുന്ന അഭ്യർത്ഥനയ്ക്ക് അംഗീകാരം നൽകുക: റൂട്ടിംഗും `Mcp-Param-*` ബോഡിയുമായുള്ള ഹെഡറുകളും പരിശോധിക്കുക, ടോക്കണിൽനിന്ന് അംഗീകാരം നൽകുക, സ്കോപ്പുകൾ വർധിപ്പിക്കുക, W3C ട്രേസ് സന്ദർഭം പ്രചരിപ്പിക്കുക, നഷ്ടപ്പെട്ട റൈറ്റുകൾ സുരക്ഷിതമായി വീണ്ടും ശ്രമിക്കുക; Python, TypeScript; ഐച്ഛിക APIM നയം | [ഗൈഡ്](./05-AdvancedTopics/mcp-gateway-policy/README.md) | ഉന്നതം | 75–90 മിനിറ്റ് |
| 5.22 | എന്റർപ്രൈസ് പ്രാമാണീകരണം (ഐച്ഛിക വിഷയം) | ഈ ടോക്കൺ ആരാണ് നൽകിയതും ആർക്കുവേണ്ടിയുമാണ്? ഉപയോക്തൃ ഡെലിഗേഷൻ, ക്ലയന്റ് ക്രെഡൻഷ്യലുകൾ (M2M) എന്നിവയും Enterprise-Managed Authorization ID-JAG എക്സ്ചേഞ്ചും ഇഷ്യൂവർ, ഓഡിയൻസ് എന്നിവ അനുസരിച്ച് താരതമ്യം ചെയ്യുക; പ്രാദേശിക ഇഷ്യൂവർമാർ മാത്രം; Python, TypeScript | [ഗൈഡ്](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | ഉന്നതം | 60–90 മിനിറ്റ് |
| 06 | കമ്മ്യൂണിറ്റി സംഭാവനകൾ | MCP ഇക്കോസിസ്റ്റത്തിലേക്ക് എങ്ങനെ സംഭാവന ചെയ്യാം | [ഗൈഡ്](./06-CommunityContributions/README.md) | ഇടത്തരം | 20–40 മിനിറ്റ് |
| 6.1 | കണ്ടെത്തൽ എന്നത് വിശ്വാസത്തിന് തുല്യമല്ല | രജിസ്ട്രി ലിസ്റ്റിംഗ് സാധൂകരിക്കുക, ടൂൾ നിർവചനങ്ങൾ പിൻ ചെയ്യുക, കണ്ടെത്തലിനെ അനുമതിയിൽനിന്ന് വേർതിരിക്കുക | [ഗൈഡ്](./06-CommunityContributions/discover-vs-trust/README.md) | ഇടത്തരം | 45–60 മിനിറ്റ് |
| 07 | ആദ്യകാല സ്വീകരണത്തിൽ നിന്നുള്ള ഉൾക്കാഴ്ചകൾ | യഥാർത്ഥ ലോകത്തെ നടപ്പാക്കൽ കഥകൾ | [ഗൈഡ്](./07-LessonsfromEarlyAdoption/README.md) | ഇടത്തരം | 20–40 മിനിറ്റ് |
| 7.1 | Microsoft MCP സെർവറുകൾ | Microsoft MCP സെർവർ ഉദാഹരണങ്ങൾ പരിശോധിക്കുക | [ഗൈഡ്](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | ഇടത്തരം | 20–40 മിനിറ്റ് |
| 08 | MCP-യ്ക്കുള്ള മികച്ച രീതികൾ | പ്രകടനം, തകരാർ-സഹിഷ്ണുത, പ്രതിരോധശേഷി | [ഗൈഡ്](./08-BestPractices/README.md) | ഇടത്തരം | 20–40 മിനിറ്റ് |
| 8.1 | വിശ്വാസ്യത സൈഡ്‌കാറുകൾ | വിശ്വാസ്യതാ മാതൃകകൾ പരിശോധിക്കുക | [ഗൈഡ്](./08-BestPractices/reliability-sidecars/README.md) | ഇടത്തരം | 60–120 മിനിറ്റ് |
| 8.2 | ടൂൾ ഡിസൈൻ | ഒരു മോഡലിന് തിരഞ്ഞെടുക്കാനും ക്ലയന്റിന് വിശ്വസിക്കാനും കഴിയുന്ന ടൂളുകൾ രൂപകൽപ്പന ചെയ്യുക: ഘടനാപരമായ ഫലങ്ങൾ, സ്കീമ പരിധികൾ, പിൻ ചെയ്ത നിർവചനങ്ങൾ | [ഗൈഡ്](./08-BestPractices/tool-design/README.md) | ഇടത്തരം | 60–90 മിനിറ്റ് |
| 09 | MCP കേസ് സ്റ്റഡികൾ | പ്രായോഗിക നടപ്പാക്കൽ ഉദാഹരണങ്ങൾ | [ഗൈഡ്](./09-CaseStudy/README.md) | ഇടത്തരം | 20–40 മിനിറ്റ് |
| 9.1 | ഡോക്യുമെന്റേഷൻ MCP കേസ് സ്റ്റഡി | ഒരു ഡോക്യുമെന്റേഷൻ സെർവർ സാഹചര്യം പരിശോധിക്കുക | [ഗൈഡ്](./09-CaseStudy/docs-mcp/README.md) | ഇടത്തരം | 45–90 മിനിറ്റ് |
| 10 | പ്രായോഗിക ശിൽപ്പശാല | Microsoft Foundry Toolkit ഉപയോഗിച്ച് MCP സെർവർ നിർമ്മിക്കൽ | [ശിൽപ്പശാല](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | ഇടത്തരം | നാവിഗേഷൻ |
| 10.1 | മോഡലുകളും ഏജന്റുകളും | മോഡലുകളും ഏജന്റുകളും പരിശോധിക്കുക | [ലാബ് 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | ഇടത്തരം | 45–90 മിനിറ്റ് |
| 10.2 | ബ്രൗസർ ഏജന്റ് | ഒരു ബ്രൗസർ ഏജന്റിനെ ബന്ധിപ്പിക്കുക | [ലാബ് 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | ഇടത്തരം | 45–90 മിനിറ്റ് |
| 10.3 | കാലാവസ്ഥാ സെർവർ | ഒരു കാലാവസ്ഥാ സെർവർ നിർമ്മിക്കുക | [ലാബ് 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | ഇടത്തരം | 45–90 മിനിറ്റ് |
| 10.4 | വികസന പ്രവർത്തനക്രമം | Git, എഡിറ്റർ പ്രവർത്തനക്രമം ഓട്ടോമേറ്റ് ചെയ്യുക | [ലാബ് 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | ഇടത്തരം | 45–90 മിനിറ്റ് |
| 11 | MCP സെർവർ ഡാറ്റാബേസ് ഇന്റഗ്രേഷൻ | PostgreSQL ഇന്റഗ്രേഷനുള്ള സമഗ്രമായ 13-ലാബ് പ്രായോഗിക പഠനപാത | [ലാബുകൾ](./11-MCPServerHandsOnLabs/README.md) | ഉന്നതം | നാവിഗേഷൻ |
| 11.1 | ആമുഖം | ഡാറ്റാബേസ് ഇന്റഗ്രേഷനോടുകൂടിയ MCP-യുടെ അവലോകനവും റീട്ടെയിൽ അനലിറ്റിക്സ് ഉപയോഗ സാഹചര്യവും | [ലാബ് 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | ഉന്നതം | ഓരോന്നും 45–90 മിനിറ്റ് |
| 11.2 | കോർ ആർക്കിടെക്ചർ | MCP സെർവർ ആർക്കിടെക്ചർ, ഡാറ്റാബേസ് ലെയറുകൾ, സുരക്ഷാ മാതൃകകൾ എന്നിവ മനസ്സിലാക്കുക | [ലാബ് 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | ഉന്നതം | ഓരോന്നും 45–90 മിനിറ്റ് |
| 11.3 | സുരക്ഷയും മൾട്ടി-ടെനൻസിയും | Row Level Security, പ്രാമാണീകരണം, മൾട്ടി-ടെനന്റ് ഡാറ്റ ആക്‌സസ് | [ലാബ് 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | ഉന്നതം | ഓരോന്നും 45–90 മിനിറ്റ് |
| 11.4 | പരിസ്ഥിതി സജ്ജീകരണം | വികസന പരിസ്ഥിതി, Docker, Azure റിസോഴ്‌സുകൾ എന്നിവ സജ്ജീകരിക്കുക | [ലാബ് 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | ഉന്നതം | ഓരോന്നും 45–90 മിനിറ്റ് |
| 11.5 | ഡാറ്റാബേസ് രൂപകൽപ്പന | PostgreSQL സജ്ജീകരണം, റീട്ടെയിൽ സ്കീമ രൂപകൽപ്പന, മാതൃകാ ഡാറ്റ | [ലാബ് 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | ഉന്നതം | ഓരോന്നും 45–90 മിനിറ്റ് |
| 11.6 | MCP സെർവർ നടപ്പാക്കൽ | ഡാറ്റാബേസ് ഇന്റഗ്രേഷനോടുകൂടിയ ഒരു സെർവർ നിർമ്മിക്കുക | [ലാബ് 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | ഉന്നതം | ഓരോന്നും 45–90 മിനിറ്റ് |
| 11.7 | ടൂൾ വികസനം | ഡാറ്റാബേസ് ക്വറി ടൂളുകളും സ്കീമ ഇൻട്രോസ്പെക്ഷനും സൃഷ്ടിക്കുക | [ലാബ് 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | ഉന്നതം | ഓരോന്നും 45–90 മിനിറ്റ് |
| 11.8 | സെമാന്റിക് തിരയൽ | Azure OpenAI, pgvector എന്നിവ ഉപയോഗിച്ച് വെക്റ്റർ എംബെഡ്ഡിംഗുകൾ നടപ്പാക്കുക | [ലാബ് 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | ഉന്നതം | ഓരോന്നും 45–90 മിനിറ്റ് |
| 11.9 | പരിശോധനയും ഡീബഗ്ഗിംഗും | പരിശോധനാ തന്ത്രങ്ങൾ, ഡീബഗ്ഗിംഗ് ടൂളുകൾ, സാധൂകരണ സമീപനങ്ങൾ | [ലാബ് 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | ഉന്നതം | ഓരോന്നും 45–90 മിനിറ്റ് |
| 11.10 | VS Code ഇന്റഗ്രേഷൻ | VS Code MCP ഇന്റഗ്രേഷനും AI Chat ഉപയോഗവും ക്രമീകരിക്കുക | [ലാബ് 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | ഉന്നതം | ഓരോന്നും 45–90 മിനിറ്റ് |
| 11.11 | ഡിപ്ലോയ്‌മെന്റ് തന്ത്രങ്ങൾ | Docker ഡിപ്ലോയ്‌മെന്റ്, Azure Container Apps, സ്കെയിലിംഗ് പരിഗണനകൾ | [ലാബ് 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | ഉന്നതം | ഓരോന്നും 45–90 മിനിറ്റ് |
| 11.11a | രണ്ട് യഥാർത്ഥ പകർപ്പുകൾ | **ഐച്ഛിക വിഷയം.** പങ്കിട്ട സ്റ്റോറുള്ള രണ്ട് റെപ്ലിക്ക പ്രോസസ്സുകളിൽ ഒരേ കോൾ പ്രവർത്തിപ്പിക്കുക, ഒന്നിനെ റീസൈക്കിൾ ചെയ്യുക, സുരക്ഷിതമായി വീണ്ടും ശ്രമിക്കുക, ട്രേസുകൾ പരസ്പരം ബന്ധിപ്പിക്കുക; ബജറ്റ് പരിധിയുള്ള ഐച്ഛിക Azure ടെംപ്ലേറ്റ് | [ഗൈഡ്](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | ഉന്നതം | 45–60 മിനിറ്റ് |
| 11.12 | മോണിറ്ററിംഗ് | Application Insights, ലോഗിംഗ്, പ്രകടന നിരീക്ഷണം | [ലാബ് 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | ഉന്നതം | ഓരോന്നും 45–90 മിനിറ്റ് |
| 11.13 | മികച്ച രീതികൾ | പ്രകടന മെച്ചപ്പെടുത്തൽ, സുരക്ഷ ശക്തിപ്പെടുത്തൽ, പ്രൊഡക്ഷൻ നുറുങ്ങുകൾ | [ലാബ് 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | ഉന്നതം | ഓരോന്നും 45–90 മിനിറ്റ് |
| 12 | ടൂളിംഗ് | MCP സെർവറുകളെ ഹോസ്റ്റ് ആപ്ലിക്കേഷനുകളുമായി ബന്ധിപ്പിക്കുക | [ഗൈഡ്](./12-tooling/README.md) | ഇടത്തരം | 20–40 മിനിറ്റ് |
| 12.1 | Copilot ആപ്പ് | Copilot ആപ്പിൽ MCP സെർവറുകൾ ഉപയോഗിക്കുക | [ഗൈഡ്](./12-tooling/01-copilot-app/README.md) | ഇടത്തരം | 45–90 മിനിറ്റ് |

## സാമ്പിൾ കോഡ് പ്രോജക്റ്റുകൾ

ആരംഭിക്കാൻ ഒരു കാൽക്കുലേറ്റർ സാമ്പിൾ തിരഞ്ഞെടുക്കുക, തുടർന്ന് പ്രായോഗിക നടപ്പാക്കലുകൾ പരിശോധിക്കുക.

### അടിസ്ഥാന MCP കാൽക്കുലേറ്റർ സാമ്പിളുകൾ

| ഭാഷ | വിവരണം | ലിങ്ക് |
|----------|-------------|------|
| C# | MCP സെർവർ ഉദാഹരണം | [കോഡ് കാണുക](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP കാൽക്കുലേറ്റർ | [കോഡ് കാണുക](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP ഡെമോ | [കോഡ് കാണുക](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP സെർവർ | [കോഡ് കാണുക](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP ഉദാഹരണം | [കോഡ് കാണുക](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP ഉദാഹരണം | [കോഡ് കാണുക](./03-GettingStarted/samples/rust/README.md) |

### വിപുലമായ MCP നടപ്പാക്കലുകൾ

| ഭാഷ | വിവരണം | ലിങ്ക് |
|----------|-------------|------|
| C# | വിപുലമായ മാതൃക | [കോഡ് കാണുക](./04-PracticalImplementation/samples/csharp/README.md) |
| Spring ഉള്ള Java | കണ്ടെയ്‌നർ ആപ്പ് ഉദാഹരണം | [കോഡ് കാണുക](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | വിപുലമായ മാതൃക | [കോഡ് കാണുക](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | സങ്കീർണ്ണമായ നടപ്പാക്കൽ | [കോഡ് കാണുക](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | കണ്ടെയ്‌നർ മാതൃക | [കോഡ് കാണുക](./04-PracticalImplementation/samples/typescript/README.md) |

## അത്യാവശ്യമായ പശ്ചാത്തല അറിവ്

MCP എന്നത് ഒരു പ്രോട്ടോക്കോളാണ്: വിവരങ്ങൾ കൈമാറുന്നതിനുള്ള പൊതുവായ നിയമങ്ങളുടെ ഒരു കൂട്ടം. ഒരു MCP **ഹോസ്റ്റ്** എന്നത് ഒരു മോഡലുമായുള്ള ഇടപെടലുകൾ കൈകാര്യം ചെയ്യുകയും ഓരോ MCP-യ്ക്കും ഒരു MCP **ക്ലയന്റ്** സൃഷ്ടിക്കുകയും ചെയ്യുന്ന ആപ്ലിക്കേഷനാണ്. അത് ബന്ധപ്പെടുന്ന ഓരോ MCP **സെർവറിനും** കൃത്യമായി ഒരു ക്ലയന്റുമായാണ് ആശയവിനിമയം നടത്തുന്നത്. സെർവറുകൾ ടൂളുകൾ, ഉറവിടങ്ങൾ, പ്രോംപ്റ്റുകൾ തുടങ്ങിയ കഴിവുകൾ ലഭ്യമാക്കുന്നു. മോഡൽ തന്നെയല്ല MCP ക്ലയന്റ്.

## സഹായവും വിഭവങ്ങളും

- ദൃശ്യരൂപത്തിലുള്ള മാർഗരേഖയ്ക്കും ശുപാർശ ചെയ്യുന്ന പഠനപാതകൾക്കുമായി [പഠനസഹായി](./study_guide.md) യും പരിചയമില്ലാത്ത പദങ്ങൾക്കായി [പദാവലി](./00-Introduction/glossary.md) യും പാഠ്യപദ്ധതിയിലെ പുതുക്കലുകൾക്കായി [മാറ്റങ്ങളുടെ രേഖ](./changelog.md) യും ഉപയോഗിക്കുക.
- ചർച്ചകൾക്കായി [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) യിൽ ചേരുക, അല്ലെങ്കിൽ ഉൽപ്പന്നത്തെക്കുറിച്ചുള്ള അഭിപ്രായങ്ങളും പിശകുകളും അറിയിക്കാൻ [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum) സന്ദർശിക്കുക.
- പര്യവേക്ഷണം ചെയ്യുക: [MCP ഡോക്യുമെന്റേഷൻ](https://modelcontextprotocol.io/) കൂടാതെ [MCP കമ്മ്യൂണിറ്റിയും](https://modelcontextprotocol.io/community/communication).

### ബഹുഭാഷാ പിന്തുണ

#### വിവർത്തനങ്ങൾ പരിപാലിക്കുന്നത് [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[അറബി](../ar/README.md) | [ബംഗാളി](../bn/README.md) | [ബൾഗേറിയൻ](../bg/README.md) | [ബർമീസ് (മ്യാൻമർ)](../my/README.md) | [ചൈനീസ് (ലളിതവൽക്കരിച്ചത്)](../zh-CN/README.md) | [ചൈനീസ് (പരമ്പരാഗതം, ഹോങ്കോങ്)](../zh-HK/README.md) | [ചൈനീസ് (പരമ്പരാഗതം, മക്കാവു)](../zh-MO/README.md) | [ചൈനീസ് (പരമ്പരാഗതം, തായ്‌വാൻ)](../zh-TW/README.md) | [ക്രൊയേഷ്യൻ](../hr/README.md) | [ചെക്ക്](../cs/README.md) | [ഡാനിഷ്](../da/README.md) | [ഡച്ച്](../nl/README.md) | [എസ്റ്റോണിയൻ](../et/README.md) | [ഫിന്നിഷ്](../fi/README.md) | [ഫ്രഞ്ച്](../fr/README.md) | [ജർമ്മൻ](../de/README.md) | [ഗ്രീക്ക്](../el/README.md) | [ഹീബ്രു](../he/README.md) | [ഹിന്ദി](../hi/README.md) | [ഹംഗേറിയൻ](../hu/README.md) | [ഇന്തോനേഷ്യൻ](../id/README.md) | [ഇറ്റാലിയൻ](../it/README.md) | [ജാപ്പനീസ്](../ja/README.md) | [കന്നഡ](../kn/README.md) | [ഖമർ](../km/README.md) | [കൊറിയൻ](../ko/README.md) | [ലിത്വാനിയൻ](../lt/README.md) | [മലായ്](../ms/README.md) | [മലയാളം](./README.md) | [മറാത്തി](../mr/README.md) | [നേപ്പാളി](../ne/README.md) | [നൈജീരിയൻ പിഡ്ജിൻ](../pcm/README.md) | [നോർവീജിയൻ](../no/README.md) | [പേർഷ്യൻ (ഫാർസി)](../fa/README.md) | [പോളിഷ്](../pl/README.md) | [പോർച്ചുഗീസ് (ബ്രസീൽ)](../pt-BR/README.md) | [പോർച്ചുഗീസ് (പോർച്ചുഗൽ)](../pt-PT/README.md) | [പഞ്ചാബി (ഗുർമുഖി)](../pa/README.md) | [റൊമാനിയൻ](../ro/README.md) | [റഷ്യൻ](../ru/README.md) | [സെർബിയൻ (സിറിലിക്)](../sr/README.md) | [സ്ലോവാക്](../sk/README.md) | [സ്ലോവേനിയൻ](../sl/README.md) | [സ്പാനിഷ്](../es/README.md) | [സ്വാഹിലി](../sw/README.md) | [സ്വീഡിഷ്](../sv/README.md) | [തഗാലോഗ് (ഫിലിപ്പിനോ)](../tl/README.md) | [തമിഴ്](../ta/README.md) | [തെലുങ്ക്](../te/README.md) | [തായ്](../th/README.md) | [തുർക്കിഷ്](../tr/README.md) | [ഉക്രേനിയൻ](../uk/README.md) | [ഉർദു](../ur/README.md) | [വിയറ്റ്നാമീസ്](../vi/README.md)

> **പ്രാദേശികമായി ക്ലോൺ ചെയ്യുന്നതാണ് ഇഷ്ടം?**
>
> ഈ റിപ്പോസിറ്ററിയിൽ 50-ലധികം ഭാഷകളിലെ വിവർത്തനങ്ങൾ ഉള്ളതിനാൽ ഡൗൺലോഡ് വലുപ്പം ഗണ്യമായി കൂടുന്നു. വിവർത്തനങ്ങളില്ലാതെ ക്ലോൺ ചെയ്യാൻ sparse checkout ഉപയോഗിക്കുക:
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
> ഇതിലൂടെ വളരെ വേഗത്തിലുള്ള ഡൗൺലോഡോടെ കോഴ്‌സ് പൂർത്തിയാക്കാൻ ആവശ്യമായതെല്ലാം നിങ്ങൾക്ക് ലഭിക്കും.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 പഠനസമൂഹത്തിന് സംഭാവന നൽകുക

നിങ്ങളെപ്പോലുള്ള പഠിതാക്കളുടെ സംഭാവനകളിലൂടെ ഈ പാഠ്യപദ്ധതി കൂടുതൽ ശക്തമാകുന്നു! അക്ഷരത്തെറ്റ് തിരുത്തുകയോ, കൂടുതൽ വ്യക്തമായ വിശദീകരണം നിർദേശിക്കുകയോ, പുതിയൊരു ഉദാഹരണം ചേർക്കുകയോ ആകട്ടെ, നിങ്ങളുടെ സംഭാവനകൾ മറ്റ് തുടക്കക്കാർക്ക് വിജയിക്കാൻ സഹായിക്കുന്നു.

Microsoft Valued Professional-ന് നന്ദി [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) കോഡ് സാമ്പിളുകൾ സംഭാവന ചെയ്തതിന്.

സംഭാവനാ പ്രക്രിയ സ്വാഗതാർഹവും പിന്തുണയുള്ളതുമാകുന്ന രീതിയിലാണ് രൂപകൽപ്പന ചെയ്തിരിക്കുന്നത്. മിക്ക സംഭാവനകൾക്കും Contributor License Agreement (CLA)ആവശ്യമാണ്; എന്നാൽ ഓട്ടോമേറ്റഡ് ടൂളുകൾ ഈ പ്രക്രിയയിൽ നിങ്ങളെ സുഗമമായി നയിക്കും.

## 📜 ഓപ്പൺ സോഴ്‌സ് പഠനം

ഈ മുഴുവൻ പാഠ്യപദ്ധതിയും MIT [ലൈസൻസിന്](../../LICENSE)കീഴിൽ ലഭ്യമാണ്; അതായത് നിങ്ങൾക്ക് ഇത് സ്വതന്ത്രമായി ഉപയോഗിക്കാനും പരിഷ്‌കരിക്കാനും പങ്കിടാനും കഴിയും. എല്ലായിടത്തുമുള്ള ഡെവലപ്പർമാർക്ക് MCP അറിവ് ലഭ്യമാക്കുക എന്ന ഞങ്ങളുടെ ദൗത്യത്തെ ഇത് പിന്തുണയ്ക്കുന്നു.
## 🤝 സംഭാവനാ മാർഗനിർദേശങ്ങൾ

ഈ പ്രോജക്റ്റ് സംഭാവനകളെയും നിർദേശങ്ങളെയും സ്വാഗതം ചെയ്യുന്നു. മിക്ക സംഭാവനകൾക്കും നിങ്ങൾ
Contributor License Agreement (CLA) അംഗീകരിക്കേണ്ടതുണ്ട്; അതിൽ നിങ്ങൾക്ക് അവകാശമുണ്ടെന്നും നിങ്ങൾ ഞങ്ങൾക്ക് യഥാർത്ഥത്തിൽ അനുവദിക്കുന്നുവെന്നും വ്യക്തമാക്കുന്നു
നിങ്ങളുടെ സംഭാവന ഉപയോഗിക്കാനുള്ള അവകാശങ്ങൾ. വിശദാംശങ്ങൾക്ക് സന്ദർശിക്കുക <https://cla.opensource.microsoft.com>.

ഒരു pull request സമർപ്പിക്കുമ്പോൾ, നിങ്ങൾ നൽകേണ്ടതുണ്ടോ എന്ന് CLA ബോട്ട് സ്വയമേവ നിർണയിക്കും
ഒരു CLA; കൂടാതെ PR-നെ അതിനനുസരിച്ച് അടയാളപ്പെടുത്തുകയും ചെയ്യും (ഉദാ., സ്റ്റാറ്റസ് പരിശോധന, കമന്റ്)ആണ്. നൽകിയിരിക്കുന്ന നിർദേശങ്ങൾ മാത്രം പിന്തുടരുക
ബോട്ട് നൽകുന്നവ. ഞങ്ങളുടെ CLA ഉപയോഗിക്കുന്ന എല്ലാ റിപ്പോകളിലും ഇത് ഒരിക്കൽ മാത്രം ചെയ്യേണ്ടതുണ്ട്.

ഈ പ്രോജക്റ്റ് സ്വീകരിച്ചിരിക്കുന്നത് [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/).
കൂടുതൽ വിവരങ്ങൾക്ക് കാണുക [Code of Conduct പതിവുചോദ്യങ്ങൾ](https://opensource.microsoft.com/codeofconduct/faq/) അല്ലെങ്കിൽ
ബന്ധപ്പെടുക [opencode@microsoft.com](mailto:opencode@microsoft.com) കൂടുതൽ ചോദ്യങ്ങളോ അഭിപ്രായങ്ങളോ ഉണ്ടെങ്കിൽ.

---

*MCP യാത്ര തുടങ്ങാൻ തയ്യാറാണോ? ആരംഭിക്കുക [മൊഡ്യൂൾ 00 - MCP-യിലേക്കുള്ള ആമുഖം](./00-Introduction/README.md) Model Context Protocol വികസനലോകത്തിലേക്കുള്ള നിങ്ങളുടെ ആദ്യ ചുവടുകൾ വയ്ക്കുക!*



## 🎒 മറ്റ് കോഴ്‌സുകൾ
ഞങ്ങളുടെ ടീം മറ്റ് കോഴ്‌സുകളും തയ്യാറാക്കുന്നു! ഇവയും പരിശോധിക്കുക:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![തുടക്കക്കാർക്കുള്ള LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![തുടക്കക്കാർക്കുള്ള LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![തുടക്കക്കാർക്കുള്ള LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / ഏജന്റുകൾ
[![തുടക്കക്കാർക്കുള്ള AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![തുടക്കക്കാർക്കുള്ള Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![തുടക്കക്കാർക്കുള്ള MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![തുടക്കക്കാർക്കുള്ള AI ഏജന്റുകൾ](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### ജനറേറ്റീവ് AI പരമ്പര
[![തുടക്കക്കാർക്കുള്ള ജനറേറ്റീവ് AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ജനറേറ്റീവ് AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![ജനറേറ്റീവ് AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![ജനറേറ്റീവ് AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### അടിസ്ഥാന പഠനം
[![തുടക്കക്കാർക്കുള്ള ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![തുടക്കക്കാർക്കുള്ള ഡാറ്റാ സയൻസ്](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![തുടക്കക്കാർക്കുള്ള AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![തുടക്കക്കാർക്കുള്ള സൈബർ സുരക്ഷ](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![തുടക്കക്കാർക്കുള്ള വെബ് വികസനം](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![തുടക്കക്കാർക്കുള്ള IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![തുടക്കക്കാർക്കുള്ള XR വികസനം](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot പരമ്പര
[![AI സഹായത്തോടെയുള്ള പ്രോഗ്രാമിംഗിനുള്ള Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C-യ്ക്കുള്ള Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot സാഹസികത](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->