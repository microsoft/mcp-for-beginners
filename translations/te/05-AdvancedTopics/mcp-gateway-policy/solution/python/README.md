# Python‌లో గేట్‌వే విధానం

> ఈ పాఠం లక్ష్యంగా పెట్టుకునేది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

లూప్‌బ్యాక్‌లో policy gateway, MCP server, provider stubలను నడిపి, ఆపై
host client హెడర్‌లను ఎలా ప్రతిబింబిస్తుందో, scopes‌ను ఎలా పెంచుతుందో, trace‌ను ఎలా తీసుకెళ్తుందో, అలాగే
కోల్పోయిన write‌ను సురక్షితంగా మళ్లీ ప్రయత్నిస్తుందో చూడండి. ముందుగా [పాఠం సారాంశం](../../README.md) చూడండి.

## ముందస్తు అవసరాలు మరియు సెటప్

Python 3.13.17 ఉపయోగించండి. ఈ డైరెక్టరీలో:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOSలో/Linuxలో, దీనితో సక్రియం చేయండి `source .venv/bin/activate` బదులుగా.
ఒక్క pin మాత్రమే MCP SDK 2.3.0. ఈ lab ఇంకా దిగుమతి చేసుకుంటుంది `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`మరియు `opentelemetry-api`వీటిని
ఆ SDK విడుదల ఇన్‌స్టాల్ చేస్తుంది.

## నడపండి

```powershell
python -W error client.py
```

client provider, MCP server, gatewayలను అందుబాటులో ఉన్న
loopback పోర్ట్‌లలో ప్రారంభించి, ఒక walkthrough నడిపి, ఐదు JSON పంక్తులను ముద్రిస్తుంది. వాటిని
వీటితో పోల్చండి [ఆశించిన అవుట్‌పుట్](../../README.md#run-the-lab).

మీ స్వంత requests పంపగలిగేలా stack‌ను నడుస్తూనే ఉంచడానికి, నడపండి
`python gateway.py --port 8765`. ఇది gateway URLను, lab issuerను ముద్రించి,
మీరు Ctrl+C నొక్కే వరకు నడుస్తుంది. ఈ డైరెక్టరీలోని మరో terminalలో, ఆ gateway కోసం
ఒక lab token‌ను సృష్టించండి:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

దాన్ని `Authorization: Bearer <token>` పాఠం వివరించే routing headers‌తో పంపండి.
header ఉన్న ఏ request‌నైనా gateway తిరస్కరిస్తుంది, `Origin` header
కాబట్టి వంటి non-browser client‌ను ఉపయోగించండి `curl`.

## ఫైళ్లు

| ఫైల్ | ఇందులో ఉన్నది |
| --- | --- |
| `gateway.py` | policy gateway, `running_stack()` helper, అలాగే dropped-response fault. |
| `server.py` | `MCPServer` తో `get_forecast` మరియు `book_slot`, idempotent `BookingStore`, మరియు `ProviderStub`. |
| `client.py` | `HostClient`: header‌ల ప్రతిబింబం, పరిమిత step-up, trace context, సురక్షితమైన retries. |
| `tokens.py` | lab issuer: HS256 tokens, scope hierarchy, consent, అలాగే వీటితో code exchange `iss`. |
| `tracing.py` | W3C `traceparent` parsing, baggage filtering, మరియు in-memory span log. |
| `test_gateway.py` | ప్రమాణాల వారీగా విభజించిన 44 tests. |

## ధృవీకరించండి

```powershell
python -W error -m unittest -v test_gateway
```

44 tests పాస్ అవుతాయని ఆశించండి. ఇవి offlineలో నడుస్తాయి; bind అయ్యేది `127.0.0.1` కు
తాత్కాలిక పోర్ట్‌లపైనే. `python -m pytest -q` అదే tests‌ను నడుపుతుంది.

| Test class | ప్రమాణం |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, అలాగే protocol version bodyతో సరిపోతాయి; `tools/list` లేకుండా `Mcp-Name` పాస్ అవుతుంది. |
| `McpParamTests` | చెల్లుబాటు అయ్యే `Region` annotation, చెల్లని annotations, మరియు header/body సరిపోలకపోవడం. |
| `AuthorizationTests` | issuer, audience, expiry, signature వైఫల్యాలు (401) scope వైఫల్యాల నుంచి వేరుగా ఉంటాయి (403); headers ఎప్పుడూ అనుమతి ఇవ్వవు. |
| `StepUpTests` | Challenge, consent, scopes కలయిక, ఒక retry, refusal, పరిమిత retries, మరియు RFC 9207 `iss`. |
| `TraceTests` | provider అంతటా ఒకే trace ID, parent links ఉంటాయి; ఇవి భద్రపరచబడతాయి `tracestate`, సున్నితమైన baggage తొలగించబడుతుంది. |
| `DroppedResponseTests` | అదే operation keyతో కొత్త request ID వస్తే, ఒక booking మాత్రమే సృష్టించబడుతుంది. |
| `DemoTests` | `client.py` పాఠంలో వివరించిన అవుట్‌పుట్‌ను ముద్రిస్తుంది. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->