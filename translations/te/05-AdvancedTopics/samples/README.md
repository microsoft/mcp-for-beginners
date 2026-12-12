# అమలు చేయదగిన అధునాతన MCP ఉదాహరణలు

ఈ నమూనాలు లక్ష్యంగా చేసుకున్నవి [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Pythonను ఉపయోగించండి **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, మరియు
`azure-ai-ml` **1.35.2**, లో పూర్తి వెర్షన్ పిన్‌లతో
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). `pytest` **9.2.0**.
బహుళ రౌండ్-ట్రిప్ అభ్యర్థనలు (MRTR) సర్వర్ ఇన్‌పుట్‌ను అభ్యర్థించడానికి ముందు క్లయింట్
ప్రతిస్పందనతో ఆపరేషన్‌ను మళ్లీ ప్రయత్నించేలా చేస్తాయి.

అనుసరించండి [మాడ్యూల్ సెటప్ సూచనలను](../README.md#run-and-validate) సృష్టించి, సక్రియం చేయడానికి
నుండి `05-AdvancedTopics`, ఈ ఆదేశాన్ని అమలు చేయండి:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| మూలం | పాఠం | బాహ్య సేవ |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) మరియు [క్లయింట్](../../../../05-AdvancedTopics/samples/advanced_client.py) | సందర్భ హ్యాండ్లర్లు, రూటింగ్, మీడియా, ప్రోగ్రెస్, వనరులు, ప్రాంప్ట్‌లు, MRTR | ఏదీ లేదు; పబ్లిక్ సింథటిక్ ఫిక్చర్‌లు |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | స్టేట్‌లెస్ Streamable HTTP, Host/Origin తనిఖీలు | ఏదీ లేదు; గణితం మాత్రమే, స్థానికంగా మరియు ప్రామాణీకరణ లేకుండా |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | పరిమిత స్ట్రీమ్ అడాప్టర్ మరియు క్లీనప్ | ఏదీ లేదు; ప్రాసెస్‌లోని SDK క్యూ‌లు |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Sampling కోసం నేరుగా ప్రొవైడర్‌ను భర్తీ చేయడం | కాన్ఫిగర్ చేసిన Foundry మోడల్ డిప్లాయ్‌మెంట్ |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | సమీక్షించిన Azure ML జాబ్ మరియు రిజిస్టర్ చేసిన మోడల్ టూల్ | కాన్ఫిగర్ చేసిన వర్క్‌స్పేస్, జాబ్ మరియు మోడల్ |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | భాగస్వామ్య MCP ఆధారాలపై ఇద్దరు పరస్పర విరుద్ధ ఏజెంట్‌లు మరియు ఒక న్యాయనిర్ణేత | ఇంజెక్ట్ చేసిన ప్రొవైడర్ క్లయింట్ |
| [సెర్చ్ సర్వర్](../../../../05-AdvancedTopics/web-search-mcp/server.py) | నాలుగు SerpAPI టూల్స్ | లైవ్ అమలుకు SerpAPI కీ |
| [Foundry బ్రిడ్జ్](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | ఆధునిక MCP ద్వారా ఆమోదించిన ఏజెంట్ ఫంక్షన్ కాల్‌లు | కాన్ఫిగర్ చేసిన Foundry ప్రాజెక్ట్ |

చెల్లింపు క్లౌడ్ ప్రొవైడర్‌లను వాటి సరిహద్దు వద్ద మాక్ చేస్తాయి/ఉత్పత్తి
ఫాల్‌బ్యాక్‌గా ఎప్పుడూ ఉపయోగించవు. స్థానిక పరీక్షలు లైవ్ Azure/Foundry, SerpAPI లేదా
పంపిణీ చేయబడిన బ్రోకర్‌లను పరీక్షించవు; వాటికి కేటాయించిన వనరులు మరియు ఆధారాలు అవసరం. స్థానిక పరీక్షలో ఉత్తీర్ణత సాధించినంత మాత్రాన
క్లౌడ్ ప్రామాణీకరణ లేదా సామర్థ్యం నిర్ధారించబడినట్లు కాదు.

కాంటెక్స్ట్ సర్వర్ గుర్తింపును ప్రారంభించిన OS వినియోగదారుతో బంధిస్తుంది; ఇది
స్థానిక stdio కోసం మాత్రమే అనుకూలం. దీన్ని భాగస్వామ్య HTTP సేవగా అందుబాటులో ఉంచవద్దు. రక్షిత రిమోట్ వనరుల కోసం
[OAuth ఉదాహరణను](../mcp-oauth2-demo/README.md) మరియు
[భద్రతా మార్గదర్శకాలను](../mcp-security/README.md) ఉపయోగించండి.

అంతర్లీన SDK APIల కోసం, చూడండి
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry ఫంక్షన్ కాలింగ్](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
మరియు [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

తిరిగి వెళ్లండి [మాడ్యూల్ సూచికకు](../README.md) పాఠం మరియు దాని అభ్యాసాన్ని ఎంచుకోవడానికి.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->