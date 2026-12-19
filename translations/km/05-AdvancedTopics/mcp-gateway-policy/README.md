# គោលការណ៍ Gateway៖ អនុញ្ញាតសំណើតាមអ្វីដែល Gateway បញ្ជូនបន្តពិតប្រាកដ

> មេរៀននេះផ្អែកលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ការដាក់ពង្រាយ MCP ជាច្រើនដាក់ Gateway នៅពីមុខម៉ាស៊ីនមេ។ Gateway បញ្ជូនផ្លូវ
កំណត់អត្រា និងផ្ទៀងផ្ទាត់សិទ្ធិចរាចរណ៍ ជាញឹកញាប់ដោយមិនញែក JSON ទេ។ ចាប់តាំងពី
2026-07-28 មក កម្មវិធីអតិថិជន HTTP ចម្លងវិធីសាស្ត្រ JSON-RPC ឈ្មោះឧបករណ៍ ឬធនធាន
និងអាគុយម៉ង់ឧបករណ៍ដែលបានជ្រើសរើសទៅក្នុងបឋមកថា HTTP ដើម្បីឱ្យ Gateway អាចធ្វើដូច្នេះបាន
ដោយចំណាយតិច។ បឋមកថាទាំងនោះជាការអះអាងរបស់កម្មវិធីអតិថិជន មិនមែនជាការពិតទេ។ ក្នុងមន្ទីរពិសោធន៍នេះ
អ្នកបង្កើត Gateway ដែលបញ្ជាក់ថាបឋមកថាត្រូវគ្នានឹងខ្លឹមសារ ផ្ទៀងផ្ទាត់សញ្ញាសម្គាល់
ហើយបន្ទាប់មកអនុញ្ញាតដោយផ្អែកលើសញ្ញាសម្គាល់ និងខ្លឹមសារដែលវាបញ្ជូនបន្ត មិនមែនផ្អែកលើ
បឋមកថាតែមួយមុខទេ។

សូមគិតពីតុទទួលភ្ញៀវនៅច្រកចូលអគារការិយាល័យ។ ស្លាកអ្នកមកលេងរបស់អ្នកសរសេរថា «ជាន់ទី 3,
ប្រជុំជាមួយ Sam»។ អ្នកយាមពិនិត្យថាស្លាកត្រូវនឹងការកក់នៅក្នុង
បញ្ជីភ្ញៀវ ពិនិត្យអត្តសញ្ញាណប័ណ្ណរបស់អ្នក ហើយសម្រេចដោយផ្អែកលើការកក់ និងអត្តសញ្ញាណ
ប័ណ្ណ។ ស្លាកដែលមិនត្រូវនឹងការកក់នឹងបញ្ជូនអ្នកត្រឡប់ទៅកន្លែងទទួលភ្ញៀវវិញ
ហើយស្លាកតែមួយមុខមិនអាចបើកទ្វារបានឡើយ។

## គោលបំណងសិក្សា

- ពិនិត្យ `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`និង `Mcp-Param-*`
  ធៀបនឹងខ្លឹមសារ JSON-RPC ហើយបដិសេធភាពមិនត្រូវគ្នាដោយ HTTP 400 និង `-32020`.
- ដាក់ចំណារពន្យល់លើអាគុយម៉ង់ឧបករណ៍ដែលមិនមែនជាអាថ៌កំបាំងដោយប្រើ `x-mcp-header`ហើយស្គាល់
  ចំណារពន្យល់ដែលលក្ខណៈបច្ចេកទេសហាមឃាត់។
- រក្សាការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ (ហត្ថលេខា អ្នកចេញ សារទទួល និងពេលផុតកំណត់) ឱ្យដាច់ដោយឡែកពី
  ការអនុញ្ញាតសិទ្ធិ (វិសាលភាព)ហើយបញ្ជាក់ថាបឋមកថាដែលបានបម្លែងមិនផ្តល់សិទ្ធិចូលប្រើឡើយ។
- ត្រឡប់ `403 insufficient_scope` ការស្នើសុំបញ្ជាក់សិទ្ធិ ហើយបន្ទាប់មកដំណើរការការបង្កើនសិទ្ធិជាដំណាក់កាលដែលមានព្រំដែន
  ស្នើសុំសហភាពនៃវិសាលភាព ហើយដោះស្រាយករណីអ្នកប្រើបដិសេធ។
- បញ្ជូន W3C `traceparent`, `tracestate`និង `baggage` ឆ្លងកាត់ដំណាក់កាល MCP ទៅកាន់អ្នកផ្តល់សេវា
  នៅខាងក្រោម ហើយដកព័ត៌មានបន្ថែមរសើបចេញនៅតាមផ្លូវ។
- សាកល្បងសរសេរឡើងវិញ នៅពេលការឆ្លើយតបបាត់បង់ ដោយប្រើលេខសម្គាល់សំណើថ្មី និងសោប្រតិបត្តិការដូចគ្នា
  ដើម្បីឱ្យការសរសេរកើតឡើងតែម្តង។

## តម្រូវការជាមុន

