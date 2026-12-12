# പ്രവർത്തിപ്പിക്കാവുന്ന വിപുലമായ MCP ഉദാഹരണങ്ങൾ

ഈ ഉദാഹരണങ്ങൾ ലക്ഷ്യമിടുന്നത് [MCP സ്പെസിഫിക്കേഷൻ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python ഉപയോഗിക്കുക **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, കൂടാതെ
`azure-ai-ml` **1.35.2**, ഇതിലെ പൂർണ്ണമായ പതിപ്പ്-പിൻ നിർദ്ദേശങ്ങളോടെ
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). `pytest` **9.2.0**.
മൾട്ടി-റൗണ്ട്-ട്രിപ്പ് അഭ്യർത്ഥനകൾ (MRTR) ഒരു സെർവറിന് ഇൻപുട്ട് അഭ്യർത്ഥിക്കാൻ അനുവദിക്കുന്നു, അതിന് മുമ്പ് ഒരു ക്ലയന്റ്
പ്രതികരണം ഉപയോഗിച്ച് പ്രവർത്തനം വീണ്ടും ശ്രമിക്കുന്നു.

പിന്തുടരുക [മൊഡ്യൂൾ സജ്ജീകരണം](../README.md#run-and-validate) സൃഷ്ടിച്ച് സജീവമാക്കാൻ
ഒരു വെർച്വൽ എൻവയോൺമെന്റ്. ഇതിൽ നിന്ന് `05-AdvancedTopics`ൽ നിന്ന്, പ്രവർത്തിപ്പിക്കുക:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| ഉറവിടം | പാഠം | ബാഹ്യ സേവനം |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) കൂടാതെ [ക്ലയന്റ്](../../../../05-AdvancedTopics/samples/advanced_client.py) | സന്ദർഭ ഹാൻഡിലുകൾ, റൂട്ടിംഗ്, മീഡിയ, പുരോഗതി, ഉറവിടങ്ങൾ, പ്രോംപ്റ്റുകൾ, MRTR | ഒന്നുമില്ല; പൊതുവായ കൃത്രിമ ടെസ്റ്റ് ഡാറ്റ |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | സ്റ്റേറ്റ്ലെസ് Streamable HTTP, Host/Origin പരിശോധനകൾ | ഒന്നുമില്ല; ഗണിതം മാത്രം, പ്രാദേശികവും പ്രാമാണീകരണമില്ലാത്തതും |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | പരിധി നിശ്ചയിച്ച സ്ട്രീം അഡാപ്റ്ററും ക്ലീൻഅപ്പും | ഒന്നുമില്ല; പ്രോസസ്സിനുള്ളിലെ SDK ക്യൂകൾ |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Sampling-ന് പകരമുള്ള നേരിട്ടുള്ള പ്രൊവൈഡർ | ക്രമീകരിച്ച Foundry മോഡൽ വിന്യാസം |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | പരിശോധിച്ച Azure ML ജോലിയും രജിസ്റ്റർ ചെയ്ത മോഡൽ ടൂളും | ക്രമീകരിച്ച വർക്ക്‌സ്‌പേസ്, ജോലി, മോഡൽ |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | പങ്കിട്ട MCP തെളിവുകളെ അടിസ്ഥാനമാക്കിയുള്ള രണ്ട് എതിർ ഏജന്റുമാരും ഒരു വിധികർത്താവും | നൽകിയ പ്രൊവൈഡർ ക്ലയന്റ് |
| [തിരയൽ സെർവർ](../../../../05-AdvancedTopics/web-search-mcp/server.py) | നാല് SerpAPI ടൂളുകൾ | തത്സമയ നിർവഹണത്തിനുള്ള SerpAPI കീ |
| [Foundry ബ്രിഡ്ജ്](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | ആധുനിക MCP മുഖേനയുള്ള അംഗീകരിച്ച ഏജന്റ് ഫംഗ്ഷൻ വിളികൾ | ക്രമീകരിച്ച Foundry പ്രോജക്റ്റ് |

പണം ഈടാക്കുന്ന/ക്ലൗഡ് പ്രൊവൈഡർമാരെ അവയുടെ അതിർത്തിയിൽ മാത്രം ടെസ്റ്റുകൾ മോക് ചെയ്യുന്നു; ഒരിക്കലും പ്രൊഡക്ഷൻ
ഫോൾബാക്കായി അല്ല. പ്രാദേശിക ടെസ്റ്റുകൾ തത്സമയ Azure/Foundry, SerpAPI, അല്ലെങ്കിൽ
വിതരിത ബ്രോക്കറുകൾ എന്നിവ പരീക്ഷിക്കുന്നില്ല; അവയ്ക്ക് ഒരുക്കിയ വിഭവങ്ങളും ക്രെഡൻഷ്യലുകളും ആവശ്യമാണ്. പ്രാദേശിക ടെസ്റ്റ് വിജയിക്കുന്നതുകൊണ്ട്
ക്ലൗഡ് അംഗീകാരമോ ശേഷിയോ ഉറപ്പാകുന്നില്ല.

സന്ദർഭ സെർവറിന്റെ ഐഡന്റിറ്റി ബന്ധിപ്പിക്കുന്നത് അത് ആരംഭിച്ച OS ഉപയോക്താവിനോടാണ്; ഇത് അനുയോജ്യം
പ്രാദേശിക stdio-യ്ക്ക് മാത്രം. ഇത് പങ്കിട്ട HTTP സേവനമായി പുറത്തുവിടരുത്. സംരക്ഷിത വിദൂര വിഭവങ്ങൾക്കായി
[OAuth ഉദാഹരണം](../mcp-oauth2-demo/README.md) കൂടാതെ
[സുരക്ഷാ മാർഗ്ഗനിർദ്ദേശം](../mcp-security/README.md) ഉപയോഗിക്കുക.

അടിസ്ഥാന SDK API-കൾക്കായി, കാണുക
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry ഫംഗ്ഷൻ കോളിംഗ്](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
കൂടാതെ [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

മടങ്ങുക [മൊഡ്യൂൾ സൂചികയിലേക്ക്](../README.md) ഒരു പാഠവും അതിന്റെ അഭ്യാസവും തിരഞ്ഞെടുക്കാൻ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->