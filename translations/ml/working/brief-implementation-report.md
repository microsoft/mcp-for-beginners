# പ്രൊഡക്ഷൻ വിടവുകളുടെ സംക്ഷിപ്ത റിപ്പോർട്ട്: നടപ്പാക്കൽ റിപ്പോർട്ട്

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**റിപ്പോർട്ട് തീയതി:** 2026-12-05.
**സംക്ഷിപ്ത റിപ്പോർട്ട്:** "തുടക്കക്കാർക്കുള്ള MCP: നിലവിലെ കോഴ്‌സ് പ്രൊഡക്ഷൻ നിലവാരത്തിലെത്താതെ നിൽക്കുന്ന ഭാഗങ്ങൾ",
ഓഡിറ്റ് ചെയ്തത് `063e064` സ്ഥിരമായ 2026-07-28 പരിഷ്കരണവുമായി താരതമ്യം ചെയ്ത്.
**ബ്രാഞ്ചിന്റെ അടിസ്ഥാനം:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**പരിധി:** മൊഡ്യൂളുകൾ 00–12-ലെ ഇംഗ്ലീഷ് ഉറവിടങ്ങൾ, റൂട്ട് രേഖകൾ, CI. ഇതിന് കീഴിലുള്ള ഒരു ഫയലും
`translations/` അല്ലെങ്കിൽ `translated_images/` തിരുത്തിയിട്ടില്ല.

> [!NOTE]
> ഈ റിപ്പോർട്ട്, ഇവിടെയുള്ള തുറന്ന വിടവുകളെക്കുറിച്ചുള്ള പ്രസ്താവനകളെ അസാധുവാക്കുന്നു:
> [2026-07-28-ലെ മൈഗ്രേഷൻ ഇൻവെന്ററി](mcp-2026-07-28-migration.md) ഇരുവരും
> വിയോജിക്കുന്നിടത്ത്. തീയതി രേഖപ്പെടുത്തിയ ഓഡിറ്റ് ചരിത്രമായി ആ ഇൻവെന്ററി മാറ്റമില്ലാതെ സൂക്ഷിക്കുന്നു.

## ഫലങ്ങൾ എങ്ങനെ വായിക്കാം

**നഷ്ടമായിരുന്ന ക്ലയന്റ്/സെർവർ ഗേറ്റ് ഇപ്പോൾ നടപ്പാക്കിയിട്ടുണ്ട്.** പ്ലാൻ പൊരുത്തപ്പെടുത്തൽ
ഡിസംബർ 5-ന് നടത്തിയ പരിശോധനയിൽ യഥാർത്ഥ ഗേറ്റ് സെർവറുകൾ മാത്രമാണ് പരിശോധിച്ചതെന്ന് കണ്ടെത്തി. തുടർനടപടി
അപ്‌സ്ട്രീമിൽ ആവശ്യമായ 32 ക്ലയന്റ് സാഹചര്യങ്ങളും ഒരു നെഗറ്റീവ് ക്ലയന്റും ചേർക്കുന്നു;
തെളിവുകൾ നിലനിർത്തി. 36 മാട്രിക്സ് വരികളും താഴെപ്പറയുന്ന പഠന/ഫിക്‌ചർ
മാനദണ്ഡങ്ങൾ പ്രകാരം OK ആണ്; ഇത് പ്രൊഡക്ഷൻ-തയ്യാറെടുപ്പിന്റെ സർട്ടിഫിക്കേഷനല്ല. അഞ്ച് അടിസ്ഥാന
സെർവർ പരാജയങ്ങൾ പരിഹരിച്ചു; **29 എണ്ണം ഇപ്പോഴും വ്യക്തമായി അടിസ്ഥാനമായി രേഖപ്പെടുത്തിയിരിക്കുന്നത് നടപ്പാക്കിയിട്ടില്ലെന്നാണ്
പാഠത്തിന്റെ പരിധിയിൽ**.

- **പരിശോധിച്ചത്** പരിശോധിച്ച പെരുമാറ്റത്തെ ചെക്ക്-ഇൻ ചെയ്ത ടെസ്റ്റ് ഉൾക്കൊള്ളുകയും താഴെപ്പറയുന്ന
  പരിസരത്തിൽ അത് വിജയിക്കുകയും ചെയ്തുവെന്നാണ് അർത്ഥം.
- **പഠിപ്പിച്ചത്** പാഠം നിയമം വിശദീകരിക്കുന്നു, എന്നാൽ കോഴ്‌സിലെ ഒരു മാതൃകയ്ക്കും അതിനായി
  പ്രവർത്തിപ്പിക്കാവുന്ന സാഹചര്യമില്ല എന്നാണ് അർത്ഥം. കാരണം പ്രസ്താവിച്ചിട്ടുണ്ട്.
- **സ്ഥിരീകരിക്കാത്തത്** കാരണം സഹിതം നടത്താത്ത പരിശോധന എന്നാണ് അർത്ഥം.
- വിടവ് മാട്രിക്സിലെ OK നില, സംക്ഷിപ്ത റിപ്പോർട്ടിൽ ശുപാർശ ചെയ്ത നടപടി
  നടപ്പാക്കിയെന്നും അതിന്റെ ഫിക്‌ചറോ ടെസ്റ്റോ വിജയിച്ചെന്നും സൂചിപ്പിക്കുന്നു. ഇത് കോഴ്‌സിലെ എല്ലാ
  നടപ്പാക്കലുകൾക്കും സർട്ടിഫിക്കേഷൻ നൽകുന്നില്ല.

## പരിസരം

