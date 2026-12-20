# Skills, Server Cards, Events എന്നിവയുടെ താരതമ്യം

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards, Events എന്നിവ ഔദ്യോഗിക MCP വിപുലീകരണങ്ങളാണ്. ഇവ മൂന്നും
ആണ് **ബീറ്റ**: "യഥാർത്ഥ ഉപയോഗത്തെ സ്വാഗതം ചെയ്യുന്നു. മാറ്റങ്ങൾ പൊരുത്തക്കേടുകൾ സൃഷ്ടിക്കാവുന്നവയാണെങ്കിൽ അവ രേഖപ്പെടുത്തും.” ഓരോന്നും
അല്ലാത്ത ഒന്നായി തെറ്റിദ്ധരിക്കാൻ എളുപ്പമാണ്; ഇവയിലൊന്നും എന്തും ചെയ്യാനുള്ള അനുമതിയല്ല.
ഓരോന്നും എന്താണ് മാനദണ്ഡമാക്കുന്നത്, അതിന്റെ പ്രവർത്തനക്രമം എങ്ങനെയാണ്
പ്രവർത്തിക്കുന്നത്, എന്താണ് തെളിയിക്കാത്തത് എന്നിവ ഈ പേജിൽ പറയുന്നു.

ഒരു ഹോട്ടലിനെക്കുറിച്ച് ചിന്തിക്കുക. ഫ്രണ്ട് ഡെസ്ക് നിങ്ങൾക്ക് കൈമാറുന്ന, അത് നൽകിയ ഡെസ്കിന്റെ മുദ്രയുള്ള അച്ചടിച്ച നടപടിക്രമമാണ് ഒരു Skill.
മുൻവശത്തുള്ള ബോർഡാണ് ഒരു Server Card.
ഒരു പാർസൽ എത്തുമ്പോൾ നിങ്ങളുടെ മുറിയിലേക്ക് ഡെസ്കിൽ നിന്ന് വിളിക്കുന്നതാണ് ഒരു Event. പിന്തുടരുന്നതിന് മുമ്പ് നിങ്ങൾ നടപടിക്രമം
വായിക്കും, ഡെസ്കിലുള്ള വ്യക്തിയുമായി ബോർഡ് ഒത്തുനോക്കും, എന്നിട്ടും പാർസലിനായി താഴേക്ക് പോകണോ എന്ന്
സ്വയം തീരുമാനിക്കും.

വിപുലീകരണങ്ങൾ സ്വതവേ പ്രവർത്തനരഹിതമാണ്. ഒരു സെർവർ വിപുലീകരണം പരസ്യപ്പെടുത്തുന്നത്
`server/discover`ൽ ആണ്; അത്
പരസ്യം കാണുകയും അതിൽ പങ്കെടുക്കാൻ സമ്മതിക്കുകയും ചെയ്തതിന് ശേഷമേ ക്ലയന്റ് അത് ഉപയോഗിക്കൂ. ഈ ലാബ് പിൻ ചെയ്തിരിക്കുന്ന Python SDK-യിൽ, `mcp==2.3.0`ൽ, ബിൽറ്റ്-ഇൻ പിന്തുണ
ഇവയിൽ ഒന്നിനും ഇല്ല: അതിന്റെ സോഴ്‌സ് തിരഞ്ഞാൽ `skills/list`,
`skills/get`, `events/list`, `events/poll`യോ `server-card`യോ കണ്ടെത്താനാവില്ല. അതുകൊണ്ടാണ്
ഈ പേജിലെ പ്രവർത്തിപ്പിക്കാവുന്ന ഏക ഭാഗം Server Card ഐച്ഛികമായിരിക്കുന്നത്; ലാബ് അത്
സ്വയം നടപ്പിലാക്കുന്നു.

