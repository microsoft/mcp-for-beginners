# Ibalik ang multimodal na nilalaman ng MCP

Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gamitin ang Python **3.13.17** at `mcp` **2.3.0**, naka-pin sa
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Yugto 5 · Advanced · Tinatayang 60–120 minuto**, hindi kasama ang pag-setup, mga download,
at provisioning sa cloud. Kumpletuhin ang [Module 09](../../09-CaseStudy/README.md),
pagkatapos ay ihanda ang [lokal na test environment](../README.md#run-and-validate).
Pinagsasama ng multimodal na nilalaman ang mga format gaya ng teksto, mga larawan, at audio.
Tinutukoy ng MIME type ang format ng nilalaman, gaya ng `image/png`.
Ang server-side request forgery (SSRF) ay nagiging sanhi upang kumuha ang server ng hindi nilalayong
destinasyon sa network.
Ang pulse-code modulation (PCM) ay kumakatawan sa tunog bilang sunod-sunod na digital sample.

## Mga layunin sa pagkatuto

- Ihiwalay ang transportasyon ng larawan/at audio sa pagsusuri o pagbuo ng modelo.
- Magbalik ng maraming content block na may magkakaibang uri mula sa iisang tool.
- Panatilihin ang mga MIME type at patunayan ang laki at pinagmulan ng payload.
- Magdisenyo ng naa-access na alternatibong teksto para sa output na hindi teksto.

## Patakbuhin ang halimbawa

Ang `media_preview` tool sa [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
ay nagbabalik ng aktuwal na `CallToolResult` na naglalaman ng teksto, PNG na naka-encode sa base64, at
maikling PCM WAV. Isinasaayos ng SDK ang `mimeType` at ang kinakailangang
`resultType: "complete"` field.

Ang media ay tahasang **synthetic**: isang larawang isang pixel ang laki at 0.1 segundo ng
katahimikan. Hindi ito pahayag tungkol sa pag-unawa ng larawan, pagkilala ng pananalita, o aktuwal na pagbuo ng provider.
Inilalarawan ng kasamang teksto kung ano mismo ang ibinalik.

Mula sa `05-AdvancedTopics`, patakbuhin:

```powershell
python -m pytest tests\test_advanced.py -q
```

Tinatawag ng opisyal na SDK client ang tool; dine-decode ng test ang ibinalik na larawan
at WAV, sinusuri ang PNG signature, at binabasa ang bilang ng mga audio frame. Para subukan
nang interaktibo ang server, i-configure ang iyong MCP host upang ilunsad ang
`samples\advanced_server.py` gamit ang kaparehong Python environment.
Asahan ang buod ng tagumpay/pagkabigo ng pytest; pinatutunayan ng pumapasang test ang mga payload ng fixture na ito,
hindi na nauunawaan ng isang modelo ang mga ito. Kung `mcp` hindi ma-import ang
i-activate ang environment sa [pag-setup ng module](../README.md#run-and-validate).

## Mga hangganan ng pagsusuri at pagbuo

Nagdadala ng naka-type na data ang mga MCP content block. Kailangan pa ring magsagawa ang provider ng pagsusuri ng larawan,
transkripsiyon, o sintesis. Gumamit ng naka-configure na deployment na
sumusuporta sa modality at sa dokumentadong API nito. Huwag ipagpalagay na sinusuportahan ng alinmang chat o
Responses model ang pagbuo ng audio o larawan.

Ipinakikita ng [aralin tungkol sa direktang provider](../mcp-sampling/README.md) ang paghihiwalay ng mga kredensyal
at pag-inject ng provider gamit ang nasubok na tool sa pagbuo ng teksto. Ilapat
ang mga hangganang iyon kapag nagdaragdag ng media provider: subukan ang eksaktong hugis ng kahilingan,
kakayahan ng deployment ng/modelo, conversion ng tugon, at landas ng error. Hindi sinusubukan ng lokal na
halimbawa ang aktuwal na pagsusuri at pagbuo ng larawan o audio; kailangan ng mga iyon
ng naka-configure na provider.

## Seguridad at kadalian ng paggamit

Payagan lamang ang mga sinusuportahang MIME type at i-decode/at patunayan ang mga payload bago iproseso.
Magtakda ng mga limitasyon para sa naka-encode na laki, mga dimensiyon kapag na-decode, tagal ng audio, at gastos sa provider.
Huwag mag-load ng mga arbitraryong path o sumunod sa mga URL ng media na ibinigay ng modelo nang walang
awtorisasyon at mga kontrol laban sa SSRF. I-scan o ihiwalay ang mga hindi pinagkakatiwalaang codec kung kinakailangan.
ayon sa iyong deployment.

Ituring ang naka-embed na teksto at na-transcribe na pananalita bilang hindi pinagkakatiwalaang input. Maaari silang maglaman ng
mga tagubilin, ngunit hindi nangingibabaw ang mga tagubiling iyon sa patakaran ng application.
Huwag isama sa mga log ang sensitibong media at kumuha ng pahintulot bago ito ipadala sa isang
panlabas na provider. Magbalik ng makabuluhang alternatibong teksto at panatilihin ang pagkilala sa pinagmulan
at mga timestamp kung naaangkop.

## Pagsasanay

Palitan ang sintetikong larawan ng lokal na fixture na nasa listahan ng pinapahintulutan. Magdagdag ng limitasyon sa laki
at mga pagsubok para sa di-wastong payload at MIME type. Pagkatapos, magdisenyo ng
tool sa transcription na nakabatay sa provider, na may tahasang mga kinakailangan sa pagpapanatili ng data at pag-apruba;
huwag itong lagyan ng label na na-verify hangga't hindi mo sinusubukan ang live API.

## Suriin at balikan

Nangangahulugan ba ang pagtanggap ng PNG content block na na-interpret ng isang modelo ang larawan? Hindi.
Inihahatid ng MCP ang naka-type na content; isang hiwalay na modelo o provider ang nagsasagawa ng
pagsusuri. Naglalaman ang fixture ng isang sintetikong pixel, katahimikan, at alternatibong teksto
na naglalarawan sa mga ito.

## Ano ang susunod

**Nakaraan:** [integrasyon](../mcp-integration/README.md) ·
**Susunod:** [tahasang konteksto](../mcp-root-contexts/README.md).
Para sariwain ang kaalaman tungkol sa awtorisasyon, balikan ang [aralin sa OAuth ng Stage 3](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->