| ഉപകരണം | ഉപയോഗിച്ച പതിപ്പ് | റിപ്പോസിറ്ററിയിലെ ലക്ഷ്യ പതിപ്പ് |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (ബിൽഡ് മെഷീനിൽ ലഭ്യമല്ല; കൃത്യമായ പാച്ചിൽ സ്ഥിരീകരിക്കാത്തത്) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| അപ്‌സ്ട്രീം അനുരൂപത | `@modelcontextprotocol/conformance@0.2.0-alpha.12` ൽ `c37eec8` | കാണുക [അനുരൂപതാ പിൻ](#open-decisions-and-defaults) |

പ്രാദേശികമായി നടത്തിയ എല്ലാ റണ്ണുകളും Windows 11-ലായിരുന്നു. പാക്കേജ് പുനഃസ്ഥാപനത്തിന് ഒരു ആന്തരിക മിറർ ഉപയോഗിച്ചതിനാൽ,
പൊതു npm അല്ലെങ്കിൽ PyPI പുനഃസ്ഥാപനം സ്ഥിരീകരിക്കാത്തതാണ്.

മുകളിലെ പ്രാദേശിക പരിസരം ഇതിൽനിന്ന് വ്യത്യസ്തമാണ്:
[നിരീക്ഷിച്ച GitHub Actions റണ്ണുകൾ](#observed-github-actions).
[തീയതിയുള്ള റിമോട്ട് നിരീക്ഷണങ്ങൾ](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
ക്രെഡൻഷ്യലുകളോ ടൂൾ കോളുകളോ ഇല്ലാതെ അതേ Python ക്ലയന്റാണ് ഉപയോഗിച്ചത്.

## വിഭാഗം 10-ന്റെ പുനരാവർത്തനം

| കമാൻഡ് | ഫലം |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 ടെസ്റ്റുകൾ OK; localhost/127.0.0.1 Origin അംഗീകരിക്കുകയും ബാഹ്യ-Origin നിരസിക്കുകയും ചെയ്യുന്നത് ഉൾപ്പെടെ |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 ടെസ്റ്റുകൾ OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 വിജയിച്ചു |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 വിജയിച്ചു |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 വിജയിച്ചു |

റിമോട്ട് നിരീക്ഷണത്തിലെ മാറ്റങ്ങൾക്കുശേഷം ഡിസംബർ 5-ന് അഞ്ച് കമാൻഡുകളും വീണ്ടും പ്രവർത്തിപ്പിച്ചു.
loopback-Origin മാറ്റത്തിനുശേഷം 3.17 പ്രോട്ടോക്കോൾ ടെസ്റ്റുകളും അപ്‌സ്ട്രീം
സെർവർ റണ്ണുകളും വീണ്ടും നടത്തി: പാഠത്തിലെ സെർവറിന് 29 അറിയാവുന്ന, 0 അപ്രതീക്ഷിത, 0 പഴകിയ
അടിസ്ഥാന പരിശോധനകളുണ്ട്; റഫറൻസ് ഫിക്‌ചർ അടിസ്ഥാനമൊന്നും കൂടാതെ ആവശ്യമായ 37 സാഹചര്യങ്ങളും വിജയകരമായി പൂർത്തിയാക്കി. വിപുലീകരിച്ച മൈഗ്രേഷൻ സ്യൂട്ട് പ്രത്യേകം
വിജയകരമായി പൂർത്തിയാക്കിയത് **25 ടെസ്റ്റുകൾ,
21 ഉപടെസ്റ്റുകൾ**; അതിലെ അഞ്ച് നിരീക്ഷണ ടെസ്റ്റുകൾ loopback അല്ലെങ്കിൽ ഫ്രീസ് ചെയ്ത ഫ്രെയിമുകൾ മാത്രമാണ് ഉപയോഗിക്കുന്നത്.

3.18 HTTP readiness probe, ആദ്യ തണുത്ത റൺ സമയത്ത് ഇനി ടൈംഔട്ടാകില്ല. പരിഹാരം
ഇതിലാണ് [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
ഒരു അസർഷനും ദുർബലപ്പെടുത്തിയിട്ടില്ല.

### മാതൃകാ CIയും ഭാഷാ സ്യൂട്ടുകളും

മാതൃകാ റണ്ണർ [`samples_ci.py`](../../../.github/scripts/samples_ci.py)ആണ്; ഇത് നിയന്ത്രിക്കുന്നത്
ആണ് [`samples.json`](../../../.github/samples.json). അതിന്റെ സ്വന്തം യൂണിറ്റ് ടെസ്റ്റുകൾ വിജയിച്ചു (55 OK,
റിമോട്ട് ക്യാപ്ചറിൽ മാറ്റമുണ്ടാകുമ്പോൾ ഓഫ്‌ലൈൻ മൈഗ്രേഷൻ സ്യൂട്ട് തിരഞ്ഞെടുക്കുന്നതും ഉൾപ്പെടെ).
ഇവ ഓരോ സ്യൂട്ടിന്റെയും ഫലങ്ങളാണ്; കോഴ്‌സ് മുഴുവനിലെയും വിജയനിരക്കല്ല.

| ഇക്കോസിസ്റ്റം | ഫലം | നടത്തിയില്ല, കാരണം |
| --- | --- | --- |
| npm (TypeScript) | വിജയം | ഒന്നുമില്ല |
| pip (Python) | വിജയം | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` സ്ഥിരീകരിക്കാത്തത് (AI Toolkit ഹോസ്റ്റ് ആവശ്യമാണ്). മൊഡ്യൂൾ 05-ന്റെ സ്യൂട്ട് കമാൻഡ് വിജയിക്കുന്നു (33 വിജയിച്ചു), എന്നാൽ മിറർ പിന്നിലായതിനാൽ അതിന്റെ CI ഇൻസ്റ്റാളേഷൻ സ്ഥിരീകരിക്കാത്തതാണ് `openai==3.61.0`, അപ്‌സ്ട്രീം Dependabot പിൻ |
| NuGet (.NET) | വിജയം | ഒന്നുമില്ല |
| Maven (Java) | വിജയം | ഒന്നുമില്ല |
| Cargo (Rust) | വിജയം | `03-llm-client` കൂടാതെ `06-http-streaming` HTTP സെർവറിന് ഒരു C കംപൈലർ ആവശ്യമാണ് `ring`/`aws-lc-sys`; ഈ മെഷീനിൽ സ്ഥിരീകരിക്കാനായില്ല |
| അപ്‌സ്ട്രീം അനുരൂപത | പ്രാദേശികമായി തുടർന്നു നടത്തിയ റണ്ണുകൾ: ആവശ്യമായ 32 ക്ലയന്റ് സാഹചര്യങ്ങൾ വിജയിച്ചു (402 പരിശോധനകൾ); ആവശ്യമായ 37 ഫിക്‌ചർ-സെർവർ സാഹചര്യങ്ങൾ വിജയിച്ചു; രണ്ട് നെഗറ്റീവ് നിയന്ത്രണങ്ങളും പ്രതീക്ഷിച്ചതുപോലെ പരാജയപ്പെട്ടു; അടിസ്ഥാന സെർവറിൽ 29 അറിയാവുന്ന, 0 അപ്രതീക്ഷിത, 0 പഴകിയ പരാജയങ്ങളുണ്ട് | നേരത്തെയുള്ള GitHub Actions-ൽ `def2bac38` സെർവറുകൾ മാത്രമാണ് ഉൾപ്പെട്ടിരുന്നത്; 34 അടിസ്ഥാന പരാജയങ്ങൾ ഉണ്ടായിരുന്നു; തുടർനടപടിക്ക് ഇത് സാക്ഷ്യപ്പെടുത്തുന്നില്ല |

സാധാരണമായ ഒരു `pytest` ഉപയോഗിച്ച് `05-AdvancedTopics` ലാബ് ഫോൾഡറുകൾ ശേഖരിക്കാൻ
ആവർത്തിച്ച് തിരഞ്ഞിരുന്നു; അവിടെ `client.py` യും `server.py` പേരുകൾ തമ്മിൽ കൂട്ടിമുട്ടുന്നു.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) ഇപ്പോൾ അതിന്റെ പരിധി
മൊഡ്യൂൾ സ്യൂട്ടിലേക്കാണ്; CI കമാൻഡുമായി പൊരുത്തപ്പെടുന്നു. ലാബുകൾക്ക് അവരുടേതായ
`unittest` കമാൻഡുകളുണ്ട്.

### നിരീക്ഷിച്ച GitHub Actions

ആ [അനുരൂപതാ റൺ](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
വിജയകരമായി പൂർത്തിയായി **2026-12-05-ന് 01:58:02 UTC-ന്** ക്കായി
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. അതിന്റെ ലോഗുകളിൽ കാണുന്നത്:

- അടിസ്ഥാന സെർവർ: അടിസ്ഥാനമായി രേഖപ്പെടുത്തിയ 34 അറിയാവുന്ന പരാജയങ്ങൾ, 0 അപ്രതീക്ഷിതം, 0 പഴകിയത്.
- ഫിക്‌ചർ സെർവർ: ആവശ്യമായ പരിശോധനകളിൽ പരാജയങ്ങളില്ല.
- നെഗറ്റീവ് ഫിക്‌ചർ: പ്രതീക്ഷിച്ച മൂന്ന് പതിപ്പ് പരിശോധനകളിൽ മാത്രം exit 1.

ആ [മാതൃകാ CI റൺ](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
അതേ പരിഷ്കരണത്തിനായി വിജയകരമായി പൂർത്തിയായി **2026-12-05-ന് 02:08:12 UTC-ന്**:
എല്ലാ **58 ജോലികളും** വിജയിച്ചു (തിരഞ്ഞെടുപ്പും 57 മാതൃകാ ജോലികളും). ഇതിൽ ഉൾപ്പെടുന്നത്
TypeScript ഓത് ടെസ്റ്റുകൾ, wire ഡ്രൈവറുകൾ, Python/.NET കരാറുകളും Java/Rust സ്യൂട്ടുകളും.
വർക്ക്ഫ്ലോ പ്രവർത്തിച്ചത് `ubuntu-24.04`; പുതുതായി ചേർത്ത ഓഫ്‌ലൈൻ റിമോട്ട്-നിരീക്ഷണ ടെസ്റ്റുകൾ ഉൾപ്പെടെ, പാഠം 3.20-ലെ അഞ്ച് ഭാഷാ ജോലികളും
വിജയിച്ചു. ഇവ വർക്ക്ഫ്ലോ-ജോലികളുടെ ഫലങ്ങളാണ്;
കോഴ്‌സ് മുഴുവനിലെയും ടെസ്റ്റ്-കേസ് വിജയനിരക്കല്ല.

ഈ റണ്ണുകൾ ഇവിടെ നൽകിയിരുന്ന മുൻകാല തെളിവുകൾക്ക് പകരമാണ്: `da9ffd081`, റിപ്പോർട്ടിലെ
മുമ്പത്തെ Linux സ്ഥിരീകരണം കാത്തിരിക്കുന്നതിനെക്കുറിച്ചുള്ള മുന്നറിയിപ്പും ഉൾപ്പെടെ. ഇവ പ്രസ്താവിച്ച പരിഷ്കരണത്തിന് മാത്രമേ സാക്ഷ്യം നൽകൂ;
ക്യൂവിലുള്ള ജോലിയോ മുൻ പരിഷ്കരണത്തിലെ വിജയമോ പുതിയൊരു കമ്മിറ്റിന് സർട്ടിഫിക്കേഷൻ നൽകുന്നില്ല.

### അനുരൂപതാ തുടർനടപടി, ഡിസംബർ 5

പുതിയ [ക്ലയന്റ് ഗേറ്റ്](../.github/conformance/README.md#sdk-client-and-negative-client)
പരാജയങ്ങൾക്ക് അടിസ്ഥാന രേഖയില്ല. ആവശ്യമായ 32 സാഹചര്യങ്ങളും വിജയിച്ചു; അവയിൽ ഉൾപ്പെടുന്നത്
issuer-നെഗറ്റീവ് സാഹചര്യങ്ങൾ, scope ഘട്ടവർധന, മെറ്റാഡാറ്റ, ഹെഡർ മിററിംഗ്, MRTR എന്നിവയാണ്.
കൂടുതൽ ഏഴ് വിവരാത്മക സാഹചര്യങ്ങൾ ഈ ഡ്രൈവർ പിന്തുണയ്ക്കാത്തവയെന്ന് വ്യക്തമായി രേഖപ്പെടുത്തിയിട്ടുണ്ട്;
അവയുടെ അപ്‌സ്ട്രീം പരാജയങ്ങൾ പ്രത്യേകം നിലനിർത്തിയിട്ടുണ്ട്.

മെറ്റാഡാറ്റ ഇല്ലാത്ത ക്ലയന്റ് പരാജയപ്പെടുന്നത്
`request-metadata:sep-2575-client-populates-meta`മാത്രമാണ്. ഏഴ് റണ്ണർ ടെസ്റ്റുകൾ
ഫലങ്ങൾ ഇല്ലാത്തത്, അപ്രതീക്ഷിത വിജയങ്ങൾ, തെറ്റായ പരാജയങ്ങൾ എന്നിവ പരിശോധിക്കുന്നു. രണ്ട് യഥാർത്ഥ-ഗേറ്റ്‌വേ ടെസ്റ്റുകൾ പരിഹരിച്ച subscription stream-ഉം identity metadata-യും
പരിശോധിക്കുന്നു. §10-ലെ അഞ്ച് കമാൻഡുകളും മാറ്റങ്ങൾക്കുശേഷം രേഖപ്പെടുത്തിയ വിജയഎണ്ണങ്ങൾ നിലനിർത്തുന്നു.
ആണ്.

buffered listen പ്രതികരണങ്ങൾ പരിഹരിച്ചതിനും, replica പതിപ്പ് മെറ്റാഡാറ്റ ചേർത്തതിനും,
3.17 HTTP ഭാഷാ പോർട്ടുകളിൽ loopback-only Origins അനുവദിച്ചതിനും ശേഷം, അടിസ്ഥാന പരാജയങ്ങൾ 34-ൽ നിന്ന് 29 ആയി കുറഞ്ഞു.
ആണ്.
ശേഷിക്കുന്ന ഓരോ ഇനവും ഇങ്ങനെ ലേബൽ ചെയ്തിട്ടുണ്ട്: `not implemented in lesson scope`;
രണ്ട്-ടൂൾ ബാസ്‌കറ്റ് മാതൃകയിൽ ആ അപ്‌സ്ട്രീം ഫിക്‌ചർ ശേഷികൾ ലഭ്യമല്ല.
വേറിട്ട്, പൂർണ്ണ റഫറൻസ് ഫിക്‌ചർ അടിസ്ഥാനരേഖയില്ലാതെ ആവശ്യമായ 37 സെർവർ സാഹചര്യങ്ങളും വിജയിക്കുന്നു.
ഈ ഫിക്‌ചർ ഫലം പാഠത്തിലെ മാതൃകയ്ക്ക് സർട്ടിഫിക്കേഷൻ നൽകുന്നില്ല.

പിൻ ചെയ്ത `json-schema-ref-no-deref` ക്ലയന്റ് mock-ന് വ്യക്തമായി
തിരഞ്ഞെടുത്ത പഴയ lifecycle ആവശ്യമാണ്. അതിന്റെ വിജയം സുരക്ഷിതമായ `$ref` കൈകാര്യം ചെയ്യലിനെയാണ് തെളിയിക്കുന്നത്; ജൂലൈയിലെ wire
പിന്തുണയെയല്ല. ഡ്രൈവർ ഈ ഒഴിവാക്കൽ മറ്റ് wire തെളിവുകൾക്കൊപ്പം രേഖപ്പെടുത്തുന്നു.

## പുതുക്കിയ വിടവ് മാട്രിക്സ്

ഓരോ വരിയിലും ആ മേഖലക്കായി സംക്ഷിപ്ത റിപ്പോർട്ടിലെ വാചകം അതേപടി സൂക്ഷിക്കുന്നു. റിപ്പോർട്ടിലെ വരി നമ്പറുകൾ
ഓഡിറ്റ് ചെയ്ത കമ്മിറ്റിനെയാണ് സൂചിപ്പിക്കുന്നത്.

| സ്പെക് മേഖല | മുമ്പ് | ഇപ്പോൾ | തെളിവ് | ശേഷിക്കുന്ന തടസ്സം |
| --- | --- | --- | --- | --- |
| ആധുനിക അഭ്യർത്ഥന എൻവലപ്പ്, പതിപ്പ് പിശകുകൾ | OK | OK | വ്യാഖ്യാനിച്ച എൻവലപ്പ് [ആദ്യ സെർവർ](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) പരിശോധനകളിൽ `-32022` ഉൾപ്പെടുത്തി `supported`/`requested` | ഒന്നുമില്ല |
| ക്ലയന്റ് ആദ്യം കണ്ടെത്തണമോ? | തെറ്റാണ് | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) ഇപ്പോൾ "ഈ ക്ലയന്റ് ആദ്യം കണ്ടെത്തുന്നു" എന്ന് പറയുന്നു; സാധുവായ രണ്ട് ആദ്യ അഭ്യർത്ഥനകളും കാണിക്കുന്നു; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) ആയയ്ക്കുന്നു `tools/list` അഞ്ച് ഭാഷകളിലും ആദ്യ ആധുനിക അഭ്യർത്ഥനയായി | ഒന്നുമില്ല |
| തിരിച്ചറിയൽ ഫീൽഡുകളും ഓത്‌ന്റിക്കേഷനും | പൊരുത്തക്കേട് | OK | [Security](../02-Security/README.md) യും [Core Concepts](../01-CoreConcepts/README.md) യും യോജിക്കുന്നു: തിരിച്ചറിയൽ ഒരു SHOULD ആണ്, കൂടാതെ മാതൃകാ സമ്പ്രദായവുമാണ്. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | ഒന്നുമില്ല |
| Stdio അനുയോജ്യതയും fallback-ഉം | മേൽപ്പറപ്പ് | OK | ഫ്രീസ് ചെയ്ത peer-കൾ [പാഠം 3.20-ൽ](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 ടെസ്റ്റുകൾ; റിമോട്ട്-നിരീക്ഷണ സുരക്ഷാ പരിശോധനകളും ഉൾപ്പെടുന്നു) കൂടാതെ TypeScript, C#, Rust, Java പോർട്ടുകളും. അനുമതി പിശകുകൾ fallback-ിൽ നിന്ന് വേർതിരിച്ചിരിക്കുന്നു | റിമോട്ട് നിരീക്ഷണങ്ങൾ ഹോസ്റ്റ് ചെയ്ത ജൂലൈ പിന്തുണയ്ക്ക് സാക്ഷ്യം നൽകുന്നില്ല |
| സെഷനുകളില്ല; സെർവർ നൽകുന്ന ഹാൻഡിലുകൾ | OK | OK | ഇതിലെ "Claim ticket" എന്ന പദപ്രയോഗം [3.17](../03-GettingStarted/17-stateless-core/README.md); കോളർ A-യുടെ ഹാൻഡിൽ കോളർ B-യ്ക്ക് നിരസിക്കുന്നു [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | ഒന്നുമില്ല |
| ആവശ്യമായ HTTP ഹെഡറുകളും കാലഹരണപ്പെട്ട GET-ഉം | OK | OK | നെഗറ്റീവ് ഹെഡർ സാഹചര്യങ്ങൾ വീണ്ടും ഉപയോഗിച്ചു [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), ഉൾപ്പെടെ `test_tools_list_without_mcp_name_passes` | ഒന്നുമില്ല |
| ഇഷ്ടാനുസൃത പാരാമീറ്റർ മിററിംഗും ഗേറ്റ്‌വേ നയവും | മേൽപ്പറപ്പ് | OK | [ഗേറ്റ്‌വേ ലാബ്](../05-AdvancedTopics/mcp-gateway-policy/README.md): രഹസ്യവിവരമില്ലാത്തവയെ വ്യാഖ്യാനിച്ചു `region`, സാധുവായ/അസാധുവായ വ്യാഖ്യാനങ്ങൾ, ബോഡി പൊരുത്തക്കേട്; Python (44 ടെസ്റ്റുകൾ) കൂടാതെ [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | ഐച്ഛിക APIM നയം തത്സമയ ഗേറ്റ്‌വേയിൽ പ്രയോഗിച്ചിട്ടില്ല (സ്ഥിരീകരിക്കാത്തത്; പണമടച്ചുള്ള വിഭവങ്ങളില്ല) |
| SSE പ്രതികരണം നഷ്ടപ്പെടൽ, വീണ്ടും ശ്രമങ്ങൾ | മേൽപ്പറപ്പ് | OK | ഗേറ്റ്‌വേയുടെ പ്രതികരണം നഷ്ടപ്പെടുന്ന ടെസ്റ്റുകൾ (പുതിയ അഭ്യർത്ഥന ID ഉപയോഗിച്ച് എഴുത്ത് ആവർത്തിക്കുന്നില്ല); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [തത്സമയ ട്രേസുകൾ](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | തത്സമയ ട്രേസുകൾ ഇൻ-മെമ്മറി ട്രാൻസ്‌പോർട്ടുകളാണ് ഉപയോഗിക്കുന്നത് |
| Subscription-കളും അഭ്യർത്ഥന അറിയിപ്പുകളും | മേൽപ്പറപ്പ് | OK | [പാഠം 3.19](../03-GettingStarted/19-subscriptions/README.md): ack, filter, subscription ID, വേർപെടുത്തി വീണ്ടും കേൾക്കൽ, `test_graceful_close_then_relisten_and_refetch`; [wire recorder](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Python മാത്രം |
| കാഷെ ഫീൽഡുകളും സ്ഥിരമായ tools ക്രമവും | OK | OK | 3.17 പരിശോധനകൾ; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | ഒന്നുമില്ല |
| സ്വകാര്യ കാഷെ, pagination, prompt-cache ചെലവ് | മേൽപ്പറപ്പ് | OK | [Caching lab](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: തണുത്ത/ചൂടുള്ള/കാലഹരണപ്പെട്ട എണ്ണങ്ങൾ, വ്യത്യസ്ത cursor-കൾ, കോളർ മാറ്റം, ഒരു `listChanged` invalidate ചെയ്യൽ; MRTR ഒരിക്കലും കാഷ് ചെയ്യില്ല; prompt-prefix സ്ഥിരത പ്രത്യേകം അളക്കുന്നു); [TypeScript പോർട്ട്](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Prompt-prefix സ്ഥിരത provider കാഷെ ഹിറ്റുകളിലല്ല, ബൈറ്റുകളിലാണ് അളക്കുന്നത് |
| റിസോഴ്‌സ്, റിസർവ്ഡ് പിശകുകൾ | OK | OK | ഇതിലെ പിശകുകളുടെ ദ്രുതസൂചിക [2026-07-28 ഗൈഡിൽ](../01-CoreConcepts/mcp-2026-07-28.md) ഉൾക്കൊള്ളുന്നത് `-32021`, പഴയ സെർവർ `-32002` റിസർവ്ഡ് ശ്രേണി എന്നിവയാണ് | ഒന്നുമില്ല |
| നീക്കം ചെയ്ത രീതികളും ഒഴിവാക്കപ്പെട്ട Logging-ഉം | OK | OK | റഫറൻസ് കാർഡിലെ ലോഗ്-ലെവൽ കുറിപ്പ്; `ping` ഒപ്പം `logging/setLevel` തിരിച്ചുവരവ് `404` കൂടെ `-32601` ഇതിൽ [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | ഒന്നുമില്ല |
| MCP ഹോപ്പിലെ ട്രേസ് പ്രചരണം | SHALLOW | OK | ഗേറ്റ്‌വേ ടെസ്റ്റുകളിലെ W3C `traceparent`/`tracestate`/`baggage` അസെർ‌ഷനുകൾ; രണ്ട് പ്രോസസ്സുകളിലുടനീളമുള്ള പരസ്പരം ബന്ധിപ്പിച്ച ട്രേസുകൾ [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | എക്‌സ്‌പോർട്ടർ ബാക്കെൻഡ് പ്രവർത്തിപ്പിക്കുന്നില്ല |
| MRTR, `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) അജ്ഞാത മൂല്യം നിരസിക്കുന്നു; “ഇല്ലാത്തത് സമ്പൂർണ്ണം എന്നാണ് അർത്ഥം” എന്നത് മുൻപുള്ള പിയറുകൾക്ക് മാത്രമായി പരിമിതപ്പെടുത്തുന്നു | ഒന്നുമില്ല |
| URL-മോഡ് എലിസിറ്റേഷൻ | SHALLOW | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): കൃത്യമായ ലക്ഷ്യസ്ഥാനം, സമ്മതം, പ്രീഫെച്ച് ഇല്ല, ഫ്രെയിമുകളിൽ രഹസ്യവിവരങ്ങളില്ല, ഫലത്തിനായി വീണ്ടും ശ്രമിക്കൽ, ഇല്ല `elicitation/complete`; Java-യുമായുള്ള സമാനത [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | ബ്രൗസർ ഒന്നും ആരംഭിക്കുന്നില്ല; ലക്ഷ്യസ്ഥാനം ഒരു ലൂപ്പ്ബാക്ക് ഫിക്‌ചറാണ് |
| റൂട്ടുകൾ/അനുയോജ്യതാ ആശയങ്ങളായ സാമ്പ്ലിംഗ് | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) അതിന്റെ URL-ഉം റീഡയറക്ടും നിലനിർത്തുന്നു; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) വ്യക്തമായി നൽകിയ ആർഗ്യുമെന്റുകൾക്കാണ് മുൻഗണന നൽകുന്നത്; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) “ഒരു മോഡലിനെ നേരിട്ട് വിളിക്കുക” എന്നതാണ് | ഒന്നുമില്ല |
| പൊതുവായ എക്സ്റ്റൻഷൻ ചർച്ച | SHALLOW | OK | ഇതിൽ എക്സ്റ്റൻഷനോടെയും അല്ലാതെയും ഒരേ അഭ്യർത്ഥന [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) ഒപ്പം [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); EMA പിന്തുണയില്ലാത്തപ്പോഴുള്ള പകരംനടപടി | ഒന്നുമില്ല |
| എക്സ്റ്റൻഷൻ റിലീസ് നയം | OUTDATED | OK | Experimental, Beta, Stable; പാക്കേജ്, വയർ, ഹോസ്റ്റ് പിന്തുണ എന്നിവ [2026-07-28 ഗൈഡിൽ](../01-CoreConcepts/mcp-2026-07-28.md) | ഒന്നുമില്ല |
| Async Tasks | SHALLOW | OK | [Tasks ലാബ്](../05-AdvancedTopics/mcp-tasks/README.md): സ്വമേധയാ തിരഞ്ഞെടുക്കൽ, ഉടനടി പ്രവർത്തനം അല്ലെങ്കിൽ ടാസ്‌ക്, പുനരാരംഭിക്കൽ, ഇടവേളയിൽ അല്പം വ്യതിയാനത്തോടെ പോളിംഗ്, `tasks/update`, അന്തിമ ഫലം, റദ്ദാക്കാനുള്ള ഉദ്ദേശം, തെറ്റായ വിളിക്കുന്നയാൾ; Python (21 ടെസ്റ്റുകൾ) കൂടാതെ C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | ഇതിൽ പിൻ ചെയ്‌ത Tasks സ്പെക്ക് `ext-tasks@cc9aaac`; TypeScript അല്ലെങ്കിൽ Rust Tasks ലാബുകളില്ല |
| MCP Apps | OK | OK | ഇതിലെ UI ഇല്ലാത്ത ഹോസ്റ്റുമായുള്ള താരതമ്യം [3.15](../03-GettingStarted/15-mcp-apps/README.md) | ഒന്നുമില്ല |
| എന്റർപ്രൈസ് മാനേജ്ഡ് ഓതും M2M എക്സ്റ്റൻഷനും | MISSING | OK | [എന്റർപ്രൈസ് ഐച്ഛിക വിഷയം](../05-AdvancedTopics/mcp-enterprise-auth/README.md): ഏഴ് HTTP ട്രാൻസ്ക്രിപ്റ്റുകൾ, Python (33 ടെസ്റ്റുകൾ) ഒപ്പം TypeScript (13); മൂന്ന് വ്യത്യസ്ത പ്രേക്ഷകർ, തെറ്റായ പ്രേക്ഷകനെ നിരസിക്കൽ, പിന്തുണയില്ലാത്തപ്പോഴുള്ള പകരംനടപടി | പ്രാദേശിക ഇഷ്യൂവർമാർ മാത്രം: യഥാർത്ഥ Entra, Okta, SAML അസെർ‌ഷനുകൾ, ഫിക്‌ചറിന്റെ `server/discover` സ്ഥിരീകരിച്ചിട്ടില്ല |
| Skills, Server Cards, Events | MISSING | OK | [താരതമ്യ പേജ്](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) ഘട്ടവും തീയതിയും സഹിതം; ഇതിൽ ഒരു പരിമിത ഐച്ഛിക വിഷയം [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 ടെസ്റ്റുകൾ); കാർഡും സ്കിൽ പരിശോധനകളും ഇതിൽ [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | ഹോസ്റ്റ് വശത്ത് മാത്രമാണ് Skills പരിശോധിക്കുന്നത് |
| OAuth, റിസോഴ്‌സ് മെറ്റാഡാറ്റ, CIMD/DCR | OK | OK | ഇതിൽ രജിസ്ട്രേഷൻ ക്രമം വ്യക്തമാക്കിയിരിക്കുന്നു [സുരക്ഷ](../02-Security/README.md); DCR പകരംനടപടി ടെസ്റ്റ് നിലനിർത്തിയിരിക്കുന്നു | ഒന്നുമില്ല |
| RFC 9207 മിക്‌സ്-അപ്പ് പരിശോധനകൾ | OK | OK | പാഠം ഇതിലേക്കുള്ള ലിങ്ക് നൽകുന്നു `flow.test.ts` കേസ് വിശദീകരിക്കുകയും മൂന്ന് ഇഷ്യൂവർമാരുടെ പേര് പറയുകയും ചെയ്യുന്നു | ഒന്നുമില്ല |
| സ്കോപ്പുകളും അധിക പരിശോധനയും | SHALLOW | OK | സ്കോപ്പുകളുടെ യൂണിയൻ, പരിമിതമായ വീണ്ടും ശ്രമങ്ങൾ, നിരസിച്ചാലും നിലവിലുള്ള ആക്സസ് നിലനിർത്തൽ: ഗേറ്റ്‌വേ അധികപരിശോധനാ ടെസ്റ്റുകൾ | PKCE ബ്രൗസർ ഫ്ലോ ഇല്ല (UNVERIFIED) |
| റിഫ്രഷ് ടോക്കണുകളും പാത അടിസ്ഥാനമാക്കിയുള്ള ഇഷ്യൂവർ കണ്ടെത്തലും | SHALLOW | OK | എന്റർപ്രൈസ് ടെസ്റ്റുകളിൽ പാതയുള്ള ഇഷ്യൂവർ കണ്ടെത്തൽ ക്രമവും നിരസിച്ച റിഫ്രഷ് ടോക്കണും; ഇവയൊന്നും ആക്സസ് വിപുലീകരിക്കുന്നില്ല | ഒന്നുമില്ല |
| ടോക്കൺ കൈമാറ്റം, ഡെപ്യൂട്ടി, SSRF, ഹാൻഡിൽ മോഷണം | OK | OK | ആധുനിക എൻഡ്‌പോയിന്റുകൾക്കായുള്ള “സ്റ്റേറ്റ്-ഹാൻഡിൽ ഹൈജാക്കിംഗ്” ഇതിൽ [സുരക്ഷ](../02-Security/README.md) | ഒന്നുമില്ല |
| ടൂൾ വിഷബാധ, കുത്തിവെച്ച ടൂൾ ഔട്ട്പുട്ട്, വിതരണ ശൃംഖല | SHALLOW | OK | ഇതിലെ ഓഫ്‌ലൈൻ ഗേറ്റ് [കണ്ടെത്തൽ-വിശ്വാസം](../06-CommunityContributions/discover-vs-trust/README.md): മാറ്റിയ വിവരണത്തിന് പുതുതായി അംഗീകാരം വേണം; ഔട്ട്പുട്ട് ഡാറ്റയായി തുടരുന്നു; ടൂൾ-ഡിസൈൻ പരിശോധനകൾ | ഒന്നുമില്ല |
| രജിസ്ട്രി/കണ്ടെത്തൽ/പ്രസിദ്ധീകരണം | SHALLOW | OK | പ്രാദേശികമായി `server.json` പിൻ ചെയ്‌ത സ്കീമയ്‌ക്കെതിരെ സാധൂകരിച്ചു; പാക്കേജ് ഐഡന്റിറ്റിയും നെയിംസ്‌പേസും പൊരുത്തപ്പെടുത്തി; പൊതുവായ സമർപ്പണമില്ല | ഒന്നുമില്ല |
| Inspector, കരാറുകൾ, റിഗ്രഷൻ | SHALLOW | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) ഇപ്പോൾ SDK ക്ലയന്റിനുള്ള 32 നിർബന്ധിത സാഹചര്യങ്ങളും ഫിക്‌ചർ സെർവറിനുള്ള 37 നിർബന്ധിത സാഹചര്യങ്ങളും, നിലനിർത്തിയ വയർ രേഖകളും, രണ്ട് റോളുകൾക്കുമുള്ള കൃത്യമായ പരാജയ നെഗറ്റീവ് നിയന്ത്രണങ്ങളും ഉൾക്കൊള്ളുന്നു; [തുടർഫലങ്ങൾ](#conformance-follow-up-december-5) | കാനോണിക്കൽ സെർവറിൽ 29 പരിശോധനകൾ എന്ന ലേബലോടെ നിലനിർത്തിയിരിക്കുന്നു `not implemented in lesson scope`; ഫിക്‌ചറിന്റെ വൃത്തിയുള്ള ഫലം അതിന് സർട്ടിഫിക്കേഷൻ നൽകുന്നില്ല. ഒരു അപ്‌സ്ട്രീം ക്ലയന്റ് മോക്ക് വ്യക്തമായി ലെഗസിയാണ്; ഈ ഡ്രൈവർ പിന്തുണയ്ക്കാത്ത ഏഴ് വിവരപരമായ സാഹചര്യങ്ങളുണ്ട്. Inspector 2.17.0 ഇപ്പോഴും സ്ഥിരീകരിച്ചിട്ടില്ല |
| സ്കെയിൽ-ഔട്ട്, സർവർലെസ്, ചെലവ്/ലേറ്റൻസി | SHALLOW | OK | [രണ്ട് റെപ്ലിക്കേറ്റുകളുള്ള ലാബ്](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): വേർതിരിച്ച പ്രോസസ്സുകൾ, പങ്കിട്ട സ്റ്റോർ, പുനഃചംക്രമണം ചെയ്ത റെപ്ലിക്ക, ലേറ്റൻസി, പരസ്പരം ബന്ധിപ്പിച്ച ട്രേസുകൾ (7 ടെസ്റ്റുകൾ) | ACA വിന്യാസം ഐച്ഛിക വിഷയമാണ്; പ്രവർത്തിപ്പിച്ചിട്ടില്ല (UNVERIFIED; പണമടച്ചുള്ളത്) |
| ടൂൾ ഡിസൈനും ഘടനാപരമായ ഫലങ്ങളും | SHALLOW | OK | [ടൂൾ ഡിസൈൻ](../08-BestPractices/tool-design/README.md) (37 ടെസ്റ്റുകൾ): അറേയും സ്കെയിലർ ഔട്ട്പുട്ടുകളും, സ്കീമ പരാജയം, പരിമിതമായ സംയോജനം, പ്രാദേശികമായി മാത്രം `$ref` | മോഡൽ ടൂൾ തിരഞ്ഞെടുപ്പിന് തത്സമയ മോഡലിനു പകരം നിർണിത സ്റ്റബ് ഉപയോഗിക്കുന്നു |
| ശൂന്യമായ പേജിനേഷൻ കർസർ | OK | OK | ശൂന്യവും ഒഴിവാക്കിയതുമായ കർസറുകൾ ഇതിൽ പ്രത്യേകം പരിശോധിക്കുന്നു [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | ഒന്നുമില്ല |
| ഭാഷകൾക്കിടയിലെ മൈഗ്രേഷൻ | INCONSISTENT | OK | ഒരു [പങ്കിട്ട വയർ ട്രാൻസ്ക്രിപ്റ്റ്](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [കാർഡുകൾ](../../../03-GettingStarted/20-migrate-legacy-peer/cards) ഓരോ ഭാഷയിലും; [ശേഷി മാട്രിക്സ്](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) കൂടെ [തീയതിയുള്ള Learn ക്യാപ്ചറുകൾ](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) കൂടാതെ പിന്തുണയില്ലാത്ത ആധുനിക പ്രോബ് പ്രതീക്ഷിച്ചിരിക്കുന്നു | Go, Ruby എന്നിവ റഫറൻസ് കുറിപ്പുകൾ മാത്രമാണ്; Foundry-യിലെ ഹോസ്റ്റ് ചെയ്ത റിവിഷനുകൾ ഇപ്പോഴും സ്ഥിരീകരിച്ചിട്ടില്ല |
| സംഭാവകർക്കുള്ള മാർഗനിർദേശവും തെളിവുകളുടെ പുതുമയും | OUTDATED | OK | [AGENTS.md](../AGENTS.md) 00–12, C# 2.4.1 വരി, വ്യക്തമായ പകരംവയ്ക്കൽ നിയമം എന്നിവ ഉപയോഗിക്കുന്നു | ഒന്നുമില്ല |

## നോർമേറ്റീവ് ചെക്ക്‌ലിസ്റ്റിന്റെ കവറേജ്

| ചെക്ക്‌ലിസ്റ്റ് ഇനം | പാഠം | ടെസ്റ്റ് | ഫലം |
| --- | --- | --- | --- |
| M1 സെഷനുകളില്ല; ഹാൻഡിലുകൾ അധികാരപ്പെടുത്തുന്നില്ല | [3.17](../03-GettingStarted/17-stateless-core/README.md), [സുരക്ഷ](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (വിളിക്കുന്നയാൾ B-യ്ക്ക് വിളിക്കുന്നയാൾ A-യുടെ ഹാൻഡിൽ ഉപയോഗിക്കാൻ അനുമതിയില്ല); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | പരിശോധിച്ചു |
| M2 initialize ഇല്ല; ഓരോ അഭ്യർത്ഥനയ്ക്കും `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [ആദ്യ സെർവർ](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | പരിശോധിച്ചു |
| M3 `server/discover`; stdio പ്രോബ് നിയമങ്ങൾ | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) പോർട്ടുകളും | പരിശോധിച്ചു |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | പരിശോധിച്ചു (Python) |
| M5 ഇല്ല `ping`/`logging/setLevel`; ഓരോ അഭ്യർത്ഥനയ്ക്കും `logLevel` | [2026-07-28 ഗൈഡ്](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | പരിശോധിച്ചു |
| M6 Tasks സ്വമേധയാ തിരഞ്ഞെടുക്കൽ; നേടുക/അപ്ഡേറ്റ്/റദ്ദാക്കുക | [Tasks ലാബ്](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | പരിശോധിച്ചു |
| M7 MRTR `input_required`, പുതുക്കിയ ID, അതാര്യമായ പരിധിബദ്ധ സ്റ്റേറ്റ് | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | പരിശോധിച്ചു |
| M8 `resultType`; അജ്ഞാതമായത് നിരസിക്കുന്നു; പഴയ പിയറുകൾക്ക് മാത്രമേ ഇല്ലാത്തത് അനുവദിക്കൂ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | പരിശോധിച്ചു |
| M9 SSE പുനരാരംഭിക്കൽ ഇല്ല; പുതിയ ID; ആപ്പ്-തലത്തിലുള്ള പുനഃപ്രവർത്തന സുരക്ഷ | [ഗേറ്റ്‌വേ ലാബ്](../05-AdvancedTopics/mcp-gateway-policy/README.md), [സൈഡ്‌കാറുകൾ](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | പരിശോധിച്ചു |
| m1 എക്സ്റ്റൻഷൻ ചർച്ച | [Tasks ലാബ്](../05-AdvancedTopics/mcp-tasks/README.md), [Beta ഐച്ഛിക വിഷയം](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | പരിശോധിച്ചു |
| m2 ഇതിലെ W3C ട്രേസ് കീകൾ `_meta` | [ഗേറ്റ്‌വേ ലാബ്](../05-AdvancedTopics/mcp-gateway-policy/README.md), [രണ്ട് റെപ്ലിക്കേറ്റുകൾ](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | പരിശോധിച്ചു |
| m3 നിർണിത `tools/list` ക്രമം | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | പരിശോധിച്ചു |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; ക്രെഡൻഷ്യലുകളല്ല | [ഗേറ്റ്‌വേ ലാബ്](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | പരിശോധിച്ചു |
| m5 `ttlMs`/`cacheScope`; സ്വകാര്യ കാഷുകൾ; TTL എന്നത് പോളിംഗ് അല്ല | [കാഷിംഗ് ലാബ്](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | പരിശോധിച്ചു |
| m6 റിസോഴ്‌സ് ഇല്ലാതാകുമ്പോൾ `-32602`; പഴയത് അംഗീകരിക്കുക `-32002` | [2026-07-28 ഗൈഡ്](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` പരിശോധിച്ചു; അംഗീകരിക്കുന്നത് `-32002` പഠിപ്പിക്കുന്നു (പഴയ റിസോഴ്‌സ് സെർവർ ഫിക്‌ചർ ഇല്ല) |
| m7 RFC 9207 `iss` | [സുരക്ഷ](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; എന്റർപ്രൈസ് ടെസ്റ്റുകൾ | പരിശോധിച്ചു |
| m8 DCR `application_type` | [സുരക്ഷ](../02-Security/README.md), [എന്റർപ്രൈസ് ട്രാൻസ്ക്രിപ്റ്റ് 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR ടെസ്റ്റ്; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | പരിശോധിച്ചു |
| m9 ഇഷ്യൂവർ അടിസ്ഥാനമാക്കി ക്രെഡൻഷ്യലുകൾ കീ ചെയ്തിരിക്കുന്നു | [സുരക്ഷ](../02-Security/README.md) | `flow.test.ts`; എന്റർപ്രൈസ് Python, TypeScript ടെസ്റ്റുകൾ | പരിശോധിച്ചു |
| m10 JSON Schema 2020-12; ഏതെങ്കിലും JSON മൂല്യം; നെറ്റ്‌വർക്ക് ഇല്ല `$ref`; പരിമിതമായ സംയോജനം | [ഉപകരണ രൂപകൽപ്പന](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); 3.20 ഔട്ട്‌പുട്ട്-സ്കീമ പരിശോധനകൾ | പരിശോധിച്ചു |
| m11 ഇല്ല `elicitation/complete`; സംവേദനക്ഷമമായ ഇൻപുട്ടിനുള്ള URL മോഡ് | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | പരിശോധിച്ചു |
| m12 പിശക് കൈമാറ്റം | [2026-07-28 മാർഗ്ഗനിർദ്ദേശം](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` ഗേറ്റ്‌വേ, `-32021` ടാസ്ക്കുകൾ, `-32022` 3.17 | പരിശോധിച്ചു; "ഒരിക്കലും പുറത്തുവിടരുത് `-32002` അല്ലെങ്കിൽ `-32042`" എന്ന് പഠിപ്പിക്കുന്നു |
| D1 റൂട്ടുകൾ, സാമ്പിളെടുപ്പ്, പ്രോട്ടോക്കോൾ ലോഗിംഗ് | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | മാറ്റിസ്ഥാപിക്കലുകൾ പരിശോധിച്ചു: ഇതിൽ വ്യക്തമായ ഹാൻഡിൽ നിരസിക്കൽ `test_advanced.py`; ഓരോ അഭ്യർത്ഥനയ്ക്കും `logLevel` ൽ [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | മാറ്റിസ്ഥാപിക്കലുകൾ പരിശോധിച്ചു; 2027-07-28 യോഗ്യതാ തീയതി പഠിപ്പിക്കുന്നു, നീക്കംചെയ്യുമെന്ന വാഗ്ദാനമല്ല |
| D2 പഴയ HTTP+SSE | [2026-07-28 മാർഗ്ഗനിർദ്ദേശം](../01-CoreConcepts/mcp-2026-07-28.md) | പഴയ ബെയർ `404` ൽ `05-AdvancedTopics/tests/conftest.py` | പരിശോധിച്ചു |
| D3 സാമ്പിളെടുപ്പ് `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | ഒന്നുമില്ല | പഠിപ്പിക്കുന്നത്: നിലവിലെ സാമ്പിളുകളൊന്നും Sampling അയയ്ക്കുന്നില്ല |
| D4 DCR അനുയോജ്യതയ്ക്കായി മാത്രം | [സുരക്ഷ](../02-Security/README.md) | DCR ഫാൾബാക്ക് പരിശോധന നിലനിർത്തി | പരിശോധിച്ചു |
| PR 2710 സംഖ്യാ പരിധികൾ | [2026-07-28 മാർഗ്ഗനിർദ്ദേശം](../01-CoreConcepts/mcp-2026-07-28.md) | ഒന്നുമില്ല | പഠിപ്പിക്കുന്നത്: റൺടൈം ഉപരിതലമില്ലാത്ത സ്കീമ ജനറേറ്റർ പരിഹാരം |
| SEP-2596 ജീവിതചക്രം, SEP-1850 പ്രക്രിയ | [2026-07-28 മാർഗ്ഗനിർദ്ദേശം](../01-CoreConcepts/mcp-2026-07-28.md) | ഒന്നുമില്ല | RPC-കളായല്ല, പ്രക്രിയയായി പഠിപ്പിക്കുന്നു |
| SEP-2207 പുതുക്കൽ ടോക്കണുകൾ | [എന്റർപ്രൈസ് ഐച്ഛിക വിഷയം](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | പുതുക്കൽ ടോക്കൺ പരിശോധന നിരസിച്ചു | പരിശോധിച്ചു |
| SEP-2350 സ്കോപ്പ് ശേഖരണം | [ഗേറ്റ്‌വേ ലാബ്](../05-AdvancedTopics/mcp-gateway-policy/README.md) | ഘട്ടം ഉയർത്തൽ പരിശോധനകൾ | പരിശോധിച്ചു |
| SEP-2351 AS മെറ്റാഡാറ്റ ക്രമം | [എന്റർപ്രൈസ് ഐച്ഛിക വിഷയം](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | പാതയുള്ള ഇഷ്യൂവർ പരിശോധന | പരിശോധിച്ചു |
| PR 2463 പട്ടിക = അംഗീകൃത സെറ്റ്, ശൂന്യമായിരിക്കാം | [2026-07-28 മാർഗ്ഗനിർദ്ദേശം](../01-CoreConcepts/mcp-2026-07-28.md), [കാഷിംഗ് ലാബ്](../04-PracticalImplementation/caching/README.md) | വിളിക്കുന്നയാൾ മാറുന്നത് `test_caching.py` | പഠിപ്പിക്കുന്നു; ഓരോ വിളിക്കുന്നയാൾക്കുമുള്ള പട്ടികകൾ പരിശോധിക്കുന്നു, ശൂന്യമായ അംഗീകൃത പട്ടികയല്ല |
| പേജിനേഷൻ: ശൂന്യ കർസർ, ഒരു സ്കോപ്പ്, ജിറ്റർ/ബാക്ക്ഓഫ് | [പേജിനേഷൻ](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | പരിശോധിച്ചു |
| റദ്ദാക്കലും HTTP ഫ്രെയിമിംഗും | [പ്രോട്ടോക്കോൾ സവിശേഷതകൾ](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` ശൂന്യം) | പരിശോധിച്ചു |
| SSE കീപ്-അലൈവുകൾ, `X-Accel-Buffering: no` | [പ്രോട്ടോക്കോൾ സവിശേഷതകൾ](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | പരിശോധിച്ചു |
| stdio ജീവിതകാലം, ഷട്ട്‌ഡൗൺ, അഭ്യർത്ഥന-ID-കളുടെ തനിമ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [തത്സമയ](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin-അടയ്ക്കൽ പരിശോധനകൾ; അഭ്യർത്ഥന-ID പരിശോധന [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | പരിശോധിച്ചു |
| ഫോമുകളിൽ രഹസ്യങ്ങളില്ല; Roots നടപ്പാക്കൽ നിർബന്ധിക്കുന്നില്ല; completions പരമാവധി 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | ഫ്രെയിമിലെ രഹസ്യങ്ങൾക്കുള്ള പരിശോധനകൾ `test_url_mode.py` | ഫോമുകൾ പരിശോധിച്ചു; 100 എന്ന പരിധി പഠിപ്പിക്കുന്നു (കോഴ്‌സിലെ സാമ്പിളുകളൊന്നും completion നടപ്പാക്കുന്നില്ല) |
| SEP-2484 ഒരു SEP ഗേറ്റാണ് | [Conformance README](../.github/conformance/README.md) | ഒന്നുമില്ല | പഠിപ്പിക്കുന്നു |
| വിപുലീകരണം: Apps (സ്ഥിരതയുള്ളത്) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | നിലവിലുള്ള Apps ഹോസ്റ്റ് പ്രോജക്റ്റ് | UI ഇല്ലാത്ത ഹോസ്റ്റുമായുള്ള താരതമ്യത്തോടെ പഠിപ്പിക്കുന്നു |
| വിപുലീകരണം: EMA, Client Credentials (സ്ഥിരതയുള്ളത്) | [എന്റർപ്രൈസ് ഐച്ഛിക വിഷയം](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | പരിശോധിച്ചു (പ്രാദേശിക ഇഷ്യൂവറുകൾ) |
| വിപുലീകരണം: Tasks (ബീറ്റ) | [Tasks ലാബ്](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` ടാസ്ക് ID ആണ്; റദ്ദാക്കൽ പൂർത്തീകരണമല്ല | പരിശോധിച്ചു |
| വിപുലീകരണം: Skills, Server Cards, Events (ബീറ്റ) | [താരതമ്യ പേജ്](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | പരിശോധിച്ചു (ഐച്ഛിക വിഷയം) |
| വിപുലീകരണം: Experimental | [താരതമ്യ പേജ്](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | ഒന്നുമില്ല | പഠിപ്പിക്കുന്നത്: റിവിഷനുകൾ പിൻ ചെയ്യുക, ഐച്ഛിക വിഷയങ്ങൾ മാത്രം |

## മാറ്റങ്ങളുടെ സംഗ്രഹം

| ഹ്രസ്വ വിഭാഗം | ഇനം | എന്താണ് മാറിയത് | ഫയലുകൾ | പരിശോധനകൾ | ഫലം |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | വിടവ് 1: സ്വകാര്യ കാഷിംഗ് | രണ്ട് പ്രിൻസിപ്പലുകളുള്ള കാഷെ ക്ലയന്റ്; ഒരു `listChanged` അസാധുവാക്കൽ; MRTR ഒരിക്കലും കാഷ് ചെയ്തിട്ടില്ല | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | വിജയിച്ചു |
| §1, §6.2 | വിടവ് 2: ശ്രദ്ധിക്കുകയും വീണ്ടെടുക്കുകയും ചെയ്യുക | രണ്ട് പകർത്തിയ സ്ട്രീമുകൾ, വീണ്ടും ശ്രദ്ധിക്കൽ, ഒരു ഓപ്പറേഷൻ കീ എന്നിവയുള്ള പാഠം 3.19 | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | വിജയിച്ചു |
| §1, §6.3 | വിടവ് 3: സ്ഥിരതയുള്ള Tasks | Python, C എന്നിവയിലെ Tasks ലാബ്# (2.4.1 Tasks പാക്കേജ്) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | വിജയിച്ചു |
| §1, §6.5 | വിടവ് 4: ഗേറ്റ്‌വേ | `x-mcp-header` മിററിംഗ്, ആധികാരികതയുള്ള നയം, ഘട്ടം ഉയർത്തൽ, W3C ട്രേസ് | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | വിജയിച്ചു |
| §1, §6.7 | വിടവ് 5: മൈഗ്രേഷൻ ഗേറ്റ് | അഞ്ച് ഭാഷകളിലെ മാറ്റമില്ലാത്ത പിയറുകളുള്ള പാഠം 3.20 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | വിജയിച്ചു |
| §2 | SDK മൈഗ്രേഷൻ കാർഡുകൾ | TypeScript, Python, C#, Rust, Java കാർഡുകൾ; Go/Ruby റഫറൻസ് കുറിപ്പ്; ടിയർ, ടൂളിംഗ് കുറിപ്പുകൾ | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | പാഠം 3.20 സ്യൂട്ടുകൾ | വിജയിച്ചു |
| §2, §4 | C# 2.4.1 | റിഗ്രഷൻ റണ്ണുകൾക്കുശേഷം പിൻകൾ 2.4.0-ൽ നിന്ന് മാറ്റി; Tasks പാക്കേജ് ചേർത്തു | `.csproj` മൊഡ്യൂൾ 03–05-കളിലെ ഫയലുകൾ | NuGet സ്യൂട്ടുകൾ | വിജയിച്ചു |
| §3 | വിടവ് മാട്രിക്സ് വരികൾ | ശേഷിക്കുന്ന കുറിപ്പുകളോടെ ഇപ്പോൾ എല്ലാ 36 വരികളും ശരിയാണ് | കാണുക [വിടവ് മാട്രിക്സ്](#updated-gap-matrix) | പട്ടികപ്പെടുത്തിയതുപോലെ | വിജയിച്ചു |
| §4 | 3.18 സന്നദ്ധതാ പരിശോധന | യഥാർത്ഥ പ്രതികരണം ലഭിക്കുന്നതുവരെ പരിശോധന കാത്തിരിക്കുന്നു; ഒരു സ്ഥിരീകരണവും ദുർബലപ്പെടുത്തിയിട്ടില്ല | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 റൺ | വിജയിച്ചു |
| §4 | Java, Rust തുല്യത | കോർ-മാത്രമായ Java 3.17/3.18 ഫിക്‌ചറുകളും Java 3.20 പഴയ-പിയർ പോർട്ടും; Discover തിരഞ്ഞെടുപ്പോടെയുള്ള Rust 3.17 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven, Cargo സ്യൂട്ടുകൾ | വിജയിച്ചു |
| §4 | ഹോസ്റ്റ് ചെയ്ത സേവനത്തെക്കുറിച്ചുള്ള മുന്നറിയിപ്പുകൾ | ഹോസ്റ്റ് ചെയ്ത എൻഡ്‌പോയിന്റിന്റെ റിവിഷൻ സ്ഥിരീകരിച്ചിട്ടില്ലെന്ന് Foundry പേജുകൾ വ്യക്തമാക്കുന്നു | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | ഒന്നുമില്ല (വാചകം) | പൂർത്തിയായി |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | പഴയ നാവിഗേഷൻ ലേബലുകൾ ഒഴിവാക്കി, URL-കൾ നിലനിർത്തി; ജീവിതചക്ര വാക്യങ്ങൾ പുനരെഴുതി | പാഠം README-കൾ | ഒന്നുമില്ല (വാചകം) | പൂർത്തിയായി |
| §5 | തത്സമയവും സൈഡ്‌കാറുകളും | "പിന്നീട് വീണ്ടും ചോദിക്കുക", "മാറുമ്പോൾ അറിയിക്കുക", "എങ്ങനെ പുരോഗമിക്കുന്നു എന്ന് പറയുക" എന്നിവ ഒന്നിനൊന്ന് ചേർത്ത്; ഓരോന്നിനും ഒരു പരാജയ ട്രേസ് | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | വിജയിച്ചു |
| §6.4 | URL-മോഡ് സമ്മതം | ഫോം, URL മോഡുകൾ; കൃത്യമായ ലക്ഷ്യസ്ഥാനം; സമ്മതം; മുൻകൂർ ലഭ്യമാക്കൽ ഇല്ല; ഫലത്തിനായി വീണ്ടും ശ്രമിക്കൽ | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | വിജയിച്ചു |
| §6.6 | Discover വിശ്വാസമല്ല | Registry, Server Cards, `server/discover` കൂടാതെ `tools/list` താരതമ്യം ചെയ്തു; പ്രാദേശിക `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | വിജയിച്ചു |
| §6.8 | എന്റർപ്രൈസ് ഐച്ഛിക വിഷയം | ഉപയോക്തൃ പ്രതിനിധീകരണം, M2M, EMA ID-JAG, മൂന്ന് ഓഡിയൻസുകൾ, ഫാൾബാക്ക് | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | വിജയിച്ചു |
| §6.9 | രണ്ട് റെപ്ലിക്കകൾ | വേറിട്ട പ്രക്രിയകൾ, പങ്കിട്ട സ്റ്റോർ, പുനരുപയോഗിച്ച റെപ്ലിക്ക, ലേറ്റൻസി, ട്രേസുകൾ | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | വിജയിച്ചു; ACA സ്ഥിരീകരിച്ചിട്ടില്ല |
| §3 | ഉപകരണ രൂപകൽപ്പന | ഘടനാപരമായ ഫലങ്ങളും സ്കീമ സുരക്ഷയും | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | വിജയിച്ചു |
| §3 | ബീറ്റ വിപുലീകരണങ്ങൾ | ഘട്ടം സൂചിപ്പിച്ച താരതമ്യവും ഒരു Events ഐച്ഛിക വിഷയവും | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | വിജയിച്ചു |
| §3, §7 | Conformance ഗേറ്റ് | പിൻ ചെയ്ത ക്ലയന്റ്, സെർവർ സ്യൂട്ടുകൾ; നെഗറ്റീവ് നിയന്ത്രണങ്ങൾ; സ്ട്രീമിംഗ്/തിരിച്ചറിയൽ/കാനോനിക്കൽ സെർവറിലെ ഉറവിടം തിരുത്തൽ | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [ഗേറ്റ്‌വേ](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 ക്ലയന്റ് സാഹചര്യങ്ങൾ, 37 ഫിക്‌ചർ-സെർവർ സാഹചര്യങ്ങൾ, രണ്ട് നെഗറ്റീവ് നിയന്ത്രണങ്ങളും ഗേറ്റ്‌വേ റിഗ്രഷൻ പരിശോധനകളും | ഫിക്‌ചർ വിജയകരമായി കടക്കുന്നു; പാഠത്തിലെ സാമ്പിളിൽ വ്യക്തമായി നിർവചിച്ച 29 അടിസ്ഥാന പരിശോധനകൾ നിലനിൽക്കുന്നു |
| §7 പിന്നീട് | തീയതിയിട്ട ദൂരനിരീക്ഷണങ്ങൾ | നിരസിക്കപ്പെട്ട ജൂലൈയിലെ discovery പരിശോധനയും സ്വതന്ത്രമായി തിരഞ്ഞെടുത്ത പഴയ കണക്ഷൻ 2025-06-18 ചർച്ച ചെയ്തതും പകർത്തി; ക്രെഡൻഷ്യലുകളോ ടൂൾ വിളികളോ ഇല്ല | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | അഞ്ച് `RemoteObservationTests` മൈഗ്രേഷൻ സ്യൂട്ടിലെ 25 പരിശോധനകളിൽ; പ്രാദേശിക പിയറുകളും നിലനിർത്തിയ ഫ്രെയിമുകളും മാത്രം | വിജയിച്ചു; ജൂലൈയിലെ ദൂരസ്ഥ പിന്തുണയെക്കുറിച്ച് അവകാശവാദമില്ല |
| §8 | പരിരക്ഷ | ചെക്ക്ലിസ്റ്റിലെ ഓരോ ഇനവും മാപ്പ് ചെയ്തു | കാണുക [പരിരക്ഷ](#coverage-of-the-normative-checklist) | പട്ടികപ്പെടുത്തിയതുപോലെ | പൂർത്തിയായി |
| §0.7 | സംഭാവകർക്കുള്ള മാർഗ്ഗനിർദ്ദേശം | 00–12 പരിധി, തീയതിയിട്ട SDK പട്ടിക, പകരംവയ്ക്കൽ നിയമം | [AGENTS.md](../AGENTS.md), [മാറ്റങ്ങളുടെ രേഖ](../changelog.md) | ഒന്നുമില്ല (വാചകം) | പൂർത്തിയായി |
| §10 | ശേഖരണത്തിലെ പരിഹാരം | ബെയർ `pytest` മൊഡ്യൂൾ 05-ൽ പ്രവർത്തിപ്പിക്കുമ്പോൾ മൊഡ്യൂൾ സ്യൂട്ട് മാത്രമേ പ്രവർത്തിക്കൂ | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 വിജയിച്ചു | വിജയിച്ചു |

## പൂർത്തിയായതായി കണക്കാക്കുന്നതിനുള്ള റോഡ്‌മാപ്പ് നിർവചനങ്ങൾ

| ഘട്ടം | പൂർത്തിയായതായി കണക്കാക്കുന്നതിനുള്ള നിർവചനം | നില |
| --- | --- | --- |
| ഇപ്പോൾ | പഠിതാവിന്റെ പ്രവാഹത്തിൽ സാർവത്രിക ഹാൻഡ്‌ഷേക്ക് അല്ലെങ്കിൽ ആദ്യ-വിളി അവകാശവാദമില്ല | നിറവേറ്റി: Inspector-ഉം ക്ലയന്റ് പാഠങ്ങളും പുനരെഴുതി; പങ്കിട്ട ട്രാൻസ്ക്രിപ്റ്റ് അയയ്ക്കുന്നത് `tools/list` ആദ്യം |
| ഇപ്പോൾ | പ്രിൻസിപ്പലുകൾക്കിടയിൽ കീകൾ പങ്കിട്ടാൽ കാഷെ പരിശോധന പരാജയപ്പെടും | നിറവേറ്റി: `test_caching.py` വിഭജന, വിളിക്കുന്നയാൾ-മാറ്റ പരിശോധനകൾ |
| ഇപ്പോൾ | CI കൃത്യമായ അപ്‌സ്ട്രീം പതിപ്പ്, റിവിഷൻ, സാഹചര്യം എന്നിവ രേഖപ്പെടുത്തുന്നു; നെഗറ്റീവ് ഫിക്‌ചർ ജോലി പരാജയപ്പെടുത്തുന്നു | നിറവേറ്റി: `conformance.yml` പതിപ്പ്, റിവിഷൻ, ആവശ്യകതാ സെറ്റ് എന്നിവ പിൻ ചെയ്യുന്നു; `broken_server.py` പരാജയപ്പെടുന്നു `sep-2575`. [GitHub Actions തെളിവ്](#observed-github-actions) നിർദ്ദിഷ്ട റിവിഷനിൽ |
| ഇപ്പോൾ | .NET പാച്ച് വിലയിരുത്തി | പൂർത്തിയായി: 2.4.1 പരിശോധിച്ച് പിൻ പതിപ്പുകൾ പുതുക്കി |
| അടുത്തത് | രണ്ട് വേറിട്ട സ്ട്രീമുകൾ രേഖപ്പെടുത്തി | പൂർത്തിയായി: 3.19 വയർ റെക്കോർഡർ |
| അടുത്തത് | ക്ലയന്റ് പുനരാരംഭിച്ചാലും ഒരു ടാസ്‌ക് നിലനിൽക്കും; വ്യക്തമായി പ്രവർത്തനക്ഷമമാക്കിയില്ലെങ്കിൽ Tasks ഉപയോഗിക്കില്ല | പൂർത്തിയായി: `test_tasks.py` |
| അടുത്തത് | ഹെഡറും/ബോഡിയും തമ്മിലുള്ള പൊരുത്തവും ഐഡന്റിറ്റിയും പരിശോധിച്ചു | പൂർത്തിയായി: ഗേറ്റ്‌വേ പരിശോധനകൾ |
| അടുത്തത് | ഒരു പരിശോധനയ്ക്കും പ്രൊഡക്ഷൻ ക്രെഡൻഷ്യലുകൾ ആവശ്യമില്ല | പ്രാദേശിക ഇഷ്യൂവർമാരും ലൂപ്പ്ബാക്ക് പിയറുകളും ഫ്രീസ് ചെയ്ത ഡാറ്റയും മാത്രം |
| പിന്നീട് | ഓരോ സെല്ലിനും തെളിവുകളോ പരിശോധിച്ചുറപ്പിക്കാത്തതിന്റെ കാരണമോ ഉള്ള ശേഷി മാട്രിക്സ് | പൂർത്തിയായി: [ശേഷി മാട്രിക്സ്](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| പിന്നീട് | തീയതി രേഖപ്പെടുത്തിയ റിമോട്ട് നിരീക്ഷണങ്ങൾ | പൊതു Learn എൻഡ്‌പോയിന്റിന് പൂർത്തിയായി: [UTC തീയതി രേഖപ്പെടുത്തിയ ഫ്രെയിമുകളും പുനരാവർത്തനവും](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) പ്രതീക്ഷിച്ച പിന്തുണയില്ലാത്ത ജൂലൈ പ്രോബും 2025-06-18-ലെ കാറ്റലോഗും വേർതിരിക്കുക. Foundry, ഇന്ററാക്ടീവ് ഹോസ്റ്റുകൾ എന്നിവ ഇപ്പോഴും പരിശോധിച്ചുറപ്പിച്ചിട്ടില്ല |
| പിന്നീട് | പ്രസിദ്ധീകരണത്തിന് ശേഷം Beta എക്സ്റ്റൻഷനുകളും 2027 മാർച്ചിലെ ലക്ഷ്യവും വീണ്ടും പരിശോധിക്കുക | ബ്രീഫ് ആവശ്യപ്പെടുന്നതുപോലെ ടാഗ് ചെയ്ത സ്ഥിരമായ റിവിഷൻ ലഭ്യമാകുന്നതുവരെ മാറ്റിവച്ചു |

### പൊരുത്തപ്പെടുത്തിയ നടപ്പാക്കൽ അംഗീകാരം

Now ഘട്ടത്തിലെ സെർവർ സ്മോക്ക് ഗേറ്റ് §3-ലെ ശുപാർശ മുഴുവനായിരുന്നില്ല. തുടർപ്രവർത്തനം
സാഹചര്യങ്ങൾ പരിഗണിക്കുന്ന SDK ക്ലയന്റും ആവശ്യമായ 32 ക്ലയന്റ്
സാഹചര്യങ്ങളും വേറിട്ട ക്ലയന്റ് CI ജോലിയും സൂക്ഷിച്ച ഫലങ്ങളും നൽകുന്നു. എന്നാൽ
[പൊരുത്തപരിശോധനയിലെ പരിമിതികൾ](../.github/conformance/README.md#read-the-results-with-care)
ഇപ്പോഴും പൂർണ്ണ ഫിക്‌ചർ കവറേജിനെ കാനോണിക്കൽ ബാസ്‌ക്കറ്റ് സെർവറിൽ നിന്ന് വേർതിരിക്കുന്നു; കൂടാതെ
പിന്തുണയില്ലാത്ത വിവരസാഹചര്യങ്ങളെ നിർബന്ധമായ പരാജയങ്ങളിൽനിന്നും വേർതിരിക്കുന്നു.

മുമ്പ് തുറന്നിരുന്ന നടപ്പാക്കൽ ഇനങ്ങൾ അവയുടെ കമ്മിറ്റുകളുമായും നിർവഹണ തെളിവുകളുമായും പൊരുത്തപ്പെടുത്തി
ഉപയോക്താവിന്റെ അഭ്യർത്ഥനപ്രകാരം വിവർത്തന ട്രാക്കിംഗ് ഒഴിവാക്കിയിരിക്കുന്നു
കാരണം വിവർത്തനങ്ങൾ സ്വയമേവ സൃഷ്ടിക്കപ്പെടുന്നു.

## തുറന്ന തീരുമാനങ്ങളും സ്ഥിരസ്ഥിതി ക്രമീകരണങ്ങളും

പരിപാലകർ ഈ സ്ഥിരസ്ഥിതികൾ സ്ഥിരീകരിക്കണം.

1. **നിർബന്ധമായ ഇന്ററോപ്പറബിലിറ്റി ഗേറ്റ്:** Python-ഉം TypeScript-ഉം. കാനോണിക്കൽ
   പൊരുത്തപരിശോധനാ ലക്ഷ്യം പാഠം 3.17-ലെ Python സെർവറാണ്.
2. **ഉറപ്പുനൽകുന്ന എക്സ്റ്റൻഷനുകൾ:** Apps (സ്റ്റേബിൾ) കൂടാതെ Tasks (ബീറ്റ). മറ്റെല്ലാം
   ഐച്ഛികമാണ്.
3. **പണമടച്ചുള്ള ക്ലൗഡ് വിന്യാസം:** ഐച്ഛികം; വിലയിരുത്തുന്ന ഫലമല്ല.
4. **ഓരോ സെല്ലിനും ഉറപ്പുനൽകുന്നില്ല:** Java-യുടെ എക്സ്റ്റൻഷൻ പരിമിതികളും ഹോസ്റ്റ് ചെയ്ത രണ്ട്
   മുന്നറിയിപ്പുകളും Go മോഡ്യൂൾ ഇല്ലാത്തതും ശേഷി മാട്രിക്സിൽ പ്രസ്താവിച്ചിട്ടുണ്ട്.
5. **പൊരുത്തപരിശോധനാ പിൻ:** ബ്രീഫിൽ v0.1.16 ആണ് പറഞ്ഞിരുന്നത്; അത് ജൂലൈയിലെ ആവശ്യകതാസമുച്ചയത്തിന് മുമ്പുള്ളതാണ്. ഗേറ്റ് പിൻ ചെയ്യുന്നത്
   ആവശ്യകതാസമുച്ചയം. ഗേറ്റ് പിൻ ചെയ്യുന്നത് `0.2.0-alpha.12` ൽ `c37eec8` ഉപയോഗിച്ച്
   `--requirements 2026-07-28`. ജൂലൈയിലെ ആവശ്യകതാസമുച്ചയം
   ഉൾക്കൊള്ളുന്ന ആദ്യ സ്ഥിരമായ പതിപ്പിലേക്ക് ഇത് മാറ്റുക.

### പരിപാലകർക്കുള്ള കുറിപ്പുകൾ

- TypeScript, C# കൂടാതെ Rust `Auto` തിരികെ പോകുന്നു `initialize` ലഭ്യമല്ലാത്തതിനുശേഷം
  `-32010`ലാബുകൾ ഈ തരംതാഴ്ത്തൽ തടയുന്നു; ഈ സംരക്ഷണം പരിശീലനത്തിനുള്ളതാണ്,
  സ്പെക്കിലെ നിയമമല്ല. ഇതുവരെ അപ്‌സ്ട്രീമിൽ ഒരു ഇഷ്യൂവും ഫയൽ ചെയ്തിട്ടില്ല.
- ചില ലോക്ക്ഫയലുകളിൽ ആന്തരിക npm പ്രോക്സി `resolved` URL-കളിൽ പ്രത്യക്ഷപ്പെടുന്നു.
- Aspire, Foundry മാതൃകകൾ ഇപ്പോഴും ട്രാൻസിറ്റീവായി പഴയ MCP പാക്കേജുകൾ വലിച്ചെടുക്കുന്നു.
- `openai==3.61.0` (അപ്‌സ്ട്രീം Dependabot പിൻ) ബിൽഡ് മെഷീന്റെ
  മിററിൽ ഉണ്ടായിരുന്നില്ല; മോഡ്യൂൾ 05-ന്റെ CI ഇൻസ്റ്റാൾ പ്രാദേശികമായി പുനരാവർത്തിക്കാനായില്ല.
- markdownlint (സ്ഥിരസ്ഥിതി നിയമങ്ങൾ) അടിസ്ഥാന
  കമ്മിറ്റുമായി താരതമ്യം ചെയ്യുമ്പോൾ, വരിയുടെ ദൈർഘ്യം (MD013 എന്ന നിലവിലുള്ള അടിസ്ഥാന നിയമവും) ഇതിലെ ഒരു MD034-ഉം ഒഴികെ പുതിയ നിയമലംഘനങ്ങളൊന്നും കാണിക്കുന്നില്ല
  `08-BestPractices/tool-design/README.md`. ആ ഇമെയിൽ വിലാസം ഉദ്ദേശ്യപൂർവം അങ്ങനെതന്നെ നിലനിർത്തിയിരിക്കുന്നു:
  `test_lesson_readme_lists_every_fixture_request` README-യിൽ
  ഓരോ ഫിക്‌ചർ അഭ്യർത്ഥനയും അതേപടി ഉണ്ടെന്ന് പരിശോധനകൾ ഉറപ്പാക്കുന്നു.

## പരിശോധിച്ചുറപ്പിക്കാത്ത ഇനങ്ങൾ

| ഇനം | കാരണം |
| --- | --- |
| Python 3.13.17 ഉപയോഗിച്ചുള്ള പ്രാദേശിക Windows പ്രവർത്തനങ്ങൾ | പ്രാദേശികമായി 3.13.14 മാത്രമേ ലഭ്യമായിരുന്നുള്ളൂ; നിരീക്ഷിച്ച Linux വർക്ക്ഫ്ലോ 3.13.17-നായി ക്രമീകരിച്ചിരിക്കുന്നു |
| പൊതു npm, PyPI റിസ്റ്റോറുകൾ | റിസ്റ്റോറുകൾ ആന്തരിക മിറർ ഉപയോഗിച്ചു |
| ക്ലയന്റ് ഗേറ്റിലെ വിവരസാഹചര്യങ്ങൾ | നടപ്പാക്കിയിട്ടില്ലാത്ത ഏഴ് എക്സ്റ്റൻഷൻ/റിലീസിനു ശേഷമുള്ള സാഹചര്യങ്ങൾ ജൂലൈയ്ക്കായി പിന്തുണയില്ലാത്തവയായി നിലനിർത്തുന്നു; അവയ്ക്ക് സ്കോർ നൽകുന്നില്ല. നിർബന്ധമായ സാഹചര്യങ്ങൾ പരിശോധിക്കുന്നു |
| Inspector 2.17.0 | ഇന്ററാക്ടീവ് ബ്രൗസർ സെഷൻ ആവശ്യമാണ് |
| APIM നയം | പ്രയോഗിച്ചിട്ടില്ല; പണമടച്ചുള്ള ഗേറ്റ്‌വേ ആവശ്യമാണ് |
| രണ്ട് റെപ്ലിക്കകളുള്ള ACA വിന്യാസം | ഐച്ഛികമായ പണമടച്ചുള്ള തിരഞ്ഞെടുപ്പ് |
| യഥാർത്ഥ Entra അല്ലെങ്കിൽ Okta, SAML, PKCE ബ്രൗസർ ഫ്ലോ | രൂപകൽപ്പനപ്രകാരം പ്രാദേശിക ഇഷ്യൂവർമാർ മാത്രം |
| C കമ്പൈലർ ആവശ്യമായ പ്രാദേശിക Windows Rust മാതൃകകൾ | പ്രാദേശിക മെഷീനിൽ കമ്പൈലറില്ല; പ്രസ്താവിച്ച റിവിഷനിൽ അവയുടെ മാതൃകാ CI ജോലികൾ Linux-ൽ വിജയിച്ചു |
| മോഡ്യൂൾ 10 AI Toolkit ഹോസ്റ്റ് സംയോജനം | അതിന്റെ ഓഫ്‌ലൈൻ മാതൃകാ CI ജോലി വിജയിച്ചു; എന്നാൽ അത് യഥാർത്ഥ AI Toolkit ഹോസ്റ്റിനെ പരീക്ഷിക്കുന്നില്ല |
| Foundry ഹോസ്റ്റ് ചെയ്ത റിവിഷനുകളും ഇന്ററാക്ടീവ്-ഹോസ്റ്റ് ഇന്ററോപ്പറബിലിറ്റിയും | തീയതി രേഖപ്പെടുത്തിയ റിമോട്ട് നിരീക്ഷണം പൊതുവായ Learn എൻഡ്‌പോയിന്റും Python SDK ക്ലയന്റും മാത്രമാണ് ഉൾക്കൊള്ളുന്നത്; ടെനന്റ് എൻഡ്‌പോയിന്റോ യഥാർത്ഥ ക്രെഡൻഷ്യലോ Inspector-ഓ VS Code-ഓ ഉപയോഗിച്ചിട്ടില്ല |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` യഥാർത്ഥ പിയറിൽ നിന്ന് | സ്യൂട്ട് SDK നേരിട്ട് ഉപയോഗിക്കുന്നു; ഈ പിശകുകൾ അയയ്ക്കുന്ന ഫ്രീസ് ചെയ്ത പിയർ ഇല്ലാത്തതിനാൽ അവയ്ക്കായി ഒരു സ്റ്റബ് ട്രാൻസ്‌പോർട്ട് ഉപയോഗിക്കുന്നു |
| ഇതിലുപരിയായ Tasks സ്പെക്ക് `ext-tasks@cc9aaac` | Beta എക്സ്റ്റൻഷൻ മാറിയേക്കാം |
| TypeScript അല്ലെങ്കിൽ Rust Tasks; Rust 3.18; Python അല്ലാത്ത സബ്‌സ്‌ക്രിപ്ഷനുകൾ | ബ്രീഫിൽ ആവശ്യമായ ഭാഷകളുടെ പരിധിക്ക് പുറത്താണ് |

## വിവർത്തന തുടർപ്രവർത്തനം

ഉപയോക്താവിന്റെ അഭ്യർത്ഥനപ്രകാരം ഒഴിവാക്കി: വിവർത്തനങ്ങൾ സ്വയമേവ സൃഷ്ടിക്കപ്പെടുന്നു.
വിവർത്തനം ചെയ്ത ഫയലുകളിലോ വിവർത്തന ക്രമീകരണത്തിലോ മാറ്റം വരുത്തിയിട്ടില്ല.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->