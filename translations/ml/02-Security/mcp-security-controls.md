# MCP സുരക്ഷാ നിയന്ത്രണങ്ങൾ

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**നില:** വിപുലമായ റഫറൻസ്. **കണക്കാക്കിയ സമയം:** സജ്ജീകരണം ഒഴികെ 40 മിനിറ്റ്.

**മുൻവ്യവസ്ഥകൾ:** പൂർത്തിയാക്കുക [സുരക്ഷാ പാഠം](./README.md) ഒപ്പം
[സുരക്ഷാ മികച്ച രീതികളുടെ റഫറൻസ്](./mcp-security-best-practices.md) ആദ്യം.
ഒരു ടോക്കണിന്റെ **ഓഡിയൻസ്** അത് ഉദ്ദേശിച്ചിരിക്കുന്ന സേവനത്തെ തിരിച്ചറിയിക്കുന്നു; ഒരു **സ്കോപ്പ്** പേരിടുന്നത് ഒരു
അനുവദനീയ പ്രവർത്തനമാണ്. താഴെ ഉപയോഗിക്കുന്ന OAuth, അഭ്യർത്ഥനാ മാതൃകാ പദങ്ങൾ [വിപുലമായ പദാവലി](./README.md#terms-for-the-advanced-references)
നിർവചിക്കുന്നു. YAML ബ്ലോക്കുകൾ
പ്രദർശനത്തിനുള്ള നയങ്ങളാണ്; നടപ്പിലാക്കാവുന്ന കോൺഫിഗറേഷനുകളല്ല.

## പഠനലക്ഷ്യങ്ങൾ

ഈ റഫറൻസ് വായിച്ചുകഴിഞ്ഞാൽ നിങ്ങൾക്ക് കഴിയുക:

- അഭ്യർത്ഥിച്ച പ്രവർത്തനത്തെ അംഗീകാരം, നില, ഉള്ളടക്ക കൈകാര്യം ചെയ്യൽ നിയന്ത്രണങ്ങളുമായി ബന്ധപ്പെടുത്തുക.
- ഒരു നിയന്ത്രണം എന്താണ് ചെയ്യുന്നതെന്നും സ്വതന്ത്രമായി എന്താണ് പരിശോധിക്കേണ്ടതെന്നും തിരിച്ചറിയുക.

## നിയന്ത്രണങ്ങൾ ഉപയോഗിക്കുക

ആദ്യ അവലോകനത്തിന്, 1–4 വിഭാഗങ്ങൾ വായിക്കുക: അഭ്യർത്ഥനാ അംഗീകാരം, ടോക്കണുകൾ, നില,
വിശ്വാസമില്ലാത്ത ഉള്ളടക്കം. യഥാർഥ പ്രവർത്തനം തിരഞ്ഞെടുത്ത് വിളിക്കുന്നയാൾ,
വിഭവം, ആവശ്യമായ അനുമതി, പരിശോധന പരാജയപ്പെടുമ്പോൾ സംഭവിക്കുന്നത് എന്നിവ രേഖപ്പെടുത്തുക.
5–9 വിഭാഗങ്ങളിൽ കൂടുതൽ സങ്കീർണ്ണമായ സിസ്റ്റങ്ങൾക്കായുള്ള അധിക പ്രോക്സി, ഐസൊലേഷൻ, സപ്ലൈ-ചെയിൻ, പ്രവർത്തന
നിയന്ത്രണങ്ങൾ ഉൾപ്പെടുന്നു.

**പരിശോധിക്കുക:** ഒരു വിളിക്കുന്നയാൾക്ക് സാധുവായ ടോക്കണും മറ്റൊരു ഉപയോക്താവിന്റേതായ ഹാൻഡിലും ഉണ്ട്.
സെർവറിന് ആ ഉപയോക്താവിന്റെ ഡാറ്റ തിരികെ നൽകാനാകുമോ? ഇല്ല. പ്രാമാണീകരിച്ച
വിളിക്കുന്നയാൾക്ക് ആ ഹാൻഡിൽ ഉപയോഗിക്കാൻ അനുമതിയുണ്ടെന്ന് അത് പരിശോധിക്കണം; ഊഹിക്കാനാകാത്ത ഹാൻഡിൽ ഉടമസ്ഥതയുടെ
തെളിവല്ല. ഉദാഹരണത്തിനുള്ള YAML ഒരു പ്രൊഡക്ഷൻ കോൺഫിഗറേഷനിലേക്ക് പകർത്തരുത്.

> **നിലവിലെ മാനദണ്ഡം:** ഈ പ്രമാണം പ്രതിഫലിപ്പിക്കുന്നത്
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> കൂടാതെ ഔദ്യോഗികമായ
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

ഉപയോഗിക്കുക [നിലവിലെ അംഗീകാര ആവശ്യകതകൾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
കൂടാതെ ഈ മൊഡ്യൂളിലെ [അഭ്യർത്ഥനാ മാതൃകയും OAuth ചെക്ക്ലിസ്റ്റും](./README.md#secure-the-current-request-model)
ഈ നിയന്ത്രണങ്ങൾക്കൊപ്പം. നടപ്പിലാക്കാവുന്ന [അംഗീകാര മാതൃക](./samples/cimd-dcr-auth/README.md)
ആധുനിക HTTP serving ഉള്ള SDK 2.4.0 ഉപയോഗിക്കുന്നു.

## അഭ്യർത്ഥനാ അതിരുകൾ

ഓരോ POST-ഉം പ്രത്യേകം അംഗീകരിക്കുക. റിസർവ് ചെയ്ത ഓരോ അഭ്യർത്ഥനയ്ക്കുമുള്ള `_meta`
ഫീൽഡുകളും പൊരുത്തപ്പെടുന്ന `MCP-Protocol-Version`, `Mcp-Method`യും ബാധകമായ
`Mcp-Name` ഹെഡറുകളും ആവശ്യപ്പെടുക. സാധൂകരിക്കുക `Host` കൂടാതെ നിലവിലുള്ള `Origin`യും, ഒരു
പ്രോക്സിക്ക് പിന്നിലാണെങ്കിലും; വ്യക്തമായി വിശ്വസനീയമാക്കിയ പ്രോക്സിയിൽ നിന്നുള്ള ഫോർവേഡ് ചെയ്ത ഹെഡറുകൾ മാത്രം വിശ്വസിക്കുക.
MCP-യിൽ initialization handshake, session ID, GET event endpoint, അല്ലെങ്കിൽ
session മുഴുവനുള്ള അനുമതി നൽകൽ എന്നിവയില്ല `2026-07-28`.

ഉപയോഗിക്കുക `server/discover` കഴിവുകൾക്കായി. വിളിക്കുന്നയാളെ ആശ്രയിച്ചുള്ള കാഷ് ചെയ്ത ഫലങ്ങൾ
സ്വകാര്യമായി സൂക്ഷിക്കുക (`cacheScope: "private"`); `ttlMs` പുതുമയെക്കുറിച്ചുള്ള സൂചനയാണ്; അനുമതി
മറികടക്കാനുള്ളതല്ല. ഫലങ്ങൾ ഉപയോഗിക്കുന്നത് `resultType`; MRTR വീണ്ടും ശ്രമിക്കുമ്പോൾ
`inputResponses` യും അപാരദർശകമായ `requestState` യും ഉണ്ടാകും; ആദ്യ കോൾ പോലെതന്നെ അവയ്ക്കും അംഗീകാര
പരിശോധനകൾ വേണം. സെൻസിറ്റീവ് നിലയെ കൈകടത്തൽ,
വ്യത്യസ്ത ഉപയോക്താക്കൾ തമ്മിലുള്ള പുനരുപയോഗം, കാലാവധി കഴിയൽ, വീണ്ടും പ്ലേ ചെയ്യൽ എന്നിവയിൽ നിന്ന് സംരക്ഷിക്കുക.

Model Context Protocol (MCP) പരമ്പരാഗത സോഫ്റ്റ്‌വെയർ സുരക്ഷയെയും AI-നിർദ്ദിഷ്ട ഭീഷണികളെയും അഭിസംബോധന ചെയ്യുന്ന മെച്ചപ്പെട്ട സുരക്ഷാ നിയന്ത്രണങ്ങളോടെ ഗണ്യമായി പുരോഗമിച്ചിട്ടുണ്ട്. OWASP MCP Top 10 ചട്ടക്കൂടിനോട് പൊരുത്തപ്പെടുന്ന സുരക്ഷിത MCP നടപ്പാക്കലുകൾക്കായുള്ള സമഗ്ര സുരക്ഷാ നിയന്ത്രണങ്ങൾ ഈ പ്രമാണം നൽകുന്നു.

## 🏔️ പ്രായോഗിക സുരക്ഷാ പരിശീലനം

സുരക്ഷ നടപ്പിലാക്കുന്നതിൽ പ്രായോഗിക അനുഭവം നേടാൻ, ഞങ്ങൾ ശുപാർശ ചെയ്യുന്നത് **[MCP Security Summit Workshop (ഷെർപ്പ)](https://azure-samples.github.io/sherpa/)** - “ദുർബലമായത് → ചൂഷണം → പരിഹാരം → സാധൂകരണം” എന്ന രീതിയിൽ Azure-ൽ MCP സെർവറുകൾ സുരക്ഷിതമാക്കാനുള്ള സമഗ്രമായ മാർഗനിർദേശിത യാത്ര.

ഈ പ്രമാണത്തിലെ എല്ലാ സുരക്ഷാ നിയന്ത്രണങ്ങളും പൊരുത്തപ്പെടുന്നത് **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, യോടാണ്; ഇത് OWASP MCP Top 10 അപകടസാധ്യതകൾക്കായി റഫറൻസ് ആർക്കിടെക്ചറുകളും Azure-നിർദ്ദിഷ്ട നടപ്പാക്കൽ മാർഗനിർദേശങ്ങളും നൽകുന്നു.

## **നിർബന്ധമായ സുരക്ഷാ ആവശ്യകതകൾ**

### **MCP Specification-ൽ നിന്നുള്ള നിർണായക നിരോധനങ്ങൾ:**

> **നിരോധിച്ചിരിക്കുന്നു**: MCP സെർവറുകൾ **ചെയ്യരുത്** MCP സെർവറിനായി വ്യക്തമായി നൽകിയിട്ടില്ലാത്ത ടോക്കണുകൾ സ്വീകരിക്കുക
>
> **നിരോധിച്ചിരിക്കുന്നു**: MCP സെർവറുകൾ **ചെയ്യരുത്** ഒരു നിലാ ഹാൻഡിൽ കൈവശമുണ്ടെന്നത് പ്രാമാണീകരണമായി കണക്കാക്കുക
>
> **ആവശ്യമാണ്**: അംഗീകാരം നടപ്പിലാക്കുന്ന MCP സെർവറുകൾ **ചെയ്യണം** എത്തുന്ന എല്ലാ അഭ്യർത്ഥനകളും പരിശോധിക്കുക
>
> **നിർബന്ധമാണ്**: സ്ഥിരമായ മൂന്നാം കക്ഷി ക്ലയന്റ് ID ഉപയോഗിക്കുന്ന MCP പ്രോക്സി സെർവറുകൾ
> **ചെയ്യണം** അംഗീകാരം ഫോർവേഡ് ചെയ്യുന്നതിന് മുമ്പ് ഓരോ MCP ക്ലയന്റിൽ നിന്നും സമ്മതം നേടുക

---

## 1. **പ്രാമാണീകരണവും അംഗീകാരവും സംബന്ധിച്ച നിയന്ത്രണങ്ങൾ**

### **ബാഹ്യ ഐഡന്റിറ്റി പ്രൊവൈഡർ സംയോജനം**

**MCP Specification `2026-07-28`** MCP സെർവറുകൾക്ക് ഏൽപ്പിക്കാൻ അനുവദിക്കുന്നു
ബാഹ്യ ഐഡന്റിറ്റി പ്രൊവൈഡർമാർക്ക് പ്രാമാണീകരണം. HTTP
ട്രാൻസ്‌പോർട്ടുകൾക്കുള്ള അംഗീകാരം ഓരോ അഭ്യർത്ഥനയിലും വിലയിരുത്തുന്നു; പ്രാദേശിക stdio സെർവറുകൾ ക്രെഡൻഷ്യലുകൾ
അവയുടെ പരിതസ്ഥിതിയിൽ നിന്ന് നേടുന്നു.

**അഭിസംബോധന ചെയ്യുന്ന OWASP MCP അപകടസാധ്യത**: [MCP07 - അപര്യാപ്തമായ പ്രാമാണീകരണവും അംഗീകാരവും](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**സുരക്ഷാ നേട്ടങ്ങൾ:**
1. **സ്വയം നിർമ്മിക്കുന്ന പ്രാമാണീകരണത്തിലെ അപകടസാധ്യതകൾ കുറയ്ക്കുന്നു**: സ്വന്തമായി ഐഡന്റിറ്റി പ്രൊവൈഡർ നടപ്പിലാക്കേണ്ടതില്ല; എന്നിരുന്നാലും സെർവർ ടോക്കണുകൾ സാധൂകരിക്കുകയും അനുമതികൾ നടപ്പിലാക്കുകയും വേണം
2. **എന്റർപ്രൈസ്-തല സുരക്ഷ**: വിപുലമായ സുരക്ഷാ സവിശേഷതകളുള്ള Microsoft Entra ID പോലുള്ള സ്ഥാപിത ഐഡന്റിറ്റി പ്രൊവൈഡർമാരെ പ്രയോജനപ്പെടുത്തുന്നു
3. **കേന്ദ്രീകൃത ഐഡന്റിറ്റി മാനേജ്മെന്റ്**: ഉപയോക്തൃ ജീവിതചക്ര മാനേജ്മെന്റ്, ആക്സസ് നിയന്ത്രണം, അനുസരണ ഓഡിറ്റിംഗ് എന്നിവ ലളിതമാക്കുന്നു
4. **മൾട്ടി-ഫാക്ടർ പ്രാമാണീകരണം**: എന്റർപ്രൈസ് ഐഡന്റിറ്റി പ്രൊവൈഡർമാരിൽ നിന്നുള്ള MFA കഴിവുകൾ പ്രയോജനപ്പെടുത്തുന്നു
5. **നിബന്ധനാപരമായ ആക്സസ് നയങ്ങൾ**: അപകടസാധ്യതയെ അടിസ്ഥാനമാക്കിയുള്ള ആക്സസ് നിയന്ത്രണങ്ങളും അനുകൂലനാത്മക പ്രാമാണീകരണവും പ്രയോജനപ്പെടുത്തുന്നു

**നടപ്പാക്കൽ ആവശ്യകതകൾ:**
- **ക്ലയന്റ് രജിസ്ട്രേഷൻ**: Client ID Metadata Documents അല്ലെങ്കിൽ
  മുൻകൂർ രജിസ്ട്രേഷൻ മുൻഗണന നൽകുക; അനുയോജ്യതയ്ക്കായി മാത്രം ഒഴിവാക്കപ്പെട്ട Dynamic Client Registration ഉപയോഗിക്കുക
  അനുയോജ്യത
- **ടോക്കൺ ഓഡിയൻസ് സാധൂകരണം**: എല്ലാ ടോക്കണുകളും MCP സെർവറിനായി വ്യക്തമായി നൽകിയതാണെന്ന് പരിശോധിക്കുക
- **ഇഷ്യൂവർ പരിശോധന**: ടോക്കൺ ഇഷ്യൂവർ പ്രതീക്ഷിക്കുന്ന ഐഡന്റിറ്റി പ്രൊവൈഡറുമായി പൊരുത്തപ്പെടുന്നുവെന്ന് സാധൂകരിക്കുക
- **ഒപ്പ് പരിശോധന**: ടോക്കണിന്റെ സമഗ്രത ക്രിപ്റ്റോഗ്രാഫിക് രീതിയിൽ സാധൂകരിക്കുക
- **കാലാവധി നടപ്പിലാക്കൽ**: ടോക്കണിന്റെ കാലാവധി പരിധികൾ കർശനമായി നടപ്പിലാക്കുക
- **സ്കോപ്പ് സാധൂകരണം**: അഭ്യർത്ഥിച്ച പ്രവർത്തനങ്ങൾക്ക് അനുയോജ്യമായ അനുമതികൾ ടോക്കണുകളിൽ ഉണ്ടെന്ന് ഉറപ്പാക്കുക
- **കണ്ടെത്തൽ**: RFC 9728 Protected Resource Metadata പ്രസിദ്ധീകരിച്ച് അതിന്റെ
  URL `WWW-Authenticate`പരസ്യപ്പെടുത്തുക; authorization server metadata കണ്ടെത്തേണ്ടത്
  വിഭവത്തിൽ നിന്നാണ്, പരിശോധിക്കാത്ത ടോക്കണിൽ നിന്നല്ല
- **അംഗീകാര കോഡ് ഫ്ലോ**: PKCE നിർബന്ധമാക്കുക **S256**, കൃത്യമായ റീഡയറക്ട് URI-കൾ, കൂടാതെ
  RFC 8707 `resource` അംഗീകാര, ടോക്കൺ അഭ്യർത്ഥനകളിൽ രണ്ടിലും
- **പ്രതികരണ ഇഷ്യൂവർ**: ഉണ്ടെങ്കിൽ RFC 9207 മൂല്യം താരതമ്യം ചെയ്യുക `iss` ഇഷ്യൂവറുമായി കൃത്യമായി
  റീഡയറക്ട് ചെയ്യുന്നതിന് മുമ്പ് രേഖപ്പെടുത്തിയതുമായി; പരസ്യപ്പെടുത്തിയിട്ടില്ലെങ്കിലും. സെർവർ പിന്തുണ പരസ്യപ്പെടുത്തിയിട്ടുണ്ടെങ്കിൽ, കോഡ് കൈമാറുന്നതിന് മുമ്പ് അതിന്റെ അഭാവം നിരസിക്കുക
  സെർവർ പിന്തുണ പരസ്യപ്പെടുത്തിയിട്ടുണ്ടെങ്കിൽ, കോഡ് കൈമാറുന്നതിന് മുമ്പ് അതിന്റെ അഭാവം നിരസിക്കുക
- **ക്രെഡൻഷ്യൽ ബന്ധിപ്പിക്കൽ**: ഇഷ്യൂവർ അടിസ്ഥാനത്തിൽ രജിസ്ട്രേഷനുകളും ടോക്കണുകളും സൂക്ഷിക്കുക;
  അംഗീകാര സെർവറുകൾ മാറ്റുമ്പോൾ പുതിയ രജിസ്ട്രേഷൻ നേടുക
- **മെറ്റാഡാറ്റ ലഭ്യമാക്കലുകൾ**: CIMD നടപ്പിലാക്കുക/OAuth പുറപ്പെടുന്ന അഭ്യർത്ഥനകൾക്കായുള്ള അനുവദനപ്പട്ടികകൾ, പരിഹരിച്ച വിലാസങ്ങളുടെ
  സാധൂകരണം, റീഡയറക്ട് വീണ്ടും സാധൂകരിക്കൽ, വലുപ്പ/സമയപരിധികൾ എന്നിവ SSRF തടയാൻ നടപ്പിലാക്കുക

### **അംഗീകാര ലോജിക് സുരക്ഷ**

**നിർണായക നിയന്ത്രണങ്ങൾ:**
- **സമഗ്ര അംഗീകാര ഓഡിറ്റുകൾ**: എല്ലാ അംഗീകാര തീരുമാന ഘട്ടങ്ങളുടെയും പതിവ് സുരക്ഷാ അവലോകനങ്ങൾ
- **സുരക്ഷിത പരാജയ ഡിഫോൾട്ടുകൾ**: അംഗീകാര ലോജിക്കിന് തീർച്ചയായ തീരുമാനം എടുക്കാനാകാത്തപ്പോൾ ആക്സസ് നിരസിക്കുക
- **അനുമതി അതിരുകൾ**: വ്യത്യസ്ത അധികാര നിലകളും വിഭവ ആക്സസും തമ്മിൽ വ്യക്തമായ വേർതിരിവ്
- **ഓഡിറ്റ് ലോഗിംഗ്**: സുരക്ഷാ നിരീക്ഷണത്തിനായി എല്ലാ അംഗീകാര തീരുമാനങ്ങളും പൂർണമായി രേഖപ്പെടുത്തുക
- **പതിവ് ആക്സസ് അവലോകനങ്ങൾ**: ഉപയോക്തൃ അനുമതികളും അധികാര നിയോഗങ്ങളും കാലാകാലങ്ങളിൽ സാധൂകരിക്കുക

## 2. **ടോക്കൺ സുരക്ഷയും പാസ്‌ത്രൂ തടയലും**

**അഭിസംബോധന ചെയ്യുന്ന OWASP MCP അപകടസാധ്യത**: [MCP01 - ടോക്കൺ ദുര്‍വ്യവസ്ഥയും രഹസ്യവിവര ചോർച്ചയും](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **ടോക്കൺ പാസ്‌ത്രൂ തടയൽ**

**ടോക്കൺ പാസ്‌ത്രൂ വ്യക്തമായി നിരോധിച്ചിരിക്കുന്നു** നിർണായക സുരക്ഷാ അപകടസാധ്യതകൾ കാരണം MCP Authorization Specification-ൽ:

**അഭിസംബോധന ചെയ്യുന്ന സുരക്ഷാ അപകടസാധ്യതകൾ:**
- **നിയന്ത്രണങ്ങൾ മറികടക്കൽ**: നിരക്ക് നിയന്ത്രണം, അഭ്യർത്ഥനാ സാധൂകരണം, ട്രാഫിക് നിരീക്ഷണം തുടങ്ങിയ അത്യാവശ്യ സുരക്ഷാ നിയന്ത്രണങ്ങൾ മറികടക്കുന്നു
- **ഉത്തരവാദിത്ത അപകടസാധ്യത**: ഏത് ക്ലയന്റും ഇടനിലക്കാരനുമാണ് പ്രവർത്തനം നടത്തിയതെന്ന് മറയ്ക്കാം; അതുവഴി ഓഡിറ്റും സംഭവ അന്വേഷണവും ബുദ്ധിമുട്ടാകുന്നു
- **പ്രോക്സി അധിഷ്ഠിത ഡാറ്റ ചോർത്തൽ**: അനധികൃത ഡാറ്റ ആക്സസിനായി സെർവറുകളെ പ്രോക്സികളായി ഉപയോഗിക്കാൻ ദുഷ്ടപ്രവർത്തകരെ പ്രാപ്തരാക്കുന്നു
- **വിശ്വാസ അതിർത്തി ലംഘനങ്ങൾ**: ടോക്കണുകളുടെ ഉറവിടത്തെക്കുറിച്ചുള്ള താഴത്തെ നിലയിലെ സേവനങ്ങളുടെ വിശ്വാസ അനുമാനങ്ങൾ തകർക്കുന്നു
- **പാർശ്വചലനം**: ഒന്നിലധികം സേവനങ്ങളിലുടനീളമുള്ള അപഹരിക്കപ്പെട്ട ടോക്കണുകൾ ആക്രമണം കൂടുതൽ വ്യാപിപ്പിക്കുന്നു

**നടപ്പാക്കൽ നിയന്ത്രണങ്ങൾ:**
```yaml
Token Validation Requirements:
  audience_validation: MANDATORY
  issuer_verification: MANDATORY  
  signature_check: MANDATORY
  expiration_enforcement: MANDATORY
  scope_validation: MANDATORY
  
Token Lifecycle Management:
  rotation_frequency: "Short-lived tokens preferred"
  secure_storage: "Azure Key Vault or equivalent"
  transmission_security: "TLS 1.3 minimum"
  replay_protection: "Implemented via nonce/timestamp"
```

### **സുരക്ഷിത ടോക്കൺ മാനേജ്മെന്റ് മാതൃകകൾ**

**മികച്ച രീതികൾ:**
- **കുറഞ്ഞ കാലാവധിയുള്ള ടോക്കണുകൾ**: ടോക്കണുകൾ പതിവായി പുതുക്കി വെളിപ്പെടാവുന്ന കാലയളവ് കുറയ്ക്കുക
- **ആവശ്യസമയത്ത് നൽകൽ**: നിർദ്ദിഷ്ട പ്രവർത്തനങ്ങൾക്ക് ആവശ്യമുള്ളപ്പോൾ മാത്രം ടോക്കണുകൾ നൽകുക
- **സുരക്ഷിത സംഭരണം**: ഹാർഡ്‌വെയർ സുരക്ഷാ മൊഡ്യൂളുകൾ ഉപയോഗിക്കുക (HSM-കൾ) അല്ലെങ്കിൽ സുരക്ഷിത കീ വോൾട്ടുകൾ
- **ടോക്കൺ ബന്ധിപ്പിക്കൽ**: ഉദ്ദേശിച്ച MCP-യ്ക്കായുള്ള ടോക്കൺ ഓഡിയൻസും ഇഷ്യൂവറും സാധൂകരിക്കുക
  വിഭവം, ക്ലയന്റ്, പ്രവർത്തനം
- **നിരീക്ഷണവും മുന്നറിയിപ്പും**: ടോക്കൺ ദുരുപയോഗമോ അനധികൃത ആക്സസ് രീതികളോ തത്സമയം കണ്ടെത്തുക

## 3. **ആപ്ലിക്കേഷൻ നില സുരക്ഷാ നിയന്ത്രണങ്ങൾ**

### **നിലാ ഹാൻഡിൽ ഹൈജാക്കിംഗ് തടയൽ**

**അഭിസംബോധന ചെയ്യുന്ന ആക്രമണ മാർഗങ്ങൾ:**
- **ഹാൻഡിൽ ഊഹിക്കൽ**: മുൻകൂട്ടി പ്രവചിക്കാവുന്ന ഐഡന്റിഫയറുകൾ മറ്റൊരു വിളിക്കുന്നയാളുടെ നില വെളിപ്പെടുത്തുന്നു
- **വ്യത്യസ്ത ഉപയോക്താക്കൾക്കിടയിലെ പുനരുപയോഗം**: മോഷ്ടിച്ച ഹാൻഡിൽ മറ്റൊരു ഐഡന്റിറ്റിയോടെ ഉപയോഗിക്കുന്നു
- **പരോക്ഷ അംഗീകാരം**: ഒരു ഹാൻഡിൽ കൈവശമുണ്ടെന്നത് തെറ്റായി
  ആക്സസ് തെളിവായി കണക്കാക്കുന്നു

**നിലാ ഹാൻഡിൽ നിയന്ത്രണങ്ങൾ:**

```yaml
State Handle Generation:
  randomness_source: "Cryptographically secure RNG"
  entropy_bits: 128 # Minimum recommended
  format: "Base64url encoded"
  predictability: "MUST be non-deterministic"

State Binding:
  user_binding: "Bind server-side to the authenticated principal"
  authorization: "Recheck on every request"
  client_input: "Never trust a client-supplied user ID"
  
State Lifecycle:
  expiration: "Configurable timeout policies"
  rotation: "After privilege escalation events"
  invalidation: "Immediate on security events"
  cleanup: "Automated expired state removal"
```

**ട്രാൻസ്‌പോർട്ട് സുരക്ഷ:**
- **HTTPS നിർബന്ധമാക്കൽ**: വിദൂര HTTP ട്രാൻസ്‌പോർട്ടുകൾക്ക് HTTPS നിർബന്ധമാക്കുക
- **ക്രെഡൻഷ്യൽ കൈകാര്യം ചെയ്യൽ**: ഓരോ HTTP അഭ്യർത്ഥനയിലും അംഗീകാരം അയയ്ക്കുകയും സാധൂകരിക്കുകയും ചെയ്യുക
- **stdio ഐസൊലേഷൻ**: പ്രോസസ് ഐസൊലേഷനും
  പരിതസ്ഥിതി ക്രെഡൻഷ്യൽ നിയന്ത്രണങ്ങളും ഉപയോഗിച്ച് പ്രാദേശിക stdio സെർവറുകളെ സംരക്ഷിക്കുക

### **സ്റ്റേറ്റ്ഫുൾ, സ്റ്റേറ്റ്ലെസ് പരിഗണനകൾ**

MCP `2026-07-28` പ്രോട്ടോക്കോൾ തലത്തിൽ സ്റ്റേറ്റ്ലെസ് ആണ്. എന്നിരുന്നാലും ആപ്ലിക്കേഷനുകൾക്ക്
ഒരു ടൂൾ കോൾ വഴി വ്യക്തമായ ഹാൻഡിൽ തിരികെ നൽകി, പിന്നീടുള്ള കോളുകളിൽ
അത് സാധാരണ ആർഗ്യുമെന്റായി സ്വീകരിച്ച് നില നിലനിർത്താം.

- ഒരൊറ്റ ട്രാൻസ്‌പോർട്ട് കണക്ഷനിൽ നിന്ന് സ്വതന്ത്രമായി നില സംഭരിക്കുക.
- സെർവർ ഭാഗത്ത് നിലാ ഹാൻഡിലുകളെ പ്രാമാണീകരിച്ച പ്രിൻസിപ്പലുമായി ബന്ധിപ്പിക്കുക.
- ഒരു ഹാൻഡിലിനെ പേരായി കാണുക; കൈവശമുള്ളയാൾക്ക് അധികാരം നൽകുന്ന ക്രെഡൻഷ്യലായി കാണരുത്.
- കാലഹരണപ്പെട്ട ഹാൻഡിലുകൾക്കായി കാലാവധിയും വീണ്ടെടുക്കൽ രീതിയും നിർവചിക്കുക.

## 4. **AI-നിർദ്ദിഷ്ട സുരക്ഷാ നിയന്ത്രണങ്ങൾ**

**അഭിസംബോധന ചെയ്യുന്ന OWASP MCP അപകടസാധ്യതകൾ**:
- [MCP06 - ഉദ്ദേശ പ്രവാഹ അട്ടിമറി](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - ടൂൾ വിഷപ്പെടുത്തൽ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - കമാൻഡ് ഇൻജക്ഷനും നിർവഹണവും](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **പ്രോംപ്റ്റ് ഇൻജക്ഷൻ പ്രതിരോധം**

**Microsoft Prompt Shields സംയോജനം:**
```yaml
Detection Mechanisms:
  - "Advanced ML-based instruction detection"
  - "Contextual analysis of external content"
  - "Real-time threat pattern recognition"
  
Protection Techniques:
  - "Spotlighting trusted vs untrusted content"
  - "Delimiter systems for content boundaries"  
  - "Data marking for content source identification"
  
Integration Points:
  - "Azure Content Safety service"
  - "Real-time content filtering"
  - "Threat intelligence updates"
```

**നടപ്പാക്കൽ നിയന്ത്രണങ്ങൾ:**

- **ഇൻപുട്ട് സാധൂകരണം**: ആർഗ്യുമെന്റുകളിൽ സ്കീമകളും ബിസിനസ് നിയന്ത്രണങ്ങളും നടപ്പിലാക്കുക;
  ടൂൾ ഔട്ട്പുട്ട്, വീണ്ടെടുത്ത ഉള്ളടക്കം, മെറ്റാഡാറ്റ എന്നിവയെ വിശ്വാസമില്ലാത്ത ഡാറ്റയായി കാണുക; ഒരിക്കലും
  നിർദ്ദേശങ്ങളായോ അധികാരമായോ കാണരുത്
- **ഉള്ളടക്ക അതിർത്തി നിർവചിക്കൽ**: സിസ്റ്റം നിർദ്ദേശങ്ങളും ഉപയോക്തൃ ഉള്ളടക്കവും തമ്മിൽ വ്യക്തമായ വേർതിരിവ്
- **നിർദ്ദേശങ്ങളുടെ ശ്രേണി**: വൈരുദ്ധ്യമുള്ള നിർദ്ദേശങ്ങൾക്കായുള്ള ശരിയായ മുൻഗണനാ നിയമങ്ങൾ
- **ഔട്ട്പുട്ട് നിരീക്ഷണം**: ഹാനികരമോ കൈകടത്തിയതോ ആയിരിക്കാവുന്ന ഔട്ട്പുട്ടുകൾ കണ്ടെത്തൽ

### **ടൂൾ വിഷപ്പെടുത്തൽ തടയൽ**

**ടൂൾ സുരക്ഷാ ചട്ടക്കൂട്:**
```yaml
Tool Definition Protection:
  validation:
    - "Schema validation against expected formats"
    - "Content analysis for malicious instructions" 
    - "Parameter injection detection"
    - "Hidden instruction identification"
  
  integrity_verification:
    - "Cryptographic hashing of tool definitions"
    - "Digital signatures for tool packages"
    - "Version control with change auditing"
    - "Tamper detection mechanisms"
  
  monitoring:
    - "Real-time change detection"
    - "Behavioral analysis of tool usage"
    - "Anomaly detection for execution patterns"
    - "Automated alerting for suspicious modifications"
```

**ഡൈനാമിക് ടൂൾ മാനേജ്മെന്റ്:**
- **അംഗീകാര പ്രവാഹങ്ങൾ**: ടൂൾ മാറ്റങ്ങൾക്ക് ഉപയോക്താവിന്റെ വ്യക്തമായ സമ്മതം
- **മുൻപത്തെ നിലയിലേക്ക് മടക്കാനുള്ള കഴിവുകൾ**: മുൻപത്തെ ടൂൾ പതിപ്പുകളിലേക്ക് മടങ്ങാനുള്ള കഴിവ്
- **മാറ്റങ്ങളുടെ ഓഡിറ്റിംഗ്**: ടൂൾ നിർവചനങ്ങളിലെ മാറ്റങ്ങളുടെ പൂർണ ചരിത്രം
- **അപകടസാധ്യത വിലയിരുത്തൽ**: ടൂൾ സുരക്ഷാ നിലയുടെ സ്വയമേവയുള്ള വിലയിരുത്തൽ

## 5. **Confused Deputy ആക്രമണം തടയൽ**

### **OAuth പ്രോക്സി സുരക്ഷ**

**ആക്രമണം തടയാനുള്ള നിയന്ത്രണങ്ങൾ:**
```yaml
Client Registration:
  preferred_methods:
    - "Pre-registration when client and server have an existing relationship"
    - "Client ID Metadata Documents for clients without prior registration"
  compatibility_fallback:
    - "Dynamic Client Registration only when CIMD is unavailable"
    - "Consent bypass prevention mechanisms"  
    - "Cookie-based consent validation"
    - "Redirect URI strict validation"
    
  authorization_flow:
    - "PKCE implementation (OAuth 2.1)"
    - "State parameter validation"
    - "Authorization code binding"
    - "Nonce verification for ID tokens"
```

**നടപ്പാക്കൽ ആവശ്യകതകൾ:**
- **ക്ലയന്റ് രജിസ്ട്രേഷൻ**: മുൻകൂർ രജിസ്ട്രേഷനോ Client ID Metadata
  Documents-നോ മുൻഗണന നൽകുക; Dynamic Client Registration-നെ അനുയോജ്യതയ്ക്കുള്ള പകരം മാർഗമായി കാണുക
- **ഉപയോക്തൃ സമ്മത പരിശോധന**: സ്ഥിരമായ മൂന്നാം കക്ഷി ക്ലയന്റ് ഉപയോഗിക്കുന്ന MCP പ്രോക്സികൾ
  അംഗീകാരം ഫോർവേഡ് ചെയ്യുന്നതിന് മുമ്പ് ഓരോ ക്ലയന്റിൽ നിന്നും സമ്മതം നേടണം
- **റീഡയറക്ട് URI സാധൂകരണം**: റീഡയറക്ട് ലക്ഷ്യസ്ഥാനങ്ങൾ അനുവദനപ്പട്ടിക ഉപയോഗിച്ച് കർശനമായി സാധൂകരിക്കുക
- **അംഗീകാര കോഡ് സംരക്ഷണം**: ഒരിക്കൽ മാത്രം ഉപയോഗിക്കാവുന്ന, കുറഞ്ഞ കാലാവധിയുള്ള കോഡുകൾ
- **ക്ലയന്റ് ഐഡന്റിറ്റി പരിശോധന**: ക്ലയന്റ് ക്രെഡൻഷ്യലുകളും മെറ്റാഡാറ്റയും ശക്തമായി സാധൂകരിക്കുക

## 6. **ടൂൾ നിർവഹണ സുരക്ഷ**

### **സാൻഡ്‌ബോക്സിംഗും ഐസൊലേഷനും**

**കണ്ടെയ്‌നർ അധിഷ്ഠിത ഐസൊലേഷൻ:**
```yaml
Execution Environment:
  containerization: "Docker/Podman with security profiles"
  resource_limits:
    cpu: "Configurable CPU quotas"
    memory: "Memory usage restrictions"
    disk: "Storage access limitations"
    network: "Network policy enforcement"
  
  privilege_restrictions:
    user_context: "Non-root execution mandatory"
    capability_dropping: "Remove unnecessary Linux capabilities"
    syscall_filtering: "Seccomp profiles for syscall restriction"
    filesystem: "Read-only root with minimal writable areas"
```

**പ്രോസസ് ഐസൊലേഷൻ:**
- **പ്രോസസുകൾക്കായി വേർതിരിച്ച സന്ദർഭങ്ങൾ**: ഓരോ ടൂൾ നിർവഹണവും ഐസൊലേറ്റ് ചെയ്ത പ്രോസസ് ഇടത്തിൽ നടത്തുക
- **പ്രോസസുകൾക്കിടയിലെ ആശയവിനിമയം**: സാധൂകരണമുള്ള സുരക്ഷിത IPC സംവിധാനങ്ങൾ
- **പ്രോസസ് നിരീക്ഷണം**: റൺടൈം പെരുമാറ്റ വിശകലനവും അസാധാരണത്വ കണ്ടെത്തലും
- **വിഭവ നിയന്ത്രണം**: CPU, മെമ്മറി, I/O പ്രവർത്തനങ്ങൾ എന്നിവയ്ക്ക് കർശന പരിധികൾ

### **ഏറ്റവും കുറഞ്ഞ അധികാരം നടപ്പിലാക്കൽ**

**അനുമതി മാനേജ്മെന്റ്:**
```yaml
Access Control:
  file_system:
    - "Minimal required directory access"
    - "Canonicalize paths and enforce a filesystem jail, including symlinks"
    - "Read-only access where possible"
    - "Temporary file cleanup automation"
    
  network_access:
    - "Explicit allowlist for external connections"
    - "DNS resolution restrictions" 
    - "Port access limitations"
    - "SSL/TLS certificate validation"
  
  system_resources:
    - "No administrative privilege elevation"
    - "Limited system call access"
    - "No hardware device access"
    - "Restricted environment variable access"
```

## 7. **സപ്ലൈ-ചെയിൻ സുരക്ഷാ നിയന്ത്രണങ്ങൾ**

**അഭിസംബോധന ചെയ്യുന്ന OWASP MCP അപകടസാധ്യത**: [MCP04 - സോഫ്റ്റ്‌വെയർ സപ്ലൈ-ചെയിൻ ആക്രമണങ്ങളും ആശ്രിത ഘടകങ്ങളിലെ കൈകടത്തലും](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **ആശ്രിത ഘടകങ്ങളുടെ പരിശോധന**

**സമഗ്ര ഘടക സുരക്ഷ:**
```yaml
Software Dependencies:
  scanning: 
    - "Automated vulnerability scanning (GitHub Advanced Security)"
    - "License compliance verification"
    - "Known vulnerability database checks"
    - "Malware detection and analysis"
  
  verification:
    - "Package signature verification"
    - "Checksum validation"
    - "Provenance attestation"
    - "Software Bill of Materials (SBOM)"

AI Components:
  model_verification:
    - "Model provenance validation"
    - "Training data source verification" 
    - "Model behavior testing"
    - "Adversarial robustness assessment"
  
  service_validation:
    - "Third-party API security assessment"
    - "Service level agreement review"
    - "Data handling compliance verification"
    - "Incident response capability evaluation"
```

### **തുടർച്ചയായ നിരീക്ഷണം**

**സപ്ലൈ-ചെയിൻ ഭീഷണി കണ്ടെത്തൽ:**
- **ആശ്രിത ഘടകങ്ങളുടെ ആരോഗ്യ നിരീക്ഷണം**: സുരക്ഷാ പ്രശ്നങ്ങൾക്കായി എല്ലാ ആശ്രിത ഘടകങ്ങളും തുടർച്ചയായി വിലയിരുത്തുക
- **ഭീഷണി ഇന്റലിജൻസ് സംയോജനം**: ഉയർന്നുവരുന്ന സപ്ലൈ-ചെയിൻ ഭീഷണികളെക്കുറിച്ചുള്ള തത്സമയ അപ്ഡേറ്റുകൾ
- **പെരുമാറ്റ വിശകലനം**: ബാഹ്യ ഘടകങ്ങളിലെ അസാധാരണ പെരുമാറ്റം കണ്ടെത്തുക
- **സ്വയമേവയുള്ള പ്രതികരണം**: അപഹരിക്കപ്പെട്ട ഘടകങ്ങളെ ഉടൻ നിയന്ത്രണത്തിലാക്കുക

## 8. **നിരീക്ഷണവും കണ്ടെത്തലും സംബന്ധിച്ച നിയന്ത്രണങ്ങൾ**

**അഭിസംബോധന ചെയ്യുന്ന OWASP MCP അപകടസാധ്യത**: [MCP08 - ഓഡിറ്റിന്റെയും ടെലിമെട്രിയുടെയും അഭാവം](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **സുരക്ഷാ വിവരങ്ങളും ഇവന്റ് മാനേജ്മെന്റും (SIEM)**

**സമഗ്ര ലോഗിംഗ് തന്ത്രം:**
```yaml
Authentication Events:
  - "All authentication attempts (success/failure)"
  - "Token issuance and validation events"
  - "Application state handle creation, expiry, and revocation"
  - "Authorization decisions and policy evaluations"

Tool Execution:
  - "Tool name and authorization outcome, with sensitive parameters redacted"
  - "Execution duration and resource usage"
  - "Content analysis outcome without raw sensitive output"
  - "Error conditions and exception handling"

Security Events:
  - "Potential prompt injection attempts"
  - "Tool poisoning detection events"
  - "Cross-principal state handle use"
  - "Unusual access patterns and anomalies"
```

### **തത്സമയ ഭീഷണി കണ്ടെത്തൽ**

**പെരുമാറ്റ വിശകലനം:**
- **ഉപയോക്തൃ പെരുമാറ്റ വിശകലനം (UBA)**: അസാധാരണമായ ഉപയോക്തൃ ആക്‌സസ് രീതികൾ കണ്ടെത്തൽ
- **എന്റിറ്റി പെരുമാറ്റ വിശകലനം (EBA)**: MCP സെർവറിന്റെയും ടൂളുകളുടെയും പെരുമാറ്റം നിരീക്ഷിക്കൽ
- **മെഷീൻ ലേണിംഗ് അടിസ്ഥാനമാക്കിയുള്ള അപാകത കണ്ടെത്തൽ**: AI ഉപയോഗിച്ച് സുരക്ഷാ ഭീഷണികൾ തിരിച്ചറിയൽ
- **ഭീഷണി ഇന്റലിജൻസ് പരസ്പരബന്ധം**: നിരീക്ഷിച്ച പ്രവർത്തനങ്ങളെ അറിയപ്പെടുന്ന ആക്രമണ രീതികളുമായി താരതമ്യം ചെയ്യൽ

## 9. **സംഭവ പ്രതികരണവും വീണ്ടെടുക്കലും**

### **ഓട്ടോമേറ്റഡ് പ്രതികരണ ശേഷികൾ**

**ഉടനടിയുള്ള പ്രതികരണ നടപടികൾ:**
```yaml
Threat Containment:
  access_containment:
    - "Revoke affected credentials and application state handles"
    - "Account lockout procedures"
    - "Access privilege revocation"
  
  system_isolation:
    - "Network segmentation activation"
    - "Service isolation protocols"
    - "Communication channel restriction"

Recovery Procedures:
  credential_rotation:
    - "Automated token refresh"
    - "API key regeneration"
    - "Certificate renewal"
  
  system_restoration:
    - "Clean state restoration"
    - "Configuration rollback"
    - "Service restart procedures"
```

### **ഫോറൻസിക് ശേഷികൾ**

**അന്വേഷണ പിന്തുണ:**
- **ഓഡിറ്റ് ട്രെയിൽ സംരക്ഷിക്കൽ**: ക്രിപ്റ്റോഗ്രാഫിക് സമഗ്രതയുള്ള മാറ്റാനാകാത്ത ലോഗിംഗ്
- **തെളിവ് ശേഖരണം**: പ്രസക്തമായ സുരക്ഷാ ആർട്ടിഫാക്റ്റുകൾ സ്വയമേവ ശേഖരിക്കൽ
- **സംഭവക്രമം പുനർനിർമ്മിക്കൽ**: സുരക്ഷാ സംഭവങ്ങളിലേക്ക് നയിച്ച സംഭവങ്ങളുടെ വിശദമായ ക്രമം
- **പ്രഭാവ വിലയിരുത്തൽ**: വിട്ടുവീഴ്ചയുടെ വ്യാപ്തിയും ഡാറ്റാ വെളിപ്പെടലും വിലയിരുത്തൽ

## **പ്രധാന സുരക്ഷാ ആർക്കിടെക്ചർ തത്വങ്ങൾ**

### **പലതട്ടിലുള്ള പ്രതിരോധം**
- **ഒന്നിലധികം സുരക്ഷാ പാളികൾ**: സുരക്ഷാ ആർക്കിടെക്ചറിൽ പരാജയത്തിന്റെ ഒരൊറ്റ കേന്ദ്രം ഉണ്ടാകാതിരിക്കുക
- **അനാവർത്തിത നിയന്ത്രണങ്ങൾ**: നിർണായക പ്രവർത്തനങ്ങൾക്കായുള്ള പരസ്പരം മൂടിക്കിടക്കുന്ന സുരക്ഷാ നടപടികൾ
- **പരാജയസുരക്ഷാ സംവിധാനങ്ങൾ**: പിശകുകളോ ആക്രമണങ്ങളോ നേരിടുമ്പോൾ സുരക്ഷിതമായ ഡിഫോൾട്ടുകൾ

### **സീറോ ട്രസ്റ്റ് നടപ്പാക്കൽ**
- **ഒരിക്കലും വിശ്വസിക്കരുത്; എപ്പോഴും പരിശോധിക്കുക**: എല്ലാ എന്റിറ്റികളെയും അഭ്യർത്ഥനകളെയും തുടർച്ചയായി സാധൂകരിക്കൽ
- **ഏറ്റവും കുറഞ്ഞ പ്രത്യേകാവകാശ തത്വം**: എല്ലാ ഘടകങ്ങൾക്കും ഏറ്റവും കുറഞ്ഞ ആക്‌സസ് അവകാശങ്ങൾ
- **മൈക്രോ-സെഗ്മെന്റേഷൻ**: സൂക്ഷ്മമായ നെറ്റ്‌വർക്ക്, ആക്‌സസ് നിയന്ത്രണങ്ങൾ

### **തുടർച്ചയായ സുരക്ഷാ പരിണാമം**
- **ഭീഷണി സാഹചര്യങ്ങളോട് പൊരുത്തപ്പെടൽ**: പുതിയതായി ഉയർന്നുവരുന്ന ഭീഷണികളെ നേരിടാൻ പതിവായി പുതുക്കൽ
- **സുരക്ഷാ നിയന്ത്രണങ്ങളുടെ ഫലപ്രാപ്തി**: നിയന്ത്രണങ്ങളുടെ തുടർച്ചയായ വിലയിരുത്തലും മെച്ചപ്പെടുത്തലും
- **സ്പെസിഫിക്കേഷൻ പാലിക്കൽ**: പരിണമിച്ചുകൊണ്ടിരിക്കുന്ന MCP സുരക്ഷാ മാനദണ്ഡങ്ങളുമായി പൊരുത്തപ്പെടൽ

---

## **നടപ്പാക്കൽ വിഭവങ്ങൾ**

### **ഔദ്യോഗിക MCP ഡോക്യുമെന്റേഷൻ**
- [MCP സ്പെസിഫിക്കേഷൻ (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP സുരക്ഷാ മികച്ച പ്രവർത്തനരീതികൾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP ഓതറൈസേഷൻ സ്പെസിഫിക്കേഷൻ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP സുരക്ഷാ വിഭവങ്ങൾ**
- [OWASP MCP Azure സുരക്ഷാ ഗൈഡ്](https://microsoft.github.io/mcp-azure-security-guide/) Azure-ൽ നടപ്പാക്കുന്നതിനുള്ള സമഗ്രമായ OWASP MCP Top 10
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) ഔദ്യോഗിക OWASP MCP സുരക്ഷാ അപകടസാധ്യതകൾ
- [MCP സുരക്ഷാ ഉച്ചകോടി വർക്ക്‌ഷോപ്പ് (Sherpa)](https://azure-samples.github.io/sherpa/) Azure-ലെ MCP-ക്കായുള്ള പ്രായോഗിക സുരക്ഷാ പരിശീലനം

### **Microsoft സുരക്ഷാ പരിഹാരങ്ങൾ**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **സുരക്ഷാ മാനദണ്ഡങ്ങൾ**
- [OAuth 2.0 സുരക്ഷാ മികച്ച പ്രവർത്തനരീതികൾ (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [വലിയ ഭാഷാ മോഡലുകൾക്കായുള്ള OWASP Top 10](https://genai.owasp.org/)
- [NIST സൈബർസുരക്ഷാ ചട്ടക്കൂട്](https://www.nist.gov/cyberframework)

---

> **പ്രധാനപ്പെട്ടത്:** ഈ സുരക്ഷാ നിയന്ത്രണങ്ങൾ MCP സ്പെസിഫിക്കേഷനെ അടിസ്ഥാനമാക്കിയുള്ളവയാണ്
> `2026-07-28`. മാനദണ്ഡങ്ങൾ തുടർന്നും വികസിക്കുന്നതിനാൽ, എല്ലായ്പ്പോഴും പരിശോധിക്കുക
> [നിലവിലെ ഔദ്യോഗിക ഡോക്യുമെന്റേഷൻ](https://modelcontextprotocol.io/specification/2026-07-28/)
> മാനദണ്ഡങ്ങൾ തുടർന്നും വികസിച്ചുകൊണ്ടിരിക്കുന്നു.

## പ്രധാന സന്ദേശം

ഓരോ ട്രസ്റ്റ് അതിർത്തിക്കും അനുയോജ്യമായ നിയന്ത്രണങ്ങൾ തിരഞ്ഞെടുക്കുക, തുടർന്ന് നടപ്പാക്കൽ പരിശോധിക്കുക;
ഉദാഹരണ നയങ്ങളുടെ പട്ടികകൾ നിയന്ത്രണങ്ങൾ നടപ്പാക്കുന്നതിന് പകരമാകില്ല.

## അടുത്തത്

- മുമ്പത്തേത്: [MCP സുരക്ഷാ മികച്ച പ്രവർത്തനരീതികൾ](./mcp-security-best-practices.md)
- തിരികെ പോകുക: [സുരക്ഷാ പാഠം](./README.md)
- പ്രധാന പഠനപാത തുടരുക: [ലളിതമായ ഓതന്റിക്കേഷൻ](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->