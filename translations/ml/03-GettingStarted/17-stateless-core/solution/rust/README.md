# Rust-ലെ സ്റ്റേറ്റ്ലെസ് കോർ

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

കണ്ടെത്തൽ, ഓരോ കോളിനുമുള്ള മെറ്റാഡാറ്റ, വ്യക്തമായ ഹാൻഡിലുകൾ, കൂടാതെ റെപ്ലിക്കകൾക്കിടയിലെ
ഔദ്യോഗിക Rust SDK ഉപയോഗിച്ചുള്ള ഓഥറൈസേഷൻ (`rmcp`). പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ്
[പാഠവും പ്രാദേശികമായി മാത്രം ഉപയോഗിക്കേണ്ട ഐഡന്റിറ്റി മുന്നറിയിപ്പും](../../README.md) HTTP
മോഡ്. ഈ പോർട്ടിൽ Python,
TypeScript, C# പരിഹാരങ്ങളിലേതുപോലെ തന്നെ ടൂളുകളും വയർ പെരുമാറ്റവും ടെസ്റ്റുകളും ഉണ്ട്.

## മുൻവ്യവസ്ഥകളും സജ്ജീകരണവും

Rust 1.100.1 ഉപയോഗിക്കുക (edition 2024, `rust-version = "1.100"`). ക്രേറ്റ് പിൻ ചെയ്തിരിക്കുന്നത്
`rmcp = "=3.12.1"`; `Cargo.lock` കമ്മിറ്റ് ചെയ്തിരിക്കുന്നു, അതിനാൽ എല്ലായ്പ്പോഴും നൽകുക `--locked`.
ഈ ഡയറക്ടറിയിൽ:

```powershell
cargo build --locked
```

