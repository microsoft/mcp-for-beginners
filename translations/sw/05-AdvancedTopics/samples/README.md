# Mifano ya kina ya MCP inayoweza kuendeshwa

Sampuli hizi zinalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Tumia Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, na
`azure-ai-ml` **1.35.2**, pamoja na matoleo yote yaliyobainishwa katika
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Majaribio hutumia `pytest` **9.2.0**.
Maombi ya safari nyingi (MRTR) huruhusu seva kuomba ingizo kabla mteja
hajaribu tena operesheni kwa kutumia jibu.

Fuata [usanidi wa moduli](../README.md#run-and-validate) ili kuunda na kuwezesha
Mazingira pepe. Kutoka `05-AdvancedTopics`, endesha:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Chanzo | Somo | Huduma ya nje |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) na [mteja](../../../../05-AdvancedTopics/samples/advanced_client.py) | Vishikio vya muktadha, uelekezaji, midia, maendeleo, rasilimali, vidokezo, MRTR | Hakuna; data za majaribio za kubuniwa zinazopatikana kwa umma |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | HTTP ya Streamable isiyo na hali, ukaguzi wa Host/na Origin | Hakuna; hesabu pekee, ya ndani na isiyohitaji uthibitishaji |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Adapta ya mtiririko yenye mipaka na usafishaji | Hakuna; foleni za SDK za ndani ya mchakato |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Ubadilishaji wa moja kwa moja wa mtoa huduma kwa Sampling | Usambazaji wa modeli ya Foundry uliosanidiwa |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Kazi ya Azure ML iliyokaguliwa na zana ya modeli iliyosajiliwa | Nafasi ya kazi, kazi na modeli zilizosanidiwa |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Wakala wawili wenye misimamo inayokinzana pamoja na hakimu, wakitumia ushahidi wa MCP wa pamoja | Mteja wa mtoa huduma aliyeingizwa |
| [Seva ya utafutaji](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Zana nne za SerpAPI | Ufunguo wa SerpAPI kwa utekelezaji wa moja kwa moja |
| [Daraja la Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Miito ya vitendaji vya wakala iliyoidhinishwa kupitia MCP ya kisasa | Mradi wa Foundry uliosanidiwa |

Majaribio huiga watoa huduma wa wingu wanaolipishwa/kwenye mpaka wao, kamwe si kama njia mbadala ya uzalishaji
ya dharura. Majaribio ya ndani hayajaribu Azure ya moja kwa moja/Foundry, SerpAPI, au
madalali waliosambazwa; hayo yanahitaji rasilimali zilizotolewa na vitambulisho. Hakuna
jaribio la ndani lililofaulu linalothibitisha idhini ya wingu au uwezo wake.

Ufungamanisho wa utambulisho wa seva ya muktadha hutumia mtumiaji wa OS aliyeanzisha seva, na unafaa
kwa stdio ya ndani pekee. Usiifichue kama huduma ya HTTP ya pamoja. Tumia
[mfano wa OAuth](../mcp-oauth2-demo/README.md) na
[mwongozo wa usalama](../mcp-security/README.md) kwa rasilimali za mbali zilizolindwa.

Ili kuona API za msingi za SDK, tazama
[SDK ya Python](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[miito ya vitendaji vya Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
na [SDK ya Azure ML](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Rudi kwenye [faharasa ya moduli](../README.md) ili kuchagua somo na zoezi lake.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->