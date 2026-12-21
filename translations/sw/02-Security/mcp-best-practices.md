# Mwongozo wa haraka wa usalama wa MCP

Somo hili linahusu [Vipimo vya MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Kiwango:** Mwongozo wa kiwango cha kati. **Muda unaokadiriwa:** Dakika 30, bila kujumuisha
usanidi.

**Mahitaji ya awali:** Kamilisha [somo la usalama](./README.md) kwanza. Sehemu ya
tokeni **hadhira** hubainisha huduma inayokusudiwa kuitumia; **wigo**
hutaja operesheni inayoruhusiwa. Tazama [istilahi za kina](./README.md#terms-for-the-advanced-references)
kwa istilahi za OAuth na maombi.

## Malengo ya kujifunza

Baada ya kusoma mwongozo huu, utaweza:

- Kutambua ukaguzi wa uthibitishaji, uidhinishaji na ushughulikiaji wa ingizo kwa zana.
- Kueleza kwa nini kishikio cha hali au kichujio cha maudhui hakitoi ruhusa.

## Jinsi ya kutumia mwongozo huu

Kwa ukaguzi wa kwanza, zingatia vidhibiti vya lazima, uthibitishaji wa ingizo,
uthibitishaji na hali ya programu. Sehemu zilizosalia ni mawazo ya hiari
kwa usakinishaji changamano zaidi, si orodha ya bidhaa unazopaswa kusakinisha.
Kwa mfano, ikiwa zana inasoma faili, hakikisha mpigaji ana ruhusa ya kusoma faili hiyo
na kwamba njia iliyotatuliwa inabaki ndani ya saraka yake inayoruhusiwa.

**Ukaguzi:** Je, kishikio cha faili kisichotabirika kinatosha kuidhinisha usomaji?
Hapana. Thibitisha mpigaji na ufikiaji wake wa faili hiyo mahususi katika kila ombi.
Tumia [mwongozo wa vidhibiti](./mcp-security-controls.md) kwa ukaguzi wa kina zaidi.

Mwongozo huu wa kina unaeleza mbinu bora muhimu za usalama kwa
kutekeleza mifumo ya Model Context Protocol (MCP) kwa kuzingatia
**Vipimo vya MCP 2026-07-28** na viwango vya sasa vya sekta. Mbinu hizi
zinashughulikia masuala ya kawaida ya usalama pamoja na vitisho mahususi vya AI
vilivyo vya kipekee kwa usanidi wa MCP.

Tumia [vipimo vya `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/),
[mahitaji ya uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
na [mwongozo rasmi wa usalama](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
kama chanzo cha mahitaji ya itifaki.

## Muundo wa sasa wa ombi

Tuma toleo la itifaki lililotengwa, utambulisho wa mteja na uwezo wake katika
`_meta` katika kila ombi. HTTP pia inahitaji `MCP-Protocol-Version`,
`Mcp-Method`, na `Mcp-Name` kwa operesheni zilizopewa majina. Tumia `server/discover`;
hakuna kupeana mkono wala kipindi cha itifaki. Thibitisha Host na Origin kabla ya
kuelekeza. Tumia `resultType` na vidokezo vya akiba ya faragha kwa data inayotegemea mpigaji.

Tumia MRTR kwa ingizo la ziada, idhinisha upya kila jaribio, na uhusishe vilivyolindwa
`requestState` na mhusika wake, operesheni na muda wa kuisha. Chukulia matokeo ya zana na
maandishi ya rasilimali kuwa data isiyoaminika. Tumia hoja zilizo wazi na vishikio
vinavyohusishwa na mhusika, si muunganisho, kwa hali ya programu. Tazama
[orodha kamili ya ukaguzi wa muundo wa ombi](./README.md#secure-the-current-request-model)
na [mfano wa uidhinishaji](./samples/cimd-dcr-auth/README.md).

## Mahitaji Muhimu ya Usalama

### Vidhibiti vya Lazima vya Usalama (Mahitaji ya LAZIMA)

1. **Uthibitishaji wa Tokeni**: Seva za MCP **HAZIRUHUSIWI** kukubali tokeni zozote ambazo hazikutolewa waziwazi kwa seva ya MCP yenyewe
2. **Uhakiki wa Uidhinishaji**: Seva za MCP zinazotekeleza uidhinishaji **LAZIMA** zihakiki maombi YOTE yanayoingia
3. **Idhini ya Mtumiaji**: Seva mbadala za MCP zinazotumia vitambulisho tuli vya mteja vya watu wengine **LAZIMA** zipate idhini ya wazi kwa kila mteja wa MCP kabla ya kusambaza mtiririko wa uidhinishaji
4. **Usalama wa Kishikio cha Hali**: Seva za MCP **HAZIRUHUSIWI** kuchukulia kuwa na
	kishikio cha hali ya programu ni uthibitishaji na **LAZIMA** ziidhinishe kila
	ombi linalokitumia

## Mbinu Muhimu za Usalama

### 1. Uthibitishaji na Usafishaji wa Ingizo
- **Uthibitishaji wa Ingizo**: Thibitisha hoja za zana kulingana na miundo na kanuni za biashara. Chukulia maudhui yaliyorejeshwa kuwa yasiyoaminika; uthibitishaji pekee hauwezi kuzuia kila udungaji wa maagizo.
- **Utekelezaji wa Mipangilio ya Vigezo**: Tekeleza uthibitishaji mkali wa JSON schema kwa vigezo vyote vya zana na ingizo za API
- **Uchujaji wa Maudhui**: Tumia zana za ugunduzi kama Microsoft Prompt Shields na Azure Content Safety inapofaa; matokeo yanayopita hayahakikishi usalama wa maudhui
- **Usafishaji wa Matokeo**: Thibitisha na safisha matokeo yote ya modeli kabla ya kuyaonyesha kwa watumiaji au mifumo inayofuata

### 2. Ubora wa Uthibitishaji na Uidhinishaji  
- **Watoa Huduma za Utambulisho wa Nje**: Kabidhi uthibitishaji kwa watoa huduma wa utambulisho walioimarika (Microsoft Entra ID, watoa huduma wa OAuth 2.1) badala ya kutekeleza uthibitishaji maalum
- **Usajili wa Mteja**: Pendelea Client ID Metadata Documents au usajili wa awali; tumia Dynamic Client Registration iliyoacha kutumika kwa ajili ya uoanifu pekee
- **Ugunduzi wa OAuth**: Chapisha metadata ya rasilimali ya RFC 9728 na
  `resource_metadata` changamoto. Jumuisha RFC 8707 `resource` katika maombi yote mawili ya
  uidhinishaji na tokeni
- **PKCE na uthibitishaji wa majibu**: Tumia S256. Thibitisha RFC 9207 iliyopo `iss`
  kwa kulinganisha kamili kabla ya kubadilishana tokeni hata bila kutangazwa;
  kataa thamani `iss` inapokuwa imetangazwa kuwa inatumika
- **Vitambulisho vinavyofungamanishwa na mtoaji**: Fungamanisha usajili na tokeni na mtoaji;
  jisajili upya unapobadilisha seva za uidhinishaji
- **Upataji wa Metadata**: Tumia vidhibiti vya utambulisho vya CIMD/uhakiki wa uelekezaji upya na SSRF
  kwa anwani zilizotatuliwa, uelekezaji upya, mabadiliko ya DNS, ukubwa na muda wa kusubiri
- **Ruhusa za Kina**: Tekeleza ruhusa za kina mahususi kwa kila zana, kwa kufuata kanuni ya kutoa haki za chini kabisa
- **Usimamizi wa Mzunguko wa Maisha wa Tokeni**: Tumia tokeni za ufikiaji za muda mfupi zenye mzunguko salama na uthibitishaji sahihi wa hadhira
- **Uthibitishaji wa vipengele vingi**: Hitaji MFA kwa ufikiaji wa kiutawala wa binadamu; tumia vitambulisho visivyoingiliana vinavyofaa kwa mizigo ya huduma

### 3. Itifaki Salama za Mawasiliano
- **Usalama wa Tabaka la Usafirishaji**: Tumia HTTPS pamoja na uthibitishaji sahihi wa cheti
	kwa mawasiliano ya MCP ya HTTP ya mbali; tumia utengaji wa michakato na vitambulisho vya mazingira
	kwa seva za stdio za ndani
- **Usimbaji Fiche wa Mwisho-hadi-Mwisho**: Tekeleza tabaka za ziada za usimbaji fiche kwa data nyeti sana inaposafirishwa na inapohifadhiwa
- **Usimamizi wa Vyeti**: Dumisha usimamizi ufaao wa mzunguko wa maisha wa vyeti kwa michakato ya kufanya upya kiotomatiki
- **Utekelezaji wa Toleo la Itifaki**: Tumia MCP `2026-07-28`, jumuisha metadata ya
	toleo linalohitajika katika kila ombi, na ukatae matoleo yasiyotumika

### 4. Uwekaji Kikomo wa Kiwango na Ulinzi wa Rasilimali wa Kina
- **Uwekaji Kikomo wa Kiwango wa Tabaka Nyingi**: Weka kikomo cha kiwango kulingana na mtumiaji, kitambulisho,
  operesheni, zana na rasilimali ili kuzuia matumizi mabaya
- **Uwekaji Kikomo wa Kiwango Unaobadilika**: Tumia uwekaji kikomo wa kiwango unaotegemea ujifunzaji wa mashine na unaobadilika kulingana na mifumo ya matumizi na viashiria vya vitisho
- **Usimamizi wa Kiwango cha Rasilimali**: Weka mipaka inayofaa kwa rasilimali za kimahesabu, matumizi ya kumbukumbu na muda wa utekelezaji
- **Ulinzi dhidi ya DDoS**: Tekeleza mifumo ya kina ya ulinzi dhidi ya DDoS na uchanganuzi wa trafiki

### 5. Uwekaji Kumbukumbu na Ufuatiliaji wa Kina
- **Uwekaji Kumbukumbu wa Ukaguzi Uliopangwa**: Tekeleza kumbukumbu za kina zinazoweza kutafutwa kwa operesheni zote za MCP, utekelezaji wa zana na matukio ya usalama
- **Ufuatiliaji wa Usalama wa Wakati Halisi**: Tekeleza mifumo ya SIEM yenye ugunduzi wa hitilafu unaotumia AI kwa mizigo ya MCP
- **Uwekaji Kumbukumbu Unaoheshimu Faragha**: Rekodi matukio ya usalama huku ukiheshimu mahitaji na kanuni za faragha ya data
- **Ujumuishaji wa Majibu ya Matukio**: Unganisha mifumo ya uwekaji kumbukumbu na mtiririko wa kazi wa majibu ya matukio ya kiotomatiki

### 6. Mbinu Zilizoimarishwa za Hifadhi Salama
- **Moduli za Usalama wa Vifaa**: Tumia hifadhi ya funguo inayolindwa na HSM (Azure Key Vault, AWS CloudHSM) kwa operesheni muhimu za kriptografia
- **Usimamizi wa Funguo za Usimbaji Fiche**: Tekeleza mzunguko ufaao wa funguo, utenganishaji na vidhibiti vya ufikiaji wa funguo za usimbaji fiche
- **Usimamizi wa Siri**: Hifadhi funguo zote za API, tokeni na vitambulisho katika mifumo maalum ya usimamizi wa siri
- **Uainishaji wa Data**: Panga data kulingana na viwango vya unyeti na utumie hatua zinazofaa za ulinzi

### 7. Usimamizi wa Kina wa Tokeni
- **Kuzuia Upitishaji wa Tokeni**: Piga marufuku waziwazi mifumo ya kupitisha tokeni inayokwepa vidhibiti vya usalama
- **Uthibitishaji wa Hadhira**: Thibitisha kila mara kwamba madai ya hadhira ya tokeni yanaendana na utambulisho wa seva ya MCP iliyokusudiwa
- **Uidhinishaji Unaotegemea Madai**: Tekeleza uidhinishaji wa kina kwa kutegemea madai ya tokeni na sifa za mtumiaji
- **Ufungamanishaji wa Tokeni**: Thibitisha kwamba tokeni zinalenga rasilimali ya MCP iliyokusudiwa na
	ufungamanishe vishikio vya hali ya programu upande wa seva na mhusika aliyethibitishwa

### 8. Hali Salama ya Programu

- **Vishikio vya Hali vya Kriptografia**: Tengeneza vishikio visivyo wazi na visivyoweza kutabirika
	kwa hali inayodumu katika maombi mengi
- **Ufungamanishaji Mahususi kwa Mtumiaji**: Fungamanisha kila kishikio upande wa seva na
	mhusika aliyethibitishwa; usiamini kitambulisho cha mtumiaji kilichotolewa na mteja
- **Vidhibiti vya Mzunguko wa Maisha**: Maliza muda na batilisha vishikio, na fafanua jinsi wapigaji
	wanavyoweza kurejesha hali iliyozeeka
- **Uidhinishaji kwa Kila Ombi**: Kagua upya uidhinishaji kila kishikio
	kinapowasilishwa; kishikio ni jina, si kitambulisho

### 9. Vidhibiti vya Usalama Mahususi kwa AI
- **Ulinzi dhidi ya Udungaji wa Maagizo**: Tumia Microsoft Prompt Shields pamoja na mbinu za kuangazia, vitenganishi na uwekaji alama wa data
- **Kuzuia Uwekaji Sumu wa Zana**: Thibitisha metadata ya zana, fuatilia mabadiliko yanayobadilika na hakiki uadilifu wa zana
- **Uthibitishaji wa Matokeo ya Modeli**: Changanua matokeo ya modeli ili kugundua uvujaji wa data, maudhui hatari au ukiukaji wa sera za usalama
- **Ulinzi wa Dirisha la Muktadha**: Tekeleza vidhibiti vya kuzuia mashambulizi ya kuweka sumu na kudanganya dirisha la muktadha

### 10. Usalama wa Utekelezaji wa Zana
- **Utekelezaji katika Mazingira Tenga**: Tekeleza zana katika mazingira yaliyotengwa ya kontena yenye mipaka ya rasilimali
- **Kizuizi cha mfumo wa faili**: Badilisha njia ziwe za kanoniki na tatua viungo vya mfano kabla ya kutekeleza
  saraka inayoruhusiwa; kigezo cha njia au URI ya rasilimali si uidhinishaji
- **Utenganishaji wa Haki**: Tekeleza zana kwa kutumia haki za chini kabisa zinazohitajika na akaunti tofauti za huduma
- **Utengaji wa Mtandao**: Tekeleza ugawaji wa mtandao katika mazingira ya utekelezaji wa zana
- **Ufuatiliaji wa Utekelezaji**: Fuatilia utekelezaji wa zana ili kugundua tabia isiyo ya kawaida, matumizi ya rasilimali na ukiukaji wa usalama

### 11. Uthibitishaji Endelevu wa Usalama
- **Majaribio ya Usalama ya Kiotomatiki**: Jumuisha majaribio ya usalama katika mabomba ya CI/na CD kwa kutumia zana kama GitHub Advanced Security
- **Usimamizi wa Athari za Usalama**: Changanua utegemezi wote mara kwa mara, ikijumuisha modeli za AI na huduma za nje
- **Majaribio ya Kupenya**: Fanya tathmini za usalama za mara kwa mara zinazolenga hasa utekelezaji wa MCP
- **Ukaguzi wa Usalama wa Msimbo**: Tekeleza ukaguzi wa lazima wa usalama kwa mabadiliko yote ya msimbo yanayohusiana na MCP

### 12. Usalama wa Msururu wa Ugavi wa AI
- **Uhakiki wa Vipengele**: Thibitisha asili, uadilifu na usalama wa vipengele vyote vya AI (modeli, embeddings, API)
- **Usimamizi wa Utegemezi**: Dumisha orodha za sasa za utegemezi wote wa programu na AI pamoja na ufuatiliaji wa udhaifu
- **Hifadhi Zinazoaminika**: Tumia vyanzo vilivyothibitishwa na vinavyoaminika kwa modeli, maktaba na zana zote za AI
- **Ufuatiliaji wa Msururu wa Ugavi**: Fuatilia mara kwa mara watoa huduma za AI na hifadhi za modeli ili kugundua uvamizi

## Miundo ya Kina ya Usalama

### Maelezo ya zamani

[Roots, Sampling, Logging na DCR zimepitwa na wakati, hazijaondolewa](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Pendelea hoja zilizo wazi, API za moja kwa moja za watoa huduma wa LLM, stderr/OpenTelemetry,
na CIMD au usajili wa awali. Uwekaji kumbukumbu wa itifaki uliobaki hutumia
`_meta["io.modelcontextprotocol/logLevel"]`, si `logging/setLevel`.

### Usanifu wa Zero Trust kwa MCP
- **Usimwamini Mtu Yeyote, Thibitisha Kila Wakati**: Tekeleza uthibitishaji endelevu kwa washiriki wote wa MCP
- **Ugawaji Mdogo**: Tenga vipengele vya MCP kwa vidhibiti vya kina vya mtandao na utambulisho
- **Ufikiaji wa Masharti**: Tekeleza vidhibiti vya ufikiaji vinavyotegemea hatari na kubadilika kulingana na muktadha na tabia
- **Tathmini Endelevu ya Hatari**: Tathmini hali ya usalama kwa nguvu kulingana na viashiria vya sasa vya vitisho

### Utekelezaji wa AI Unaohifadhi Faragha
- **Upunguzaji wa Data**: Fichua data ya kiwango cha chini tu inayohitajika kwa kila operesheni ya MCP
- **Faragha Tofauti**: Tekeleza mbinu zinazohifadhi faragha kwa uchakataji wa data nyeti
- **Usimbaji Fiche wa Kihomomofiki**: Tumia mbinu za kina za usimbaji fiche ili kufanya hesabu salama kwenye data iliyosimbwa fiche
- **Ujifunzaji Shirikishi**: Tekeleza mbinu za ujifunzaji uliosambazwa zinazohifadhi data mahali ilipo na kulinda faragha

### Majibu ya Matukio kwa Mifumo ya AI
- **Taratibu za Matukio Mahususi kwa AI**: Tengeneza taratibu za majibu ya matukio zinazolenga vitisho mahususi vya AI na MCP
- **Jibu la Kiotomatiki**: Tekeleza udhibiti na urekebishaji wa kiotomatiki kwa matukio ya kawaida ya usalama wa AI  
- **Uwezo wa Uchunguzi wa Kiforensiki**: Dumisha utayari wa uchunguzi wa kiforensiki kwa uvamizi wa mifumo ya AI na ukiukaji wa data
- **Taratibu za Urejeshaji**: Weka taratibu za kurejesha huduma baada ya modeli ya AI kuwekewa sumu, mashambulizi ya udungaji wa maagizo na uvamizi wa huduma

## Rasilimali na Viwango vya Utekelezaji

### 🏔️ Mafunzo ya Usalama kwa Vitendo
- **[Warsha ya MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** - Warsha ya kina ya vitendo kuhusu kulinda seva za MCP katika Azure
- **[Mwongozo wa OWASP wa Usalama wa MCP kwenye Azure](https://microsoft.github.io/mcp-azure-security-guide/)** - Usanifu rejea na mwongozo wa utekelezaji wa OWASP MCP Top 10

### Nyaraka Rasmi za MCP
- [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Vipimo vya sasa vya itifaki ya MCP
- [Mbinu Bora za Usalama za MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Mwongozo rasmi wa usalama
- [Vipimo vya Uidhinishaji vya MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - Miundo ya uidhinishaji wa HTTP
- [Usafirishaji wa MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Mahitaji ya usafirishaji

### Suluhisho za Usalama za Microsoft
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Ulinzi wa kina dhidi ya udungaji wa maagizo
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Uchujaji wa kina wa maudhui ya AI
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Usimamizi wa utambulisho na ufikiaji wa biashara
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Usimamizi salama wa siri na vitambulisho
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Uchanganuzi wa usalama wa msururu wa ugavi na msimbo

### Viwango na Miundo ya Usalama
- [Mbinu Bora za Usalama za OAuth 2.1](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Mwongozo wa sasa wa usalama wa OAuth
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Hatari za usalama wa programu za wavuti
- [OWASP Top 10 for LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) - Hatari za usalama mahususi kwa AI
- [Mfumo wa NIST wa Usimamizi wa Hatari za AI](https://www.nist.gov/itl/ai-risk-management-framework) - Usimamizi wa kina wa hatari za AI
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Mifumo ya usimamizi wa usalama wa taarifa

### Miongozo ya Utekelezaji na Mafunzo
- [Azure API Management kama Lango la Uthibitishaji la MCP](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Miundo ya uthibitishaji wa biashara
- [Microsoft Entra ID pamoja na Seva za MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Uunganishaji wa mtoa huduma wa utambulisho
- [Utekelezaji wa Hifadhi Salama ya Tokeni](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Mbinu bora za usimamizi wa tokeni
- [AI ya Siri](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Linda data na modeli zinapotumika kwa kutumia kompyuta ya siri

### Nyenzo za Juu za Usalama
- [Mzunguko wa Maisha wa Uundaji Salama wa Microsoft](https://www.microsoft.com/sdl) - Mbinu salama za uundaji
- [Mwongozo wa Red Team ya AI](https://learn.microsoft.com/security/ai-red-team/) - Upimaji wa usalama mahususi kwa AI
- [Uundaji wa Miundo ya Vitisho kwa Mifumo ya AI](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Mbinu ya uundaji wa miundo ya vitisho vya AI
- [Uhandisi wa Faragha kwa AI](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Mbinu za AI zinazohifadhi faragha

### Uzingatiaji wa Kanuni na Utawala
- [Uzingatiaji wa GDPR kwa AI](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Uzingatiaji wa faragha katika mifumo ya AI
- [Mfumo wa Utawala wa AI](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Utekelezaji wa AI inayowajibika
- [SOC 2 kwa Huduma za AI](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Vidhibiti vya usalama kwa watoa huduma za AI
- [Uzingatiaji wa HIPAA kwa AI](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Mahitaji ya uzingatiaji wa AI katika huduma za afya

### DevSecOps na Uendeshaji Kiotomatiki
- [Mtiririko wa DevSecOps kwa AI](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Miundo salama ya uundaji wa AI
- [Upimaji wa Usalama Kiotomatiki](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Uthibitishaji endelevu wa usalama
- [Usalama wa Miundombinu kama Msimbo](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Usambazaji salama wa miundombinu
- [Usalama wa Kontena kwa AI](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Usalama wa uwekaji wa mizigo ya kazi ya AI kwenye kontena

### Ufuatiliaji na Mwitikio wa Matukio  
- [Azure Monitor kwa Mizigo ya Kazi ya AI](https://learn.microsoft.com/azure/azure-monitor/overview) - Masuluhisho ya kina ya ufuatiliaji
- [Mwitikio kwa Matukio ya Usalama wa AI](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Taratibu za matukio mahususi kwa AI
- [SIEM kwa Mifumo ya AI](https://learn.microsoft.com/azure/sentinel/overview) - Usimamizi wa taarifa na matukio ya usalama
- [Taarifa za Ujasusi wa Vitisho za Microsoft Sentinel](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Unganisha milisho ya taarifa za ujasusi wa vitisho na ufuatiliaji wa usalama

## 🔄 Uboreshaji Endelevu

### Endelea Kufuatilia Viwango Vinavyobadilika
- **Masasisho ya Vipimo vya MCP**: Fuatilia mabadiliko rasmi ya vipimo vya MCP na ushauri kuhusu usalama
- **Taarifa za Ujasusi wa Vitisho**: Jiandikishe kupokea milisho ya vitisho vya usalama wa AI na hifadhidata za udhaifu  
- **Ushiriki wa Jamii**: Shiriki katika mijadala na vikundi kazi vya jamii ya usalama wa MCP
- **Tathmini za Mara kwa Mara**: Fanya tathmini za mkao wa usalama kila robo mwaka na usasishe mbinu ipasavyo

### Kuchangia Usalama wa MCP
- **Utafiti wa Usalama**: Changia katika utafiti wa usalama wa MCP na programu za kufichua udhaifu
- **Kushiriki Mbinu Bora**: Shiriki utekelezaji wa usalama na mafunzo uliyopata na jamii
- **Uundaji wa Viwango**: Shiriki katika uundaji wa vipimo vya MCP na kuunda viwango vya usalama
- **Uundaji wa Zana**: Tengeneza na ushiriki zana na maktaba za usalama kwa mfumo ikolojia wa MCP

---

*Hati hii inaakisi mbinu bora za usalama wa MCP kufikia Septemba 9, 2026,
kwa kuzingatia Vipimo vya MCP `2026-07-28`. Mbinu za usalama zinapaswa kukaguliwa mara kwa mara
kadiri itifaki na mazingira ya vitisho yanavyobadilika.*

## Jambo la Kukumbuka

Idhinisha kila operesheni kivyake, chukulia maudhui ya nje kuwa yasiyoaminika,
na linda hali bila kutegemea kuwa na kishikio.

## Hatua Inayofuata

- Iliyotangulia: [Somo la usalama](./README.md)
- Inayofuata kwa hiari: [Mbinu Bora za Usalama wa MCP](./mcp-security-best-practices.md)
- Rudi kwa: [Muhtasari wa Moduli ya Usalama](./README.md)
- Endelea na safari kuu: [Uthibitishaji rahisi](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->