## ഒറ്റനോട്ടത്തിൽ

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **വിപുലീകരണം** | `io.modelcontextprotocol/skills` | MCP Server Card, മീഡിയ തരം `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **ഘട്ടം** | ബീറ്റ; ലക്ഷ്യസ്ഥാനം ഇതുവരെ വ്യക്തമാക്കിയിട്ടില്ല | ബീറ്റ; ലക്ഷ്യസ്ഥാനം ഇതുവരെ വ്യക്തമാക്കിയിട്ടില്ല | ബീറ്റ; ലക്ഷ്യസ്ഥാനം ഇതുവരെ വ്യക്തമാക്കിയിട്ടില്ല |
| **വിപുലീകരണങ്ങളുടെ അവലോകനത്തിൽ ബീറ്റ എന്ന ലേബൽ ഉണ്ടായിരുന്നത്** | 2026-10-29 (സ്പെക്കും അന്നേക്ക് മാറിയതിനാൽ `specification/beta/` ആ ദിവസം) | 2026-10-29 | 2026-11-20 (സ്പെക്ക് 2026-11-19-ന് ബീറ്റ ഘട്ടത്തിൽ ചേർത്തു) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), അന്തിമം. 2026-04-23-ന് ആരംഭിച്ചു, 2026-09-13-ന് ലയിപ്പിച്ചു. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), അന്തിമം. 2026-01-21-ന് ആരംഭിച്ചു, 2026-10-06-ന് ലയിപ്പിച്ചു. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), അന്തിമം. 2026-10-05-ന് ആരംഭിച്ചു, 2026-11-19-ന് ലയിപ്പിച്ചു. |
| **ഇത് മാനദണ്ഡമാക്കുന്നത്** | MCP വഴി Agent Skills നൽകുന്നത്: `skills/list`, `skills/get`, ഐച്ഛികമായ `resources/directory/read`യും, frontmatter-ഉം ഫയൽ ഡൈജസ്റ്റുകളുടെ മാനിഫെസ്റ്റും ഉള്ള skill എൻട്രിയും. ഫയലുകൾ വായിക്കുന്നത് `resources/read`. | കണക്റ്റ് ചെയ്യുന്നതിന് മുമ്പ് ഒരു സെർവറിന്റെ ഐഡന്റിറ്റിയും കണക്ഷൻ വിശദാംശങ്ങളും വിവരിക്കുന്ന JSON ഡോക്യുമെന്റ്; ഇത് ഇവിടെ AI Catalog വഴി കണ്ടെത്തുന്നു: `/.well-known/ai-catalog.json` | ആർഗ്യുമെന്റുകൾ ഉപയോഗിച്ച് അപ്‌സ്ട്രീം ഇവന്റുകൾക്ക് സബ്‌സ്‌ക്രൈബ് ചെയ്യുന്നത്: `events/list`യും, തുടർന്ന് പോൾ (`events/poll`)ചെയ്യൽ (`events/stream`)അല്ലെങ്കിൽ വെബ്‌ഹുക്ക് (`events/subscribe`) പുനരാരംഭിക്കാവുന്ന കർസർ ഉപയോഗിച്ചുള്ള ഡെലിവറി |
| **ആരാണ് ഇത് നൽകുന്നത്** | നിങ്ങളുടെ MCP കണക്ഷനിലൂടെ ബന്ധിപ്പിച്ച MCP സെർവർ | ഒരു HTTP origin-ലുള്ള സെർവർ ഓപ്പറേറ്റർ. മറ്റിടങ്ങളിലെ കാർഡുകളിലേക്ക് ഒരു കാറ്റലോഗിന് ചൂണ്ടിക്കാണിക്കാം. | മെയിൽ അല്ലെങ്കിൽ ഇൻസിഡന്റുകൾ പോലുള്ള അപ്‌സ്ട്രീം സിസ്റ്റത്തെ ബന്ധിപ്പിക്കുന്ന ഒരു MCP സെർവർ |
| **എപ്പോൾ വായിക്കുന്നു** | ശേഷം `server/discover` വിപുലീകരണം പരസ്യപ്പെടുത്തുമ്പോൾ; ഹോസ്റ്റ് അതിന്റെ skill ലിസ്റ്റ് സൃഷ്ടിക്കുമ്പോഴോ മോഡലോ ഉപയോക്താവോ ഒരു skill തിരഞ്ഞെടുക്കുമ്പോഴോ | ഒരു റിമോട്ട് HTTP സെർവറിലേക്ക് കണക്റ്റ് ചെയ്യുന്നതിന് മുമ്പ്; ഉദാഹരണത്തിന്, കണക്ഷൻ ക്രമീകരിക്കാൻ | ശേഷം `server/discover` വിപുലീകരണം പരസ്യപ്പെടുത്തുമ്പോൾ; നിങ്ങൾ സബ്‌സ്‌ക്രൈബ് ചെയ്യുമ്പോഴും ഓരോ ഇവന്റ് എത്തുമ്പോഴും |
| **ഇത് തെളിയിക്കാത്തത്** | ആ skill സുരക്ഷിതമാണെന്നോ നിങ്ങൾ കരുതുന്നയാളാണ് അത് എഴുതിയതെന്നോ അല്ല. ഫയൽ എൻട്രിയുമായി പൊരുത്തപ്പെടുന്നുവെന്ന് ഡൈജസ്റ്റുകൾ തെളിയിക്കും; എന്നാൽ അവയിൽ ഏതെങ്കിലും വിശ്വസനീയമാണെന്ന് തെളിയിക്കില്ല. ഒരു skill പേരും കർത്തൃത്വമോ അംഗീകാരമോ സൂചിപ്പിക്കുന്നില്ല. | ആധികാരികമായ ഒന്നും അല്ല. സുരക്ഷയോ ആക്‌സസ്-നിയന്ത്രണമോ സംബന്ധിച്ച തീരുമാനങ്ങൾക്ക് ക്ലയന്റുകൾ കാർഡിലെ ഉള്ളടക്കത്തെ ആധികാരികമായി കണക്കാക്കരുത്. ഓരോ ഉപയോക്താവിനും വിപുലീകരണ പിന്തുണ വ്യത്യസ്തമായിരിക്കാം. ഒരു കാർഡിൽ ടൂളുകൾ പട്ടികപ്പെടുത്തുന്നില്ല. | പേലോഡ് ശരിയോ സുരക്ഷിതമോ ആണെന്ന് അല്ല. ടൂൾ ഫലങ്ങൾ പോലെ പേലോഡുകളും വിശ്വസിക്കാനാവാത്തവയാണ്. ഒരു ഇവന്റ് ലഭിക്കുന്നത് ഏജന്റിന് പ്രവർത്തിക്കാനുള്ള അനുമതി നൽകുന്നില്ല. |
| **ഇതുമായി ഒന്നല്ല** | ഉദാഹരണത്തിന്, [Microsoft Foundry agents-ലെ skills (പ്രിവ്യൂ)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), അവിടെ നിങ്ങൾ ആ ഉൽപ്പന്നത്തിനുള്ളിൽ തന്നെ സൃഷ്ടിക്കുകയും പതിപ്പുകൾ കൈകാര്യം ചെയ്യുകയും ചെയ്യുന്നു. പ്രാദേശിക ഫയൽസിസ്റ്റത്തിലെ skills-നെ MCP-സെർവ് ചെയ്ത skill അനുകരിക്കാൻ ഹോസ്റ്റുകൾ അനുവദിക്കരുത്. മോഡലിന് നിർദ്ദേശം നൽകുന്നതിനു പകരം സെർവറിൽ പ്രവർത്തിക്കുന്ന ഒരു ടൂളിൽ നിന്നും ഇത് വ്യത്യസ്തമാണ്. | ഒരു രജിസ്ട്രിയിൽ നിന്ന് `server.json`, പ്രസാധകൻ ആധികാരികമാക്കിയ namespace-ൽ MCP Registry-യിലേക്ക് സമർപ്പിക്കുന്നതാണ്. `server/discover`, ഇത് തത്സമയവും ഓരോ കണക്ഷനും പ്രത്യേകവുമാണ്. നിങ്ങൾക്ക് വിളിക്കാൻ അനുമതിയുള്ള ടൂളുകളുടെ ഓരോ ഉപയോക്താവിനുമുള്ള കാറ്റലോഗിൽ നിന്നും. | `notifications/tools/list_changed` മറ്റ് `list_changed` കുടുംബത്തിൽ നിന്നും; ഇവ ഒരു ലിസ്റ്റ് മാറിയെന്ന് മാത്രമാണ് പറയുന്നത്, ആർഗ്യുമെന്റുകളോ പേലോഡോ കർസറോ ഇവയിൽ ഉണ്ടാകില്ല. `notifications/resources/updated`. ക്ലയന്റ് സ്വയം ആരംഭിച്ച ഒരു പ്രവർത്തനം ട്രാക്ക് ചെയ്യുന്ന Tasks-ൽ നിന്നും. |
| **ഈ ലാബിലെ പിന്തുണ `mcp==2.3.0`** | ഒന്നുമില്ല | ഒന്നുമില്ല. ഈ ലാബ് സ്വന്തം കോഡ് ഉപയോഗിച്ച് കാർഡുകൾ ലഭ്യമാക്കുകയും സാധൂകരിക്കുകയും ചെയ്യുന്നു. | ഒന്നുമില്ല |
| **ഈ ലാബിൽ** | ഇവിടെ താരതമ്യം ചെയ്തിരിക്കുന്നു; പ്രവർത്തിപ്പിച്ചിട്ടില്ല | ഇത് [ബീറ്റ ഐച്ഛികമാണ്](README.md#elective-check-a-server-card-against-serverdiscover) | ഇവിടെ താരതമ്യം ചെയ്തിരിക്കുന്നു; പ്രവർത്തിപ്പിച്ചിട്ടില്ല |

രജിസ്ട്രി ലിസ്റ്റിംഗ്, Server Card, `server/discover`എന്നിവ `tools/list`
വശംവശമായി കാണാൻ, കാണുക
[ഒരു സെർവറിനെക്കുറിച്ച് അറിയാനുള്ള നാല് വഴികൾ](README.md#four-ways-to-learn-about-a-server).

## Origin-ബന്ധിതമായ Skills കണ്ടെത്തൽ

ഒരു skill-ന്റെ ഐഡന്റിറ്റി എന്നത്, അത് നൽകിയ സെർവറിന് ഹോസ്റ്റ് നൽകിയ ലേബലും അതിന്റെ URI-യും
ചേർന്നതാണ്. രണ്ട് സെർവറുകളും
`skill://refunds/SKILL.md`നൽകിയേക്കാം; പക്ഷേ അവ പരസ്പരം ബന്ധമില്ലാത്ത രണ്ട് skills ആണ്.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. സെർവർ പ്രഖ്യാപിക്കുന്നത് `resources` യും `io.modelcontextprotocol/skills` ൽ
   `server/discover`യും `skills/list` യും ക്ലയന്റുകൾ വിളിക്കുന്നത് `skills/get` ആ പ്രഖ്യാപനം കണ്ടതിന് ശേഷമേയുള്ളൂ.
   അവർ ആ പ്രഖ്യാപനം കാണുമ്പോൾ.
