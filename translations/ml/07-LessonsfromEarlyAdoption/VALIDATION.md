# മൊഡ്യൂൾ 07 സാധൂകരണ തെളിവുകൾ

**പരിശോധിച്ചത്:** 2026-12-03. **പരിധി:** ഇംഗ്ലീഷ് സോഴ്‌സും പുതിയ പ്രാദേശിക Python
സാമ്പിൾ മാത്രം `07-LessonsfromEarlyAdoption` ഇത് സാക്ഷ്യപ്പെടുത്തുന്നില്ല
മറ്റ് മൊഡ്യൂളുകൾ, വിവർത്തനം ചെയ്ത പകർപ്പുകൾ, ബാഹ്യ സെർവറുകൾ, അല്ലെങ്കിൽ പ്രൊഡക്ഷൻ വിന്യാസങ്ങൾ.

## ഫലം

മാറ്റിസ്ഥാപിച്ച Python സെർവറും ക്ലയന്റും ഔദ്യോഗിക
`mcp==2.3.0` പാക്കേജിനെതിരെ പ്രവർത്തിക്കുന്നു. **ഒൻപത് ഇന്റഗ്രേഷൻ ടെസ്റ്റുകൾ വിജയിച്ചു** പുനഃസ്ഥാപിച്ചതിന് ശേഷം
പിൻ ചെയ്ത നേരിട്ടുള്ള ഡിപെൻഡൻസികൾ ഒരു പുതിയ പരിതസ്ഥിതിയിലേക്ക്. ഇവ യഥാർത്ഥ
stdio സബ്‌പ്രോസസുകളും അസംസ്കൃത ആധുനിക അഭ്യർത്ഥനകളും പരിശോധിക്കുന്നു; മോക് ചെയ്ത SDK അല്ല.

മൂന്ന് ബിസിനസ് സാഹചര്യങ്ങളും വിശദീകരണത്തിനായുള്ളവയാണ്. മുമ്പ് അവകാശപ്പെട്ട ഉപഭോക്തൃ
ഫലങ്ങൾക്കും കംപ്ലയൻസ് ഉറപ്പുകൾക്കും
ലേഖനങ്ങളിൽ തെളിവില്ലായിരുന്നു; അവ നീക്കം ചെയ്തു. യഥാർത്ഥ ഉപഭോക്തൃ ഫലങ്ങൾ ഇപ്പോഴും **സ്ഥിരീകരിക്കാത്തവ**.

## കണ്ടെത്തലുകൾക്കും പകരംവെച്ചവയ്ക്കുമുള്ള തെളിവുകൾ

