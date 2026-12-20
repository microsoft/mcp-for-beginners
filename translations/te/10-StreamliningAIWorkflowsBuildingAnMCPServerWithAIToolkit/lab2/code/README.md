# బ్రౌజర్ ఏజెంట్ నమూనా

CPython‌ను ఉపయోగించండి **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, మరియు ఐచ్ఛిక debugpy **1.8.22**.
ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
పిన్ చేయని బాహ్య
MCP సర్వర్‌ను ప్రారంభించకుండా, సర్వర్ నేరుగా Playwright‌ను చుట్టి ఉపయోగిస్తుంది.

ఇది దీనికి అమలు చేయగల సహచర ఉదాహరణ [ప్రయోగశాల 2](../README.md). ఇది ఒక MCP
బండిల్ చేసిన పేజీ కోసం సర్వర్‌ను, దాని ఒక్క చదవడానికి-మాత్రమే సాధనాన్ని పిలిచే క్లయింట్‌ను ప్రారంభిస్తుంది.
క్రింది ఆదేశాలను అమలు చేయడానికి ముందు Python 3.13.17ను ఇన్‌స్టాల్ చేయండి.

## ఇన్‌స్టాల్ చేసి అమలు చేయండి

PowerShellలో ఈ డైరెక్టరీ నుంచి:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

ఆధార వివరాలు అవసరం లేని డిఫాల్ట్ stdioను ఉపయోగిస్తుంది. ఇది సర్వర్‌ను స్పష్టంగా కనుగొని,
ప్రోటోకాల్‌ను ముద్రించి `2026-07-28`, శీర్షికతో కూడిన పేజీ సారాంశాన్ని అందిస్తుంది
`MCP browser lesson` మరియు మూడు శీర్షికలు. Chromium ఆ చిరునామాకు నావిగేట్ అవుతుంది
`https://lesson.invalid/`, కానీ Playwright ఆ అభ్యర్థనను ఇక్కడి నుంచి నెరవేరుస్తుంది
`lesson.html`; మిగతా అన్ని నెట్‌వర్క్ అభ్యర్థనలు నిలిపివేయబడతాయి.

uv కోసం, దీన్ని సెట్ చేయండి `UV_PROJECT_ENVIRONMENT` చిన్న ప్రత్యేక మార్గానికి
`$env:TEMP\mcp10-browser-uv` సింక్ చేయడానికి ముందు. ఈ ఆదేశాలను అమలు చేయండి:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

