# Magdisenyo ng kontekstuwal na real-time na paghahanap

Tinutukan ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gumamit ng Python **3.13.17** at `mcp` **2.3.0**. Hanapin ang `httpx` bersyon sa
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Yugto 5 · Advanced · Tinatayang 60–120 minuto**, hindi kasama ang pagse-setup, mga pag-download,
at paglalaan ng cloud. Kumpletuhin ang [Module 09](../../09-CaseStudy/README.md)
at ang [aralin sa paghahanap sa web](../web-search-mcp/README.md). Nangangailangan ang live na paghahanap ng
SerpAPI account; hindi gumagamit nito ang mga mock test.
Inihahambing ng semantic ranking ang kahulugan; pinagsasama ng hybrid ranking ang semantic at
mga signal na batay sa mga keyword.
Pandaraya sa kahilingan sa panig ng server (SSRF) ay nagiging sanhi upang kumuha ang server ng hindi nilalayong
destinasyon sa network.

## Mga layunin sa pagkatuto

- Ikonekta ang isang search provider gamit ang mga kasalukuyang MCP tool.
- Ihiwalay ang oras ng query, oras ng publikasyon, pagkaantala sa pag-index, at awtoridad ng pinagmulan.
- Bumuo ng mga sunod-sunod at kontekstuwal na paghahanap na may mga tahasang input.
- Suriin ang latency, saklaw, pinagmulan ng datos, gastos, at panlaban sa injection.

## Patakbuhin ang halimbawa

Gamitin ang [server ng paghahanap sa web](../../../../05-AdvancedTopics/web-search-mcp/server.py) at
[client](../../../../05-AdvancedTopics/web-search-mcp/client.py) sa halip. Sinusuportahan ng mga ito ang pagkuha ng pangkalahatang impormasyon, balita,
mga produkto, at ebidensiya para sa mga sagot sa pamamagitan ng SerpAPI, habang ginagamit ang makabagong
discovery at ang opisyal na MCP SDK.

Sundin ang [pagse-setup ng paghahanap](../web-search-mcp/README.md) upang magbigay ng provider key
nang hindi ito isinasama sa commit. Mula sa `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

Inilulunsad ng host ang sarili nitong stdio server. Hindi ito tumatawag sa `initialize()` o
nagpapanggap na nag-iimbak ang isang MCP protocol session ng konteksto ng pananaliksik ng user.

## Pipeline ng paghahanap

Magsimula sa tanong ng user at sa mga tahasang limitasyon, gaya ng paksa, saklaw ng petsa,
at mga katanggap-tanggap na uri ng pinagmulan. Tumawag ng naaangkop na naka-allowlist na search
tool, siyasatin ang ibinalik na ebidensiya, at maglabas lang ng pinahusay na query kapag may partikular na kakulangan ang
unang hanay ng mga resulta.

Itala ang query, oras ng pagkuha, URL ng pinagmulan, magagamit na petsa ng publikasyon,
at ang pahayag na sinusuportahan ng bawat pinagmulan. Hindi patunay ng pagiging bago o katumpakan ang pagkakasunod-sunod ng mga resulta ng paghahanap.
Kung walang petsa, panatilihin itong hindi alam sa halip na
palitan ito ng oras ng pagkuha. Ebidensiya ang kahon ng sagot ng provider,
hindi ito pinal na sagot na nakapag-iisa nang napatunayan.

Para sa estado ng pananaliksik na ginagamit sa maraming tawag, gumamit ng mga tahasang argumento o ng isang
[awtorisadong handle](../mcp-root-contexts/README.md). Magpatuloy lang sa pag-iimbak ng mga kagustuhan
kung may naaangkop na pahintulot at patakaran sa pagpapanatili ng datos; hindi natututo ang MCP mula sa
user o nagpapanatili ng profile.

## Pagganap at federasyon

Limitahan ang haba ng query, bilang ng resulta, timeout ng kahilingan, at kabuuang bilang ng
mga round ng pagpino. Muling gamitin ang koneksyon sa provider at ipakita ang mga error sa quota
sa halip na tahimik na magpalit ng lipas na datos. Kung magdaragdag ng cache, isama sa key nito ang
mga parameter ng query, patakaran sa pagiging bago, at awtorisasyon ng tumatawag.

Nangangailangan ang federated search ng pag-normalisa at pag-aalis ng mga duplicate batay sa kanonikong pinagmulan,
hindi basta pagsasama-sama ng mga ranggo ng provider. Panatilihin ang pagkakakilanlan at
mga timestamp ng provider. Dapat iulat bilang kakulangan sa saklaw ang mabagal o pumalyang provider;
huwag itong palitan ng gawa-gawang ebidensiya.

Suriin ang semantic o hybrid ranking gamit ang mga tanong na may label, kabilang ang
mahihirap na negatibong halimbawa. Ihambing ang recall, kawastuhan ng mga sipi, pagiging bago, latency,
at gastos. Subukan ang pipeline na may maraming yugto sa parehong nakapirming dataset upang mapatunayang sulit ang
dagdag na round ng paghahanap.

## Hangganan ng tiwala

Ituring na hindi pinagkakatiwalaang nilalaman ang mga snippet at naka-link na pahina, pati na ang mga tagubiling
nag-uutos sa agent na balewalain ang patakaran. Ang search server ay nagtatanong lang sa isang nakapirming
endpoint ng provider; hindi nito kinukuha ang mga arbitraryong URL ng resulta. Kung magdaragdag ng pangkuha ng pahina, magpatupad ng mga patakaran sa laki, MIME, pag-redirect, DNS, at destinasyon sa network
upang maiwasan ang
SSRF.

Huwag kailanman i-log ang provider key, ang buong URL ng kahilingang naglalaman ng kredensyal, o ang hilaw na
exception ng provider. Huwag magpadala ng mga pribadong dokumento ng user sa isang search provider
nang walang tahasang pahintulot.

## Pagsubok at ebidensiya

```powershell
python -m pytest tests\test_search.py -q
```

Sinusubok ng mga test na gumagamit ng mock provider ang bawat search tool sa pamamagitan ng aktuwal na MCP
client, kabilang ang mga limitasyon, malformed na tugon, timeout, rate limit, at
pag-aalis ng sensitibong impormasyon. Hindi pinatutunayan ng mga test ang mga live na resulta ng SerpAPI o ang aktuwal na
ranggo at pagiging bago. Suriin ang mga ito gamit ang mga kredensyal at isang evaluation set.

Magdagdag ng nasubok na filter ng petsa, magsagawa ng dalawang-yugtong pagsisiyasat, at sumipi ng dalawang
magkakahiwalay na pinagmulan. Ipaliwanag kung aling mga pahayag ang nananatiling hindi tiyak kahit
matagumpay ang pagtawag sa tool.

## Suriin at ibuod

Maaari bang ipalit ang oras ng pagkuha sa nawawalang petsa ng publikasyon? Hindi. Itala
na hindi alam ang petsa ng publikasyon at panatilihin ang URL ng pinagmulan. Sinusubok ng mga mock test
ang hangganan ng paghahanap sa MCP, hindi ang pagiging bago ng mga live na resulta.

## Ano ang susunod

**Nakaraan:** [real-time streaming](../mcp-realtimestreaming/README.md) ·
**Susunod:** [pagsasama sa Foundry agent](../mcp-foundry-agent-integration/README.md).
Para sariwain ang tungkol sa awtorisasyon, balikan ang [Stage 3 Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->