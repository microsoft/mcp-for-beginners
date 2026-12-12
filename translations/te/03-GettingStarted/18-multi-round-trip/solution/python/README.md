# Pythonలో బహుళ రౌండ్-ట్రిప్ ఇన్‌పుట్

ఈ పాఠం లక్ష్యంగా చేసుకునేది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

తిరిగి ఇవ్వడం నేర్చుకోండి `input_required`, స్థితిని భద్రపరచడం, వినియోగదారు నిర్ణయం పొందడం, మరియు
ఖచ్చితమైన స్థితి ప్రతిధ్వనితో మళ్లీ ప్రయత్నించడం. చదవండి
[పాఠం యొక్క గుర్తింపు మరియు రీప్లే హద్దులను](../../README.md#protect-continuation-state).

## ముందస్తు అవసరాలు మరియు సెటప్

Python 3.13.17 ఉపయోగించండి. ఈ డైరెక్టరీలో:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOSలో/Linuxలో, దీనితో యాక్టివేట్ చేయండి `source .venv/bin/activate` బదులుగా.
వెర్షన్‌లను MCP SDK 2.3.0, Uvicorn 0.54.0, మరియు httpx2 2.17.0కు స్థిరపరిచారు.
SDK మద్దతు కనీస వెర్షన్ 2.0.0; ఈ నమూనా రిపోజిటరీలోని మరింత కొత్త లక్ష్య వెర్షన్‌ను ఉపయోగిస్తుంది.

## నడపండి

```powershell
python -W error client.py
```

ఇలా ఆశించండి `input_required: original request has ended`ను ఆశించండి. టైప్ చేయండి `brief` అని అడిగినప్పుడు
అని అడిగితే, ఆపై ఇలా ఆశించండి `complete: brief note about MCP`. దీనితో మళ్లీ ప్రయత్నించండి `decline`
లేదా `cancel`; ఎలాంటి నోట్ ఉండకూడదు. క్లయింట్ ఎప్పుడూ సమ్మతిని స్వయంచాలకంగా అందించదు.

HTTP కోసం, ఈ సర్వర్‌ను నడుస్తూనే ఉంచండి:

```powershell
python -W error server.py --http
```

అదే వాతావరణంతో మరో టెర్మినల్‌లో:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

ఈ పరస్పర చర్య కూడా అదే. Ctrl+Cతో సర్వర్‌ను ఆపండి.

## URL-మోడ్ ల్యాబ్‌ను నడపండి

`url_server.py` అందిస్తుంది `demo_forecast`, ఇది కల్పిత API కీని సేకరించే
దాని స్వంత లూప్‌బ్యాక్ పేజీని. `url_client.py` ఖచ్చితమైన URLని చూపిస్తుంది, అది
బ్రౌజర్‌ను తెరవడానికి ముందు అనుమతి అడుగుతుంది, URLని తానే ఎప్పుడూ పొందదు, మరియు ఫలితం కోసం అసలు కాల్‌ను మళ్లీ ప్రయత్నిస్తుంది
ఫలితం కోసం. ముందుగా చదవండి
[పాఠం యొక్క వివరణాత్మక మార్గదర్శిని](../../README.md#ask-in-the-browser-without-exposing-credentials)
ముందుగా.

```powershell
python -W error url_client.py
```

టైప్ చేయండి `open`, పేజీలో ఇలా సైన్ ఇన్ చేయండి `local-process`, ఇలాంటి కీని నమోదు చేయండి
`demo-key-12345`, ఆపై టెర్మినల్‌లో Enter నొక్కండి. ఇలా ఆశించండి
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
దీనికి బదులుగా టైప్ చేయండి `decline` చూడటానికి
`error: decline: the demo service isn't connected, so no forecast was fetched`.
జోడించండి `--no-browser` బ్రౌజర్‌ను తెరవడానికి బదులుగా URLని ముద్రించడానికి.

HTTP కోసం, నడుస్తూ ఉంచండి `python -W error url_server.py --http` ఆపై నడపండి:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

పేజీలో ఇలా సైన్ ఇన్ చేయండి `local-alice`, ఈ క్లయింట్ పంపే గుర్తింపు.

రెండు క్లయింట్లూ గుర్తించని `resultType` ను పూర్తి అయినట్లుగా పరిగణించకుండా తిరస్కరిస్తాయి; చూడండి
పూర్తిగా పరిగణించకుండా; చూడండి
[మీరు చర్య తీసుకునే ముందు resultTypeను తనిఖీ చేయండి](../../README.md#check-resulttype-before-you-act).

## ధృవీకరించండి

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

ప్రోటోకాల్ పరీక్షల్లో ఐదు విజయవంతమవుతాయని ఆశించండి, `Ran 27 tests` తో `OK` URL-మోడ్ కోసం
మరియు `resultType` పరీక్షలు, అలాగే `preview_note` టూల్. పరీక్షలు ప్రారంభించి ఆపుతాయి
వాటి స్వంత సర్వర్లను, అలాగే ప్రారంభించే ముందు ప్రతి HTTP సర్వర్ స్పందించే వరకు వేచి ఉంటాయి.
Inspector డిస్కవరీని తనిఖీ చేస్తుంది; SDK క్లయింట్ పరీక్షలు పూర్తి రౌండ్-ట్రిప్‌ను పరీక్షిస్తాయి.
చూడండి [API మూలాలు మరియు ఆధారాలు](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->