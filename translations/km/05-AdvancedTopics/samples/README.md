# ឧទាហរណ៍ MCP កម្រិតខ្ពស់ដែលអាចដំណើរការបាន

ឧទាហរណ៍ទាំងនេះប្រើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
ប្រើ Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, និង
`azure-ai-ml` **1.35.2**, ជាមួយនឹងកំណែដែលបានកំណត់យ៉ាងពេញលេញនៅក្នុង
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). ការធ្វើតេស្តប្រើ `pytest` **9.2.0**.
សំណើធ្វើដំណើរទៅមកច្រើនជុំ (MRTR) អនុញ្ញាតឱ្យម៉ាស៊ីនមេស្នើសុំទិន្នន័យបញ្ចូល មុនពេលម៉ាស៊ីនភ្ញៀវ
ព្យាយាមប្រតិបត្តិការម្តងទៀតដោយប្រើចម្លើយតប។

អនុវត្តតាម [ការដំឡើងម៉ូឌុល](../README.md#run-and-validate) ដើម្បីបង្កើត និងធ្វើឱ្យសកម្ម
បរិស្ថាននិម្មិត។ ពី `05-AdvancedTopics`សូមដំណើរការ៖

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| ប្រភព | មេរៀន | សេវាកម្មខាងក្រៅ |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) និង [ម៉ាស៊ីនភ្ញៀវ](../../../../05-AdvancedTopics/samples/advanced_client.py) | ការគ្រប់គ្រង Context, ការបញ្ជូន, មេឌៀ, វឌ្ឍនភាព, ធនធាន, ប្រអប់បញ្ចូល, MRTR | គ្មាន; ទិន្នន័យសាកល្បងសំយោគសាធារណៈ |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Streamable HTTP គ្មានស្ថានភាព, Host/ការត្រួតពិនិត្យ Origin | គ្មាន; គណនានព្វន្តប៉ុណ្ណោះ ក្នុងតំបន់ និងគ្មានការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | អាដាប់ទ័រស្ទ្រីមដែលមានដែនកំណត់ និងការសម្អាតធនធាន | គ្មាន; ជួរ SDK ក្នុងដំណើរការតែមួយ |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | ការជំនួសអ្នកផ្តល់សេវាដោយផ្ទាល់សម្រាប់ Sampling | ការដាក់ឱ្យប្រើប្រាស់ម៉ូដែល Foundry ដែលបានកំណត់រចនាសម្ព័ន្ធ |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | ឧបករណ៍ការងារ Azure ML និងម៉ូដែលដែលបានចុះបញ្ជី ដែលបានពិនិត្យរួច | Workspace, ការងារ និងម៉ូដែលដែលបានកំណត់រចនាសម្ព័ន្ធ |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | ភ្នាក់ងារពីរដែលមានមតិផ្ទុយគ្នា បូកនឹងចៅក្រម ដោយប្រើភស្តុតាង MCP រួមគ្នា | ម៉ាស៊ីនភ្ញៀវអ្នកផ្តល់សេវាដែលបានបញ្ចូល |
| [ម៉ាស៊ីនមេស្វែងរក](../../../../05-AdvancedTopics/web-search-mcp/server.py) | ឧបករណ៍ SerpAPI ចំនួនបួន | សោ SerpAPI សម្រាប់ការប្រតិបត្តិការផ្ទាល់ |
| [ស្ពាន Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | ការហៅមុខងារភ្នាក់ងារដែលបានអនុម័ត តាមរយៈ MCP ទំនើប | គម្រោង Foundry ដែលបានកំណត់រចនាសម្ព័ន្ធ |

ការធ្វើតេស្តក្លែងធ្វើអ្នកផ្តល់សេវា/Cloud ដែលមានការចំណាយ នៅតាមព្រំដែនរបស់ពួកវា មិនមែនជាការ
បម្រុងទុកសម្រាប់ផលិតកម្មទេ។ ការធ្វើតេស្តក្នុងតំបន់មិនសាកល្បង Azure ផ្ទាល់/Foundry, SerpAPI ឬ
ឈ្មួញកណ្តាលចែកចាយទេ; វាត្រូវការធនធាន និងព័ត៌មានសម្ងាត់ដែលបានរៀបចំជាមុន។ គ្មាន
ការធ្វើតេស្តក្នុងតំបន់ណាដែលជោគជ័យ អាចបញ្ជាក់ពីការអនុញ្ញាត ឬសមត្ថភាពលើ Cloud បានទេ។

ការផ្គូផ្គងអត្តសញ្ញាណរបស់ម៉ាស៊ីនមេ context គឺផ្អែកលើអ្នកប្រើប្រាស់ OS ដែលបើកដំណើរការ ហើយសមស្រប
សម្រាប់ stdio ក្នុងតំបន់ប៉ុណ្ណោះ។ កុំបើកវាជាសេវា HTTP រួមគ្នា។ សូមប្រើ
[ឧទាហរណ៍ OAuth](../mcp-oauth2-demo/README.md) និង
[ការណែនាំអំពីសុវត្ថិភាព](../mcp-security/README.md) សម្រាប់ធនធានពីចម្ងាយដែលមានការការពារ។

សម្រាប់ API របស់ SDK ដែលជាមូលដ្ឋាន សូមមើល
[SDK Python](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[ការហៅមុខងារ Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
និង [SDK Azure ML](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

ត្រឡប់ទៅ [លិបិក្រមម៉ូឌុល](../README.md) ដើម្បីជ្រើសរើសមេរៀន និងលំហាត់របស់វា។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->