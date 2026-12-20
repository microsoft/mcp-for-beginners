# వర్క్‌షాప్ సర్వర్‌లను పరిశీలించండి

ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector అనేది సర్వర్‌
సామర్థ్యాలను జాబితా చేయడానికి, వాటిని కాల్ చేయడానికి ఉపయోగించే ఐచ్ఛిక క్లయింట్. దీన్ని [ల్యాబ్‌లు 2–4](../README.md#learning-path) తర్వాత
మాడ్యూల్ యొక్క Python వాతావరణాన్ని ఇన్‌స్టాల్ చేసిన తర్వాత ఉపయోగించండి. మీకు Inspector కోసం **2.18.0**,
Node.js **26.14.0 LTS**, Git, అలాగే సోర్స్ రిపాజిటరీ మరియు npmకు యాక్సెస్ అవసరం.
Inspector‌ను Python సర్వర్‌ల రన్‌టైమ్ డిపెండెన్సీల నుంచి వేరుగా ఉంచండి.
ఈ విధానం మార్పులేని రివిజన్‌లోని అధికారిక సోర్స్‌ను ఉపయోగిస్తుంది
`20660ba5501e9a2637f46301782fdb4c595cad7e`, ట్యాగ్ చేయబడిన `2.18.0`.

ఈ సోర్స్ బిల్డ్ వల్ల సరిపోలే Inspector ప్యాకేజీ రిజిస్ట్రీలో అందుబాటులో ఉండటంపై ఆధారపడాల్సిన అవసరం ఉండదు. డిపెండెన్సీ సమీక్ష లేదా ఇన్‌స్టాలేషన్ విఫలమైతే, పాత Inspector‌ను ప్రత్యామ్నాయంగా ఉపయోగించకుండా కొనసాగించే ముందు ఆ సమస్యను పరిష్కరించండి.
సమస్యను కొనసాగించే ముందు పరిష్కరించండి; దానికి బదులుగా పాత Inspector‌ను ఉపయోగించవద్దు.
కొనసాగించే ముందు ఆ సమస్యను పరిష్కరించండి; పాత Inspector‌ను ప్రత్యామ్నాయంగా ఉపయోగించవద్దు.

## అధికారిక CLIని బిల్డ్ చేయండి

PowerShellలో Module 10 డైరెక్టరీ నుంచి అమలు చేయండి. మీ Windows చెక్‌అవుట్ గరిష్ఠ పాత్ పరిమితికి దగ్గరవుతుంటే, బదులుగా చిన్న చెక్‌అవుట్ పాత్‌ను ఉపయోగించండి:
బదులుగా చిన్న చెక్‌అవుట్ పాత్‌ను ఉపయోగించండి:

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

ఇలా ఉండాలి `2.18.0`. సోర్స్ రివిజన్ స్థిరంగా ఉంటుంది. స్పష్టంగా పేర్కొన్న స్థానిక
డిపెండెన్సీ ఓవర్‌రైడ్‌లు వర్క్‌షాప్‌లోని మార్పులేని అధికారిక cross-spawn
7.1.1 సోర్స్ పిన్, shell-quote పిన్‌లను అలాగే ఉంచి, minimatchను అప్‌డేట్ చేస్తాయి. పరిమిత పరిధిలోని
లాక్ అప్‌డేట్ వాటి ఆర్టిఫాక్ట్ సమగ్రతను నమోదు చేస్తుంది; ఆ తర్వాత `npm ci`; ఫలితంగా వచ్చిన స్థానిక lockfileను అలాగే ఉంచండి. ఇన్‌స్టాలేషన్‌లు
లైఫ్‌సైకిల్ స్క్రిప్ట్‌లను నిలిపివేస్తాయి; బిల్డ్ అనేది సమీక్షించిన స్పష్టమైన దశ. అమలు చేయవద్దు
బిల్డ్ అనేది సమీక్షించిన స్పష్టమైన దశ. అమలు చేయవద్దు `npm audit fix` లేదా సెటప్ విజయవంతం కావడానికి సమగ్రత తనిఖీలను సడలించవద్దు
సెటప్‌ను విజయవంతం చేయడానికి. విఫలమైన లేదా అందుబాటులో లేని ఆడిట్‌కు సమీక్ష అవసరం; విజయవంతమైందని నిర్ధారణ లేని క్లెయిమ్ చేయకండి.
అధికారిక రిజిస్ట్రీ అందుబాటులో లేకపోతే, ఆమోదించబడిన npm రిజిస్ట్రీని ఉపయోగించండి.
అందుబాటులో లేకపోతే, ఆమోదించబడిన npm రిజిస్ట్రీని ఉపయోగించండి.

## stdio ద్వారా మూడు ల్యాబ్‌లనూ పరీక్షించండి

దీనిని అమర్చండి `$python` గా [మాడ్యూల్ ధృవీకరణ వాతావరణం](../README.md#install-and-test-the-complete-module).
ఈ `inspector` డాక్యుమెంటేషన్ డైరెక్టరీ నుంచి కాకుండా Module 10 నుంచి అమలు చేయండి:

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

ఆధునిక యుగం ఉపయోగించేది `server/discover`, ఇది కాదు `initialize`. బ్రౌజర్ ఫలితంలో
ఉండాలని ఆశించండి; వాతావరణ ఫలితం `MCP browser lesson`ను గుర్తించాలి
సియాటిల్ కోసం కృత్రిమ వాతావరణం. Inspector CLI ఫలితాలను సాధారణీకరిస్తుంది; వైర్ ఎన్వలప్‌లోని ఫీల్డ్‌ను వదిలివేయవచ్చు
`resultType: "complete"`; ఆ ముడి ఫీల్డ్‌ను నిజమైన SDK పరీక్షలు ధృవీకరిస్తాయి. ఈ
Git/ఎడిటర్ ఉదాహరణ
దుష్ప్రభావాలకు అనుమతి ఇవ్వకుండా ఉద్దేశపూర్వకంగా టూల్‌లను జాబితా చేస్తుంది. దాని
[ఒంటరిగా నడిచే పరీక్షలు](../lab4/code/github_mcp_server/README.md#debug-and-test)
తాత్కాలిక ఫిక్చర్‌ను నిజంగా క్లోన్ చేయడాన్ని, ఎడిటర్ ప్రారంభాన్ని నమోదు చేయడాన్ని పరీక్షిస్తాయి.

## Streamable HTTPని పరీక్షించండి

ఒకేసారి ఒక సర్వర్‌ను దాని డాక్యుమెంటేషన్‌లోని `http` కమాండ్‌ను ఉపయోగించి ప్రారంభించండి. మరో
టెర్మినల్‌లో, Module 10కి తిరిగి వెళ్లి అమర్చండి `$inspector` మరియు `$modern` మళ్లీ, ఆపై
అమలు చేయండి:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

బ్రౌజర్, వాతావరణం, Git/ఎడిటర్ సర్వర్‌ల కోసం కూడా ఇదే చేయండి. ప్రతి లిసనర్‌ను ఆపండి
దాని పోర్ట్‌ను మళ్లీ ఉపయోగించే ముందు. ఇందులోని రూటింగ్ హెడర్‌లు, మెటాడేటాను పరిశీలించండి
[నిజమైన SDK HTTP పరీక్షలు](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); ఒక్క HTTP 200 ప్రతిస్పందన మాత్రమే
ప్రోటోకాల్‌కు అనుగుణంగా ఉందని నిరూపించదు.

## ఐచ్ఛిక వెబ్ UI మరియు దృశ్య డీబగ్గింగ్

పైన ఉన్న CLI-మాత్రమే బిల్డ్‌లో వెబ్ UI లేదా లాంచర్ ఉండవు. ధృవీకరించిన అదే సోర్స్ నుంచి వాటిని బిల్డ్ చేయడానికి, వాటి సబ్‌ప్రాజెక్ట్‌లను ఇన్‌స్టాల్ చేసి, అప్‌స్ట్రీమ్ బిల్డ్ స్క్రిప్ట్‌లను అమలు చేయండి:
ధృవీకరించిన అదే సోర్స్ నుంచి వాటిని బిల్డ్ చేయడానికి, వాటి సబ్‌ప్రాజెక్ట్‌లను ఇన్‌స్టాల్ చేసి, అప్‌స్ట్రీమ్ బిల్డ్ స్క్రిప్ట్‌లను అమలు చేయండి:
అప్‌స్ట్రీమ్ బిల్డ్ స్క్రిప్ట్‌లను అమలు చేయండి:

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

Inspector ముద్రించిన పూర్తి స్థానిక URLను, అందులోని టోకెన్‌తో సహా, తెరవండి. ఆ
టోకెన్‌, ప్రాక్సీని ప్రైవేట్‌గా ఉంచండి; loopback
ఎండ్‌పాయింట్‌కు కనెక్ట్ చేసి, సామర్థ్యాలను జాబితా చేసి, ఫిక్చర్ టూల్‌ను అమలు చేయండి. Inspector ప్రామాణీకరణను నిలిపివేయకండి లేదా ప్రాక్సీని బహిరంగంగా అందుబాటులో ఉంచకండి.
Inspector ప్రామాణీకరణను నిలిపివేయకండి లేదా ప్రాక్సీని బహిరంగంగా అందుబాటులో ఉంచకండి.

వెబ్ ఓవర్‌రైడ్‌లు రూట్ ఓవర్‌రైడ్‌లకు స్వతంత్రం; ఎందుకంటే npm ఆ డైరెక్టరీని వేరే ప్రాజెక్ట్‌గా పరిగణిస్తుంది. ఐచ్ఛిక UI
అందుబాటులో లేకపోతే, పైనున్న CLI కమాండ్‌లను ఉపయోగించండి.
పూర్తయ్యాక లాంచర్‌, సర్వర్‌ను ఆపండి.

## సమస్య పరిష్కారం

- సోర్స్ రివిజన్ భిన్నంగా ఉంటే, ఆపి ట్యాగ్‌, నెట్‌వర్క్ సోర్స్‌ను తనిఖీ చేయండి.
- ఇన్‌స్టాలేషన్ లేదా ఆడిట్ విఫలమైతే, నివేదించిన డిపెండెన్సీ లేదా రిజిస్ట్రీ
  లోపాన్ని సమీక్షించండి; తనిఖీలను దాటవేయవద్దు.
- HTTP ద్వారా క్లయింట్ కనెక్ట్ కాలేకపోతే, చూపిన URLలో సర్వర్ నడుస్తోందని, పోర్ట్‌ను మరే ఇతర ప్రాసెస్ ఉపయోగించడం లేదని నిర్ధారించండి.
  చూపిన URLలో సర్వర్ నడుస్తోందని, పోర్ట్‌ను మరే ఇతర ప్రాసెస్ ఉపయోగించడం లేదని నిర్ధారించండి.

తిరిగి వెళ్లండి [ల్యాబ్ 2](../lab2/README.md), [ల్యాబ్ 3](../lab3/README.md)లేదా
[ల్యాబ్ 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->