2. `skills/list` ഓരോ skill-ന്റെയും frontmatter-ഉം, അതിലെ ഫയലുകളുടെ SHA-256 ഡൈജസ്റ്റുകളും വലുപ്പങ്ങളും ഉൾപ്പെടുന്ന പൂർണ്ണ മാനിഫെസ്റ്റും നൽകുന്നു. ഹോസ്റ്റിന്റെ പക്കൽ URI മാത്രമുള്ളപ്പോൾ,
   ആ ഒരു എൻട്രി നൽകുന്നു. അറിയാത്ത URI-ക്ക്
   `skills/get` തിരികെ ലഭിക്കും. `-32602`.
3. ലിസ്റ്റിലുള്ള ഒരു ഫയൽ ഹോസ്റ്റ് വായിക്കുമ്പോൾ, അതിന്റെ വലുപ്പവും ഡൈജസ്റ്റും നിർബന്ധമായും പരിശോധിക്കണം; പൊരുത്തപ്പെടാത്ത ഉള്ളടക്കം
   ഉപയോഗിക്കരുത്. എൻട്രിയുമായി
   `SKILL.md` frontmatter-ഉം താരതമ്യം ചെയ്യണം.
4. മോഡൽ കോൺടെക്സ്റ്റിലേക്ക് പ്രവേശിക്കുന്ന സമയത്ത്, skill ഉള്ളടക്കത്തെ അതിന്റെ ഉത്ഭവ സെർവറുമായി ഹോസ്റ്റുകൾ നിർബന്ധമായും ബന്ധിപ്പിക്കണം; സെർവറുകളെ ഹോസ്റ്റ് നൽകിയ ലേബൽ ഉപയോഗിച്ചാണ് നിർബന്ധമായും തിരിച്ചറിയേണ്ടത്,
   മോഡൽ കോൺടെക്സ്റ്റിലേക്ക് പ്രവേശിക്കുന്ന സമയത്ത്, skill ഉള്ളടക്കത്തെ അതിന്റെ ഉത്ഭവ സെർവറുമായി ഹോസ്റ്റുകൾ നിർബന്ധമായും ബന്ധിപ്പിക്കണം; സെർവറുകളെ ഹോസ്റ്റ് നൽകിയ ലേബൽ ഉപയോഗിച്ചാണ് നിർബന്ധമായും തിരിച്ചറിയേണ്ടത്,
   അല്ലാതെ `serverInfo.name`.