បញ្ចប់ [ការស្វាគមន៍ MCP ដែលការពារដោយ OAuth](../mcp-oauth2-demo/README.md),
[បញ្ជូនសំណើឧបករណ៍ MCP ទៅផ្លូវ](../mcp-routing/README.md)និង
[សំណើគ្មានស្ថានភាព និងចំណុចទាញច្បាស់លាស់](../../03-GettingStarted/17-stateless-core/README.md).
គំរូ [ការអនុញ្ញាត CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
ណែនាំការត្រួតពិនិត្យបឋមកថា និង RFC 9207 ដែលមន្ទីរពិសោធន៍នេះបន្តប្រើ។

| ភាសា | បរិស្ថានដំណើរការ | SDK ដែលបានកំណត់កំណែ | សេចក្តីណែនាំ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [ដំណោះស្រាយ Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` និង `@modelcontextprotocol/client` 2.4.0 | [ដំណោះស្រាយ TypeScript](solution/typescript/README.md) |

អ្នកមិនត្រូវការការជាវសេវា Cloud អ្នកផ្តល់អត្តសញ្ញាណពិត ឬ
ព័ត៌មានសម្ងាត់ផលិតកម្មទេ។ អ្វីៗដំណើរការ `127.0.0.1` ជាមួយអ្នកចេញមូលដ្ឋាន ដែលសោចុះហត្ថលេខារបស់វា
ត្រូវបានបង្ហាញជាសាធារណៈដោយចេតនា ដូច្នេះកុំប្រើវាឡើងវិញ។ គោលការណ៍ Azure API Management
នៅចុងបញ្ចប់នៃមេរៀននេះ គឺជាជម្រើសបន្ថែមដែលមិនបានសាកល្បង។

## របៀបដែលសំណើដំណើរការ

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

ដំណោះស្រាយនីមួយៗមានបួនផ្នែកដូចគ្នា៖

| ផ្នែក | Python | TypeScript | មុខងារ |
| --- | --- | --- | --- |
| Gateway | `gateway.py` | `src/gateway.ts` | ផ្ទៀងផ្ទាត់ ផ្ទៀងផ្ទាត់អត្តសញ្ញាណ អនុញ្ញាត កត់ត្រា span ហើយបញ្ជូនបៃដែលបានត្រួតពិនិត្យពិតប្រាកដបន្ត។ |
| ម៉ាស៊ីនមេ MCP | `server.py` | `src/server.ts` | ផ្តល់ `get_forecast(region)` និង `book_slot(operation_key, region, slot)`ពិនិត្យវិសាលភាពឡើងវិញ ហើយហៅអ្នកផ្តល់សេវា។ |
| កម្មវិធីអតិថិជន Host | `client.py` | `src/client.ts` | ធ្វើឱ្យបឋមកថាស្របគ្នា បង្កើនវិសាលភាព បន្តបរិបទ trace ហើយសាកល្បងម្តងទៀតដោយសុវត្ថិភាព នៅពេលការឆ្លើយតបបាត់បង់។ |
| អ្នកចេញមន្ទីរពិសោធន៍ | `tokens.py` | `src/tokens.ts` | បង្កើត និងផ្ទៀងផ្ទាត់សញ្ញាសម្គាល់ HS256 ហើយដំណើរការការយល់ព្រម និងការប្តូរកូដក្លែងក្លាយ។ |

## ដំណើរការមន្ទីរពិសោធន៍

ពី [`solution/python`](solution/python/README.md)ដំឡើង SDK ដែលបានកំណត់កំណែ ហើយ
ដំណើរការកម្មវិធីអតិថិជន Host។ វាចាប់ផ្តើមអ្នកផ្តល់សេវា ម៉ាស៊ីនមេ MCP និង Gateway
នៅលើច្រក loopback ឥតគិតថ្លៃ។

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

លទ្ធផលដែលរំពឹងទុក៖

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| លទ្ធផល | អ្វីដែលវាបង្ហាញ |
| --- | --- |
| `tools/list` | គ្មានឧបករណ៍ណាមួយត្រូវបានដកចេញទេ ដូច្នេះចំណារពន្យល់ទាំងពីរ `x-mcp-header` មានសុពលភាព។ |
| `same_trace` | span របស់ម៉ាស៊ីនមេប្រើ trace ID ដូចគ្នានឹង Host។ |
| `provider hop` | Host បានផ្ញើ `tenant=contoso,user.email=alice@example.com`. មានតែសមាជិកដែល `tenant` មានក្នុងបញ្ជីអនុញ្ញាតប៉ុណ្ណោះដែលទៅដល់អ្នកផ្តល់សេវា។ |
| `step-up consent` | សញ្ញាសម្គាល់មាន `forecast:read`. ការស្នើសុំបញ្ជាក់សិទ្ធិ `book_slot` បានស្នើសុំ `slots:book`ហើយកម្មវិធីអតិថិជនបានស្នើសុំសហភាពនៃទាំងពីរ។ |
| `book_slot` | Gateway បានទម្លាក់ការឆ្លើយតបដំបូងបន្ទាប់ពីការកក់ត្រូវបានបញ្ជាក់។ ការសាកល្បងម្តងទៀតបានប្រើលេខសម្គាល់សំណើថ្មី និងសោប្រតិបត្តិការដដែល ដូច្នេះឃ្លាំងទិន្នន័យបានផ្ញើការកក់ដែលមានរួចមកវិញ ជំនួសឱ្យការបង្កើតលើកទីពីរ។ |

ដំណោះស្រាយ TypeScript មានតែតេស្តប៉ុណ្ណោះ។ ចាប់ពី
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## ពិនិត្យបឋមកថាកំណត់ផ្លូវធៀបនឹងខ្លឹមសារ

កម្មវិធីអតិថិជន Streamable HTTP ផ្ញើបឋមកថាទាំងនេះជាមួយ POST នីមួយៗ។ Gateway អាច
អានវាដោយមិនចាំបាច់ញែក JSON ដូច្នេះវាត្រូវបញ្ជាក់ជាមុនថាវាជាការពិត។

| បឋមកថា | ប្រភពនៅក្នុងខ្លឹមសារ | តម្រូវឱ្យមាននៅលើ |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | រាល់សំណើ |
| `Mcp-Method` | `method` | រាល់សំណើ |
| `Mcp-Name` | `params.name` | `tools/call` និង `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

វិធីសាស្ត្រដែលមិនបញ្ជាក់អ្វីសោះ ដូចជា `tools/list` ឬ `server/discover`គ្មាន
`Mcp-Name`ទេ ហើយ Gateway ទទួលយកវា៖

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

ចាប់ផ្តើមពីសំណើត្រឹមត្រូវ ហើយប្តូរចំណុចមួយ នោះ Gateway នឹងបដិសេធវា
មុនពេលបញ្ជូនអ្វីមួយបន្ត។ ទាំងនេះគឺជាករណីអវិជ្ជមានដូចគ្នាដែល
[គំរូសុវត្ថិភាព 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
ផ្ញើទៅម៉ាស៊ីនមេរបស់វា៖

| ការផ្លាស់ប្តូរលើសំណើត្រឹមត្រូវ | លទ្ធផល | តេស្ត Python |
| --- | --- | --- |
| ដកចេញ `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| ផ្ញើ `Mcp-Method: tools/list` ជាមួយ `tools/call` ខ្លឹមសារ | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| ផ្ញើ `tools/call` ដោយគ្មាន `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| ផ្ញើ `resources/read` ជាមួយ `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| ដកចេញ `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| ផ្ញើ `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` ជាមួយ `data.supported` | `test_older_protocol_version_rejected_400_32022` |

សំណើ `tools/list` ត្រឹមត្រូវខាងលើ ដោយគ្មាន `Mcp-Name`គឺ
`test_tools_list_without_mcp_name_passes`.

សម្រាប់ `resources/read`, `Mcp-Name` ផ្ទុក URI ឧទាហរណ៍
`Mcp-Name: forecast://regions`. តម្លៃដែលមិនអាចផ្ទេរជាអក្សរ ASCII ធម្មតាបាន ប្រើ
សញ្ញាសម្គាល់ `=?base64?...?=` ហើយ Gateway ឌិកូដវាមុនពេលប្រៀបធៀប។

Gateway ដំណើរការការត្រួតពិនិត្យតាមលំដាប់ថេរ ហើយកំហុសនីមួយៗបញ្ឈប់
សំណើមុនពេលបញ្ជូនអ្វីមួយបន្ត៖

1. បដិសេធកម្មវិធីរុករក `Origin` (403)ខ្លឹមសារមិនមែន JSON (415)ឬខ្លឹមសារដែលលើសពី
   64 KB (413).
2. ផ្ទៀងផ្ទាត់អត្តសញ្ញាណសញ្ញាសម្គាល់ bearer (401).
3. ញែកសំណើ JSON-RPC មួយ (`-32700` ឬ `-32600`).
4. បដិសេធបឋមកថាកំណត់ផ្លូវដែលស្ទួន ករណីដែលខ្វះ `MCP-Protocol-Version`
   (`-32020`)ឬកំណែដែល Gateway មិនគាំទ្រ (`-32022`).
5. ពិនិត្យ `Mcp-Method` និង `Mcp-Name` ធៀបនឹងខ្លឹមសារ (`-32020`).
6. រកមើលឧបករណ៍ ឬវិធីសាស្ត្រនៅក្នុងគោលការណ៍ Gateway។ អ្វីៗដែលមិនមានក្នុងបញ្ជីនឹងត្រូវ
   403 `access_denied`.
7. ពិនិត្យបឋមកថា `Mcp-Param-*` នីមួយៗធៀបនឹងអាគុយម៉ង់ឧបករណ៍ (`-32020`).
8. ពិនិត្យវិសាលភាព (403 `insufficient_scope`).
9. កត់ត្រា span របស់ Gateway ហើយបញ្ជូនបៃដែលបានផ្ទៀងផ្ទាត់បន្ត។

បឋមកថាដែលមិនត្រូវនឹងខ្លឹមសារនឹងទទួល HTTP 400 និងកំហុស JSON-RPC
ឧទាហរណ៍៖

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## ចម្លងអាគុយម៉ង់ដែលមិនមែនជាអាថ៌កំបាំងដោយប្រើ `Mcp-Param-Region`

ម៉ាស៊ីនមេអាចស្នើឱ្យកម្មវិធីអតិថិជនចម្លងអាគុយម៉ង់ឧបករណ៍ទៅក្នុង `Mcp-Param-{Name}`
បឋមកថា។ តំបន់ព្យាករណ៍មិនមែនជាអាថ៌កំបាំងទេ ដូច្នេះម៉ាស៊ីនមេ Python ដាក់ចំណារពន្យល់លើវា៖

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` បន្ទាប់មកត្រឡប់ស្គីម៉ាលក្ខណសម្បត្តិនេះ ហើយកម្មវិធីអតិថិជនផ្ញើ
`Mcp-Param-Region: north` ជាមួយរាល់ការហៅ៖

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

លក្ខណៈបច្ចេកទេសចាត់ទុកចំណារពន្យល់ថាមិនត្រឹមត្រូវ នៅពេលតម្លៃរបស់វាទទេ មិនមែនជា
សញ្ញាសម្គាល់ RFC 9110 ឬស្ទួនជាមួយករណីចំណារពន្យល់ផ្សេងទៀត បើមិនគិតអក្សរតូចធំ។ វា
ក៏មិនត្រឹមត្រូវដែរលើ `number`, `object`ឬ `array` ប៉ារ៉ាម៉ែត្រ ឬលើលក្ខណសម្បត្តិ
ដែលអាចទៅដល់តាមរយៈ `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
ឬ `$ref`។ កម្មវិធីអតិថិជនត្រូវដកឧបករណ៍ដែលមានចំណារពន្យល់មិនត្រឹមត្រូវចេញពី
បញ្ជីឧបករណ៍របស់ពួកគេ។ SDK Python ទៅមុខទៀត ដោយបដិសេធមិនចុះឈ្មោះឧបករណ៍។

> [!IMPORTANT]
> ប្រូកស៊ី ឧបករណ៍ចែកចាយបន្ទុក និងកំណត់ហេតុអាចមើលឃើញតម្លៃបឋមកថា។ កុំដាក់ចំណារពន្យល់លើ
> ពាក្យសម្ងាត់ សោ API សញ្ញាសម្គាល់ ឬទិន្នន័យផ្ទាល់ខ្លួនឡើយ។ លក្ខណៈបច្ចេកទេសចែងថា ម៉ាស៊ីនមេ
> **មិនគួរ** ធ្វើដូច្នេះទេ។

Gateway ក៏បញ្ជូនបន្តបឋមកថា `Mcp-Param-*` ដែលវាមិនស្គាល់ផងដែរ ដូចដែល
លក្ខណៈបច្ចេកទេសតម្រូវ ប៉ុន្តែបឋមកថានោះមិនដែលប្តូរការសម្រេចចិត្តគោលនយោបាយឡើយ។

## ផ្ទៀងផ្ទាត់អត្តសញ្ញាណ រួចអនុញ្ញាតដោយផ្អែកលើខ្លឹមសារ

Gateway ដំណើរការការត្រួតពិនិត្យពីរដាច់ពីគ្នា ហើយតេស្តមួយគ្របដណ្តប់លើកំហុសនីមួយៗ
ដោយឡែក។

**ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ** ឆ្លើយសំណួរ «អ្នកណាកំពុងហៅ?» Gateway ផ្ទៀងផ្ទាត់
ហត្ថលេខា `iss`, `aud`និង `exp`។ សញ្ញាសម្គាល់ពីអ្នកចេញផ្សេងនឹងបរាជ័យ ទោះបីជា
វាមានគ្រប់វិសាលភាពក៏ដោយ ហើយសញ្ញាសម្គាល់ដែលបង្កើតសម្រាប់ធនធានផ្សេងនឹងបរាជ័យ
ព្រោះសារទទួលត្រូវតែជា URL របស់ Gateway នេះ។ ទាំងពីរនឹងទទួល 401 `invalid_token`.
សំណើដែលគ្មានសញ្ញាសម្គាល់នឹងទទួល 401 ដោយគ្មានកូដកំហុស បូករួមនឹង `scope` និង
`resource_metadata` ដើម្បីឱ្យកម្មវិធីអតិថិជនដឹងថាត្រូវចាប់ផ្តើមពីណា៖

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**ការអនុញ្ញាតសិទ្ធិ** ឆ្លើយសំណួរ «តើអ្នកហៅនេះអាចធ្វើអ្វីដែលខ្លឹមសារស្នើសុំបានទេ?» Gateway
អានឈ្មោះឧបករណ៍ពីខ្លឹមសារ (បន្ទាប់ពីបញ្ជាក់ថាបឋមកថាត្រូវនឹងវា) ហើយ
រកមើលវិសាលភាពដែលត្រូវការ។ `slots:admin` មានន័យថា `slots:book`ពីព្រោះ
ម៉ាស៊ីនមេត្រូវគិតគូរពីឋានានុក្រមវិសាលភាព។ ការខ្វះវិសាលភាពនឹងទទួលការស្នើសុំបញ្ជាក់សិទ្ធិតែមួយ
ដែលរាយបញ្ជីគ្រប់វិសាលភាពដែលប្រតិបត្តិការត្រូវការ៖

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

បឋមកថាដែលបានបម្លែងមិនដែលផ្តល់សិទ្ធិទេ។ សំណើដែលបឋមកថារបស់វាបញ្ជាក់ថា
`get_forecast` ខណៈពេលខ្លឹមសារហៅ `book_slot` នឹងបរាជ័យក្នុងការត្រួតពិនិត្យបឋមកថា មុនពេល
ដំណើរការត្រួតពិនិត្យវិសាលភាពណាមួយ។ អត្តសញ្ញាណអ្នកហៅបានមកពីតែ claim របស់សញ្ញាសម្គាល់ប៉ុណ្ណោះ។ `sub`
Gateway មិនអើពើនឹង `clientInfo` ហើយបញ្ជូនបន្តតែបឋមកថាដែលមានក្នុងបញ្ជីអនុញ្ញាតប៉ុណ្ណោះ
ដូច្នេះបឋមកថាដូចជា `X-User: admin` នឹងមិនទៅដល់ម៉ាស៊ីនមេឡើយ។

ម៉ាស៊ីនមេ MCP ផ្ទៀងផ្ទាត់សញ្ញាសម្គាល់ដដែលឡើងវិញ និងពិនិត្យវិសាលភាពឡើងវិញ ដូច្នេះសំណើ
ដែលគេចផុតពី Gateway ក៏មិនអាចធ្វើអ្វីលើសពីអ្វីដែលសញ្ញាសម្គាល់អនុញ្ញាតដែរ។ នៅពេល
ម៉ាស៊ីនមេហៅអ្នកផ្តល់សេវា វាប្រើព័ត៌មានសម្ងាត់ផ្ទាល់ខ្លួន មិនដែលប្រើសញ្ញាសម្គាល់របស់អ្នកប្រើឡើយ។

## បង្កើនសិទ្ធិនៅពេលខ្វះវិសាលភាព

នៅពេល Host ទទួលបាន `403 insufficient_scope`វា៖

1. អាន `scope` ពីការស្នើសុំបញ្ជាក់សិទ្ធិ។
2. ស្នើសុំសហភាពនៃវិសាលភាពដែលវាបានស្នើពីមុន និងវិសាលភាពដែលត្រូវបានស្នើឱ្យបន្ថែម
   ។ ក្នុង Python `union_scopes()` ពី `mcp.client.auth.utils` ធ្វើដូច្នេះ។
3. ដំណើរការការយល់ព្រម។ អ្នកចេញមន្ទីរពិសោធន៍ហៅមុខងារហៅត្រឡប់សម្រាប់ការយល់ព្រម ដែលតេស្តអាចកំណត់ឱ្យ
   យល់ព្រម បដិសេធ ឬផ្តល់តែវិសាលភាពខ្លះៗប៉ុណ្ណោះ។
4. ផ្ទៀងផ្ទាត់ `iss` ក្នុងការឆ្លើយតបការអនុញ្ញាត ធៀបនឹង issuer ដែលបានកត់ត្រាទុក
   មុនពេលវាប្ដូរ code (RFC 9207).
5. ព្យាយាមសំណើដើមម្ដងទៀត ដោយប្រើ token ថ្មី និង request ID ថ្មី។

client អនុញ្ញាតឱ្យធ្វើ step-up ម្ដងសម្រាប់ server និងប្រតិបត្តិការនីមួយៗ។ ប្រសិនបើអ្នកប្រើ
បដិសេធ client នឹងលើក `StepUpDeclined`ឡើង ដោយរក្សា token ដែលមានស្រាប់របស់វា ហើយ
មិនសួរម្ដងទៀតសម្រាប់ប្រតិបត្តិការនោះទេ។ ការហៅដែល token ចាស់បានអនុញ្ញាតរួចហើយ
នៅតែដំណើរការ។ ប្រសិនបើ issuer ផ្ដល់តែ scope មួយចំនួន ការព្យាយាមម្ដងទៀត
នឹងបរាជ័យម្ដងទៀត ហើយ client នឹងបញ្ឈប់ ជំនួសឱ្យការធ្វើរង្វិលជុំ។

> [!NOTE]
> lab issuer មិនមានការបញ្ជូនបន្តតាម browser, PKCE, discovery ឬ client
> registration ទេ។ វាបង្ហាញតែ consent, union, `iss`និងតក្កវិជ្ជានៃការព្យាយាមម្ដងទៀតប៉ុណ្ណោះ។ ប្រើ
> គំរូ [ការអនុញ្ញាត CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> ឬ identity provider ពិតប្រាកដ សម្រាប់លំហូរ authorization code ពេញលេញ។

## បន្ត trace ឆ្លងកាត់ MCP hop

host ដាក់ trace context របស់ W3C ក្នុង `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

hop នីមួយៗចាប់ផ្ដើម child span ដោយប្រើ trace ID ដូចគ្នា និង span ID ថ្មី៖

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

span របស់ gateway និង server ជា sibling ព្រោះ gateway បញ្ជូនបន្ត
body ដោយមិនកែប្រែ ដូច្នេះ `_meta.traceparent` នៅតែសំដៅទៅលើ span របស់ host។ ដើម្បីឱ្យ
gateway ក្លាយជាឪពុកមេរបស់ server វាត្រូវកែប្រែ body ដែលខ្លួនទើបតែ
បានផ្ទៀងផ្ទាត់។

នៅ hop ទៅកាន់ provider server ផ្ញើ trace តាម HTTP header ស្តង់ដារ។ វា
បញ្ជូនបន្ត `tracestate` តែនៅពេល `traceparent` បាន parse ប៉ុណ្ណោះ ហើយវារក្សាទុកតែ
key របស់ baggage ដែលបានអនុញ្ញាតជាមុនប៉ុណ្ណោះ។ វាដក member property ដែលបំបែកដោយសញ្ញាចំណុចក្បៀសចេញ
ព្រោះបញ្ជីអនុញ្ញាត key មិនបានអនុញ្ញាត property ទាំងនោះទេ។ វាដក
`user.email` ចេញ ទាំងក្នុងនាមជា member ដាច់ដោយឡែក និងជា property នៅលើ `tenant`។ traceparent ដែលមានទម្រង់មិនត្រឹមត្រូវ
`traceparent` មិនធ្វើឱ្យការហៅបរាជ័យទេ។ Server ចាប់ផ្ដើម trace ថ្មី ហើយដក
`tracestate`ចេញ តាមតម្រូវការរបស់ W3C Trace Context។

## ព្យាយាមសំណើម្ដងទៀតដោយមិនបង្កផលប៉ះពាល់ទីពីរ នៅពេលបាត់បង់ការឆ្លើយតប

នៅថ្ងៃទី 2026-07-28 ស្ទ្រីមការឆ្លើយតបដែលខូចធ្វើឱ្យសំណើកំពុងដំណើរការបាត់បង់។ មិនមាន
ការ `Last-Event-ID` ចាក់សារឡើងវិញទេ។ Client ត្រូវផ្ញើសំណើម្ដងទៀតដោយប្រើ
request ID ថ្មី ដូច្នេះកម្មវិធីរបស់អ្នកត្រូវធានាថាការព្យាយាមម្ដងទៀតមានសុវត្ថិភាព។

gateway សាកល្បងបញ្ជូនបន្តការហៅ `book_slot` មួយ អនុញ្ញាតឱ្យការកក់ត្រូវបានបញ្ជាក់ ហើយ
បន្ទាប់មកត្រឡប់ event stream ទទេ។ Client មិនឃើញការឆ្លើយតបទេ ហើយលើក
`ResponseLost`ឡើង។ បន្ទាប់មកវាផ្ញើ arguments ដដែល រួមទាំង
`operation_key`ដដែល ក្រោម JSON-RPC ID ថ្មី។ ឃ្លាំងផ្ទុកការកក់ប្រើ caller
និង operation key ជាគន្លឹះ ដូច្នេះវាត្រឡប់ការកក់ដំបូងជាមួយ `replayed: true`
ជំនួសឱ្យការកក់ម្ដងទៀត។ ការសាកល្បងដែលត្រូវគ្នាបង្ហាញថា key ថ្មីនឹងកក់
ពីរដង ហើយការសាកល្បងមួយទៀតបង្ហាញថា ការប្រើ key ដដែលជាមួយ arguments ខុសគ្នានឹងបរាជ័យ។

> [!TIP]
> បង្កើត operation key ម្ដងសម្រាប់ចេតនារបស់អ្នកប្រើនីមួយៗ មុនការព្យាយាមដំបូង
> ហើយប្រើវាឡើងវិញសម្រាប់ការព្យាយាមម្ដងទៀតទាំងអស់នៃចេតនានោះ។

## តម្រូវការតាមបទដ្ឋាន និងការអនុវត្តក្នុង lab

| ច្បាប់ | កម្រិត | ប្រភព | ភស្តុតាងពី lab |
| --- | --- | --- | --- |
| ផ្ញើ `Mcp-Method` នៅលើសំណើនីមួយៗ និង `Mcp-Name` នៅលើ `tools/call`, `resources/read`ហើយ `prompts/get` | ចាំបាច់ | [Header សំណើស្តង់ដារ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | ការសាកល្បង routing |
| បដិសេធ header routing ដែលបាត់ ឬមិនត្រូវគ្នា ដោយត្រឡប់ 400 និង `-32020` | ត្រូវតែ | [ការផ្ទៀងផ្ទាត់របស់ server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | ការសាកល្បង routing |
| អន្តរការីដែលពឹងផ្អែកលើ header ដែលបានចម្លង ត្រូវបដិសេធកំណែដែលបាត់ ឬចាស់ | គួរតែ | [ការផ្ទៀងផ្ទាត់របស់ server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | ការសាកល្បងកំណែ |
| Server អាចដាក់ annotation លើ parameter បាន; client ចម្លង annotation ទាំងនោះ ហើយដក tool ដែលមាន annotation មិនត្រឹមត្រូវចេញ | អាច / ត្រូវតែ | [Header ផ្ទាល់ខ្លួនពី parameter របស់ tool](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` ការសាកល្បង |
| កុំដាក់ annotation លើ parameter ដែលមានព័ត៌មានរសើប | មិនគួរទេ | [Tools៖ `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` គឺជាតម្លៃតែមួយគត់ដែលមាន annotation |
| ផ្ទៀងផ្ទាត់តម្លៃ header ធៀបនឹង body; បញ្ជូនបន្ត header ដែលមិនស្គាល់ `Mcp-Param-*` header | ត្រូវតែ | [ឥរិយាបថរបស់ server ចំពោះ header ផ្ទាល់ខ្លួន](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` ការសាកល្បង |
| ផ្ទៀងផ្ទាត់ header `Origin` ហើយបដិសេធវា ប្រសិនបើមិនត្រឹមត្រូវ ដោយត្រឡប់ 403 | ត្រូវតែ | [សុវត្ថិភាព និង endpoint](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | ការសាកល្បង Origin |
| ផ្ទៀងផ្ទាត់ audience របស់ token; ត្រឡប់ 401 សម្រាប់ token ដែលមិនត្រឹមត្រូវ ឬផុតកំណត់ | ត្រូវតែ | [ការដោះស្រាយ token](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | ការសាកល្បងការផ្ទៀងផ្ទាត់ |
| កុំបញ្ជូន token របស់ client ទៅកាន់ API ខាងលើបន្ត | មិនត្រូវធ្វើទេ | [ការពិចារណាអំពីសុវត្ថិភាព](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | ការសាកល្បង credential របស់ provider |
| ត្រឡប់ 403 ជាមួយ `insufficient_scope`, `scope`និង `resource_metadata`ដោយរាយ scope ដែលត្រូវការទាំងអស់ក្នុង challenge តែមួយ | គួរតែ | [កំហុស insufficient scope នៅពេលដំណើរការ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | ការសាកល្បង scope |
| គិតគូរអំពីឋានានុក្រម scope | ត្រូវតែ | [លំហូរអនុញ្ញាត step-up](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` ការសាកល្បង |
| ស្នើសុំ union នៃ scope ព្យាយាមម្ដងទៀតត្រឹមពីរបីដងជាអតិបរមា និងតាមដានចំនួនការព្យាយាម | គួរតែ | [លំហូរអនុញ្ញាត step-up](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | ការសាកល្បង step-up |
| ផ្ទៀងផ្ទាត់ `iss` ដែលមាន មុនពេលប្ដូរ code | ត្រូវតែ | [ការផ្ទៀងផ្ទាត់ការឆ្លើយតបការអនុញ្ញាត](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | ការសាកល្បង RFC 9207 |
| នៅពេលមាន `traceparent`, `tracestate`និង `baggage` ត្រូវតែអនុវត្តតាមទម្រង់ W3C | ត្រូវតែ | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | ការសាកល្បង trace |
| ផ្ញើសំណើម្ដងទៀតពី stream ដែលខូច ដោយប្រើ request ID ថ្មី | ត្រូវតែ | [ធាតុ 9 ក្នុង changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | ការសាកល្បងការឆ្លើយតបដែលបាត់បង់ |
| បដិសេធ tool ដែលមិនស្គាល់ អនុញ្ញាតតែ header ដែលបានកំណត់ជាមុន ច្រោះ baggage និងប្រើ operation key | ការអនុវត្ត | lab នេះ | ក្រុមសាកល្បងទាំងអស់ |

## ផ្គូផ្គងការត្រួតពិនិត្យទៅនឹង Azure API Management (ជាជម្រើស)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) បង្ហាញគំនូសព្រាងនៃការត្រួតពិនិត្យដូចគ្នា ជាគោលការណ៍ Azure API
Management ដោយអនុវត្តតាម
[កំណត់រចនាសម្ព័ន្ធព្រំដែន APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
វាប្រើ `validate-jwt` សម្រាប់ការផ្ទៀងផ្ទាត់ វា parse body ដោយប្រើ
`preserveContent: true`ប្រៀបធៀប `Mcp-Method`, `Mcp-Name`និង
`Mcp-Param-Region` ជាមួយ body ពិនិត្យ scope ពី token ដែលបានផ្ទៀងផ្ទាត់ ហើយ
បញ្ជូនសំណើបន្តដោយប្រើ `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` គឺជាជម្រើសបន្ថែមដែលមិនបានសាកល្បង។ វាមិនត្រូវបានដាក់ឱ្យប្រើ ឬដំណើរការទេ។ សូមសាកល្បង
> វានៅក្នុង instance របស់ API Management ដែលមិនមែនសម្រាប់ production មុនពេលពឹងផ្អែកលើវា។ ការសាកល្បង
> Python និង TypeScript គឺជាឥរិយាបថយោង។

## ភាពខុសគ្នារបស់ SDK ដែលអ្នកនឹងសម្គាល់ឃើញ

- **Annotation មិនត្រឹមត្រូវ:** Python លើក `InvalidSignature` នៅពេលអ្នកចុះបញ្ជី
  tool។ TypeScript 2.4.0 កត់ត្រាការព្រមាន ហើយនៅតែចុះបញ្ជីវា ដូច្នេះការសាកល្បង
  TypeScript ពិនិត្យ scanner annotation ផ្ទាល់របស់ gateway។
- **ការត្រួតពិនិត្យ routing:** របស់ Python `classify_inbound_request()` ពិនិត្យ `Mcp-Name`.
  SDK របស់ TypeScript រក្សាការត្រួតពិនិត្យថាមាន និងឈ្មោះទុកជាផ្ទៃក្នុង ដូច្នេះ
  `src/gateway.ts` អនុវត្តការត្រួតពិនិត្យទាំងនោះដោយខ្លួនឯង។
- **Challenge ពេលបាត់ token:** gateway សាកល្បងទាំងពីរមិនផ្ញើ error code ទេ នៅពេល
  បាត់ token ដូចដែលបានណែនាំក្នុង RFC 6750 ផ្នែក 3.1។
  ផ្ទាល់ខ្លួនរបស់ SDK TypeScript `requireBearerAuth` បន្ថែម `invalid_token`.
- **ប្លង់ topology:** Python ដំណើរការ gateway, server និង provider ជា listener loopback បី
  ។ TypeScript ដំណើរការតែ gateway លើ loopback ហើយហៅ
  server និង provider ក្នុង process។

## ផ្ទៀងផ្ទាត់ឥរិយាបថ

Python មានការសាកល្បង 44 នៅក្នុង `test_gateway.py`ហើយ TypeScript មានការសាកល្បង 27 នៅក្នុង
`test/gateway.test.ts`។ ការសាកល្បងទាំងនេះដំណើរការក្រៅបណ្ដាញ និងប្រើ port loopback បណ្ដោះអាសន្ន។

| លក្ខណៈវិនិច្ឆ័យ | ការសាកល្បង Python | ការសាកល្បង TypeScript |
| --- | --- | --- |
| សំណើត្រឹមត្រូវដែលគ្មាន `Mcp-Name` ដំណើរការជោគជ័យ | `test_tools_list_without_mcp_name_passes` | បញ្ជី/"tools ដោយគ្មាន Mcp-Name ដំណើរការជោគជ័យ" |
| `Mcp-Name` គឺជា URI នៅលើ `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | មិនបានបម្លែង |
| បាត់ ឬមិនត្រូវគ្នា `Mcp-Method` ទទួលបាន 400 ហើយ `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "Mcp-Method ដែលបាត់ ត្រូវបានបដិសេធដោយ 400 និង -32020", "Mcp-Method ដែលមិនត្រូវគ្នានឹង body ត្រូវបានបដិសេធ" |
| បាត់ ឬមិនត្រូវគ្នា `Mcp-Name` ត្រូវបានបដិសេធ និងមិនត្រូវបានបញ្ជូនបន្ត | `test_missing_mcp_name_on_tools_call_rejected` | "Mcp-Name ដែលមិនត្រូវគ្នានឹង body ត្រូវបានបដិសេធ និងមិនត្រូវបានបញ្ជូនបន្ត", "ការហៅ tools/ដោយគ្មាន Mcp-Name ត្រូវបានបដិសេធ និងមិនត្រូវបានបញ្ជូនបន្ត" |
| កំណែ protocol ត្រូវបានពិនិត្យ | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "កំណែ protocol ដែលបាត់ផ្ដល់ -32020 ហើយកំណែចាស់ផ្ដល់ -32022" |
| Header ស្ទួន `Origin`និង GET ត្រូវបានបដិសេធ | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "header routing ដែលស្ទួន ត្រូវបានបដិសេធ" |
| Annotation `Mcp-Param-Region` ត្រឹមត្រូវ ត្រូវបានចម្លង និងផ្ទៀងផ្ទាត់ | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "schema ដែលបានរាយមាន x-mcp-header ហើយ SDK client ចម្លងវា" |
| Annotation មិនត្រឹមត្រូវត្រូវបានបដិសេធ | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "annotation x-mcp-header ដែលត្រឹមត្រូវ និងមិនត្រឹមត្រូវ" |
| Header/មិនត្រូវគ្នានឹង body ឬបាត់ `Mcp-Param` header ត្រូវបានបដិសេធ | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "header Region ដែលមិនត្រូវគ្នានឹង body ត្រូវបានបដិសេធ និងមិនត្រូវបានបញ្ជូនបន្ត", "header Region ដែលបាត់ ត្រូវបានបដិសេធ" |
| Header ដែលមិនស្គាល់ `Mcp-Param` ត្រូវបានបញ្ជូនបន្ត ហើយមិនផ្ដល់សិទ្ធិអ្វីទេ | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | មិនបានបម្លែង |
| ការផ្ទៀងផ្ទាត់៖ token បាត់, issuer, audience, ផុតកំណត់, signature | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "token ដែលបាត់ទទួលបាន 401 ជាមួយ resource metadata និងគ្មាន error code", "token ពី issuer ខុសទទួលបាន 401 ទោះមានគ្រប់ scope ក៏ដោយ", "token សម្រាប់ resource ផ្សេងទទួលបាន 401", "token ដែលផុតកំណត់ទទួលបាន 401" |
| ការអនុញ្ញាត៖ scope ត្រូវបានរក្សាដាច់ដោយឡែកពី issuer | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "scope ដែលបាត់ទទួលបាន 403 insufficient_scope ជាមួយ scope ដែលត្រូវស្នើសុំ" |
| Header ដែលបានបញ្ចាំង និង `clientInfo` មិនផ្ដល់សិទ្ធិអនុញ្ញាតទេ | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "header ដែលបានបញ្ចាំងមិនផ្ដល់សិទ្ធិអនុញ្ញាតទេ៖ header បញ្ជាក់ tool ដែលអនុញ្ញាត ប៉ុន្តែ body បញ្ជាក់ tool ផ្សេង", "អត្តសញ្ញាណបានមកពី token មិនមែនពី clientInfo ឬ header ទេ" |
| Server ពិនិត្យ scope ម្ដងទៀត | `test_server_rechecks_scope_when_gateway_bypassed` | "server ពិនិត្យ scope ម្ដងទៀត នៅពេលរំលង gateway" |
| Step-up៖ challenge, consent, union, ការព្យាយាមម្ដងទៀតមួយដង | `test_step_up_challenge_consent_union_and_single_retry` | "challenge, consent, union នៃ scope និងការព្យាយាមម្ដងទៀតមួយដង" |
| ការបដិសេធ step-up រក្សាសិទ្ធិចូលប្រើដែលមានស្រាប់ និងមិនធ្វើរង្វិលជុំ | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "ការបដិសេធរក្សាសិទ្ធិចូលប្រើដែលមានស្រាប់ និងមិនធ្វើរង្វិលជុំ" |
| ការព្យាយាមម្ដងទៀតក្នុង step-up មានកំណត់ | `test_step_up_bounded_when_issuer_grants_subset` | "ការព្យាយាមម្ដងទៀតមានកំណត់ នៅពេល issuer ផ្ដល់តែសំណុំរង" |
| RFC 9207 `iss` ត្រូវបានពិនិត្យមុនការផ្លាស់ប្ដូរ code | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207៖ iss ខុស ឬបាត់ បញ្ឈប់ដំណើរការមុនការផ្លាស់ប្ដូរ token" |
| trace ID ដូចគ្នា និងតំណ parent ត្រឹមត្រូវទៅកាន់ provider | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "trace ID ដូចគ្នា, span ID ថ្មី, រក្សា tracestate, ដក baggage រសើបចេញ" |
| `tracestate` ត្រូវបានរក្សាទុក ដក baggage រសើបចេញ និងមិនបញ្ជូន token របស់អ្នកប្រើបន្ត | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "trace ID ដូចគ្នា, span ID ថ្មី, រក្សា tracestate, ដក baggage រសើបចេញ" |
| traceparent ដែលមានទម្រង់មិនត្រឹមត្រូវ `traceparent` ចាប់ផ្ដើម trace ថ្មី | `test_malformed_traceparent_starts_new_trace_not_rejected` | "traceparent ដែលមានទម្រង់មិនត្រឹមត្រូវចាប់ផ្ដើម trace ថ្មី ជំនួសឱ្យការធ្វើឱ្យការហៅបរាជ័យ" |
| ការឆ្លើយតបដែលបាត់បង់៖ ID ថ្មី, key ដដែល, ផលប៉ះពាល់តែមួយ, គ្មាន `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "request ID ថ្មី, operation key ដដែល, ការកក់មួយ" |
| ការឆ្លើយតបដែលបាត់បង់ ដោយគ្មានការសាកល្បងឡើងវិញនៅសល់ នឹងបង្កឱ្យមាន `ResponseLost` | `test_fresh_key_retry_would_double_book` | «ការឆ្លើយតបដែលបាត់បង់នឹងបង្ហាញជា ResponseLost នៅពេលការសាកល្បងឡើងវិញអស់» |
| សោថ្មីមួយបង្កើតការកក់ពីរដង ហើយសោដែលប្រើឡើងវិញជាមួយអាគុយម៉ង់ថ្មីនឹងបរាជ័យ | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | មិនបានបម្លែង |
| លទ្ធផលសាកល្បងដែលមានឯកសារបញ្ជាក់ត្រូវគ្នា | `test_documented_demo_output` | មិនអនុវត្ត |

## អ្វីខ្លះដែលមន្ទីរពិសោធន៍នេះមិនគ្របដណ្តប់

- អ្នកផ្តល់អត្តសញ្ញាណពិតប្រាកដ ការបញ្ជូនបន្តរបស់កម្មវិធីរុករក PKCE ម៉ាស៊ីនមេផ្តល់សិទ្ធិ
  ការរកឃើញ សេវាចុះឈ្មោះកម្មវិធី និងថូខឹនធ្វើឱ្យស្រស់។
- SDK និង exporter របស់ OpenTelemetry។ មន្ទីរពិសោធន៍នេះកត់ត្រា spans ក្នុងអង្គចងចាំ ដើម្បីឱ្យតេស្ត
  អាចផ្ទៀងផ្ទាត់ពួកវាបាន។
- ការរក្សាទុកការឆ្លើយតបក្នុងឃ្លាំងសម្ងាត់នៅ gateway។ ពិនិត្យមើលលទ្ធផលនីមួយៗអំពី `cacheScope` មុនពេល
  ឃ្លាំងសម្ងាត់អន្តរការីដែលប្រើរួមគ្នារក្សាទុកវា។
- ផ្នែកបន្ថែម Tasks ការកំណត់អត្រា និងការគ្រប់គ្រងសោសម្រាប់បរិស្ថានផលិតកម្ម។

## ប្រភពឯកសារយោង

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`និង
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (បដិសេធ `x-mcp-header` មិនត្រឹមត្រូវមួយ នៅពេលចុះឈ្មោះ) និង
  `src/mcp/client/auth/utils.py` (`union_scopes` និង
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) និង
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- លំនាំរបស់មន្ទីរពិសោធន៍នេះអនុវត្តតាម `02-Security/samples/cimd-dcr-auth` នៅក្នុងឯកសារនេះ
  ឃ្លាំងផ្ទុកនេះ ដោយមិនកែប្រែវា។
- [ការដឹកជញ្ជូន Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [ការអនុញ្ញាត](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  និង [កំណត់ហេតុនៃការផ្លាស់ប្តូរ ថ្ងៃទី 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/)និង
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

ត្រឡប់ទៅមេរៀន [ប្រធានបទកម្រិតខ្ពស់](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->