താഴെയുള്ള യഥാർത്ഥ സോഴ്‌സ് ലിങ്കുകൾ പരിശോധിച്ച അടിസ്ഥാന പതിപ്പിലേക്കാണ് പിൻ ചെയ്തിരിക്കുന്നത്,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`മാറിക്കൊണ്ടിരിക്കുന്ന ബ്രാഞ്ചിലേക്കല്ല.

| കണ്ടെത്തൽ | യഥാർത്ഥ തെളിവ് | പരിഹാരവും തെളിവും |
| --- | --- | --- |
| 07-01: ഉറവിടമില്ലാത്ത സ്വീകരണക്കാരും സംഖ്യാത്മക ഫലങ്ങളും | [പിന്തുണാ ഫലത്തിൽ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) ചെലവ് 30% കുറവും സ്ഥിരതയിൽ 45% മെച്ചവും അവകാശപ്പെടുന്നു; [ധനകാര്യ ഫലത്തിൽ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) വിന്യാസങ്ങൾ 40% വേഗത്തിലായി എന്ന് അവകാശപ്പെടുന്നു. ഈ കണക്കുകൾക്കൊപ്പം പഠനമോ ഉപഭോക്തൃ ആട്രിബ്യൂഷനോ ഡാറ്റാസെറ്റോ അളവെടുപ്പ് രീതിയോ നൽകിയിട്ടില്ല. | **സ്ഥിരീകരിക്കാത്തത്**, അളന്ന ഫലങ്ങളല്ല. [README.md](README.md) ഇപ്പോൾ സാങ്കൽപ്പിക സാഹചര്യങ്ങളാണെന്ന് വ്യക്തമാക്കുന്നു, അവയിലെ മേഖലാ പാഠങ്ങൾ നിലനിർത്തുന്നു, ഫലങ്ങൾ എങ്ങനെ അളക്കാമെന്ന് നിർവചിക്കുന്നു. പകരം പ്രകടന കണക്കുകളൊന്നും അവകാശപ്പെടുന്നില്ല. |
| 07-02: Python ഭാഗം പ്രവർത്തിപ്പിക്കാവുന്ന ഔദ്യോഗിക-SDK ഉദാഹരണമല്ല | [യഥാർത്ഥ ഇംപോർട്ടുകളും ഹാൻഡ്ലറുകളും](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) ഉപയോഗിക്കുന്നത് `modelcontextprotocol.create_server`, `ServerConfig`ആണ്; കൂടാതെ ആപ്ലിക്കേഷൻ ഹാൻഡ്ലറുകൾ നിർവചിച്ചിട്ടില്ല. ഔദ്യോഗിക SDK-യുടെ ശുദ്ധമായ പരിതസ്ഥിതിയിൽ, `find_spec("modelcontextprotocol")` വിജയകരമായി ഇംപോർട്ട് ചെയ്തു `None`; `mcp.server.mcpserver.MCPServer` . | ഇതുപയോഗിച്ച് മാറ്റിസ്ഥാപിച്ചു [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) യും [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)യും; ഇവ അടിസ്ഥാനമാക്കിയത് [ഔദ്യോഗിക രജിസ്ട്രേഷൻ ഉദാഹരണത്തെയാണ്](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py); കൂടാതെ യഥാർത്ഥ stdio ടെസ്റ്റുകളും. |
| 07-03: ഹെൽത്ത്‌കെയർ ഭാഗത്തിനും കംപ്ലയൻസ് ഉറപ്പിനും പ്രവർത്തിപ്പിക്കാവുന്ന അടിസ്ഥാനമില്ല | [യഥാർത്ഥ C# ഭാഗം](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) ഉപയോഗിക്കുന്നത് `MCPHostClient`, `EncryptionLevel.Medical`ആണ്; കൂടാതെ `HIPAACompliantAuthProvider` ഒരു പാക്കേജ് ഇല്ലാതെ/പ്രോജക്റ്റ് നടപ്പാക്കൽ; എന്നിട്ടും പൂർണ്ണ HIPAA കംപ്ലയൻസ് അവകാശപ്പെടുന്നു. | പ്രവർത്തിപ്പിച്ച് പരിശോധിച്ച സിന്തറ്റിക് ഹെൽത്ത്‌കെയർ റഫറൻസ് ടൂൾ ഉപയോഗിച്ച് മാറ്റിസ്ഥാപിച്ചു. ക്ലിനിക്കൽ പ്രയോജനവും കംപ്ലയൻസും ഇപ്പോഴും **സ്ഥിരീകരിക്കാത്തവ**; ക്ലിനിക്കൽ അല്ലെങ്കിൽ നിയമപരമായ വിലയിരുത്തൽ നടത്തിയിട്ടില്ല. നീക്കം ചെയ്ത ഭാഗം കംപൈൽ ചെയ്തു എന്ന അവകാശവാദവുമില്ല. |
| 07-04: ഫിനാൻസ് ഭാഗത്തിന് പ്രവർത്തിപ്പിക്കാവുന്ന നടപ്പാക്കലില്ല | [യഥാർത്ഥ Java ഭാഗം](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) പരാമർശിക്കുന്നത് `org.mcp`, `SOCCompliantAccessControl`ആണ്; കൂടാതെ സോഴ്‌സോ ബിൽഡ് മാനിഫെസ്റ്റോ ഇല്ലാത്ത ആപ്ലിക്കേഷൻ-നിർദ്ദിഷ്ട പ്രൊവൈഡറുകളും. | MCP വഴി പരിധിനിർണ്ണയിച്ച ദശാംശ ഗണിതം ഉപയോഗിച്ച് മാറ്റിസ്ഥാപിച്ചു. ടെസ്റ്റുകൾ അറിയാവുന്ന ഫലം, പൂജ്യം/പൂർണ്ണ സാധ്യതകളും വീണ്ടെടുപ്പും, പരമാവധി എക്സ്പോഷറും, അര സെന്റിലെ റൗണ്ടിംഗും, അസാധുവായ ഇൻപുട്ടും പരിശോധിക്കുന്നു. പഴയ ഭാഗത്തിന്റെ Java കംപൈലേഷൻ **സ്ഥിരീകരിക്കാത്തതാണ്**; ഈ മൊഡ്യൂളിൽ പൂർണ്ണ Java പ്രോജക്റ്റ് ഉണ്ടായിരുന്നില്ല. |
| 07-05: പുനർനിർമിച്ച Playwright, Azure ഉദാഹരണങ്ങൾ പ്രസാധകരുടെ പ്രവർത്തിപ്പിക്കാവുന്ന നടപ്പാക്കലുകളല്ല | [യഥാർത്ഥ ബ്രൗസർ കോഡ്](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) ഉപയോഗിക്കുന്നത് `createServer` ഇതിൽ നിന്നാണ് `modelcontextprotocol`; [Azure വിഭാഗം](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) നിയന്ത്രിത ഹോസ്റ്റിംഗും ഒരു `mcp.microsoft.com/v1` കസ്റ്റം റിസോഴ്സും നടപ്പാക്കൽ ഇല്ലാതെ അവതരിപ്പിക്കുന്നു. | പ്രസാധക സോഴ്‌സ് ലിങ്കുകളും വ്യക്തമായ പരീക്ഷണപരിധികളും ചേർത്ത് മാറ്റിസ്ഥാപിച്ചു. ആ [Playwright സോഴ്‌സ്](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) അതിന്റെ യഥാർത്ഥ പാക്കേജ് വ്യക്തമാക്കുന്നു. ആ [Azure സോഴ്‌സ്](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) സർവീസ് ടൂളുകളെയും റിമോട്ട് ഹോസ്റ്റിംഗിനെയും വേർതിരിക്കുന്നു. ബാഹ്യ നടപ്പാക്കലുകളിൽ ഒന്നും പ്രവർത്തിപ്പിച്ച് പരിശോധിച്ചിട്ടില്ല. |
| 07-06: സജ്ജീകരണ നിർദ്ദേശങ്ങളിൽ പൊരുത്തമില്ലാത്ത പാക്കേജുകളും കാലഹരണപ്പെട്ട ഹോസ്റ്റ് മാർഗനിർദേശവും ഉൾപ്പെടുന്നു | [യഥാർത്ഥ വെൻഡർ ഗൈഡ്](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) VS Code കോൺഫിഗറേഷൻ അയക്കുന്നത് `settings.json`ലേക്കാണ്; 278, 319, 338 വരികളിൽ പഴയ MarkItDown, Playwright, Dev Box പാക്കേജ് പേരുകൾ ഉൾപ്പെടുത്തിയിട്ടുണ്ട്. | [പുതുക്കിയ ഗൈഡ്](microsoft-mcp-servers.md) നിലവിലെ ഹോസ്റ്റ് മാർഗനിർദേശത്തിലേക്കും പിൻ ചെയ്ത പ്രസാധക തെളിവുകളിലേക്കും ലിങ്ക് നൽകുന്നു. ശരിയായി രേഖപ്പെടുത്തിയ പേരുകൾ Python `markitdown-mcp`യും npm `@playwright/mcp`യും ഡയറക്ടറിയിൽ പട്ടികപ്പെടുത്തിയ `@microsoft/devbox-mcp`യും ആണ്. ഇൻസ്റ്റാളേഷൻ ഇപ്പോഴും **സ്ഥിരീകരിക്കാത്തതാണ്**; പിൻ ചെയ്യാത്ത ഒറ്റ-ക്ലിക്ക് കമാൻഡുകൾ നിശ്ശബ്ദമായി പകരംവയ്ക്കുന്നതിന് പകരം നീക്കം ചെയ്തു. |
| 07-07: പഴയ Foundry കമാൻഡ് നിലവിലെ സേവന മാർഗനിർദേശമല്ല | [യഥാർത്ഥ Foundry സജ്ജീകരണം](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) പരീക്ഷണാത്മക Git-അധിഷ്ഠിത നടപ്പാക്കൽ ഇൻസ്റ്റാൾ ചെയ്യുന്നു. | ആ [പ്രസാധക അറിയിപ്പ്](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) ആ വിവരം കാലഹരണപ്പെട്ടതാണെന്ന് വ്യക്തമായി സൂചിപ്പിക്കുകയും റിമോട്ട് പ്രിവ്യൂവിലേക്ക് നയിക്കുകയും ചെയ്യുന്നു. ഗൈഡ് ഇപ്പോൾ ആ വ്യത്യാസം നിലനിർത്തുന്നു. പ്രിവ്യൂ ലഭ്യതയും പ്രോട്ടോക്കോൾ പിന്തുണയും ഇപ്പോഴും **സ്ഥിരീകരിക്കാത്തവ**. |
| 07-08: ബാഹ്യ സെർവർ വിവരണങ്ങൾ അനുയോജ്യതയും ഫലങ്ങളും അതിരുകടന്ന് അവകാശപ്പെടുന്നു | [യഥാർത്ഥ അവലോകനം](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) അളവുകളില്ലാതെ യഥാർത്ഥ ലോകത്തെ സ്വാധീനം അവകാശപ്പെടുന്നു; [ബ്രൗസർ അനുഭവവിവരണം](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) പ്രവർത്തിപ്പിക്കാവുന്ന ആർട്ടിഫാക്റ്റില്ലാതെ സൃഷ്ടിച്ച ടെസ്റ്റ് ആദ്യ ശ്രമത്തിൽ വിജയിച്ചെന്ന് അവകാശപ്പെടുന്നു. | ഓരോ ബാഹ്യ ഇന്റഗ്രേഷനും ഇപ്പോൾ വ്യക്തമായ **സ്ഥിരീകരിക്കാത്ത** പ്രോട്ടോക്കോൾ/നിർവഹണപരിധിയുണ്ട്. സോഴ്‌സ് വിവരണങ്ങൾ ഡിസ്കവറി ഫലങ്ങളോ സുരക്ഷാ സർട്ടിഫിക്കേഷനുകളോ അളന്ന ഉൽപ്പാദനക്ഷമതാ തെളിവുകളോ അല്ല. ലഭ്യമല്ലാത്ത SQL ബ്ലോഗ് ആട്രിബ്യൂഷനും പിന്തുണയില്ലാത്ത അനുഭവവിവരണങ്ങളും നീക്കം ചെയ്തു. |

ഇവ ഡോക്യുമെന്റേഷനും സാമ്പിൾ പുനരുത്പാദനക്ഷമതയും സംബന്ധിച്ച കണ്ടെത്തലുകളാണ്. ഈ രേഖ
സ്വകാര്യ ദുർബലതാ വിവരങ്ങൾ പ്രസിദ്ധീകരിക്കുന്നില്ല; സമഗ്രമായ സുരക്ഷാ
വിലയിരുത്തൽ നടത്തിയെന്നും അവകാശപ്പെടുന്നില്ല.

## ഉറവിടങ്ങളും പതിപ്പ് പരിശോധനകളും

ഈ [ഏറ്റവും പുതിയ സ്പെസിഫിക്കേഷൻ URL](https://modelcontextprotocol.io/specification/latest)
റീഡയറക്ട് ചെയ്തത് `2026-07-28.md` ലേക്കാണ്
[പതിപ്പനുസരിച്ചുള്ള ചേഞ്ച്‌ലോഗ്](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
സ്റ്റേറ്റ്ലെസ് അഭ്യർത്ഥനകൾ, ഡിസ്കവറി, ഫല മെറ്റാഡാറ്റ, കാഷെ ഫീൽഡുകൾ,
ടെസ്റ്റുകൾ ഉപയോഗിച്ച പിശക്-കോഡ് മാറ്റങ്ങൾ എന്നിവ നിർവചിക്കുന്നു.

ഔദ്യോഗിക Python SDK ടാഗ് `v2.3.0` GitHub-ന്റെ Git reference API വഴി
ഈ കമ്മിറ്റിലേക്കാണ് പരിഹരിക്കപ്പെട്ടത് `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
ഇൻസ്റ്റാൾ ചെയ്ത പാക്കേജ് റിപ്പോർട്ട് ചെയ്ത പതിപ്പ് `2.3.0`ആണ്. രജിസ്ട്രേഷൻ, പ്രോംപ്റ്റ്,
ഡിസ്കവറി, സ്വീകരണം എന്നിവയുടെ സോഴ്‌സ് ലിങ്കുകൾ [സാമ്പിൾ README-യിൽ](samples/python/README.md).
ഉണ്ട്. ഡൊമെയ്ൻ ഫിക്‌ചറുകളും ഫോർമുലയും യഥാർത്ഥ പഠന കോഡാണ്.

