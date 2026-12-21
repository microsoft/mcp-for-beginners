# Javaలో URL-mode elicitation క్లయింట్

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఇది ... యొక్క Java పోర్ట్ `url_client.py`, పాఠంలోని
[URL-mode ల్యాబ్](../../README.md#run-the-url-mode-lab). ఇది ఆధునిక
API (`io.modelcontextprotocol.modern`) అధికారిక
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
Python `url_server.py`. ఈ ల్యాబ్‌కు Java సర్వర్ లేదు.

క్లయింట్ సర్వర్ పేరు, పూర్తి URL, గమ్యస్థాన హోస్ట్‌ను చూపించి, ఆపై
ఏదైనా తెరవడానికి ముందు అడుగుతుంది. అది ఆ URLకు ఎప్పుడూ అభ్యర్థన పంపదు; ఫలితాన్ని తెలుసుకునేది అసలు
ను మళ్లీ ప్రయత్నించడం ద్వారానే. `tools/call`.

## అవసరాలు

- Temurin JDK 25 (25.0.5.1+2తో తనిఖీ చేయబడింది) మరియు Maven 3.9.x.
- దీని [Python పరిష్కారం](../python/README.md) పరిసరాన్ని
  `url_server.py` మరియు parity తనిఖీని నడుపుతుంది.

## బిల్డ్ చేసి పరీక్షించండి

లో `solution/java`:

```powershell
mvn -B -ntp verify
```

అంచనా వేయండి `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` మరియు
`BUILD SUCCESS`. బిల్డ్ ఇలా రాస్తుంది `target/url-client.jar`.

## నడపండి

STDIO ద్వారా, క్లయింట్ ప్రారంభించేది `../python/url_server.py` తో `python` నుండి
మీ `PATH`. Python పరిసరాన్ని సక్రియం చేసి, ఆపై `solution/java`:

```powershell
java -jar target/url-client.jar
```

జోడించండి `--python <path>` మరొక ఇంటర్‌ప్రెటర్‌ను ఉపయోగించడానికి, `--no-browser` ను ముద్రించడానికి
బదులుగా బ్రౌజర్‌ను తెరవడానికి, లేదా `--city` నగరాన్ని మార్చడానికి.

టైప్ చేయండి `open`. మీ డిఫాల్ట్ బ్రౌజర్ పేజీని తెరుస్తుంది. ఇలా సైన్ ఇన్ చేయండి `local-process`,
ఇలా కనిపించే కల్పిత కీని నమోదు చేయండి `demo-key-12345`, ఆపై ఎంచుకోండి **కనెక్ట్ చేయి**. తిరిగి వెళ్లండి
టెర్మినల్‌కు, Enter నొక్కండి.

HTTP కోసం, సర్వర్‌ను ఇక్కడ ప్రారంభించండి `solution/python` దాని పరిసరాన్ని సక్రియం చేసి:

```powershell
python -W error url_server.py --http
```

ఆపై, వేరొక టెర్మినల్‌లో `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

క్లయింట్ పంపేది `Bearer local-alice`, కాబట్టి పేజీలో ఇలా సైన్ ఇన్ చేయండి `local-alice`.
ఈ రన్‌లో ఉపయోగించింది `--no-browser`, బ్రౌజర్
దశ పూర్తయ్యే ముందు Enterను ఒకసారి నొక్కారు. ప్రతి రన్‌లో పోర్ట్, లింక్ ID వేర్వేరుగా ఉంటాయి:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

సర్వర్‌ను మళ్లీ ప్రారంభించి, క్లయింట్‌ను మళ్లీ నడిపి, టైప్ చేయండి `decline` స్పష్టమైన
విజయవంతం కాని ఫలితాన్ని చూడటానికి:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Python క్లయింట్‌తో సమానత్వాన్ని ధృవీకరించండి

Python పరిసరాన్ని సక్రియం చేసి, `solution/java`లో, బిల్డ్ చేసిన తర్వాత:

```powershell
python -W error parity_check.py
```

అంచనా వేయండి `Ran 6 tests` మరియు `OK`. ప్రతి దృశ్యం కొత్తదానితో ప్రారంభమవుతుంది `url_server.py`,
ఎందుకంటే సర్వర్ కనెక్ట్ అయిన కీని గుర్తుంచుకుంటుంది. స్క్రిప్ట్ ఆ వ్యక్తి
సమాధానాలను టైప్ చేసి, బ్రౌజర్‌లా పనిచేస్తుంది: అది పేజీని లోడ్ చేసి, ఆపై ఫారమ్‌ను పేజీకి చెందిన
తో సమర్పిస్తుంది `Origin`. నిజమైన బ్రౌజర్ ఏదీ తెరుచుకోదు. పరీక్షలు నిరూపించేవి:

- `test_http_open_connect_and_retry`: పోర్ట్‌లు, లింక్ IDలను మాస్క్ చేసిన తర్వాత,
  Java, Python ట్రాన్స్‌క్రిప్ట్‌లు ఒకేలా ఉంటాయి. రెండింటిలోనూ సమ్మతి, ముందస్తు
  మళ్లీ ప్రయత్నం, బ్రౌజర్ దశ, ఆపై `complete:`.
- `test_http_decline`: చివరలో `error: decline:`.
- `test_http_unrecognized_answer_cancels`తో ముగిసే ఒకేలా ఉన్న ట్రాన్స్‌క్రిప్ట్‌లు
  గుర్తించని సమాధానం ప్రక్రియను రద్దు చేస్తుంది; బ్రౌజర్‌ను ఎప్పుడూ తెరవదు.
- `test_stdio_open_connect_and_retry`: STDIO ద్వారా ఒకేలా ఉన్న ట్రాన్స్‌క్రిప్ట్‌లు, వాటిలో
  తో `local-process` సైన్-ఇన్ ఉంటుంది.
- `test_unknown_result_type_is_invalid_not_complete`: ప్రాక్సీ
  చివరి `resultType` ను `mystery`గా మార్చుతుంది; Java క్లయింట్ ఫలితాన్ని
  ముద్రించకుండా విఫలమవుతుంది.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: ప్రాక్సీ
  చివరి `resultType`ను తీసివేస్తుంది; Java క్లయింట్ ఫలితాన్ని పూర్తయినదిగా అంగీకరిస్తుంది.
  చూడండి [ఇక్కడ Java SDK ఏమి చేస్తుంది, ఏమి చేయదు](#what-the-java-sdk-does-and-doesnt-do-here).

లోని JUnit పరీక్షలు `UrlClientTest` మరియు రూపంలో దగ్గరగా కనిపించే అక్షరాల ఎస్కేపింగ్, సమ్మతి, లింక్‌ను రెండుసార్లు తెరవకపోవడం వంటి అంశాలను కవర్ చేస్తాయి.
మరియు రూపంలో దగ్గరగా కనిపించే అక్షరాల ఎస్కేపింగ్, సమ్మతి, లింక్‌ను రెండుసార్లు తెరవకపోవడం వంటి అంశాలను కవర్ చేస్తాయి.

## వ్యాయామ దశలు మరియు ఆధారాలు

ఇవి పాఠంలోని Java parity వ్యాయామానికి చెందిన ఆరు దశలు.

1. **ప్రకటించండి `elicitation.url` ప్రతి అభ్యర్థనలో.** క్లయింట్ నమోదు చేసేది
   ఒక URL హ్యాండ్లర్‌ను మాత్రమే `ToolSpec.urlElicitation`, SDK ప్రతి
   అభ్యర్థనకు సంబంధించిన క్లయింట్ సామర్థ్యాలను నమోదు చేసిన హ్యాండ్లర్‌ల ఆధారంగా రూపొందిస్తుంది. `url_server.py`
   లేని అభ్యర్థనను తిరస్కరిస్తుంది `elicitation.url` తో `-32021` దాన్ని సృష్టించే ముందు
   లింక్‌ను; కాబట్టి మొదటి కాల్, ముందస్తు మళ్లీ ప్రయత్నం రెండూ దీనిని నిరూపిస్తాయి.
2. **సర్వర్, పూర్తి URL, హోస్ట్‌ను చూపించి, ఆపై అడగండి.** చూడండి
   `UrlModeUser.consent`; ట్రాన్స్‌క్రిప్ట్‌లు Python క్లయింట్‌తో సరిపోతాయి.
3. **తర్వాత మాత్రమే తెరవండి `open`.** కేవలం `open` కాల్ చేస్తుంది `java.awt.Desktop.browse` (లేదా
   URLను ఇలా ముద్రిస్తుంది `--no-browser`). URLకు
   అభ్యర్థన పంపే కోడ్ మార్గం క్లయింట్‌లో లేదు. `onlyOpenStartsTheBrowser` సమ్మతి నియమాన్ని తనిఖీ చేస్తుంది.
4. **అసలు కాల్‌ను మళ్లీ ప్రయత్నించండి.** ప్రతి `callOnce()` కొత్త IDతో కొత్త JSON-RPC అభ్యర్థనను పంపుతుంది
   మళ్లీ ప్రయత్నంలో అదే ఆర్గ్యుమెంట్‌లు, యథాతథంగా `requestState`,
   మరియు `inputResponses.connect`ఉంటాయి. సర్వర్ సీల్ చేసిన స్థితిని అంగీకరిస్తుంది; దాన్ని
   కాల్ చేసే వ్యక్తికి, ఆర్గ్యుమెంట్‌లకు కట్టిపెట్టి, ప్రక్రియను పూర్తి చేస్తుంది.
5. **తెలియని దాన్ని తిరస్కరించండి `resultType`.** SDK దీన్ని చేస్తుంది;
   `test_unknown_result_type_is_invalid_not_complete` చూపినట్లుగా. లేని
   `resultType` అనేది తెలిసిన లోటు; దాని గురించి తర్వాత వివరించబడుతుంది.
6. **Python క్లయింట్‌ మాదిరిగానే పంక్తులను ముద్రించండి.** నాలుగు ట్రాన్స్‌క్రిప్ట్ పరీక్షలు
   పూర్తి అవుట్‌పుట్‌ను సరిపోలుస్తాయి; అందులో `complete:` మరియు `error: decline:` పంక్తులు కూడా ఉంటాయి.

## ఇక్కడ Java SDK ఏమి చేస్తుంది, ఏమి చేయదు

- **చేస్తుంది:** `ToolSpec.callOnce()` ఇది ఒక `CallToolResult` లేదా ఒక
  `InputRequiredResult`ను తిరిగి ఇస్తుంది; కాబట్టి క్లయింట్ రౌండ్‌లను స్వయంగా నడిపి, ప్రతి
  `input_required` పంక్తినీ Python క్లయింట్‌లా ముద్రిస్తుంది. `call()` రౌండ్‌లను మీ కోసం నడిపిస్తుంది
  నమోదు చేసిన హ్యాండ్లర్ ద్వారా; చూడండి
  [రౌండ్‌లను మీరే నడపడం](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **చేస్తుంది:** ప్రతి అభ్యర్థనలో హ్యాండ్లర్ ఉన్న elicitation మోడ్‌లనే ప్రకటిస్తుంది. ఈ క్లయింట్ URL మోడ్‌ను మాత్రమే ప్రకటిస్తుంది. Python క్లయింట్ ఫారమ్, URL రెండింటినీ ప్రకటిస్తుంది
  ఎందుకంటే దాని SDK ఒకే callback కోసం రెండింటినీ ప్రకటిస్తుంది.
  ఎందుకంటే దాని SDK ఒకే callback కోసం రెండింటినీ ప్రకటిస్తుంది.
- **చేయదు:** లేని దాన్ని తిరస్కరించదు `resultType`. 2026-07-28 నుంచి, ఫలితం
  ను కలిగి ఉంటుంది `resultType`, మరియు క్లయింట్ లేని విలువను `complete` గా మాత్రమే పరిగణిస్తుంది
  మునుపటి సంచికల సర్వర్‌ల కోసం. Java SDK 2.2.0 లేని విలువను ప్రతి సర్వర్‌కూ
  `complete` గా డీకోడ్ చేస్తుంది; డీకోడ్ చేసిన రికార్డులు అది
  లేదా కాదా అని తెలియజేయవు కాబట్టి, ఈ క్లయింట్ ఆ తనిఖీని జోడించలేదు. `url_client.py` దాన్ని తిరస్కరిస్తుంది.
- **రూపకల్పన ప్రకారం భిన్నం:** టెర్మినల్‌లో ఇన్‌పుట్ ముగియడాన్ని `cancel`.
  గా పరిగణిస్తారు. Python క్లయింట్ `EOFError`.
- **తో ఆగిపోతుంది.:** క్లయింట్ URLలను దీనితో పార్స్ చేస్తుంది `java.net.URI`, ఇది
  Python పద్ధతికంటే కఠినమైనది `urlsplit`. పార్స్ చేయలేని URLను அது `URI` రద్దు చేస్తుంది.
  ఇది హోస్ట్‌ను ముడి authority నుంచి చదువుతుంది కాబట్టి, ASCII కాని హోస్ట్‌లకూ
  Punycode హెచ్చరిక వస్తుంది.
- **ధృవీకరించబడలేదు:** నిజమైన బ్రౌజర్‌ను దీనితో తెరవడం `Desktop.browse`. ఆటోమేటెడ్
  ను ఉపయోగిస్తాయి `--no-browser`, అందువల్ల బ్రౌజర్ ప్రారంభం కాదు.
- **కవర్ చేయనివి:** Java URL-mode సర్వర్, ఫారమ్ మోడ్, Tasks, ఇతర
  ఎక్స్‌టెన్షన్‌లు.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->