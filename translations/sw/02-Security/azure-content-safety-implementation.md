# Kutekeleza Usalama wa Maudhui wa Azure kwa MCP

Somo hili linalenga [Vipimo vya MCP 2026-07-28][mcp-spec].
Tumia mahitaji ya sasa [ya uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
na [mbinu bora rasmi za usalama](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Inaeleza muundo wa ujumuishaji, si utekelezaji wa Azure SDK unaoweza kuendeshwa.
Hakuna rasilimali za Azure zinazoundwa na sampuli inayoandamana ya uidhinishaji wa ndani.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Kiwango:** Rejeleo la usanifu wa kiwango cha kati. **Muda unaokadiriwa:** dakika 20,
bila kujumuisha usanidi.

**Masharti ya awali:** Soma [dhana za Usalama wa Maudhui wa Azure](./azure-content-safety.md)
na ukamilishe [somo la usalama](./README.md). **Middleware** ni msimbo ambao
huendeshwa kama sehemu ya uchakataji wa ombi; **kiainishaji** huchanganua maudhui ili kubaini
hatari zinazoweza kutokea. Matokeo ya kiainishaji hayatoi idhini. Tazama
[masharti ya kina](./README.md#terms-for-the-advanced-references) ya OAuth
masharti ya ombi. Ukurasa huu unaeleza mahali ambapo ukaguzi unapaswa kuwekwa; huu si utekelezaji unaoweza kuendeshwa wa
Azure SDK. Tumia mwongozo wa haraka wa Azure uliounganishwa ili kusanidi huduma.

## Malengo ya kujifunza

Baada ya kusoma marejeleo haya ya usanifu, utaweza:

- Weka ukaguzi wa maudhui na idhini katika mtiririko wa ombi.
- Eleza hatua za kuchukua ukaguzi unaohitajika unapozidi kikomo cha muda.

> **Hatari ya OWASP MCP Iliyoshughulikiwa**: [MCP06 - Kupinduliwa kwa Mtiririko wa Makusudi](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Ili kuimarisha usalama wa MCP dhidi ya sindano ya maelekezo, sumu ya zana, na hatari nyingine maalum za AI, kuingiza Azure Content Safety kunapendekezwa sana. Mwongozo huu wa utekelezaji unalingana na [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: Usalama wa I/O.

## Uunganisho na Seva ya MCP

Ili kuunganisha Azure Content Safety na seva yako ya MCP, ongeza kichujio cha usalama wa maudhui kama middleware katika mfululizo wa usindikaji wa maombi:

1. Anzisha kichujio wakati wa kuwasha seva.
2. Thibitisha utambulisho wa kila ombi, thibitisha wigo na hoja, na ukague
   `Host`, `Origin`, vya akiba `_meta`, na vichwa vya HTTP vilivyonakiliwa.
3. Kagua maudhui yasiyoaminika kabla ya kutekeleza zana. Weka ruhusa za operesheni
   zisitegemee uamuzi wa kiainishaji cha maudhui.
4. Kagua maudhui yanayotumwa kabla ya kuyarejesha, ikijumuisha maudhui yaliyopatikana
   kutoka kwa zana za mifumo ya chini. Hifadhi `resultType` bahasha ya itifaki.
5. Rekodi matukio ya usalama yaliyofichwa utambulisho na utoe tahadhari kuhusu ukiukaji wa sera bila
   kuandika tokeni, taarifa za kibinafsi, au maudhui ghafi nyeti kwenye kumbukumbu.
6. Ukaguzi ukishindwa, simamisha kitendo kinacholindwa na urudishe
   ujumbe wa hitilafu ulio wazi. Usiendelee kamwe kana kwamba ukaguzi wa usalama umefaulu.

MCP `2026-07-28` haina salamu ya kuanzisha au kipindi cha itifaki. Tumia
`server/discover` na hoja zilizo wazi au vishikio vinavyohusishwa na utambulisho wa mhusika. Kwa
MRTR, toa idhini upya na ukague maudhui kila unapojaribu tena; thibitisha yaliyolindwa
`requestState` kabla ya kuyatumia. Tazama
[orodha ya ukaguzi wa modeli ya maombi](./README.md#secure-the-current-request-model).

Ukaguzi wa maudhui unaweza kusaidia kutambua maandishi yasiyo salama au ya uhasama, lakini hauwezi
kuhakikisha ugunduzi wa uchafuzi wa zana, uhamishaji wa data nje ya mfumo, au maudhui hatari.
Tumia ukaguzi wa uadilifu wa zana, vidhibiti vya ufikiaji, na ushughulikiaji wa matokeo kama
ulinzi tofauti.

## Kagua njia ya hitilafu

Tuseme muda wa huduma ya ukaguzi umeisha kabla zana haijatekeleza hatua
ambayo sera yako inaitaka ikague. Simamisha hatua hiyo na urudishe kosa lililo wazi badala ya kuchukulia kuisha kwa muda kama matokeo ya kufaulu. Jaribu tena tu
baada ya ombi jipya kuidhinishwa na ukaguzi kufanikiwa.
baada ya ombi jipya kuidhinishwa na ukaguzi kufanikiwa.

## Miongozo Bora ya Uingizaji wa Azure Content Safety

1. **Orodha Maalum za Kuzuia**: Unda orodha maalum za kuzuia hasa kwa mifumo ya uingizaji wa MCP
2. **Urekebishaji wa Kiwango cha Ukali**: Rekebisha vizingiti vya ukali kulingana na matumizi yako mahususi na kiwango chako cha kuvumilia hatari
3. **Ufunikaji wa Kina**: Tekeleza ukaguzi wa usalama wa maudhui kwa ingizo na matokeo yote
4. **Uakibishaji**: Weka matokeo ya ukaguzi kwa ufunguo unaotokana na maudhui, sera/toleo la modeli, na
   mipaka ya mpangaji. Heshimu `ttlMs`/`cacheScope` kwa matokeo ya MCP; usitumie tena
   maudhui yaliyowekwa akiba ya mhusika mwingine au maamuzi ya uidhinishaji.
5. **Tabia ya Kushindwa**: Zuia kwa chaguo-msingi shughuli zinazohitaji ukaguzi
   wakati huduma inapozidi muda wa kusubiri au haipatikani; rudisha hitilafu iliyo wazi
6. **Maoni ya Mtumiaji**: Wape watumiaji maoni yaliyo wazi maudhui yanapozuiwa kwa sababu ya masuala ya usalama
7. **Uboreshaji Endelevu**: Sasisha mara kwa mara orodha za kuzuia na mifumo kulingana na vitisho vinavyojitokeza

Vichanganuzi havizuii kwa uhakika kila shambulio la kuingiza maagizo. Chukulia maudhui yaliyokubaliwa
kuwa yasiyoaminika, tumia kanuni ya ruhusa za kiwango cha chini zaidi, zuia ufikiaji wa mfumo wa faili baada ya
kutatua viungo vya ishara, na udumishe idhini ya binadamu kwa vitendo nyeti.

## Rasilimali Zaidi

### Mwongozo wa Usalama wa OWASP MCP
- [MWONGOZO WA USALAMA WA OWASP MCP AZURE](https://microsoft.github.io/mcp-azure-security-guide/) - Orodha kamili ya OWASP MCP Top 10 na utekelezaji wa Azure
- [MCP06 - Sindano ya Maelekezo](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Mifumo ya kina ya kupunguza sindano ya maelekezo
- [Warsha ya MCP Security Summit](https://azure-samples.github.io/sherpa/) - Camp 3 ya vitendo: Usalama wa I/O unahusisha usalama wa maudhui

### Nyaraka za Azure
- [Muhtasari wa Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Nyaraka za Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure AI Content Safety Quickstart](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## Hitimisho

Kagua maudhui kama tabaka tofauti na usitishe vitendo vilivyolindwa ikiwa ukaguzi unaohitajika
utashindwa. Endelea kuidhinisha maombi na kuzuia ufikiaji wa zana.

## Kinachofuata

- Iliyotangulia: [Dhana za Azure Content Safety](./azure-content-safety.md)
- Rudi kwa: [Somo la usalama](./README.md)
- Endelea na safari kuu: [Uthibitishaji rahisi](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->