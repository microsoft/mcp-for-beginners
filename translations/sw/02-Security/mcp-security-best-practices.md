# Mbinu bora za usalama za MCP

Somo hili linazingatia [Uainisho wa MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Kiwango:** Marejeo ya kiwango cha kati hadi cha juu. **Muda unaokadiriwa:** dakika 30,
bila kujumuisha usanidi.

**Mahitaji ya awali:** Kamilisha [somo la usalama](./README.md) kwanza. A
**JWT** ni muundo wa tokeni unaobeba madai; hadhira yake hutaja
huduma inayokusudiwa, na wigo wake hutaja shughuli zinazoruhusiwa. Maneno ya
[kiwango cha juu](./README.md#terms-for-the-advanced-references) yanaeleza MRTR,
PKCE na usajili wa mteja.

## Malengo ya kujifunza

Baada ya kusoma marejeo haya, utaweza:

- Kutofautisha uthibitishaji wa tokeni, umiliki wa hali na ukaguzi wa maudhui ya zana.
- Kuchagua sehemu za orodha ya ukaguzi wa usalama zinazohusika na ukaguzi wa seva.

## Chagua njia ya ukaguzi

Anza na usalama wa tokeni, vidhibiti vya hali, vitisho mahususi vya AI na ruhusa
(sehemu za 1–4). Sehemu za 5–12 zinashughulikia mbinu za hiari za uendeshaji na biashara
kubwa. Kwa kila udhibiti, tambua kipengele kinachoutekeleza na
ushahidi ambao utakagua; orodha ya ukaguzi pekee hailindi seva.

**Angalia:** Ikiwa mpigaji simu atawasilisha tokeni halali ya seva tofauti, je, seva hii
inapaswa kuikubali? Hapana. Tokeni lazima itolewe kwa ajili ya seva hii na itimize mahitaji yake ya
uidhinishaji, ikijumuisha wigo wowote unaohitajika.

> **Muhimu:** Hati hii inazingatia
> [Uainisho wa MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> na hati rasmi ya
> [Mbinu Bora za Usalama za MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Fuata [uainisho wa uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
na [orodha ya sasa ya ukaguzi wa modeli ya ombi](./README.md#secure-the-current-request-model).
Tumia [mfano wa uidhinishaji unaoweza kuendeshwa](./samples/cimd-dcr-auth/README.md) ili
kufanyia mazoezi uthibitishaji wa JWT kwa kila ombi na wigo mahususi kwa kila operesheni.

## Mipaka ya sasa ya itifaki

MCP `2026-07-28` haina hali: hakuna `initialize`, vichwa vya kipindi cha itifaki, wala
mtiririko wa GET wa kujitegemea. Gundua uwezo kwa kutumia `server/discover` na utume
sehemu zilizohifadhiwa za `_meta` kila ombi. Kwenye HTTP, linganisha toleo,
mbinu na operesheni iliyotajwa katika `MCP-Protocol-Version`, `Mcp-Method`, na
`Mcp-Name`. Thibitisha `Host` na ikiwa ipo `Origin`.

Matokeo hubeba `resultType`; weka vidokezo vya akiba vinavyotegemea mpigaji simu kuwa vya faragha na
uidhinishe tena usomaji uliohifadhiwa kwenye akiba. Ingizo la ziada hutumia MRTR, si
maombi huru yaliyoanzishwa na seva. Funga `requestState` yenye ulinzi wa uadilifu kwa
mpigaji simu, operesheni ya awali na muda wa kuisha; uidhinishe tena majaribio na utekeleze
matumizi ya mara moja inapohitajika.

## 🏔️ Mafunzo ya Usalama kwa Vitendo

Kwa uzoefu wa vitendo wa utekelezaji, tunapendekeza **[Warsha ya MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** - safari elekezi ya kina ya kulinda seva za MCP kwenye Azure. Warsha hii inashughulikia hatari zote za OWASP MCP Top 10 kwa kutumia mbinu ya "ina udhaifu → tumia udhaifu → rekebisha → thibitisha".

Mbinu zote katika hati hii zinapatana na **[Mwongozo wa Usalama wa OWASP MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/)** kwa mwongozo wa utekelezaji mahususi wa Azure.

## Mbinu Muhimu za Usalama kwa Utekelezaji wa MCP

Model Context Protocol inaleta changamoto za kipekee za usalama zinazoenda
zaidi ya usalama wa kawaida wa programu. Mbinu hizi zinashughulikia mahitaji ya msingi
na vitisho mahususi vya MCP, ikijumuisha sindikizo la maelekezo,
sumu ya zana, utekaji nyara wa vidhibiti vya hali, matatizo ya naibu aliyechanganyikiwa na
udhaifu wa kupitisha tokeni.

### **Mahitaji ya Lazima ya Usalama** 

**Mahitaji Muhimu kutoka kwa Uainisho wa MCP:**

> **HAZIRUHUSIWI**: seva za MCP **HAZIRUHUSIWI** kukubali tokeni zozote ambazo hazikutolewa waziwazi kwa seva ya MCP
> 
> **LAZIMA**: seva za MCP zinazotekeleza uidhinishaji **LAZIMA** zithibitishe maombi YOTE yanayoingia
>  
> **HAZIRUHUSIWI**: seva za MCP **HAZIRUHUSIWI** kuchukulia umiliki wa kidhibiti cha hali kama uthibitishaji
>
> **LAZIMA**: seva za proksi za MCP zinazotumia kitambulisho tuli cha mteja mwingine **LAZIMA**
> zipate idhini kwa kila mteja wa MCP kabla ya kupeleka uidhinishaji

---

## 1. **Usalama wa Tokeni na Uthibitishaji**

**Vidhibiti vya Uthibitishaji na Uidhinishaji:**
   - **Ukaguzi Madhubuti wa Uidhinishaji**: Fanya ukaguzi wa kina wa mantiki ya uidhinishaji wa seva za MCP ili kuhakikisha kuwa watumiaji na wateja waliokusudiwa pekee ndio wanaoweza kufikia rasilimali
   - **Ujumuishaji wa Mtoa Huduma wa Utambulisho wa Nje**: Tumia watoa huduma wa utambulisho walioimarika kama Microsoft Entra ID badala ya kutekeleza uthibitishaji maalum
   - **Uthibitishaji wa Hadhira ya Tokeni**: Thibitisha kila mara kuwa tokeni zilitolewa waziwazi kwa seva yako ya MCP - usikubali kamwe tokeni za mfumo wa juu
   - **Mzunguko Sahihi wa Maisha ya Tokeni**: Tekeleza mzunguko salama wa tokeni na sera za kuisha muda wake, na uzuie mashambulizi ya kurudia tokeni
   - **Ugunduzi wa rasilimali**: Chapisha metadata ya RFC 9728 na `resource_metadata`
     changamoto; jumuisha RFC 8707 `resource` katika maombi ya uidhinishaji na tokeni
   - **Ufungamanisho wa mtoaji**: Hifadhi usajili na tokeni kwa kutumia mtoaji kama ufunguo na
     jisajili tena kwa seva mpya ya uidhinishaji iliyochaguliwa

**Hifadhi Salama ya Tokeni:**
   - Tumia Azure Key Vault au hifadhi salama zinazofanana za kitambulisho kwa siri zote
   - Tekeleza usimbaji fiche wa tokeni zikiwa zimehifadhiwa na zinaposafirishwa
   - Badilisha kitambulisho mara kwa mara na fuatilia ufikiaji usioidhinishwa

## 2. **Usalama wa Kidhibiti cha Hali na Usafirishaji**

**Mbinu Salama za Hali ya Programu:**

- **Vidhibiti Fiche vya Hali**: Tumia vidhibiti salama visivyotabirika kwa
   hali ya programu inayodumu katika maombi mengi
- **Ufungamanisho Mahususi kwa Mtumiaji**: Funga vidhibiti upande wa seva kwa
   mhusika aliyethibitishwa na ukatae matumizi tena ya mtumiaji mwingine
- **Usimamizi wa Mzunguko wa Maisha**: Mudaisha na batilisha vidhibiti ili kupunguza muda wa
   kuathirika
- **Uidhinishaji kwa Kila Ombi**: Usichukulie kamwe kidhibiti cha hali kama uthibitishaji;
   uidhinishe kila ombi linalowasilisha kidhibiti hicho

**Usalama wa Tabaka la Usafirishaji:**

- Taka HTTPS kwa usafirishaji wa HTTP wa mbali katika mazingira ya uzalishaji
- Tumia utenganishaji wa michakato na vitambulisho vya mazingira kwa seva za ndani za stdio
- Sanidi TLS ya kisasa kwa mzunguko na uthibitishaji sahihi wa cheti

## 3. **Ulinzi dhidi ya Vitisho Mahususi vya AI** 🤖

**Ulinzi dhidi ya Sindikizo la Maelekezo:**
   - **Microsoft Prompt Shields**: Tekeleza AI Prompt Shields ili kugundua na kuchuja maagizo hasidi kwa kiwango cha juu
   - **Uthibitishaji wa ingizo**: Thibitisha hoja na utekeleze uidhinishaji; uthibitishaji wa ingizo pekee hauzuii kila shambulio la sindikizo la maelekezo au la naibu aliyechanganyikiwa
   - **Mipaka ya maudhui**: Chukulia matokeo ya zana, maandishi ya rasilimali na metadata kuwa
     data isiyoaminika. Vigawanyaji na viainishaji si vidhibiti vya uidhinishaji

**Kuzuia Sumu ya Zana:**
   - **Uthibitishaji wa Metadata ya Zana**: Tekeleza ukaguzi wa uadilifu wa ufafanuzi wa zana na fuatilia mabadiliko yasiyotarajiwa
   - **Ufuatiliaji wa Zana Zinazobadilika**: Fuatilia tabia wakati wa utekelezaji na weka arifa kwa mifumo ya utekelezaji isiyotarajiwa
   - **Mtiririko wa Kazi wa Uidhinishaji**: Hitaji idhini ya wazi ya mtumiaji kwa marekebisho ya zana na mabadiliko ya uwezo

## 4. **Udhibiti wa Ufikiaji na Ruhusa**

**Kanuni ya Haki ya Kiwango cha Chini:**
   - Zipa seva za MCP ruhusa za kiwango cha chini tu zinazohitajika kwa utendaji uliokusudiwa
   - Tekeleza udhibiti wa ufikiaji unaotegemea majukumu (RBAC) wenye ruhusa za kina
   - Kagua ruhusa mara kwa mara na ufuatilie ongezeko la mamlaka mfululizo

**Vidhibiti vya Ruhusa Wakati wa Utekelezaji:**
   - Weka mipaka ya rasilimali ili kuzuia mashambulizi ya kumaliza rasilimali
   - Tumia utenganishaji wa kontena kwa mazingira ya utekelezaji wa zana  
   - Zuia ufikiaji wa mfumo wa faili baada ya kusawazisha njia na kutatua viungo vya ishara;
     hoja za njia zilizo wazi na URI za rasilimali hazitoi ruhusa
   - Tekeleza ufikiaji wa wakati unaohitajika kwa vipengele vya usimamizi

## 5. **Usalama na Ufuatiliaji wa Maudhui**

**Utekelezaji wa Usalama wa Maudhui:**
   - **Ujumuishaji wa Azure Content Safety**: Tumia Azure Content Safety kugundua maudhui hatari, majaribio ya kuvunja vizuizi na ukiukaji wa sera
   - **Uchambuzi wa Tabia**: Tekeleza ufuatiliaji wa tabia wakati wa utekelezaji ili kugundua hitilafu katika seva ya MCP na utekelezaji wa zana
   - **Uwekaji Kumbukumbu wa Kina**: Weka kumbukumbu za majaribio yote ya uthibitishaji, matumizi ya zana na matukio ya usalama katika hifadhi salama isiyoweza kuchezewa

**Ufuatiliaji Endelevu:**
   - Arifa za wakati halisi kwa mifumo inayotia shaka na majaribio ya ufikiaji usioidhinishwa  
   - Ujumuishaji na mifumo ya SIEM kwa usimamizi wa kati wa matukio ya usalama
   - Ukaguzi wa usalama na majaribio ya kupenya ya utekelezaji wa MCP mara kwa mara

## 6. **Usalama wa Msururu wa Ugavi**

**Uhakiki wa Vipengele:**
   - **Uchanganuzi wa Vitegemezi**: Tumia uchanganuzi wa kiotomatiki wa udhaifu kwa vitegemezi vyote vya programu na vipengele vya AI
   - **Uthibitishaji wa Asili**: Thibitisha asili, leseni na uadilifu wa modeli, vyanzo vya data na huduma za nje
   - **Vifurushi Vilivyosainiwa**: Tumia vifurushi vilivyosainiwa kwa njia fiche na uthibitishe sahihi kabla ya kupeleka

**Mtiririko Salama wa Uendelezaji:**
   - **GitHub Advanced Security**: Tekeleza uchanganuzi wa siri, uchanganuzi wa vitegemezi na uchanganuzi tuli wa CodeQL
   - **CI/Usalama wa CD**: Jumuisha uthibitishaji wa usalama katika mitiririko ya kazi ya upelekaji wa kiotomatiki
   - **Uadilifu wa Kifaa Kilichoundwa**: Tekeleza uthibitishaji wa kriptografia kwa vifaa na usanidi uliotumwa

## 7. **Usalama wa OAuth na Kuzuia Naibu Aliyechanganyikiwa**

**Utekelezaji wa OAuth 2.1:**

- **PKCE**: Tumia mtiririko wa msimbo wa uidhinishaji wenye **S256**
- **Usajili wa mteja**: Pendelea Client ID Metadata Documents au
  usajili wa awali; tumia Dynamic Client Registration iliyoachwa rasmi kama
  mbadala wa uoanifu pekee
- **Idhini ya wazi**: Proksi za MCP zinazotumia kitambulisho tuli cha mteja mwingine lazima
  zipate idhini kwa kila mteja wa MCP kabla ya kupeleka uidhinishaji
- **Uthibitishaji wa URI ya uelekezaji upya**: Hitaji ukaguzi sahihi kabisa wa URI ya uelekezaji upya na kitambulisho cha mteja
- **Mtoaji wa jibu**: Linganisha RFC 9207 ikiwa ipo `iss` kwa usahihi kabisa na
  mtoaji aliyethibitishwa na kurekodiwa kabla ya kuelekeza upya, hata kama hakutangazwa.
  Kataa mtoaji akikosekana `iss` wakati usaidizi ulipotangazwa, kabla ya kubadilishana msimbo
- **CIMD na SSRF ya ugunduzi**: Thibitisha utambulisho wa metadata na URI za uelekezaji upya.
  Zuia trafiki inayotoka, IP zilizotatuliwa, uelekezaji upya, mabadiliko ya DNS, ukubwa wa majibu na
  muda wa kusubiri; usidhani kuwa URL ya HTTPS ni salama kuichukua

### Maelezo ya urithi

[Roots, Sampling, Logging na DCR vimeacha kutumika](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
lakini havijaondolewa katika toleo hili. Pendelea hoja za njia zilizo wazi zenye vizuizi,
API za mtoa huduma moja kwa moja, stderr/OpenTelemetry na CIMD au usajili wa awali.
Ikiwa uwekaji kumbukumbu wa itifaki utaendelea kutumika, weka `io.modelcontextprotocol/logLevel` katika
kila ombi `_meta`; usitumie mpangilio endelevu wa kiwango cha uwekaji kumbukumbu.

**Usalama wa Proksi:**

- Zuia kukwepa uidhinishaji kwa kutumia vibaya kitambulisho tuli cha mteja
- Tekeleza mitiririko sahihi ya kazi ya idhini kwa ufikiaji wa API za wahusika wengine
- Fuatilia wizi wa msimbo wa uidhinishaji na ufikiaji wa API usioidhinishwa

## 8. **Mwitikio na Urejeshaji wa Matukio**

**Uwezo wa Mwitikio wa Haraka:**
   - **Mwitikio wa Kiotomatiki**: Tekeleza mifumo ya kiotomatiki ya kubadilisha kitambulisho na kudhibiti vitisho
   - **Taratibu za Kurejesha Toleo la Awali**: Uwezo wa kurejesha haraka usanidi na vipengele vinavyojulikana kuwa salama
   - **Uwezo wa Uchunguzi wa Kiforensiki**: Rekodi za ukaguzi na kumbukumbu za kina kwa uchunguzi wa matukio

**Mawasiliano na Uratibu:**
   - Taratibu zilizo wazi za kupandisha ngazi za matukio ya usalama
   - Ujumuishaji na timu za mwitikio wa matukio za shirika
   - Mazoezi ya mara kwa mara ya kuiga matukio ya usalama na mazoezi ya mezani

## 9. **Uzingatiaji na Utawala**

**Uzingatiaji wa Kanuni:**
   - Hakikisha utekelezaji wa MCP unatimizia mahitaji mahususi ya sekta (GDPR, HIPAA, SOC 2)
   - Tekeleza uainishaji wa data na vidhibiti vya faragha kwa uchakataji wa data za AI
   - Dumisha nyaraka za kina kwa ukaguzi wa uzingatiaji

**Usimamizi wa Mabadiliko:**
   - Taratibu rasmi za ukaguzi wa usalama kwa marekebisho yote ya mfumo wa MCP
   - Udhibiti wa matoleo na mitiririko ya kazi ya idhini kwa mabadiliko ya usanidi
   - Tathmini za uzingatiaji na uchanganuzi wa mapengo mara kwa mara

## 10. **Vidhibiti vya Juu vya Usalama**

**Muundo wa Usalama wa Zero Trust:**
   - **Usimwamini Yeyote, Thibitisha Kila Wakati**: Uthibitishaji endelevu wa watumiaji, vifaa na miunganisho
   - **Ugawaji wa Mtandao kwa Sehemu Ndogo**: Vidhibiti vya mtandao vya kina vinavyotenga vipengele mahususi vya MCP
   - **Ufikiaji wa Masharti**: Vidhibiti vya ufikiaji vinavyotegemea hatari na kuendana na muktadha na tabia za sasa

**Ulinzi wa Programu Wakati wa Utekelezaji:**
   - **Kujilinda kwa Programu Wakati wa Utekelezaji (RASP)**: Tekeleza mbinu za RASP ili kugundua vitisho kwa wakati halisi
   - **Ufuatiliaji wa Utendaji wa Programu**: Fuatilia hitilafu za utendaji zinazoweza kuashiria mashambulizi
   - **Sera za Usalama Zinazobadilika**: Tekeleza sera za usalama zinazobadilika kulingana na hali ya sasa ya vitisho

## 11. **Ujumuishaji katika Mfumo wa Usalama wa Microsoft**

**Usalama Kamili wa Microsoft:**
   - **Microsoft Defender for Cloud**: Usimamizi wa hali ya usalama wa wingu kwa mizigo ya kazi ya MCP
   - **Azure Sentinel**: Uwezo wa asili wa wingu wa SIEM na SOAR kwa ugunduzi wa vitisho wa hali ya juu
   - **Microsoft Purview**: Utawala wa data na uzingatiaji kwa mitiririko ya kazi ya AI na vyanzo vya data

**Usimamizi wa Utambulisho na Ufikiaji:**
   - **Microsoft Entra ID**: Usimamizi wa utambulisho wa biashara wenye sera za ufikiaji wa masharti
   - **Usimamizi wa Utambulisho wa Upendeleo (PIM)**: Ufikiaji wa wakati unaohitajika na mitiririko ya kazi ya idhini kwa vipengele vya usimamizi
   - **Ulinzi wa Utambulisho**: Ufikiaji wa masharti unaotegemea hatari na mwitikio wa vitisho wa kiotomatiki

## 12. **Mageuzi Endelevu ya Usalama**

**Kukaa Hivi Karibuni:**
   - **Ufuatiliaji wa Uainisho**: Kukagua mara kwa mara masasisho ya uainisho wa MCP na mabadiliko ya mwongozo wa usalama
   - **Taarifa za Vitisho**: Ujumuishaji wa taarifa za vitisho mahususi vya AI na viashiria vya uvamizi
   - **Ushiriki katika Jumuiya ya Usalama**: Kushiriki kikamilifu katika jumuiya ya usalama ya MCP na programu za kuripoti udhaifu

**Usalama Unaobadilika:**
   - **Usalama wa Kujifunza kwa Mashine**: Tumia ugunduzi wa hitilafu unaotegemea ML kutambua mifumo mipya ya mashambulizi
   - **Uchanganuzi wa Usalama wa Kutabiri**: Tekeleza modeli za utabiri ili kutambua vitisho kabla havijatokea
   - **Uendeshaji wa Kiotomatiki wa Usalama**: Masasisho ya kiotomatiki ya sera za usalama kulingana na taarifa za vitisho na mabadiliko ya uainisho

---

## **Nyenzo Muhimu za Usalama**

### **Nyaraka Rasmi za MCP**
- [Uainisho wa MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Mbinu Bora za Usalama za MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Vipimo vya Uidhinishaji vya MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Rasilimali za Usalama za OWASP MCP**
- [Mwongozo wa Usalama wa OWASP MCP kwa Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Mwongozo kamili wa OWASP MCP Top 10 pamoja na utekelezaji kwenye Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Hatari rasmi za usalama za OWASP MCP
- [Warsha ya Mkutano wa Usalama wa MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - Mafunzo ya vitendo kuhusu usalama wa MCP kwenye Azure

### **Suluhisho za Usalama za Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Usalama wa Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Viwango vya Usalama**
- [Mbinu Bora za Usalama za OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 kwa Miundo Mikubwa ya Lugha](https://genai.owasp.org/)
- [Mfumo wa Usimamizi wa Hatari za AI wa NIST](https://www.nist.gov/itl/ai-risk-management-framework)

### **Miongozo ya Utekelezaji**
- [Lango la Uthibitishaji la MCP la Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID pamoja na Seva za MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Taarifa ya usalama:** Mbinu za usalama za MCP hubadilika haraka. Hakikisha kila wakati unakagua
> toleo la sasa la [Vipimo vya MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
> na [nyaraka rasmi za usalama](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> kabla ya kutekeleza.

## Jambo la Kukumbuka

Uthibitishaji wa tokeni, maamuzi ya ufikiaji, ukaguzi wa umiliki wa hali na ukaguzi wa maudhui
hulinda mipaka tofauti. Hakuna mojawapo inayochukua nafasi ya nyingine.

## Nini Kinafuata

- Iliyotangulia: [Rejeleo la haraka la usalama](./mcp-best-practices.md)
- Hatua inayofuata ya hiari: [Vidhibiti vya Usalama vya MCP](./mcp-security-controls.md)
- Rudi kwa: [Muhtasari wa Moduli ya Usalama](./README.md)
- Endelea na safari kuu: [Uthibitishaji rahisi](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->