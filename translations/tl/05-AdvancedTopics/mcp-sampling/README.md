# Direktang tumawag sa isang modelo

Ang araling ito ay para sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gumamit ng Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, at
`azure-identity` **1.27.1**, naka-pin sa [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Yugto 5 · Advanced · Tinatayang 60–120 minuto**, hindi kasama ang pag-setup, pag-download,
at paglalaan ng cloud. Kumpletuhin ang [Module 09](../../09-CaseStudy/README.md)
at ihanda ang [lokal na kapaligiran sa pagsubok](../README.md#run-and-validate).
Nagbibigay ang isang model provider ng serbisyong lumilikha ng mga tugon ng modelo.
Ang Responses API ang interface ng provider na ginagamit dito para humiling ng pagbuo ng tugon.

## Mga layunin sa pagkatuto

- Pumili ng mga parameter sa pagbuo ng tugon para sa pagkuha ng impormasyon, pagpapaliwanag, at brainstorming.
- Magtakda ng mga limitasyon sa laki ng input, laki ng output, latency, at gastos.
- Direktang makipag-integrate sa isang provider sa halip na gamitin ang hindi na sinusuportahang MCP Sampling.
- Ihiwalay ang mga layunin sa reproducibility sa mga garantiyang hindi maibibigay ng isang model service.
- Panatilihing hiwalay sa hindi pinagkakatiwalaang input ng modelo ang pag-apruba ng tao at mga kredensyal ng provider.

## Arkitektura

Ang [server ng pagbuo ng tugon](../../../../05-AdvancedTopics/samples/generation_server.py) ay naglalantad ng isang `generate`
tool sa pamamagitan ng opisyal na MCP SDK. Tinatawag nito ang naka-configure na Microsoft Foundry
model deployment sa pamamagitan ng Responses API na katugma sa OpenAI. Dinadala ng MCP
ang kahilingan at resulta ng tool; hindi nito pinipili o pinapatakbo ang modelo.

| Gawain | Antas ng reasoning | Pinakamaraming output token |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Mga preset ito ng application, hindi mga field ng MCP o mga parameter ng modelo na sinusuportahan ng lahat ng modelo
ng mga parameter. Ginagamit ng halimbawang ito ang GPT-5 reasoning effort sa pamamagitan ng Responses API;
pumili ng deployment na sumusuporta sa pareho. Maaaring tumaas ang latency at
paggamit ng reasoning token kapag mas mataas ang effort. Kasama sa `max_output_tokens` limitasyon ang reasoning at
nakikitang output, kaya maaaring hindi kumpleto ang tugon kung masyadong mababa ang nakalaang budget.
Dapat malinaw na magpalabas ng error ang mga hindi sinusuportahang parameter; huwag tahimik na muling sumubok sa ibang
modelo o mag-alis ng mga kontrol.

Kinokontrol ng reasoning effort kung gaano karami ang pangangatwiran ng modelo; hindi ito kontrol sa randomness
at **hindi nito ginagarantiyang deterministiko ang output**. Bersyon ng provider
Maaaring magbago ang mga tugon dahil sa mga pagbabago sa bersyon, imprastraktura, at mga operasyong hindi deterministiko.
I-pin ang bersyon ng deployment kung sinusuportahan ito, itala ang mga input sa pagsusuri at mga identifier ng provider,
at ihambing ang mga sukatan ng kalidad sa halip na mangakong eksaktong byte ang magiging
reproduksiyon.

## Patakbuhin gamit ang iyong deployment

Maaaring magkaroon ng singil kapag tinawag ang naka-configure na modelo; gumamit ng awtorisadong deployment
at magtakda ng budget.

Mula sa `05-AdvancedTopics`, i-install ang mga naka-pin na kinakailangan, mag-sign in gamit ang
`az login`, at itakda ang endpoint at **ang aktuwal na pangalan ng iyong deployment**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Dapat HTTPS ang endpoint at magtapos sa `/openai/v1/`. `DefaultAzureCredential`
kumukuha ng token para sa Foundry service; walang API key o access token ng user na
inilalagay sa argumento ng tool. Ibigay lamang ang kinakailangang pahintulot sa pagtawag ng modelo.
Patakbuhin ang prosesong ito na stdio mula sa isang MCP host, o i-configure ang host para ilunsad ito.
Huwag magpadala ng mga malayang isinusulat na prompt na may mga kredensyal o personal na data.

Tinitiyak ng server ang haba ng input at ang enum ng gawain, ipinapasa ang tahasang
deployment at preset na may limitasyon, at tinatanggihan ang mga hindi kumpleto o walang laman na tugon ng provider.
Nagiging mga pagkabigo ng MCP tool ang mga error ng provider sa halip na mga sagot na inimbento.
Suriin ang patakaran sa error at muling pagsubok bago magdagdag ng mga awtomatikong muling pagsubok sa
isang operasyong may bayad.

## Subukan nang walang access sa cloud

```powershell
python -m pytest tests\test_providers.py -q
```

Gumagamit ang mga pagsubok ng mock provider at sinusuri ang aktuwal na mga parameter ng kahilingan sa SDK,
paghawak sa mga hindi kumpletong tugon, at pagpapasa ng mga error. Hindi sinusubok ng mga ito ang aktuwal na
pagbuo ng tugon sa Foundry, na nangangailangan ng naka-configure na deployment at mga kredensyal.
Hindi pinatutunayan ng mga mock na pagsubok ang pagkakaroon ng serbisyo sa rehiyon, suporta ng modelo, o
awtorisasyon sa aktuwal na paggamit.

## Kontrol ng tao

Hindi nangangahulugan ng pahintulot ang mga setting ng pagbuo ng tugon, at hindi libre ang pagtawag sa modelo. Paghiwalayin ang tatlong
bagay na ito:

| Usapin | Kung saan ito itinuturo |
| --- | --- |
| **Gastos**: limitahan ang mga token, latency, concurrency, at gastos sa provider | [Pag-scale: mga limitasyon sa gastos ng provider](../mcp-scaling/README.md) at ang mga preset sa itaas |
| **Pahintulot**: aprubahan bago magpadala ng mga mensahe, gumastos ng pera, o magbago ng data ang isang tool | [Kasanayan sa seguridad: suriin ang kahilingan ng tool](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Kulang na input**: kailangan ng server ng hindi sensitibong halaga mula sa user | [3.18 na mga kahilingan na may maraming round-trip](../../03-GettingStarted/18-multi-round-trip/README.md) |

Gamitin lamang ang 3.18 para kunin ang kulang na input. Ibinabalik ng server ang
`resultType: "input_required"` kasama ang kahilingan sa elicitation, at
muling sinusubukan ng client ang orihinal na tawag gamit ang sagot ng user. Input ang sagot na iyon, hindi
pag-apruba para gumastos ng pera, at hindi ito MCP Sampling: direktang tinatawag ng araling ito ang
model provider mismo.
Gumamit ng stderr o OpenTelemetry para sa mga log ng operasyon; kung pinamamahalaan mo ang protocol
logging, sundin ang antas ng log na itinakda ng tumatawag para sa bawat kahilingan
`io.modelcontextprotocol/logLevel` at huwag maglabas ng protocol log kapag wala ito.

## Pagsasanay

Magdagdag ng nasubok na preset para sa pagbubuod na may mas maliit na output budget. Suriin
ito gamit ang parehong mga input na ginamit sa `explain`, sukatin ang latency at kalidad ng sagot, at
itala ang bersyon ng deployment. Ipaliwanag kung bakit hindi garantiya ng kawastuhan o determinismo ang pagbabago sa
reasoning effort.

## Paalala tungkol sa legacy

Hindi na sinusuportahan ang MCP Sampling sa `2026-07-28`; dapat direktang tumawag sa
mga API ng provider ang mga bagong implementasyon. Sa pagpapanatili ng compatibility, ang mga kahilingan sa sampling
ay dapat gumamit ng MRTR sa halip na mga hindi hinihinging `sampling/createMessage` tawag. Huwag magdagdag ng kakayahan sa
sampling sa halimbawa.

## Suriin at ibuod

Kung itatakda ang reasoning effort sa `none` ginagarantiyahan ba nito ang parehong sagot sa bawat pagkakataon?
Hindi. Maaari pa ring mag-iba ang output ng deployment at provider. Dinadala ng MCP ang
kahilingan ng tool; ang naka-configure na provider ang bumubuo ng tugon at dapat nitong ipatupad
ang sarili nitong mga kontrol sa access at gastos.

## Mga sanggunian

- [Mga hindi na sinusuportahang feature](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Endpoint ng Foundry na katugma sa OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Ano ang susunod

**Nakaraan:** [routing](../mcp-routing/README.md) ·
**Susunod:** [scaling](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->