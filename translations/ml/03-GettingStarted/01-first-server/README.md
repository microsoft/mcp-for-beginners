# MCP ഉപയോഗിച്ച് തുടങ്ങാം

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**നില:** തുടക്കക്കാർ. **ആസൂത്രിത സമയം:** സജ്ജീകരണ സമയം ഒഴികെ 45–90 മിനിറ്റ്.
**മുൻവ്യവസ്ഥ:** [അടിസ്ഥാന ആശയങ്ങൾ](../../01-CoreConcepts/README.md) കൂടാതെ അടിസ്ഥാന
നിങ്ങൾ തിരഞ്ഞെടുത്ത ഭാഷയിലെ പ്രോഗ്രാമിംഗ്.

**പഠനയാത്ര:** [മുൻപത്തെത്: അടിസ്ഥാന ആശയങ്ങൾ](../../01-CoreConcepts/README.md) |
[അടുത്തത്: ഒരു ക്ലയന്റ് സൃഷ്ടിക്കുക](../02-client/README.md).

Model Context Protocol-ലേക്കുള്ള നിങ്ങളുടെ ആദ്യ ചുവടുകളിലേക്ക് സ്വാഗതം (MCP)! നിങ്ങൾ MCP-യിൽ പുതുമുഖമാണെങ്കിലും അല്ലെങ്കിൽ അറിവ് കൂടുതൽ ആഴത്തിലാക്കാൻ ആഗ്രഹിക്കുന്നുവെങ്കിലും, ആവശ്യമായ സജ്ജീകരണവും വികസന പ്രക്രിയയും ഈ ഗൈഡ് നിങ്ങളെ പരിചയപ്പെടുത്തും. AI മോഡലുകളും ആപ്ലിക്കേഷനുകളും തമ്മിൽ തടസ്സമില്ലാത്ത സംയോജനം MCP എങ്ങനെ സാധ്യമാക്കുന്നു എന്ന് നിങ്ങൾ കണ്ടെത്തുകയും, MCP അധിഷ്ഠിത പരിഹാരങ്ങൾ നിർമ്മിക്കാനും പരീക്ഷിക്കാനും നിങ്ങളുടെ പരിസരം വേഗത്തിൽ തയ്യാറാക്കാൻ പഠിക്കുകയും ചെയ്യും.

> ചുരുക്കത്തിൽ; നിങ്ങൾ AI ആപ്പുകൾ നിർമ്മിക്കുന്നുവെങ്കിൽ, നിങ്ങളുടെ LLM-ലേക്ക് ടൂളുകളും മറ്റ് വിഭവങ്ങളും ചേർക്കാമെന്ന് അറിയാം (വലിയ ഭാഷാ മോഡൽ)ഇതിലൂടെ LLM-ന് കൂടുതൽ അറിവ് ലഭിക്കും. എന്നാൽ ആ ടൂളുകളും വിഭവങ്ങളും ഒരു സെർവറിൽ സ്ഥാപിച്ചാൽ, ആപ്പിനും സെർവറിന്റെ കഴിവുകൾക്കും/LLM ഇല്ലാതെയും

## അവലോകനം

ഒരു അടിസ്ഥാന MCP സെർവർ നിർമ്മിക്കുകയും പരീക്ഷിക്കുകയും ചെയ്യുന്നതിലൂടെ ഈ പാഠം നിങ്ങളെ നയിക്കുന്നു.
അടുത്ത പാഠത്തിൽ അതുമായി ബന്ധിപ്പിക്കുന്ന ഒരു ക്ലയന്റിനെ പരിചയപ്പെടുത്തുന്നു.

Model Context Protocol (MCP) LLM-കൾക്ക് ആപ്ലിക്കേഷനുകൾ സന്ദർഭം നൽകുന്ന രീതി മാനദണ്ഡമാക്കുന്ന ഒരു തുറന്ന പ്രോട്ടോക്കോളാണ്. AI ആപ്ലിക്കേഷനുകൾക്കുള്ള USB-C പോർട്ട് പോലെ MCP-യെ കരുതുക—വ്യത്യസ്ത ഡാറ്റാ ഉറവിടങ്ങളിലേക്കും ടൂളുകളിലേക്കും AI മോഡലുകളെ ബന്ധിപ്പിക്കാൻ ഇത് ഒരു മാനദണ്ഡപ്പെടുത്തിയ മാർഗം നൽകുന്നു.

## പഠനലക്ഷ്യങ്ങൾ

ഈ പാഠത്തിന്റെ അവസാനം നിങ്ങൾക്ക് ചെയ്യാനാകുന്നത്:

- C-യിൽ MCP-ക്കായുള്ള വികസന പരിസരങ്ങൾ സജ്ജമാക്കുക#, Java, Python, TypeScript, Rust എന്നിവയിൽ
- ഭാഷാ-നിർദ്ദിഷ്ട ടൂളുകളും വിഭവങ്ങളും ഉപയോഗിച്ച് ഒരു പ്രാദേശിക MCP സെർവർ നിർമ്മിക്കുക
- സെർവർ പരീക്ഷിക്കുകയും സാധാരണ സജ്ജീകരണ പ്രശ്നങ്ങൾ പരിഹരിക്കുകയും ചെയ്യുക

## നിങ്ങളുടെ MCP പരിസരം സജ്ജമാക്കൽ

MCP-യിൽ പ്രവർത്തനം തുടങ്ങുന്നതിന് മുമ്പ്, നിങ്ങളുടെ വികസന പരിസരം തയ്യാറാക്കുകയും അടിസ്ഥാന പ്രവർത്തനക്രമം മനസ്സിലാക്കുകയും ചെയ്യേണ്ടത് പ്രധാനമാണ്. MCP ഉപയോഗിച്ച് സുഗമമായി തുടങ്ങാൻ ആവശ്യമായ പ്രാരംഭ സജ്ജീകരണ ഘട്ടങ്ങളിലൂടെ ഈ വിഭാഗം നിങ്ങളെ നയിക്കും.

### മുൻവ്യവസ്ഥകൾ

MCP വികസനത്തിലേക്ക് കടക്കുന്നതിന് മുമ്പ്, ഇനിപ്പറയുന്നവ ഉറപ്പാക്കുക:

