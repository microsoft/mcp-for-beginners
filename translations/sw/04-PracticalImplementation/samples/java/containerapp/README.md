# Kikokotoo cha usalama wa maudhui

Somo hili linatumia [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Tumia Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 na
LangChain4j 1.24.1. Mteja wa MCP huchagua waziwazi `2026-07-28`, bila
kutumia njia mbadala ya zamani.

Hili ni tawi la hiari la kiwango cha juu la
[somo la utekelezaji wa vitendo](../../../README.md), linalokadiriwa kuchukua dakika 60–120
bila kujumuisha usanidi, upakuaji na utoaji wa rasilimali za wingu. Unapaswa kuwa
na ujuzi wa Java, kuendesha seva ya HTTP MCP na vigeu vya mazingira.
Majaribio ya nje ya mtandao hayahitaji rasilimali za Azure; zoezi la wavuti linahitaji uwekaji wa modeli ya Microsoft
Foundry, rasilimali ya Azure Content Safety na seva ya kikokotoo inayoendesha.
Huduma za wingu zinaweza kutozwa ada.

Utafuatilia kidokezo kinavyopitia uchujaji, modeli na zana ya kikokotoo, na
kubaini ukaguzi ambao hauchukui nafasi ya uthibitishaji au uidhinishaji.
LangChain4j ni maktaba ya Java inayounganisha modeli na mteja wa MCP. Mwisho
ni anwani ambayo programu hutumia kufikia huduma. Uwekaji wa modeli
ni modeli inayopatikana kupitia mwisho wa huduma.

## Muundo wa mfumo

Mradi huu unaonyesha programu ya wavuti inayotumia ukaguzi wa usalama wa maudhui kabla ya kupitisha vidokezo vya mtumiaji kwa huduma ya kikokotoo kupitia Itifaki ya Muktadha wa Modeli (MCP).

![Mchoro wa mfuatano unaoonyesha uchujaji wa vidokezo, miito ya kikokotoo na uchujaji wa majibu.](../../../../../../translated_images/sw/plant.b079fed84e945b7c.webp)

Hatua ya "Onyesha onyo" kwenye mchoro haijakamilika kwa jibu lisilo salama:
uchanganuzi wa usalama unaoonyeshwa pia unajumuisha maandishi ya jibu lililowekwa alama.

### Jinsi inavyofanya kazi

1. **Ingizo la Mtumiaji**: Mtumiaji huandika kidokezo cha hesabu kwenye kiolesura cha wavuti
2. **Uchujaji wa Usalama wa Maudhui (Ingizo)**: Kidokezo huchanganuliwa na API ya Azure Content Safety
3. **Uamuzi wa Usalama (Ingizo)**:
   - Ikiwa maudhui ni salama (ukali < 2 katika kategoria zote), huendelea hadi kwenye kikokotoo
   - Ikiwa maudhui yameripotiwa kuwa yanaweza kudhuru, mchakato husimama na kuonyesha onyo
4. **Ujumuishaji wa Kikokotoo**: Maudhui salama huchakatwa na LangChain4j, inayowasiliana na seva ya kikokotoo ya MCP
5. **Uchujaji wa Usalama wa Maudhui (Matokeo)**: Jibu la roboti huchanganuliwa na API ya Azure Content Safety
6. **Uamuzi wa Usalama (Matokeo)**:
   - Ikiwa jibu la roboti ni salama, huonyeshwa kwa mtumiaji
   - Ikiwa jibu la roboti limeripotiwa kuwa linaweza kudhuru, sehemu ya jibu
     huonyesha onyo, lakini uchanganuzi wa usalama unaoonyeshwa bado unajumuisha
     maandishi ya jibu lililowekwa alama
7. **Jibu**: Matokeo (ikiwa ni salama) huonyeshwa kwa mtumiaji pamoja na uchanganuzi wote wa usalama

## Tumia Itifaki ya Muktadha wa Modeli pamoja na huduma za kikokotoo

Mradi huu unaonyesha jinsi ya kutumia Itifaki ya Muktadha wa Modeli (MCP) kupiga simu kwa huduma za kikokotoo za MCP kutoka LangChain4j. Utekelezaji hutumia seva ya ndani ya MCP inayoendeshwa kwenye porti 8080 ili kutoa utendakazi wa kikokotoo.

### Sanidi Azure Content Safety

Kabla ya kutumia vipengele vya usalama wa maudhui, unahitaji kuunda rasilimali ya huduma ya Azure Content Safety:

1. Ingia kwenye [Azure Portal](https://portal.azure.com)
2. Bofya "Create a resource" na utafute "Content Safety"
3. Chagua "Content Safety" kisha ubofye "Create"
4. Weka jina la kipekee la rasilimali yako
5. Chagua usajili na kundi la rasilimali (au uunde jipya)
6. Chagua eneo linalotumika (angalia [Upatikanaji wa maeneo](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) kwa maelezo)
7. Chagua kiwango cha bei kinachofaa
8. Bofya "Create" ili kupeleka rasilimali
9. Uwekaji ukikamilika, bofya "Go to resource"
10. Kwenye kidirisha cha kushoto, chini ya "Resource Management", chagua "Keys and Endpoint"
11. Nakili mojawapo ya funguo na URL ya mwisho ili kuzitumia katika hatua inayofuata

### Sanidi vigeu vya mazingira

Weka mwisho wa modeli ya Microsoft Foundry, ufunguo wa API na jina la uwekaji wako
kwenye terminal itakayoanzisha programu. Mfano ufuatao
ni wa PowerShell; badilisha vishikilia nafasi kwenye kompyuta yako na usiwahi kuweka funguo kwenye mfumo wa udhibiti wa matoleo:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

Katika ganda la POSIX, tumia `export` badala yake:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Kwa vipengele vya usalama wa maudhui, weka:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

Programu inahitaji vitambulisho halali. Mipangilio ya Content Safety ikikosekana,
thamani za kishikilia nafasi zitatumika, ambazo hazithibitishi utambulisho; kukosekana kwa
mwisho wa modeli pia huzuia programu kuanza. Usiweke siri kwenye vidokezo au
kushiriki matokeo ya terminal yaliyo na siri hizo.

### Anzisha seva ya kikokotoo ya MCP

Kwenye terminal tofauti, fuata
[maelekezo ya seva ya kikokotoo ya Java](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
ili kujenga na kuendesha seva kwenye localhost:8080. Iache ikiendelea wakati unatumia
programu. Mteja huunganisha kwenye `http://127.0.0.1:8080/mcp` kupitia HTTP
ya Streamable.

## Maelezo ya mradi

Mradi huu unaonyesha ujumuishaji wa Itifaki ya Muktadha wa Modeli (MCP) na LangChain4j ili kupiga simu kwa huduma za kikokotoo. Vipengele muhimu ni pamoja na:

- Kutumia MCP kuunganisha kwenye huduma ya kikokotoo kwa shughuli za msingi za hesabu
- Ukaguzi wa usalama wa maudhui wa tabaka mbili kwenye vidokezo vya mtumiaji na majibu ya roboti
- Ujumuishaji na modeli ya Microsoft Foundry iliyowekwa kupitia LangChain4j
- Kutumia usafirishaji wa HTTP ya Streamable kwa MCP (LangChain4j `StreamableHttpMcpTransport`)
- Imejengwa kwa Java 25 LTS, Spring Boot 4.1.2 na LangChain4j 1.24.1

## Jenga na ujaribu

```powershell
mvn clean verify
```

Endesha hii kutoka `04-PracticalImplementation/samples/java/containerapp` na
tarajia Maven ionyeshe `BUILD SUCCESS`. Ikiwa Maven au Java haipatikani, angalia
matoleo yaliyosakinishwa na terminal `PATH`; ikiwa upakuaji wa vitegemezi hautafaulu, angalia
muunganisho wa sajili na ujaribu tena baada ya kuchunguza hitilafu.

Majaribio ya nje ya mtandao huanzisha seva ya majaribio ya ndani na kukagua ikiwa mteja wa MCP anaweza
kutambua, kuorodhesha na kuita zana kwa kutumia toleo na vichwa vya HTTP vinavyohitajika.
Majaribio mengine hubadilisha huduma za modeli na Content Safety kwa viigaji vya majaribio,
ili yaweze kukagua uchujaji wa ingizo na matokeo bila Azure. Orodha ya zana za
kikokotoo haibadiliki; mteja hajisajili kupokea mabadiliko ya orodha ya zana.

Microsoft Entra ID ni huduma ya Microsoft ya utambulisho na usimamizi wa ufikiaji.
Miito ya moja kwa moja ya Content Safety na modeli ya Microsoft Foundry, Entra ID na uwekaji wa Azure
vinahitaji vitambulisho tofauti na lazima vikaguliwe kivyake.
Programu ya wavuti hufungamana na `127.0.0.1` kwa chaguomsingi; kagua uthibitishaji na
ulinzi wa HTTP kabla ya kuifikisha nje ya kompyuta yako.

## Ujumuishaji wa Content Safety

Mradi hukagua ingizo la mtumiaji na majibu ya mfumo:

1. **Uchujaji wa Ingizo**: Vidokezo vyote vya watumiaji huchanganuliwa kutafuta kategoria za maudhui hatari kama vile matamshi ya chuki, vurugu, kujidhuru na maudhui ya kingono kabla ya kuchakatwa.

2. **Uchujaji wa Matokeo**: Mfumo hukagua majibu yaliyotolewa kupitia
   vichujio vilevile vya usalama wa maudhui. Uchanganuzi huonyesha maandishi yaliyokaguliwa,
   ikiwemo majibu yaliyowekwa alama.

Uchujaji hupunguza hatari lakini hauhakikishi kuwa maudhui yote hatari
yatagunduliwa. Kagua kategoria na viwango vya huduma kulingana na matumizi yako.

## Mteja wa wavuti

Programu inajumuisha kiolesura cha wavuti kinachofaa mtumiaji, kinachomwezesha kuwasiliana na mfumo wa Kikokotoo cha Usalama wa Maudhui:

### Vipengele vya kiolesura cha wavuti

- Fomu rahisi na angavu ya kuingiza vidokezo vya hesabu
- Uthibitishaji wa usalama wa maudhui wa tabaka mbili (wa ingizo na matokeo)
- Maoni ya papo hapo kuhusu usalama wa kidokezo na jibu
- Viashiria vya usalama vilivyowekewa rangi kwa tafsiri rahisi
- Muundo safi na unaojibadilisha unaofanya kazi kwenye vifaa mbalimbali
- Vidokezo vya mfano salama vya kuwaongoza watumiaji

### Tumia mteja wa wavuti

1. Anzisha programu:
   ```sh
   mvn spring-boot:run
   ```

2. Fungua kivinjari chako na uende kwenye `http://localhost:8087`

3. Weka kidokezo cha hesabu katika eneo la maandishi lililotolewa (k.m., "Kokotoa jumla ya 24.5 na 17.3")

4. Bofya "Submit" ili kuchakata ombi lako

5. Tazama matokeo, ambayo yatajumuisha:
   - Uchanganuzi wa usalama wa maudhui wa kidokezo chako
   - Jibu la hesabu (ikiwa kidokezo kilikuwa salama)
   - Uchanganuzi wa usalama wa maudhui wa jibu la roboti
   - Maonyo yoyote ya usalama ikiwa ingizo au matokeo yaliwekwa alama

Kwa mfano ulio hapo juu, jibu lililofaulu linapaswa kuonyesha matokeo ya `41.8`
na uchanganuzi wote wa usalama. Maneno ya modeli yanaweza kutofautiana. Ikiwa programu itashindwa kuanza,
kagua vigeu vya mazingira na uthibitishe kuwa kikokotoo kinasikiliza kwenye
porti 8080. Ikiwa uchujaji au miito ya modeli itashindwa, kagua mwisho husika,
uwekaji, vitambulisho na ufikiaji wa huduma; usichapishe vitambulisho unaposhiriki
hitilafu. Bonyeza Ctrl+C katika kila terminal ili kusimamisha michakato yote miwili ya ndani.
Futa rasilimali zozote za wingu zilizoundwa kwa zoezi hili pekee ukimaliza.

## Kagua na uendelee

**Kagua:** Je, kupita uchujaji wa ingizo kunamaanisha kuwa jibu lililotolewa ni salama
au kwamba mtumiaji ameidhinishwa kuita zana? Hapana. Programu huchuja
jibu kivyake, na uchujaji hautoi ruhusa wala kuhakikisha
usalama.

Programu huchuja kidokezo, huita modeli na kikokotoo kwa ingizo lililokubaliwa,
kisha huchuja jibu. Mfano huu ni onyesho la ndani, si mpaka wa usalama wa
uzalishaji.
Rudi kwenye [zoezi la somo](../../../README.md#exercise) au endelea kwenye
[mbinu bora](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->