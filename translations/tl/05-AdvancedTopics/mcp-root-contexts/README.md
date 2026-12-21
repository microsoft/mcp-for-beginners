# Tahasang konteksto at mga handle na nilikha ng server

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gumagamit ang halimbawa ng Python **3.13.17** at ang opisyal na `mcp` SDK **2.3.0**.

**Yugto 5 · Mas mataas na antas · Tinatayang 60–120 minuto**, hindi kasama ang pag-setup, mga pag-download,
at paglalaan ng mga cloud resource. Kumpletuhin [Modyul 09](../../09-CaseStudy/README.md)
at ihanda ang [lokal na kapaligiran sa pagsubok](../README.md#run-and-validate).
Ang handle ay isang opaque identifier na ginagamit upang tumukoy sa estadong nakaimbak sa server. Ang OS ay nangangahulugang
sistema ng pagpapatakbo.

## Mga layunin sa pagkatuto

- Ipasa nang tahasan ang konteksto sa pamamagitan ng mga argumento ng tool at mga URI ng resource.
- Ihiwalay ang pagpili ng konteksto sa pahintulot na mag-access ng data.
- Lumikha, gumamit, hayaang mag-expire, at bawiin ang isang opaque na handle ng konteksto.
- Idisenyo ang state na tumatawid sa mga tawag nang walang mga protocol session.

## Bakit ito ang pumapalit sa Roots

Madalas na nangangailangan ang isang application ng ilang tawag upang tumukoy sa iisang dokumento. Iyon
ay hindi nangangailangan sa client na mag-anunsyo ng mga root ng filesystem o sa server na matandaan
ang isang nasimulang koneksyon. Pumili ng isa sa tatlong kasalukuyang pattern:

| Kinakailangan | Padron |
| --- | --- |
| Maliit na konteksto | Ipasa bilang argumento ang pangalan ng dokumentong nasa allowlist |
| Matutukoy na nilalaman | Basahin `lesson://documents/weather` |
| Estado sa pagitan ng mga tawag | Ipasa bilang argumento ang opaque handle na ginawa ng server |

Hindi desisyon sa awtorisasyon ang URI o handle. Ang ibinigay na filesystem
path ay hindi nagbibigay ng pahintulot na basahin ang path na iyon.

## Patakbuhin ang halimbawa

Mula sa `05-AdvancedTopics`, i-install ang [mga naka-pin na requirement](../../../../05-AdvancedTopics/requirements.txt)
sa isang virtual environment, pagkatapos ay patakbuhin:

```powershell
python samples\advanced_client.py
```

Ang [server](../../../../05-AdvancedTopics/samples/advanced_server.py) ay gumagamit ng maliit na listahan ng mga pampublikong dokumentong
pinapayagan sa halip na tumanggap ng mga arbitraryong path ng file system. Ang
[client](../../../../05-AdvancedTopics/samples/advanced_client.py) binubuksan `weather`, ipinapasa ang ibinalik na
handle sa `read_context`, at isinasara ito sa isang `finally` block. Ginagamit nito ang
`Client(..., mode="2026-07-28")`; walang handshake sa pagsisimula.

Ang `ContextStore` ay nag-uugnay sa bawat handle sa lokal na principal ng OS at pinapaso ito
pagkalipas ng 60 segundo, at muling sinusuri ang allowlist ng dokumento sa bawat pagbasa. Binabawi
inaalis ang handle. Ang mga hindi kilala, nag-expire, pag-aari ng iba, at binawing handle ay nagdudulot ng
parehong error upang hindi matukoy ng mga tumatawag ang handle ng ibang user.

Ito ay isang **halimbawa ng kontekstong stdio lamang**. Ang pagkakaugnay nito sa user ng OS ay angkop
sa isang lokal na inilunsad na subprocess, hindi sa isang pinagsasaluhang remote HTTP server. Dapat kumuha ang isang naka-deploy na
bersyon ng principal mula sa napatunayang middleware ng pagpapatotoo,
hindi mula sa argumento ng tool, metadata ng kliyente, o di-makatwirang header ng request.
Mag-imbak ng mga handle sa isang awtorisadong shared backend kung kailangan ng maraming replica ang mga ito.
Panatilihin ang pag-expire at mga pagsusuri ng awtorisasyon sa bawat operasyon kahit na ang handle ay
hindi mahuhulaan dahil sa kriptograpiya.

## Patunayan na hindi pinapayagan ang caller B na gamitin ang handle ni caller A

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` sa
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) nagpapatakbo ng dalawang in-process na client
mga client laban sa iisang pinagsasaluhang `ContextStore`, na may mga principal `alice` at `bob`,
at nakikipagnegosasyon `2026-07-28`. Nagbubukas si Alice ng context at kumukuha ng handle. Si Bob
ay muling gumagamit ng eksaktong handle na iyon at tumatanggap ng parehong `Context unavailable` error gaya ng
isang pekeng handle, kaya hindi ibinubunyag ng error na umiiral ang handle. Ang pagtatangka ni Bob na
`close_context` ay nabibigo rin, at nababasa pa rin ni Alice pagkatapos nito. Alisin ang
`entry.principal != principal` pagsusuri sa `ContextStore.read` at mabibigo ang pagsubok na ito
Hindi nagbibigay ng pahintulot sa tumatawag ang isang handle; tinutukoy nito ang estado.

## Ang MRTR ay hindi isang session

Kapag kailangan ng tool ng higit pang hindi sensitibong input, magbalik ng isang `InputRequiredResult`
at hayaang muling subukan ng client ang orihinal na operasyon gamit ang `inputResponses`.
Ang [aral sa protocol](../mcp-protocol-features/README.md) ay nagsasanay sa daloy na iyon.
Kung gagamit ka ng `requestState`, itali ang estadong protektado ng integridad sa principal,
operasyon, mga parameter, at maikling panahon ng bisa; ipatupad ang minsanang paggamit sa server kapag
kailangan ito ng operasyon. Hindi nangangailangan ang halimbawang ito ng `requestState` dahil ang
pagpili ng audience ay nakaaapekto lamang sa isang maikling brief na read-only.

## Ehersisyo

Patakbuhin ang mga context test, pagkatapos ay magdagdag ng ikatlong dokumento sa allowlist ng server.
Tiyaking mabibigo ang hindi kilalang pangalan, string ng path traversal, maling may-ari, nag-expire na handle,
at saradong handle. Ipaliwanag kung saan kukunin ng authentication ang pagkakakilanlan sa
isang remote deployment.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Kasaysayan: kung paano dating gumagana ang Roots

> [!NOTE]
> Bago `2026-07-28`, maaaring magpadala ang isang server ng hindi hinihinging `roots/list` kahilingan
> upang malaman kung aling mga direktoryo ang inilantad ng kliyente. Hindi na inirerekomenda ang Roots sa
> `2026-07-28` at nagiging karapat-dapat alisin sa o pagkatapos ng 2027-07-28; ang
> petsa ay hindi pangakong aalisin ito. Ang server na nangangailangan pa rin ng roots para sa
> pagiging tugma ay humihiling ng mga ito sa loob ng isang MRTR `input_required` resulta, hindi bilang isang
> kahilingang pinasimulan ng server. Hindi kailanman naging hangganan ng kontrol sa pag-access ang Roots: hindi
> ipinatutupad ng kliyente ang mga ito, kaya pinapahintulutan pa rin ng server ang bawat path.
> Sa halip, ituro ang mga tahasang argumento, resource URI, at mga handle na nilikha ng server,
> gaya ng ginagawa ng araling ito.

## Suriin at balikan

Pinatutunayan ba ng paghawak sa isang handle na maaaring magbasa ng dokumento ang tumatawag? Hindi. Ang
dapat suriin ng server ang tumatawag at ang pag-expire sa bawat pagbasa. Itinatali ng lokal na halimbawang ito ang
mga handle sa user ng operating system; kailangan ng isang shared service ang isang na-authenticate na
principal at naaangkop na shared storage.

## Mga Sanggunian

- [Mga hindi na ginagamit na feature at mga pamalit](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Siklo ng buhay na walang estado](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Mga kahilingang may maraming round-trip](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Ano ang susunod

**Nakaraan:** [nilalamang multimodal](../mcp-multi-modality/README.md) ·
**Susunod:** [pagruruta](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->