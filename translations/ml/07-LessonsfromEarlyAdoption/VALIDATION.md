# മൊഡ്യൂൾ 07 പരിശോധനാ തെളിവുകൾ

**പരിശോധിച്ചത്:** 2026-12-03. **പരിധി:** ഇംഗ്ലീഷ് ഉറവിടവും പുതിയ പ്രാദേശിക Python
സാമ്പിളും മാത്രം `07-LessonsfromEarlyAdoption` ഉപയോഗിച്ച്. ഈ രേഖ സാക്ഷ്യപ്പെടുത്താത്തത്
മറ്റ് മൊഡ്യൂളുകൾ, വിവർത്തനം ചെയ്ത പകർപ്പുകൾ, ബാഹ്യ സെർവറുകൾ, അല്ലെങ്കിൽ പ്രൊഡക്ഷൻ വിന്യാസങ്ങൾ എന്നിവയാണ്.

## ഫലം

പകരം നൽകിയ Python സെർവറും ക്ലയന്റും ഔദ്യോഗിക
`mcp==2.3.0` പാക്കേജിനെതിരെ പ്രവർത്തിക്കുന്നു. **ഒൻപത് ഇന്റഗ്രേഷൻ ടെസ്റ്റുകൾ വിജയിച്ചു** പുനഃസ്ഥാപിച്ചതിന് ശേഷം
പുതിയ പരിതസ്ഥിതിയിൽ പിൻ ചെയ്ത നേരിട്ടുള്ള ഡിപെൻഡൻസികൾ. അവ യഥാർത്ഥ
stdio സബ്‌പ്രോസസുകളും അസംസ്കൃത ആധുനിക അഭ്യർത്ഥനകളും പരിശോധിക്കുന്നു; മോക് ചെയ്ത SDK അല്ല.

മൂന്ന് ബിസിനസ് സാഹചര്യങ്ങളും ഉദാഹരണങ്ങൾ മാത്രമാണ്. മുമ്പ് അവകാശപ്പെട്ടിരുന്ന ഉപഭോക്തൃ
ഫലങ്ങൾക്കും അനുസരണ ഉറപ്പുകൾക്കും ലേഖനങ്ങളിൽ തെളിവില്ലായിരുന്നു; അതിനാൽ അവ
നീക്കം ചെയ്തു. യഥാർത്ഥ ഉപഭോക്തൃ ഫലങ്ങൾ ഇപ്പോഴും **സ്ഥിരീകരിച്ചിട്ടില്ല**.

## കണ്ടെത്തലുകൾക്കും പകരംവയ്ക്കലുകൾക്കുമുള്ള തെളിവുകൾ

