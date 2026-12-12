# Javaలో URL-mode elicitation క్లయింట్

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఇది `url_client.py`కు చెందిన క్లయింట్‌ను Javaలోకి పోర్ట్ చేసిన రూపం
[URL-mode ల్యాబ్](../../README.md#run-the-url-mode-lab). ఇది అధికారిక
API (`io.modelcontextprotocol.modern`) లోని ఆధునిక
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ను మాత్రమే ఉపయోగించి, Python `url_server.py`తో కమ్యూనికేట్ చేస్తుంది. ఈ ల్యాబ్‌కు Java సర్వర్ లేదు.

క్లయింట్ సర్వర్ పేరు, పూర్తి URL, గమ్య హోస్ట్‌ను చూపించి, ఆపై
ఏదైనా తెరవడానికి ముందు అడుగుతుంది. ఇది URLకు ఎప్పుడూ అభ్యర్థన పంపదు; ఫలితం ఏమిటో తెలుసుకోవడానికి అసలు
ను మళ్లీ ప్రయత్నించడం ద్వారానే తెలుసుకుంటుంది `tools/call`.

## అవసరాలు

- Temurin JDK 25 (25.0.5.1+2తో తనిఖీ చేయబడింది) మరియు Maven 3.9.x.
- ను [Python పరిష్కారం](../python/README.md) ను నడిపే
  `url_server.py` మరియు సమానత్వ తనిఖీ కోసం.

## బిల్డ్ చేసి పరీక్షించండి

లో `solution/java`:

```powershell
mvn -B -ntp verify
```

ను ఆశించండి `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` మరియు
`BUILD SUCCESS`. బిల్డ్ ఫలితాలను ఇక్కడ రాస్తుంది `target/url-client.jar`.

## రన్ చేయండి

STDIO ద్వారా, క్లయింట్ ప్రారంభిస్తుంది `../python/url_server.py` తో `python` నుండి
మీ `PATH`ను. Python వాతావరణాన్ని సక్రియం చేసి, ఆపై `solution/java`:

```powershell
java -jar target/url-client.jar
```

జోడించండి `--python <path>` మరొక ఇంటర్‌ప్రెటర్‌ను ఉపయోగించడానికి, `--no-browser` ను ముద్రించడానికి
బ్రౌజర్ తెరవడానికి బదులుగా, లేదా `--city` నగరాన్ని మార్చడానికి.

టైప్ చేయండి `open`. మీ డిఫాల్ట్ బ్రౌజర్ పేజీని తెరుస్తుంది. ఇలా సైన్ ఇన్ చేయండి `local-process`,
ఇలాంటి కల్పిత కీని నమోదు చేయండి `demo-key-12345`, ఆపై **కనెక్ట్ చేయండి**. కు తిరిగి వెళ్లి
టెర్మినల్‌లో Enter నొక్కండి.

HTTP కోసం, సర్వర్‌ను ప్రారంభించండి `solution/python` దాని వాతావరణం సక్రియంగా ఉండగా:

```powershell
python -W error url_server.py --http
```

ఆపై, మరో టెర్మినల్‌లో `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

క్లయింట్ పంపేది `Bearer local-alice`, కాబట్టి పేజీలో ఇలా సైన్ ఇన్ చేయండి `local-alice`.
ఈ రన్‌లో `--no-browser`ఉపయోగించబడింది; బ్రౌజర్
దశ పూర్తికాకముందు Enter ఒకసారి నొక్కబడింది. ప్రతి రన్‌లో పోర్ట్, లింక్ ID మారుతాయి:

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

సర్వర్‌ను మళ్లీ ప్రారంభించి, క్లయింట్‌ను మరోసారి రన్ చేసి, టైప్ చేయండి `decline` స్పష్టమైన
విజయవంతం కాని ఫలితాన్ని చూడటానికి:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Python క్లయింట్‌తో సమానత్వాన్ని ధృవీకరించండి

Python వాతావరణం సక్రియంగా ఉండగా, `solution/java`లో బిల్డ్ తర్వాత:

```powershell
python -W error parity_check.py
```

ను ఆశించండి `Ran 6 tests` మరియు `OK`. ప్రతి సందర్భం కొత్త `url_server.py`,
తో ప్రారంభమవుతుంది, ఎందుకంటే సర్వర్ కనెక్ట్ అయిన కీని గుర్తుంచుకుంటుంది. స్క్రిప్ట్ వ్యక్తి
సమాధానాలను టైప్ చేసి, బ్రౌజర్‌లా పనిచేస్తుంది: అది పేజీని లోడ్ చేసి, ఆపై ఫారమ్‌ను దాని స్వంత
తో పోస్ట్ చేస్తుంది `Origin`. నిజమైన బ్రౌజర్ ఏదీ తెరుచుకోదు. పరీక్షలు నిరూపించేవి:

- `test_http_open_connect_and_retry`: పోర్ట్‌లు, లింక్ IDలను దాచిన తర్వాత,
  Java మరియు Python ట్రాన్స్‌క్రిప్ట్‌లు ఒకేలా ఉంటాయి. రెండూ సమ్మతి, ముందస్తు
  మళ్లీ ప్రయత్నం, బ్రౌజర్ దశ, ఆపై `complete:`.
- `test_http_decline`: `error: decline:`.
- `test_http_unrecognized_answer_cancels`తో ముగిసే ఒకేలా ఉన్న ట్రాన్స్‌క్రిప్ట్‌లు
  గుర్తించని సమాధానం రద్దు చేస్తుంది; బ్రౌజర్‌ను ఎప్పుడూ తెరవదు.
- `test_stdio_open_connect_and_retry`: STDIO ద్వారా ఒకేలా ఉన్న ట్రాన్స్‌క్రిప్ట్‌లు;
  తో `local-process` సైన్ ఇన్ అవుతుంది.
- `test_unknown_result_type_is_invalid_not_complete`: ప్రాక్సీ
  తుది `resultType` ను `mystery`గా మారుస్తుంది; ఫలితాన్ని
  ముద్రించడానికి బదులుగా Java క్లయింట్ విఫలమవుతుంది.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: ప్రాక్సీ తుది
  ను తీసివేస్తుంది `resultType`మరియు Java క్లయింట్ ఫలితాన్ని పూర్తయినదిగా అంగీకరిస్తుంది.
  చూడండి [ఇక్కడ Java SDK ఏమి చేస్తుంది, ఏమి చేయదు](#what-the-java-sdk-does-and-doesnt-do-here).

లోని JUnit పరీక్షలు `UrlClientTest` నియంత్రణ
మరియు పోలి కనిపించే అక్షరాల నుంచి తప్పించడాన్ని, సమ్మతిని, అలాగే లింక్‌ను రెండుసార్లు తెరవకపోవడాన్ని కవర్ చేస్తాయి.

## అభ్యాస దశలు మరియు ఆధారాలు

ఇవి పాఠంలోని Java సమానత్వ అభ్యాసానికి చెందిన ఆరు దశలు.

1. **ప్రతి అభ్యర్థనపై `elicitation.url` ను ప్రకటించండి.** క్లయింట్ నమోదు చేసేది
   హ్యాండ్లర్‌ను మాత్రమే `ToolSpec.urlElicitation`; SDK ప్రతి
   అభ్యర్థనకు సంబంధించిన క్లయింట్ సామర్థ్యాలను నమోదైన హ్యాండ్లర్ల ఆధారంగా రూపొందిస్తుంది. `url_server.py`
   లేని అభ్యర్థనను తిరస్కరిస్తుంది `elicitation.url` తో `-32021` సృష్టించకముందే
   లింక్‌ను; అందువల్ల మొదటి కాల్, ముందస్తు మళ్లీ ప్రయత్నం రెండూ దీన్ని నిరూపిస్తాయి.
2. **సర్వర్, పూర్తి URL, హోస్ట్‌ను చూపించి, ఆపై అడగండి.** చూడండి
   `UrlModeUser.consent`; ట్రాన్స్‌క్రిప్ట్‌లు Python క్లయింట్‌వాటితో సరిపోతాయి.
3. **తర్వాత మాత్రమే తెరవండి `open`.** మాత్రమే `open` ను కాల్ చేస్తుంది `java.awt.Desktop.browse` (లేదా
   తో URLను ముద్రిస్తుంది `--no-browser`). URLకు
   అభ్యర్థన పంపే కోడ్ క్లయింట్‌లో లేదు. `onlyOpenStartsTheBrowser` సమ్మతి నియమాన్ని తనిఖీ చేస్తుంది.
4. **అసలు కాల్‌ను మళ్లీ ప్రయత్నించండి.** ప్రతి `callOnce()` కొత్త IDతో కొత్త JSON-RPC అభ్యర్థనను పంపుతుంది
   . మళ్లీ ప్రయత్నంలో అదే ఆర్గ్యుమెంట్‌లు, ఖచ్చితమైన `requestState`,
   మరియు `inputResponses.connect`ఉంటాయి. సర్వర్ సీల్ చేసిన స్థితిని అంగీకరిస్తుంది; దాన్ని
   కాల్ చేసినవారికి, ఆర్గ్యుమెంట్‌లకు బంధించి, ప్రక్రియను పూర్తి చేస్తుంది.
5. **తెలియని `resultType`.** ను తిరస్కరించండి
   `test_unknown_result_type_is_invalid_not_complete` లో చూపినట్లుగా, SDK దీన్ని చేస్తుంది. లేని
   `resultType` తెలిసిన లోపం; దీని గురించి తర్వాత వివరించబడుతుంది.
6. **Python క్లయింట్‌లాగే అదే పంక్తులను ముద్రించండి.** నాలుగు ట్రాన్స్‌క్రిప్ట్ పరీక్షలు
   పూర్తి అవుట్‌పుట్‌ను పోలుస్తాయి; అందులో `complete:` మరియు `error: decline:` పంక్తులు కూడా ఉంటాయి.

## ఇక్కడ Java SDK ఏమి చేస్తుంది, ఏమి చేయదు

- **చేస్తుంది:** `ToolSpec.callOnce()` ఒక `CallToolResult` లేదా ఒక
  `InputRequiredResult`ను తిరిగి ఇస్తుంది; కాబట్టి క్లయింట్ రౌండ్‌లను స్వయంగా నడిపి, ప్రతి
  `input_required` పంక్తిని Python క్లయింట్‌లాగే ముద్రిస్తుంది. `call()` రౌండ్‌లను మీ కోసం నడుపుతుంది
  నమోదైన హ్యాండ్లర్ ద్వారా; చూడండి
  [రౌండ్‌లను మీరే నడపడం](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **చేస్తుంది:** ప్రతి అభ్యర్థనలో హ్యాండ్లర్ ఉన్న elicitation mode‌లను మాత్రమే ప్రకటిస్తుంది. ఈ క్లయింట్ URL mode‌ను మాత్రమే ప్రకటిస్తుంది. Python క్లయింట్ ఒకే callback కోసం SDK రెండింటినీ ప్రకటించేలా form
  మరియు URL రెండింటినీ ప్రకటిస్తుంది.
  ఇద్దరికీ ఒకే callback ఉన్నందున.
- **చేయదు:** లేని `resultType`ను తిరస్కరించడం. 2026-07-28 నుంచి, ఫలితం
  ను కలిగి ఉంటుంది `resultType`; విలువ లేనప్పుడు క్లయింట్ దాన్ని `complete` గా పరిగణించేది
  మునుపటి సంచికల సర్వర్‌ల కోసం మాత్రమే. Java SDK 2.2.0 లేని విలువను ప్రతి సర్వర్‌కూ
  `complete` గా డీకోడ్ చేస్తుంది; డీకోడ్ చేసిన రికార్డుల్లో అది
  లేదా కాదా అని తెలియదు, కాబట్టి ఈ క్లయింట్ ఆ తనిఖీని జోడించలేదు. `url_client.py` దాన్ని తిరస్కరిస్తుంది.
- **రూపకల్పన ప్రకారం భిన్నం:** టెర్మినల్‌లో ఇన్‌పుట్ ముగియడాన్ని `cancel`.
  గా పరిగణిస్తుంది. Python క్లయింట్ `EOFError`.
- **తో ఆగిపోతుంది:** క్లయింట్ URLలను పార్స్ చేయడానికి `java.net.URI`ను ఉపయోగిస్తుంది; ఇది
  Python యొక్క `urlsplit`కంటే కఠినమైనది. పార్స్ `URI` చేయలేని URLను అది రద్దు చేస్తుంది.
  ఇది హోస్ట్‌ను అసలు authority నుంచి చదువుతుంది; అందువల్ల ASCII కాని హోస్ట్‌లకూ
  Punycode హెచ్చరిక చూపిస్తుంది.
- **ధృవీకరించబడలేదు:** తో నిజమైన బ్రౌజర్‌ను తెరవడం. `Desktop.browse`ఆటోమేటెడ్
  ఉపయోగించి `--no-browser`తనిఖీలు చేస్తాయి; అందువల్ల బ్రౌజర్ ప్రారంభం కాదు.
- **కవర్ చేయనివి:** Java URL-mode సర్వర్, form mode, Tasks, అలాగే ఇతర
  ఎక్స్‌టెన్షన్‌లు.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->