- **വികസന പരിസരം**: നിങ്ങൾ തിരഞ്ഞെടുത്ത ഭാഷയ്ക്ക് (C#, Java, Python, TypeScript, അല്ലെങ്കിൽ Rust)
- **IDE/എഡിറ്റർ**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm, അല്ലെങ്കിൽ ഏതെങ്കിലും ആധുനിക കോഡ് എഡിറ്റർ
- **പാക്കേജ് മാനേജർമാർ**: NuGet, Maven/Gradle, pip, npm/yarn, അല്ലെങ്കിൽ Cargo
- **API കീകൾ**: പ്രാദേശിക സെർവറിന് ആവശ്യമില്ല. AI-യെ വിളിക്കുന്ന ഉദാഹരണങ്ങൾക്ക്
  സേവന കീ ആവശ്യമായേക്കാം; അത് ഒരിക്കലും സോഴ്‌സ് കൺട്രോളിൽ കമ്മിറ്റ് ചെയ്യരുത്.

## അടിസ്ഥാന MCP സെർവർ ഘടന

ഒരു MCP സെർവറിൽ സാധാരണയായി ഉൾപ്പെടുന്നത്:

- **സെർവർ കോൺഫിഗറേഷൻ**: പോർട്ട്, പ്രാമാണീകരണം, മറ്റ് ക്രമീകരണങ്ങൾ സജ്ജമാക്കുക
- **വിഭവങ്ങൾ**: LLM-കൾക്ക് ലഭ്യമാക്കിയ ഡാറ്റയും സന്ദർഭവും
- **ടൂളുകൾ**: മോഡലുകൾക്ക് അഭ്യർത്ഥിക്കാവുന്ന പ്രവർത്തനക്ഷമത
- **പ്രോംപ്റ്റുകൾ**: ടെക്സ്റ്റ് സൃഷ്ടിക്കാനോ ക്രമീകരിക്കാനോ ഉള്ള ടെംപ്ലേറ്റുകൾ

ഈ അഭ്യാസത്തിൽ നിങ്ങൾ ഒരു സെർവർ സൃഷ്ടിക്കുകയും, ഒരു ടൂൾ രജിസ്റ്റർ ചെയ്യുകയും, അത് ആരംഭിച്ച്
അഭ്യർത്ഥനകൾ കൈകാര്യം ചെയ്യുകയും ചെയ്യും. TypeScript ഉദാഹരണം ഒരു അഭിവാദന വിഭവവും
കോഡ് അവലോകന പ്രോംപ്റ്റും രജിസ്റ്റർ ചെയ്യുന്നു.

### ഒരു അഭ്യർത്ഥനയും പ്രതികരണവും എങ്ങനെയിരിക്കും

SDK നിങ്ങൾക്കായി JSON-RPC പൊതിയൽ സൃഷ്ടിക്കുന്നു; എന്നാൽ ലോഗുകളോ Inspector ട്രേസുകളോ വായിക്കുമ്പോൾ
അത് തിരിച്ചറിയാൻ സഹായകരമാണ്. ഇതാ നിങ്ങൾ നിർമ്മിക്കുന്ന `tools/call` ടൂളിനുള്ള
`add` അഭ്യർത്ഥനയും അതിന്റെ ഫലവും. ഇതിന്റെ രൂപം
പാഠത്തിലെ [പങ്കിട്ട wire ട്രാൻസ്ക്രിപ്റ്റുമായി](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| ഫീൽഡ് | അർത്ഥം |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0 ഫ്രെയിമിംഗ്. ക്ലയന്റിന് അഭ്യർത്ഥനയുമായി പൊരുത്തപ്പെടുത്താനായി പ്രതികരണത്തിൽ അതേ `id` ഉൾപ്പെടുന്നു; വീണ്ടും ശ്രമിക്കുമ്പോൾ പുതിയ `id`. |
| `method`, `params.name`, `params.arguments` | എന്ത് ചെയ്യണം: ഈ ആർഗ്യുമെന്റുകളോടെ `add` ടൂൾ വിളിക്കുക. |
| `_meta` › `protocolVersion` | ഓരോ അഭ്യർത്ഥനയിലും നിർബന്ധമാണ്. പതിപ്പ് പിന്തുണയ്ക്കുന്നില്ലെങ്കിൽ സെർവർ `-32022` മറുപടി നൽകും. |
| `_meta` › `clientCapabilities` | ഓരോ അഭ്യർത്ഥനയിലും നിർബന്ധമാണ്; ശൂന്യമായാലും. മുൻ അഭ്യർത്ഥനകളിൽ നിന്ന് കഴിവുകൾ അനുമാനിക്കാൻ സെർവറുകൾ പാടില്ല. |
| `_meta` › `clientInfo` | ഐച്ഛികം. ക്ലയന്റുകൾ ഇത് അയയ്ക്കണം. ഇത് സ്വയം റിപ്പോർട്ട് ചെയ്തതും സ്ഥിരീകരിക്കാത്തതുമാണ്, അതിനാൽ സുരക്ഷാ തീരുമാനങ്ങൾക്ക് സെർവറുകൾ ഇത് ഉപയോഗിക്കരുത്. ക്രെഡൻഷ്യലുകൾ ഇവിടെ അല്ല, HTTP പോലുള്ള ട്രാൻസ്പോർട്ടിലാണ് കൈമാറേണ്ടത് `Authorization` ഹെഡറിൽ. |
| `result.resultType` | 2026-07-28-ലെ ഫലങ്ങളിൽ നിർബന്ധമാണ്. `complete` ഇത് അന്തിമ ഉത്തരമാണെന്ന് സൂചിപ്പിക്കുന്നു. |
| `result.content` | ടൂളിന്റെ ഔട്ട്പുട്ട്. പരാജയപ്പെട്ട ടൂൾ കോൾ പോലും ഒരു ഫലമാണ്; അതിൽ `isError: true`. |
| `result._meta` › `serverInfo` | ഐച്ഛികം. സെർവറുകൾ ഇത് അയയ്ക്കണം; ഇത് പോലെ സ്വയം റിപ്പോർട്ട് ചെയ്തതുമാണ് `clientInfo`. |

ഇതിന് മുമ്പ് `initialize` ഹാൻഡ്‌ഷേക്ക് ഇല്ല, സെഷൻ ഐഡിയും ഇല്ല: ഓരോ
അഭ്യർത്ഥനയും സ്വന്തം പതിപ്പും കഴിവുകളും വഹിക്കുന്നു. HTTP-യിൽ ഇതേ മൂല്യങ്ങൾ
ഇവിടെയും പ്രതിഫലിപ്പിക്കുന്നു `Mcp-Method`, `Mcp-Name`, കൂടാതെ `MCP-Protocol-Version`
ഹെഡറുകളിലും; അവയെക്കുറിച്ച് നിങ്ങൾക്ക് [HTTP സ്ട്രീമിംഗ്](../06-http-streaming/README.md).
ൽ പരിചയപ്പെടാം. ഓരോ അഭ്യർത്ഥനയിലുമുള്ള ഫീൽഡുകളുടെ പൂർണ്ണ പട്ടികയ്ക്ക്, കാണുക
[പൊതുവായ ഫീൽഡുകൾ: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## പരിശോധനയും ഡീബഗ്ഗിംഗും

നിങ്ങളുടെ MCP സെർവർ പരീക്ഷിക്കുന്നതിന് മുമ്പ്, ലഭ്യമായ ടൂളുകളും ഡീബഗ്ഗിംഗിനുള്ള മികച്ച രീതികളും മനസ്സിലാക്കേണ്ടത് പ്രധാനമാണ്. ഫലപ്രദമായ പരിശോധന സെർവർ പ്രതീക്ഷിച്ചതുപോലെ പ്രവർത്തിക്കുന്നുവെന്ന് ഉറപ്പാക്കുകയും പ്രശ്നങ്ങൾ വേഗത്തിൽ കണ്ടെത്തി പരിഹരിക്കാൻ സഹായിക്കുകയും ചെയ്യും. MCP നടപ്പാക്കൽ സാധൂകരിക്കുന്നതിനുള്ള ശുപാർശിത സമീപനങ്ങൾ താഴെക്കൊടുത്തിരിക്കുന്ന വിഭാഗം വിവരിക്കുന്നു.

സെർവറുകൾ പരീക്ഷിക്കാനും ഡീബഗ് ചെയ്യാനും സഹായിക്കുന്ന ടൂളുകൾ MCP നൽകുന്നു:

- **Inspector ടൂൾ**, ഈ ഗ്രാഫിക്കൽ ഇന്റർഫേസ് നിങ്ങളുടെ സെർവറുമായി ബന്ധിപ്പിച്ച് ടൂളുകളും പ്രോംപ്റ്റുകളും വിഭവങ്ങളും പരീക്ഷിക്കാൻ അനുവദിക്കുന്നു.
- **curl**, curl പോലുള്ള കമാൻഡ്-ലൈൻ ടൂൾ ഉപയോഗിച്ചോ HTTP കമാൻഡുകൾ സൃഷ്ടിച്ച് പ്രവർത്തിപ്പിക്കാവുന്ന മറ്റ് ക്ലയന്റുകൾ ഉപയോഗിച്ചോ സെർവറുമായി ബന്ധിപ്പിക്കാം.

### MCP Inspector ഉപയോഗിക്കൽ

വിസ്വൽ പരിശോധനാ ടൂളായ [MCP Inspector](https://github.com/modelcontextprotocol/inspector) ഇവ ചെയ്യാൻ സഹായിക്കുന്നു:

1. **സെർവറിന്റെ കഴിവുകൾ കണ്ടെത്തുക**: ലഭ്യമായ വിഭവങ്ങൾ, ടൂളുകൾ, പ്രോംപ്റ്റുകൾ എന്നിവ സ്വയമേവ കണ്ടെത്തുക
2. **ടൂൾ നിർവഹണം പരീക്ഷിക്കുക**: വ്യത്യസ്ത പാരാമീറ്ററുകൾ പരീക്ഷിച്ച് പ്രതികരണങ്ങൾ തത്സമയം കാണുക
3. **സെർവർ മെറ്റാഡാറ്റ കാണുക**: സെർവർ വിവരങ്ങൾ, സ്കീമകൾ, കോൺഫിഗറേഷനുകൾ എന്നിവ പരിശോധിക്കുക

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

ബിൽഡ് ചെയ്ത [TypeScript പരിഹാരത്തിൽ](./solution/typescript/README.md).
Inspector-ൽ ആധുനിക പ്രോട്ടോക്കോൾ കാലഘട്ടം തിരഞ്ഞെടുക്കുക; തുടർന്ന് സെർവറുമായി ബന്ധിപ്പിച്ച്
അതിന്റെ ടൂളുകൾ പട്ടികപ്പെടുത്തുക. നിങ്ങളുടെ npm രജിസ്ട്രിയിൽ പതിപ്പ് 2.18.0 ലഭ്യമല്ലെങ്കിൽ, കാണുക
ആ [Inspector പാഠം](../13-mcp-inspector/README.md#installation) ൽ വിവരിക്കുന്ന
ഔദ്യോഗിക റിലീസിനുള്ള പകരം മാർഗം.

ഈ പഴയ Inspector 0.8.0 സ്ക്രീൻഷോട്ട്, ബന്ധിപ്പിച്ച stdio സെർവറിനെ കാണിക്കുന്നു:
പച്ച നിറത്തിലുള്ള **ബന്ധിപ്പിച്ചു** എന്ന സൂചകം ദൃശ്യമാണ്. ഇതിന്റെ ലേഔട്ടും ടാബുകളും Inspector 2.18.0-ന്
മാതൃകയല്ല.

![ബന്ധിപ്പിച്ച stdio സെർവറും പച്ച നിറത്തിലുള്ള Connected സൂചകവും കാണിക്കുന്ന Inspector 0.8.0.](../../../../translated_images/ml/connected.73d1e042c24075d3.webp)

## സാധാരണ സജ്ജീകരണ പ്രശ്നങ്ങളും പരിഹാരങ്ങളും

| പ്രശ്നം | സാധ്യമായ പരിഹാരം |
|-------|-------------------|
| കണക്ഷൻ നിരസിച്ചു | സെർവർ പ്രവർത്തിക്കുന്നുണ്ടെന്നും പോർട്ട് ശരിയാണെന്നും പരിശോധിക്കുക |
| ടൂൾ നിർവഹണ പിശകുകൾ | പാരാമീറ്റർ സാധൂകരണവും പിശക് കൈകാര്യം ചെയ്യലും പരിശോധിക്കുക |
| പ്രാമാണീകരണം പരാജയപ്പെട്ടു | API കീകളും അനുമതികളും പരിശോധിക്കുക |
| സ്കീമ സാധൂകരണ പിശകുകൾ | പാരാമീറ്ററുകൾ നിർവചിച്ച സ്കീമയുമായി പൊരുത്തപ്പെടുന്നുവെന്ന് ഉറപ്പാക്കുക |
| സെർവർ ആരംഭിക്കുന്നില്ല | പോർട്ട് സംഘർഷമോ ആശ്രിത ഘടകങ്ങളുടെ അഭാവമോ പരിശോധിക്കുക |
| CORS പിശകുകൾ | ക്രോസ്-ഓറിജിൻ അഭ്യർത്ഥനകൾക്കായി ശരിയായ CORS ഹെഡറുകൾ ക്രമീകരിക്കുക |
| പ്രാമാണീകരണ പ്രശ്നങ്ങൾ | ടോക്കണിന്റെ സാധുതയും അനുമതികളും പരിശോധിക്കുക |

## പ്രാദേശിക വികസനം

പ്രാദേശിക വികസനത്തിൽ, ഒരു ക്ലയന്റിന് സെർവറിനെ സബ്‌പ്രോസസായി ആരംഭിച്ച്
സ്റ്റാൻഡേർഡ് ഇൻപുട്ട്, ഔട്ട്പുട്ട് വഴിയായി സന്ദേശങ്ങൾ കൈമാറാം (stdio)ൽ.
[TypeScript പരിഹാരം](./solution/typescript/README.md) അത് എങ്ങനെ നിർമ്മിക്കാമെന്ന് വിശദീകരിക്കുന്നു
പ്രവർത്തിപ്പിക്കാനും. ഇത് stdin-ൽ MCP സന്ദേശങ്ങൾക്കായി കാത്തിരിക്കുകയും HTTP പോർട്ട് തുറക്കാതിരിക്കുകയും ചെയ്യുന്നു;
ബ്രൗസർ URL ഉപയോഗിച്ച് ഇതിലേക്ക് ബന്ധിപ്പിക്കാൻ ശ്രമിക്കരുത്.

## നിങ്ങളുടെ ആദ്യ MCP സെർവർ നിർമ്മിക്കൽ

മുൻ പാഠത്തിൽ [അടിസ്ഥാന ആശയങ്ങൾ](../../01-CoreConcepts/README.md) പരിചയപ്പെട്ടു; ഇനി ആ അറിവ് പ്രയോഗിക്കേണ്ട സമയമാണ്.

### ഒരു സെർവറിന് ചെയ്യാനാകുന്നത്

കോഡ് എഴുതിത്തുടങ്ങുന്നതിന് മുമ്പ്, ഒരു സെർവറിന് ചെയ്യാനാകുന്ന കാര്യങ്ങൾ ഓർമ്മിപ്പിക്കാം:

ഉദാഹരണത്തിന്, ഒരു MCP സെർവറിന്:

- പ്രാദേശിക ഫയലുകളിലേക്കും ഡാറ്റാബേസുകളിലേക്കും പ്രവേശിക്കുക
- വിദൂര API-കളുമായി ബന്ധിപ്പിക്കുക
- കണക്കുകൂട്ടലുകൾ നടത്തുക
- മറ്റ് ടൂളുകളുമായും സേവനങ്ങളുമായും സംയോജിപ്പിക്കുക
- പരസ്പരപ്രവർത്തനത്തിനായി ഉപയോക്തൃ ഇന്റർഫേസ് നൽകുക

ശരി, ഇപ്പോൾ അതിലൂടെ എന്തൊക്കെ ചെയ്യാനാകുമെന്ന് നമുക്കറിയാം; കോഡിംഗ് തുടങ്ങാം.

## അഭ്യാസം: ഒരു സെർവർ സൃഷ്ടിക്കൽ

ഒരു ഭാഷ തിരഞ്ഞെടുത്ത് ഓരോ ഘട്ടത്തിലും അതിന്റെ വിഭാഗം പിന്തുടരുക. ഒരു സെർവർ സൃഷ്ടിക്കാൻ:

- MCP SDK ഇൻസ്റ്റാൾ ചെയ്യുക.
- ഒരു പ്രോജക്റ്റ് സൃഷ്ടിച്ച് അതിന്റെ ഘടന സജ്ജമാക്കുക.
- സെർവർ കോഡ് എഴുതുക.
- സെർവർ പരീക്ഷിക്കുക.

### -1- പ്രോജക്റ്റ് സൃഷ്ടിക്കുക

#### TypeScript

റിപ്പോസിറ്ററിയിൽ ഉൾപ്പെടുത്തിയിരിക്കുന്ന [TypeScript പരിഹാരം](solution/typescript/README.md)ഉപയോഗിക്കുക, അല്ലെങ്കിൽ പുതിയ ES module പ്രോജക്റ്റ് സൃഷ്ടിക്കുക:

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

Java-യ്ക്ക്, ഒരു Spring Boot പ്രോജക്റ്റ് സൃഷ്ടിക്കുക:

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

zip ഫയൽ എക്സ്ട്രാക്റ്റ് ചെയ്യുക:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

താഴെക്കൊടുത്തിരിക്കുന്ന പൂർണ്ണ കോൺഫിഗറേഷൻ നിങ്ങളുടെ *pom.xml* ഫയലിൽ ചേർക്കുക:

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

റിപ്പോസിറ്ററിയിൽ ഉൾപ്പെടുത്തിയിരിക്കുന്ന മാതൃകയിൽ Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0, Java 25 എന്നിവ ഉപയോഗിക്കുന്നു. snapshot അല്ലെങ്കിൽ milestone റിപ്പോസിറ്ററികൾ ആവശ്യമില്ല.
മാതൃകയിൽ snapshot അല്ലെങ്കിൽ milestone റിപ്പോസിറ്ററികൾ ആവശ്യമില്ല.

സ്വയം ഉൾക്കൊള്ളുന്ന ആധുനിക പ്രോട്ടോക്കോൾ തിരഞ്ഞെടുക്കുക; ഇത് ഇവിടെ സേവനം നൽകുന്നു `/mcp`,
*src/main/resources/application.properties*. ഒരു ട്രാൻസ്പോർട്ട്
സ്ഥിരസ്ഥിതിയെ ആശ്രയിക്കുകയോ പകരം പഴയ സെഷൻ-അധിഷ്ഠിത Streamable HTTP മോഡ് ഉപയോഗിക്കുകയോ ചെയ്യരുത്:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

പ്രാദേശിക HTTP സെർവറിനായി, റിപ്പോസിറ്ററിയിൽ ഉൾപ്പെടുത്തിയിരിക്കുന്ന
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
നിങ്ങളുടെ പ്രോജക്റ്റിലെ അതേ പാക്കേജ് പാതയിലേക്ക് പകർത്തുക. ഇത് ലൂപ്പ്‌ബാക്ക് പ്രവേശനത്തിനായുള്ള Host, Origin ഹെഡറുകൾ സാധൂകരിക്കുന്നു. ഈ സെർവർ പ്രാദേശിക ഉദാഹരണമാണ്; സുരക്ഷിതമായ വിദൂര
വിന്യാസമല്ല.
വിന്യാസമല്ല.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- ആശ്രിത ഘടകങ്ങൾ ചേർക്കുക

ഇപ്പോൾ പ്രോജക്റ്റ് സൃഷ്ടിച്ചുകഴിഞ്ഞു; അടുത്തതായി ആശ്രിത ഘടകങ്ങൾ ചേർക്കാം:

#### TypeScript

Node.js 26.14.0 LTS ഉപയോഗിക്കുക. വിഭജിച്ച SDK ഇൻസ്റ്റാൾ ചെയ്യുക; പഴയ ഏകശിലാ പാക്കേജ് വേണ്ട:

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

macOS അല്ലെങ്കിൽ Linux-ൽ, പരിസരം സജീവമാക്കാൻ `source venv/bin/activate`
പകരം ഇത് ഉപയോഗിക്കുക.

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

### -3- പ്രോജക്റ്റ് ഫയലുകൾ സൃഷ്ടിക്കുക

#### TypeScript

ഈ [പരിഹാര പാക്കേജിൽ](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) പുനരുത്പാദിപ്പിക്കാവുന്ന lockfile-ഉം build സ്ക്രിപ്റ്റുകളും ഉൾപ്പെടുന്നു. അതിന്റെ `tsconfig.json`ഉപയോഗിക്കുക, `src/index.ts`ഉണ്ടാക്കുക, പിന്നെ ഇതുപയോഗിച്ച് build ചെയ്യുക `npm run build`.

#### Python

നിങ്ങളുടെ എഡിറ്ററിൽ *server.py* എന്ന പേരിൽ ഒരു ഫയൽ സൃഷ്ടിക്കുക.

#### .NET

ആവശ്യമായ NuGet പാക്കേജുകൾ ഇൻസ്റ്റാൾ ചെയ്യുക (ഈ പാഠം .NET 10 SDK ഉപയോഗിക്കുന്നു):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Java Spring Boot പ്രോജക്റ്റുകൾക്കായി, പ്രോജക്റ്റ് ഘടന സ്വയമേവ സൃഷ്ടിക്കപ്പെടും.

#### Rust

Rust-ൽ, ഒരു *src/main.rs* ഫയൽ സ്ഥിരസ്ഥിതിയായി സൃഷ്ടിക്കപ്പെടും; ഇത് പ്രവർത്തിപ്പിക്കുമ്പോൾ `cargo init`. ഫയൽ തുറന്ന് സ്ഥിരസ്ഥിതി കോഡ് ഇല്ലാതാക്കുക.

### -4- സെർവർ കോഡ് സൃഷ്ടിക്കുക

#### TypeScript

ആധുനിക സെർവറും സേവനം നൽകുന്ന എൻട്രിയും ഇമ്പോർട്ട് ചെയ്യുക. രജിസ്ട്രേഷനുകൾ ഒരു ഫാക്ടറിയിൽ ഉൾപ്പെടുത്തുക; സേവന എൻട്രി കണ്ടെത്തൽ, ഓരോ അഭ്യർത്ഥനയിലുമുള്ള മെറ്റാഡാറ്റ, വയർ ഫല ഫീൽഡുകൾ എന്നിവ ചേർക്കുന്നു.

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

Java-യ്ക്കായി, പ്രധാന സെർവർ ഘടകങ്ങൾ സൃഷ്ടിക്കുക. ആദ്യം, പ്രധാന ആപ്ലിക്കേഷൻ ക്ലാസ് മാറ്റുക:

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

കാൽക്കുലേറ്റർ സേവനം സൃഷ്ടിക്കുക *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>ഐച്ഛിക Java ഡയഗ്നോസ്റ്റിക് ഘടകങ്ങൾ</summary>

ഈ കൂട്ടിച്ചേർക്കലുകൾ സെർവറിനെ
പ്രൊഡക്ഷൻ ഉപയോഗത്തിനായി സുരക്ഷിതമാക്കുന്നില്ല; വിദൂര വിന്യാസത്തിന് അധിക നിയന്ത്രണങ്ങൾ ആവശ്യമാണ്.

ഒരു സ്റ്റാർട്ടപ്പ് കോൺഫിഗറേഷൻ സൃഷ്ടിക്കുക *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

ഒരു ഹെൽത്ത് കൺട്രോളർ സൃഷ്ടിക്കുക *src/main/java/com/mcp/microsoft/sample/server/controller/HealthController.java*:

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

ഒരു എക്സെപ്ഷൻ ഹാൻഡ്‌ലർ സൃഷ്ടിക്കുക *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

ഒരു ഇഷ്ടാനുസൃത ബാനർ സൃഷ്ടിക്കുക *src/main/resources/banner.txt*:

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

ഇനിപ്പറയുന്ന കോഡ് ഫയലിന്റെ മുകളിൽ ചേർക്കുക *src/main.rs* ഫയൽ. നിങ്ങളുടെ MCP സെർവറിനാവശ്യമായ ലൈബ്രറികളും മൊഡ്യൂളുകളും ഇത് ഇംപോർട്ട് ചെയ്യുന്നു.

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

രണ്ട് സംഖ്യകൾ കൂട്ടാൻ കഴിയുന്ന ലളിതമായ ഒന്നായിരിക്കും കാൽക്കുലേറ്റർ സെർവർ. കാൽക്കുലേറ്റർ അഭ്യർത്ഥനയെ പ്രതിനിധീകരിക്കാൻ ഒരു struct സൃഷ്ടിക്കാം.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

അടുത്തതായി, കാൽക്കുലേറ്റർ സെർവറിനെ പ്രതിനിധീകരിക്കാൻ ഒരു struct സൃഷ്ടിക്കുക. ഉപകരണങ്ങൾ രജിസ്റ്റർ ചെയ്യാൻ ഉപയോഗിക്കുന്ന ടൂൾ റൂട്ടർ ഈ struct-ൽ ഉണ്ടായിരിക്കും.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

ഇപ്പോൾ, നമുക്ക് `Calculator` struct നടപ്പിലാക്കി സെർവറിന്റെ പുതിയൊരു ഇൻസ്റ്റൻസ് സൃഷ്ടിക്കുകയും സെർവർ വിവരങ്ങൾ നൽകുന്നതിനായി സെർവർ ഹാൻഡ്‌ലർ നടപ്പിലാക്കുകയും ചെയ്യാം.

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

അവസാനമായി, സെർവർ ആരംഭിക്കുന്നതിന് പ്രധാന ഫംഗ്ഷൻ നടപ്പിലാക്കണം. ഈ ഫംഗ്ഷൻ `Calculator` struct-ന്റെ ഒരു ഇൻസ്റ്റൻസ് സൃഷ്ടിച്ച് സ്റ്റാൻഡേർഡ് ഇൻപുട്ട്/ഔട്ട്പുട്ടിലൂടെ അത് സേവിക്കും.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

സെർവർ ഇപ്പോൾ തന്നെക്കുറിച്ചുള്ള അടിസ്ഥാന വിവരങ്ങൾ നൽകാൻ സജ്ജമാണ്. അടുത്തതായി, കൂട്ടൽ നടത്താനുള്ള ഒരു ടൂൾ ചേർക്കാം.

### -5- ഒരു ടൂളും ഒരു റിസോഴ്‌സും ചേർക്കൽ

ഇനിപ്പറയുന്ന കോഡ് ചേർത്ത് ഒരു ടൂളും ഒരു റിസോഴ്‌സും ചേർക്കുക:

#### TypeScript

ഫാക്ടറിയിൽ, പൂർണ്ണമായ സ്കീമയുള്ള ഒരു ടൂളും റിസോഴ്‌സ് ടെംപ്ലേറ്റും രജിസ്റ്റർ ചെയ്യുക:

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

ടൂൾ ഫലങ്ങളിൽ അടങ്ങിയിരിക്കുന്നത് `content`; റിസോഴ്‌സ് ഫലങ്ങളിൽ അടങ്ങിയിരിക്കുന്നത് `contents`. SDK ചേർക്കുന്നത് `resultType: "complete"` വയർ അതിർത്തിയിൽ.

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

മുകളിലെ കോഡിൽ നമ്മൾ ചെയ്തത്:

- ഒരു ടൂൾ നിർവചിച്ചു `add` പാരാമീറ്ററുകൾ സ്വീകരിക്കുന്ന `a` കൂടാതെ `b`ഇവ രണ്ടും പൂർണ്ണസംഖ്യകളാണ്.
- എന്ന പേരിൽ ഒരു റിസോഴ്‌സ് സൃഷ്ടിച്ചു `greeting` പാരാമീറ്റർ സ്വീകരിക്കുന്ന `name`.

#### .NET

ഇത് നിങ്ങളുടെ Program.cs ഫയലിൽ ചേർക്കുക:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

മുൻ ഘട്ടത്തിൽത്തന്നെ ടൂളുകൾ സൃഷ്ടിച്ചിട്ടുണ്ട്.

#### Rust

ഇതിനുള്ളിൽ ഒരു പുതിയ ടൂൾ ചേർക്കുക `impl Calculator` ബ്ലോക്കിൽ:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- അന്തിമ കോഡ്

സെർവർ ആരംഭിക്കുന്നതിന് ആവശ്യമായ അവസാന കോഡ് കൂടി ചേർക്കാം:

#### TypeScript

പഴയ കണക്ഷൻ കൈകൊണ്ട് വയറുചെയ്യുന്നതിന് പകരം ഫാക്ടറി സെർവ് ചെയ്യുക. പൂർത്തിയാക്കുക `src/index.ts`:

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

ഇനിപ്പറയുന്ന ഉള്ളടക്കത്തോടെ ഒരു Program.cs ഫയൽ സൃഷ്ടിക്കുക:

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

നിങ്ങളുടെ പൂർണ്ണമായ പ്രധാന ആപ്ലിക്കേഷൻ ക്ലാസ് ഇങ്ങനെയായിരിക്കണം:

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

Rust സെർവറിന്റെ അന്തിമ കോഡ് ഇങ്ങനെയായിരിക്കണം:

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

### -7- സെർവർ പരീക്ഷിക്കുക

ഇനിപ്പറയുന്ന കമാൻഡ് ഉപയോഗിച്ച് സെർവർ ആരംഭിക്കുക:

#### TypeScript

ക്ലയന്റിനെ ബന്ധിപ്പിക്കുന്നതിന് മുമ്പ് ബിൽഡ് ചെയ്യുക:

```sh
npm run build
```

`npm start` stdin-ൽ JSON-RPC-യ്ക്കായി കാത്തിരിക്കുന്നു. ക്ലയന്റോ Inspector-ഓ സാധാരണയായി ഈ പ്രോസസ്സ് സ്വയം ആരംഭിക്കും.

#### Python

```sh
mcp run server.py
```

സെർവർ stdio വഴി ഒരു ക്ലയന്റിനായി കാത്തിരിക്കുന്നു. ആരംഭിക്കുന്നതിന് മുമ്പ് Ctrl+C അമർത്തി ഇത് നിർത്തുക
സ്വന്തം സെർവർ പ്രോസസ്സ് ആരംഭിക്കുന്ന Inspector.

#### .NET

പ്രോജക്റ്റ് ഡയറക്ടറിയിൽ നിന്ന്:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

സെർവർ ഫോർമാറ്റ് ചെയ്യാനും പ്രവർത്തിപ്പിക്കാനും ഇനിപ്പറയുന്ന കമാൻഡുകൾ പ്രവർത്തിപ്പിക്കുക:

```sh
cargo fmt
cargo run
```

### -8- ഇൻസ്പെക്ടർ ഉപയോഗിച്ച് പ്രവർത്തിപ്പിക്കൽ

നിങ്ങളുടെ സെർവർ ആരംഭിക്കാനും അത് പ്രവർത്തിക്കുന്നുണ്ടോ എന്ന് പരിശോധിക്കാൻ അതുമായി ഇടപഴകാനും കഴിയുന്ന മികച്ചൊരു ടൂളാണ് ഇൻസ്പെക്ടർ. നമുക്ക് ഇത് ആരംഭിക്കാം:

> [!NOTE]
> നിങ്ങളുടെ പ്രത്യേക റൺടൈം ഉപയോഗിച്ച് സെർവർ പ്രവർത്തിപ്പിക്കാനുള്ള കമാൻഡ് അടങ്ങിയിരിക്കുന്നതിനാൽ "command" ഫീൽഡിൽ ഇത് വ്യത്യസ്തമായി കാണപ്പെട്ടേക്കാം/

#### TypeScript

ആധുനിക ഡിസ്കവറി പ്രവർത്തനക്ഷമമാക്കി Inspector 2.18.0 പ്രവർത്തിപ്പിക്കുക:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

പ്രോട്ടോക്കോൾ കാലഘട്ടം തിരഞ്ഞെടുക്കുക **modern** Inspector UI-യിലും. ഒരു ക്ലയന്റ് പിൻ ചെയ്യേണ്ടത് `2026-07-28`; SDK ക്ലയന്റിന്റെ ഡിഫോൾട്ട് legacy ആണ്.

#### Python

അടങ്ങിയിരിക്കുന്ന ഡയറക്ടറിയിൽ നിന്ന് `server.py`, പിൻ ചെയ്ത Inspector ആരംഭിക്കുക:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

സ്ക്രിപ്റ്റുകൾ പ്രവർത്തിപ്പിക്കാനുള്ള കമാൻഡുകളും ആർഗ്യുമെന്റുകളും ക്രമീകരിക്കാൻ അനുവദിക്കുന്ന ഒരു ടൂളോ IDE-യോ നിങ്ങൾ ഉപയോഗിക്കുന്നുവെങ്കിൽ, 
സജ്ജീകരിക്കാൻ മറക്കരുത് `python` ഫീൽഡിൽ `Command` ഇങ്ങനെ `server.py` ആയി `Arguments`. ഇത് സ്ക്രിപ്റ്റ് ശരിയായി പ്രവർത്തിക്കുന്നുവെന്ന് ഉറപ്പാക്കുന്നു.

#### .NET

പ്രോജക്റ്റ് ഡയറക്ടറിയിൽ നിന്ന്:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

നിങ്ങളുടെ കാൽക്കുലേറ്റർ സെർവർ പ്രവർത്തിക്കുന്നുണ്ടെന്ന് ഉറപ്പാക്കിയ ശേഷം Inspector ആരംഭിക്കുക:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Inspector വെബ് ഇന്റർഫേസിൽ:

1. ട്രാൻസ്‌പോർട്ട് തരമായി "Streamable HTTP" തിരഞ്ഞെടുക്കുക
2. URL ഇങ്ങനെ സജ്ജീകരിക്കുക: `http://127.0.0.1:8080/mcp`
3. "Connect" ക്ലിക്ക് ചെയ്യുക

താഴെ കാണുന്ന പഴയ Inspector 0.10.2 സ്ക്രീൻഷോട്ട് ഒരു ടൂൾ ഫലം വ്യക്തമാക്കുന്നു. അത്
നിലവിലെ Java സജ്ജീകരണമല്ല, ഒഴിവാക്കിയ HTTP+SSE ട്രാൻസ്‌പോർട്ടാണ് കാണിക്കുന്നത്.

![പഴയ HTTP+SSE വഴി ഒരു വിഭജനഫലം കാണിക്കുന്ന Inspector 0.10.2.](../../../../translated_images/ml/tool.163d33e3ee307e20.webp)

അടുത്തതായി, സെർവറുമായി ഇടപഴകുക.

അടുത്ത രണ്ട് സ്ക്രീൻഷോട്ടുകൾ വ്യത്യസ്തമായ stdio സെർവറുള്ള Inspector 0.8.0 ആണ് കാണിക്കുന്നത്.
അവ കണക്ഷൻ നില മാത്രമാണ് വ്യക്തമാക്കുന്നത്; Java കോൺഫിഗറേഷനോ
നിലവിലെ Inspector ലേഔട്ടോ അല്ല.

![കണക്റ്റ് ചെയ്യാത്ത stdio സെർവറും Connect ബട്ടണും കാണിക്കുന്ന Inspector 0.8.0.](../../../../translated_images/ml/connect.141db0b2bd05f096.webp)

1. സെർവറിലേക്ക് കണക്റ്റ് ചെയ്യുക. താഴെയുള്ള പഴയ സ്ക്രീൻഷോട്ട് പച്ചനിറത്തിലുള്ള
   **കണക്റ്റ് ചെയ്‌തു** സൂചകം കാണിക്കുന്നു.

   ![കണക്റ്റ് ചെയ്‌ത stdio സെർവറും പച്ചനിറത്തിലുള്ള Connected സൂചകവും കാണിക്കുന്ന Inspector 0.8.0.](../../../../translated_images/ml/connected.73d1e042c24075d3.webp)

1. തിരഞ്ഞെടുക്കുക **ടൂളുകൾ**, ടൂളുകളുടെ പട്ടിക കാണിക്കാൻ, തിരഞ്ഞെടുക്കുക `add`, പാരാമീറ്റർ മൂല്യങ്ങൾ നൽകുക.

   താഴെയുള്ള പഴയ stdio സ്ക്രീൻഷോട്ട് ഒരു `add` ഫലം വ്യക്തമാക്കുന്നു:

   ![7, 9 എന്നീ ഇൻപുട്ടുകളും 16 എന്ന ഫലവും കാണിക്കുന്ന Inspector 0.8.0.](../../../../translated_images/ml/ran-tool.a5a6ee878c1369ec.webp)

അഭിനന്ദനങ്ങൾ, നിങ്ങളുടെ ആദ്യ സെർവർ സൃഷ്ടിക്കുകയും പ്രവർത്തിപ്പിക്കുകയും ചെയ്തു!

#### Rust

MCP Inspector CLI ഉപയോഗിച്ച് Rust സെർവർ പ്രവർത്തിപ്പിക്കാൻ, ഇനിപ്പറയുന്ന കമാൻഡ് ഉപയോഗിക്കുക:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### ഔദ്യോഗിക SDK-കൾ

MCP ഒന്നിലധികം ഭാഷകൾക്കായി ഔദ്യോഗിക SDK-കൾ നൽകുന്നു:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoft-ുമായി സഹകരിച്ച് പരിപാലിക്കുന്നത്
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Spring AI-യുമായി സഹകരിച്ച് പരിപാലിക്കുന്നത്
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - ഔദ്യോഗിക TypeScript ഇംപ്ലിമെന്റേഷൻ
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - ഔദ്യോഗിക Python ഇംപ്ലിമെന്റേഷൻ
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - ഔദ്യോഗിക Kotlin ഇംപ്ലിമെന്റേഷൻ
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AI-യുമായി സഹകരിച്ച് പരിപാലിക്കുന്നത്
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - ഔദ്യോഗിക Rust ഇംപ്ലിമെന്റേഷൻ

## പ്രധാന കാര്യങ്ങൾ

- ഭാഷാ-നിർദ്ദിഷ്ട SDK-കൾ ഉപയോഗിച്ച് MCP വികസന പരിസരം സജ്ജമാക്കുന്നത് എളുപ്പമാണ്
- വ്യക്തമായ സ്കീമകളുള്ള ടൂളുകൾ സൃഷ്ടിക്കുകയും രജിസ്റ്റർ ചെയ്യുകയും ചെയ്യുന്നതാണ് MCP സെർവറുകൾ നിർമ്മിക്കുന്നതിൽ ഉൾപ്പെടുന്നത്
- വിശ്വസനീയമായ MCP ഇംപ്ലിമെന്റേഷനുകൾക്ക് പരിശോധനയും ഡീബഗ്ഗിംഗും അനിവാര്യമാണ്

## നിങ്ങളുടെ അറിവ് പരിശോധിക്കുക

ഒരു ക്ലയന്റ് സെർവർ ടൂളിനെ വിളിക്കുമ്പോൾ എന്താണ് സംഭവിക്കുന്നത്? സെർവർ ടൂൾ
ഹാൻഡ്‌ലർ പ്രവർത്തിപ്പിച്ച് അതിന്റെ ഫലം ക്ലയന്റിന് തിരികെ നൽകുന്നു. സുരക്ഷിതമായ ഒരു ഹാൻഡ്‌ലർ അതിന്റെ ഇൻപുട്ടുകൾ
സാധൂകരിക്കണം.

## സാമ്പിളുകൾ

- [Java കാൽക്കുലേറ്റർ](../samples/java/calculator/README.md)
- [.NET കാൽക്കുലേറ്റർ](../../../../03-GettingStarted/samples/csharp)
- [JavaScript കാൽക്കുലേറ്റർ](../samples/javascript/README.md)
- [TypeScript കാൽക്കുലേറ്റർ](../samples/typescript/README.md)
- [Python കാൽക്കുലേറ്റർ](../../../../03-GettingStarted/samples/python)
- [Rust കാൽക്കുലേറ്റർ](../../../../03-GettingStarted/samples/rust)

## അസൈൻമെന്റ്

നിങ്ങൾക്ക് ഇഷ്ടമുള്ള ഒരു ടൂളുള്ള ലളിതമായ MCP സെർവർ സൃഷ്ടിക്കുക:

1. നിങ്ങൾക്ക് ഇഷ്ടമുള്ള ഭാഷയിൽ ടൂൾ നടപ്പിലാക്കുക (.NET, Java, Python, TypeScript, അല്ലെങ്കിൽ Rust).
2. ഇൻപുട്ട് പാരാമീറ്ററുകളും മടക്കിനൽകുന്ന മൂല്യങ്ങളും നിർവചിക്കുക.
3. സെർവർ ഉദ്ദേശിച്ചതുപോലെ പ്രവർത്തിക്കുന്നുവെന്ന് ഉറപ്പാക്കാൻ ഇൻസ്പെക്ടർ ടൂൾ പ്രവർത്തിപ്പിക്കുക.
4. വിവിധ ഇൻപുട്ടുകൾ ഉപയോഗിച്ച് ഇംപ്ലിമെന്റേഷൻ പരീക്ഷിക്കുക.

## പരിഹാരം

[പരിഹാരം](./solution/README.md)

## കൂടുതൽ വിഭവങ്ങൾ

- [Azure-ൽ Model Context Protocol ഉപയോഗിച്ച് ഏജന്റുകൾ നിർമ്മിക്കുക](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## അടുത്തത്

അടുത്തത്: [MCP ക്ലയന്റുകൾ ഉപയോഗിച്ച് തുടങ്ങുക](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->