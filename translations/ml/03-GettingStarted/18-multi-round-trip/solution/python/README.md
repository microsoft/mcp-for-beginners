# Python-ൽ മൾട്ടി-റൗണ്ട്-ട്രിപ്പ് ഇൻപുട്ട്

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

തിരികെ നൽകാൻ പഠിക്കുക `input_required`, state സംരക്ഷിക്കുക, ഉപയോക്താവിന്റെ തീരുമാനം നേടുക, കൂടാതെ
കൃത്യമായ state echo ഉപയോഗിച്ച് വീണ്ടും ശ്രമിക്കുക. പാഠത്തിന്റെ
[identity, replay അതിരുകൾ](../../README.md#protect-continuation-state).

## മുൻവ്യവസ്ഥകളും സജ്ജീകരണവും

Python 3.13.17 ഉപയോഗിക്കുക. ഈ ഡയറക്ടറിയിൽ:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux-ൽ സജീവമാക്കുക `source .venv/bin/activate` പകരം.
പിൻ ചെയ്ത പതിപ്പുകൾ MCP SDK 2.3.0, Uvicorn 0.54.0, httpx2 2.17.0 എന്നിവയാണ്.
SDK-യുടെ ഏറ്റവും കുറഞ്ഞ പിന്തുണയുള്ള പതിപ്പ് 2.0.0 ആണ്; ഈ ഉദാഹരണം പുതിയ repository ലക്ഷ്യമാണ് ഉപയോഗിക്കുന്നത്.

## പ്രവർത്തിപ്പിക്കുക

```powershell
python -W error client.py
```

പ്രതീക്ഷിക്കുക `input_required: original request has ended`. എന്ന് ടൈപ്പ് ചെയ്യുക `brief` ആവശ്യപ്പെടുമ്പോൾ
പ്രോംപ്റ്റ് വന്നാൽ, തുടർന്ന് പ്രതീക്ഷിക്കുക `complete: brief note about MCP`. ഇത് ഉപയോഗിച്ച് വീണ്ടും ശ്രമിക്കുക `decline`
അല്ലെങ്കിൽ `cancel`; കുറിപ്പൊന്നും പ്രതീക്ഷിക്കേണ്ട. ക്ലയന്റ് ഒരിക്കലും സമ്മതം സ്വയമേവ നൽകില്ല.

HTTP-ക്കായി, ഈ സെർവർ പ്രവർത്തിച്ചുകൊണ്ടിരിക്കട്ടെ:

```powershell
python -W error server.py --http
```

അതേ പരിസ്ഥിതിയുള്ള മറ്റൊരു ടെർമിനലിൽ:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

ഇടപെടൽ അതേപോലെയാണ്. Ctrl+C ഉപയോഗിച്ച് സെർവർ നിർത്തുക.

## URL-മോഡ് ലാബ് പ്രവർത്തിപ്പിക്കുക

`url_server.py` ലഭ്യമാക്കുന്നു `demo_forecast`യിൽ സാങ്കൽപ്പിക API കീ ശേഖരിക്കുന്നു
അതിന്റെ സ്വന്തം loopback പേജിൽ. `url_client.py` കൃത്യമായ URL കാണിക്കുന്നു, അതിനെ
ബ്രൗസറിൽ തുറക്കുന്നു, URL സ്വയം fetch ചെയ്യുന്നില്ല, ഫലത്തിനായി യഥാർത്ഥ call വീണ്ടും ശ്രമിക്കുന്നു
വായിക്കുക
[പാഠത്തിന്റെ വിശദീകരണം](../../README.md#ask-in-the-browser-without-exposing-credentials)
ആദ്യം.

```powershell
python -W error url_client.py
```

ടൈപ്പ് ചെയ്യുക `open`, പേജിൽ `local-process`, പോലുള്ള ഒരു കീ നൽകുക
`demo-key-12345`, തുടർന്ന് ടെർമിനലിൽ Enter അമർത്തുക. പ്രതീക്ഷിക്കുക
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
ടൈപ്പ് ചെയ്യുക `decline` പകരം, ഇത് കാണാൻ
`error: decline: the demo service isn't connected, so no forecast was fetched`.
ചേർക്കുക `--no-browser` ബ്രൗസർ തുറക്കുന്നതിനുപകരം URL പ്രിന്റ് ചെയ്യാൻ.

HTTP-ക്കായി, `python -W error url_server.py --http` പ്രവർത്തിച്ചുകൊണ്ടിരിക്കട്ടെ, തുടർന്ന് പ്രവർത്തിപ്പിക്കുക:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

പേജിൽ `local-alice`, ഈ ക്ലയന്റ് അയയ്ക്കുന്ന identity.

രണ്ട് ക്ലയന്റുകളും `resultType` തിരിച്ചറിയാത്തതിനെ പൂർണ്ണമായതായി കണക്കാക്കുന്നതിനുപകരം നിരസിക്കുന്നു; കാണുക
പൂർത്തിയായതായി; കാണുക
[പ്രവർത്തിക്കുന്നതിന് മുമ്പ് resultType പരിശോധിക്കുക](../../README.md#check-resulttype-before-you-act).

## പരിശോധിക്കുക

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

അഞ്ച് പ്രോട്ടോക്കോൾ ടെസ്റ്റുകൾ വിജയിച്ചതായി പ്രതീക്ഷിക്കുക, `Ran 27 tests` ഇതിൽ `OK` URL-മോഡിനായി
കൂടാതെ `resultType` ടെസ്റ്റുകൾ, കൂടാതെ `preview_note` ടൂൾ.
അവയുടെ സ്വന്തം സെർവറുകൾ ആരംഭിക്കുകയും നിർത്തുകയും ചെയ്യുന്നു; ഓരോ HTTP സെർവറും ആരംഭിക്കുന്നതിന് മുമ്പ് പ്രതികരിക്കുന്നതുവരെ കാത്തിരിക്കുന്നു.
Inspector കണ്ടെത്തൽ പരിശോധിക്കുന്നു; SDK ക്ലയന്റ് ടെസ്റ്റുകൾ പൂർണ്ണ റൗണ്ട് ട്രിപ്പ് പരിശോധിക്കുന്നു.
കാണുക [API ഉറവിടങ്ങളും തെളിവുകളും](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->