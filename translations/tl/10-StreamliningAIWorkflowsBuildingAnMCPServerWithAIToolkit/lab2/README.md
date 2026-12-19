# Lab 2: Ikonekta ang browser agent sa makabagong MCP tools

Bumuo ng browser automation agent na tumutuklas ng mga tool at nagna-navigate sa isang page gamit ang
Playwright, at opsyonal na nagpapadala ng mga resulta ng tool sa isang Microsoft Foundry model.
Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Antas:** Katamtaman. **Tagal:** 45–90 minuto, hindi kasama ang pagse-set up, pag-download,
at paglalaan ng mga resource sa cloud.

## Mga layunin sa pagkatuto

- Ipaiba ang agent host, MCP client, server, at API ng model provider.
- Tuklasin ang mga kakayahan ng server nang hindi ginagamit ang lumang initialization handshake.
- Mag-navigate sa isang page at kumuha ng nakikitang content gamit ang aktuwal na headless browser.
- I-convert ang mga naka-type na MCP tool schema at resulta bilang mga mensahe para sa model provider.
- Limitahan ang mga pahintulot, gastos, at loop ng pagtawag sa tool.

## Mga kinakailangan

Kumpletuhin ang [Lab 1](../lab1/README.md), pagkatapos ay i-install ang CPython **3.13.17**.
Itinatakda ng sample ang bersyon ng MCP SDK sa **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
at opsyonal na debugpy **1.8.22**. Makikita sa
ang mga command sa pag-install, dalawang transport, at mga test. [sample na puwedeng patakbuhin](code/README.md).

## Paano gumagana ang browser tool

Ang [browser server](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) ay gumagamit ng Python SDK at bumabalot sa
Chromium API ng Playwright. Kinokontrol ng Playwright ang browser mula sa Python. Ang
nag-iisang tool ng server nito, `inspect_lesson_page`, ay naglo-load ng naka-bundle na page
sa pamamagitan ng pagharang sa mga request gamit ang Playwright;
ina-abort ang lahat ng iba pang request ng browser. Hindi kailangan ang account, pag-scrape ng website, pag-upload ng file, o pagbabago sa totoong site.
Sadyang nilimitahan ang saklaw ng browser adapter na ito; hindi ito kapalit
ng bawat tool sa panlabas na proyekto ng Playwright MCP.

## Patakbuhin at suriin ang agent

1. Sundin ang [pagse-set up ng sample](code/README.md#install-and-run) at patakbuhin ang `agent.py`
   nang walang `--model`.
2. Hanapin ang `MCP 2026-07-28` at `"resultType": "complete"` sa output.
   Ang nakaayos na resulta ay may pamagat na `MCP browser lesson` at tatlong
   heading: `Browser automation with MCP`, `Discover`, at `Inspect`.
3. Ihambing ang ibinalik na teksto sa [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Baguhin ang
   teksto sa lokal mong kopya, patakbuhin muli ang agent, at tingnan ang nagbagong output.
   Ibalik sa orihinal ang teksto pagkatapos.

Buksan ang [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Itinatakda ng koneksyon ang
`mode="2026-07-28"` at ipinapadala ang `client.session.send_discover("2026-07-28")`
nang tahasan, pagkatapos ay bineberipika at ginagamit ang tugon. Hindi sapat na patunay ng tugon mula sa server ang naka-cache o sintetikong resulta ng pagtuklas.
bunga ng pagtugon ng server.
Itinatatak ng SDK ang bersyon ng protocol at mga kakayahan ng client sa bawat request;
walang initialization handshake o implicit na protocol session.

Inililista ng integrasyon ng model ang mga tool, ipinapasa ang bawat isa `input_schema` sa provider,
itinatala ang mga ID ng tool call ng assistant, tinatawag ang napiling tool, at ibinabalik ang
buong nakaayos na resulta sa katugmang mensahe ng tool. Tahasang nagkakaroon ng error ang mga hindi kilalang tool at
maling format na argumento. Nililimitahan ng walong round ng model ang loop.

## Ikonekta ang isang model o visual host

Ang [opsyonal na landas ng model](code/README.md#optional-microsoft-foundry-inference)
ay gumagamit ng Azure OpenAI sa API ng Microsoft Foundry Models. `/openai/v1/` Ilagay ang
sarili mong pangalan ng deployment sa pamamagitan ng `AZURE_OPENAI_DEPLOYMENT`. Ang pagpapatakbo gamit ang `--model`
ay nangangahulugang pumapayag ka sa mga gastos sa inference; walang inference sa default na pagpapatakbo.

Para sa desktop visual host, simulan ang `browser_server.py http` at magdagdag ng custom na
Streamable HTTP server sa `http://127.0.0.1:3001/mcp`. Gamitin ang
[Inspector 2.18.0](../inspector/README.md) o bersyon ng Toolkit na sumusuporta sa
kasalukuyang protocol. Huwag piliin ang lahat ng tool mula sa panlabas na katalogo para lamang
mapagana ang koneksyon. Beripikahin ang pagtuklas at paganahin lamang ang tool na kailangan
para sa pagsasanay na ito.

Kung ipinapadala pa rin ng host ang `initialize`, hindi nito napapatunayan ang kasalukuyang landas ng protocol ng lab na ito.
Gamitin ang naka-pin na Python client sa halip na tahimik na mag-downgrade.
Hindi maa-access ng mga agent na naka-host sa remote na Foundry ang loopback endpoint na ito.

## Subukan at magnilay

Mula sa direktoryo ng module, gamitin ang [kumpletong test command](../README.md#install-and-test-the-complete-module).
Pinapatakbo ng browser test ang aktuwal na Chromium sa naka-bundle na fixture; gumagamit ang mga test ng provider ng aktuwal na OpenAI SDK na may mga naka-type na tugon sa HTTP at aktuwal na pagruruta ng MCP tool.
Walang ginagamit na kredensyal sa cloud.
Walang nagagamit na kredensyal sa cloud.

Ipaliwanag kung aling hangganan ang pumipigil na maging mga tagubilin ang content ng page,
kung bakit walang arbitraryong parameter ng URL ang tool na ito, at kung paano nagkakaiba ang mga
`resultType`/`structuredContent` field sa mga mensahe ng chat ng provider.

**Suriin:** Tinatanggap ng model ang teksto ng page bilang hindi pinagkakatiwalaang data ng tool, samantalang nililimitahan ng
server ang pag-navigate sa naka-bundle nitong page. Inilalarawan ng resulta ng MCP ang
tool call; taglay ng mga mensahe ng provider ang pag-uusap at tugon ng tool.
Hindi sapat na pananggalang ang mga tagubilin ng model lamang.

Kung wala ang Chromium, patakbuhin muli ang command sa pag-install ng browser sa kapaligiran ng sample.
Para sa mga error sa koneksyon o provider, tingnan ang
[pag-troubleshoot ng sample](code/README.md#troubleshooting).

Nakatuklas ka ng server at nagsuri ng page na may limitadong saklaw. Bumalik sa
ang [nakaraang aralin: Lab 1](../lab1/README.md), o magpatuloy sa
[Lab 3: Bumuo at mag-debug ng weather server](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->