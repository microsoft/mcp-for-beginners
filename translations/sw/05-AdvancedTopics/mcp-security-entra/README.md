# Uidhinishaji wa Microsoft Entra ID na MCP

Somo hili linahusu [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Mazoezi ya Python ya ndani hutumia Python **3.13.17**, `mcp` **2.3.0**, na
`azure-identity` **1.27.0**. Mfano wa Java uliolindwa
[mfano wa Java](../mcp-oauth2-demo/README.md) hutumia Java **25.0.5.1+2**,
Spring AI **2.1.0**, na MCP Java SDK **2.2.0**.

**Hatua ya 3 · Kiwango cha kati · Dakika 60–120 zinazokadiriwa**, bila kujumuisha usanidi,
upakuaji na utoaji wa rasilimali za wingu. Kamilisha kwanza [usalama wa Moduli ya 02](../../02-Security/README.md),
[uthibitishaji rahisi](../../03-GettingStarted/11-simple-auth/README.md),
na [somo la OAuth la ndani](../mcp-oauth2-demo/README.md).

Microsoft Entra ID ni mtoa huduma wa utambulisho. Hutoa tokeni ambazo seva ya MCP iliyosanidiwa kando
inaweza kuthibitisha; kusajili programu pekee
hakulindi sehemu ya mwisho.

Mtiririko ulio hapa chini hutumia istilahi hizi:

| Istilahi | Maana |
| --- | --- |
| Mtoaji | Seva ya uidhinishaji iliyotoa tokeni |
| Hadhira | Rasilimali ambayo tokeni imekusudiwa kwa ajili yake |
| Wigo au jukumu | Ruhusa iliyoombwa au kutolewa kwa operesheni |
| JWT | Tokeni ya Wavuti ya JSON yenye madai yaliyotiwa sahihi kama vile mtoaji na hadhira |
| OIDC | OpenID Connect, safu ya utambulisho iliyojengwa juu ya OAuth |
| SSRF | Ughushi wa ombi la upande wa seva, ambapo seva hushawishiwa kufikia lengwa lisilokusudiwa |
| PKCE | Uthibitisho wa Ubadilishanaji wa Msimbo wa Uidhinishaji, unaounganisha msimbo wa uidhinishaji na mteja aliyeuomba |
| CIMD | Nyaraka za Metadata za Kitambulisho cha Mteja, njia ya kuchapisha maelezo ya usajili wa mteja |
| DCR | Usajili wa Mteja Unaobadilika, utaratibu wa usajili uliopitwa na wakati katika vipimo vya sasa vya MCP |

## Malengo ya kujifunza

- Tofautisha wateja wa OAuth wa umma na wa siri na seva za MCP.
- Panga usajili wa Entra kwa rasilimali ya MCP ya mbali.
- Thibitisha hadhira, mtoaji, wigo na majukumu katika kila operesheni.
- Tenganisha uidhinishaji wa MCP na vitambulisho vya Foundry vya huduma za chini.
- Jaribu mipaka ya uidhinishaji ya ndani kabla ya kusambaza kunakohitaji kitambulisho.

## Majukumu na mtiririko

Seva ya MCP ni rasilimali iliyolindwa. Mteja wa MCP hupata tokeni ya ufikiaji
kwa rasilimali hiyo. Entra ID ndiye mtoa huduma wa nje wa utambulisho na uidhinishaji;
muundo si mojawapo ya vipengele hivi.

Programu ya kompyuta ya mezani au kivinjari kwa kawaida ni mteja **wa umma**, iwe seva yake ya
MCP ni ya ndani au ya mbali. Haiwezi kuhifadhi siri ya mteja kwa usalama.
Daemon yenye vitambulisho vilivyolindwa ni mteja **wa siri**. Mahali ilipo seva
peke yake hakuainishi aina ya mteja.

Kwa mteja wa HTTP anayetumia mwingiliano:

1. Soma changamoto ya 401 ya seva na Metadata ya Rasilimali Iliyolindwa ya RFC 9728.
2. Tambua seva ya uidhinishaji iliyochaguliwa kupitia metadata ya OAuth iliyothibitishwa//OIDC.
3. Tumia mteja aliyesajiliwa awali au CIMD pale mtoa huduma anapoiunga mkono.
4. Omba msimbo wa uidhinishaji pamoja na PKCE S256, ukiwa na ulinzi wa hali na
   kiashiria cha RFC 8707 `resource` cha rasilimali hii ya MCP.
5. Kabla ya kubadilisha msimbo, linganisha mtoaji wowote uliopo kwenye jibu la uidhinishaji
   `iss` sawasawa na mtoaji aliyerekodiwa. Ikiwa metadata inatangaza usaidizi wa mtoaji,
   kata kukosekana kwa `iss` pia.
6. Jumuisha kiashiria kilekile cha rasilimali katika ombi la tokeni.
7. Tuma tokeni ya ufikiaji iliyofungamanishwa na hadhira katika kila ombi la HTTP la MCP.

Usisanifishe mtoaji wa jibu la uidhinishaji kabla ya kulinganisha.
Hifadhi vitambulisho chini ya seva ya uidhinishaji iliyovitoa, wala si chini ya
jina la kuonyesha la seva pekee. DCR imepitwa na wakati; ukiidumisha kwa ajili ya uoanifu,
tumia usajili sahihi uliofungamanishwa na `application_type` mtoaji.

Usajili wa programu za Entra na vigezo vya tokeni vinavyotumika hutegemea
mpangaji wako na mtiririko uliochagua. Thibitisha muunganisho kwa kuzingatia mwongozo wa sasa wa Entra na MCP;
usidai utiifu wa itifaki kwa sababu tu tokeni ya kawaida ya OAuth ya bearer inafanya kazi.
Configure a remote resource deliberately

## Sanidi rasilimali ya mbali kwa makusudi

Sajili programu ya rasilimali na uweke wazi ruhusa finyu zilizokabidhiwa
na/au majukumu ya programu. Sajili mteja kando kwa aina inayofaa ya
umma au/siri na URI sahihi kabisa za uelekezaji upya. Tumia mtoaji anayeaminika wa
mpangaji mahususi isipokuwa uwe umetekeleza na
kujaribu waziwazi sera ya uaminifu ya wapangaji wengi.

Seva ya rasilimali lazima ithibitishe sahihi ya JWT kwa kutumia funguo zinazoaminika za mtoaji,
mtoaji, hadhira inayotarajiwa, madai ya muda, na wigo au majukumu
yanayohitajika na kila zana. Kukubali tokeni yoyote kutoka kwa mpangaji unayemfahamu hakutoshi.
Hifadhi funguo kwa usalama na uunge mkono ubadilishaji wake; usizime uthibitishaji wa sahihi
au muda wa uhalali metadata inaposhindwa kupatikana.

Chapisha metadata sahihi ya rasilimali iliyolindwa na changamoto yenye manufaa kupitia
programu au lango lako la MCP. Usajili wa programu ya Entra pekee
hauchapishi metadata ya RFC 9728 kwa sehemu yako ya mwisho ya MCP.

## Udhibiti wa usafirishaji na programu

Toa sehemu za mwisho za mbali kupitia HTTPS. Kwa HTTP ya ndani, funga kwenye `127.0.0.1` na
thibitisha Host na Origin dhidi ya orodha zilizoidhinishwa wazi ili kupunguza hatari ya urekebishaji upya wa DNS. Chukulia upakuaji wa metadata ya OAuth
ya/CIMD kama mpaka wa SSRF, ikijumuisha ukaguzi wa
uelekezaji upya na utatuzi upya wa DNS.

Usipitishie MCP tokeni inayoingia ya Foundry au Graph, wala usipitishie tokeni ya MCP
bila mabadiliko kwa rasilimali ya huduma ya chini. Pata kitambulisho tofauti kilichoidhinishwa kwa huduma ya chini.
Ikiwa unafanya kazi kama proksi ya OAuth, tekeleza idhini ya mtumiaji kwa kila mteja
kabla ya mtiririko wa juu; kidakuzi cha idhini ya awali cha huduma ya juu hakitoshi.

MCP haina hali: metadata ya mteja si utambulisho. Programu inapohifadhi
hali kati ya maombi, funga ufikiaji kwa mpigaji aliyeidhinishwa na uhakiki upya
uidhinishaji kila inapotumika. Orodha hakiki ya usalama ya Hatua ya 5 [ya usalama](../mcp-security/README.md)
inaeleza zaidi vishikio na maombi yenye safari nyingi za kwenda na kurudi.

## Jizoeze mpaka wa uidhinishaji

Tumia [salamu ya MCP iliyolindwa na OAuth](../mcp-oauth2-demo/README.md) kujifunza metadata,
tokeni zilizofungamanishwa na rasilimali, utekelezaji wa mtoaji//na hadhira, pamoja na miito ya kisasa ya zana.
Seva yake ya uidhinishaji inayotumika ndani ya mchakato ni kifaa cha majaribio cha ndani cha mashine-kwa-mashine,
**si Entra ID**, na haitekelezi PKCE ya kivinjari wala CIMD.

Daraja la [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
hutumia `DefaultAzureCredential` kwa muunganisho tofauti wa wingu na mteja rasmi wa kisasa wa MCP kwa mchakato mdogo wa ndani.
Majaribio yake huiga Foundry na kujaribu mipaka ya uidhinishaji na usafishaji bila vitambulisho.
The local exercise doesn't cover live Entra sign-in, tenant consent, external authorization-server discovery, or Azure deployment. These require a configured tenant and resources. Complete those tests before describing a deployment as secured by Entra ID.

Mazoezi ya ndani hayajumuishi kuingia moja kwa moja kwa Entra, idhini ya mpangaji, ugunduzi wa seva ya uidhinishaji ya nje au usambazaji wa Azure. Haya yanahitaji mpangaji na rasilimali zilizosanidiwa.
Kamilisha majaribio hayo kabla ya kueleza kuwa usambazaji umelindwa na Entra ID.
Complete those tests before describing a deployment as secured by Entra ID.
deployment as secured by Entra ID.

## Zoezi

Andika mtoaji unayokusudia, URI ya rasilimali ya MCP/ya hadhira, wigo uliokabidhiwa au
majukumu ya programu, URI ya uelekezaji upya na aina ya mteja. Jaribu mtoaji usio sahihi,
hadhira isiyo sahihi, tokeni iliyoisha muda wake, wigo usiokuwepo, metadata iliyobadilika na idhini iliyokataliwa.
Usibandike kamwe tokeni halisi kwenye msimbo chanzo, daftari, data ya majaribio au maelezo ya suala.

Kwa ukaguzi wa ndani, rejelea tena `mvn clean verify` amri ya
Sampuli ya OAuth. Majaribio yake yanapaswa kukamilika kwa `BUILD SUCCESS` na kuonyesha uidhinishaji uliofungamanishwa na rasilimali
bila mpangaji wa Entra. Ukaguzi wa ndani ukishindwa, tumia
hitilafu ya Maven na hatua za utatuzi wa somo la OAuth kabla ya kuendelea.

## Jipime uelewa wako

Je, tokeni halali kutoka kwa mpangaji wako huidhinisha kiotomatiki kila zana ya MCP?
Hapana. Seva lazima pia ithibitishe hadhira inayokusudiwa na iangalie wigo
au majukumu yanayohitajika kwa kila operesheni. Zoezi la ndani halithibitishi
usambazaji halisi wa Entra.

## Marejeleo

- [Uidhinishaji wa MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Mbinu bora za usalama wa MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Jukwaa la utambulisho la Microsoft](https://learn.microsoft.com/entra/identity-platform/)
- [Uthibitishaji wa Entra wa Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Kinachofuata

**Iliyotangulia:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Inayofuata:** [kujaribu utekelezaji wa MCP](../../03-GettingStarted/08-testing/README.md),
kisha usambazaji.
Rejelea tena [muunganisho wa wakala wa Foundry](../mcp-foundry-agent-integration/README.md)
katika Hatua ya 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->