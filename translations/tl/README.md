# Model Context Protocol (MCP) para sa mga nagsisimula

![MCP-for-beginners](../../translated_images/tl/mcp-beginners.2ce2b317996369ff.webp) 

[![Mga contributor sa GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Mga isyu sa GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Mga pull request sa GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Malugod na tinatanggap ang mga PR](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Nangungunang listahan ng MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Mga nanonood sa GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Mga fork sa GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Mga star sa GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord ng Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Ipinapakilala ng open-source na kurikulum na ito ang mga batayan ng Model Context Protocol (MCP) sa pamamagitan ng mga halimbawa sa iba't ibang wika na mula sa totoong mundo sa .NET (C#), Java, TypeScript, JavaScript, Rust, at Python. Dinisenyo ito para sa mga developer at nakatuon sa mga praktikal na pamamaraan sa pagbuo ng modular, scalable, at secure na mga AI workflow, mula sa iyong unang server na nakabatay sa request hanggang sa discovery, authorization, testing, deployment, routing, at scaling.

## Mga matututuhan mo

- Ipaliwanag ang mga host, client, server ng MCP, at ang mga kakayahan ng mga ito.
- Ipaliwanag kung paano gumagana ang stateless at request-based na modelo ng MCP: hindi na kailangang mag-set up ng session, inilalarawan ng mga server ang kanilang sarili gamit ang `server/discover`, at may sarili nitong metadata ang bawat request.
- Bumuo at sumubok ng MCP server at kumonekta sa isang client.
- Ilapat ang mga kasanayan sa seguridad sa mga MCP application.
- Gamitin ang MCP sa mga praktikal na proyekto at tuklasin ang mga advanced na pattern.

## Mabilis na pagsisimula

Kakailanganin mo ng pangunahing kaalaman sa programming, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/), at [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), na may kasamang npm.

1. I-clone ang repository at buksan ito sa VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Para mag-download nang walang mga pagsasalin, gamitin ang mga tagubilin sa sparse-checkout sa [Suporta sa maraming wika](#multi-language-support).
2. I-install at buuin ang [TypeScript first-server sample](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Patakbuhin ang `npm run inspector` gaya ng inilalarawan sa sample. Gamitin ang patched na release ng Inspector 2.18.0, piliin ang modernong protocol, kumonekta, at tawagin ang `add` gamit ang `1` at `2`; dapat ay `3`ang resulta. Ipinapaliwanag ng [gabay sa Inspector](./03-GettingStarted/13-mcp-inspector/README.md) ang tool at ang security advisory na 2.17.0.

   Kung hindi available ang package ng Inspector sa iyong registry, sundin ang [mga tagubilin sa pagbuo mula sa source](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), pagkatapos ay patakbuhin ang command na ito mula sa direktoryo ng sample at palitan ang `<inspector-cli-path>` ng path ng binuong CLI:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Magpatuloy sa [aralin tungkol sa unang server](./03-GettingStarted/01-first-server/README.md) at sa [paglalakbay sa pagkatuto](#your-learning-journey). Para gumamit ng ibang wika, pumili ng [calculator sample](#basic-mcp-calculator-samples), gaya ng [Python calculator](./03-GettingStarted/samples/python/README.md).

## Bersyon ng MCP

Nakabatay ang kurikulum na ito sa [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). Gumagamit ang MCP ng mga bersyon ng protocol na batay sa petsa; tingnan ang [paglalagay ng bersyon sa espesipikasyon](https://modelcontextprotocol.io/specification/versioning) at [Mga pagbabago sa MCP](./01-CoreConcepts/mcp-2026-07-28.md) para sa mga detalye.

Tinatanggal ng bersyong `2026-07-28` ito ang `initialize` handshake at ang `Mcp-Session-Id` protocol session. Hindi ka nagbubukas ng session bago tumawag ng tool: kasama sa bawat request ang bersyon ng protocol at mga kakayahan ng client, at maaaring tumawag muna ang isang client sa `server/discover` para malaman kung ano ang sinusuportahan ng server. Maaari pa ring magpanatili ng sarili nilang state ang mga application; hindi lang hinihingi ng MCP na dalhin ito ng protocol. May label na legacy ang mga araling sadyang nagpapanatili ng mas lumang gawi.

## Kasalukuyang katayuan

Noong Disyembre 4, 2026, nakabatay sa MCP ang mga aralin at first-party sample sa mga module 00-12 `2026-07-28`. Maaaring sumuporta sa ibang rebisyon ang mga panlabas na server, host, at provider na binabanggit sa mga aralin.

- **Mga awtomatikong pagsusuri:** Nakumpleto ng [workflow sa validation ng sample](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([ang depinisyon nito](../../.github/workflows/samples-ci.yml)) ang 60 trabaho noong `main` sa commit na `7977ad14`; nilaktawan ang isang trabahong may kondisyon. Kabilang dito ang Rust, Java, JavaScript at TypeScript, .NET, at Python. Ang ilan sa mga trabaho ay mga pinagsasaluhang test suite na sumasaklaw sa ilang sample. Bine-validate ang mga susunod na pagbabago sa sarili nilang mga pull request.
- **Hindi pinatutunayan ng mga pagsusuri:** Nagpapatakbo ang mga ito ng mga offline build at test. Hindi nila pinapatakbo ang bawat snippet ng code sa mga aralin, at hindi nila sinusubukan ang mga live na model o cloud provider, proseso ng pag-sign in, o mga graphical na tool. Tingnan ang mga paunang kailangan ng bawat aralin para sa mga hakbang na nangangailangan ng sarili mong account o resource.
- **Mga detalye at kasaysayan:** Inililista ng [changelog](./changelog.md) ang mga pagbabago sa kurikulum ayon sa petsa. Itinatala ng [ulat sa remediation](./REMEDIATION_REPORT.md) ang saklaw ng beripikasyon at mga natitirang kakulangan, at ang [ulat sa audit](./AUDIT_REPORT.md) ang makasaysayang baseline noong Disyembre 2.
- **Mga pagsasalin:** Mano-manong ina-update lang ang mga English file. Awtomatikong ginagawa ang mga isinaling kopya at maaaring hindi agad masundan ang mga kamakailang pagbabago sa English.

## Ang iyong paglalakbay sa pagkatuto

Sundin ang mga yugtong ito ayon sa pagkakasunod-sunod, o gamitin ang talahanayan ng kurikulum para pumili ng paksa.

1. **Unawain:** Magsimula sa [panimula](./00-Introduction/README.md) at sa [mga pangunahing konsepto](./01-CoreConcepts/README.md).
2. **Bumuo:** Gumawa ng [unang server](./03-GettingStarted/01-first-server/README.md), [client](./03-GettingStarted/02-client/README.md), at [LLM client](./03-GettingStarted/03-llm-client/README.md). Pagkatapos, tuklasin ang [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md), at ang [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). Kung gusto, subukan ang [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) at iba pang [MCP host](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Seguruhin:** Pag-aralan ang [seguridad](./02-Security/README.md), [simpleng auth](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md), at [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Ilapat:** Tuklasin ang [testing](./03-GettingStarted/08-testing/README.md), [deployment](./03-GettingStarted/09-deployment/README.md), [praktikal na implementasyon](./04-PracticalImplementation/README.md), [mga pinakamahuhusay na kasanayan](./08-BestPractices/README.md), at [mga case study](./09-CaseStudy/README.md).
5. **Magpatuloy pa:** Pumili mula sa mga natitirang [advanced na paksa](./05-AdvancedTopics/README.md), [mga kontribusyon ng komunidad](./06-CommunityContributions/README.md), [mga aralin sa maagang paggamit](./07-LessonsfromEarlyAdoption/README.md), [workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [mga database lab](./11-MCPServerHandsOnLabs/README.md), at [mga tool](./12-tooling/README.md). Kung gusto, tuklasin ang [advanced na paggamit ng server](./03-GettingStarted/10-advanced/README.md), [MRTR elicitation](./05-AdvancedTopics/mcp-protocol-features/README.md), at [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## Kumpletong kurikulum

Tinatayang pagpaplano ang mga oras, hindi mga nasukat na tagal, at hindi kasama rito ang pag-setup, mga pag-download, at paglalaan ng mga cloud resource. Para sa pag-navigate ang mga index, hindi mga karagdagang aralin na may takdang oras. **Baguhan** ay nangangahulugang walang karanasan sa MCP; ipinapalagay ng **intermediate** na kaya mong bumuo ng lokal na tool; ipinapalagay ng **advanced** na kaya mo itong seguruhin at subukan. Nakasaad sa bawat naka-link na aralin ang sarili nitong mga paunang kailangan.

| Module | Paksa | Paglalarawan | Link | Antas | Tinatayang oras |
|--------|-------|-------------|------|-------|----------------|
| 00 | Panimula sa MCP | Pangkalahatang-ideya ng Model Context Protocol at kahalagahan nito sa mga AI pipeline | [Magbasa pa](./00-Introduction/README.md) | Baguhan | 20–40 min |
| 0.1 | Glosaryo ng MCP | Mga depinisyong madaling maunawaan tungkol sa mga host, client, server, discovery, authorization, at iba pang pangunahing termino | [Glosaryo](./00-Introduction/glossary.md) | Baguhan | Sanggunian |
| 01 | Paliwanag sa mga Pangunahing Konsepto | Malalim na pagtalakay sa mga pangunahing konsepto ng MCP | [Magbasa pa](./01-CoreConcepts/README.md) | Baguhan | 20–40 min |
| 1.1 | Mga Pagbabago sa MCP (2026-07-28) | Stateless na protocol, framework na Extensions, at mga hindi na ginagamit na feature sa kasalukuyang espesipikasyon | [Gabay](./01-CoreConcepts/mcp-2026-07-28.md) | Baguhan | 20–40 min |
| 02 | Seguridad sa MCP | Mga banta sa seguridad at pinakamahuhusay na kasanayan; opsyonal ang mga checklist para sa enterprise | [Magbasa pa](./02-Security/README.md) | Baguhan | 20–40 min |
| 2.1 | CIMD at DCR Authorization | Ihambing ang mas pinipiling pagpaparehistro sa CIMD at ang hindi na ginagamit na DCR fallback gamit ang isang protektadong MCP server | [Sample](./02-Security/samples/cimd-dcr-auth/README.md) | Advanced | 60–120 min |
| 03 | Pagsisimula sa MCP | Pag-setup ng environment, mga pangunahing server/client, integrasyon | [Magbasa pa](./03-GettingStarted/README.md) | Baguhan | Pag-navigate |
| 3.1 | Unang Server | Gumawa ng iyong unang MCP server | [Gabay](./03-GettingStarted/01-first-server/README.md) | Baguhan | 45–90 min |
| 3.2 | Unang Client | Bumuo ng pangunahing MCP client | [Gabay](./03-GettingStarted/02-client/README.md) | Baguhan | 45–90 min |
| 3.3 | Client na may LLM | Isama ang mga large language model | [Gabay](./03-GettingStarted/03-llm-client/README.md) | Baguhan | 45–90 min |
| 3.4 | Integrasyon sa VS Code | Gumamit ng mga MCP server sa VS Code | [Gabay](./03-GettingStarted/04-vscode/README.md) | Baguhan | 45–90 min |
| 3.5 | stdio Server | Gumawa ng mga server gamit ang stdio transport | [Gabay](./03-GettingStarted/05-stdio-server/README.md) | Baguhan | 45–90 min |
| 3.6 | HTTP Streaming | Ipatupad ang HTTP streaming sa MCP | [Gabay](./03-GettingStarted/06-http-streaming/README.md) | Baguhan | 45–90 min |
| 3.7 | Microsoft Foundry Toolkit | Gamitin ang Microsoft Foundry Toolkit kasama ng MCP | [Gabay](./03-GettingStarted/07-aitk/README.md) | Baguhan | 45–90 min |
| 3.8 | Pagsubok | Subukan ang implementasyon ng iyong MCP server | [Gabay](./03-GettingStarted/08-testing/README.md) | Intermediate | 45–90 min |
| 3.9 | Deployment | I-deploy sa production ang mga MCP server | [Gabay](./03-GettingStarted/09-deployment/README.md) | Intermediate | 60–120 min |
| 3.10 | Advanced na paggamit ng server | Gumamit ng mga advanced na server para sa mga advanced na feature at mas mahusay na arkitektura | [Gabay](./03-GettingStarted/10-advanced/README.md) | Advanced | 60–120 min |
| 3.11 | Simpleng auth | Isang kabanatang nagpapakita sa iyo ng auth mula sa simula at RBAC | [Gabay](./03-GettingStarted/11-simple-auth/README.md) | Intermediate | 60–120 min |
| 3.12 | Mga MCP Host | I-configure ang Claude Desktop, Cursor, Cline, at iba pang MCP host | [Gabay](./03-GettingStarted/12-mcp-hosts/README.md) | Baguhan | 45–90 min |
| 3.13 | MCP Inspector | I-debug at subukan ang mga MCP server gamit ang tool na Inspector | [Gabay](./03-GettingStarted/13-mcp-inspector/README.md) | Baguhan | 30–45 min |
| 3.14 | Magtanong sa user o sa isang model (inilipat) | Pinanatili para sa mga lumang bookmark: magtanong sa user sa 3.18, magtanong sa model sa 5.6 o 3.3 | [Saan susunod pupunta](./03-GettingStarted/14-sampling/README.md) | Sanggunian | 5 min |
| 3.15 | MCP Apps | Bumuo ng MCP Apps | [Gabay](./03-GettingStarted/15-mcp-apps/README.md) | Advanced | 60–120 min |
| 3.16 | Ano ang Foundry Toolbox? | **Opsyonal – kailangan ng cloud.** Ilista ang mga tool sa isang Microsoft Foundry toolbox gamit ang MCP Inspector at Python; kailangan ng Azure (may bayad na mga resource) | [Gabay](./03-GettingStarted/16-foundry-toolbox/README.md) | Intermediate | 30–45 min |
| 3.17 | Mga stateless na kahilingan at tahasang handle | Discovery, metadata, mga basket na nakatali sa tumatawag, at dalawang replica sa likod ng round-robin routing; Python, TypeScript, C#, kasama ang mga port ng pangunahing palitan para sa Java at Rust | [Gabay](./03-GettingStarted/17-stateless-core/README.md) | Katamtaman | 45–60 min |
| 3.18 | Input ng user sa maraming round-trip | Elicitation, tahasang pahintulot, protektadong estado ng pagpapatuloy, at ligtas na mga retry; nagtatanong ang URL mode sa browser nang hindi inilalantad ang mga credential; Python, TypeScript, C#, kasama ang Java URL-mode parity client | [Gabay](./03-GettingStarted/18-multi-round-trip/README.md) | Katamtaman | 45–60 min |
| 3.19 | Mga subscription at kaganapan ng pagbabago | Makinig sa mga pagbabago, magkumpirma, mag-filter, muling makinig matapos maputol ang stream, at alisin ang mga duplicate sa mga retry gamit ang operation key; Python | [Gabay](./03-GettingStarted/19-subscriptions/README.md) | Katamtaman | 30–45 min |
| 3.20 | Mag-migrate ng November peer | Suriin ang luma at bagong peer, bumalik sa luma lamang kung pinapayagan at huwag kailanman kapag may error sa pahintulot, at patunayan kung aling revision ang tumakbo gamit ang wire trace; Python lab na may mga migration card para sa Python, TypeScript, C#, Java, at Rust | [Gabay](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Advanced | 60–75 min |
| 04 | Praktikal na Implementasyon | Mga SDK, pag-debug, pagsubok, mga template ng prompt na magagamit muli | [Magbasa pa](./04-PracticalImplementation/README.md) | Katamtaman | 60–120 min |
| 4.1 | Pagination | Pamahalaan ang malalaking set ng resulta gamit ang cursor-based na pagination | [Gabay](./04-PracticalImplementation/pagination/README.md) | Katamtaman | 45–90 min |
| 4.2 | Pag-cache | Mag-cache ng catalog nang hindi ibinabahagi ang data ng tenant: `ttlMs`, `cacheScope`, mga pribadong cache para sa bawat konteksto ng pahintulot, at invalidation kapag may pagbabago | [Gabay](./04-PracticalImplementation/caching/README.md) | Katamtaman | 30–45 min |
| 05 | Mga Advanced na Paksa sa MCP | Multimodal AI, scaling, paggamit sa enterprise | [Magbasa pa](./05-AdvancedTopics/README.md) | Advanced | Nabigasyon |
| 5.1 | Integrasyon sa Azure | Integrasyon ng MCP sa Azure | [Gabay](./05-AdvancedTopics/mcp-integration/README.md) | Advanced | 60–120 min |
| 5.2 | Multimodality | Paggamit ng maraming modality | [Gabay](./05-AdvancedTopics/mcp-multi-modality/README.md) | Advanced | 60–120 min |
| 5.3 | OAuth2 Demo | Magpatupad ng OAuth2 authentication | [Gabay](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Katamtaman | 60–120 min |
| 5.4 | Tahasang konteksto | Gumamit ng mga argumento, resource URI, at mga handle na ginagawa ng server; hindi na ginagamit ang legacy Roots sa MCP `2026-07-28` | [Gabay](./05-AdvancedTopics/mcp-root-contexts/README.md) | Advanced | 60–120 min |
| 5.5 | Routing | Mga diskarte sa routing ng MCP | [Gabay](./05-AdvancedTopics/mcp-routing/README.md) | Advanced | 60–120 min |
| 5.6 | Direktang tumawag sa isang modelo | Bumuo gamit ang isang model provider nang direkta, na may mga limitasyon sa gastos at hiwalay na pahintulot; hindi na ginagamit ang legacy Sampling sa MCP `2026-07-28` | [Gabay](./05-AdvancedTopics/mcp-sampling/README.md) | Advanced | 60–120 min |
| 5.7 | Scaling | I-scale ang mga implementasyon ng MCP | [Gabay](./05-AdvancedTopics/mcp-scaling/README.md) | Advanced | 60–120 min |
| 5.8 | Seguridad | Mga advanced na konsiderasyon sa seguridad | [Gabay](./05-AdvancedTopics/mcp-security/README.md) | Advanced | 60–120 min |
| 5.9 | Paghahanap sa web | Magpatupad ng mga kakayahan sa paghahanap sa web | [Gabay](./05-AdvancedTopics/web-search-mcp/README.md) | Advanced | 60–120 min |
| 5.10 | Realtime streaming | Bumuo ng functionality para sa realtime streaming | [Gabay](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Advanced | 60–120 min |
| 5.11 | Realtime na paghahanap | Magpatupad ng realtime na paghahanap | [Gabay](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Advanced | 60–120 min |
| 5.12 | Entra ID Auth | Authentication gamit ang Microsoft Entra ID | [Gabay](./05-AdvancedTopics/mcp-security-entra/README.md) | Katamtaman | 60–120 min |
| 5.13 | Integrasyon sa Foundry | Isama sa Microsoft Foundry | [Gabay](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Advanced | 60–120 min |
| 5.14 | Context Engineering | Mga pamamaraan para sa mahusay na context engineering | [Gabay](./05-AdvancedTopics/mcp-contextengineering/README.md) | Advanced | 60–120 min |
| 5.15 | Custom Transport ng MCP | Mga implementasyon ng Custom Transport | [Gabay](./05-AdvancedTopics/mcp-transport/README.md) | Advanced | 60–120 min |
| 5.16 | Mga Feature ng Protocol | Mga notification sa progreso, pagkansela, mga resource template | [Gabay](./05-AdvancedTopics/mcp-protocol-features/README.md) | Advanced | 60–120 min |
| 5.17 | Adversarial na Pangangatwiran ng Maraming Agent | Nagtatalo ang dalawang agent sa magkasalungat na panig gamit ang mga nakabahaging MCP tool, at sinusuri sila ng isang judge agent | [Gabay](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Advanced | 60–120 min |
| 5.18 | Naka-host na Agent na may Foundry Toolbox | **Opsyonal – kailangan ang cloud.** Naka-host na agent sa Python o .NET na gumagamit ng Foundry toolbox, na may pagsusuri ng pag-apruba sa panig ng tumatawag, pag-pin ng bersyon, at paghahanap ng tool; kailangan ng Azure (may bayad na mga resource) | [Gabay](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Advanced | 60–90 min |
| 5.19 | Mga extension na Beta | **Elektibo.** Ihambing ang Skills, Server Cards at Events ayon sa yugto ng lifecycle; magpatakbo ng lokal na Events fixture sa poll mode | [Gabay](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Advanced | 45–60 min |
| 5.20 | Extension na Tasks | Magbalik ng task, hindi pangako: mag-opt in, mag-poll, magbigay ng input, magkansela, at magpatuloy matapos mag-restart (Beta extension); Python, C# | [Gabay](./05-AdvancedTopics/mcp-tasks/README.md) | Advanced | 60–75 min |
| 5.21 | Patakaran ng gateway | Pahintulutan ang kahilingang aktuwal na ipinapasa ng gateway: suriin ang routing at `Mcp-Param-*` mga header laban sa body, magpahintulot batay sa token, dagdagan ang mga scope kung kinakailangan, ipasa ang konteksto ng W3C trace, at ligtas na i-retry ang mga nawalang write; Python, TypeScript; opsyonal na patakaran sa APIM | [Gabay](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Advanced | 75–90 min |
| 5.22 | Enterprise auth (elektibo) | Sino ang nag-isyu ng token na ito, at para kanino? Ihambing ang delegasyon ng user at mga credential ng client (M2M) at ang palitan ng Enterprise-Managed Authorization ID-JAG batay sa issuer at audience, gamit lamang ang mga lokal na issuer; Python, TypeScript | [Gabay](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Advanced | 60–90 min |
| 06 | Mga Kontribusyon ng Komunidad | Paano mag-ambag sa ekosistema ng MCP | [Gabay](./06-CommunityContributions/README.md) | Katamtaman | 20–40 min |
| 6.1 | Magkaiba ang discovery at pagtitiwala | Patunayan ang listing sa registry, i-pin ang mga depinisyon ng tool, at ihiwalay ang discovery sa pahintulot | [Gabay](./06-CommunityContributions/discover-vs-trust/README.md) | Katamtaman | 45–60 min |
| 07 | Mga Aral mula sa Maagang Paggamit | Mga kuwento ng implementasyon sa totoong mundo | [Gabay](./07-LessonsfromEarlyAdoption/README.md) | Katamtaman | 20–40 min |
| 7.1 | Mga MCP server ng Microsoft | Suriin ang mga halimbawa ng MCP server ng Microsoft | [Gabay](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Katamtaman | 20–40 min |
| 08 | Mga Pinakamahuhusay na Kasanayan para sa MCP | Pagganap, fault tolerance, katatagan | [Gabay](./08-BestPractices/README.md) | Katamtaman | 20–40 min |
| 8.1 | Mga reliability sidecar | Suriin ang mga pattern ng reliability | [Gabay](./08-BestPractices/reliability-sidecars/README.md) | Katamtaman | 60–120 min |
| 8.2 | Disenyo ng tool | Magdisenyo ng mga tool na mapipili ng modelo at mapagkakatiwalaan ng client: mga resultang may istruktura, limitasyon sa schema, mga naka-pin na depinisyon | [Gabay](./08-BestPractices/tool-design/README.md) | Katamtaman | 60–90 min |
| 09 | Mga Case Study ng MCP | Mga halimbawa ng praktikal na implementasyon | [Gabay](./09-CaseStudy/README.md) | Katamtaman | 20–40 min |
| 9.1 | Case study ng Documentation MCP | Suriin ang isang senaryo ng documentation server | [Gabay](./09-CaseStudy/docs-mcp/README.md) | Katamtaman | 45–90 min |
| 10 | Praktikal na Workshop | Pagbuo ng MCP Server gamit ang Microsoft Foundry Toolkit | [Workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Katamtaman | Nabigasyon |
| 10.1 | Mga modelo at agent | Suriin ang mga modelo at agent | [Lab 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Katamtaman | 45–90 min |
| 10.2 | Browser agent | Ikonekta ang isang browser agent | [Lab 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Katamtaman | 45–90 min |
| 10.3 | Weather server | Bumuo ng weather server | [Lab 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Katamtaman | 45–90 min |
| 10.4 | Daloy ng trabaho sa development | I-automate ang daloy ng trabaho sa Git at editor | [Lab 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Katamtaman | 45–90 min |
| 11 | Integrasyon ng MCP Server sa Database | Komprehensibong landas sa pag-aaral na may 13 hands-on lab para sa integrasyon sa PostgreSQL | [Mga Lab](./11-MCPServerHandsOnLabs/README.md) | Advanced | Nabigasyon |
| 11.1 | Panimula | Pangkalahatang-ideya ng MCP na may integrasyon sa database at kaso ng paggamit sa retail analytics | [Lab 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Advanced | 45–90 min bawat isa |
| 11.2 | Pangunahing Arkitektura | Pag-unawa sa arkitektura ng MCP server, mga layer ng database, at mga pattern ng seguridad | [Lab 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Advanced | 45–90 min bawat isa |
| 11.3 | Seguridad at Multi-Tenancy | Row Level Security, authentication, at pag-access sa data ng maraming tenant | [Lab 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Advanced | 45–90 min bawat isa |
| 11.4 | Pag-setup ng Kapaligiran | Pag-setup ng kapaligiran sa development, Docker, mga Azure resource | [Lab 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Advanced | 45–90 min bawat isa |
| 11.5 | Disenyo ng Database | Pag-setup ng PostgreSQL, disenyo ng retail schema, at sample na data | [Lab 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Advanced | 45–90 min bawat isa |
| 11.6 | Implementasyon ng MCP Server | Pagbuo ng server na may integrasyon sa database | [Lab 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Advanced | 45–90 min bawat isa |
| 11.7 | Pagbuo ng Tool | Paglikha ng mga tool para sa query sa database at introspection ng schema | [Lab 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Advanced | 45–90 min bawat isa |
| 11.8 | Semantic na Paghahanap | Pagpapatupad ng mga vector embedding gamit ang Azure OpenAI at pgvector | [Lab 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Advanced | 45–90 min bawat isa |
| 11.9 | Pagsubok at Pag-debug | Mga diskarte sa pagsubok, mga tool sa pag-debug, at mga paraan ng validation | [Lab 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Advanced | 45–90 min bawat isa |
| 11.10 | Integrasyon sa VS Code | Pag-configure ng integrasyon ng VS Code MCP at paggamit ng AI Chat | [Lab 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Advanced | 45–90 min bawat isa |
| 11.11 | Mga Diskarte sa Deployment | Deployment gamit ang Docker, Azure Container Apps, at mga konsiderasyon sa scaling | [Lab 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Advanced | 45–90 min bawat isa |
| 11.11a | Dalawang totoong replica | **Elektibo.** Patakbuhin ang parehong tawag sa dalawang proseso ng replica na may iisang shared store, i-recycle ang isa, ligtas na mag-retry, at iugnay ang mga trace; opsyonal na Azure template na may limitasyon sa badyet | [Gabay](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Advanced | 45–60 min |
| 11.12 | Pagsubaybay | Application Insights, pag-log, pagsubaybay sa pagganap | [Lab 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Advanced | 45–90 min bawat isa |
| 11.13 | Mga Pinakamahuhusay na Kasanayan | Pag-optimize ng performance, pagpapatibay ng seguridad, at mga tip para sa production | [Lab 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Advanced | 45–90 min bawat isa |
| 12 | Mga Tool | Ikonekta ang mga MCP server sa mga host application | [Gabay](./12-tooling/README.md) | Katamtaman | 20–40 min |
| 12.1 | Copilot app | Gumamit ng mga MCP server sa Copilot app | [Gabay](./12-tooling/01-copilot-app/README.md) | Katamtaman | 45–90 min |

## Mga proyektong sample code

Pumili ng calculator sample para makapagsimula, pagkatapos ay tuklasin ang mga praktikal na implementasyon.

### Mga pangunahing sample ng MCP calculator

| Wika | Paglalarawan | Link |
|----------|-------------|------|
| C# | Halimbawa ng MCP Server | [Tingnan ang Code](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP Calculator | [Tingnan ang Code](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | Demo ng MCP | [Tingnan ang Code](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP Server | [Tingnan ang Code](./03-GettingStarted/samples/python/README.md) |
| TypeScript | Halimbawa ng MCP | [Tingnan ang Code](./03-GettingStarted/samples/typescript/README.md) |
| Rust | Halimbawa ng MCP | [Tingnan ang Code](./03-GettingStarted/samples/rust/README.md) |

### Mga advanced na implementasyon ng MCP

| Wika | Paglalarawan | Link |
|----------|-------------|------|
| C# | Advanced na Halimbawa | [Tingnan ang Code](./04-PracticalImplementation/samples/csharp/README.md) |
| Java with Spring | Halimbawa ng Container App | [Tingnan ang Code](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Advanced na Halimbawa | [Tingnan ang Code](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Masalimuot na Implementasyon | [Tingnan ang Code](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Halimbawa ng Container | [Tingnan ang Code](./04-PracticalImplementation/samples/typescript/README.md) |

## Mahahalagang kaalaman sa background

Ang MCP ay isang protocol: isang pinagsasaluhang hanay ng mga panuntunan para sa pagpapalitan ng impormasyon. Ang MCP **host** ay isang application na namamahala sa mga pakikipag-ugnayan sa isang modelo at lumilikha ng MCP **client** para sa bawat MCP **server** na kinokonektahan nito. Iisang server lang ang kinakausap ng bawat client. Naglalantad ang mga server ng mga kakayahan gaya ng mga tool, resource, at prompt. Hindi ang modelo mismo ang MCP client.

## Tulong at mga mapagkukunan

- Gamitin ang [gabay sa pag-aaral](./study_guide.md) para sa biswal na mapa at mga iminumungkahing landas sa pag-aaral, ang [talasalitaan](./00-Introduction/glossary.md) para sa mga di-pamilyar na termino, at ang [talaan ng mga pagbabago](./changelog.md) para sa mga update sa kurikulum.
- Sumali sa [Discord ng Microsoft Foundry](https://discord.gg/nTYy5BXMWG) para talakayin ang MCP, o bisitahin ang [Forum ng mga Developer ng Microsoft Foundry](https://aka.ms/foundry/forum) para magbigay ng feedback tungkol sa produkto at mag-ulat ng mga error.
- Tingnan ang [dokumentasyon ng MCP](https://modelcontextprotocol.io/) at ang [komunidad ng MCP](https://modelcontextprotocol.io/community/communication).

### Suporta sa maraming wika

#### Mga salin na pinananatili sa tulong ng [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabe](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Tsino (Pinasimple)](../zh-CN/README.md) | [Tsino (Tradisyonal, Hong Kong)](../zh-HK/README.md) | [Tsino (Tradisyonal, Macau)](../zh-MO/README.md) | [Tsino (Tradisyonal, Taiwan)](../zh-TW/README.md) | [Kroat](../hr/README.md) | [Tseko](../cs/README.md) | [Danish](../da/README.md) | [Olandes](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [Pranses](../fr/README.md) | [Aleman](../de/README.md) | [Griyego](../el/README.md) | [Hebreo](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italyano](../it/README.md) | [Hapones](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreano](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polako](../pl/README.md) | [Portuges (Brazil)](../pt-BR/README.md) | [Portuges (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Ruso](../ru/README.md) | [Serbiano (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Espanyol](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](./README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turko](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

> **Mas gustong i-clone nang lokal?**
>
> May mga salin sa mahigit 50 wika ang repositoryong ito, kaya malaki ang idinadagdag nito sa laki ng ida-download. Para mag-clone nang walang mga salin, gamitin ang sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Makukuha mo rito ang lahat ng kailangan para matapos ang kurso, sa mas mabilis na pag-download.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Pagtulong sa Komunidad ng mga Nag-aaral

Lalong napapabuti ang kurikulum na ito sa tulong ng mga kontribusyon ng mga mag-aaral na tulad mo! Mag-ayos ka man ng maling baybay, magmungkahi ng mas malinaw na paliwanag, o magdagdag ng bagong halimbawa, nakatutulong ang mga kontribusyon mo para magtagumpay ang iba pang baguhan.

Salamat sa Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) sa pag-aambag ng mga halimbawa ng code.

Idinisenyo ang proseso ng pag-aambag upang maging magiliw at nakatutulong. Karamihan sa mga kontribusyon ay nangangailangan ng Contributor License Agreement (CLA), ngunit gagabayan ka ng mga automated na tool nang maayos sa proseso.

## 📜 Pag-aaral na Open Source

Makukuha ang buong kurikulum na ito sa ilalim ng MIT [Lisensya](../../LICENSE), kaya malaya mo itong magagamit, babaguhin, at ibabahagi. Sinusuportahan nito ang aming misyon na gawing madaling makuha ng mga developer saanman ang kaalaman tungkol sa MCP.
## 🤝 Mga Alituntunin sa Pag-aambag

Tumatanggap ang proyektong ito ng mga kontribusyon at mungkahi. Karamihan sa mga kontribusyon ay nangangailangan ng pagsang-ayon mo sa isang
Contributor License Agreement (CLA) na nagsasaad na may karapatan kang ipagkaloob, at talagang ipinagkakaloob mo sa amin, ang
mga karapatang gamitin ang iyong kontribusyon. Para sa mga detalye, bisitahin ang <https://cla.opensource.microsoft.com>.

Kapag nagsumite ka ng pull request, awtomatikong tutukuyin ng isang CLA bot kung kailangan mong magsumite ng
CLA at wastong lalagyan ng kaukulang impormasyon ang PR (hal., pagsusuri ng status, komento). Sundin lamang ang mga tagubilin
na ibinigay ng bot. Isang beses mo lang itong kailangang gawin para sa lahat ng repo na gumagamit ng aming CLA.

Pinagtibay ng proyektong ito ang [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/).
Para sa higit pang impormasyon, tingnan ang [FAQ para sa Code of Conduct](https://opensource.microsoft.com/codeofconduct/faq/) o
makipag-ugnayan sa [opencode@microsoft.com](mailto:opencode@microsoft.com) kung mayroon ka pang mga tanong o komento.

---

*Handa ka na bang simulan ang paglalakbay mo sa MCP? Magsimula sa [Modyul 00 - Panimula sa MCP](./00-Introduction/README.md) at gawin ang mga unang hakbang mo sa mundo ng pagbuo gamit ang Model Context Protocol!*



## 🎒 Iba pang Kurso
Gumagawa rin ng iba pang kurso ang aming team! Tingnan ang:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j para sa mga Baguhan](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js para sa mga Baguhan](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain para sa mga Baguhan](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Mga Agent
[![AZD para sa mga Baguhan](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI para sa mga Baguhan](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP para sa mga Baguhan](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Mga AI Agent para sa mga Baguhan](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serye tungkol sa Generative AI
[![Generative AI para sa mga Baguhan](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generative AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generative AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generative AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Pangunahing Pag-aaral
[![ML para sa mga Baguhan](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Data Science para sa mga Baguhan](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI para sa mga Baguhan](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cybersecurity para sa mga Baguhan](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Web Development para sa mga Baguhan](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT para sa mga Baguhan](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Pagbuo ng XR para sa mga Baguhan](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serye tungkol sa Copilot
[![Copilot para sa AI Pair Programming](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot para sa C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Pakikipagsapalaran sa Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->