5. ഒരു അംഗീകാരം ഹോസ്റ്റ് സൂക്ഷിച്ചുവെച്ചാൽ, അത് എല്ലാ `uri` ക്കും
   `digest` എൻട്രിയിലെവയ്ക്കും ബന്ധിപ്പിക്കണം. വ്യത്യസ്തമായ സെറ്റ് ആ അംഗീകാരം റദ്ദാക്കും;
   ലോഡ് ചെയ്യുന്നതിനോ പ്രവർത്തിപ്പിക്കുന്നതിനോ മുമ്പ് ഹോസ്റ്റ് വീണ്ടും ചോദിക്കണം.

കണ്ടെത്തൽ എന്നത് അനുമതിയല്ല. skill ഉള്ളടക്കത്തെ ഹോസ്റ്റുകൾ വിശ്വസിക്കാനാവാത്ത ഇൻപുട്ടായി കണക്കാക്കണം
മറ്റ് കോൺടെക്സ്റ്റുകളേക്കാൾ ഉയർന്ന അധികാരമുള്ളതായി കണക്കാക്കരുത്. ഹോസ്റ്റിന്റെ ഭാഗത്തുള്ള കോഡ്
നിർവഹണത്തിനും `allowed-tools` ഫീൽഡിനും ഓരോ skill-നും വ്യക്തമായ അംഗീകാരം വേണം. ഈ
സ്പെക്ക്, അംഗീകാരം ലഭിക്കുന്നതുവരെ ലോഡിംഗ് തന്നെ തടയാൻ ഹോസ്റ്റുകളെ അനുവദിക്കുന്നു; ഈ ലാബിന്റെ രീതി അങ്ങനെ
ചെയ്യുകയും മാനിഫെസ്റ്റ് മാറുമ്പോഴെല്ലാം വീണ്ടും ചോദിക്കുകയും ചെയ്യുന്നതാണ്.

