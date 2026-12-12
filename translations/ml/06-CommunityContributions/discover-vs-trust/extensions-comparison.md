# Skills, Server Cards, Events എന്നിവ താരതമ്യം ചെയ്യുക

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards, Events എന്നിവ ഔദ്യോഗിക MCP എക്സ്റ്റൻഷനുകളാണ്. ഇവ മൂന്നും
ആണ് **ബീറ്റ**: "യഥാർത്ഥ ഉപയോഗം സ്വാഗതം ചെയ്യുന്നു. പൊരുത്തഭംഗം സൃഷ്ടിക്കുന്ന മാറ്റങ്ങൾ രേഖപ്പെടുത്തും.” ഇവയിൽ ഓരോന്നും
അല്ലാത്ത ഒന്നായി തെറ്റിദ്ധരിക്കാൻ എളുപ്പമാണ്; ഇവയൊന്നും എന്തെങ്കിലും ചെയ്യാനുള്ള
അനുമതിയല്ല. ഓരോന്നും എന്താണ് മാനദണ്ഡമാക്കുന്നത്, അതിന്റെ പ്രവർത്തനക്രമം
എങ്ങനെയാണെന്നും അത് എന്ത് തെളിയിക്കുന്നില്ലെന്നും ഈ പേജ് വിശദീകരിക്കുന്നു.

ഒരു ഹോട്ടൽ സങ്കൽപ്പിക്കുക. ഫ്രണ്ട് ഡെസ്ക് നിങ്ങൾക്ക് നൽകുന്ന, അത് നൽകിയ ഡെസ്കിന്റെ മുദ്രയുള്ള
അച്ചടിച്ച നടപടിക്രമമാണ് ഒരു Skill. Server Card എന്നത് പുറത്തെ
ബോർഡാണ്. ഒരു പാഴ്സൽ എത്തിയാൽ നിങ്ങളുടെ മുറിയിലേക്ക് ഡെസ്ക് വിളിക്കുന്നതാണ് Event. നിങ്ങൾ
നടപടിക്രമം പിന്തുടരുന്നതിന് മുമ്പ് അത് വായിക്കുകയും, ഡെസ്കിലുള്ള വ്യക്തിയുമായി
ബോർഡ് ഒത്തുനോക്കുകയും, പാഴ്സൽ വാങ്ങാൻ താഴേക്ക് പോകണോ എന്ന് സ്വയം തീരുമാനിക്കുകയും ചെയ്യും.

എക്സ്റ്റൻഷനുകൾ സ്വതവേ പ്രവർത്തനരഹിതമാണ്. ഒരു സെർവർ എക്സ്റ്റൻഷൻ പരസ്യപ്പെടുത്തുന്നത്
`server/discover`ലാണ്; ഒരു ക്ലയന്റ് അത് തിരഞ്ഞെടുക്കുകയും ആ പരസ്യം കാണുകയും ചെയ്താൽ മാത്രമേ അത് ഉപയോഗിക്കൂ.
ഈ ലാബ് പിൻ ചെയ്തിരിക്കുന്ന Python SDK-യിൽ, `mcp==2.3.0`ൽ, അന്തർനിർമ്മിത
മൂന്നിനും പിന്തുണയില്ല: അതിന്റെ സോഴ്‌സ് തിരഞ്ഞാൽ `skills/list`,
`skills/get`, `events/list`, `events/poll`യും `server-card`യും കണ്ടെത്താനാവില്ല. അതുകൊണ്ടാണ്
ഈ പേജിലെ പ്രവർത്തിപ്പിക്കാവുന്ന ഒരേയൊരു ഭാഗം Server Card ഐച്ഛികമായിരിക്കുന്നത്; ലാബ് അത്
സ്വയം നടപ്പാക്കുന്നു.