ചുവടെയുള്ള യഥാർത്ഥ ഉറവിട ലിങ്കുകൾ അവലോകനം ചെയ്ത അടിസ്ഥാന പതിപ്പിലേക്കാണ് പിൻ ചെയ്തിരിക്കുന്നത്,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`മാറിക്കൊണ്ടിരിക്കുന്ന ബ്രാഞ്ചിലേക്കല്ല.

| കണ്ടെത്തൽ | യഥാർത്ഥ തെളിവ് | പരിഹാരവും തെളിവും |
| --- | --- | --- |
| 07-01: ഉറവിടമില്ലാത്ത ദത്തെടുക്കലുകളും സംഖ്യാത്മക ഫലങ്ങളും | [പിന്തുണാ ഫലത്തെക്കുറിച്ചുള്ള](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) ചെലവ് 30% കുറഞ്ഞെന്നും സ്ഥിരത 45% മെച്ചപ്പെട്ടെന്നും അവകാശപ്പെടുന്നു; [ധനകാര്യ ഫലം](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) വിന്യാസങ്ങൾ 40% വേഗത്തിലായെന്നും അവകാശപ്പെടുന്നു. ഈ കണക്കുകൾക്കൊപ്പം പഠനമോ ഉപഭോക്തൃ ഉറവിടമോ ഡാറ്റാസെറ്റോ അളവെടുപ്പ് രീതിയോ നൽകിയിട്ടില്ല. | **സ്ഥിരീകരിച്ചിട്ടില്ല**, അളന്ന ഫലങ്ങളല്ല. [README.md](README.md) ഇപ്പോൾ ഇവ സാങ്കൽപ്പിക സാഹചര്യങ്ങളാണെന്ന് വ്യക്തമാക്കുകയും അവയിലെ മേഖലാപരമായ പാഠങ്ങൾ നിലനിർത്തുകയും ഫലങ്ങൾ എങ്ങനെ അളക്കാമെന്ന് നിർദ്ദേശിക്കുകയും ചെയ്യുന്നു. പകരം പ്രകടന കണക്കുകളൊന്നും അവകാശപ്പെടുന്നില്ല. |
| 07-02: Python കോഡ് ഭാഗം ഔദ്യോഗിക SDK ഉദാഹരണമായി പ്രവർത്തിപ്പിക്കാനാവില്ല | [യഥാർത്ഥ ഇറക്കുമതികളും ഹാൻഡ്‌ലറുകളും](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) ഉപയോഗിക്കുന്നു `modelcontextprotocol.create_server`, `ServerConfig`യും നിർവചിക്കാത്ത ആപ്ലിക്കേഷൻ ഹാൻഡ്‌ലറുകളും. ശുദ്ധമായ ഔദ്യോഗിക SDK പരിതസ്ഥിതിയിൽ, `find_spec("modelcontextprotocol")` മടക്കിയ `None`; `mcp.server.mcpserver.MCPServer` വിജയകരമായി ഇറക്കുമതി ചെയ്തു. | പകരം [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) യും [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)ഉപയോഗിച്ച് നൽകി; ഇവ അടിസ്ഥാനമാക്കിയിരിക്കുന്നത് [ഔദ്യോഗിക രജിസ്ട്രേഷൻ ഉദാഹരണത്തിലും](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)യഥാർത്ഥ stdio ടെസ്റ്റുകളിലുമാണ്. |
| 07-03: ആരോഗ്യപരിചരണ കോഡ് ഭാഗത്തിനും അനുസരണ ഉറപ്പിനും പ്രവർത്തിപ്പിക്കാവുന്ന അടിസ്ഥാനമില്ല | [യഥാർത്ഥ C# കോഡ് ഭാഗം](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) ഉപയോഗിക്കുന്നു `MCPHostClient`, `EncryptionLevel.Medical`യും `HIPAACompliantAuthProvider` പാക്കേജ്/പ്രോജക്റ്റ് നടപ്പാക്കലില്ലാതെ, തുടർന്ന് HIPAA പൂർണമായും പാലിക്കുന്നുവെന്ന് അവകാശപ്പെടുന്നു. | പകരം, പ്രവർത്തിപ്പിച്ച് പരിശോധിച്ച സാങ്കൽപ്പിക ആരോഗ്യപരിചരണ റഫറൻസ് ടൂൾ നൽകി. ക്ലിനിക്കൽ പ്രയോജനവും അനുസരണവും ഇപ്പോഴും **സ്ഥിരീകരിച്ചിട്ടില്ല**; ക്ലിനിക്കൽ അല്ലെങ്കിൽ നിയമപരമായ വിലയിരുത്തൽ നടത്തിയിട്ടില്ല. നീക്കം ചെയ്ത കോഡ് ഭാഗം കംപൈൽ ചെയ്തുവെന്ന് അവകാശപ്പെടുന്നില്ല. |
| 07-04: ധനകാര്യ കോഡ് ഭാഗത്തിന് പ്രവർത്തിപ്പിക്കാവുന്ന നടപ്പാക്കലില്ല | [യഥാർത്ഥ Java കോഡ് ഭാഗം](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) പരാമർശിക്കുന്നു `org.mcp`, `SOCCompliantAccessControl`ഉറവിടമോ ബിൽഡ് മാനിഫെസ്റ്റോ ഇല്ലാത്ത ആപ്ലിക്കേഷൻ-നിർദ്ദിഷ്ട പ്രൊവൈഡർമാരെ. | MCP-യിലൂടെ പരിമിതപ്പെടുത്തിയ decimal കണക്കുകൂട്ടലാണ് പകരം നൽകിയത്. അറിയപ്പെടുന്ന ഫലം, പൂജ്യം/പൂർണ സാധ്യതകളും വീണ്ടെടുപ്പും, പരമാവധി എക്സ്പോഷർ, അര സെന്റ് റൗണ്ടിംഗ്, അസാധുവായ ഇൻപുട്ട് എന്നിവ ടെസ്റ്റുകൾ പരിശോധിക്കുന്നു. പഴയ കോഡിന്റെ Java കംപൈലേഷൻ **സ്ഥിരീകരിച്ചിട്ടില്ല**; ഈ മൊഡ്യൂളിൽ പൂർണമായ Java പ്രോജക്റ്റ് ഉണ്ടായിരുന്നില്ല. |
| 07-05: പുനർനിർമിച്ച Playwright, Azure ഉദാഹരണങ്ങൾ പ്രസാധകന്റെ പ്രവർത്തിപ്പിക്കാവുന്ന നടപ്പാക്കലുകളല്ല | [യഥാർത്ഥ ബ്രൗസർ കോഡ്](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) ഉപയോഗിക്കുന്നു `createServer` എന്നതിൽ നിന്ന് `modelcontextprotocol`; [Azure വിഭാഗം](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) നിയന്ത്രിത ഹോസ്റ്റിംഗും `mcp.microsoft.com/v1` നടപ്പാക്കലില്ലാത്ത ഇഷ്ടാനുസൃത റിസോഴ്‌സും അവതരിപ്പിക്കുന്നു. | പകരം പ്രസാധക ഉറവിട ലിങ്കുകളും വ്യക്തമായ പരീക്ഷണ പരിധികളും നൽകി. ഈ [Playwright ഉറവിടം](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) അതിന്റെ യഥാർത്ഥ പാക്കേജ് വ്യക്തമാക്കുന്നു. ഈ [Azure ഉറവിടം](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) സേവന ടൂളുകളെയും റിമോട്ട് ഹോസ്റ്റിംഗിനെയും വേർതിരിക്കുന്നു. രണ്ട് ബാഹ്യ നടപ്പാക്കലുകളും പ്രവർത്തിപ്പിച്ച് പരിശോധിച്ചിട്ടില്ല. |
| 07-06: സജ്ജീകരണ നിർദ്ദേശങ്ങളിൽ പൊരുത്തമില്ലാത്ത പാക്കേജുകളും കാലഹരണപ്പെട്ട ഹോസ്റ്റ് മാർഗനിർദേശവും ഉൾപ്പെടുന്നു | [യഥാർത്ഥ വെൻഡർ ഗൈഡ്](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) VS Code കോൺഫിഗറേഷൻ അയക്കുന്നത് `settings.json`ലേക്കാണ്; 278, 319, 338 വരികളിൽ പഴയ MarkItDown, Playwright, Dev Box പാക്കേജ് പേരുകൾ ഉൾച്ചേർത്തിരിക്കുന്നു. | [പുതുക്കിയ ഗൈഡ്](microsoft-mcp-servers.md) നിലവിലെ ഹോസ്റ്റ് മാർഗനിർദേശത്തിലേക്കും പിൻ ചെയ്ത പ്രസാധക തെളിവുകളിലേക്കും ലിങ്ക് ചെയ്യുന്നു. രേഖപ്പെടുത്തിയിരിക്കുന്ന ശരിയായ ഐഡന്റിറ്റികൾ Python `markitdown-mcp`, npm `@playwright/mcp`എന്നിവയും ഡയറക്ടറിയിൽ പട്ടികപ്പെടുത്തിയിരിക്കുന്ന `@microsoft/devbox-mcp`ഉം ആണ്. ഇൻസ്റ്റലേഷൻ ഇപ്പോഴും **സ്ഥിരീകരിച്ചിട്ടില്ല**; പിൻ ചെയ്യാത്ത ഒറ്റ-ക്ലിക്ക് കമാൻഡുകൾ പകരം വയ്ക്കാതെ നീക്കം ചെയ്തു. |
| 07-07: പഴയ Foundry കമാൻഡ് നിലവിലെ സേവന മാർഗനിർദേശമല്ല | [യഥാർത്ഥ Foundry സജ്ജീകരണം](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) പരീക്ഷണാത്മക Git-അധിഷ്ഠിത നടപ്പാക്കൽ ഇൻസ്റ്റാൾ ചെയ്യുന്നു. | ആ [പ്രസാധക അറിയിപ്പ്](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) ആ വിവരം കാലഹരണപ്പെട്ടതാണെന്ന് വ്യക്തമായി സൂചിപ്പിക്കുകയും റിമോട്ട് പ്രിവ്യൂവിലേക്ക് നയിക്കുകയും ചെയ്യുന്നു. ഗൈഡ് ഇപ്പോൾ ആ വ്യത്യാസം നിലനിർത്തുന്നു. പ്രിവ്യൂ ലഭ്യതയും പ്രോട്ടോക്കോൾ പിന്തുണയും ഇപ്പോഴും **സ്ഥിരീകരിച്ചിട്ടില്ല**. |
| 07-08: ബാഹ്യ സെർവറുകളുടെ വിവരണങ്ങൾ അനുയോജ്യതയും ഫലങ്ങളും അതിരുകടന്ന് അവകാശപ്പെടുന്നു | [യഥാർത്ഥ അവലോകനം](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) അളവുകളില്ലാതെ യഥാർത്ഥ ലോകത്തെ സ്വാധീനം അവകാശപ്പെടുന്നു; [ബ്രൗസർ സംഭവവിവരണം](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) പ്രവർത്തിപ്പിക്കാവുന്ന ആർട്ടിഫാക്റ്റില്ലാതെ, സൃഷ്ടിച്ച ടെസ്റ്റ് ആദ്യ ശ്രമത്തിൽ വിജയിച്ചെന്ന് അവകാശപ്പെടുന്നു. | ഓരോ ബാഹ്യ ഇന്റഗ്രേഷനും ഇപ്പോൾ വ്യക്തമായ **സ്ഥിരീകരിക്കാത്ത** പ്രോട്ടോക്കോൾ/പ്രവർത്തന പരിധിയുണ്ട്. ഉറവിട വിവരണങ്ങൾ കണ്ടെത്തൽ ഫലങ്ങളോ സുരക്ഷാ സർട്ടിഫിക്കേഷനുകളോ അളന്ന ഉൽപ്പാദനക്ഷമതാ തെളിവുകളോ അല്ല. ലഭ്യമല്ലാത്ത SQL ബ്ലോഗ് ഉറവിടാവകാശവും പിന്തുണയില്ലാത്ത സംഭവവിവരണങ്ങളും നീക്കം ചെയ്തു. |

ഇവ ഡോക്യുമെന്റേഷനെയും സാമ്പിൾ പുനരാവർത്തനക്ഷമതയെയും കുറിച്ചുള്ള കണ്ടെത്തലുകളാണ്. ഈ രേഖ
സ്വകാര്യ ദുർബലതാ വിവരങ്ങൾ പ്രസിദ്ധീകരിക്കുകയോ സമഗ്രമായ
സുരക്ഷാ വിലയിരുത്തൽ നടത്തിയെന്ന് അവകാശപ്പെടുകയോ ചെയ്യുന്നില്ല.

## ഉറവിടങ്ങളും പതിപ്പ് പരിശോധനകളും

ഈ [ഏറ്റവും പുതിയ സ്പെസിഫിക്കേഷൻ URL](https://modelcontextprotocol.io/specification/latest)
അവലോകനത്തിനിടെ റീഡയറക്ട് ചെയ്തത് `2026-07-28.md` ലേക്കാണ്. ഈ
[പതിപ്പിട്ട ചേഞ്ച്‌ലോഗ്](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
സ്റ്റേറ്റ്ലെസ് അഭ്യർത്ഥനകൾ, കണ്ടെത്തൽ, ഫല മെറ്റാഡാറ്റ, കാഷെ ഫീൽഡുകൾ,
ടെസ്റ്റുകളിൽ ഉപയോഗിച്ച പിശക്-കോഡ് മാറ്റങ്ങൾ എന്നിവ നിർവചിക്കുന്നു.

ഔദ്യോഗിക Python SDK ടാഗ് `v2.3.0` GitHub-ന്റെ Git reference API വഴി
ഈ കമ്മിറ്റിലേക്ക് പരിഹരിക്കപ്പെട്ടു `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
ഇൻസ്റ്റാൾ ചെയ്ത പാക്കേജ് റിപ്പോർട്ട് ചെയ്ത പതിപ്പ് `2.3.0`ആണ്. രജിസ്ട്രേഷൻ, പ്രോംപ്റ്റ്,
കണ്ടെത്തൽ, ദത്തെടുക്കൽ എന്നിവയ്ക്കുള്ള ഉറവിട ലിങ്കുകൾ [സാമ്പിൾ README-യിൽ ഉണ്ട്](samples/python/README.md).
മേഖലാ ഫിക്‌ചറുകളും ഫോർമുലയും പഠനാവശ്യത്തിനായി പുതുതായി എഴുതിയ കോഡാണ്.

