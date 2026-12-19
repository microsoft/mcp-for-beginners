# Kung saan inilipat ang lesson 3.14: magtanong sa user o sa modelo

Tinutukoy ng lesson na ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Inalis na ang mga standalone na halimbawa ng buod ng blog at paglalarawan ng produkto
Hindi na ginagamit ang Sampling sa ilalim ng SEP-2577, kahit na dumadaan ang payload nito
sa isang kahilingang may maraming round trip (MRTR). Dapat gumamit ang mga bagong implementasyon ng
mga direktang API ng provider ng modelo. Tingnan ang [rehistro ng mga hindi na ginagamit na feature](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
at [talaan ng mga pagbabago](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Ano ang pumalit dito

Piliin ang row na tumutugma sa gusto mong gawin:

| Gusto mong… | Pumunta sa | Bakit |
| --- | --- | --- |
| **Magtanong sa user** para sa nawawala at hindi sensitibong value | [3.18 mga kahilingang may maraming round trip](../18-multi-round-trip/README.md) | Ibinabalik ng server ang isang `input_required` resulta na may kahilingan sa elicitation, at muling sumusubok ang client gamit ang sagot ng user. Maaaring patakbuhin ang mga halimbawa sa Python, TypeScript, at C# na mga halimbawa ay maaaring patakbuhin. |
| **Magtanong sa modelo** upang bumuo ng teksto mula sa iyong server | [5.6 Direktang tumawag sa isang modelo](../../05-AdvancedTopics/mcp-sampling/README.md) | Ang server ang namamahala sa konfigurasyon ng provider, mga limitasyon sa gastos, at mga kredensyal. Pinalitan din nito ang inalis na paghahambing ng mga direktang LLM. |
| **Magtanong sa modelo** mula sa iyong client o host | [3.3 Mga LLM client](../03-llm-client/README.md) | Nasa client ang mga kredensyal ng provider, pagpili ng modelo, at pag-apruba sa tool. Saklaw ng mga halimbawa ang Python, TypeScript, at C#, Java, at Rust. |
| **Magbigay ng konteksto sa server**, gaya ng kung aling dokumento ang gagamitin | [3.17 stateless core](../17-stateless-core/README.md) at [5.4 tahasang konteksto](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Gumamit ng mga argumentong nasa allowlist, resource URI, at mga handle na nakatali sa tumatawag sa halip na kakayahang Roots. |

Panatilihing opaque ang estado ng pagpapatuloy at ibalik ito nang hindi binabago. Hindi kapalit ng pahintulot ng tumatawag ang integridad at
pag-expire ng estado, at hindi nito napipigilan ang mga dobleng pagsulat:
tiyakin ang pahintulot sa bawat muling pagsubok at gumamit ng matibay na idempotency na nakatali sa tumatawag para sa mga mutation.
Ang [pinagsasaluhang mga pagsusuri sa Python](../tests/python/README.md#protocol-and-security-checks)
ay nagpapanatili ng saklaw ng pagsusuri sa pakikialam, pag-expire, kahilingan/pag-uugnay sa tumatawag, at muling pagpapadala gamit ang isang
fixture ng pagsubok na para lamang sa elicitation.

Nananatili ang rutang ito bilang tala tungkol sa kapalit para sa mga umiiral na bookmark. Wala nang pagtatalaga ng Sampling
o halimbawang Sampling na maaaring patakbuhin dito.

## Ano ang susunod

Magpatuloy sa [MCP Apps](../15-mcp-apps/README.md) o bumalik sa
[landas ng pag-aaral](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->