# ഗേറ്റ്‌വേ നയം: ഗേറ്റ്‌വേ യഥാർത്ഥത്തിൽ കൈമാറുന്ന അഭ്യർത്ഥനയ്ക്ക് അനുമതി നൽകുക

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28 ആണ്](https://modelcontextprotocol.io/specification/2026-07-28).

പല MCP വിന്യാസങ്ങളിലും സെർവറിന് മുന്നിൽ ഒരു ഗേറ്റ്‌വേ ഉണ്ടായിരിക്കും. ഗേറ്റ്‌വേ ട്രാഫിക് റൂട്ട് ചെയ്യുകയും
നിരക്കു പരിധി ഏർപ്പെടുത്തുകയും അനുമതി നൽകുകയും ചെയ്യുന്നു; പലപ്പോഴും JSON പാഴ്‌സ് ചെയ്യാതെയാണ് ഇത് ചെയ്യുന്നത്. 2026-07-28 മുതൽ, HTTP ക്ലയന്റുകൾ JSON-RPC മെത്തഡ്, ടൂൾ അല്ലെങ്കിൽ റിസോഴ്‌സിന്റെ പേര്,
തിരഞ്ഞെടുത്ത ടൂൾ ആർഗ്യുമെന്റുകൾ എന്നിവ HTTP ഹെഡറുകളിലേക്ക് പകർത്തുന്നു; അതുവഴി ഗേറ്റ്‌വേകൾക്ക് ഈ കാര്യങ്ങൾ കുറഞ്ഞ ചെലവിൽ ചെയ്യാം. ഈ ഹെഡറുകൾ ക്ലയന്റിന്റെ അവകാശവാദങ്ങളാണ്, വസ്തുതകളല്ല. ഈ ലാബിൽ,
ഹെഡറുകൾ ബോഡിയുമായി പൊരുത്തപ്പെടുന്നുവെന്ന് തെളിയിക്കുകയും ടോക്കൺ ആധികാരികമാക്കുകയും, തുടർന്ന് ടോക്കണിന്റെയും അത് കൈമാറുന്ന ബോഡിയുടെയും അടിസ്ഥാനത്തിൽ അനുമതി നൽകുകയും ചെയ്യുന്ന ഒരു ഗേറ്റ്‌വേ നിങ്ങൾ നിർമ്മിക്കുന്നു;
ഒരു ഹെഡറിനെ മാത്രം ആശ്രയിക്കാതെ.
ഒരു ഓഫീസ് കെട്ടിടത്തിന്റെ പ്രവേശന കവാടത്തിലെ റിസപ്ഷനെക്കുറിച്ച് ചിന്തിക്കുക. നിങ്ങളുടെ സന്ദർശക സ്റ്റിക്കറിൽ “3-ാം നില,
സാമിനൊപ്പം മീറ്റിംഗ്” എന്ന് എഴുതിയിരിക്കുന്നു. സ്റ്റിക്കറിലെ വിവരങ്ങൾ സന്ദർശക ലോഗിലെ ബുക്കിങ്ങുമായി പൊരുത്തപ്പെടുന്നുണ്ടോയെന്ന് സുരക്ഷാ ജീവനക്കാരൻ പരിശോധിക്കുന്നു,
നിങ്ങളുടെ ഐഡി കാർഡ് പരിശോധിക്കുന്നു, തുടർന്ന് ബുക്കിങ്ങിന്റെയും ഐഡി കാർഡിന്റെയും അടിസ്ഥാനത്തിൽ തീരുമാനമെടുക്കുന്നു. ബുക്കിങ്ങുമായി പൊരുത്തപ്പെടാത്ത സ്റ്റിക്കറുണ്ടെങ്കിൽ നിങ്ങളെ റിസപ്ഷനിലേക്ക് തിരിച്ചയക്കും; സ്റ്റിക്കർ മാത്രം ഉപയോഗിച്ച് ഒരിക്കലും വാതിൽ തുറക്കാനാവില്ല.

ഒരു ഓഫീസ് കെട്ടിടത്തിന്റെ പ്രവേശന കവാടത്തിലെ റിസപ്ഷനെക്കുറിച്ച് ചിന്തിക്കുക. നിങ്ങളുടെ സന്ദർശക സ്റ്റിക്കറിൽ “3-ാം നില,
സാമിനൊപ്പം മീറ്റിംഗ്” എന്ന് എഴുതിയിരിക്കുന്നു. സ്റ്റിക്കറിലെ വിവരങ്ങൾ സന്ദർശക ലോഗിലെ ബുക്കിങ്ങുമായി പൊരുത്തപ്പെടുന്നുണ്ടോയെന്ന് സുരക്ഷാ ജീവനക്കാരൻ പരിശോധിക്കുന്നു,
നിങ്ങളുടെ ഐഡി കാർഡ് പരിശോധിക്കുന്നു, തുടർന്ന് ബുക്കിങ്ങിന്റെയും ഐഡി കാർഡിന്റെയും അടിസ്ഥാനത്തിൽ തീരുമാനമെടുക്കുന്നു. ബുക്കിങ്ങുമായി പൊരുത്തപ്പെടാത്ത സ്റ്റിക്കറുണ്ടെങ്കിൽ നിങ്ങളെ റിസപ്ഷനിലേക്ക് തിരിച്ചയക്കും,
സ്റ്റിക്കർ മാത്രം ഉപയോഗിച്ച് ഒരിക്കലും വാതിൽ തുറക്കാനാവില്ല.
സ്റ്റിക്കർ മാത്രം ഉപയോഗിച്ച് ഒരിക്കലും വാതിൽ തുറക്കാനാവില്ല.

## പഠനലക്ഷ്യങ്ങൾ

- JSON-RPC ബോഡിയുമായി പൊരുത്തപ്പെടുന്നുണ്ടോയെന്ന് പരിശോധിക്കുക `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`കൂടാതെ `Mcp-Param-*`
  JSON-RPC ബോഡിയുമായി പൊരുത്തപ്പെടുന്നുണ്ടോയെന്ന് പരിശോധിച്ച്, പൊരുത്തക്കേട് HTTP 400 ഉപയോഗിച്ച് നിരസിക്കുക; കൂടാതെ `-32020`.
- രഹസ്യമല്ലാത്ത ഒരു ടൂൾ ആർഗ്യുമെന്റിനെ `x-mcp-header`ഉപയോഗിച്ച് അടയാളപ്പെടുത്തുകയും
  സ്പെസിഫിക്കേഷൻ നിരോധിക്കുന്ന അടയാളപ്പെടുത്തലുകൾ തിരിച്ചറിയുകയും ചെയ്യുക.
- ആധികാരികമാക്കൽ (സിഗ്നേച്ചർ, ഇഷ്യൂവർ, ഓഡിയൻസ്, കാലാവധി) എന്നിവയെ
  അനുമതി നൽകലിൽ നിന്ന് (സ്കോപ്പുകൾ)വേർതിരിച്ചുനിർത്തുകയും, പ്രൊജക്റ്റ് ചെയ്ത ഹെഡറുകൾ ഒരിക്കലും പ്രവേശനം അനുവദിക്കില്ലെന്ന് തെളിയിക്കുകയും ചെയ്യുക.
- ഒരു `403 insufficient_scope` ചലഞ്ച് തിരികെ നൽകുക; തുടർന്ന് സ്കോപ്പുകളുടെ സംയുക്തസമുച്ചയം അഭ്യർത്ഥിക്കുകയും ഉപയോക്താവ് വിസമ്മതിച്ചാൽ അത് കൈകാര്യം ചെയ്യുകയും ചെയ്യുന്ന നിയന്ത്രിത സ്റ്റെപ്പ്-അപ്പ് നടത്തുക.
  സ്കോപ്പുകൾ അഭ്യർത്ഥിക്കുകയും ഉപയോക്താവ് വിസമ്മതിച്ചാൽ അത് കൈകാര്യം ചെയ്യുകയും ചെയ്യുക.
- W3C `traceparent`, `tracestate`കൂടാതെ `baggage` MCP ഹോപ്പിലൂടെ ഒരു
  ഡൗൺസ്ട്രീം പ്രൊവൈഡറിലേക്ക് കൈമാറുക; പോകുന്ന വഴിയിൽ സംവേദനക്ഷമമായ അധികവിവരങ്ങൾ നീക്കുക.
- പ്രതികരണം നഷ്ടപ്പെട്ട എഴുത്ത്, പുതിയ അഭ്യർത്ഥന ഐഡിയും അതേ പ്രവർത്തന കീയും ഉപയോഗിച്ച് വീണ്ടും ശ്രമിക്കുക; അങ്ങനെ എഴുത്ത് ഒരിക്കൽ മാത്രം നടക്കും.
  പ്രതികരണം നഷ്ടപ്പെട്ട എഴുത്ത്, പുതിയ അഭ്യർത്ഥന ഐഡിയും അതേ പ്രവർത്തന കീയും ഉപയോഗിച്ച് വീണ്ടും ശ്രമിക്കുക; അങ്ങനെ എഴുത്ത് ഒരിക്കൽ മാത്രം നടക്കും.

## മുൻവ്യവസ്ഥകൾ

പൂർത്തിയാക്കുക [OAuth-സംരക്ഷിത MCP അഭിവാദ്യം](../mcp-oauth2-demo/README.md),
[MCP ടൂൾ അഭ്യർത്ഥനകൾ റൂട്ട് ചെയ്യുക](../mcp-routing/README.md)കൂടാതെ
[സ്റ്റേറ്റ്ലെസ് അഭ്യർത്ഥനകളും വ്യക്തമായ ഹാൻഡിലുകളും](../../03-GettingStarted/17-stateless-core/README.md).
ഈ [CIMD ആധികാരികമാക്കൽ മാതൃക](../../02-Security/samples/cimd-dcr-auth/README.md)
ഈ ലാബ് വികസിപ്പിക്കുന്ന ഹെഡർ, RFC 9207 പരിശോധനകൾ പരിചയപ്പെടുത്തുന്നു.

| ഭാഷ | റൺടൈം | പിൻ ചെയ്ത SDK | നിർദ്ദേശങ്ങൾ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python പരിഹാരം](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` കൂടാതെ `@modelcontextprotocol/client` 2.4.0 | [TypeScript പരിഹാരം](solution/typescript/README.md) |

നിങ്ങൾക്ക് ക്ലൗഡ് സബ്‌സ്‌ക്രിപ്ഷനോ യഥാർത്ഥ ഐഡന്റിറ്റി പ്രൊവൈഡറോ പ്രൊഡക്ഷൻ
ക്രെഡൻഷ്യലുകളോ ആവശ്യമില്ല. എല്ലാം പ്രവർത്തിക്കുന്നത് `127.0.0.1` ലോക്കൽ ഇഷ്യൂവറോടൊപ്പമാണ്; അതിന്റെ സൈനിങ് കീ ഉദ്ദേശപൂർവം പൊതുവായതിനാൽ അത് ഒരിക്കലും വീണ്ടും ഉപയോഗിക്കരുത്. ഈ പാഠത്തിന്റെ അവസാനം വരുന്ന Azure API Management നയം
ലോക്കൽ ഇഷ്യൂവറോടൊപ്പമാണ്; അതിന്റെ സൈനിങ് കീ ഉദ്ദേശപൂർവം പൊതുവായതിനാൽ അത് ഒരിക്കലും വീണ്ടും ഉപയോഗിക്കരുത്. ഈ പാഠത്തിന്റെ അവസാനം വരുന്ന Azure API Management നയം
ഐച്ഛികവും പരീക്ഷിക്കാത്തതുമായ ഒരു അധികവിഷയമാണ്.

## അഭ്യർത്ഥനയുടെ പ്രവാഹം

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

ഓരോ പരിഹാരത്തിനും ഒരേ നാല് ഭാഗങ്ങളുണ്ട്:

| ഭാഗം | Python | TypeScript | പ്രവർത്തനം |
| --- | --- | --- | --- |
| ഗേറ്റ്‌വേ | `gateway.py` | `src/gateway.ts` | പരിശോധിക്കുന്നു, ആധികാരികമാക്കുന്നു, അനുമതി നൽകുന്നു, ഒരു സ്പാൻ രേഖപ്പെടുത്തുന്നു, പരിശോധിച്ച അതേ ബൈറ്റുകൾ കൈമാറുന്നു. |
| MCP സെർവർ | `server.py` | `src/server.ts` | വെളിപ്പെടുത്തുന്നു `get_forecast(region)` കൂടാതെ `book_slot(operation_key, region, slot)`സ്കോപ്പുകൾ വീണ്ടും പരിശോധിച്ച് പ്രൊവൈഡറെ വിളിക്കുന്നു. |
| ഹോസ്റ്റ് ക്ലയന്റ് | `client.py` | `src/client.ts` | ഹെഡറുകൾ അനുകരിക്കുന്നു, സ്കോപ്പുകൾ സ്റ്റെപ്പ്-അപ്പ് ചെയ്യുന്നു, ട്രേസ് കോൺടെക്സ്റ്റ് കൈമാറുന്നു, നഷ്ടപ്പെട്ട പ്രതികരണങ്ങൾ സുരക്ഷിതമായി വീണ്ടും ശ്രമിക്കുന്നു. |
| ലാബ് ഇഷ്യൂവർ | `tokens.py` | `src/tokens.ts` | HS256 ടോക്കണുകൾ സൃഷ്ടിക്കുകയും പരിശോധിക്കുകയും ചെയ്യുന്നു; വ്യാജ സമ്മതവും കോഡ് കൈമാറ്റവും നടത്തുന്നു. |

## ലാബ് പ്രവർത്തിപ്പിക്കുക

ഇതിൽ നിന്ന് [`solution/python`](solution/python/README.md)പിൻ ചെയ്ത SDK ഇൻസ്റ്റാൾ ചെയ്ത്
ഹോസ്റ്റ് ക്ലയന്റ് പ്രവർത്തിപ്പിക്കുക. ഇത് പ്രൊവൈഡർ, MCP സെർവർ, ഗേറ്റ്‌വേ എന്നിവ ആരംഭിക്കുന്നു
സൗജന്യ ലൂപ്പ്‌ബാക്ക് പോർട്ടുകളിൽ.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

പ്രതീക്ഷിക്കാവുന്ന ഔട്ട്‌പുട്ട്:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| ഔട്ട്‌പുട്ട് | ഇത് എന്താണ് കാണിക്കുന്നത് |
| --- | --- |
| `tools/list` | ഒരു ടൂളും ഒഴിവാക്കിയിട്ടില്ല; അതിനാൽ രണ്ടിന്റെയും `x-mcp-header` അടയാളപ്പെടുത്തലുകൾ സാധുവാണ്. |
| `same_trace` | സെർവറിന്റെ സ്പാൻ, ഹോസ്റ്റിന്റെ ട്രേസ് ID പങ്കിടുന്നു. |
| `provider hop` | ഹോസ്റ്റ് അയച്ചത് `tenant=contoso,user.email=alice@example.com`ആണ്. അനുവദനീയ പട്ടികയിലുള്ള `tenant` അംഗം മാത്രമാണ് പ്രൊവൈഡറിലെത്തിയത്. |
| `step-up consent` | ടോക്കണിൽ `forecast:read`ഉണ്ടായിരുന്നു. ചലഞ്ച് `book_slot` ആവശ്യപ്പെട്ടു; ക്ലയന്റ് രണ്ടിന്റെയും സംയുക്തസമുച്ചയം അഭ്യർത്ഥിച്ചു. `slots:book`ചലഞ്ച് ആവശ്യപ്പെട്ട സ്കോപ്പുകൾ ക്ലയന്റ് അഭ്യർത്ഥിച്ചു. |
| `book_slot` | ബുക്കിങ് സ്ഥിരീകരിച്ചശേഷം ഗേറ്റ്‌വേ ആദ്യ പ്രതികരണം ഉപേക്ഷിച്ചു. വീണ്ടും ശ്രമിക്കുമ്പോൾ പുതിയ അഭ്യർത്ഥന ഐഡിയും അതേ പ്രവർത്തന കീയും ഉപയോഗിച്ചതിനാൽ, രണ്ടാമത്തെ ബുക്കിങ് സൃഷ്ടിക്കുന്നതിന് പകരം സ്റ്റോർ ബുക്കിങ് വീണ്ടും നൽകി. |

TypeScript പരിഹാരത്തിൽ ടെസ്റ്റുകൾ മാത്രമേയുള്ളൂ. ഇതിൽ നിന്ന്
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## ബോഡിയുമായി റൂട്ടിങ് ഹെഡറുകൾ താരതമ്യം ചെയ്ത് പരിശോധിക്കുക

ഒരു Streamable HTTP ക്ലയന്റ് ഓരോ POST-ലും ഈ ഹെഡറുകൾ അയയ്ക്കുന്നു. ഒരു ഗേറ്റ്‌വേയ്ക്ക്
JSON പാഴ്‌സ് ചെയ്യാതെ അവ വായിക്കാനാകും; അതിനാൽ ആദ്യം അവ ശരിയാണെന്ന് തെളിയിക്കണം.

| ഹെഡർ | ബോഡി ഉറവിടം | ആവശ്യമായത് |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | ഓരോ അഭ്യർത്ഥനയിലും |
| `Mcp-Method` | `method` | ഓരോ അഭ്യർത്ഥനയിലും |
| `Mcp-Name` | `params.name` | `tools/call` കൂടാതെ `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

പേര് സൂചിപ്പിക്കുന്ന ഒന്നുമില്ലാത്ത മെത്തഡിന്, ഉദാഹരണത്തിന് `tools/list` അല്ലെങ്കിൽ `server/discover`ഇല്ല; അതിനാൽ ഗേറ്റ്‌വേ അത് സ്വീകരിക്കുന്നു:
`Mcp-Name`ഇല്ല; അതിനാൽ ഗേറ്റ്‌വേ അത് സ്വീകരിക്കുന്നു:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

സാധുവായ അഭ്യർത്ഥനയിൽ നിന്ന് ഒരു കാര്യം മാറ്റുക; ഗേറ്റ്‌വേ അത് കൈമാറുന്നതിന് മുമ്പ് നിരസിക്കും. ഇവയാണ്
അതേ നെഗറ്റീവ് കേസുകൾ
[2.x സുരക്ഷാ മാതൃക](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
സെർവറിലേക്ക് അയയ്ക്കുന്നത്:

| സാധുവായ അഭ്യർത്ഥനയിലെ മാറ്റം | ഫലം | Python ടെസ്റ്റ് |
| --- | --- | --- |
| നീക്കുക `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| അയയ്ക്കുക `Mcp-Method: tools/list` ഒരു `tools/call` ബോഡിയോടെ | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| അയയ്ക്കുക `tools/call` ഇല്ലാതെ `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| അയയ്ക്കുക `resources/read` ഇതോടെ `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| നീക്കുക `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| അയയ്ക്കുക `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` ഇതോടെ `data.supported` | `test_older_protocol_version_rejected_400_32022` |

സാധുവായ `tools/list` മുകളിലെ അഭ്യർത്ഥനയിൽ `Mcp-Name`ഇല്ലാത്തത്
`test_tools_list_without_mcp_name_passes`.

ആണ് `resources/read`, `Mcp-Name` URI കൈമാറുന്നു; ഉദാഹരണത്തിന്
`Mcp-Name: forecast://regions`പ്ലെയിൻ ASCII ആയി കൈമാറാനാകാത്ത മൂല്യം
എന്ന `=?base64?...?=` സെന്റിനൽ ഉപയോഗിക്കുന്നു; താരതമ്യം ചെയ്യുന്നതിന് മുമ്പ് ഗേറ്റ്‌വേ അത് ഡീകോഡ് ചെയ്യുന്നു.

ഗേറ്റ്‌വേയുടെ പരിശോധനകൾ നിശ്ചിത ക്രമത്തിലാണ് നടക്കുന്നത്; ഓരോ പരാജയവും
ഒന്നും കൈമാറുന്നതിന് മുമ്പ് അഭ്യർത്ഥന നിർത്തുന്നു:

1. ഒരു ബ്രൗസർ അഭ്യർത്ഥന `Origin` (403), JSON അല്ലാത്ത ബോഡി (415)അല്ലെങ്കിൽ ഇതിൽ കൂടുതലുള്ള ബോഡി നിരസിക്കുക
   64 KB (413).
2. ബെയറർ ടോക്കൺ ആധികാരികമാക്കുക (401).
3. ഒരു JSON-RPC അഭ്യർത്ഥന പാഴ്‌സ് ചെയ്യുക (`-32700` അല്ലെങ്കിൽ `-32600`).
4. ആവർത്തിച്ച റൂട്ടിങ് ഹെഡർ, ഇല്ലാത്ത `MCP-Protocol-Version`
   (`-32020`)അല്ലെങ്കിൽ ഗേറ്റ്‌വേ പിന്തുണയ്ക്കാത്ത പതിപ്പ് നിരസിക്കുക (`-32022`).
5. ഇവ പരിശോധിക്കുക `Mcp-Method` കൂടാതെ `Mcp-Name` ബോഡിയുമായി താരതമ്യം ചെയ്യുക (`-32020`).
6. ഗേറ്റ്‌വേ നയത്തിൽ ടൂളോ മെത്തഡോ തിരയുക. പട്ടികയിൽ ഇല്ലാത്ത എന്തും
   403 `access_denied`.
7. ഓരോ `Mcp-Param-*` ഹെഡറും ടൂൾ ആർഗ്യുമെന്റുകളുമായി താരതമ്യം ചെയ്ത് പരിശോധിക്കുക (`-32020`).
8. സ്കോപ്പുകൾ പരിശോധിക്കുക (403 `insufficient_scope`).
9. ഗേറ്റ്‌വേ സ്പാൻ രേഖപ്പെടുത്തി, സാധൂകരിച്ച ബൈറ്റുകൾ കൈമാറുക.

ബോഡിയുമായി പൊരുത്തപ്പെടാത്ത ഹെഡറിന് HTTP 400-ഉം JSON-RPC പിശകും ലഭിക്കും;
ഉദാഹരണത്തിന്:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## രഹസ്യമല്ലാത്ത ഒരു ആർഗ്യുമെന്റ് ഇതുപയോഗിച്ച് അനുകരിക്കുക `Mcp-Param-Region`

ഒരു സെർവർ ക്ലയന്റുകളോട് ടൂൾ ആർഗ്യുമെന്റ് ഒരു `Mcp-Param-{Name}`
ഹെഡറിലേക്ക് പകർത്താൻ ആവശ്യപ്പെട്ടേക്കാം. കാലാവസ്ഥാ പ്രവചനത്തിനുള്ള പ്രദേശം രഹസ്യമല്ല; അതിനാൽ Python സെർവർ അത് അടയാളപ്പെടുത്തുന്നു:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` തുടർന്ന് ഈ പ്രോപ്പർട്ടി സ്കീമ തിരികെ നൽകുന്നു; ക്ലയന്റ് ഓരോ കോളിലും
`Mcp-Param-Region: north` അയയ്ക്കുന്നു:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

ഒരു അടയാളപ്പെടുത്തലിന്റെ മൂല്യം ശൂന്യമാണെങ്കിൽ, RFC 9110 ടോക്കൺ അല്ലെങ്കിൽ, അല്ലെങ്കിൽ വലിയക്ഷര-ചെറിയക്ഷര വ്യത്യാസം പരിഗണിക്കാതെ മറ്റൊരു അടയാളപ്പെടുത്തൽ കേസുമായി ആവർത്തിക്കുന്നുവെങ്കിൽ, സ്പെസിഫിക്കേഷൻ അതിനെ അസാധുവാക്കുന്നു. ഇത്
വലിയക്ഷര-ചെറിയക്ഷര വ്യത്യാസം പരിഗണിക്കാതെ മറ്റൊരു അടയാളപ്പെടുത്തൽ കേസുമായി ആവർത്തിക്കുന്നുവെങ്കിൽ, സ്പെസിഫിക്കേഷൻ അതിനെ അസാധുവാക്കുന്നു. ഇത്
ഇതിലും അസാധുവാണ് `number`, `object`ഒരു `array` പാരാമീറ്ററിലോ, അല്ലെങ്കിൽ ഒരു പ്രോപ്പർട്ടിയിലോ
ഇതിലൂടെ എത്തിച്ചേരുന്ന `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
അല്ലെങ്കിൽ `$ref`എന്നിവയിലോ. അസാധുവായ അടയാളപ്പെടുത്തലുള്ള ടൂൾ ക്ലയന്റുകൾ അവരുടെ
ടൂൾ പട്ടികയിൽ നിന്ന് നീക്കണം. Python SDK ഇതിലും കർശനമായി, ആ ടൂൾ രജിസ്റ്റർ ചെയ്യാൻ വിസമ്മതിക്കുന്നു.

> [!IMPORTANT]
> പ്രോക്സികൾക്കും ലോഡ് ബാലൻസറുകൾക്കും ലോഗുകൾക്കും ഹെഡർ മൂല്യങ്ങൾ കാണാനാകും. ഒരിക്കലും
> പാസ്‌വേഡ്, API കീ, ടോക്കൺ, വ്യക്തിഗത വിവരങ്ങൾ എന്നിവ അടയാളപ്പെടുത്തരുത്. സെർവറുകൾ ഇത് ചെയ്യരുതെന്ന് സ്പെസിഫിക്കേഷൻ പറയുന്നു.
> **ചെയ്യരുത്** എന്നാണ് നിർദേശം.

ഗേറ്റ്‌വേ തിരിച്ചറിയാത്ത ഒരു `Mcp-Param-*` ഹെഡറും കൈമാറുന്നു; ഇത്
സ്പെസിഫിക്കേഷൻ ആവശ്യപ്പെടുന്നതാണ്. എന്നാൽ ആ ഹെഡർ ഒരിക്കലും നയപരമായ തീരുമാനത്തെ മാറ്റില്ല.

## ആധികാരികമാക്കിയശേഷം ബോഡിയുടെ അടിസ്ഥാനത്തിൽ അനുമതി നൽകുക

ഗേറ്റ്‌വേ രണ്ട് വ്യത്യസ്ത പരിശോധനകൾ നടത്തുന്നു; ഓരോ പരാജയത്തിനും പ്രത്യേകം ടെസ്റ്റ് ഉണ്ട്.
ഓരോ പരാജയത്തിനും പ്രത്യേകം ടെസ്റ്റ് ഉണ്ട്.

**ആധികാരികമാക്കൽ** “ആരാണ് വിളിക്കുന്നത്?” എന്ന ചോദ്യത്തിന് ഉത്തരം നൽകുന്നു. ഗേറ്റ്‌വേ പരിശോധിക്കുന്നത്
സിഗ്നേച്ചർ, `iss`, `aud`കൂടാതെ `exp`ആണ്. എല്ലാ സ്കോപ്പുകളും ഉൾപ്പെട്ടാലും മറ്റൊരു ഇഷ്യൂവറിൽ നിന്നുള്ള ടോക്കൺ പരാജയപ്പെടും;
മറ്റൊരു റിസോഴ്‌സിനായി സൃഷ്ടിച്ച ടോക്കണും പരാജയപ്പെടും, കാരണം ഓഡിയൻസ് ഈ ഗേറ്റ്‌വേയുടെ URL ആയിരിക്കണം. രണ്ടിനും 401 ലഭിക്കും
കാരണം ഓഡിയൻസ് ഈ ഗേറ്റ്‌വേയുടെ URL ആയിരിക്കണം. രണ്ടിനും 401 ലഭിക്കും `invalid_token`.
ടോക്കണില്ലാത്ത അഭ്യർത്ഥനയ്ക്ക് പിശക് കോഡില്ലാതെ 401 ലഭിക്കും; കൂടാതെ `scope` കൂടാതെ
`resource_metadata` ഉം ലഭിക്കും; അതിനാൽ എവിടെ നിന്ന് തുടങ്ങണമെന്ന് ക്ലയന്റിന് അറിയാം:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**അനുമതി നൽകൽ** “ഈ അഭ്യർത്ഥനക്കാരന് ബോഡി ആവശ്യപ്പെടുന്നത് ചെയ്യാമോ?” എന്ന ചോദ്യത്തിന് ഉത്തരം നൽകുന്നു. ഗേറ്റ്‌വേ
ബോഡിയിൽ നിന്ന് ടൂളിന്റെ പേര് വായിക്കുന്നു (ഹെഡറുകൾ അതുമായി പൊരുത്തപ്പെടുന്നുവെന്ന് ഉറപ്പാക്കിയ ശേഷം) കൂടാതെ
ആവശ്യമായ സ്കോപ്പ് തിരയുന്നു. `slots:admin` സൂചിപ്പിക്കുന്നത് `slots:book`ആണ്, കാരണം
സെർവറുകൾ സ്കോപ്പ് ശ്രേണികൾ പരിഗണിക്കണം. സ്കോപ്പ് ഇല്ലെങ്കിൽ ആവശ്യമായ എല്ലാ സ്കോപ്പുകളും പട്ടികപ്പെടുത്തുന്ന ഒരൊറ്റ
ചലഞ്ച് ലഭിക്കും:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

പ്രൊജക്റ്റ് ചെയ്ത ഹെഡറുകൾ ഒരിക്കലും അനുമതി നൽകില്ല. ഹെഡറുകൾ പേരിടുന്ന അഭ്യർത്ഥന
`get_forecast` എന്നിരിക്കെ ബോഡി വിളിക്കുന്നത് `book_slot` ആയാൽ, സ്കോപ്പ് പരിശോധനകളൊന്നും
നടക്കുന്നതിന് മുമ്പ് ഹെഡർ പരിശോധന പരാജയപ്പെടും. വിളിക്കുന്നയാളുടെ ഐഡന്റിറ്റി ടോക്കണിലെ `sub`
ക്ലെയിമിൽ നിന്ന് മാത്രമാണ് ലഭിക്കുന്നത്. ഗേറ്റ്‌വേ അവഗണിക്കുന്നത് `clientInfo` ആണ്; അനുവദനീയ പട്ടികയിലുള്ള
ഹെഡറുകൾ മാത്രമാണ് കൈമാറുന്നത്. അതിനാൽ `X-User: admin` പോലുള്ള ഹെഡർ ഒരിക്കലും സെർവറിലെത്തില്ല.

MCP സെർവർ അതേ ടോക്കൺ വീണ്ടും സാധൂകരിക്കുകയും സ്കോപ്പുകൾ വീണ്ടും പരിശോധിക്കുകയും ചെയ്യുന്നു; അതിനാൽ ഗേറ്റ്‌വേയെ മറികടക്കുന്ന അഭ്യർത്ഥനയ്ക്കും ടോക്കൺ അനുവദിക്കുന്നതിലധികം ചെയ്യാനാവില്ല. സെർവർ പ്രൊവൈഡറെ വിളിക്കുമ്പോൾ,
ടോക്കൺ അനുവദിക്കുന്നതിലധികം ചെയ്യാനാവില്ല. സെർവർ പ്രൊവൈഡറെ വിളിക്കുമ്പോൾ,
ഉപയോക്താവിന്റെ ടോക്കണല്ല, സ്വന്തം ക്രെഡൻഷ്യലാണ് ഉപയോഗിക്കുന്നത്.

## സ്കോപ്പ് ഇല്ലെങ്കിൽ സ്റ്റെപ്പ്-അപ്പ് ചെയ്യുക

ഹോസ്റ്റിന് `403 insufficient_scope`ലഭിക്കുമ്പോൾ, അത്:

1. ചലഞ്ചിൽ നിന്ന് `scope` വായിക്കുന്നു.
2. മുമ്പ് അഭ്യർത്ഥിച്ച സ്കോപ്പുകളും ചലഞ്ചിൽ ആവശ്യപ്പെട്ട
   സ്കോപ്പുകളും ചേർന്ന സംയുക്തസമുച്ചയം അഭ്യർത്ഥിക്കുന്നു. Python-ൽ, `union_scopes()` ഇതിൽ നിന്ന് `mcp.client.auth.utils` ഇത് ചെയ്യുന്നു.
3. സമ്മതപ്രക്രിയ നടത്തുന്നു. സമ്മതം നൽകാനോ നിരസിക്കാനോ ചില സ്കോപ്പുകൾ മാത്രം അനുവദിക്കാനോ ടെസ്റ്റിന് ക്രമീകരിക്കാവുന്ന ഒരു കോൾബാക്ക് ലാബ് ഇഷ്യൂവർ വിളിക്കുന്നു.
   സമ്മതം നൽകാനോ നിരസിക്കാനോ ചില സ്കോപ്പുകൾ മാത്രം അനുവദിക്കാനോ ടെസ്റ്റിന് ക്രമീകരിക്കാവുന്ന ഒരു കോൾബാക്ക് ലാബ് ഇഷ്യൂവർ വിളിക്കുന്നു.
4. സ്ഥിരീകരിക്കുന്നു `iss` റെക്കോർഡ് ചെയ്ത issuer-നോട് താരതമ്യം ചെയ്ത് authorization response-ലുള്ള
   code redeem ചെയ്യുന്നതിന് മുമ്പ് (RFC 9207).
5. പുതിയ token-ഉം പുതിയ request ID-യും ഉപയോഗിച്ച് യഥാർത്ഥ request ഒരിക്കൽ വീണ്ടും ശ്രമിക്കുന്നു.

ഓരോ server-നും operation-നും client ഒരു step-up മാത്രമേ അനുവദിക്കൂ. ഉപയോക്താവ്
നിരസിച്ചാൽ, client `StepUpDeclined`ഉയർത്തുകയും നിലവിലുള്ള token നിലനിർത്തുകയും
ആ operation-നായി വീണ്ടും prompt ചെയ്യാതിരിക്കുകയും ചെയ്യുന്നു. പഴയ token ഇതിനകം
അനുവദിച്ച calls തുടർന്നും പ്രവർത്തിക്കും. issuer ചില scopes മാത്രമേ അനുവദിക്കൂ എങ്കിൽ retry
വീണ്ടും പരാജയപ്പെടും; loop ചെയ്യാതെ client നിർത്തും.

> [!NOTE]
> lab issuer-ൽ browser redirect, PKCE, discovery, അല്ലെങ്കിൽ client
> registration ഒന്നുമില്ല. consent, union, `iss`എന്നിവയുടെ logic മാത്രമാണ് ഇത് കാണിക്കുന്നത്. പൂർണ്ണ authorization code flow-നായി
> പൂർണ്ണ [CIMD authorization sample](../../02-Security/samples/cimd-dcr-auth/README.md)
> അല്ലെങ്കിൽ യഥാർത്ഥ identity provider ഉപയോഗിക്കുക.

## MCP hop-ലൂടെ trace കൈമാറുക

host request-ന്റെ `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

ഓരോ hop-ലും അതേ trace ID-യും പുതിയ span ID-യും ഉപയോഗിച്ച് child span ആരംഭിക്കുന്നു:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

gateway body മാറ്റമില്ലാതെ കൈമാറുന്നതിനാൽ gateway-യുടെയും server-ന്റെയും spans sibling-കളാണ്;
അതിനാൽ `_meta.traceparent` ഇപ്പോഴും host span-നെയാണ് സൂചിപ്പിക്കുന്നത്. gateway-യെ server-ന്റെ parent ആക്കാൻ, അത് ഇപ്പോൾ
സാധൂകരിച്ച body തിരുത്തേണ്ടിവരും.
സാധൂകരിച്ചു.

provider hop-ൽ, server trace-നെ സാധാരണ HTTP headers-ൽ അയയ്ക്കുന്നു. അത്
കൈമാറുന്നത് `tracestate` parse ചെയ്താൽ മാത്രം; കൂടാതെ അത് നിലനിർത്തുന്നത് `traceparent` allowlist ചെയ്ത baggage കീകൾ മാത്രം
ആണ്. semicolon ഉപയോഗിച്ച് വേർതിരിച്ച member properties-നെ key allowlist അംഗീകരിക്കുന്നില്ലാത്തതിനാൽ അത് നീക്കം ചെയ്യുന്നു.
ഇത്
`user.email` ഒരു പ്രത്യേക member എന്ന നിലയിലും `tenant`-യിലെ property എന്ന നിലയിലും ഒഴിവാക്കുന്നു. malformed
`traceparent` call പരാജയപ്പെടുത്തില്ല. server ഒരു പുതിയ trace ആരംഭിച്ച്
`tracestate`നീക്കംചെയ്യും; W3C Trace Context ആവശ്യപ്പെടുന്നതുപോലെ.

## പ്രതികരണം നഷ്ടപ്പെട്ടാൽ രണ്ടാമതൊരു side effect ഇല്ലാതെ വീണ്ടും ശ്രമിക്കുക

2026-07-28-ന്, തകരാറിലായ response stream ഇടയിൽ ഉണ്ടായിരുന്ന request നഷ്ടപ്പെടുത്തുന്നു. ഇവിടെ
പുനഃപ്രവർത്തനം `Last-Event-ID` ഇല്ല. client പുതിയ
request ID ഉപയോഗിച്ച് request വീണ്ടും അയയ്ക്കണം; അതിനാൽ നിങ്ങളുടെ application retry സുരക്ഷിതമാക്കണം.

പരീക്ഷണ gateway ഒരു `book_slot` call കൈമാറി booking commit ചെയ്യാൻ അനുവദിക്കുകയും
ശൂന്യമായ event stream തിരികെ നൽകുകയും ചെയ്യുന്നു. client-ന് പ്രതികരണം ലഭിക്കാത്തതിനാൽ അത്
`ResponseLost`ഉയർത്തുന്നു. തുടർന്ന് അതേ arguments-ഉം അതേ
`operation_key`ഉം ഉൾപ്പെടുത്തി, പുതിയ JSON-RPC ID-യിൽ അതേ request വീണ്ടും അയയ്ക്കുന്നു. booking store caller
ഉം operation key-യും ഉപയോഗിച്ച് തിരിച്ചറിയുന്നതിനാൽ, വീണ്ടും booking ചെയ്യാതെ ആദ്യ booking തന്നെ `replayed: true`
ഉപയോഗിച്ച് തിരികെ നൽകുന്നു. പുതിയ key ഉപയോഗിച്ചാൽ രണ്ട് booking ഉണ്ടാകുമെന്ന് പൊരുത്തപ്പെടുന്ന ഒരു test കാണിക്കുന്നു; വ്യത്യസ്ത arguments-നൊപ്പം അതേ key വീണ്ടും ഉപയോഗിച്ചാൽ പരാജയപ്പെടുമെന്ന് മറ്റൊന്നും കാണിക്കുന്നു.
രണ്ടുതവണ booking ചെയ്യുമെന്നും, വ്യത്യസ്ത arguments-നൊപ്പം key വീണ്ടും ഉപയോഗിക്കുന്നത് പരാജയപ്പെടുമെന്നും മറ്റൊരു test കാണിക്കുന്നു.

> [!TIP]
> ആദ്യ ശ്രമത്തിന് മുമ്പ്, ഓരോ ഉപയോക്തൃ ഉദ്ദേശ്യത്തിനും operation key ഒരിക്കൽ സൃഷ്ടിച്ച്
> ആ ഉദ്ദേശ്യവുമായി ബന്ധപ്പെട്ട എല്ലാ retry-കളിലും അതേ key വീണ്ടും ഉപയോഗിക്കുക.

## നിയമാനുസൃത ആവശ്യകതകളും lab രീതിയും

| നിയമം | നില | ഉറവിടം | Lab-ലെ തെളിവ് |
| --- | --- | --- | --- |
| ഓരോ request-ലും `Mcp-Method` അയയ്ക്കുക; കൂടാതെ `Mcp-Name` ൽ `tools/call`, `resources/read`യും അയയ്ക്കുക `prompts/get` | നിർബന്ധം | [സാധാരണ request headers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Routing tests |
| routing header ഇല്ലാതെയോ പൊരുത്തമില്ലാതെയോ വന്നാൽ 400 നൽകി നിരസിക്കുക; കൂടാതെ `-32020` | നിർബന്ധമാണ് | [Server validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Routing tests |
| mirror ചെയ്ത headers ആശ്രയിക്കുന്ന ഇടനില ഘടകം, ഇല്ലാത്തതോ പഴയതോ ആയ version നിരസിക്കുന്നു | ഉചിതമാണ് | [Server validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Version tests |
| Servers parameters-ൽ annotations ചേർക്കാം; clients അവ mirror ചെയ്യുകയും അസാധുവായ annotations ഉള്ള tools ഒഴിവാക്കുകയും ചെയ്യുന്നു | അനുവദനീയമാണ് / നിർബന്ധമാണ് | [Tool parameters-ൽ നിന്നുള്ള custom headers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` tests |
| രഹസ്യസ്വഭാവമുള്ള parameters-ന് annotations നൽകരുത് | ചെയ്യരുത് | [Tools: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` മാത്രമാണ് annotation നൽകിയ മൂല്യം |
| header മൂല്യങ്ങൾ body-യുമായി സാധൂകരിക്കുക; തിരിച്ചറിയാത്ത `Mcp-Param-*` headers കൈമാറുക | നിർബന്ധമാണ് | [Custom headers-നുള്ള server പെരുമാറ്റം](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` tests |
| header സാധൂകരിക്കുകയും അസാധുവാണെങ്കിൽ 403 നൽകി നിരസിക്കുകയും ചെയ്യുക `Origin` നിർബന്ധമാണ് | Security and endpoint | [Origin test](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Token audience സാധൂകരിക്കുക; token അസാധുവോ കാലാവധി കഴിഞ്ഞതോ ആണെങ്കിൽ 401 നൽകുക |
| നിർബന്ധമാണ് | Token handling | [Authentication tests](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | client-ന്റെ token upstream API-യിലേക്ക് കൈമാറരുത് |
| അരുത് | Security considerations | [Provider credential test](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | 403 നൽകുക; |
| ഉം `insufficient_scope`, `scope`ഉം ചേർത്ത് ആവശ്യമായ എല്ലാ scopes-ഉം ഒരൊറ്റ challenge-ൽ പട്ടികപ്പെടുത്തുക `resource_metadata`ചെയ്യുന്നത് ഉചിതമാണ് | Runtime insufficient scope errors | [Scope tests](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | scope hierarchy-കൾ കണക്കിലെടുക്കുക |
| നിർബന്ധമാണ് | Step-up authorization flow | [test](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` scopes-ന്റെ union ആവശ്യപ്പെടുക, പരമാവധി കുറച്ച് തവണ മാത്രം retry ചെയ്യുക, ശ്രമങ്ങൾ രേഖപ്പെടുത്തുക |
| ചെയ്യുന്നത് ഉചിതമാണ് | Step-up authorization flow | [Step-up tests](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | ഉണ്ടെങ്കിൽ |
| code redeem ചെയ്യുന്നതിന് മുമ്പ് സാധൂകരിക്കുക `iss` നിർബന്ധമാണ് | Authorization response validation | [SEP-2468](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (RFC 9207 tests) | ഉണ്ടെങ്കിൽ, |
| യും `traceparent`, `tracestate`യും W3C formats അനുസരിച്ചിരിക്കണം `baggage` നിർബന്ധമാണ് | SEP-414 | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (Trace tests) | തകരാറായ stream-ൽ നിന്നുള്ള request-ന് പുതിയ request ID നൽകി വീണ്ടും അയയ്ക്കുക |
| നിർബന്ധമാണ് | Changelog item 9 | [SEP-2575](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (Dropped-response tests) | അറിയാത്ത tools നിരസിക്കുക, കൈമാറുന്ന headers-ന് allowlist ഉപയോഗിക്കുക, baggage ഫിൽട്ടർ ചെയ്യുക, operation key ഉപയോഗിക്കുക |
| രീതി | ഈ lab | എല്ലാ test ഗ്രൂപ്പുകളും | Azure API Management-ലേക്ക് പരിശോധനകൾ മാപ്പ് ചെയ്യുക |

## ഐച്ഛികം (അതേ പരിശോധനകൾ Azure API Management policy രൂപത്തിൽ)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) രൂപരേഖയാക്കുന്നു; ഇതിന്റെ അടിസ്ഥാനത്തിൽ
APIM അതിർത്തി ക്രമീകരിക്കുക
[ഇത് ഉപയോഗിക്കുന്നത്](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
authentication-നായി; body parse ചെയ്യുന്നത് `validate-jwt` ഉപയോഗിച്ചും, താരതമ്യം ചെയ്യുന്നത്
`preserveContent: true`ഉം `Mcp-Method`, `Mcp-Name`body-യുമായുമാണ്; സാധൂകരിച്ച token-ൽ നിന്നുള്ള scopes പരിശോധിക്കുകയും
`Mcp-Param-Region` ഉപയോഗിച്ച് request കൈമാറുകയും ചെയ്യുന്നു.
പരീക്ഷിക്കാത്ത ഐച്ഛിക ഘടകമാണ്. ഇത് deploy ചെയ്യുകയോ പ്രവർത്തിപ്പിക്കുകയോ ചെയ്തിട്ടില്ല. ആശ്രയിക്കുന്നതിന് മുമ്പ് `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` ഇത്
> production അല്ലാത്ത API Management instance-ൽ പരീക്ഷിക്കുക. Python, TypeScript tests ആണ്
> reference പെരുമാറ്റം.

## നിങ്ങൾ ശ്രദ്ധിക്കുന്ന SDK വ്യത്യാസങ്ങൾ

- **അസാധുവായ annotations:** Python, `InvalidSignature` രജിസ്റ്റർ ചെയ്യുമ്പോൾ പിശക് ഉയർത്തുന്നു
  ആ tool
  TypeScript പരിശോധന gateway-യുടെ സ്വന്തം annotation scanner പരിശോധിക്കുന്നു.
- **Routing പരിശോധനകൾ:** Python-ന്റെ `classify_inbound_request()` പരിശോധിക്കുന്നു `Mcp-Name`.
  TypeScript SDK സാന്നിധ്യവും പേരും പരിശോധിക്കുന്ന കാര്യങ്ങൾ ആന്തരികമായി സൂക്ഷിക്കുന്നതിനാൽ,
  `src/gateway.ts` അവ സ്വയം നിർവഹിക്കുന്നു.
- **Token ഇല്ലാത്തപ്പോഴുള്ള challenge:** token ഇല്ലാതിരിക്കുമ്പോൾ lab-ലെ രണ്ട് gateway-കളും error code അയയ്ക്കുന്നില്ല; RFC 6750 വിഭാഗം 3.1 അതാണ് ശുപാർശ ചെയ്യുന്നത്. TypeScript SDK-യുടെ
  സ്വന്തം
  ചേർക്കുന്നു `requireBearerAuth` Topology `invalid_token`.
- **Python gateway, server, provider എന്നിവയെ മൂന്ന്:** loopback listeners ആയി പ്രവർത്തിപ്പിക്കുന്നു. TypeScript loopback-ൽ gateway മാത്രം പ്രവർത്തിപ്പിക്കുകയും
  server-നെയും provider-നെയും process-നുള്ളിൽ വിളിക്കുകയും ചെയ്യുന്നു.
  പെരുമാറ്റം പരിശോധിക്കുക

## Python-ൽ

ൽ 44 tests ഉണ്ട്; TypeScript-ൽ `test_gateway.py`ൽ 27 tests ഉണ്ട്. ഇവ offline ആണ്; താൽക്കാലിക loopback ports ഉപയോഗിക്കുന്നു.
`test/gateway.test.ts`മാനദണ്ഡം

| Python test | TypeScript test | സാധുവായ request-ൽ |
| --- | --- | --- |
| ഇല്ലെങ്കിലും `Mcp-Name` വിജയിക്കുന്നു | `test_tools_list_without_mcp_name_passes` | “Mcp-Name ഇല്ലാത്ത/tools list വിജയിക്കുന്നു” |
| `Mcp-Name` URI ആണ് `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Port ചെയ്തിട്ടില്ല |
| ഇല്ലാത്തതോ പൊരുത്തമില്ലാത്തതോ ആയ `Mcp-Method` 400 നൽകുന്നു; കൂടാതെ `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | “Mcp-Method ഇല്ലാത്തത് 400-ഉം -32020-ഉം നൽകി നിരസിക്കുന്നു”, “body-യോട് പൊരുത്തപ്പെടാത്ത Mcp-Method നിരസിക്കുന്നു” |
| ഇല്ലാത്തതോ പൊരുത്തമില്ലാത്തതോ ആയ `Mcp-Name` നിരസിക്കുകയും കൈമാറാതിരിക്കുകയും ചെയ്യുന്നു | `test_missing_mcp_name_on_tools_call_rejected` | “body-യോട് പൊരുത്തപ്പെടാത്ത Mcp-Name നിരസിക്കുകയും കൈമാറാതിരിക്കുകയും ചെയ്യുന്നു”, “Mcp-Name ഇല്ലാത്ത tools/call നിരസിക്കുകയും കൈമാറാതിരിക്കുകയും ചെയ്യുന്നു” |
| Protocol version പരിശോധിക്കുന്നു | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | “protocol version ഇല്ലാത്തത് -32020 ആകുന്നു; പഴയത് -32022 ആകുന്നു” |
| ആവർത്തിച്ച headers, `Origin`എന്നിവയും GET-ഉം നിരസിക്കുന്നു | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | “ആവർത്തിച്ച routing header നിരസിക്കുന്നു” |
| സാധുവായ `Mcp-Param-Region` annotation mirror ചെയ്ത് സാധൂകരിക്കുന്നു | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | “പട്ടികപ്പെടുത്തിയ schema-യിൽ x-mcp-header ഉണ്ട്; SDK client അതിനെ mirror ചെയ്യുന്നു” |
| അസാധുവായ annotation നിരസിക്കുന്നു | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | “സാധുവും അസാധുവുമായ x-mcp-header annotations” |
| ഒരു header-ും/body-യും പൊരുത്തപ്പെടാത്തതോ ഇല്ലാത്തതോ ആയ `Mcp-Param` header നിരസിക്കുന്നു | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | “body-യോട് പൊരുത്തപ്പെടാത്ത Region header നിരസിക്കുകയും കൈമാറാതിരിക്കുകയും ചെയ്യുന്നു”, “Region header ഇല്ലാത്തത് നിരസിക്കുന്നു” |
| തിരിച്ചറിയാത്ത `Mcp-Param` header കൈമാറുന്നു; എന്നാൽ ഒന്നും അനുവദിക്കുന്നില്ല | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Port ചെയ്തിട്ടില്ല |
| Authentication: token, issuer, audience, കാലാവധി, signature എന്നിവ ഇല്ലാത്തത് | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | “token ഇല്ലാത്തത് resource metadata സഹിതം 401 നൽകുന്നു; error code ഇല്ല”, “എല്ലാ scopes-ഉം ഉണ്ടായാലും തെറ്റായ issuer-ൽ നിന്നുള്ള token 401 നൽകുന്നു”, “മറ്റൊരു resource-നുള്ള token 401 നൽകുന്നു”, “കാലാവധി കഴിഞ്ഞ token 401 നൽകുന്നു” |
| Authorization: scopes, issuer-ൽ നിന്ന് വേർതിരിച്ച് സൂക്ഷിക്കുന്നത് | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | “scope ഇല്ലാത്തത് 403 നൽകുന്നു insufficient_scope അഭ്യർത്ഥിക്കേണ്ട scope സഹിതം” |
| മുന്നോട്ടയച്ച headers-ഉം `clientInfo` അധികാരം നൽകുന്നില്ല | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | “മുന്നോട്ടയച്ച headers അധികാരം നൽകുന്നില്ല: headers ഒരു അനുവദനീയ tool സൂചിപ്പിക്കുമ്പോൾ body മറ്റൊന്ന് സൂചിപ്പിക്കുന്നു”, “identity വരുന്നത് token-ൽ നിന്നാണ്; clientInfo-യിൽ നിന്നോ header-ൽ നിന്നോ അല്ല” |
| server വീണ്ടും scopes പരിശോധിക്കുന്നു | `test_server_rechecks_scope_when_gateway_bypassed` | “gateway മറികടക്കുമ്പോൾ server scopes വീണ്ടും പരിശോധിക്കുന്നു” |
| Step-up: challenge, consent, union, ഒരു retry | `test_step_up_challenge_consent_union_and_single_retry` | “challenge, consent, scopes-ന്റെ union, ഒരു retry” |
| Step-up നിരസിച്ചാലും നിലവിലുള്ള access നിലനിർത്തുകയും loop ചെയ്യാതിരിക്കുകയും ചെയ്യുന്നു | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | “നിരസിക്കൽ നിലവിലുള്ള access നിലനിർത്തുകയും loop ചെയ്യാതിരിക്കുകയും ചെയ്യുന്നു” |
| Step-up retry-കൾക്ക് പരിധിയുണ്ട് | `test_step_up_bounded_when_issuer_grants_subset` | “issuer ചില scopes മാത്രം അനുവദിക്കുമ്പോൾ retry-കൾക്ക് പരിധിയുണ്ട്” |
| RFC 9207 `iss` code exchange-ന് മുമ്പ് പരിശോധിക്കുന്നു | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | “RFC 9207: തെറ്റായതോ ഇല്ലാത്തതോ ആയ iss, token exchange-ന് മുമ്പ് പ്രക്രിയ നിർത്തുന്നു” |
| അതേ trace ID-യും provider-ലേക്കുള്ള ശരിയായ parent links-ഉം | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | “അതേ trace ID, പുതിയ span ID-കൾ, tracestate നിലനിർത്തി, സംവേദനക്ഷമമായ baggage ഒഴിവാക്കി” |
| `tracestate` നിലനിർത്തി, സംവേദനക്ഷമമായ baggage ഒഴിവാക്കി, user token കൈമാറിയില്ല | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | “അതേ trace ID, പുതിയ span ID-കൾ, tracestate നിലനിർത്തി, സംവേദനക്ഷമമായ baggage ഒഴിവാക്കി” |
| malformed `traceparent` പുതിയ trace ആരംഭിക്കുന്നു | `test_malformed_traceparent_starts_new_trace_not_rejected` | “malformed traceparent call പരാജയപ്പെടുത്താതെ പുതിയ trace ആരംഭിക്കുന്നു” |
| നഷ്ടപ്പെട്ട പ്രതികരണം: പുതിയ ID, അതേ key, ഒരു side effect, `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | “പുതിയ request ID, അതേ operation key, ഒരു booking” |
| വീണ്ടും ശ്രമിക്കാൻ ഒന്നും ശേഷിക്കാത്തപ്പോൾ പരാജയപ്പെട്ട പ്രതികരണം ഉയർത്തുന്നു `ResponseLost` | `test_fresh_key_retry_would_double_book` | "വീണ്ടും ശ്രമങ്ങൾ തീരുമ്പോൾ നഷ്ടപ്പെട്ട പ്രതികരണം ResponseLost ആയി പുറത്തുവരുന്നു" |
| പുതിയ കീ ഉപയോഗിച്ച് രണ്ടുതവണ ബുക്ക് ചെയ്യപ്പെടും; പുതിയ ആർഗ്യുമെന്റുകളോടെ വീണ്ടും ഉപയോഗിക്കുന്ന കീ പരാജയപ്പെടും | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | പോർട്ട് ചെയ്തിട്ടില്ല |
| രേഖപ്പെടുത്തിയ ഡെമോ ഔട്ട്‌പുട്ട് പൊരുത്തപ്പെടുന്നു | `test_documented_demo_output` | ബാധകമല്ല |

## ഈ ലാബ് ഉൾക്കൊള്ളാത്ത കാര്യങ്ങൾ

- യഥാർത്ഥ ഐഡന്റിറ്റി പ്രൊവൈഡർ, ബ്രൗസർ റീഡയറക്ടുകൾ, PKCE, ഓതറൈസേഷൻ സെർവർ
  ഡിസ്കവറി, ക്ലയന്റ് രജിസ്ട്രേഷൻ, റിഫ്രഷ് ടോക്കണുകൾ എന്നിവ.
- ഒരു OpenTelemetry SDK-യും എക്സ്പോർട്ടറും. പരിശോധനകൾ
  അവ പരിശോധിക്കാനായി ലാബ് സ്പാനുകൾ മെമ്മറിയിൽ രേഖപ്പെടുത്തുന്നു.
- ഗേറ്റ്‌വേയിലെ പ്രതികരണ കാഷിംഗ്. ഓരോ ഫലത്തിന്റെയും `cacheScope` ഒരു
  പങ്കിട്ട ഇടനിലക്കാരൻ അത് കാഷ് ചെയ്യുന്നതിന് മുമ്പ്.
- Tasks എക്സ്റ്റൻഷൻ, നിരക്ക് പരിമിതപ്പെടുത്തൽ, പ്രൊഡക്ഷൻ കീ മാനേജ്മെന്റ്.

## ഉറവിടത്തിന്റെ തെളിവുകൾ

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, കൂടാതെ
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (അസാധുവായ ഒന്നിനെ നിരസിക്കുന്നു `x-mcp-header` രജിസ്ട്രേഷൻ സമയത്ത്) കൂടാതെ
  `src/mcp/client/auth/utils.py` (`union_scopes` കൂടാതെ
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) കൂടാതെ
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- ലാബിലെ മാതൃകകൾ പിന്തുടരുന്നത് `02-Security/samples/cimd-dcr-auth` ഈ
  ശേഖരത്തിലുള്ളതാണ്; അതിൽ മാറ്റം വരുത്താതെ.
- [സ്ട്രീമബിൾ HTTP ട്രാൻസ്‌പോർട്ട്](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [ഓതറൈസേഷൻ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  കൂടാതെ [2026-07-28-ലെ മാറ്റങ്ങളുടെ രേഖ](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), കൂടാതെ
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

തിരികെ പോകുക [വിപുലമായ വിഷയങ്ങൾ എന്ന പാഠങ്ങളിലേക്ക്](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->