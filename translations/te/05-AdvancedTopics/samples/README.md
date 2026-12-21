# అమలు చేయగల అధునాతన MCP ఉదాహరణలు

ఈ నమూనాలు లక్ష్యంగా చేసుకున్నవి [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python ఉపయోగించండి **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, మరియు
`azure-ai-ml` **1.35.2**, లోని పూర్తి పిన్‌లతో
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). పరీక్షలు ఉపయోగించేవి `pytest` **9.2.0**.
బహుళ రౌండ్-ట్రిప్ అభ్యర్థనలు (MRTR) క్లయింట్‌కు ముందు సర్వర్ ఇన్‌పుట్‌ను అభ్యర్థించడానికి అనుమతిస్తాయి
ప్రతిస్పందనతో ఒక ఆపరేషన్‌ను మళ్లీ ప్రయత్నిస్తుంది.

అనుసరించండి [మాడ్యూల్ సెటప్ సూచనలను](../README.md#run-and-validate) సృష్టించి సక్రియం చేయడానికి
వర్చువల్ ఎన్విరాన్‌మెంట్‌ను. దీని నుంచి `05-AdvancedTopics`, అమలు చేయండి:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| మూలం | పాఠం | బాహ్య సేవ |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) మరియు [క్లయింట్](../../../../05-AdvancedTopics/samples/advanced_client.py) | సందర్భ హ్యాండిల్స్, రూటింగ్, మీడియా, ప్రోగ్రెస్, వనరులు, ప్రాంప్ట్‌లు, MRTR | ఏదీ లేదు; పబ్లిక్ సింథటిక్ ఫిక్చర్లు |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | స్టేట్‌లెస్ Streamable HTTP, Host/Origin తనిఖీలు | ఏదీ లేదు; అంకగణితం మాత్రమే, స్థానికం మరియు ప్రామాణీకరణ లేనిది |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | పరిమిత స్ట్రీమ్ అడాప్టర్ మరియు క్లీన్‌అప్ | ఏదీ లేదు; ప్రాసెస్‌లోని SDK క్యూ‌లు |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Sampling కోసం నేరుగా ప్రొవైడర్‌ను భర్తీ చేయడం | కాన్ఫిగర్ చేసిన Foundry మోడల్ డిప్లాయ్‌మెంట్ |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | సమీక్షించిన Azure ML జాబ్ మరియు నమోదిత మోడల్ టూల్ | కాన్ఫిగర్ చేసిన వర్క్‌స్పేస్, జాబ్, మరియు మోడల్ |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | భాగస్వామ్య MCP ఆధారాలపై ఇద్దరు విరుద్ధ ఏజెంట్లు మరియు ఒక న్యాయనిర్ణేత | చొప్పించిన ప్రొవైడర్ క్లయింట్ |
| [శోధన సర్వర్](../../../../05-AdvancedTopics/web-search-mcp/server.py) | నాలుగు SerpAPI టూల్స్ | ప్రత్యక్ష అమలుకు SerpAPI కీ |
| [Foundry బ్రిడ్జ్](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | ఆధునిక MCP ద్వారా ఆమోదిత ఏజెంట్ ఫంక్షన్ కాల్‌లు | కాన్ఫిగర్ చేసిన Foundry ప్రాజెక్ట్ |

పరీక్షలు చెల్లింపు/క్లౌడ్ ప్రొవైడర్లను వాటి సరిహద్దులో మాక్ చేస్తాయి; ఉత్పత్తి
ఫాల్‌బ్యాక్‌గా ఎప్పుడూ కాదు. స్థానిక పరీక్షలు ప్రత్యక్ష Azure/Foundry, SerpAPI, లేదా
పంపిణీ చేయబడిన బ్రోకర్‌లను పరీక్షించవు; వాటికి కేటాయించిన వనరులు మరియు ఆధారాలు అవసరం. ఏ
స్థానిక పరీక్షలో ఉత్తీర్ణత సాధించినంత మాత్రాన క్లౌడ్ అధికారీకరణ లేదా సామర్థ్యం నిర్ధారితమైందని కాదు.

సందర్భ సర్వర్ గుర్తింపు బంధనం దాన్ని ప్రారంభించిన OS వినియోగదారుడిపై ఆధారపడి ఉంటుంది; ఇది
స్థానిక stdio కోసం మాత్రమే అనుకూలం. దీన్ని భాగస్వామ్య HTTP సేవగా బహిర్గతం చేయవద్దు. రక్షిత రిమోట్ వనరుల కోసం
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