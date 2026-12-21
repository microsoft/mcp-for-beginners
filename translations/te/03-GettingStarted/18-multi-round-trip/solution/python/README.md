# Pythonలో బహుళ రౌండ్-ట్రిప్ ఇన్‌పుట్

ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

తిరిగి ఇవ్వడం నేర్చుకోండి `input_required`, స్థితిని రక్షించండి, వినియోగదారు నిర్ణయాన్ని పొందండి, మరియు
ఖచ్చితమైన స్థితి ప్రతిధ్వనితో మళ్లీ ప్రయత్నించండి. పాఠం యొక్క
[గుర్తింపు మరియు రీప్లే హద్దులను చదవండి](../../README.md#protect-continuation-state).

## ముందస్తు అవసరాలు మరియు సెటప్

Python 3.13.17 ఉపయోగించండి. ఈ డైరెక్టరీలో:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOSలో/Linuxలో, దీనితో సక్రియం చేయండి `source .venv/bin/activate` బదులుగా.
నిర్దిష్ట వెర్షన్లు MCP SDK 2.3.0, Uvicorn 0.54.0, మరియు httpx2 2.17.0.
SDK మద్దతు కనిష్ఠ వెర్షన్ 2.0.0; ఈ నమూనా కొత్త రిపోజిటరీ లక్ష్య వెర్షన్‌ను ఉపయోగిస్తుంది.

## నడపండి

```powershell
python -W error client.py
```

ఇలా ఆశించండి `input_required: original request has ended`. అని టైప్ చేయండి `brief` అడిగినప్పుడు
ప్రాంప్ట్ వచ్చిన తర్వాత, ఇలా ఆశించండి `complete: brief note about MCP`దీనితో మళ్లీ ప్రయత్నించండి `decline`
లేదా `cancel`; ఎలాంటి నోట్ ఉండకూడదు. క్లయింట్ ఎప్పుడూ స్వయంచాలకంగా సమ్మతిని అందించదు.

HTTP కోసం, ఈ సర్వర్‌ను నడుస్తూనే ఉంచండి:

```powershell
python -W error server.py --http
```

అదే వాతావరణం ఉన్న మరో టెర్మినల్‌లో:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

పరస్పర చర్య అదే విధంగా ఉంటుంది. Ctrl+Cతో సర్వర్‌ను ఆపండి.

## URL-మోడ్ ల్యాబ్‌ను నడపండి

`url_server.py` బయటపెడుతుంది `demo_forecast`, ఇది కల్పిత API కీని సేకరిస్తుంది
దాని స్వంత లూప్‌బ్యాక్ పేజీలో. `url_client.py` ఖచ్చితమైన URLను చూపిస్తుంది, దాన్ని తెరవడానికి ముందు అడుగుతుంది
బ్రౌజర్‌ను తెరుస్తుంది, URLను తానే ఎప్పుడూ పొందదు, మరియు ఫలితం కోసం అసలు కాల్‌ను మళ్లీ ప్రయత్నిస్తుంది
దాని గురించి. ముందుగా
[పాఠం యొక్క వివరణను](../../README.md#ask-in-the-browser-without-exposing-credentials)
చదవండి.

```powershell
python -W error url_client.py
```

టైప్ చేయండి `open`పేజీలో ఈ పేరుతో సైన్ ఇన్ చేయండి `local-process`ఉదాహరణకు ఈ కీని నమోదు చేయండి
`demo-key-12345`, తర్వాత టెర్మినల్‌లో Enter నొక్కండి. ఇలా ఆశించండి
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
టైప్ చేయండి `decline` బదులుగా, ఇలా చూడటానికి
`error: decline: the demo service isn't connected, so no forecast was fetched`.
జోడించండి `--no-browser` బ్రౌజర్‌ను తెరవడానికి బదులుగా URLను ముద్రించడానికి.

HTTP కోసం, నడుస్తూ ఉండనివ్వండి `python -W error url_server.py --http` , ఆపై ఇలా నడపండి:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

పేజీలో ఈ పేరుతో సైన్ ఇన్ చేయండి `local-alice`, ఈ క్లయింట్ పంపే గుర్తింపు.

రెండు క్లయింట్లు తమకు తెలియని `resultType` దాన్ని పూర్తయినదిగా పరిగణించకుండా తిరస్కరిస్తాయి; చూడండి
పూర్తయిందిగా భావించే ముందు resultTypeను తనిఖీ చేయండి
[చర్య తీసుకునే ముందు resultTypeను తనిఖీ చేయండి](../../README.md#check-resulttype-before-you-act).

## ధృవీకరించండి

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

ఐదు ప్రోటోకాల్ పరీక్షలు విజయవంతమవుతాయని ఆశించండి, `Ran 27 tests` తో `OK` URL-మోడ్ కోసం
మరియు `resultType` పరీక్షలతో పాటు, `preview_note` సాధనం. పరీక్షలు తమ సొంత సర్వర్‌లను ప్రారంభించి ఆపుతాయి
మరియు ప్రారంభించే ముందు ప్రతి HTTP సర్వర్ స్పందించే వరకు వేచి ఉంటాయి.
Inspector సేవల గుర్తింపును తనిఖీ చేస్తుంది; SDK క్లయింట్ పరీక్షలు పూర్తి రౌండ్-ట్రిప్‌ను పరీక్షిస్తాయి.
చూడండి [API మూలాలు మరియు ఆధారాలు](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->