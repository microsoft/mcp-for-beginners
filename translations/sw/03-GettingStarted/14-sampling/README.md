# Mahali somo la 3.14 lilipohamia: muulize mtumiaji au modeli

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mifano huru ya muhtasari wa blogu na maelezo ya bidhaa
imeondolewa. Sampling imepitwa na wakati chini ya SEP-2577, hata wakati data yake inatumwa
kupitia ombi lenye safari nyingi za kwenda na kurudi (MRTR). Utekelezaji mpya unapaswa kutumia
API za moja kwa moja za watoa modeli. Tazama [orodha ya vipengele vilivyopitwa na wakati](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
na [historia ya marekebisho](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Nini kimechukua nafasi ya hili

Chagua mstari unaolingana na unachojaribu kufanya:

| Unataka… | Nenda kwa | Sababu |
| --- | --- | --- |
| **Muulize mtumiaji** thamani inayokosekana na isiyo nyeti | [3.18 maombi ya kwenda na kurudi mara nyingi](../18-multi-round-trip/README.md) | Seva hurejesha `input_required` matokeo yenye ombi la elicitation, na mteja hujaribu tena kwa jibu la mtumiaji. Mifano ya Python, TypeScript, na C# mifano yake inaweza kuendeshwa. |
| **Muulize modeli** itengeneze maandishi kutoka kwa seva yako | [5.6 Iite modeli moja kwa moja](../../05-AdvancedTopics/mcp-sampling/README.md) | Seva inadhibiti usanidi wa mtoa huduma, vikomo vya gharama na vitambulisho vya siri. Hili pia linachukua nafasi ya ulinganisho wa moja kwa moja wa LLM ulioondolewa. |
| **Muulize modeli** kutoka kwa mteja au mwenyeji wako | [3.3 Wateja wa LLM](../03-llm-client/README.md) | Mifano inajumuisha Python, TypeScript, na C#, Java, na Rust. |
| **Ipe seva muktadha**, kama vile hati ya kutumia | [3.17 msingi usiohifadhi hali](../17-stateless-core/README.md) na [5.4 muktadha bayana](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Tumia hoja zilizo kwenye orodha ya ruhusa, URI za rasilimali na vidhibiti vilivyofungwa kwa mpigaji badala ya uwezo wa Roots. |

Hifadhi hali ya mwendelezo ikiwa fiche na uinakili bila kuibadilisha. Uadilifu wa hali na
muda wake wa kuisha havichukui nafasi ya idhini ya mpigaji wala kuzuia maandishi kuandikwa mara mbili:
idhinisha kila jaribio jipya na utumie idempotency ya kudumu, iliyofungwa kwa mpigaji, kwa mabadiliko.
Majaribio ya [Python yanayotumiwa pamoja](../tests/python/README.md#protocol-and-security-checks)
yanajumuisha majaribio ya kuchezea data, kuisha kwa muda, na kufungwa kwa ombi/mpigaji, pamoja na ukaguzi wa kurudia kwa kutumia kifaa cha majaribio cha
elicitation pekee.

Njia hii inasalia kama dokezo mbadala kwa alamisho zilizopo. Hakuna kazi ya Sampling
au mfano wa Sampling unaoweza kuendeshwa unaosalia hapa.

## Nini kinafuata

Endelea na [MCP Apps](../15-mcp-apps/README.md) au rudi kwenye
[njia ya kujifunza](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->