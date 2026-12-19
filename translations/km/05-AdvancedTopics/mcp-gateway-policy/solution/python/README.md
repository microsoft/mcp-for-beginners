# គោលការណ៍ Gateway ក្នុង Python

> មេរៀននេះផ្អែកលើ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ដំណើរការ policy gateway, MCP server និង provider stub លើ loopback បន្ទាប់មក
សង្កេតមើល host client ឆ្លុះបញ្ចាំង headers បង្កើន scopes បញ្ជូន trace និងសាកល្បងសំណើ
write ដែលបាត់ដោយសុវត្ថិភាព។ សូមអាន [ទិដ្ឋភាពទូទៅនៃមេរៀន](../../README.md) ជាមុនសិន។

## តម្រូវការជាមុន និងការរៀបចំ

ប្រើ Python 3.13.17។ នៅក្នុងថតនេះ៖

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

នៅលើ macOS/Linux សូមបើកដំណើរការដោយប្រើ `source .venv/bin/activate` ជំនួសវិញ។
កំណែដែលកំណត់តែមួយគត់គឺ MCP SDK 2.3.0។ លំហាត់នេះក៏នាំចូល `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`និង `opentelemetry-api`ដែល
កំណែ SDK នោះដំឡើង។

## ដំណើរការ

```powershell
python -W error client.py
```

client ចាប់ផ្ដើម provider, MCP server និង gateway នៅលើ ports ទំនេរ
ក្នុង loopback ដំណើរការការណែនាំមួយជំហានម្ដងៗ ហើយបង្ហាញ JSON ប្រាំបន្ទាត់។ ប្រៀបធៀបលទ្ធផលទាំងនោះ
ជាមួយ [លទ្ធផលដែលរំពឹងទុក](../../README.md#run-the-lab).

ដើម្បីទុក stack ឱ្យដំណើរការ ដូច្នេះអ្នកអាចផ្ញើសំណើផ្ទាល់ខ្លួនបាន សូមដំណើរការ
`python gateway.py --port 8765`។ វាបង្ហាញ URL របស់ gateway និង lab issuer
ហើយដំណើរការរហូតដល់អ្នកចុច Ctrl+C។ នៅក្នុង terminal មួយទៀតក្នុងថតនេះ សូមបង្កើត
lab token សម្រាប់ gateway នោះ៖

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

ផ្ញើវាជា `Authorization: Bearer <token>` ជាមួយ routing headers ដែល
មេរៀនបានពិពណ៌នា។ Gateway បដិសេធសំណើណាមួយដែលមាន `Origin` header
ដូច្នេះសូមប្រើ client ដែលមិនមែនជា browser ដូចជា `curl`.

## ឯកសារ

| ឯកសារ | អ្វីដែលវាមាន |
| --- | --- |
| `gateway.py` | policy gateway, `running_stack()` helper និងកំហុស dropped-response។ |
| `server.py` | `MCPServer` ជាមួយ `get_forecast` និង `book_slot`, ធាតុ idempotent `BookingStore`, និង `ProviderStub`. |
| `client.py` | `HostClient`: ការឆ្លុះបញ្ចាំង headers, ការបង្កើនសិទ្ធិមានកំណត់, បរិបទ trace និងការសាកល្បងសំណើឡើងវិញដោយសុវត្ថិភាព។ |
| `tokens.py` | lab issuer៖ HS256 tokens, ឋានានុក្រម scope, ការយល់ព្រម និងការដោះដូរ code ជាមួយ `iss`. |
| `tracing.py` | W3C `traceparent` ការញែកទិន្នន័យ ការត្រង baggage និងកំណត់ហេតុ span ក្នុង memory។ |
| `test_gateway.py` | តេស្ត 44 ដែលបានចាត់ជាក្រុមតាមលក្ខណៈវិនិច្ឆ័យ។ |

## ផ្ទៀងផ្ទាត់

```powershell
python -W error -m unittest -v test_gateway
```

រំពឹងថាតេស្ត 44 នឹងជោគជ័យ។ វាដំណើរការដោយមិនប្រើអ៊ីនធឺណិត ហើយភ្ជាប់តែទៅ `127.0.0.1` លើ
ports បណ្ដោះអាសន្ន។ `python -m pytest -q` ដំណើរការតេស្តដូចគ្នា។

| ថ្នាក់តេស្ត | លក្ខណៈវិនិច្ឆ័យ |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, ហើយកំណែ protocol ត្រូវគ្នានឹង body; `tools/list` ដោយគ្មាន `Mcp-Name` ជោគជ័យ។ |
| `McpParamTests` | ត្រឹមត្រូវ `Region` annotation, annotations មិនត្រឹមត្រូវ និង header/ដែលមិនត្រូវគ្នានឹង body។ |
| `AuthorizationTests` | ការបរាជ័យរបស់ issuer, audience, expiry និង signature (401) ខុសពីការបរាជ័យផ្នែក scope (403); headers មិនដែលផ្ដល់សិទ្ធិអនុញ្ញាតទេ។ |
| `StepUpTests` | Challenge, ការយល់ព្រម, ការបញ្ចូល scopes រួមគ្នា, ការសាកល្បងម្ដងទៀត, ការបដិសេធ, ការសាកល្បងឡើងវិញមានកំណត់ និង RFC 9207 `iss`. |
| `TraceTests` | Trace ID និងតំណ parent ដដែលឆ្លងកាត់ provider ដោយរក្សាទុក `tracestate`ហើយដក baggage ដែលមានព័ត៌មានរសើបចេញ។ |
| `DroppedResponseTests` | request ID ថ្មីដែលមាន operation key ដដែល បង្កើតការកក់តែមួយ។ |
| `DemoTests` | `client.py` បង្ហាញលទ្ធផលដែលបានចងក្រងទុកក្នុងមេរៀន។ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->