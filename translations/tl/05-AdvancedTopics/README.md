# Mga advanced na paksa sa MCP

Nakatuon ang araling ito sa [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gumagamit ang mga halimbawa sa Python ng **3.13.17** at ng opisyal na `mcp` SDK **2.3.0**.
Gumagamit ang halimbawa ng OAuth ng Java **25.0.5.1+2**, Spring AI **2.1.0**, at MCP Java
SDK **2.2.0**. Tingnan ang [mga halimbawang maaaring patakbuhin](./samples/README.md) para sa lahat ng itinakdang bersyon ng provider
at [pag-setup ng OAuth](./mcp-oauth2-demo/README.md) para sa mga bersyon ng Maven at Spring Boot.

[![Advanced MCP: Secure, Scalable, and Multi-modal AI Agents](../../../translated_images/tl/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Piliin ang larawan upang mapanood ang video ng aralin.

Tuklasin ang multimodal na integrasyon, scalability, seguridad, at pang-enterprise
na integrasyon sa Model Context Protocol (MCP) na mga application.

## Kung saan nababagay ang module na ito

Hindi ipinapakita ng mga numero ng module ang pagkakasunod-sunod ng pagbasa sa bawat aralin. Bumalik sa
indeks sa dalawang yugto ng ginabayang paglalakbay:

1. **Yugto 3: awtorisasyon.** Kumpletuhin ang [Seguridad ng Module 02](../02-Security/README.md)
   at [simpleng pagpapatotoo](../03-GettingStarted/11-simple-auth/README.md).
   Pagkatapos, pag-aralan ang [OAuth](./mcp-oauth2-demo/README.md) at
   [Microsoft Entra ID](./mcp-security-entra/README.md), sa ganitong pagkakasunod-sunod. Bumalik
   sa [pagsubok](../03-GettingStarted/08-testing/README.md) at deployment.
2. **Yugto 5: mga advanced na paksa.** Pagkatapos ng [Module 09](../09-CaseStudy/README.md),
   bumalik dito at piliin ang iba pang mga aralin ayon sa iyong mga layunin. Magsimula sa
   [integrasyon](./mcp-integration/README.md), o pumili ng paksa mula sa talahanayan.

Ang mga aralin sa OAuth at Entra ay panggitnang antas; advanced ang iba pang mga aralin.
Maglaan ng tinatayang **60–120 minuto bawat aralin**, hindi kasama ang pagse-set up, mga pag-download,
at paglalaan ng mga cloud resource. Para sa nabigasyon ang index, hindi ito araling may takdang oras.

## Pangkalahatang-ideya

Gamitin ang mga lokal na halimbawa upang matutuhan ang gawi ng protocol, pagkatapos ay suriin ang pagkakakilanlan,
pagkakaroon ng serbisyo, at kapasidad nang magkakahiwalay bago mag-deploy.

Gumagamit ang mga araling maaaring patakbuhin ng makabagong pagtuklas at metadata sa bawat kahilingan nang walang
paunang handshake ng initialization o session ng protocol. Pinalitan na ang mga hindi na ginagamit na halimbawa ng Roots at Sampling
ng tahasang konteksto at direktang mga tawag sa provider.
Opsyonal na extension ang Tasks, hindi ito isang eksperimental na pangunahing feature.
Isang kahilingang may maraming round-trip (MRTR) ang nagbibigay-daan sa server na humingi ng karagdagang input at
subukang muli ng client ang operasyon gamit ang tugon.

## Mga layunin sa pagkatuto

Sa pagtatapos ng araling ito, magagawa mong:

- Magpatupad ng mga kakayahan sa multi-modal sa loob ng mga balangkas ng MCP
- Magdisenyo ng mga scalable na arkitektura ng MCP para sa mga senaryo na may mataas na pangangailangan
- Mag-apply ng pinakamahusay na mga gawi sa seguridad na naaayon sa mga prinsipyo ng seguridad ng MCP
- Isama ang MCP sa mga enterprise AI system at mga balangkas
- I-optimize ang pagganap at pagiging maaasahan sa mga kapaligiran ng produksyon

## Mga Aralin at Halimbawang Proyekto

| Link | Pamagat | Paglalarawan |
| ------ | ------- | ------------- |
| [5.1 Integrasyon sa Azure](./mcp-integration/README.md) | Makipag-integrate sa Azure | Alamin kung paano i-integrate ang iyong MCP Server sa Azure |
| [5.2 Halimbawa ng multimodal](./mcp-multi-modality/README.md) | Mga multimodal na halimbawa ng MCP | Mga halimbawa para sa audio, larawan, at multimodal na tugon |
| [5.3 Halimbawa ng MCP OAuth2](./mcp-oauth2-demo/README.md) | Demo ng OAuth2 | Lokal na awtorisasyong nakatali sa resource at mga aktuwal na MCP tool; nangangailangan ng hiwalay na configuration at validation ang pag-deploy sa Azure. |
| [5.4 Tahasang konteksto](./mcp-root-contexts/README.md) | Tahasang konteksto | Ipasa ang konteksto sa pamamagitan ng mga argumento, URI ng resource, at mga handle na ginawa ng server at may awtorisasyon |
| [5.5 Pagruruta](./mcp-routing/README.md) | Pagruruta | Alamin ang iba't ibang uri ng pagruruta |
| [5.6 Direktang tumawag sa isang modelo](./mcp-sampling/README.md) | Direktang tumawag sa isang modelo | Palitan ang hindi na ginagamit na Sampling ng mga tawag sa provider na may limitasyon at tahasang configuration |
| [5.7 Pag-scale](./mcp-scaling/README.md) | Pag-scale | Alamin ang tungkol sa pag-scale |
| [5.8 Seguridad](./mcp-security/README.md) | Seguridad | Tiyakin ang seguridad ng iyong MCP Server |
| [5.9 Halimbawa ng paghahanap sa web](./web-search-mcp/README.md) | MCP para sa paghahanap sa web | Python MCP server at client na naka-integrate sa SerpAPI para sa real-time na paghahanap sa web, balita, produkto, at Q&A. Nagpapakita ito ng orkestra ng maraming tool, integrasyon sa panlabas na API, at matatag na paghawak ng error. |
| [5.10 Real-time na streaming](./mcp-realtimestreaming/README.md) | Streaming | Naging mahalaga na ang real-time na streaming ng data sa mundong pinapatakbo ng data ngayon, kung saan nangangailangan ang mga negosyo at application ng agarang access sa impormasyon upang makapagpasya sa tamang oras. |
| [5.11 Real-time na paghahanap sa web](./mcp-realtimesearch/README.md) | Paghahanap sa web | Alamin kung paano binabago ng MCP ang real-time na paghahanap sa web sa pamamagitan ng pagbibigay ng estandardisadong paraan ng pamamahala ng konteksto sa mga AI model, search engine, at application. |
| [5.12 Pagpapatotoo ng Entra ID para sa mga Model Context Protocol Server](./mcp-security-entra/README.md) | Pagpapatotoo ng Entra ID | Nagbibigay ang Microsoft Entra ID ng matatag na solusyon sa pamamahala ng pagkakakilanlan at access na nakabatay sa cloud, na tumutulong tiyaking mga awtorisadong user at application lamang ang makakaugnayan sa iyong MCP server. |
| [5.13 Integrasyon ng Microsoft Foundry Agent](./mcp-foundry-agent-integration/README.md) | Integrasyon sa Microsoft Foundry | Alamin kung paano i-integrate ang mga server ng Model Context Protocol sa mga Microsoft Foundry agent, upang mapagana ang mahusay na orkestra ng tool at mga kakayahan ng enterprise AI gamit ang estandardisadong koneksyon sa mga panlabas na pinagmumulan ng data. |
| [5.14 Inhinyeriya ng konteksto](./mcp-contextengineering/README.md) | Inhinyeriya ng konteksto | Ang mga oportunidad sa hinaharap ng mga pamamaraan ng inhinyeriya ng konteksto para sa mga MCP server, kabilang ang pag-optimize ng konteksto, dinamikong pamamahala ng konteksto, at mga estratehiya para sa epektibong prompt engineering sa loob ng mga MCP framework. |
| [5.15 Pasadyang transportasyon ng MCP](./mcp-transport/README.md) | Pasadyang transportasyon | Alamin kung paano magpatupad ng mga pasadyang mekanismo ng transportasyon para sa mga espesyalisadong sitwasyon ng komunikasyon sa MCP. |
| [5.16 Masusing pagtalakay sa mga feature ng protocol](./mcp-protocol-features/README.md) | Mga feature ng protocol | Maging bihasa sa mga advanced na feature ng protocol, kabilang ang mga notification sa pag-usad, pagkansela ng request, mga template ng resource, at mga pattern sa paghawak ng error. |
| [5.17 Mapanghamong pangangatwiran ng maraming agent](./mcp-adversarial-agents/README.md) | Mga mapanghamong agent | Gumamit ng dalawang agent na may magkasalungat na paninindigan at iisang hanay ng MCP tool upang matukoy ang mga hallucination, ilantad ang mga edge case, at makagawa ng mas tumpak na output sa pamamagitan ng organisadong debate. |
| [5.18 Naka-host na agent na may Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Opsyonal – kailangan ang cloud.** Bumuo ng naka-host na agent sa Python o .NET na kumukuha ng mga tool nito mula sa Microsoft Foundry toolbox, magtanong sa user bago gumamit ng mga tool na nangangailangan ng pag-apruba, i-pin ang mga bersyon ng toolbox, at gumamit ng paghahanap ng tool. Kailangan ng Azure (mga bayad na resource). |
| [5.19 Mga beta extension](./mcp-beta-extensions/README.md) | Mga extension | **Opsyonal na paksa.** Ihambing ang Skills, Server Cards, at Events batay sa yugto ng lifecycle at petsa, pagkatapos ay magpatakbo ng lokal na fixture ng Events sa poll mode. Hindi sapilitan ang alinman sa mga ito sa core. |
| [5.20 Extension ng Tasks: magbalik ng task, hindi pangako](./mcp-tasks/README.md) | Mga extension | Makipagkasundo sa beta extension ng Tasks, magbalik ng matibay na task handle para sa matagal na pagtawag sa tool, pagkatapos ay mag-poll, magbigay ng input gamit ang `tasks/update`, magkansela, at magpatuloy pagkatapos ng pag-restart. Hindi ginagamit ang Tasks hangga't hindi ito pinipili. |
| [5.21 Patakaran ng gateway: pahintulutan ang request na talagang ipinapasa ng gateway](./mcp-gateway-policy/README.md) | Mga gateway | Suriin ang pagruruta at `Mcp-Param-*` mga header batay sa body, mag-awtorisa gamit ang token, dagdagan ang saklaw ng mga pahintulot, ipasa ang konteksto ng W3C trace, at ligtas na ulitin ang mga nawawalang write. Python at TypeScript, na may opsyonal na patakaran ng APIM. |
| [5.22 Pagpapatotoo ng enterprise: sino ang nag-isyu ng token na ito, at para kanino?](./mcp-enterprise-auth/README.md) | Awtorisasyon ng enterprise (opsyonal na paksa) | Ihambing ang delegasyon ng user, mga kredensyal ng client, at ang palitan ng Enterprise-Managed Authorization ID-JAG batay sa issuer at audience, gamit lamang ang mga lokal na issuer. Python, TypeScript. |
## Patakbuhin at patunayan

Para sa mga lokal na halimbawa ng Python, buksan ang PowerShell sa `05-AdvancedTopics` at
gumawa at i-activate ang isang virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

Ipinapakita ng client ang piniling protocol, mga tool, isang resource, at isang limitadong
resulta ng obserbasyon. Iniuulat ng test command ang pagpasa/na buod ng pagkabigo. Kung may
Kung hinahadlangan ng patakaran ng PowerShell ang pag-activate, gamitin `.\.venv\Scripts\python.exe`
sa halip ng `python` sa bawat command. Kung hindi ma-install ang isang dependency,
suriin ang bersyon ng Python mo at ang error ng package bago muling patakbuhin.

Sa Windows gamit ang Python 3.13.14, nag-time out ang stdio client at offline notebook
habang isinasagawa ang discovery nang walang `PYTHONUNBUFFERED=1`; nang itakda ito gaya ng ipinakita, naging posible para sa
pareho na tumakbo. Hindi alam ang pinagmulan ng problema, at maaaring iba ang paggana ng workaround
sa Python 3.13.17. Kung nagti-time out pa rin ang discovery, gamitin ang
pagsasanay sa in-process queue at iulat ang pagkabigo sa halip na ituring itong
matagumpay na pagtakbo.

Ang [halimbawang index](./samples/README.md) ay nag-uugnay sa bawat aralin sa maipapatupad na source code.
Gumagamit ang mga pagsubok ng mga aktuwal na opisyal na MCP client na may mga ginayang hangganan ng cloud/provider.
Ang [offline na notebook](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
ay hindi nangangailangan ng mga kredensyal sa cloud. Para sa integrasyon ng agent, gamitin ang Python bridge
at ang pagsasanay sa offline na protocol.

**HINDI PA NAPATUNAYAN:** Live Azure/Foundry, mga external identity provider, SerpAPI,
at hindi pa nasusubukan dito ang deployment ng broker dahil hindi available ang mga kinakailangang resource
at kredensyal. Hindi pa nasusukat ang mga katangian ng load;
sukatin ang mga ito kaugnay ng inyong deployment.
Malinaw na nilalagyan ng label ang sintetikong lokal na data at
hindi ito kailanman ginagamit bilang fallback sa production. Ang mga lokal na halimbawa ng arithmetic sa HTTP ay hindi mga deployment na may seguridad;
gamitin ang OAuth sample para sa transport na protektado at suriin ang kasalukuyang
[awtorisasyong](./mcp-security/README.md) mga kinakailangan.

## Mga Karagdagang Sanggunian

Para sa pinakabagong impormasyon tungkol sa mga pinalawak na paksa sa MCP, tumukoy sa:

- [Dokumentasyon ng MCP](https://modelcontextprotocol.io/)
- [Espesipikasyon ng MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Repositoryo ng GitHub](https://github.com/modelcontextprotocol)
- [Bukas na Pandaigdigang Proyekto para sa Seguridad ng Aplikasyon (OWASP) mga panganib][owasp] -
  Mga panganib sa seguridad at mga paraan ng pagpapagaan
- [Workshop sa seguridad ng Sherpa](https://azure-samples.github.io/sherpa/) -
  Praktikal na pagsasanay sa seguridad

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Mga pangunahing punto

- Pinalalawak ng mga implementasyon ng Multi-modal MCP ang mga kakayahan ng AI lampas sa pagproseso ng teksto
- Palakihin ang mga enterprise deployment sa pamamagitan ng nasusukat na pahalang at patayong pag-scale
- Pinoprotektahan ng komprehensibong mga hakbang sa seguridad ang data at tinitiyak ang wastong kontrol sa pag-access
- Isama ang Azure OpenAI at Microsoft Foundry sa pamamagitan ng mga tahasang hangganan
- I-optimize ang arkitektura at maingat na pamahalaan ang mga resource

## Ehersisyo

Magdisenyo ng isang enterprise-grade MCP implementation para sa isang partikular na kaso ng paggamit:

1. Tukuyin ang mga pangangailangan sa multi-modal para sa iyong kaso ng paggamit
2. Ilahad ang mga kontrol sa seguridad na kailangan upang protektahan ang sensitibong datos
3. Disenyo ng scalable na arkitektura na maaaring humawak ng iba't ibang load
4. Magplano ng mga punto ng integrasyon sa mga enterprise AI system
5. Idokumento ang mga potensyal na bottleneck sa pagganap at mga estratehiya sa mitigasyon

## Mga Karagdagang Mapagkukunan

- [Dokumentasyon ng Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Dokumentasyon ng Microsoft Foundry](https://learn.microsoft.com/azure/foundry/)

---

## Ano ang susunod

Sa Yugto 3, magsimula sa [OAuth](./mcp-oauth2-demo/README.md). Sa Yugto 5,
magsimula sa [integrasyon](./mcp-integration/README.md) o gamitin ang talaan ng mga aralin
upang pumili ng isang advanced na paksa. Pagkatapos matapos ang mga paksang pinili mo, magpatuloy sa
[mga kontribusyon ng komunidad](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->