## ഒറ്റനോട്ടത്തിൽ

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **എക്സ്റ്റൻഷൻ** | `io.modelcontextprotocol/skills` | MCP Server Card, മീഡിയ തരം `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **ഘട്ടം** | ബീറ്റ, ലക്ഷ്യസ്ഥാനം ഇതുവരെ വ്യക്തമാക്കിയിട്ടില്ല | ബീറ്റ, ലക്ഷ്യസ്ഥാനം ഇതുവരെ വ്യക്തമാക്കിയിട്ടില്ല | ബീറ്റ, ലക്ഷ്യസ്ഥാനം ഇതുവരെ വ്യക്തമാക്കിയിട്ടില്ല |
| **എക്സ്റ്റൻഷനുകളുടെ അവലോകനത്തിൽ നിന്നുള്ള ബീറ്റ ലേബൽ** | 2026-10-29 (സ്പെക്കും മാറിയതിനാൽ `specification/beta/` ആ ദിവസം) | 2026-10-29 | 2026-11-20 (2026-11-19-ന് സ്പെക്ക് ബീറ്റ ഘട്ടത്തിൽ ചേർത്തു) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), അന്തിമം. 2026-04-23-ന് തുറന്നു, 2026-09-13-ന് ലയിപ്പിച്ചു. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), അന്തിമം. 2026-01-21-ന് തുറന്നു, 2026-10-06-ന് ലയിപ്പിച്ചു. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), അന്തിമം. 2026-10-05-ന് തുറന്നു, 2026-11-19-ന് ലയിപ്പിച്ചു. |
| **ഇത് മാനദണ്ഡമാക്കുന്നത്** | MCP വഴി Agent Skills നൽകൽ: `skills/list`, `skills/get`, ഐച്ഛികമായ `resources/directory/read`യും, frontmatter-ഉം ഫയൽ ഡൈജസ്റ്റുകളുടെ മാനിഫെസ്റ്റും ഉള്ള ഒരു skill എൻട്രിയും. ഫയലുകൾ വായിക്കുന്നത് `resources/read`. | കണക്റ്റുചെയ്യുന്നതിന് മുമ്പ് ഒരു സെർവറിന്റെ തിരിച്ചറിയലും കണക്ഷൻ വിശദാംശങ്ങളും വിവരിക്കുന്ന JSON രേഖ; ഇത് AI Catalog വഴി കണ്ടെത്താം `/.well-known/ai-catalog.json` | ആർഗ്യുമെന്റുകളോടെ upstream ഇവന്റുകൾക്ക് സബ്സ്ക്രൈബ് ചെയ്യൽ: `events/list`യും തുടർന്ന് പോൾ ചെയ്യൽ (`events/poll`), പുഷ് (`events/stream`)അല്ലെങ്കിൽ webhook (`events/subscribe`) വീണ്ടും തുടർന്നെടുക്കാവുന്ന കർസർ ഉപയോഗിച്ചുള്ള ഡെലിവറി |
| **ആരാണ് നൽകുന്നത്** | നിങ്ങളുടെ MCP കണക്ഷൻ വഴിയുള്ള, കണക്റ്റുചെയ്ത MCP സെർവർ | ഒരു HTTP origin-ലുള്ള സെർവർ ഓപ്പറേറ്റർ. Catalog-ന് മറ്റ് ഡൊമെയ്‌നുകളിലെ കാർഡുകളിലേക്കും ചൂണ്ടിക്കാണിക്കാം. | മെയിൽ അല്ലെങ്കിൽ ഇൻസിഡന്റുകൾ പോലുള്ള upstream സിസ്റ്റത്തെ ബന്ധിപ്പിക്കുന്ന കണക്റ്റുചെയ്ത MCP സെർവർ |
| **എപ്പോൾ വായിക്കുന്നു** | ശേഷം `server/discover` എക്സ്റ്റൻഷൻ പരസ്യപ്പെടുത്തുന്നു; ഹോസ്റ്റ് അതിന്റെ skill ലിസ്റ്റ് നിർമ്മിക്കുമ്പോഴോ മോഡലോ ഉപയോക്താവോ ഒരു skill തിരഞ്ഞെടുക്കുമ്പോഴോ | ഒരു റിമോട്ട് HTTP സെർവറിലേക്ക് കണക്റ്റുചെയ്യുന്നതിന് മുമ്പ്, ഉദാഹരണത്തിന് കണക്ഷൻ ക്രമീകരിക്കാൻ | ശേഷം `server/discover` എക്സ്റ്റൻഷൻ പരസ്യപ്പെടുത്തുന്നു; നിങ്ങൾ സബ്സ്ക്രൈബ് ചെയ്യുമ്പോഴും ഓരോ ഇവന്റ് എത്തുമ്പോഴും |
| **ഇത് തെളിയിക്കാത്തത്** | ആ skill സുരക്ഷിതമാണെന്നോ നിങ്ങൾ കരുതുന്നയാളാണ് അത് എഴുതിയതെന്നോ ഒന്നുമല്ല. ഡൈജസ്റ്റുകൾ ഫയൽ എൻട്രിയുമായി പൊരുത്തപ്പെടുന്നുവെന്ന് തെളിയിക്കുന്നു; അവയിലേതെങ്കിലും വിശ്വസനീയമാണെന്ന് അല്ല. ഒരു skill പേരും രചയിതാവിനെയോ അംഗീകാരത്തെയോ സൂചിപ്പിക്കുന്നില്ല. | ആധികാരികമായ ഒന്നുമല്ല. സുരക്ഷാ അല്ലെങ്കിൽ ആക്സസ്-നിയന്ത്രണ തീരുമാനങ്ങൾക്ക് കാർഡിലെ ഉള്ളടക്കം ആധികാരികമാണെന്ന് ക്ലയന്റുകൾ കരുതാൻ പാടില്ല. ഓരോ ഉപയോക്താവിനും എക്സ്റ്റൻഷൻ പിന്തുണ വ്യത്യാസപ്പെടാം. ഒരു കാർഡും ടൂളുകൾ പട്ടികപ്പെടുത്തുന്നില്ല. | പേലോഡ് ശരിയാണെന്നോ സുരക്ഷിതമാണെന്നോ ഒന്നുമല്ല. ടൂൾ ഫലങ്ങളെപ്പോലെ പേലോഡുകളും വിശ്വാസമില്ലാത്തവയാണ്. ഒരു ഇവന്റ് ലഭിക്കുന്നത് ഏജന്റിന് പ്രവർത്തിക്കാനുള്ള അനുമതി ഒരിക്കലും നൽകുന്നില്ല. |
| **ഇതിന് തുല്യമല്ലാത്തത്** | ഇതുപോലുള്ള വെണ്ടർ skills: [Microsoft Foundry agents-ലെ skills (പ്രിവ്യൂ)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), ആ ഉൽപ്പന്നത്തിനുള്ളിൽ നിങ്ങൾ രചിക്കുകയും പതിപ്പുകൾ നിയന്ത്രിക്കുകയും ചെയ്യുന്നവ. ഹോസ്റ്റുകൾ MCP-സെർവ് ചെയ്യുന്ന skill അനുകരിക്കാൻ അനുവദിക്കരുതാത്ത ലോക്കൽ ഫയൽസിസ്റ്റം skills. മോഡലിന് നിർദ്ദേശം നൽകുന്നതിനു പകരം സെർവറിൽ പ്രവർത്തിക്കുന്ന ഒരു tool. | ഒരു രജിസ്ട്രി `server.json`, പ്രസാധകൻ അംഗീകൃത namespace-ൽ MCP Registry-യിലേക്ക് സമർപ്പിക്കുന്നത്. `server/discover`, തത്സമയവും ഓരോ കണക്ഷനുമുള്ളത്. നിങ്ങൾക്ക് വിളിക്കാൻ അനുമതിയുള്ള ടൂളുകളുടെ ഓരോ ഉപയോക്താവിനുമുള്ള catalog. | `notifications/tools/list_changed` കൂടാതെ ബാക്കിയുള്ള `list_changed` കുടുംബം; ഇവ ഒരു ലിസ്റ്റ് മാറിയെന്ന് മാത്രമേ പറയൂ, ആർഗ്യുമെന്റുകളോ പേലോഡോ കർസറോ വഹിക്കില്ല. `notifications/resources/updated`. ക്ലയന്റ് സ്വയം ആരംഭിച്ച ഒരു പ്രവർത്തനം ട്രാക്ക് ചെയ്യുന്ന Tasks. |
| **ഈ ലാബിലെ പിന്തുണ `mcp==2.3.0`** | ഒന്നുമില്ല | ഒന്നുമില്ല. ഈ ലാബ് സ്വന്തം കോഡ് ഉപയോഗിച്ച് കാർഡുകൾ എടുക്കുകയും സാധൂകരിക്കുകയും ചെയ്യുന്നു. | ഒന്നുമില്ല |
| **ഈ ലാബിൽ** | ഇവിടെ താരതമ്യം ചെയ്യുന്നു, പ്രവർത്തിപ്പിക്കുന്നില്ല | ബീറ്റ [ഐച്ഛികം](README.md#elective-check-a-server-card-against-serverdiscover) | ഇവിടെ താരതമ്യം ചെയ്യുന്നു, പ്രവർത്തിപ്പിക്കുന്നില്ല |

Registry ലിസ്റ്റിംഗ്, Server Card, `server/discover`, എന്നിവയുടെ `tools/list`
വശങ്ങളിലുള്ള താരതമ്യത്തിന് കാണുക
[ഒരു സെർവറിനെക്കുറിച്ച് അറിയാനുള്ള നാല് വഴികൾ](README.md#four-ways-to-learn-about-a-server).

## Origin-നോട് ബന്ധിപ്പിച്ചുള്ള Skills കണ്ടെത്തൽ

ഒരു skill-ന്റെ തിരിച്ചറിയൽ എന്നത് അത് നൽകിയ സെർവറിനായി ഹോസ്റ്റ് നൽകിയ ലേബലും
അതിന്റെ URI-യും ചേർന്നതാണ്. രണ്ട് സെർവറുകൾക്കും
`skill://refunds/SKILL.md`നൽകാനാകും; അവ പരസ്പരം ബന്ധമില്ലാത്ത രണ്ട് skills ആണ്.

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