ബാഹ്യ ശേഷികളുടെ വിവരണങ്ങൾ ഈ പ്രസാധക സ്രോതസ്സുകളുമായി താരതമ്യം ചെയ്ത് പരിശോധിച്ചു:

| പ്രസാധക ശേഖരം | പരിശോധിച്ച റിവിഷൻ | സോഴ്‌സ് |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [ഡയറക്ടറി](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) യും [Azure README-യും](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [പിന്തുണ അവസാനിപ്പിക്കൽ അറിയിപ്പ്](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box, SQL, Microsoft 365 Agents Toolkit എന്നിവയുടെ വിവരണങ്ങൾ
അവയുടെ നടപ്പാക്കലുകൾ പരിശോധിച്ചതിന്റെ അടിസ്ഥാനത്തിലല്ല; Microsoft ഡയറക്ടറിയുടേതായി ആട്രിബ്യൂട്ട് ചെയ്തിരിക്കുന്നു.
പത്ത് ബാഹ്യ ഇന്റഗ്രേഷനുകളിൽ ഏതെങ്കിലും പ്രവർത്തിപ്പിച്ചു എന്ന അവകാശവാദമില്ല.

## പ്രാദേശിക പരിശോധനകൾ പുനരുത്പാദിപ്പിക്കുക

റിപ്പോസിറ്ററിയുടെ റൂട്ടിൽ നിന്ന് PowerShell-ൽ:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

രേഖപ്പെടുത്തിയ പ്രവർത്തനത്തിൽ, വെർച്വൽ എൻവയോൺമെന്റ് റിപ്പോസിറ്ററിയിൽ കമ്മിറ്റ് ചെയ്യുന്നതിന് പകരം സെഷൻ ആർട്ടിഫാക്റ്റ്
സ്റ്റോറേജിലാണ് സ്ഥാപിച്ചത്. കമാൻഡുകൾ ആ
പരിതസ്ഥിതിയിലെ Python എക്സിക്യൂട്ടബിളിന്റെ സമ്പൂർണ്ണ പാത്ത് ഉപയോഗിച്ചു; മുകളിലെ ആപേക്ഷിക പാത്ത് പതിപ്പാണ്
സംഭാവനക്കാർക്കുള്ള തുല്യമായ പ്രവൃത്തി ക്രമം.

| പരിശോധന | നിരീക്ഷിച്ച ഫലം |
| --- | --- |
| റൺടൈം | Windows x64, CPython `3.13.17` |
| പുതിയ ഡിപെൻഡൻസി പുനഃസ്ഥാപിക്കൽ | എക്സിറ്റ് 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | എക്സിറ്റ് 0; `No broken requirements found.` |
| Python കംപൈലേഷൻ | എക്സിറ്റ് 0 |
| Pytest | എക്സിറ്റ് 0; `9 passed` |
| രേഖപ്പെടുത്തിയ ക്ലയന്റ് | എക്സിറ്റ് 0; താഴെ നിരീക്ഷിച്ച ഫീൽഡുകൾ |
| Markdown ലിന്റ് | എക്സിറ്റ് 0; CLI `0.24.2`, എൻജിൻ `0.42.2` |

നിരീക്ഷിച്ച ക്ലയന്റ് ഫീൽഡുകൾ (പൂർണ്ണ ഔട്ട്പുട്ടല്ല, ഭാഗം):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

ആ [ഇന്റഗ്രേഷൻ ടെസ്റ്റുകൾ](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) സ്ഥിരീകരിക്കുന്നത്:

- കാഷിംഗ് പ്രവർത്തനരഹിതമാക്കി സെർവറിൽ നിന്ന് നേരിട്ട് നടത്തിയ ഡിസ്കവറി; തുടർന്ന് ടൈപ്പ് ചെയ്ത
  ശേഷി പരിശോധനകൾ, ടൂളുകൾ, റിസോഴ്സുകൾ, പ്രോംപ്റ്റുകൾ.
- രണ്ട് പിന്തുണാ വിഷയങ്ങളും മനുഷ്യ അവലോകന സൂചകങ്ങളും, നിശ്ചിത ഹെൽത്ത്‌കെയർ ഫിക്‌ചറും,
  കൂടാതെ `"12.00"` പ്രതീക്ഷിത നഷ്ടഫലവും.
- പൂജ്യം/പൂർണ്ണ നഷ്ടപരിധികൾ, പരമാവധി
  എക്സ്പോഷർ, അര സെന്റിൽ ഹാഫ്-അപ്പ് റൗണ്ടിംഗ് പെരുമാറ്റം എന്നിവയുൾപ്പെടെ അഞ്ച് സാമ്പത്തിക പരിധി കേസുകൾ.
- അറിയാത്തവയ്‌ക്കുള്ള വ്യക്തമായ പിശകുകൾ/ഫിക്‌ചർ ആർഗ്യുമെന്റുകൾ ഇല്ലാത്തതിനും പതിനാല് അസാധുവായ
  സാമ്പത്തിക മൂല്യങ്ങൾക്കും; അവയിൽ നോൺ-ഫിനൈറ്റ്, നെഗറ്റീവ്, പരിധിക്കു പുറത്തുള്ള,
  അധിക കൃത്യതയുള്ള, തെറ്റായ തരത്തിലുള്ള, ശാസ്ത്രീയ നൊട്ടേഷനിലുള്ള, പിന്നിൽ ന്യൂലൈൻ ഉള്ള ഇൻപുട്ടുകളും ഉൾപ്പെടുന്നു.
- നഷ്ടമായ റിസോഴ്സിനുള്ള JSON-RPC `-32602`.
- വേറിട്ട പ്രോസസായുള്ള പൂർണ്ണ രേഖപ്പെടുത്തിയ ക്ലയന്റ്.
- ആരംഭീകരണം **ആവശ്യപ്പെടാതെ നടത്തിയ അസംസ്കൃത stdio ഡിസ്കവറിയും ലിസ്റ്റിങ്ങുകളും**, ആവശ്യമായ ഫല
  ഫീൽഡുകളും കാഷെ ഫീൽഡുകളും, സെർവർ ഐഡന്റിറ്റി മെറ്റാഡാറ്റയും, പിന്തുണയ്ക്കാത്ത പതിപ്പ് `-32022`.

അസംസ്കൃത അഭ്യർത്ഥനകൾ ഹൈ-ലെവൽ ക്ലയന്റിന്റെ സീരിയലൈസേഷനിൽ നിന്ന് സ്വതന്ത്രമാണ്.
ഇത് സമഗ്രമായ പ്രോട്ടോക്കോൾ അനുസരണ പരിശോധനയല്ല.

## സ്വതന്ത്ര Inspector CLI പരിശോധന

2026-12-03-ന്, ഔദ്യോഗിക Inspector CLI റിപ്പോർട്ട് ചെയ്ത പതിപ്പ് `2.17.0` ആയിരുന്നു; അത്
പുതിയ സെർവറിന്റെ ടൂളുകൾ വിജയകരമായി പട്ടികപ്പെടുത്തുകയും വിളിക്കുകയും ചെയ്തു **ആധുനിക** മോഡിൽ.
വായന-മാത്രമുള്ള സോഴ്‌സ് ചെക്ക്ഔട്ട് പരിശോധിച്ചുറപ്പിച്ചത്
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js റിപ്പോർട്ട് ചെയ്തത് `v26.14.0`ആണ്. ഇതാണ് അതിന്റെ **സോഴ്‌സിൽ നിന്ന് നിർമ്മിച്ച CLI-ക്കുള്ള**,
തെളിവ്; പ്രസിദ്ധീകരിച്ച npm പാക്കേജിനോ ബ്രൗസർ UI-ക്കോ Inspector ട്രീയുടെ ഓഡിറ്റിനോ അല്ല.

രണ്ട് നിർവഹണങ്ങളും പൂജ്യത്തോടെ പുറത്തുകടന്നു. `tools/list` മൂന്ന് ടൂളുകൾ നൽകി:
`lookup_support_article`, `get_training_case`, കൂടാതെ `estimate_demo_expected_loss`.
വിളിച്ചപ്പോൾ `estimate_demo_expected_loss` നൽകിയത് `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, കൂടാതെ `formula_version="demo-el-v1"`.

താഴെയുള്ള കമാൻഡുകൾ മുകളിലെ അതേ Python പരിതസ്ഥിതി ഉപയോഗിക്കുന്നു. സജ്ജമാക്കുക `$node` എന്ന്
Node എക്സിക്യൂട്ടബിളിലേക്കും, `$inspector` സോഴ്‌സ് ബിൽഡിലെ
`clients\cli\build\index.js`ലേക്കും, `$artifacts` നിലവിലുള്ള സ്വകാര്യ സ്ക്രാച്ച്
ഡയറക്ടറിയിലേക്കും; അതിൽ `inspector-client.json` ഉള്ള `{}`ഉപയോഗിക്കുക. കോൺഫിഗറേഷനും നിലയും
മറ്റൊരു ഉപയോക്താവിന്റെ Inspector കോൺഫിഗറേഷനിലല്ല, ആ സ്ക്രാച്ച് ഡയറക്ടറിയിലാണ് നിലനിൽക്കുന്നത്.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` ആശ്രയിക്കുന്നതിനുപകരം ദശാംശ ഇൻപുട്ടുകളെ സ്ട്രിങ്ങുകളായി നിലനിർത്തുന്നു
കീ/മൂല്യ പരിവർത്തനത്തെ. ഓരോ കമാൻഡും അതിന്റേതായ stdio സെർവർ പ്രോസസ് ആരംഭിക്കുന്നു.
രേഖപ്പെടുത്തിയ പ്രവർത്തനത്തിൽ പൂർണ്ണ ഫല JSON ഫയലുകളും അവയ്ക്ക് അനുബന്ധമായ
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`ഉം
`module07-inspector-loss.stderr.log` സെഷൻ ആർട്ടിഫാക്റ്റ് സ്റ്റോറേജിൽ സൂക്ഷിച്ചു. പാഴ്‌സ് ചെയ്ത
ഫലങ്ങളിൽ കൃത്യമായി മൂന്ന് ടൂളുകളും വിജയകരമായ സിന്തറ്റിക്
പ്രതീക്ഷിത നഷ്ടഫലം `"12.00"`.

പ്രാദേശിക സെർവറിനുള്ള ക്രോസ്-ക്ലയന്റ് തെളിവ് മാത്രമാണ് ഇത് കൂട്ടിച്ചേർക്കുന്നത്. ഇത്
ബാഹ്യ ഇന്റഗ്രേഷനുകളോ HTTP-യോ UI പ്രവർത്തനക്രമങ്ങളോ പൂർണ്ണ പ്രോട്ടോക്കോൾ അനുസരണമോ പരിശോധിക്കുന്നില്ല.

## പരിമിതികളും തുടർ സാധൂകരണവും

**സ്ഥിരീകരിക്കാത്തവ:** HTTP ട്രാൻസ്പോർട്ടും ഹെഡറുകളും, റിമോട്ട് OAuth/അംഗീകാരവും, ക്ലൗഡ്
വിന്യാസവും, ബ്രൗസർ പ്രവർത്തനക്രമങ്ങളും, EHR/ഡാറ്റാബേസ് ഇന്റഗ്രേഷനുകളും, പ്രൊവൈഡർ കോളുകളും,
ക്ലിനിക്കൽ ഫലപ്രാപ്തിയും, റിസ്‌ക് മോഡലിന്റെ സാധുതയും, കംപ്ലയൻസും, ബാഹ്യ സെർവർ
റിവിഷനുകളും, Windows അല്ലാത്ത നിർവഹണവും, CPython ഒഴികെയുള്ള റൺടൈം പതിപ്പുകളും
`3.13.17`ആണ്. പ്രാദേശിക ഫിക്‌ചർ ടെസ്റ്റുകൾക്ക് ഇവയൊന്നും ആവശ്യമില്ലായിരുന്നു; ഒന്നും പരീക്ഷിച്ചിട്ടുമില്ല.

ഡിപെൻഡൻസികൾ നേരിട്ടുള്ള പതിപ്പ് പിൻകളാണ്; പൂർണ്ണ ട്രാൻസിറ്റീവ് ലോക്ക്ഫയലല്ല.
ഭാവിയിലെ പാക്കേജ് ലഭ്യതയ്ക്കും ശുദ്ധമായ പുനഃസ്ഥാപനങ്ങൾക്കും പുതിയ തെളിവ് ആവശ്യമാണ്.
ഈ പരിശോധനകളിൽ വിജയിക്കുന്നത് ഭാവിയിലെ പുതുമയോ സുരക്ഷയോ ഉറപ്പാക്കുന്നില്ല.

സാധൂകരണ കരാറിൽ ഉൾപ്പെടുന്നത് `requirements-test.txt`യും, മുകളിലെ pytest
കമാൻഡും, രേഖപ്പെടുത്തിയ ക്ലയന്റ് കമാൻഡുമാണ്. ഇത്
കോർഡിനേഷൻ നടത്തുന്ന റൂട്ട്-CI ഉടമയ്ക്ക് നൽകി; ഈ മൊഡ്യൂളിൽ മാത്രം ഉള്ള മാറ്റം റൂട്ട് വർക്ക്ഫ്ലോകൾ എഡിറ്റ് ചെയ്യുന്നില്ല
അല്ലെങ്കിൽ അവ പ്രവർത്തിപ്പിച്ചെന്ന് അവകാശപ്പെടുന്നില്ല.

സാധാരണ സ്വയമേറ്റ വിവർത്തനം വീണ്ടും നടത്തേണ്ട ഇംഗ്ലീഷ് മാറ്റങ്ങൾ:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, കൂടാതെ
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
ഇതിനു കീഴിലുള്ള ഫയലുകളൊന്നും `translations/` അല്ലെങ്കിൽ `translated_images/` മാറ്റിയിട്ടില്ല.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->