# ജാവയിലെ URL-mode elicitation ക്ലയന്റ്

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ഇത് `url_client.py`എന്നത്, ഈ പാഠത്തിലെ
[URL-mode ലാബിന്റെ](../../README.md#run-the-url-mode-lab)ക്ലയന്റിന്റെ ജാവ പോർട്ടാണ്. ഇത് ഔദ്യോഗിക SDK-യുടെ ആധുനിക
API (`io.modelcontextprotocol.modern`) മാത്രം ഉപയോഗിക്കുകയും ഔദ്യോഗികമായ
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ഉപയോഗിച്ച് Python `url_server.py`സെർവറുമായി ആശയവിനിമയം നടത്തുകയും ചെയ്യുന്നു. ഈ ലാബിനായി ജാവ സെർവർ ഇല്ല.

ക്ലയന്റ് സെർവറിന്റെ പേര്, പൂർണ്ണ URL, ലക്ഷ്യ ഹോസ്റ്റ് എന്നിവ കാണിച്ചശേഷം
എന്തെങ്കിലും തുറക്കുന്നതിന് മുമ്പ് അനുമതി ചോദിക്കുന്നു. അത് ഒരിക്കലും URL-ലേക്ക് നേരിട്ട് അഭ്യർത്ഥന അയയ്ക്കില്ല; പകരം
യഥാർത്ഥ `tools/call`.

## മുൻവ്യവസ്ഥകൾ

- Temurin JDK 25 (25.0.5.1+2 ഉപയോഗിച്ച് പരിശോധിച്ചു) കൂടാതെ Maven 3.9.x.
- ഇവിടെയുള്ള [Python പരിഹാരം](../python/README.md) പരിതസ്ഥിതി പ്രവർത്തിപ്പിക്കുന്നു
  `url_server.py` പാരിറ്റി പരിശോധനയും.

## ബിൽഡ് ചെയ്യലും പരിശോധനയും

ഇതിൽ `solution/java`:

```powershell
mvn -B -ntp verify
```

പ്രതീക്ഷിക്കുന്നത് `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` കൂടാതെ
`BUILD SUCCESS`ആണ്. ബിൽഡ് എഴുതുന്നത് `target/url-client.jar`.

## പ്രവർത്തിപ്പിക്കൽ

STDIO വഴി, ക്ലയന്റ് ആരംഭിക്കുന്നത് `../python/url_server.py` ഉപയോഗിച്ചാണ് `python` ൽ നിന്ന്
നിങ്ങളുടെ `PATH`ൽ. Python പരിതസ്ഥിതി സജീവമാക്കി, തുടർന്ന് `solution/java`:

```powershell
java -jar target/url-client.jar
```

കൂട്ടിച്ചേർക്കുക `--python <path>` മറ്റൊരു ഇന്റർപ്രിറ്റർ ഉപയോഗിക്കാൻ, `--no-browser` URL അച്ചടിക്കാൻ
ബ്രൗസർ തുറക്കുന്നതിനുപകരം, അല്ലെങ്കിൽ `--city` നഗരം മാറ്റാൻ.

ടൈപ്പ് ചെയ്യുക `open`ആണ്. നിങ്ങളുടെ സ്ഥിരസ്ഥിതി ബ്രൗസർ പേജ് തുറക്കും. ഇതുപോലെ സൈൻ ഇൻ ചെയ്യുക `local-process`,
പോലുള്ള സാങ്കൽപ്പിക കീ നൽകുക `demo-key-12345`എന്നിട്ട് **Connect**. തിരികെ
ടെർമിനലിലെത്തി Enter അമർത്തുക.

HTTP-ക്കായി, സെർവർ ആരംഭിക്കുക `solution/python` അതിന്റെ പരിതസ്ഥിതി സജീവമാക്കിയശേഷം:

```powershell
python -W error url_server.py --http
```

തുടർന്ന്, മറ്റൊരു ടെർമിനലിൽ `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

ക്ലയന്റ് അയയ്ക്കുന്നത് `Bearer local-alice`ആണ്; അതിനാൽ പേജിൽ ഇങ്ങനെ സൈൻ ഇൻ ചെയ്യുക `local-alice`.
ഈ പ്രവർത്തനത്തിൽ ഉപയോഗിച്ചത് `--no-browser`ആണ്; ബ്രൗസർ
ഘട്ടം പൂർത്തിയാകുന്നതിന് മുമ്പ് Enter ഒരിക്കൽ അമർത്തി. ഓരോ പ്രവർത്തനത്തിലും പോർട്ടും ലിങ്ക് ID-യും വ്യത്യസ്തമായിരിക്കും:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

സെർവർ പുനരാരംഭിച്ച് ക്ലയന്റ് വീണ്ടും പ്രവർത്തിപ്പിച്ച് ടൈപ്പ് ചെയ്യുക `decline` വ്യക്തമായ
വിജയിക്കാത്ത ഫലം കാണാൻ:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Python ക്ലയന്റുമായി പാരിറ്റി പരിശോധിക്കുക

Python പരിതസ്ഥിതി സജീവമാക്കി, `solution/java`ൽ, ബിൽഡിന് ശേഷം:

```powershell
python -W error parity_check.py
```

പ്രതീക്ഷിക്കുന്നത് `Ran 6 tests` കൂടാതെ `OK`ആണ്. ഓരോ സാഹചര്യവും പുതിയത് ആരംഭിക്കുന്നു `url_server.py`,
കാരണം സെർവർ കണക്റ്റ് ചെയ്ത കീ ഓർത്തുവയ്ക്കുന്നു. സ്ക്രിപ്റ്റ് ആളുടെ
ഉത്തരങ്ങൾ ടൈപ്പ് ചെയ്യുകയും ബ്രൗസറായി പ്രവർത്തിക്കുകയും ചെയ്യുന്നു: അത് പേജ് ലോഡ് ചെയ്തശേഷം, പേജിന്റെ സ്വന്തം
ഉപയോഗിച്ച് ഫോം സമർപ്പിക്കുന്നു `Origin`യാണ്. യഥാർത്ഥ ബ്രൗസറൊന്നും തുറക്കില്ല. പരിശോധനകൾ തെളിയിക്കുന്നത്:

- `test_http_open_connect_and_retry`: പോർട്ടുകളും ലിങ്ക് ID-കളും മറച്ചുകഴിഞ്ഞാൽ,
  ജാവയുടെയും Python-ന്റെയും ട്രാൻസ്ക്രിപ്റ്റുകൾ ഒരുപോലെയാണ്. രണ്ടിലും സമ്മതം, നേരത്തെയുള്ള
  വീണ്ടും ശ്രമിക്കൽ, ബ്രൗസർ ഘട്ടം, തുടർന്ന് `complete:`.
- `test_http_decline`: അവസാനിക്കുന്ന ട്രാൻസ്ക്രിപ്റ്റുകൾ ഒരുപോലെ `error: decline:`.
- `test_http_unrecognized_answer_cancels`: ട്രാൻസ്ക്രിപ്റ്റുകൾ ഒരുപോലെ; തിരിച്ചറിയാത്ത
  ഉത്തരം റദ്ദാക്കുകയും ബ്രൗസർ ഒരിക്കലും തുറക്കാതിരിക്കുകയും ചെയ്യുന്നു.
- `test_stdio_open_connect_and_retry`: STDIO വഴിയുള്ള ട്രാൻസ്ക്രിപ്റ്റുകൾ ഒരുപോലെ; അവയിൽ
  ഉള്ള `local-process` സൈൻ ഇൻ ഉൾപ്പെടുന്നു.
- `test_unknown_result_type_is_invalid_not_complete`: ഒരു പ്രോക്സി
  അവസാന `resultType` ആക്കി `mystery`മാറ്റുന്നു; Java ക്ലയന്റ് ഫലം
  അച്ചടിക്കുന്നതിനുപകരം പരാജയപ്പെടുന്നു.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: ഒരു പ്രോക്സി
  അവസാനത്തെ `resultType`നീക്കം ചെയ്യുന്നു; Java ക്ലയന്റ് ഫലം പൂർണ്ണമായതായി സ്വീകരിക്കുന്നു.
  കാണുക [ഇവിടെ Java SDK എന്താണ് ചെയ്യുന്നതും ചെയ്യാത്തതും](#what-the-java-sdk-does-and-doesnt-do-here).

ലെ JUnit പരിശോധനകൾ `UrlClientTest` നിയന്ത്രണ
അക്ഷരങ്ങളും അവയോട് സാമ്യമുള്ള അക്ഷരങ്ങളും, സമ്മതവും, ലിങ്ക് രണ്ടുതവണ തുറക്കാതിരിക്കുന്നതും പരിശോധിക്കുന്നു.

## പരിശീലന ഘട്ടങ്ങളും തെളിവുകളും

പാഠത്തിലെ Java പാരിറ്റി പരിശീലനത്തിന്റെ ആറ് ഘട്ടങ്ങളാണിവ.

1. **പ്രഖ്യാപിക്കുക `elicitation.url` ഓരോ അഭ്യർത്ഥനയിലും.** ക്ലയന്റ് രജിസ്റ്റർ ചെയ്യുന്നത്
   ഉള്ള URL ഹാൻഡ്‌ലർ മാത്രമാണ് `ToolSpec.urlElicitation`; ഓരോ അഭ്യർത്ഥനയ്ക്കുമുള്ള ക്ലയന്റിന്റെ ശേഷികൾ SDK രജിസ്റ്റർ ചെയ്ത ഹാൻഡ്‌ലറുകളിൽ നിന്ന് നിർമ്മിക്കുന്നു.
   ആണ്. `url_server.py`
   ഇല്ലാത്ത അഭ്യർത്ഥന SDK നിരസിക്കുന്നു `elicitation.url` ഉപയോഗിച്ച് `-32021` സൃഷ്ടിക്കുന്നതിന് മുമ്പ്
   ഒരു ലിങ്ക്; അതിനാൽ ആദ്യ കോൾവും നേരത്തെയുള്ള വീണ്ടും ശ്രമവും അത് തെളിയിക്കുന്നു.
2. **സെർവർ, പൂർണ്ണ URL, ഹോസ്റ്റ് എന്നിവ കാണിച്ചശേഷം ചോദിക്കുക.** കാണുക
   `UrlModeUser.consent`; ട്രാൻസ്ക്രിപ്റ്റുകൾ Python ക്ലയന്റിന്റേതുമായി പൊരുത്തപ്പെടുന്നു.
3. **ശേഷം മാത്രമേ തുറക്കാവൂ `open`.** മാത്രം `open` വിളിക്കുന്നു `java.awt.Desktop.browse` (അല്ലെങ്കിൽ
   URL-നെ `--no-browser`)ഉപയോഗിച്ച് അച്ചടിക്കുന്നു. URL-ലേക്ക്
   അഭ്യർത്ഥന അയയ്ക്കുന്ന കോഡ് പാത ക്ലയന്റിലില്ല. `onlyOpenStartsTheBrowser` സമ്മതനിയമം പരിശോധിക്കുന്നു.
4. **യഥാർത്ഥ കോൾ വീണ്ടും ശ്രമിക്കുക.** ഓരോന്നും `callOnce()` പുതിയ ID ഉപയോഗിച്ച് പുതിയ JSON-RPC അഭ്യർത്ഥന അയയ്ക്കുന്നു
   വീണ്ടും ശ്രമിക്കുമ്പോൾ അതേ ആർഗ്യുമെന്റുകളും കൃത്യമായ `requestState`,
   ഉം `inputResponses.connect`ഉം നിലനിർത്തുന്നു. സീൽ ചെയ്ത അവസ്ഥ സെർവർ സ്വീകരിക്കുന്നു; അതിനെ സെർവർ
   വിളിക്കുന്നയാളോടും ആർഗ്യുമെന്റുകളോടും ബന്ധിപ്പിച്ച് പൂർത്തിയാക്കുന്നു.
5. **തിരിച്ചറിയാത്ത `resultType`.** SDK ഇത് ചെയ്യുന്നു;
   `test_unknown_result_type_is_invalid_not_complete` കാണിക്കുന്നത് പോലെ. ഇല്ലാത്ത
   `resultType` ഒരു അറിയപ്പെട്ട വിടവാണ്; അടുത്തതായി വിവരിക്കുന്നു.
6. **Python ക്ലയന്റിനെപ്പോലെ അതേ വരികൾ അച്ചടിക്കുക.** ട്രാൻസ്ക്രിപ്റ്റ് പരിശോധനകൾ
   മുഴുവൻ ഔട്ട്പുട്ടും താരതമ്യം ചെയ്യുന്നു; അതിൽ `complete:` യും `error: decline:` വരികളും ഉൾപ്പെടുന്നു.

## ഇവിടെ Java SDK എന്താണ് ചെയ്യുന്നതും ചെയ്യാത്തതും

- **ചെയ്യുന്നു:** `ToolSpec.callOnce()` തിരികെ നൽകുന്നത് `CallToolResult` അല്ലെങ്കിൽ ഒരു
  `InputRequiredResult`ആണ്; അതിനാൽ ക്ലയന്റ് തന്നെ റൗണ്ടുകൾ പ്രവർത്തിപ്പിച്ച് ഓരോ
  `input_required` വരിയും Python ക്ലയന്റിനെപ്പോലെ അച്ചടിക്കുന്നു. `call()` റൗണ്ടുകൾ പ്രവർത്തിപ്പിക്കുന്നത്
  രജിസ്റ്റർ ചെയ്ത ഹാൻഡ്‌ലർ വഴി നിങ്ങൾക്കായി ചെയ്യും; കാണുക
  [റൗണ്ടുകൾ സ്വയം പ്രവർത്തിപ്പിക്കൽ](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **ചെയ്യുന്നു:** ഓരോ അഭ്യർത്ഥനയും ഒരു
  ഹാൻഡ്‌ലർ ഉള്ള എലിസിറ്റേഷൻ മോഡുകൾ മാത്രമേ പ്രഖ്യാപിക്കൂ. ഈ ക്ലയന്റ് URL mode മാത്രമേ പ്രഖ്യാപിക്കുന്നുള്ളൂ. Python ക്ലയന്റ് form
  യും URL-ഉം ഒരുമിച്ച് പ്രഖ്യാപിക്കുന്നു, കാരണം അതിന്റെ SDK ഒരു callback-നായി രണ്ടും പരസ്യപ്പെടുത്തുന്നു.
- **ചെയ്യുന്നില്ല:** ഇല്ലാത്ത `resultType`നെ നിരസിക്കുക. 2026-07-28 മുതൽ, ഒരു ഫലത്തിൽ
  ഉൾപ്പെടുന്നു `resultType`; മൂല്യം ഇല്ലെങ്കിൽ ക്ലയന്റ് അതിനെ `complete` ആയി കണക്കാക്കുന്നത്
  മുൻ പതിപ്പുകളിലുള്ള സെർവറുകൾക്ക് മാത്രമാണ്. Java SDK 2.2.0 ഇല്ലാത്ത മൂല്യത്തെ എല്ലാ സെർവറുകൾക്കും
  `complete` ആയി ഡീകോഡ് ചെയ്യുന്നു; ഡീകോഡ് ചെയ്ത റെക്കോർഡുകളിൽ അത്
  ഇല്ലായിരുന്നു എന്ന വിവരം ലഭ്യമല്ല, അതിനാൽ ഈ ക്ലയന്റിന് ആ പരിശോധന ചേർക്കാനാവില്ല. `url_client.py` അത് നിരസിക്കുന്നു.
- **രൂപകൽപ്പനാപരമായി വ്യത്യസ്തം:** ടെർമിനലിലെ ഇൻപുട്ട് അവസാനിക്കുന്നത് `cancel`.
  ആയി കണക്കാക്കുന്നു. Python ക്ലയന്റ് `EOFError`.
- **രൂപകൽപ്പനാപരമായി വ്യത്യസ്തം:** ക്ലയന്റ് URL-കൾ പാഴ്സ് ചെയ്യാൻ `java.net.URI`ഉപയോഗിക്കുന്നു; ഇത്
  Python-ന്റെ `urlsplit`നെക്കാൾ കർശനമാണ്. പാഴ്സ് `URI` ചെയ്യാനാകാത്ത URL അത് റദ്ദാക്കുന്നു.
  ഹോസ്റ്റ് raw authority-യിൽ നിന്ന് വായിക്കുന്നതിനാൽ, ASCII-യിലല്ലാത്ത ഹോസ്റ്റുകൾക്കും
  Punycode മുന്നറിയിപ്പ് ലഭിക്കുന്നു.
- **പരിശോധിച്ചിട്ടില്ല:** ഉപയോഗിച്ച് യഥാർത്ഥ ബ്രൗസർ തുറക്കുന്നത് `Desktop.browse`ആണ്. ഓട്ടോമേറ്റഡ് പരിശോധനകൾ
  ഉപയോഗിക്കുന്നു `--no-browser`; അതിനാൽ ബ്രൗസർ ആരംഭിക്കില്ല.
- **പരിശോധനയിൽ ഉൾപ്പെട്ടിട്ടില്ല:** ജാവ URL-mode സെർവർ, form mode, Tasks, മറ്റ്
  എക്സ്റ്റൻഷനുകൾ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->