ബാഹ്യ ശേഷികളുടെ വിവരണങ്ങൾ ഈ പ്രസാധക ഉറവിടങ്ങൾ പരിശോധിച്ചാണ് തയ്യാറാക്കിയത്:

| പ്രസാധക ശേഖരം | അവലോകനം ചെയ്ത റിവിഷൻ | ഉറവിടം |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [ഡയറക്ടറി](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) കൂടാതെ [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [പിന്തുണ അവസാനിപ്പിക്കൽ അറിയിപ്പ്](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box, SQL, Microsoft 365 Agents Toolkit എന്നിവയുടെ വിവരണങ്ങൾ അവയുടെ നടപ്പാക്കലുകൾ പരിശോധിച്ചതിന്റെ അടിസ്ഥാനത്തിലല്ല,
Microsoft ഡയറക്ടറിയിൽ നിന്നുള്ള വിവരങ്ങളായി ചൂണ്ടിക്കാണിച്ചിരിക്കുന്നു.
പത്ത് ബാഹ്യ ഇന്റഗ്രേഷനുകളിൽ ഏതെങ്കിലും പ്രവർത്തിപ്പിച്ചുവെന്ന് അവകാശപ്പെടുന്നില്ല.

## പ്രാദേശിക പരിശോധനകൾ വീണ്ടും നടത്തുക

PowerShell-ൽ റിപ്പോസിറ്ററി റൂട്ടിൽ നിന്ന്:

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

രേഖപ്പെടുത്തിയ റണ്ണിൽ, വെർച്വൽ എൻവയോൺമെന്റ് റിപ്പോസിറ്ററിയിൽ കമ്മിറ്റ് ചെയ്യാതെ സെഷൻ ആർട്ടിഫാക്റ്റ്
സ്റ്റോറേജിൽ സൂക്ഷിച്ചു. കമാൻഡുകൾ ആ
എൻവയോൺമെന്റിന്റെ സമ്പൂർണ Python എക്സിക്യൂട്ടബിൾ പാത ഉപയോഗിച്ചു; മുകളിലെ ആപേക്ഷിക പാതയാണ്
കോൺട്രിബ്യൂട്ടർമാർക്ക് തുല്യമായ പ്രവർത്തനരീതി.

| പരിശോധന | നിരീക്ഷിച്ച ഫലം |
| --- | --- |
| റൺടൈം | Windows x64, CPython `3.13.17` |
| പുതിയ ഡിപെൻഡൻസികൾ പുനഃസ്ഥാപിക്കൽ | Exit 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Exit 0; `No broken requirements found.` |
| Python കംപൈലേഷൻ | Exit 0 |
| Pytest | Exit 0; `9 passed` |
| രേഖപ്പെടുത്തിയ ക്ലയന്റ് | Exit 0; താഴെയുള്ള ഫീൽഡുകൾ നിരീക്ഷിച്ചു |
| Markdown ലിന്റ് | Exit 0; CLI `0.24.2`, എഞ്ചിൻ `0.42.2` |

നിരീക്ഷിച്ച ക്ലയന്റ് ഫീൽഡുകൾ (പൂർണ ഔട്ട്പുട്ടല്ല, ഒരു ഭാഗം):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

ഈ [ഇന്റഗ്രേഷൻ ടെസ്റ്റുകൾ](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) തെളിയിക്കുന്നത്:

- കാഷിംഗ് പ്രവർത്തനരഹിതമാക്കി സെർവറിൽ നിന്ന് യഥാർത്ഥ കണ്ടെത്തൽ; തുടർന്ന് ടൈപ്പ് ചെയ്ത
  ശേഷി പരിശോധനകൾ, ടൂളുകൾ, റിസോഴ്‌സുകൾ, പ്രോംപ്റ്റുകൾ.
- രണ്ട് പിന്തുണാ വിഷയങ്ങളും മനുഷ്യ അവലോകന സൂചകങ്ങളും നിശ്ചിത ആരോഗ്യപരിചരണ ഫിക്‌ചറും
  കൂടാതെ `"12.00"` പ്രതീക്ഷിത നഷ്ടത്തിന്റെ ഫലവും.
- പൂജ്യം/പൂർണ നഷ്ട പരിധികളും പരമാവധി എക്സ്പോഷറും ഉൾപ്പെടെ അഞ്ച് ധനകാര്യ പരിധി കേസുകൾ
  കൂടാതെ അര സെന്റിൽ റൗണ്ട്-ഹാഫ്-അപ്പ് പ്രവർത്തനവും.
- അറിയാത്തവയ്ക്കുള്ള വ്യക്തമായ പിശകുകൾ/കാണാതായ ഫിക്‌ചർ ആർഗ്യുമെന്റുകൾക്കും പതിനാലു അസാധുവായ
  ധനകാര്യ മൂല്യങ്ങൾക്കും; അവയിൽ ഫിനൈറ്റ് അല്ലാത്ത, നെഗറ്റീവ്, പരിധിക്കു പുറത്തുള്ള,
  അമിത കൃത്യതയുള്ള, തെറ്റായ തരം, ശാസ്ത്രീയ നോട്ടേഷൻ, അവസാന ന്യൂലൈൻ ഉള്ള ഇൻപുട്ടുകൾ ഉൾപ്പെടുന്നു.
- കാണാതായ റിസോഴ്‌സിനുള്ള JSON-RPC `-32602`.
- വേറിട്ട പ്രോസസായി പ്രവർത്തിപ്പിച്ച പൂർണമായ രേഖപ്പെടുത്തിയ ക്ലയന്റ്.
- ഇനീഷ്യലൈസേഷൻ **ആവശ്യമില്ലാതെ നടത്തിയ അസംസ്കൃത stdio കണ്ടെത്തലും ലിസ്റ്റിങ്ങുകളും**, ആവശ്യമായ ഫലവും
  കാഷെ ഫീൽഡുകളും സെർവർ ഐഡന്റിറ്റി മെറ്റാഡാറ്റയും പിന്തുണയ്ക്കാത്ത പതിപ്പ് പിശകും `-32022`.

അസംസ്കൃത അഭ്യർത്ഥനകൾ ഉയർന്ന തലത്തിലുള്ള ക്ലയന്റിന്റെ സീരിയലൈസേഷനിൽ നിന്ന് സ്വതന്ത്രമാണ്.
ഇത് സമഗ്രമായ പ്രോട്ടോക്കോൾ അനുസരണ പരിശോധനയല്ല.

## സ്വതന്ത്ര Inspector CLI പരിശോധന

2026-12-03-ന് ഔദ്യോഗിക Inspector CLI റിപ്പോർട്ട് ചെയ്ത പതിപ്പ് `2.17.0` ആയിരുന്നു; അത്
പുതിയ സെർവറിന്റെ ടൂളുകൾ വിജയകരമായി പട്ടികപ്പെടുത്തുകയും വിളിക്കുകയും ചെയ്തു **ആധുനിക** മോഡിൽ.
വായന മാത്രമുള്ള സോഴ്‌സ് ചെക്ക്ഔട്ട് ഈ കമ്മിറ്റിലാണെന്ന് സ്ഥിരീകരിച്ചു
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js റിപ്പോർട്ട് ചെയ്തത് `v26.14.0`ആണ്. ഇത് ആ **സോഴ്‌സിൽ നിന്ന് നിർമ്മിച്ച CLI-ക്കുള്ള തെളിവാണ്**,
പ്രസിദ്ധീകരിച്ച npm പാക്കേജിനോ ബ്രൗസർ UI-ക്കോ Inspector ട്രീയുടെ ഓഡിറ്റിനോ അല്ല.

രണ്ട് പ്രവർത്തനങ്ങളും പൂജ്യം എക്സിറ്റ് കോഡ് നൽകി. `tools/list` മൂന്ന് ടൂളുകൾ മടക്കി നൽകി:
`lookup_support_article`, `get_training_case`, കൂടാതെ `estimate_demo_expected_loss`.
വിളിച്ചപ്പോൾ `estimate_demo_expected_loss` തിരികെ ലഭിച്ചത് `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, കൂടാതെ `formula_version="demo-el-v1"`.

താഴെയുള്ള കമാൻഡുകൾ മുകളിലെ അതേ Python എൻവയോൺമെന്റ് ഉപയോഗിക്കുന്നു. സജ്ജമാക്കുക `$node` ഇതിലേക്ക്
Node എക്സിക്യൂട്ടബിൾ, `$inspector` സോഴ്‌സ് ബിൽഡിന്റെ
`clients\cli\build\index.js`ഇതിലേക്ക്, കൂടാതെ `$artifacts` നിലവിലുള്ള സ്വകാര്യ താൽക്കാലിക
ഡയറക്ടറിയിലേക്ക്; അതിൽ `inspector-client.json` ഉൾപ്പെടണം, അതോടൊപ്പം `{}`ഉം ഉണ്ടായിരിക്കണം. കോൺഫിഗും നിലയും
മറ്റൊരു ഉപയോക്താവിന്റെ Inspector കോൺഫിഗറേഷനിലല്ല, ആ താൽക്കാലിക ഡയറക്ടറിയിലാണ് സൂക്ഷിക്കുന്നത്.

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

`--tool-args-json` decimal ഇൻപുട്ടുകളെ സ്ട്രിങ്ങുകളായി നിലനിർത്തുന്നു; ആശ്രയിക്കുന്നത്
കീ-/മൂല്യ പരിവർത്തനത്തിലല്ല. ഓരോ കമാൻഡും അതിന്റേതായ stdio സെർവർ പ്രോസസ് ആരംഭിക്കുന്നു.
രേഖപ്പെടുത്തിയ റണ്ണിൽ പൂർണ ഫല JSON ഫയലുകളും അതിനോടു പൊരുത്തപ്പെടുന്ന
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`യും
`module07-inspector-loss.stderr.log` ഉം സെഷൻ ആർട്ടിഫാക്റ്റ് സ്റ്റോറേജിൽ സൂക്ഷിച്ചു. പാഴ്സ് ചെയ്ത
ഫലങ്ങളിൽ കൃത്യമായി മൂന്ന് ടൂളുകളും വിജയകരമായ സാങ്കൽപ്പിക
പ്രതീക്ഷിത നഷ്ട ഫലവും ഉണ്ടെന്ന് പരിശോധിച്ചു: `"12.00"`.

ഇത് പ്രാദേശിക സെർവറിനുള്ള ക്രോസ്-ക്ലയന്റ് തെളിവ് നൽകുന്നു മാത്രം. ഇത് പരിശോധിക്കാത്തത്
ബാഹ്യ ഇന്റഗ്രേഷനുകൾ, HTTP, UI പ്രവർത്തനങ്ങൾ, അല്ലെങ്കിൽ പൂർണ പ്രോട്ടോക്കോൾ അനുസരണം എന്നിവയാണ്.

## പരിമിതികളും തുടർ പരിശോധനയും

**സ്ഥിരീകരിക്കാത്ത:** HTTP ട്രാൻസ്‌പോർട്ടും ഹെഡറുകളും, റിമോട്ട് OAuth/ഓതറൈസേഷനും ക്ലൗഡ്
വിന്യാസവും ബ്രൗസർ പ്രവർത്തനങ്ങളും EHR/ഡാറ്റാബേസ് ഇന്റഗ്രേഷനുകളും പ്രൊവൈഡർ കോളുകളും,
ക്ലിനിക്കൽ ഫലപ്രാപ്തിയും റിസ്ക് മോഡലിന്റെ സാധുതയും അനുസരണവും ബാഹ്യ സെർവർ
റിവിഷനുകളും Windows അല്ലാത്ത പ്രവർത്തനവും CPython ഒഴികെയുള്ള റൺടൈം പതിപ്പുകളും
`3.13.17`ഇവയൊന്നും പ്രാദേശിക ഫിക്‌ചർ ടെസ്റ്റുകൾക്ക് ആവശ്യമായിരുന്നില്ല, അവയിൽ പരിശോധിച്ചതുമില്ല.

ഡിപെൻഡൻസികൾക്ക് നേരിട്ടുള്ള പതിപ്പ് പിൻകളുണ്ട്; പൂർണമായ ട്രാൻസിറ്റീവ് ലോക്ക്ഫയൽ ഇല്ല.
ഭാവിയിലെ പാക്കേജ് ലഭ്യതയ്ക്കും ഭാവിയിലെ ശുദ്ധമായ പുനഃസ്ഥാപനങ്ങൾക്കും പുതിയ തെളിവുകൾ ആവശ്യമാണ്.
ഈ പരിശോധനകൾ വിജയിച്ചതുകൊണ്ട് ഭാവിയിലും പുതുമയോ സുരക്ഷയോ ഉറപ്പാകുന്നില്ല.

പരിശോധനാ കരാറിൽ ഉൾപ്പെടുന്നത് `requirements-test.txt`യും മുകളിലെ pytest
കമാൻഡും രേഖപ്പെടുത്തിയ ക്ലയന്റ് കമാൻഡുമാണ്. ഇത് ഏകോപന ചുമതലയുള്ള റൂട്ട്-CI ഉടമയ്ക്ക്
നൽകി; ഈ മൊഡ്യൂളിൽ മാത്രം നടത്തിയ മാറ്റം റൂട്ട് വർക്ക്ഫ്ലോകൾ തിരുത്തുന്നില്ല
അല്ലെങ്കിൽ ആ വർക്ക്ഫ്ലോകൾ പ്രവർത്തിപ്പിച്ചുവെന്ന് അവകാശപ്പെടുന്നില്ല.

സാധാരണ ഓട്ടോമേറ്റഡ് പുനർവിവർത്തനം ആവശ്യമായ ഇംഗ്ലീഷ് മാറ്റങ്ങൾ:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, കൂടാതെ
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
ഇവിടെയുള്ള ഫയലുകളൊന്നും `translations/` അല്ലെങ്കിൽ `translated_images/` എന്നതിനു കീഴിൽ മാറ്റിയിട്ടില്ല.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->