# വർക്ക്‌ഷോപ്പ് സെർവറുകൾ പരിശോധിക്കുക

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector എന്നത് സെർവറിന്റെ കഴിവുകൾ പട്ടികപ്പെടുത്താനും ഉപയോഗിക്കാനും സഹായിക്കുന്ന ഐച്ഛിക ക്ലയന്റാണ്
കഴിവുകൾ. ഇത് ഉപയോഗിക്കുക [Labs 2–4](../README.md#learning-path) ന് ശേഷം
മൊഡ്യൂളിന്റെ Python പരിസ്ഥിതി ഇൻസ്റ്റാൾ ചെയ്ത ശേഷം. നിങ്ങൾക്ക് Inspector ആവശ്യമാണ് **2.18.0**,
Node.js **26.14.0 LTS**, Git-ഉം സോഴ്‌സ് ശേഖരത്തിലേക്കും npm-ലേക്കും പ്രവേശനവും.
Inspector-നെ Python സെർവറുകളുടെ റൺടൈം ആശ്രിതത്വങ്ങളിൽ നിന്ന് വേറിട്ട് നിലനിർത്തുക.
ഈ നടപടിക്രമം, മാറ്റമില്ലാത്ത റിവിഷനിലുള്ള ഔദ്യോഗിക സോഴ്‌സ് ഉപയോഗിക്കുന്നു
`20660ba5501e9a2637f46301782fdb4c595cad7e`, ടാഗ് ചെയ്തത് `2.18.0`.

ഈ സോഴ്‌സ് ബിൽഡ്, പൊരുത്തപ്പെടുന്ന Inspector പാക്കേജ് രജിസ്ട്രിയിൽ ലഭ്യമാകുന്നതിനെ ആശ്രയിക്കുന്നത് ഒഴിവാക്കുന്നു. ആശ്രിതത്വ അവലോകനമോ ഇൻസ്റ്റാളോ പരാജയപ്പെട്ടാൽ,
തുടരുന്നതിന് മുമ്പ് ആ പ്രശ്നം പരിഹരിക്കുക; പകരം പഴയ Inspector ഉപയോഗിക്കരുത്.
പ്രശ്നം പരിഹരിച്ച ശേഷമേ തുടരാവൂ; പകരം പഴയ Inspector ഉപയോഗിക്കരുത്.

## ഔദ്യോഗിക CLI ബിൽഡ് ചെയ്യുക

PowerShell-ൽ Module 10 ഡയറക്ടറിയിൽ നിന്ന് പ്രവർത്തിപ്പിക്കുക. നിങ്ങളുടെ Windows checkout
പരമാവധി പാത്ത് പരിധിയോട് അടുക്കുന്നുവെങ്കിൽ, പകരം checkout-ന് ഒരു ചെറിയ പാത്ത് ഉപയോഗിക്കുക:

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

ഇങ്ങനെ പ്രതീക്ഷിക്കുക `2.18.0`. സോഴ്‌സ് റിവിഷൻ മാറ്റമില്ലാതെ തുടരുന്നു. വ്യക്തമായി നിർവചിച്ച പ്രാദേശിക
ആശ്രിതത്വ ഓവർറൈഡുകൾ വർക്ക്‌ഷോപ്പിന്റെ മാറ്റമില്ലാത്ത ഔദ്യോഗിക cross-spawn
7.1.1 സോഴ്‌സ് പിൻ, shell-quote പിൻ എന്നിവ നിലനിർത്തുകയും minimatch അപ്‌ഡേറ്റ് ചെയ്യുകയും ചെയ്യുന്നു. പരിമിതമായി പ്രയോഗിക്കുന്ന
ലോക്ക് അപ്‌ഡേറ്റ് അവയുടെ ആർട്ടിഫാക്റ്റ് സമഗ്രത രേഖപ്പെടുത്തുന്നു `npm ci`; നിലനിർത്തുക
അതിലൂടെ ലഭിക്കുന്ന പ്രാദേശിക ലോക്ക്ഫയൽ. ഇൻസ്റ്റാളുകൾ ലൈഫ്‌സൈക്കിൾ സ്ക്രിപ്റ്റുകൾ പ്രവർത്തനരഹിതമാക്കുന്നു; ബിൽഡ്
വ്യക്തമായി അവലോകനം ചെയ്ത ഘട്ടമാണ്. പ്രവർത്തിപ്പിക്കരുത് `npm audit fix` അല്ലെങ്കിൽ സജ്ജീകരണം വിജയിപ്പിക്കാൻ സമഗ്രതാ പരിശോധനകൾ ഇളവാക്കരുത്
ഓഡിറ്റ് പരാജയപ്പെടുകയോ ലഭ്യമല്ലാതിരിക്കുകയോ ചെയ്താൽ, വിജയകരമായ ഫലം അവകാശപ്പെടാതെ അവലോകനം ആവശ്യമാണ്. ഔദ്യോഗിക രജിസ്ട്രി ലഭ്യമല്ലെങ്കിൽ
അംഗീകൃത npm രജിസ്ട്രി ഉപയോഗിക്കുക.
ലഭ്യമാണെങ്കിൽ.

## stdio വഴി മൂന്ന് ലാബുകളും പരീക്ഷിക്കുക

സജ്ജമാക്കുക `$python` ആയി [മൊഡ്യൂൾ പരിശോധനാ പരിസ്ഥിതി](../README.md#install-and-test-the-complete-module).
ഈ `inspector` ഡോക്യുമെന്റേഷൻ ഡയറക്ടറിയിൽ നിന്നല്ല, Module 10-ൽ നിന്ന് പ്രവർത്തിപ്പിക്കുക:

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

ആധുനിക കാലഘട്ടം ഉപയോഗിക്കുന്നത് `server/discover`ആണ്, `initialize`അല്ല. ബ്രൗസർ ഫലം
ഉൾക്കൊള്ളുമെന്ന് പ്രതീക്ഷിക്കുക `MCP browser lesson`, കൂടാതെ കാലാവസ്ഥാ ഫലം തിരിച്ചറിയിക്കുന്നത്
സിയാറ്റിലിലെ കൃത്രിമ കാലാവസ്ഥയാണെന്ന്. Inspector CLI ഫലങ്ങൾ സാധാരണവൽക്കരിക്കുകയും വയർ എൻവലോപ്പിലെ
`resultType: "complete"`ഒഴിവാക്കുകയും ചെയ്യാം; യഥാർത്ഥ-SDK പരിശോധനകൾ ആ അസംസ്കൃത ഫീൽഡ് സ്ഥിരീകരിക്കുന്നു. തുടർന്ന്
Git/എഡിറ്റർ ഉദാഹരണം
പാർശ്വഫലങ്ങളൊന്നും അനുവദിക്കാതെ ഉപകരണങ്ങൾ പട്ടികപ്പെടുത്തുന്നു. അതിന്റെ
[ഒറ്റപ്പെടുത്തിയ പരിശോധനകൾ](../lab4/code/github_mcp_server/README.md#debug-and-test)
താൽക്കാലിക ഫിക്‌ചർ യഥാർത്ഥത്തിൽ ക്ലോൺ ചെയ്യുന്നതും എഡിറ്റർ ലോഞ്ച് രേഖപ്പെടുത്തുന്നതും പരീക്ഷിക്കുന്നു.

## Streamable HTTP പരീക്ഷിക്കുക

രേഖപ്പെടുത്തിയ `http` കമാൻഡ് ഉപയോഗിച്ച് ഒരേസമയം ഒരു സെർവർ മാത്രം ആരംഭിക്കുക. മറ്റൊരു
ടെർമിനലിൽ, Module 10-ലേക്ക് മടങ്ങി സജ്ജമാക്കുക `$inspector` യും `$modern` വീണ്ടും, തുടർന്ന്
പ്രവർത്തിപ്പിക്കുക:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

ബ്രൗസർ, കാലാവസ്ഥ, Git/എഡിറ്റർ സെർവറുകൾ എന്നിവയ്ക്കായി ഇത് ആവർത്തിക്കുക. ഓരോ ലിസണറും നിർത്തുക
അതിന്റെ പോർട്ട് വീണ്ടും ഉപയോഗിക്കുന്നതിന് മുമ്പ്. റൂട്ടിംഗ് ഹെഡറുകളും മെറ്റാഡാറ്റയും പരിശോധിക്കുക
[യഥാർത്ഥ-SDK HTTP പരിശോധനകളിൽ](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); HTTP 200 പ്രതികരണം മാത്രമുണ്ടെന്നത്
പ്രോട്ടോക്കോൾ അനുസൃതത തെളിയിക്കുന്നില്ല.

## ഐച്ഛിക വെബ് UI-യും ദൃശ്യ ഡീബഗ്ഗിംഗും

മുകളിലെ CLI-മാത്രമുള്ള ബിൽഡിൽ വെബ് UI-യോ ലോഞ്ചറോ ഉൾപ്പെടുന്നില്ല. അവയും
അതേ പരിശോധിച്ച സോഴ്‌സിൽ നിന്ന് ബിൽഡ് ചെയ്യാൻ, അവയുടെ സബ്‌പ്രോജക്റ്റുകൾ ഇൻസ്റ്റാൾ ചെയ്ത് അപ്‌സ്ട്രീം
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

Inspector പ്രിന്റ് ചെയ്യുന്ന ടോക്കൺ ഉൾപ്പെടെയുള്ള പൂർണ്ണ പ്രാദേശിക URL തുറക്കുക. ആ
ടോക്കണും പ്രോക്സിയും സ്വകാര്യമായി സൂക്ഷിക്കുക; loopback
എൻഡ്‌പോയിന്റിലേക്ക് കണക്റ്റ് ചെയ്ത് കഴിവുകൾ പട്ടികപ്പെടുത്തുകയും ഫിക്‌ചർ ടൂൾ പ്രവർത്തിപ്പിക്കുകയും ചെയ്യുക. Inspector പ്രാമാണീകരണം പ്രവർത്തനരഹിതമാക്കുകയോ പ്രോക്സി പൊതുജനങ്ങൾക്ക് ലഭ്യമാക്കുകയോ ചെയ്യരുത്.
Inspector പ്രാമാണീകരണം പ്രവർത്തനരഹിതമാക്കുകയോ പ്രോക്സി പൊതുജനങ്ങൾക്ക് ലഭ്യമാക്കുകയോ ചെയ്യരുത്.

വെബ് ഓവർറൈഡുകൾ റൂട്ട് ഓവർറൈഡുകളിൽ നിന്ന് സ്വതന്ത്രമാണ്; കാരണം npm
ആ ഡയറക്ടറിയെ വേറിട്ട പ്രോജക്റ്റായി കണക്കാക്കുന്നു. ഐച്ഛിക UI ലഭ്യമല്ലെങ്കിൽ,
മുകളിലെ CLI കമാൻഡുകൾ ഉപയോഗിക്കുക. പൂർത്തിയായാൽ ലോഞ്ചറും സെർവറും നിർത്തുക.

## പ്രശ്നപരിഹാരം

- സോഴ്‌സ് റിവിഷൻ വ്യത്യസ്തമാണെങ്കിൽ, നിർത്തി ടാഗും നെറ്റ്‌വർക്ക് സോഴ്‌സും പരിശോധിക്കുക.
- ഇൻസ്റ്റാളോ ഓഡിറ്റോ പരാജയപ്പെട്ടാൽ, റിപ്പോർട്ട് ചെയ്ത ആശ്രിതത്വമോ രജിസ്ട്രി
  പിശകോ പരിശോധിക്കുക; പരിശോധനകൾ മറികടക്കരുത്.
- HTTP വഴി ക്ലയന്റിന് കണക്റ്റ് ചെയ്യാനാകുന്നില്ലെങ്കിൽ, സെർവർ കാണിച്ചിരിക്കുന്ന
  URL-ൽ പ്രവർത്തിക്കുന്നുണ്ടെന്നും പോർട്ട് മറ്റൊരു പ്രോസസ്സ് ഉപയോഗിക്കുന്നില്ലെന്നും ഉറപ്പാക്കുക.

തിരികെ പോകുക [Lab 2](../lab2/README.md), [Lab 3](../lab3/README.md), അല്ലെങ്കിൽ
[Lab 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->