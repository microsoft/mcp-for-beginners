# വർക്ക്‌ഷോപ്പ് സെർവറുകൾ പരിശോധിക്കുക

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector ഒരു സെർവറിന്റെ പട്ടികപ്പെടുത്താനും വിളിക്കാനും കഴിയുന്ന ഐച്ഛിക ക്ലയന്റാണ്
ശേഷികൾ. ഇത് ഉപയോഗിക്കുക [ലാബുകൾ 2–4](../README.md#learning-path) ശേഷം
മൊഡ്യൂളിന്റെ Python പരിസ്ഥിതി ഇൻസ്റ്റാൾ ചെയ്തതിന് ശേഷം. Inspector-ന് നിങ്ങൾക്ക് ആവശ്യമുള്ളത് **2.18.0**,
Node.js **26.14.0 LTS**, Git, കൂടാതെ സോഴ്‌സ് റിപ്പോസിറ്ററിയിലേക്കും npm-ലേക്കുമുള്ള ആക്‌സസ്.
Inspector-നെ Python സെർവറുകളുടെ റൺടൈം ഡിപെൻഡൻസികളിൽ നിന്ന് വേർതിരിച്ച് സൂക്ഷിക്കുക.
മാറ്റാനാകാത്ത ഈ പതിപ്പിലുള്ള ഔദ്യോഗിക സോഴ്‌സാണ് ഈ നടപടിക്രമം ഉപയോഗിക്കുന്നത്
`20660ba5501e9a2637f46301782fdb4c595cad7e`, എന്ന ടാഗോടെ `2.18.0`.

ഈ സോഴ്‌സ് ബിൽഡ്, പൊരുത്തപ്പെടുന്ന Inspector പാക്കേജ് രജിസ്ട്രിയിൽ ലഭ്യമാകുന്നതിനെ ആശ്രയിക്കുന്നത് ഒഴിവാക്കുന്നു.
ഡിപെൻഡൻസി അവലോകനമോ ഇൻസ്റ്റാളേഷനോ പരാജയപ്പെട്ടാൽ, പഴയ Inspector ഉപയോഗിച്ച് പകരംവെക്കാതെ തുടരുന്നതിന് മുമ്പ് പ്രശ്നം പരിഹരിക്കുക.
മുന്നോട്ട് പോകുക.

## ഔദ്യോഗിക CLI ബിൽഡ് ചെയ്യുക

PowerShell-ൽ Module 10 ഡയറക്ടറിയിൽ നിന്ന് പ്രവർത്തിപ്പിക്കുക. നിങ്ങളുടെ Windows ചെക്ക്ഔട്ട്
പരമാവധി പാത്ത് പരിധിയോട് അടുക്കുകയാണെങ്കിൽ, പകരം ചെറിയ ചെക്ക്ഔട്ട് പാത്ത് ഉപയോഗിക്കുക:

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

ഇത് പ്രതീക്ഷിക്കുക `2.18.0`. സോഴ്‌സ് പതിപ്പ് മാറ്റമില്ലാതെ തുടരുന്നു. വ്യക്തമായി നൽകിയ പ്രാദേശിക
ഡിപെൻഡൻസി ഓവർറൈഡുകൾ, വർക്ക്‌ഷോപ്പിന്റെ മാറ്റമില്ലാത്ത ഔദ്യോഗിക cross-spawn
7.1.1 സോഴ്‌സ് പിൻ, shell-quote പിൻ എന്നിവ നിലനിർത്തുകയും minimatch അപ്‌ഡേറ്റ് ചെയ്യുകയും ചെയ്യുന്നു. പരിമിതമായ
ലോക്ക് അപ്‌ഡേറ്റ്, അവയുടെ ആർട്ടിഫാക്റ്റ് ഇന്റഗ്രിറ്റി രേഖപ്പെടുത്തുന്നു; അതിനു മുമ്പ് `npm ci`; നിലനിർത്തുക
ഫലമായുണ്ടാകുന്ന പ്രാദേശിക ലോക്ക്ഫയൽ. ഇൻസ്റ്റാളേഷനുകളിൽ ലൈഫ്‌സൈക്കിൾ സ്ക്രിപ്റ്റുകൾ പ്രവർത്തനരഹിതമാക്കുന്നു; ബിൽഡ്
അവലോകനം ചെയ്ത വ്യക്തമായ നടപടിയാണ്. പ്രവർത്തിപ്പിക്കരുത് `npm audit fix` അല്ലെങ്കിൽ സജ്ജീകരണം വിജയിപ്പിക്കാൻ ഇന്റഗ്രിറ്റി പരിശോധനകൾ ഇളവാക്കരുത്
സജ്ജീകരണം വിജയിപ്പിക്കാൻ. ഓഡിറ്റ് പരാജയപ്പെടുകയോ ലഭ്യമല്ലാതിരിക്കുകയോ ചെയ്താൽ അവലോകനം ആവശ്യമാണ്; ഓഡിറ്റ് വൃത്തിയായി പൂർത്തിയായി എന്ന് അവകാശപ്പെടാനാവില്ല.
ഔദ്യോഗിക രജിസ്ട്രി എത്തിച്ചേരാനാകുന്നില്ലെങ്കിൽ അംഗീകൃത npm രജിസ്ട്രി ഉപയോഗിക്കുക
എത്തിച്ചേരാനാകുന്നില്ലെങ്കിൽ.

## stdio വഴി മൂന്ന് ലാബുകളും പരീക്ഷിക്കുക

സജ്ജമാക്കുക `$python` ഇതിലേക്ക് [മൊഡ്യൂൾ വാലിഡേഷൻ പരിസ്ഥിതി](../README.md#install-and-test-the-complete-module).
Module 10-ൽ നിന്ന് പ്രവർത്തിപ്പിക്കുക; ഈ `inspector` ഡോക്യുമെന്റേഷൻ ഡയറക്ടറിയിൽ നിന്നല്ല:

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

ആധുനിക പതിപ്പ് ഉപയോഗിക്കുന്നത് `server/discover`ആണ്, `initialize`അല്ല. ബ്രൗസർ ഫലം
ഉൾക്കൊള്ളുമെന്ന് പ്രതീക്ഷിക്കുക `MCP browser lesson`കൂടാതെ കാലാവസ്ഥാ ഫലം തിരിച്ചറിയിക്കണം
സിയാറ്റിലിനുള്ള സിന്തറ്റിക് കാലാവസ്ഥയായി. Inspector CLI ഫലങ്ങൾ സാധാരണവൽക്കരിക്കുകയും വയർ എൻവലോപ്പിലെ ഈ ഫീൽഡ് ഒഴിവാക്കുകയും ചെയ്യാം
`resultType: "complete"`; യഥാർത്ഥ SDK പരിശോധനകൾ ആ അസംസ്കൃത ഫീൽഡ് സ്ഥിരീകരിക്കുന്നു. ആ
Git/എഡിറ്റർ ഉദാഹരണം
സൈഡ് ഇഫക്റ്റുകൾ അനുവദിക്കാതെ ടൂളുകൾ മാത്രം പട്ടികപ്പെടുത്തുന്നു. അതിലെ
[ഒറ്റപ്പെട്ട പരിശോധനകൾ](../lab4/code/github_mcp_server/README.md#debug-and-test)
ഒരു താൽക്കാലിക ഫിക്‌ചർ യഥാർത്ഥത്തിൽ ക്ലോൺ ചെയ്യുന്നതും എഡിറ്റർ ലോഞ്ച് രേഖപ്പെടുത്തുന്നതും പരിശോധിക്കുന്നു.

## Streamable HTTP പരീക്ഷിക്കുക

ഓരോ തവണയും ഒരു സെർവർ മാത്രം അതിന്റെ രേഖപ്പെടുത്തിയ `http` ടെർമിനലിൽ, Module 10-ലേക്ക് മടങ്ങി സജ്ജമാക്കുക
കമാൻഡ് ഉപയോഗിച്ച് ആരംഭിക്കുക. മറ്റൊരു `$inspector` യും `$modern` വീണ്ടും, തുടർന്ന്
പ്രവർത്തിപ്പിക്കുക:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

ബ്രൗസർ, കാലാവസ്ഥ, Git എന്നിവയ്ക്കായി ഇത് ആവർത്തിക്കുക/എഡിറ്റർ സെർവറുകൾ. ഓരോ ലിസണറും നിർത്തുക
അതേ പോർട്ട് വീണ്ടും ഉപയോഗിക്കുന്നതിന് മുമ്പ്. റൂട്ടിംഗ് ഹെഡറുകളും മെറ്റാഡാറ്റയും പരിശോധിക്കുക
[യഥാർത്ഥ SDK HTTP പരിശോധനകളിൽ](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); HTTP 200 പ്രതികരണം മാത്രം
പ്രോട്ടോക്കോൾ അനുസൃതത തെളിയിക്കുന്നില്ല.

## ഐച്ഛിക വെബ് UIയും ദൃശ്യ ഡീബഗ്ഗിംഗും

മുകളിലെ CLI-മാത്രമുള്ള ബിൽഡിൽ വെബ് UIയോ ലോഞ്ചറോ ഉൾപ്പെടുന്നില്ല. അവ ബിൽഡ് ചെയ്യാൻ
അതേ സ്ഥിരീകരിച്ച സോഴ്‌സിൽ നിന്ന്, അവയുടെ സബ്‌പ്രോജക്റ്റുകൾ ഇൻസ്റ്റാൾ ചെയ്ത് അപ്‌സ്ട്രീം
ബിൽഡ് സ്ക്രിപ്റ്റുകൾ പ്രവർത്തിപ്പിക്കുക:

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

Inspector നൽകിയിട്ടുള്ള, ടോക്കൺ ഉൾപ്പെടുന്ന പൂർണ്ണ പ്രാദേശിക URL തുറക്കുക. ആ
ടോക്കണും പ്രോക്സിയും സ്വകാര്യമായി സൂക്ഷിക്കുക; ലൂപ്പ്ബാക്ക്
എൻഡ്‌പോയിന്റിലേക്ക് കണക്റ്റ് ചെയ്ത് ശേഷികൾ പട്ടികപ്പെടുത്തുകയും ഫിക്‌ചർ ടൂൾ പ്രവർത്തിപ്പിക്കുകയും ചെയ്യുക. പ്രവർത്തനരഹിതമാക്കരുത്
Inspector പ്രാമാണീകരണം, അല്ലെങ്കിൽ പ്രോക്സി പൊതുജനങ്ങൾക്ക് ലഭ്യമാക്കുക.

വെബ് ഓവർറൈഡുകൾ റൂട്ട് ഓവർറൈഡുകളിൽ നിന്ന് സ്വതന്ത്രമാണ്; കാരണം npm ആ
ഡയറക്ടറിയെ വേറിട്ട പ്രോജക്റ്റായി കണക്കാക്കുന്നു. ഐച്ഛിക UI ലഭ്യമല്ലെങ്കിൽ,
മുകളിലെ CLI കമാൻഡുകൾ ഉപയോഗിക്കുക. പൂർത്തിയാകുമ്പോൾ ലോഞ്ചറും സെർവറും നിർത്തുക.

## പ്രശ്നപരിഹാരം

- സോഴ്‌സ് പതിപ്പ് വ്യത്യസ്തമാണെങ്കിൽ, നിർത്തി ടാഗും നെറ്റ്‌വർക്ക് സോഴ്‌സും പരിശോധിക്കുക.
- ഇൻസ്റ്റാളേഷനോ ഓഡിറ്റോ പരാജയപ്പെട്ടാൽ, റിപ്പോർട്ട് ചെയ്ത ഡിപെൻഡൻസി അല്ലെങ്കിൽ രജിസ്ട്രി
  പിശക് പരിശോധിക്കുക; പരിശോധനകൾ മറികടക്കരുത്.
- HTTP വഴി ക്ലയന്റിന് കണക്റ്റ് ചെയ്യാനാകുന്നില്ലെങ്കിൽ, സെർവർ കാണിച്ചിരിക്കുന്ന
  URL-ൽ പ്രവർത്തിക്കുന്നുണ്ടെന്നും മറ്റൊരു പ്രോസസും ആ പോർട്ട് ഉപയോഗിക്കുന്നില്ലെന്നും ഉറപ്പാക്കുക.

തിരികെ പോകുക [ലാബ് 2](../lab2/README.md), [ലാബ് 3](../lab3/README.md)അല്ലെങ്കിൽ
[ലാബ് 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->