దీని
[మాడ్యూల్ సెటప్ మరియు ప్లాట్‌ఫారమ్ గమనికలను చూడండి](../../README.md#install-and-test-the-complete-module).

## Streamable HTTPను ఉపయోగించండి

ఒక టెర్మినల్‌లో, ఈ నమూనా డైరెక్టరీకి తిరిగి వెళ్లి దీన్ని సెట్ చేయండి `$python` మీరు సృష్టించిన ఎన్విరాన్‌మెంట్‌ కోసం
ఇంటర్‌ప్రిటర్‌ను. pip కోసం:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv కోసం, ప్రాజెక్ట్ ఎన్విరాన్‌మెంట్‌ను మీరు ఉపయోగించిన అదే మార్గానికి సెట్ చేయండి `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

సర్వర్‌ను ప్రారంభించండి:

```powershell
& $python .\browser_server.py http
```

రెండవ టెర్మినల్‌లో, ఈ నమూనా డైరెక్టరీకి తిరిగి వెళ్లి దీన్ని సెట్ చేయండి `$python` కు
మీరు సృష్టించిన ఎన్విరాన్‌మెంట్‌ కోసం ఇంటర్‌ప్రిటర్‌ను. pip కోసం:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv కోసం, ప్రాజెక్ట్ ఎన్విరాన్‌మెంట్‌ను మీరు ఉపయోగించిన అదే మార్గానికి సెట్ చేయండి `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

ఆపై ఈ రెండు ఎన్విరాన్‌మెంట్‌లలో దేనితోనైనా క్లయింట్‌ను ప్రారంభించండి:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` లిసనర్‌ను, Host/Origin అనుమతి జాబితాను కలిపి మార్చుతుంది. అలాగే
క్లయింట్ URLను కూడా నవీకరించండి. సర్వర్ loopbackకే బైండ్ అవుతుంది; ఈ
ధృవీకరణ లేని బోధనా సర్వర్‌ను పబ్లిక్‌గా అందుబాటులో ఉంచవద్దు. పూర్తయిన తర్వాత Ctrl+Cతో ఆపండి.

## ఐచ్ఛిక Microsoft Foundry ఇన్‌ఫరెన్స్

టూల్‌లకు మద్దతు ఇచ్చే ఇప్పటికే ఉన్న deployment‌ను ఉపయోగించండి. ఎండ్‌పాయింట్ తప్పనిసరిగా HTTPS
రిసోర్స్ బేస్ URL అయి ఉండాలి; ప్రాజెక్ట్ URL లేదా ఇప్పటికే దీనితో ముగిసే URL కాకూడదు `/openai/v1/`.
ఆధారాలను మీ టెర్మినల్‌లో లేదా ఆమోదిత రహస్యాల నిర్వాహకంలో సెట్ చేయండి; సోర్స్
కంట్రోల్‌లో ఎప్పుడూ పెట్టవద్దు. ఉదాహరణకు:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

ఇది చెల్లింపు ఇన్‌ఫరెన్స్‌ను ప్రారంభిస్తుంది. క్లయింట్ ఈ
[v1 chat-completions APIని](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
మీ deployment పేరుతో, అసింక్రోనస్ కాల్‌లు, ఆటోమేటిక్ ఇన్‌ఫరెన్స్ మళ్లింపులు లేకుండా, పరిమిత టూల్ లూప్‌తో పిలుస్తుంది. ఇది MCP Samplingను లేదా నిలిపివేసిన GitHub Models
ఎండ్‌పాయింట్‌ను ఉపయోగించదు. ఆధారాలు లేనప్పుడు లేదా deployment అందుబాటులో లేనప్పుడు హార్డ్‌కోడ్ చేసిన మోడల్‌ను ఉపయోగించకుండా, ప్రొవైడర్ లోపాలను
తెలియజేయండి.
లేదా అందుబాటులో లేని deployment‌ల స్థానంలో హార్డ్‌కోడ్ చేసిన మోడల్‌ను పెట్టకండి.

## పరిశీలించడం, డీబగ్ చేయడం, పరీక్షించడం

దీనితో [పంచుకున్న Inspector సూచనలను](../../inspector/README.md) లేదా HTTP ఎండ్‌పాయింట్‌తో ఉపయోగించండి. దీన్ని పిలవండి
`browser_server.py stdio` లేదా HTTP ఎండ్‌పాయింట్‌తో. దీన్ని పిలవండి `inspect_lesson_page`
దీనితో `{}`. Chromium లేకపోతే, టూల్ లోపం వస్తుంది: సిస్టమ్ బ్రౌజర్ అనుకూలమని ఊహించకుండా, బ్రౌజర్ ఇన్‌స్టాలేషన్
ఆదేశాన్ని అమలు చేయండి.

Python బ్రేక్‌పాయింట్ల కోసం, VS Codeలో ఈ వర్చువల్ ఎన్విరాన్‌మెంట్‌ను ఎంచుకుని
Python Debugger ద్వారా స్క్రిప్ట్‌ను ప్రారంభించండి లేదా ఈ ఆదేశం అమలు చేయండి:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

డీబగ్గర్‌ను 5678 పోర్ట్‌కు అనుసంధానించి, క్లయింట్‌ను విడిగా కనెక్ట్ చేయండి.
ముందే కాన్ఫిగర్ చేసిన Toolkit డీబగ్ ప్రొఫైల్ ఇందులో లేదు.

అన్ని పరీక్షల కోసం, ఈ [మాడ్యూల్-రూట్ ధృవీకరణ ఎన్విరాన్‌మెంట్‌ను](../../README.md#install-and-test-the-complete-module),
సృష్టించి, మాడ్యూల్ డైరెక్టరీ నుంచి అమలు చేయండి:

```powershell
& $python -m pytest -q tests
```

ఇది నిజమైన బ్రౌజర్ అమలు, ఆధునిక stdio/HTTP డిస్కవరీ మరియు వైర్
మెటాడేటా, టైప్ చేసిన ప్రొవైడర్ టూల్ సందేశాలు, చెల్లని ప్రొవైడర్ కాల్‌లను పరీక్షిస్తుంది. ప్రత్యక్ష
Foundry ఇన్‌ఫరెన్స్ మరియు దృశ్య హోస్ట్‌లకు వేరుగా ఇంటరాక్టివ్ ధృవీకరణ అవసరం.

## సమస్య పరిష్కారం

- బ్రౌజర్ టూల్‌లో Chromium లేదని చూపితే, ఈ ఆదేశాన్ని అమలు చేయండి
  `& $python -m playwright install chromium` అదే ఎన్విరాన్‌మెంట్‌లో.
- HTTP కనెక్ట్ కాకపోతే, ముందుగా సర్వర్‌ను ప్రారంభించి, URL మరియు పోర్ట్‌ను తనిఖీ చేసి,
  ఆ పోర్ట్‌ను ఉపయోగిస్తున్న ఇతర సర్వర్‌లను ఆపండి.
- ఒకవేళ `server/discover` గడువు ముగిస్తే, ఎంచుకున్న Python వెర్షన్‌ను మరియు
  ఎన్విరాన్‌మెంట్‌ను తనిఖీ చేసి, సర్వర్ లోపాల కోసం చూడండి. గడువు ముగియడం అంటే డిస్కవరీ పూర్తికాలేదని అర్థం; దాన్ని విజయవంతమైన రన్‌గా పరిగణించవద్దు లేదా పాత
  ప్రోటోకాల్‌ను నిశ్శబ్దంగా ఉపయోగించవద్దు. stdio ఇంకా అందుబాటులో లేకపోతే, స్థానిక
  ప్రోటోకాల్‌ను నిశ్శబ్దంగా ఉపయోగించవద్దు. stdio ఇంకా అందుబాటులో లేకపోతే, స్థానిక
  [Streamable HTTP దశలను](#use-streamable-http) బదులుగా ప్రయత్నించండి.
- ఒకవేళ `--model` పర్యావరణ వేరియబుల్స్ లేవని చూపితే, ఆ మూడు
  `AZURE_OPENAI_...` విలువలను పైన వివరించినట్లుగా సెట్ చేయండి. deployment యాక్సెస్‌ను,
  ఆధారాలను సోర్స్ ఫైళ్లలో పెట్టకుండా, ప్రొవైడర్ లోపాల వివరాలను తనిఖీ చేయండి.

తిరిగి వెళ్లండి [ప్రయోగశాల 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->