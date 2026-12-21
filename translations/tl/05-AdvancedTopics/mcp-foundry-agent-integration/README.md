# Ikonekta ang mga ahente ng Microsoft Foundry sa kasalukuyang MCP

Itinatakda ng araling ito ang [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gamitin ang Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, at `openai` **3.44.0**, naka-pin sa
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Yugto 5 · Advanced · Tinatayang 60–120 minuto**, hindi kasama ang setup, mga download,
at paglalaan ng mga cloud resource. Kumpletuhin ang [Modyul 09](../../09-CaseStudy/README.md)
at ang [aralin sa Entra sa Yugto 3](../mcp-security-entra/README.md). Hindi nangangailangan ng proyekto sa Foundry ang mga offline
pagsusulit; kailangan naman ito ng live bridge.
Kontrol sa pag-access na batay sa mga tungkulin (RBAC) ay nagbibigay ng mga pahintulot sa pamamagitan ng mga nakatalagang tungkulin.

## Mga layunin sa pagkatuto

- Tumuklas ng totoong MCP server at gawing available ang mga tool nito sa isang ahente ng Foundry.
- Mag-configure ng endpoint ng proyekto at kasalukuyang deployment ng modelo.
- Ituro ang mga tawag sa function ng ahente sa pamamagitan ng opisyal at naka-pin-sa-bersyong MCP client.
- Mangailangan ng pag-apruba, panatilihin ang pinagmulang datos, at ipakita ang mga pagkabigo ng tool.
- Linisin ang mga pag-uusap at bersyon ng ahente na ginawa ng application.

## Bakit gagamit ng bridge sa panig ng host

Gumagamit ang halimbawang ito ng **mga function tool ng Foundry kasama ang opisyal na MCP client**
upang isaayos ang mga tool, humingi ng pag-apruba, at pangasiwaan ang mga tugon. Hindi nito
ipinapalagay na sinusuportahan ng isang naka-host na native-MCP connector ang target na rebisyon.

Ang [bridge](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) ay lumilikha ng `PromptAgentDefinition` na may
`FunctionTool` mga schema na natuklasan mula sa MCP server. Isinasagawa ng lokal na host ang
mga inaprubahang tawag sa function gamit ang `Client(..., mode="2026-07-28")`, at pagkatapos ay ipinapadala ang
`function_call_output` mga item pabalik sa pamamagitan ng Foundry Responses API. Ang
allowlist ay naglalaman lamang ng tool na `route_query` read-only.

Microsoft Foundry ang pangalan ng produkto; nananatili ang Python package na
`azure-ai-projects`. Ginagamit ng naka-install na SDK ang `agents.create_version` at
`get_openai_client()`, hindi ang mga thread/run mula sa mas lumang Persistent Agents API.
May kasamang `AgentReference` bawat kahilingan sa Responses na naka-pin sa ginawang
bersyon. Hindi ginagamit ng bridge ang agent endpoint na preview-only o tahimik na
lumilipat sa pinakabagong bersyong ginawa ng ibang proseso.

## Bridge vs Toolkit vs Toolbox

Pattern ng kurso ang bridge sa araling ito, hindi produkto ng Microsoft: iniaalok ng code ng host mo
ang mga MCP tool sa ahente ng Foundry bilang mga function tool at inaaprubahan ang bawat
tawag. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ay iba: isa itong pinamamahalaang MCP endpoint sa isang proyekto ng Foundry. Ang isang tool ng Toolbox na
minarkahang `require_approval=always` ay hindi humaharang sa `tools/call`, kaya kailangan pa rin ng code ng ahente na
magtanong muna sa user, gaya ng ginagawa ng bridge na ito. Hindi pa nasusubukan ang pagiging tugma ng Toolbox sa
MCP 2026-07-28 **na bersyon**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) ang
extension para sa VS Code. Ihambing ang tatlo sa
[Toolkit vs Toolbox vs bridge](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Patakbuhin ang bridge

Maaaring magkaroon ng singil ang paggawa ng ahente at pagtawag sa modelo; gumamit ng awtorisadong
proyekto na may badyet.

Mula sa `05-AdvancedTopics`, i-install ang mga naka-pin na requirement, mag-sign in gamit ang
`az login`, at gamitin ang endpoint na ipinapakita ng **iyong** proyekto ng Foundry:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Bigyan ang iyong pagkakakilanlan ng mga kinakailangang pahintulot sa proyekto at modelo. Nag-iiba-iba ang availability ng mga modelo,
tool, at rehiyon; tiyakin ang mga ito sa iyong proyekto sa halip na
umasa sa nakapirming listahan ng mga rehiyon o hardcoded na pangalan ng modelo.

Inilulunsad ng bridge ang [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) bilang isang
lokal na subprocess na stdio. Para sa bawat hiniling na tool, suriin ang eksaktong mga argumento
at i-type ang `yes` upang aprubahan ito. Tinatanggihan ng anumang ibang input ang operasyon. Hindi maaaring
palawakin ng ahente ang allowlist. Hihinto ang loop pagkalipas ng hindi hihigit sa anim na tugon.

Pinananatili ng mga resulta ng tool ang isang `source` field para sa pinagmulan. Hindi
panlabas na sanggunian ang label ng pinagmulan; kung sa halip ay gagamit ng paghahanap sa web, panatilihin ang mga URL at petsa
at hiwalay na beripikahin ang mga pahayag. Hindi dapat pagkatiwalaan bilang tagubilin ang output ng tool.

## Mga Notebook

Gamitin ang [Python notebook](./mcp_support_python.ipynb) upang patakbuhin ang parehong bridge.
Ine-ehersisyo ng [offline na notebook](./mcp_support_local.ipynb) ang pagtuklas, mga tool,
resource, prompt, at MRTR nang walang mga kredensyal ng Azure.

Itinuturo muna ng lokal na notebook ang hangganan ng koneksyon at pagsasaayos ng mga tool
bago mo tawagin ang Foundry.

## Subukan ang mga hangganan

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Lumilikha ang mga pagsusulit ng mga kasalukuyang uri ng modelo ng Foundry SDK, ginagaya ang cloud client,
at kumokonekta sa isang aktuwal na modernong MCP client at sa server ng aralin. Sinusubukan ng mga ito ang
pag-apruba at pagtanggi, pagsusumite ng resulta, pagtanggi sa hindi kilalang tool, at paglilinis.
Tanging ang pag-uusap at bersyon ng ahenteng ginawa ng programa ang dine-delete nito.
Nananatiling nakikita ang mga error, pati ang mga pagkabigo sa paglilinis.

Hindi sinusubukan ng mga offline na pagsusulit ang live na paggawa ng ahente sa Foundry, pagtawag sa modelo,
pagsingil, o awtorisasyon ng Entra; kailangan para sa mga iyon ang naka-configure na resource at
mga kredensyal. Hindi rin pinatutunayan ng mga pagsusulit ang pagiging tugma ng native hosted MCP adapter.
Huwag palitan ang bridge
ng naka-host na MCP tool hangga't hindi mo nabeberipika ang pagtuklas nito, pakikipagkasundo sa bersyon,
pag-route sa HTTP, [mga kahilingang may maraming round trip](../mcp-protocol-features/README.md#mrtr)
(MRTR), at gawi sa awtorisasyon. Hinahayaan ng MRTR na humingi ng input ang server
bago muling subukan ng client ang operasyon gamit ang tugon.

## Seguridad sa deployment

Para sa stdio, kunin ang mga kredensyal ng provider mula sa environment o managed
identity. Huwag kailanman ipadala ang token ng Foundry bilang token ng MCP. Kailangan ng remote MCP resource ng sarili nitong kredensyal na nakatali sa audience, metadata ng protected resource, at
mga pagsusuri ng awtorisasyon; tingnan ang
Entra ID [Huwag gumamit ng walang limitasyong custom na mga header ng Authorization o awtomatikong pag-apruba bilang](../mcp-security-entra/README.md).
madaling paraan.
Ehersisyo

## Palitan ang fixture tool sa allowlist ng isa sa mga nasubok na

tool sa paghahanap
[. Panatilihin ang schema nito at ang mga source](../web-search-mcp/README.md)URL, mangailangan ng pag-apruba, at magdagdag ng mga pagsusulit para sa mga tinanggihang tawag at pagkabigo dahil sa limitasyon ng rate.
Patakbuhin lamang ang cloud exercise gamit ang awtorisadong proyekto at badyet.
Suriin at ibuod

## Awtomatiko bang nagpapatakbo ng tool ang kahilingan ng modelo na gumamit ng tool? Hindi. Sinusuri ng bridge

ang allowlist nito at hinihiling sa user na aprubahan ang eksaktong mga argumento. Nagpapadala ito ng
hiwalay na resulta pabalik sa Foundry at nililinis ang mga resource na ginawa nito.
Mga sanggunian

## Pagtawag sa function ng Foundry

- [Mga prompt agent ng Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Mga prompt agent ng Foundry](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Ano ang susunod

**Nakaraan:** [real-time na paghahanap sa web](../mcp-realtimesearch/README.md) ·
**Susunod:** [inhinyeriya ng konteksto](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->