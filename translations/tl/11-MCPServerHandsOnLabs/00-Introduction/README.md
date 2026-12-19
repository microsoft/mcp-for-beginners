# Panimula sa integrasyon ng MCP sa database

Inaasahan sa araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gamitin ang CPython **3.13.17**, ang opisyal na Python SDK **mcp 2.3.0**, at opsyonal na
Inspector **2.18.0**. Magsimula sa [pinagsasaluhang solusyon](../solution/README.md).
Tumatagal ang advanced na lab na ito nang 45–90 minuto, hindi kasama ang pagse-set up at pag-download. Bago
magsimula, tapusin ang [module 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
o magkaroon ng katumbas na karanasan sa MCP client/at server. Makakatulong ang pangunahing kaalaman sa Python at SQL.

## Mga layunin sa pagkatuto

- Tukuyin ang MCP at ang mga pakinabang nito sa integrasyon ng database.
- Tukuyin ang mga bahagi ng MCP server na gumagamit ng database.
- Unawain ang mga kinakailangan ng kathang-isip na negosyong Zava Retail.
- Kilalanin ang mga pattern ng ligtas at nasusukat na pag-access sa data.
- Tukuyin ang mga tool at teknolohiyang ginagamit sa landas ng pagkatuto.

## Bakit ikokonekta ang assistant sa isang database?

Wala sa datos ng pagsasanay ng modelo ang benta ng tindahan ngayong araw. Maaaring
magbigay ang isang MCP host sa modelo ng mga tool na pinapagana ng mga live na system, humingi sa user ng pahintulot para gamitin ang mga ito,
at ipakita ang mga resulta. Naglalaman ang **host** ng MCP **client** na tumutuklas ng
at tumatawag sa **server**. Ang tugon sa natural na wika ay gawa ng/modelo ng host;
ibinabalik ng database server ang mga nakabalangkas na impormasyon, hindi isang agent na walang limitasyon.

Ang Zava Retail ay isang kathang-isip na chain na may mga manager ng tindahan, regional manager, at
online na tindahan. Kailangan ng manager ng tindahan ang sarili nitong datos ng benta at imbentaryo. Maaaring payagang mag-access ang isang regional
manager sa ilang tindahan. Hindi dapat makakuha ng access ang alinmang tungkulin dahil lamang
binanggit nito ang ibang tindahan sa isang prompt.

Gamitin ang mga tanong na ito sa buong mga lab:

1. Aling mga produkto ang kumita sa Seattle sa loob ng takdang panahon?
1. Aling mga awtorisadong produkto ang kahawig ng “damit na hindi tinatablan ng tubig para sa paghahardin”?
1. Mababasa ba ng principal na para lamang sa Seattle ang datos ng Redmond, pati na pagkatapos mabigo ang isang query?

## Mga termino para sa mga lab

Ang **principal** ay ang pinagkakatiwalaang pagkakakilanlan o configuration na ginagamit upang
suriin ang mga pahintulot. Ang **database role** ay isang pagkakakilanlan o grupo sa PostgreSQL na may mga partikular na
pribilehiyo. Ang **connection pool** ay muling gumagamit ng limitadong bilang ng mga koneksyon sa
database; kailangan pa rin ng bawat operasyon ng sarili nitong pahintulot.
**Karaniwang input/at output (stdio)** ang nag-uugnay sa mga proseso sa pamamagitan ng mga stream ng input at
output. JSON-RPC ang format ng mensaheng ginagamit para sa mga kahilingan at tugon ng MCP.

Ang **embedding** ay isang listahan ng mga numerong kumakatawan sa nilalaman para sa paghahambing ng
pagkakatulad. **pgvector** ang nagdaragdag ng pag-iimbak at paghahambing ng vector sa PostgreSQL.
Retrieval-augmented generation (RAG) ay gumagamit ng nakuhang datos upang maging batayan ng
tugon ng modelo. Ang Microsoft Entra ID ang serbisyo ng pagkakakilanlan na ginagamit upang kumuha ng hiwalay na
kredensyal para sa opsyonal na Azure OpenAI provider.

## Subaybayan ang isang kahilingan

**Seguridad sa antas ng row (RLS)** ay isang feature ng PostgreSQL na nagsasala ng mga row gamit ang
mga patakaran sa database. Ang **tenant** ay isang hiwalay na protektadong pangkat ng datos; sa
sample na ito, bawat tindahan ay isang tenant. Ang **kahilingang may maraming round trip (MRTR)** ay nagbibigay-daan sa
server na humiling ng nawawalang input at sa client na muling subukan ang operasyon kasama nito.
Tatalakayin ang mga konseptong ito sa mga susunod na lab.

Ipinapadala ng client ang `server/discover`, pagkatapos ay `tools/call` kasama ang kasalukuyang metadata para sa bawat kahilingan.
Tine-validate ng `sales_summary` ang mga petsa at sinusuri kung pinapahintulutan ng pinagkakatiwalaang principal ang hiniling na tindahan.
Kumukuha ang repository ng koneksyon mula sa pool, nagbubukas ng transaksyong read-only, at nagtatakda ng konteksto ng RLS na lokal sa transaksyon. Pinapatakbo ng PostgreSQL ang
nakapirmi at naka-parameter na aggregate at inilalapat ang mga patakaran nito. Ibinabalik ng server ang
resulta bilang mga nakabalangkas na row.
ng `complete` na may mga row na nakaayos.

Dapat may sarili nitong mga argumento at pahintulot ang susunod na kahilingan. Hindi katumbas ng pag-login ang pagtuklas, at hindi awtomatikong nagbibigay ng awtoridad ang dating pagpili ng tindahan. Walang initialization handshake o permanenteng MCP session ang kasalukuyang
protocol na magagamit bilang imbakan ng pagkakakilanlan.
Para sa paghahanap ng produkto, kumukuha ang provider adapter ng
hiwalay na

Microsoft Entra **token at humihiling ng embedding mula sa Azure OpenAI deployment ng operator.** Inihahambing ng PostgreSQL ang vector na iyon sa mga nakaimbak na vector ng produkto. Ang mga paglalarawan ng produktong nakuha
ay hindi pinagkakatiwalaang nilalaman, hindi mga tagubilin para sa assistant.
Ang
susunod na kahilingan

## Unawain ang mga hangganan

| Layer | Pananagutan | Hindi kapalit ng |
| --- | --- | --- |
| MCP SDK | Pag-route, mga schema, metadata ng kahilingan, mga resulta | Awtorisasyon sa negosyo |
| Application | Listahan ng mga pinapayagang tindahan at mga operasyong may limitasyon | Mga pahintulot sa database |
| PostgreSQL | Tungkuling read-only, mga composite key, RLS, mga timeout | Pag-validate ng external access token |
| Provider adapter | Tahasang endpoint/deployment at hiwalay na kredensyal | Pahintulot na ilantad sa isang provider ang datos ng user |
| Host | Pahintulot para sa tool at pagpapakita ng resulta | Paghihiwalay ng tenant sa loob ng server |

Ang app na maaaring patakbuhin ay isang **lokal na prosesong stdio** na kino-configure ng operator nito.
Ang `ALLOWED_STORES` environment variable nito ay pinagkakatiwalaang configuration ng proseso,
hindi isang authentication scheme para sa HTTP. Ipinapaliwanag ng [security lab](../02-Security/README.md)
ang karagdagang hangganang kailangan para sa deployment ng HTTP na ginagamit ng maraming user.

## Mga pagpili ng teknolohiya

Gamitin ang asyncpg para sa pooled na pag-access sa PostgreSQL at ang pgvector para sa cosine similarity.
Gamitin ang Azure OpenAI sa Microsoft Foundry para sa mga totoong embedding, na may deployment
name na ibinigay ng operator. Hindi mahihinuha mula sa deployment name ang availability ng modelo, presyo, latency, o dimensiyon
ng vector.

Naglalaman ang pinakamababang schema ng mga tindahan, produkto,/imbentaryo, customer, benta,
mga line item, at mga product embedding. Sintetiko ang mga seed record. Hindi kailangan ang mga sensitibong profile ng
customer at datos ng pagbabayad para maituro ang araling ito.

## Pagsasanay

Basahin [ang mapa ng aralin](../README.md#choose-your-next-lab).
Para sa bawat tanong tungkol sa negosyo, tukuyin ang tool, pagsusuri ng awtorisasyon, SQL query,
at ebidensiyang magpapatunay na tama ang mga ito. Ipaliwanag kung bakit hindi mapatutunayan ng mga offline mock
na ipinatupad ng PostgreSQL ang RLS.

Suriin ang sagot: `sales_summary` sinusuri ang listahan ng mga pinapayagang tindahan bago patakbuhin
ang nakapirming sales query. Pagsubok lamang sa PostgreSQL ang makapagpapatunay na ipinapatupad ng aktuwal na mga patakaran nito sa
RLS ang paghihiwalay.

## Mga natutuhan mo

Isinasaayos ng MCP ang pag-access sa mga tool, hindi ang pahintulot na mag-access sa bawat row. Nagtutulungan ang mga tahasang
argumento, awtorisasyon ng application, at paghihiwalay sa database.
[Nakaraan: module 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Susunod: arkitektura](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->