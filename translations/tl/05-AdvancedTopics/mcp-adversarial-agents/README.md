# Adversarial na pangangatwiran ng maraming ahente gamit ang MCP

Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gamitin ang Python **3.13.17**, `mcp` **2.3.0**, at `openai` **3.44.0**, naka-pin sa
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Yugto 5 · Advanced · Tinatayang 60–120 minuto**, hindi kasama ang pag-setup, mga download,
at paglalaan ng mga cloud resource. Kumpletuhin ang [Module 09](../../09-CaseStudy/README.md)
at ihanda ang [lokal na kapaligiran sa pagsubok](../README.md#run-and-validate).
Dito, nangangahulugan ang adversarial na sadyang isinasaalang-alang ng mga ahente ang magkasalungat na argumento;
hindi nito binibigyan ng pahintulot ang mga ito na lampasan ang mga pananggalang ng tool.
Ang baseline ay isang pamamaraang paghahambingan, gaya ng pagsagot sa mga parehong tanong
gamit ang iisang ahente, na pinaghahambingan mo sa debate.

## Mga layunin sa pagkatuto

- Bigyan ang mga independiyenteng ahente ng magkasalungat na papel sa pangangatwiran batay sa iisang ebidensiya ng MCP.
- Panatilihin ang pinagmulan ng impormasyon habang magkakahiwalay ang pag-uusap ng bawat ahente.
- Magdagdag ng limitadong hakbang ng tagahatol na nag-uulat ng kawalang-katiyakan.
- Ihiwalay ang pagkakasundo sa debate sa pagiging tama at ipatupad ang patakaran sa tool sa iisang sentrong lugar.

## Suriin ang halimbawa

Ang [debate function](../../../../05-AdvancedTopics/samples/debate.py) ay gumagamit ng kasalukuyang provider SDK at isang
opisyal na MCP `Client`. Kinukuha nito ang parehong ebidensiyang read-only sa pamamagitan ng
`route_query`, at ipinapadala ito sa dalawang magkahiwalay na Responses call:

| Papel | Tagubilin |
| --- | --- |
| Pabor | Ipagtanggol ang pahayag, banggitin ang pinagmulan at kawalang-katiyakan |
| Tutol | Tutulan ang pahayag gamit ang parehong ebidensiya |
| Tagahatol | Ihambing ang dalawang argumento sa ebidensiya; hindi patunay ang pagkakasundo |

`asyncio.TaskGroup` nililimitahan ang dalawang magkasabay na gawaing pangangatwiran at kinakansela ang
kasabay na gawain kung mabigo ang isa. Hinahatulan ng ikatlo at hiwalay na provider call ang mga resulta.
May limitasyong 400 token sa output ng bawat argumento; 500 token naman sa output ng tagahatol.
Walang paulit-ulit na pagpapasimula ng mga ahente o walang-takdang siklo ng debate.

Nagmula ang ebidensiya sa tahasang synthetic fixture na nasa
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Hindi ito ipinapakita bilang
kasalukuyang lagay ng panahon o pamalit kapag pumalya ang provider. Para sa isang live na pagsasanay sa pananaliksik,
sadyang palitan ito ng
[nasubok na search server](../web-search-mcp/README.md), habang pinananatili ang mga URL at petsa.

## Patakbuhin at subukan

Mula sa `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

Tinatawag ng pagsubok ang `debate` gamit ang aktuwal na modernong MCP client at isang kunwaring
provider. Sinusuri nito ang iisang ebidensiya, magkasalungat na papel, magkakahiwalay na call,
input ng tagahatol, mga limitasyon sa output, at paghawak sa mga pagkabigo. Ang
[Foundry bridge](../mcp-foundry-agent-integration/README.md) ay nagbibigay ng
paraan ng deployment at mga kredensiyal para sa isang live na host application.

Para patakbuhin ang debate mula sa host na iyon, ibigay ang naka-configure nitong provider client,
`Client(..., mode="2026-07-28")`, pangalan ng deployment, at pahayag na may hangganan.
Panatilihing nasa labas ng mga prompt at argumento ng tool ang mga kredensiyal ng provider.
Hindi sinusubukan ng mga lokal na pagsubok ang mga live na debate ng modelo o pinatutunayan ang
pagbuti ng kalidad at asal ng pagsingil sa cloud. Nangangailangan ng mga kredensiyal
at dataset para sa pagsusuri ang pagtataya sa mga ito.

## Mga limitasyon at kaligtasan

Maaaring magkapareho ang maling palagay ng dalawang ahente. Maaaring mas paboran ng tagahatol ang maayos pakinggang pananalita
kaysa sa ebidensiya. Suriin ang pamamaraang ito kumpara sa baseline na iisang ahente, gamit ang
mga tanong na alam ang sagot, pagsusuri ng mga pagsipi, at pagsusuri ng tao. Sukatin din ang dagdag na
pagkaantala at gastos, gayundin ang antas ng pagkakamali.

Nananatiling pasya ng patakaran ng host/server ang pag-access sa tool. Hindi nagbibigay ng
pahintulot ang magkasalungat na papel na magpatakbo ng code, mag-browse ng mga pribadong mapagkukunan, o lumampas sa mga pag-apruba.
Sadyang walang inilalantad na arbitraryong tool para sa pagpapatakbo ng code ang halimbawang ito.
Nananatiling hindi pinagkakatiwalaang datos ang nakuhang teksto, kahit sipiin ito ng dalawang ahente.

Walang protocol session ang MCP na kusang nagbabahagi ng kasaysayan ng mga ahente. Ang
function na ito ay nagpapadala ng tahasang bundle ng ebidensiya sa magkakahiwalay na provider call.
Kung mag-iimbak ka ng mga artifact ng debate, iugnay ang mga handle sa napatunayang pagkakakilanlan,
limitahan ang tagal ng pag-iimbak, at muling pahintulutan ang mga pagbasa.

## Pagsasanay

Gumawa ng maliit na hanay ng pagsusuri na may malalabo at maling pahayag. Ihambing ang mga resulta ng
iisang ahente, debate, at pagsusuri ng tao. Magdagdag ng kaso kung saan pumalya ang provider
at tiyaking nag-uulat ng pagkabigo ang application sa halip na gumawa-gawa ng
argumento o magdeklara ng pagkakasundo.

## Suriin at balikan

Kung magkasundo ang dalawang ahente, napatunayan na ba ang pahayag? Hindi. Maaaring magkapareho ang maling palagay nila
o mapanlinlang ang ebidensiya. Suriin nang hiwalay ang mga pinagmulan at ihambing ang debate
sa baseline; ipinapatupad pa rin ng host ang parehong pahintulot sa mga tool.

## Ano ang susunod

**Nakaraan:** [mga tampok ng protocol](../mcp-protocol-features/README.md) ·
**Susunod:** bumalik sa [indeks ng mga advanced na paksa](../README.md) para pumili ng ibang paksa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->