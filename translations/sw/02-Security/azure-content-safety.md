# Usalama wa Juu wa MCP na Azure Content Safety

Somo hili linalenga [Vipimo vya MCP 2026-07-28][mcp-spec].
Tumia mahitaji ya sasa ya [uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
na [mbinu bora za usalama](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
kabla ya kuongeza ukaguzi wa maudhui. Uchujaji wa maudhui ni safu moja ya ulinzi,
si uthibitisho kwamba operesheni imeidhinishwa au kwamba matokeo ya zana ni salama.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Kiwango:** Dhana ya kiwango cha wanaoanza hadi cha kati. **Muda unaokadiriwa:** Dakika 20,
bila kujumuisha usanidi.

**Mahitaji ya awali:** Kamilisha [somo la usalama](./README.md) kwanza. Jaribio la
**kuvunjavunja vizuizi** hujaribu kufanya mfumo wa AI upuuze hatua zake za usalama.
Ukaguzi wa maudhui huchunguza maandishi ili kubaini hatari; hauamui ikiwa mtoa ombi
ana ruhusa. Dhana hii haihitaji akaunti ya Azure wala kupeleka mfumo.

## Malengo ya kujifunza

Baada ya kusoma dhana hii, utaweza:

- Eleza jinsi ukaguzi wa maudhui unavyoweza kusaidia kutambua maandishi hatari.
- Eleza kwa nini matokeo mazuri ya ukaguzi hayawezi kuchukua nafasi ya idhini.

Kwa JWT na MRTR, tazama [istilahi za kina](./README.md#terms-for-the-advanced-references).

> **Hatari ya OWASP MCP Iliyoshughulikiwa**: [MCP06 - Intent Flow Subversion](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety hutoa zana kadhaa zenye nguvu ambazo zinaweza kuongeza usalama wa utekelezaji wako wa MCP. Kwa uzoefu wa utekelezaji wa vitendo, tazama [Mkutano wa Usalama wa MCP (Sherpa)](https://azure-samples.github.io/sherpa/) Kambi 3: Usalama wa I/O.

## Vizuiaji vya Prompt

Prompt Shields za AI za Microsoft husaidia kugundua majaribio ya kuingiza maelekezo ya moja kwa moja na yasiyo ya moja kwa moja
kupitia:

1. **Utambuzi wa Juu**: Inatumia ujifunzaji wa mashine kutambua maelekezo mabaya yaliyopachikwa kwenye maudhui.
2. **Kuweka Mwanga**: Hubadilisha maandishi ya ingizo kusaidia mifumo ya AI kutofautisha kati ya maelekezo halali na pembejeo za nje.
3. **Miazi na Uwekaji Alama wa Taarifa**: Huweka mipaka kati ya data ya kuaminika na isiyoaminika.
4. **Uunganisho wa Azure AI Content Safety**: Hufanya kazi na Azure AI Content Safety kugundua jaribio la kukatiza mfumo na maudhui hatarishi.
5. **Mabadiliko Endelevu**: Microsoft huboresha mara kwa mara mbinu za ulinzi dhidi ya vitisho vinavyoibuka.

## Utekelezaji wa Azure Content Safety na MCP

Programu inaweza kuchanganya vidhibiti vingi:
- Kuchambua pembejeo kabla ya kusindika
- Kukagua matokeo kabla ya kurudisha
- Kutumia orodha za kuzuia kwa mifumo hatarishi inayojulikana
- Kutumia mifano ya usalama wa maudhui ya Azure inayosasishwa mara kwa mara

## Hifadhi mipaka ya ombi na uaminifu

Idhinisha kila ombi kivyake. Thibitisha sehemu zinazohitajika `_meta` sehemu
na HTTP `MCP-Protocol-Version`, `Mcp-Method`, na zinazotumika `Mcp-Name`
vichwa kabla ya kutuma. Hakuna MCP handshake au kipindi cha itifaki.
Tumia `server/discover`, hoja dhahiri za zana, na hali iliyofungamanishwa na utambulisho wa mhusika
vishikio kama ilivyoelezwa katika [orodha hakiki ya moduli](./README.md#secure-the-current-request-model).

Chukulia nyaraka zilizorejeshwa na matokeo ya zana kuwa data isiyoaminika hata baada ya
kiainishaji kuzikubali. Zuia ruhusa za zana, zuia ufikiaji wa mfumo wa faili,
na uhitaji idhini kwa vitendo nyeti. Kigunduzi kinaweza kushindwa kutambua jaribio la kudunga maagizo;
hakipaswi kamwe kutoa ruhusa mpya au kuchukua nafasi ya JWT/uthibitishaji wa wigo.
Majaribio ya MRTR yanayorudiwa yanahitaji idhini mpya na ukaguzi wa maudhui.

## Angalia uelewa wako

Mpigaji simu aliyeidhinishwa anaomba muhtasari wa hati iliyopatikana. Huduma ya ukaguzi wa maudhui
haitoi tahadhari kuhusu hati, lakini ina agizo
la kutuma faili nyingine kwingine. Je, msaidizi anapaswa kuzituma?

**Jibu:** Hapana. Kigunduzi kinaweza kukosa shambulio, na matokeo ya kupita hayatoi
ruhusa ya kutuma faili. Ichukulie hati hiyo kuwa haiaminiki na, kando
idhinishe na, inapofaa, uombe idhini ya hatua inayopendekezwa.

## Rasilimali za Azure Content Safety

Ili kujifunza zaidi kuhusu utekelezaji wa Azure Content Safety na seva zako za MCP, tumia rasilimali rasmi hizi:

1. [Nyaraka za Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Nyaraka rasmi za Azure Content Safety.
2. [Nyaraka za Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Jifunze jinsi ya kuzuia mashambulizi ya kuingiza maagizo hasidi.
3. [Marejeleo ya API ya Content Safety](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Marejeleo ya kina ya API kwa ajili ya kutekeleza Content Safety.
4. [Mwongozo wa kuanza haraka: Azure Content Safety kwa C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Mwongozo wa haraka wa utekelezaji kwa kutumia C#.
5. [Maktaba za mteja za Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Maktaba za mteja za lugha mbalimbali za programu.
6. [Kutambua majaribio ya kukwepa vizuizi vya usalama](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Mwongozo mahususi wa kutambua na kuzuia majaribio ya kukwepa vizuizi vya usalama.
7. [Mbinu bora za usalama za Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Mwongozo wa ulinzi wa tabaka nyingi, unaojumuisha uchujaji wa maudhui na Prompt Shields.

Kwa utekelezaji wa kina zaidi, tazama [Mwongozo wa Utekelezaji wa Azure Content Safety](./azure-content-safety-implementation.md).

## Jambo kuu

Ukaguzi wa maudhui husaidia kutambua maandishi hatari lakini haugeuzi maudhui yasiyoaminika
kuwa agizo lililoidhinishwa.

## Ifuatayo

- Iliyotangulia: [Somo la usalama](./README.md)
- Inayofuata kwa hiari: [Mchoro wa utekelezaji wa Azure Content Safety](./azure-content-safety-implementation.md)
- Rudi kwa: [Muhtasari wa Moduli ya Usalama](./README.md)
- Endelea na safari kuu: [Uthibitishaji rahisi](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->