1. സെർവർ പ്രഖ്യാപിക്കുന്നത് `resources` ഉം `io.modelcontextprotocol/skills` ഉം
   `server/discover`ആണ്. ക്ലയന്റുകൾ `skills/list` ഉം `skills/get` മാത്രം വിളിക്കുന്നു
   അവർ ആ പ്രഖ്യാപനം കണ്ടശേഷം.
2. `skills/list` ഓരോ skill-ന്റെയും frontmatter-ഉം അതിലെ ഫയലുകളുടെ പൂർണ്ണ മാനിഫെസ്റ്റും SHA-256 ഡൈജസ്റ്റുകളും വലുപ്പങ്ങളുമായി നൽകുന്നു. ഹോസ്റ്റിന് URI മാത്രമുള്ളപ്പോൾ,
   ആ ഒറ്റ എൻട്രി നൽകുന്നു. അറിയാത്ത URI-ക്ക്
   `skills/get` എന്ന മറുപടി ലഭിക്കുന്നു. `-32602`.
3. പട്ടികപ്പെടുത്തിയ ഫയൽ ഹോസ്റ്റ് വായിക്കുമ്പോൾ, അത് വലുപ്പവും ഡൈജസ്റ്റും നിർബന്ധമായും പരിശോധിക്കണം;
   പൊരുത്തപ്പെടാത്ത ഉള്ളടക്കം ഉപയോഗിക്കരുത്. എൻട്രിയിലുള്ളതുമായി frontmatter-ഉം
   `SKILL.md` താരതമ്യം ചെയ്യണം.