ക്ലയന്റ് പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ് ബിൽഡ് ചെയ്യുക: ഇത് അടുത്തുള്ള `server` ബൈനറി
അതേ `target` ഫോൾഡറിൽനിന്ന് പ്രവർത്തിപ്പിക്കുന്നു. Python 3.13.17-ഉം `mcp==2.3.0` ഇതിന് മാത്രമാണ് ആവശ്യം
ഇതിലെ പങ്കിട്ട പ്രോട്ടോക്കോൾ ടെസ്റ്റുകൾക്ക് [സ്ഥിരീകരിക്കുക](#verify).

## പ്രവർത്തിപ്പിക്കുക

```powershell
cargo run --locked --quiet --bin client
```

പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ട്:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

HTTP-യ്ക്കായി ഈ സെർവർ പ്രവർത്തിച്ചുകൊണ്ടിരിക്കട്ടെ. ഇത് പ്രിന്റ് ചെയ്യുന്നത്
`{"url":"http://127.0.0.1:8017/mcp"}`; നൽകുക `--port 0` താൽക്കാലിക പോർട്ടിനായി.

```powershell
cargo run --locked --quiet --bin server -- --http
```

മറ്റൊരു ടെർമിനലിൽ:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

ഇതേ വരികളാണ് പ്രതീക്ഷിക്കേണ്ടത്, പക്ഷേ `Created on A; continued on B` (ക്രമം
മറിച്ചായിരിക്കാം). Ctrl+C ഉപയോഗിച്ച് സെർവർ നിർത്തുക.

## സ്ഥിരീകരിക്കുക

ഇവ ഈ ഫോൾഡറിൽനിന്ന് പ്രവർത്തിപ്പിക്കുക `cargo build --locked`ന് ശേഷം. macOS-ലോ Linux-ലോ,
ഉപയോഗിക്കുക `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

പ്രതീക്ഷിക്കുക `4 passed` (യൂണിറ്റ്) കൂടാതെ `2 passed` (`tests/wire.rs`) Cargo-യിൽനിന്ന്, വിജയിച്ച അഞ്ച്
പ്രോട്ടോക്കോൾ ടെസ്റ്റുകളും വിജയിച്ച ഒരു ട്രാൻസ്ക്രിപ്റ്റ് ടെസ്റ്റും (വയർ ഘട്ടങ്ങളും), കൂടാതെ
ടൂളുകളും ലിസ്റ്റ് ചെയ്തിട്ടുണ്ട്. ഇതിലെ `tools/call` ഫലത്തിൽ `basket_id` യും
`"replica": "stdio"`.

ബിൽഡ് ചെയ്ത ബൈനറിയിലേക്കാണ് Python ഹാർണസുകളെ ചൂണ്ടിക്കാണിക്കേണ്ടത്, `cargo run`ലേക്ക് അല്ല. ഓരോ ഹാർണസും
ഓരോ മറുപടിക്കും 15 സെക്കൻഡ് കാത്തിരിക്കും; തണുത്ത `cargo run` കമ്പൈലും ആ സമയപരിധിയിൽ ഉൾപ്പെടും
ആ കാത്തിരിപ്പിൽ.

## ഇവിടെ rmcp ചെയ്യുന്നതും ചെയ്യാത്തതും

ഈ സാമ്പിളിൽ അധിക കോഡൊന്നുമില്ലാതെ rmcp 3.12.1 നൽകുന്നത്:

- `server/discover` യും ഓരോ അഭ്യർത്ഥനയ്ക്കുമുള്ള `_meta` പരിശോധനകളും. പിന്തുണയ്ക്കാത്ത പതിപ്പിന്
  മറുപടിയായി ലഭിക്കുന്നത് `-32022`; മെറ്റാഡാറ്റ ഇല്ലെങ്കിൽ ലഭിക്കുന്നത് `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, കാഷെ-സൂചന ഫീൽഡുകൾ, കൂടാതെ `Mcp-Method`/`Mcp-Name`
  ഹെഡർ സാധൂകരണം (`-32020`).
- ക്ലയന്റ് ജീവിതചക്രം, ഓരോ അഭ്യർത്ഥനയ്ക്കുമുള്ള മെറ്റാഡാറ്റ, MRTR റൗണ്ടുകൾ
  `RunningService::call_tool`ൽ, കൂടാതെ സാധാരണ HTTP ഹെഡറുകൾ.
- ലൂപ്പ്ബാക്ക് `Host` യും `Origin` പരിശോധനകളും; `localhost` യും `127.0.0.1` ഒറിജിനുകളുമുള്ളവ മാത്രം
  HTTP ഉപയോഗിച്ച് അംഗീകരിക്കുന്നു.

ഈ സാമ്പിൾ നടപ്പിലാക്കുന്നത്:

- **ടൂൾ ക്രമം.** `ToolRouter::list_all()` പേരനുസരിച്ച് ടൂളുകളെ ക്രമീകരിക്കുന്നു
  (`handler/server/router/tool.rs`), അതിനാൽ `list_tools` കൈകൊണ്ട് എഴുതിയിരിക്കുന്നത്
  `create_basket` ന് മുമ്പായി `add_document`. ഇത് സജ്ജമാക്കുന്നത് `ttlMs: 0` യും
  `cacheScope: "private"`.
- **മനഃപൂർവമായ `1900-01-01` പരിശോധന.** STDIO വഴി, ഒരു അഭ്യർത്ഥനയ്ക്കായി ക്ലയന്റ് ഇത് അസാധുവാക്കുന്നു
  `_meta` എന്നതിനു പകരം `PeerRequestOptions::with_meta`. HTTP വഴി ഇത്
  ഒരു അസംസ്കൃത POST അയയ്ക്കുന്നു: SDK ട്രാൻസ്പോർട്ട് ചേർക്കുന്നത് `Mcp-Method` മാത്രമാണ്
  2026-07-28-നോ അതിനുശേഷമോ (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **ഐഡന്റിറ്റി, റെപ്ലിക്കകൾ, ഗേറ്റ്‌വേ.** axum മിഡിൽവെയർ നടപ്പിലാക്കുന്നത്
  പഠനത്തിനുള്ള ടോക്കണുകളാണ്; ലൂപ്പ്ബാക്ക് Origins മാത്രം ഇത് സ്വീകരിക്കുന്നു. HTTP അഭ്യർത്ഥന
  `Parts` അഭ്യർത്ഥന കോൺടെക്സ്റ്റിലേക്ക് rmcp പകർത്തുന്നു; അതിലൂടെയാണ് ഹാൻഡ്ലർ അഭ്യർത്ഥിച്ചയാളെ വായിക്കുന്നത്.
  രണ്ട് റെപ്ലിക്കകളും റൗണ്ട്-റോബിൻ ഗേറ്റ്‌വേയും rmcp-യുടേതല്ല, axum-ന്റേതാണ്.
- **ഹാൻഡിലുകൾ.** സ്റ്റോറും, 24-ബൈറ്റ് റാൻഡം ഹാൻഡിലുകളും, അഞ്ച് മിനിറ്റ് കാലാവധിയും,
  100 ബാസ്കറ്റുകളുടെ പരിധിയും ഉള്ളത് `Store`ലാണ്; ഇവ പങ്കിടുന്നത് ഒരു `Arc`.

ഈ സാമ്പിൾ റിസോഴ്‌സുകൾ പുറത്തുകൊടുക്കുന്നില്ല; അതിനാൽ ഇത് പരിശോധിക്കുന്നില്ല `resources/read`
മറുപടിയായി ലഭിക്കുന്നത് `-32602` റിസോഴ്‌സ് ഇല്ലാത്തപ്പോൾ. MRTR
`input_required` ഫലങ്ങളോ, `subscriptions/listen`യോ, Tasks എക്സ്റ്റൻഷനോ ഇത് പരീക്ഷിക്കുന്നില്ല. rmcp
ഇവയ്ക്കെല്ലാം തരങ്ങൾ നിർവചിച്ചിട്ടുണ്ടെങ്കിലും, ഈ പാഠം അവ പരിശോധിക്കുന്നില്ല.

### Windows GNU ടൂൾചെയിൻ കുറിപ്പുകൾ

ഞങ്ങൾ സാധൂകരിച്ചത് `x86_64-pc-windows-gnu`ഉപയോഗിച്ചാണ്; MSVC ടൂൾചെയിനിന്
Visual Studio Build Tools ആവശ്യമാണ്. GNU ടൂൾചെയിനിൽ:

- ഈ `windows-link` ഡിപെൻഡൻസിക്ക് ആവശ്യം `dlltool`ആണ്; അതിന് അസംബ്ലർ
  (`as.exe`) ആവശ്യമാണ്, അത് Rust GNU ടൂൾചെയിനിനൊപ്പം ലഭിക്കുന്നില്ല. ടൂൾചെയിനിലെ
  `dlltool` പ്രവർത്തിപ്പിക്കുന്നത് `as` ൽനിന്നല്ല, സ്വന്തം ഫോൾഡറിൽനിന്നാണ് `PATH`, അതിനാൽ MinGW-w64
  binutils `as.exe` (ഉം DLL-കളും അതിന്റെ അരികിലേക്ക് പകർത്തുക) ലേക്ക്.
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. വീണ്ടും പ്രവർത്തിപ്പിച്ചപ്പോൾ
  വച്ചത് `as.exe` മാത്രം `PATH` ൽ പരാജയപ്പെട്ടു `CreateProcess`.
- MinGW `dlltool` 260 അക്ഷരങ്ങളിലധികമുള്ള പാത്തുകളിൽ പരാജയപ്പെടുന്നു. ബിൽഡ്
  എന്ന് റിപ്പോർട്ട് ചെയ്താൽ `Can't open def file`, ഒരു ചെറുതായ `CARGO_TARGET_DIR`സജ്ജമാക്കുക, ഉദാഹരണത്തിന്
  `C:\t`. അപ്പോൾ ബൈനറികൾ `target\debug`.

ന് പകരം അവിടെയാണ് ഉണ്ടായിരിക്കുക. ഈ നടപടികൾ Windows GNU ടൂൾചെയിനിന് മാത്രമാണ് ബാധകം. Linux, macOS, MSVC
ബിൽഡുകൾ ഈ സാമ്പിളിനായി പ്രവർത്തിപ്പിച്ചിട്ടില്ല.

## മൈഗ്രേഷൻ വ്യത്യാസങ്ങൾ

2025-11-25 കാലഘട്ടത്തിലെ rmcp 2.x സെർവറിൽനിന്നും ക്ലയന്റിൽനിന്നും ഈ
2026-07-28 സാമ്പിളിലേക്കുള്ള മാറ്റങ്ങളാണിവ. 2026-07-28 പിന്തുണയുള്ള ആദ്യ റിലീസ് rmcp 3.0.0 ആയിരുന്നു.

- **ക്ലയന്റ് ആരംഭിക്കൽ.** rmcp 2.x-ൽ, `client_config.serve(transport)` പ്രവർത്തിപ്പിക്കുന്നു
  `initialize`, തുടർന്ന് `notifications/initialized`. ഈ ക്ലയന്റ് വിളിക്കുന്നത്
  `serve_with_lifecycle` ഉപയോഗിച്ചാണ്
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  ഇത് അയയ്ക്കുന്നത് `server/discover` ആണ്; സെർവർ ലിസ്റ്റ് ചെയ്യുന്ന മുൻഗണനയുള്ള ആദ്യ പതിപ്പ് തിരഞ്ഞെടുക്കുന്നു.
  സെർവർ ലിസ്റ്റ് ചെയ്യുന്നു.
- **ഹാൻഡ്‌ഷേക്ക്.** 2025-11-25 സെഷൻ ഒരിക്കൽ ചർച്ച ചെയ്ത് നിശ്ചയിക്കുന്നു. 2026-07-28-ൽ
  ഹാൻഡ്‌ഷേക്ക് ഇല്ല. ഈ സെർവർ 2026-07-28 മാത്രം ലിസ്റ്റ് ചെയ്യുന്നതിനാൽ, rmcp പഴയ
  `initialize` നെ `-32022`.
- **അഭ്യർത്ഥന മെറ്റാഡാറ്റ.** 2025-11-25-ൽ സെഷൻ പതിപ്പും
  ശേഷികളും വഹിക്കുന്നു. ഇപ്പോൾ ഓരോ അഭ്യർത്ഥനയും വഹിക്കുന്നത് `_meta` പ്രോട്ടോക്കോൾ പതിപ്പിനൊപ്പം,
  ക്ലയന്റ് വിവരവും ക്ലയന്റ് ശേഷികളും. പിന്തുണയ്ക്കാത്ത
  പതിപ്പോ (`-32022`) ആവശ്യമായ ഫീൽഡുകൾ ഇല്ലാത്തതോ സെർവർ നിരസിക്കുന്നു (`-32602`).
- **HTTP.** 2025-11-25 സെർവറുകൾ ഉപയോഗിക്കുന്നത് `Mcp-Session-Id`ആണ്; കൂടാതെ GET സ്ട്രീമും
  `with_stateful_mode`ഉം. ഈ സെർവർ സെഷൻ ഹെഡർ അയയ്ക്കുന്നില്ല. ഇത് ഉപയോഗിക്കുന്നത്
  `with_legacy_session_mode(false)` (എന്നതിൽനിന്ന് പുനർനാമകരണം ചെയ്ത `with_stateful_mode`) ഉം
  `with_stateless_protocol_metadata_required(true)`.
- **സെർവർ അവസ്ഥ.** ഹാൻഡ്ലറിന്റെ അവസ്ഥ മുമ്പ് ഒരു സെഷൻ നിലനിൽക്കുന്നതുവരെ തുടരുമായിരുന്നു. HTTP-യിൽ rmcp
  ഇപ്പോൾ ഓരോ അഭ്യർത്ഥനയ്ക്കും പുതിയ ഹാൻഡ്ലർ സൃഷ്ടിക്കുന്നു; അതിനാൽ ബാസ്കറ്റ് സ്റ്റോർ അതിന് പുറത്താണ്
  .
- **ടൂൾ ഫലങ്ങൾ.** `call_tool` മുമ്പ് മടക്കിനൽകിയിരുന്നത് `CallToolResult`ആണ്. ഇപ്പോൾ അത്
  MRTR മനസ്സിലാക്കുന്ന `CallToolResponse`; `.into()` ആണ് മടക്കിനൽകുന്നത്
  `CallToolResult`.
- **പതിപ്പ് നയം.** പതിപ്പ് മുമ്പ് പരോക്ഷമായിരുന്നു. ഇപ്പോൾ
  `supported_protocol_versions()` ഉം `get_info().with_protocol_version(...)`
  2026-07-28 ആണെന്ന് വ്യക്തമാക്കുന്നു. ക്ലയന്റ് ഉപയോഗിക്കുന്നത് `Discover`ആണ്, `Auto`അല്ല; അതിനാൽ പഴയൊരു പിയർ
  നിശ്ശബ്ദമായി താഴ്ന്ന പതിപ്പിലേക്ക് മാറുകയല്ല, പിശകാണ്.

എങ്ങനെ `Discover` ഉം `Auto` ഒരു പ്രോട്ടോക്കോൾ തിരഞ്ഞെടുക്കുന്നു എന്നറിയാൻ കാണുക
[Rust മൈഗ്രേഷൻ കാർഡ്](../../../20-migrate-legacy-peer/cards/rust.md).
മോഡുകൾ സ്വയം താരതമ്യം ചെയ്യാൻ, ഒരു പിയറിനെതിരെ `lifecycle` ഉദാഹരണം പ്രവർത്തിപ്പിക്കുക:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

പ്രതീക്ഷിക്കുക `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`.
മോഡുകൾ `initialize`, `discover`, `auto`ആണ്; കൂടാതെ `auto-pinned`ഉം. ഒരു HTTP
പിയറിനായി നൽകുക `http <url>` കമാൻഡിന് പകരം.

ഉറവിടങ്ങൾ:

- [rmcp-v3.0.0 റിലീസ് കുറിപ്പുകൾ](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  കൂടാതെ [RMCP 3.0 മൈഗ്രേഷൻ ഗൈഡ്](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 റിലീസ്](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  അതിന്റെ [ചേഞ്ച്‌ലോഗും](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- സ്പെസിഫിക്കേഷൻ [ചേഞ്ച്‌ലോഗ്](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [ജീവിതചക്രവും](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  കൂടാതെ [Streamable HTTP ട്രാൻസ്പോർട്ട്](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->