ഈ [Skills ഐച്ഛികം](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
റെക്കോർഡ് ചെയ്ത സ്നാപ്ഷോട്ടുകൾക്കെതിരെ ഓരോ നമ്പറിട്ട ഘട്ടവും
`SkillsElectiveTests` ൽ
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
പരിശോധിക്കുന്നു. ഈ ലാബിൽ തത്സമയ `skills/list` സെർവറില്ല.

## പൊതുവായ Server Card വീണ്ടെടുക്കൽ

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. ഡൊമെയ്ൻ-തലത്തിലുള്ള കണ്ടെത്തൽ നടത്തുന്ന ക്ലയന്റുകൾ ശ്രമിക്കണം
   `/.well-known/ai-catalog.json`.
2. ഒരു Server Card എൻട്രിയിൽ ഒരു `identifier`ഉം, ഒരു `type` ഉം
   `application/mcp-server-card+json`ഉണ്ടായിരിക്കും; ഇവയിൽ കൃത്യമായി ഒന്ന് `url` അല്ലെങ്കിൽ `data`.
3. ഒരു ക്ലയന്റ് അയയ്ക്കണം `Accept: application/mcp-server-card+json` അത്
   കാർഡ് സ്വീകരിക്കുമ്പോൾ. ഒരു സെർവർ തന്റെ കാർഡ് ഇവിടെ ഹോസ്റ്റ് ചെയ്യാം:
   `<streamable-http-url>/server-card`.
4. ഹോസ്റ്റ് ചെയ്ത കാർഡുകൾ പ്രൊഡക്ഷനിൽ HTTPS ഉപയോഗിക്കണം. HTTP പ്രാദേശിക വികസനത്തിനായി മാത്രമുള്ളതാണ്
   അതുകൊണ്ടാണ് ഐച്ഛികം `127.0.0.1`.
5. ഒരു കാർഡിലെ അവകാശവാദങ്ങൾ തത്സമയ കണക്ഷനുമായി ക്ലയന്റുകൾ പരിശോധിക്കുകയും അവ തമ്മിൽ വ്യത്യാസമുണ്ടെങ്കിൽ റൺടൈം മൂല്യങ്ങൾക്ക്
   മുൻഗണന നൽകുകയും വേണം. സുരക്ഷയോ ആക്‌സസ്-നിയന്ത്രണമോ സംബന്ധിച്ച തീരുമാനങ്ങൾക്ക് കാർഡിലെ
   ഉള്ളടക്കത്തെ ആധികാരികമായി കണക്കാക്കരുത്.

കണ്ടെത്തൽ എന്നത് അനുമതിയല്ല. കാർഡ് പൊതുവായി ലഭ്യമായ, മുൻകൂട്ടിയുള്ള വിവരണമാണ്. അതിൽ
ടൂളുകളുടെ പട്ടികയില്ല; അത് ഓരോ ഉപയോക്താവിനും പ്രത്യേകമല്ല; വിപുലീകരണ പിന്തുണ
ൽ ചർച്ച ചെയ്ത് തീരുമാനിക്കുന്നു. `server/discover`.

## അപ്‌സ്ട്രീം Events ഡെലിവറി

ഈ ക്രമം പോൾ ഡെലിവറി കാണിക്കുന്നു. പുഷും വെബ്‌ഹുക്കും അതേ
സംഭവ ഘടന തന്നെയാണ് നൽകുന്നത്.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. ഒരു ക്ലയന്റ് അയയ്ക്കരുത് `events/*` വിപുലീകരണം
   പരസ്യപ്പെടുത്തിയിട്ടില്ലാത്ത ഒരു സെർവറിലേക്ക് അഭ്യർത്ഥനകൾ.
2. `events/list` ഓരോ ഇവന്റ് തരവും വിവരിക്കുന്നു. ക്ലയന്റ് ഒരു പേരുപയോഗിച്ച് സബ്‌സ്‌ക്രൈബ് ചെയ്യുന്നു
   ആർഗ്യുമെന്റുകളും; ഒരു `null` കർസർ എന്നത് “ഇപ്പോൾ മുതൽ ആരംഭിക്കുക” എന്നാണ് അർത്ഥമാക്കുന്നത്.
3. ഓരോ സംഭവവും `{eventId, name, timestamp, data, cursor}`ആണ്. ക്ലയന്റ്
   കർസർ സൂക്ഷിക്കുകയും അതിൽ നിന്ന് പുനരാരംഭിക്കുകയും ചെയ്യുന്നു.
4. `truncated: true` എന്നാൽ ചില ഇവന്റുകൾ ഒഴിവായിരിക്കാം. ക്ലയന്റുകൾ ഇത്
   ഒരു വിടവായി കണക്കാക്കുകയും പുതിയ കർസർ സൂക്ഷിക്കുകയും വേണം.
5. പേലോഡുകൾ ടൂൾ ഫലങ്ങൾക്കുള്ള അതേ ജാഗ്രതയോടെ കൈകാര്യം ചെയ്യണം; കൂടാതെ
   മോഡലിലെത്തുന്നതിന് മുമ്പ് ക്ലയന്റുകൾ അവ ശുദ്ധീകരിക്കുകയോ സാൻഡ്‌ബോക്സിൽ പ്രവർത്തിപ്പിക്കുകയോ വേണം.

കണ്ടെത്തൽ എന്നത് അനുമതിയല്ല. ഒരു ഇവന്റ് ലഭിക്കുന്നത് ഏജന്റിന്
പ്രവർത്തിക്കാനുള്ള അനുമതി നൽകുന്നില്ല. തുടർ ടൂൾ കോളുകൾ സാധാരണ MCP അംഗീകാര നടപടിയിലൂടെയും, ഈ ലാബ് പോലുള്ള
ഒരു ഹോസ്റ്റിൽ, അതേ ടൂൾ അംഗീകാര കവാടത്തിലൂടെയും കടക്കുന്നു.

> [!NOTE]
> ഈ മൂന്ന് പ്രവാഹങ്ങളും ബീറ്റ ഘട്ടത്തിലുള്ള ഐച്ഛികങ്ങളാണ്. ലാബ് പൂർത്തിയാക്കാൻ അവ ആവശ്യമില്ല.
> ഇവയിൽ ഏതെങ്കിലും ആശ്രയിച്ച് നിർമ്മിക്കുന്നതിന് മുമ്പ് നിലവിലെ ഘട്ടം അറിയാൻ [വിപുലീകരണങ്ങളുടെ അവലോകനം](https://modelcontextprotocol.io/extensions/overview)
> പരിശോധിക്കുക.

## ഉറവിടത്തിന്റെ ആധികാരികത

ഘട്ടങ്ങളും അവയുടെ തീയതികളും:

- [വിപുലീകരണങ്ങളുടെ അവലോകനം](https://modelcontextprotocol.io/extensions/overview),
  ഓരോ ഘട്ട ലേബലിന്റെയും ബീറ്റ വിവരണത്തിന്റെയും ഉറവിടം. അതിന്റെ ചരിത്രത്തിൽ
  `modelcontextprotocol/modelcontextprotocol` ലേബലുകൾ തീയതികളോടെ രേഖപ്പെടുത്തിയിരിക്കുന്നു:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills, Server
  Cards) എന്നിവയും `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events-ഉം).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  “Skills സ്പെസിഫിക്കേഷനെ സ്പെസിഫിക്കേഷൻ/ബീറ്റയിലേക്ക് മാറ്റുക/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  “Events വിപുലീകരണ സ്പെസിഫിക്കേഷൻ ബീറ്റ ഘട്ടത്തിൽ ചേർക്കുക”, 2026-11-19.
- SEP പുൾ അഭ്യർത്ഥനകളുടെ തീയതികൾ GitHub-ൽ നിന്നുള്ളവയാണ്:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  കൂടാതെ [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

പ്രവാഹങ്ങളും നിയമങ്ങളും:

- Skills:
  [അവലോകനം](https://modelcontextprotocol.io/extensions/skills/overview) കൂടാതെ
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (സാമർത്ഥ്യ ചർച്ച L35-67, skill URI-കൾ L196-205, സമഗ്രത L476-512,
  സുരക്ഷാ പരിഗണനകൾ L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) കൂടാതെ
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31, കാറ്റലോഗ് എൻട്രികൾ L33-43, ക്ലയന്റ് പ്രവാഹം L102-126,
  സ്ഥിരത L146-179, ഹോസ്റ്റ് ചെയ്ത സ്ഥാനം L181-200, ട്രാൻസ്‌പോർട്ട് സുരക്ഷ
  L287-290).
- Events:
  [അവലോകനം](https://modelcontextprotocol.io/extensions/events/overview) കൂടാതെ
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (ആമുഖം L11-17, fallback L78, പോൾ കർസർ L281, വിടവുകൾ L689,
  വിശ്വസിക്കാനാവാത്ത പേലോഡുകൾ L823-831, അംഗീകാരം L837-843).
- വെണ്ടർ skills:
  [Microsoft Foundry agents-ൽ skills ഉപയോഗിക്കുക (പ്രിവ്യൂ)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  ആ സവിശേഷതയ്ക്ക് MCP-സെർവ് ചെയ്ത skills ഉപയോഗിക്കാനാകുമോ എന്നത് സ്ഥിരീകരിച്ചിട്ടില്ല.
- SDK പിന്തുണ: ഇൻസ്റ്റാൾ ചെയ്ത `mcp==2.3.0` പാക്കേജിൽ മേൽപ്പറഞ്ഞ മെത്തഡ്
  പേരുകളും വിപുലീകരണ ഐഡന്റിഫയറുകളും തിരഞ്ഞപ്പോൾ പൊരുത്തങ്ങളൊന്നും ലഭിച്ചില്ല.

തിരികെ പോകുക [ലാബിലേക്ക്](README.md) അല്ലെങ്കിൽ [കമ്മ്യൂണിറ്റി സംഭാവനകളിലേക്ക്](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->