4. skill ഉള്ളടക്കം മോഡലിന്റെ സന്ദർഭത്തിലേക്ക് പ്രവേശിക്കുന്ന നിമിഷം തന്നെ അതിന്റെ ഉത്ഭവ സെർവറിന്റെ ടാഗ് ഹോസ്റ്റുകൾ നിർബന്ധമായും നൽകണം; കൂടാതെ സെർവറുകളെ ഹോസ്റ്റ് നൽകിയ ലേബൽ ഉപയോഗിച്ച്
   തിരിച്ചറിയണം;
   ഉപയോഗിച്ചല്ല. `serverInfo.name`.
5. ഒരു ഹോസ്റ്റ് അംഗീകാരം സൂക്ഷിച്ചുവെച്ചാൽ, അത് എല്ലാ `uri` യും
   `digest` ഉം എൻട്രിയിലുള്ളവയുമായി ബന്ധിപ്പിക്കണം. മറ്റൊരു സെറ്റ് ആ അംഗീകാരം റദ്ദാക്കുന്നതാണ്;
   ലോഡ് ചെയ്യുന്നതിനോ പ്രവർത്തിപ്പിക്കുന്നതിനോ മുമ്പ് ഹോസ്റ്റ് വീണ്ടും ചോദിക്കണം.

കണ്ടെത്തൽ അനുമതിയല്ല. skill ഉള്ളടക്കത്തെ വിശ്വാസമില്ലാത്ത ഇൻപുട്ടായി ഹോസ്റ്റുകൾ നിർബന്ധമായും കാണണം
മറ്റു സന്ദർഭങ്ങളെക്കാൾ ഉയർന്ന അധികാരമുള്ളതായി അതിനെ കാണരുത്. ഹോസ്റ്റ്-വശത്തെ കോഡ്
നിർവഹണത്തിനും `allowed-tools` ഫീൽഡിനും ഓരോ skill-നും വ്യക്തമായ അംഗീകാരം വേണം. ഈ
സ്പെക്ക് ഹോസ്റ്റുകൾക്ക് അംഗീകാരം ലഭിക്കുന്നതുവരെ ലോഡിംഗ് തന്നെ തടയാൻ അനുവദിക്കുന്നു; ഈ ലാബിന്റെ രീതി അങ്ങനെ
ചെയ്യുകയും, മാനിഫെസ്റ്റ് മാറുമ്പോഴെല്ലാം വീണ്ടും ചോദിക്കുകയും ചെയ്യുന്നതാണ്.

Skills [ഐച്ഛികം](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
റെക്കോർഡ് ചെയ്ത സ്നാപ്ഷോട്ടുകൾക്കെതിരെ ഓരോ നമ്പറിട്ട ഘട്ടവും
`SkillsElectiveTests` ൽ
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
തത്സമയ `skills/list` സെർവർ ഈ ലാബിലില്ല.

## പൊതുവായ Server Card ലഭ്യമാക്കൽ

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

1. ഡൊമെയ്ൻ-തല കണ്ടെത്തൽ നടത്തുന്ന ക്ലയന്റുകൾ ശ്രമിക്കണം
   `/.well-known/ai-catalog.json`.
2. ഒരു Server Card എൻട്രിയിൽ `identifier`ഉം, ഒരു `type` ഉം
   `application/mcp-server-card+json`ഉം കൃത്യമായി ഇതിലൊന്നും ഉണ്ടായിരിക്കണം: `url` അല്ലെങ്കിൽ `data`.
3. ഒരു ക്ലയന്റ് അയയ്ക്കണം `Accept: application/mcp-server-card+json` അത്
   കാർഡ് ലഭിക്കുമ്പോൾ. സെർവർ അതിന്റെ കാർഡ് ഇവിടെ ഹോസ്റ്റ് ചെയ്യാം:
   `<streamable-http-url>/server-card`.
4. പ്രൊഡക്ഷനിൽ ഹോസ്റ്റ് ചെയ്ത കാർഡുകൾ HTTPS ഉപയോഗിക്കണം. പ്രാദേശിക വികസനത്തിന് മാത്രമാണ് HTTP
   ഉപയോഗിക്കുന്നത്; അതുകൊണ്ടാണ് ഐച്ഛികം `127.0.0.1`.
5. ക്ലയന്റുകൾ കാർഡിലെ അവകാശവാദങ്ങൾ തത്സമയ കണക്ഷനുമായി പരിശോധിക്കുകയും
   അവ തമ്മിൽ പൊരുത്തക്കേടുണ്ടെങ്കിൽ റൺടൈം മൂല്യങ്ങൾക്ക് മുൻഗണന നൽകുകയും വേണം. സുരക്ഷാ അല്ലെങ്കിൽ ആക്സസ്-നിയന്ത്രണ തീരുമാനങ്ങൾക്ക് കാർഡിലെ ഉള്ളടക്കം ആധികാരികമാണെന്ന് ക്ലയന്റുകൾ കരുതരുത്.
   കാർഡിലെ ഉള്ളടക്കം ആധികാരികമായി കാണാൻ പാടില്ല.

കണ്ടെത്തൽ അനുമതിയല്ല. ഒരു കാർഡ് പൊതുവായി ലഭ്യമായ, മുൻകൂട്ടിയുള്ള വിവരണമാണ്. അതിൽ
ടൂളുകളുടെ പട്ടികയില്ല; അത് ഓരോ ഉപയോക്താവിനുമുള്ളതല്ല; എക്സ്റ്റൻഷൻ പിന്തുണ
ൽ ചർച്ചചെയ്ത് തീരുമാനിക്കപ്പെടുന്നു. `server/discover`.

## Upstream Events ഡെലിവറി

ഈ ക്രമം പോൾ ഡെലിവറി കാണിക്കുന്നു. പുഷും webhook-ഉം അതേ
സംഭവത്തിന്റെ രൂപം തന്നെയാണ് നൽകുന്നത്.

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

1. ഒരു ക്ലയന്റ് അയയ്ക്കരുത് `events/*` എക്സ്റ്റൻഷൻ പരസ്യപ്പെടുത്താത്ത സെർവറിലേക്ക് അഭ്യർത്ഥനകൾ.
   എക്സ്റ്റൻഷൻ പരസ്യപ്പെടുത്തിയിട്ടില്ലാത്ത സെർവറിലേക്ക് അഭ്യർത്ഥനകൾ.
2. `events/list` ഓരോ ഇവന്റ് തരവും വിവരിക്കുന്നു. ക്ലയന്റ് ഒരു പേരും
   ആർഗ്യുമെന്റുകളും ഉപയോഗിച്ച് സബ്സ്ക്രൈബ് ചെയ്യുന്നു; ഒരു `null` കർസർ എന്നാൽ “ഇപ്പോൾ മുതൽ തുടങ്ങുക” എന്നാണ്.
3. ഓരോ സംഭവവും `{eventId, name, timestamp, data, cursor}`ആണ്. ക്ലയന്റ്
   കർസർ സൂക്ഷിക്കുകയും അതിൽനിന്ന് തുടർപ്രവർത്തനം നടത്തുകയും ചെയ്യുന്നു.
4. `truncated: true` എന്നാൽ ഇവന്റുകൾ നഷ്ടപ്പെട്ടിരിക്കാം. ക്ലയന്റുകൾ
   അത് ഒരു വിടവായി കണ്ട് പുതിയ കർസർ സൂക്ഷിക്കണം.
5. പേലോഡുകൾ ടൂൾ ഫലങ്ങളെപ്പോലെ തന്നെ ജാഗ്രതയോടെ കൈകാര്യം ചെയ്യണം;
   മോഡലിലെത്തുന്നതിന് മുമ്പ് ക്ലയന്റുകൾ അവ ശുദ്ധീകരിക്കുകയോ സാൻഡ്‌ബോക്സിൽ പ്രവർത്തിപ്പിക്കുകയോ വേണം.

കണ്ടെത്തൽ അനുമതിയല്ല. ഒരു ഇവന്റ് ലഭിക്കുന്നത് ഏജന്റിന്
പ്രവർത്തിക്കാനുള്ള അനുമതി നൽകുന്നില്ല. തുടർ ടൂൾ കോളുകൾ സാധാരണ MCP അംഗീകാരത്തിലൂടെയും,
ഈ ലാബ് പോലുള്ള ഹോസ്റ്റിൽ അതേ ടൂൾ അംഗീകാര കവാടത്തിലൂടെയും പോകുന്നു.

> [!NOTE]
> ഈ മൂന്ന് പ്രവർത്തനക്രമങ്ങളും ബീറ്റയും ഐച്ഛികവുമാണ്. ലാബ് പൂർത്തിയാക്കാൻ ഇവ ആവശ്യമില്ല.
> ഏതെങ്കിലും ഒന്നിനെ അടിസ്ഥാനമാക്കി നിർമ്മിക്കുന്നതിന് മുമ്പ് നിലവിലെ ഘട്ടം അറിയാൻ [എക്സ്റ്റൻഷനുകളുടെ അവലോകനം](https://modelcontextprotocol.io/extensions/overview)
> പരിശോധിക്കുക.

## ഉറവിടത്തിന്റെ തെളിവുകൾ

ഘട്ടങ്ങളും അവയുടെ തീയതികളും:

- [എക്സ്റ്റൻഷനുകളുടെ അവലോകനം](https://modelcontextprotocol.io/extensions/overview),
  ഓരോ ഘട്ട ലേബലിന്റെയും ബീറ്റ വിവരണത്തിന്റെയും ഉറവിടം. അതിന്റെ ചരിത്രത്തിൽ
  `modelcontextprotocol/modelcontextprotocol` ലേബലുകൾക്ക് തീയതികൾ നൽകിയിരിക്കുന്നു:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills, Server
  Cards) കൂടാതെ `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  “Skills specification-നെ specification/ബീറ്റയിലേക്ക് മാറ്റുക/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  “Events extension specification ബീറ്റയിൽ ചേർക്കുക”, 2026-11-19.
- SEP pull request തീയതികൾ GitHub-ൽ നിന്നുള്ളവയാണ്:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  കൂടാതെ [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

പ്രവർത്തനക്രമങ്ങളും നിയമങ്ങളും:

- Skills:
  [അവലോകനം](https://modelcontextprotocol.io/extensions/skills/overview) യും
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (ശേഷി ചർച്ച L35-67, skill URI-കൾ L196-205, സമഗ്രത L476-512,
  സുരക്ഷാ പരിഗണനകൾ L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) യും
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31, catalog എൻട്രികൾ L33-43, ക്ലയന്റ് പ്രവർത്തനക്രമം L102-126,
  സ്ഥിരത L146-179, ഹോസ്റ്റ് ചെയ്ത സ്ഥാനം L181-200, ഗതാഗത സുരക്ഷ
  L287-290).
- Events:
  [അവലോകനം](https://modelcontextprotocol.io/extensions/events/overview) യും
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (ആമുഖം L11-17, പകരം മാർഗം L78, പോൾ കർസർ L281, വിടവുകൾ L689,
  വിശ്വാസമില്ലാത്ത പേലോഡുകൾ L823-831, അംഗീകാരം L837-843).
- വെണ്ടർ skills:
  [Microsoft Foundry agents-നൊപ്പം skills ഉപയോഗിക്കുക (പ്രിവ്യൂ)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  ആ ഫീച്ചറിന് MCP-സെർവ് ചെയ്യുന്ന skills ഉപയോഗിക്കാനാകുമോ എന്നത് സ്ഥിരീകരിച്ചിട്ടില്ല.
- SDK പിന്തുണ: ഇൻസ്റ്റാൾ ചെയ്ത `mcp==2.3.0` പാക്കേജിൽ മുകളിൽ പറഞ്ഞ method
  പേരുകളും എക്സ്റ്റൻഷൻ ഐഡന്റിഫയറുകളും തിരഞ്ഞപ്പോൾ പൊരുത്തങ്ങളൊന്നും ലഭിച്ചില്ല.

തിരികെ പോകുക [ലാബിലേക്ക്](README.md) അല്ലെങ്കിൽ [സമൂഹത്തിന്റെ സംഭാവനകളിലേക്ക്](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->