# Maabara ya 2: Unganisha wakala wa kivinjari na zana za kisasa za MCP

Jenga wakala wa kuendesha kivinjari kiotomatiki unaogundua zana na kuelekeza ukurasa kwa kutumia
Playwright, na ambao kwa hiari hutuma matokeo ya zana kwa modeli ya Microsoft Foundry.
Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Kiwango:** Wastani. **Muda:** dakika 45–90, bila kujumuisha usanidi, upakuaji,
na utoaji wa rasilimali za wingu.

## Malengo ya kujifunza

- Tofautisha mwenyeji wa wakala, mteja wa MCP, seva na API ya mtoa modeli.
- Gundua uwezo wa seva bila utaratibu wa zamani wa kuanzisha muunganisho.
- Elekeza ukurasa na utoe maudhui yanayoonekana kwa kutumia kivinjari halisi kisicho na kiolesura.
- Badilisha skima za zana za MCP zenye aina na matokeo kuwa ujumbe wa mtoa modeli.
- Weka mipaka ya ruhusa, gharama na mizunguko ya miito ya zana.

## Mahitaji ya awali

Kamilisha [Maabara ya 1](../lab1/README.md), kisha sakinisha CPython **3.13.17**.
Sampuli hii imeweka matoleo maalum ya SDK ya MCP **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
na debugpy ya hiari **1.8.22**. Amri za usakinishaji, njia zote mbili za usafirishaji na majaribio
zimejumuishwa katika [sampuli inayoweza kuendeshwa](code/README.md).

## Jinsi zana ya kivinjari inavyofanya kazi

Seva ya [kivinjari](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) hutumia SDK ya Python na kufunika
API ya Chromium ya Playwright. Playwright hudhibiti kivinjari kutoka Python. Zana pekee ya
seva, `inspect_lesson_page`, hupakia ukurasa uliojumuishwa
kupitia ukamataji wa maombi ya Playwright; maombi mengine yote ya kivinjari
huzuiwa. Hakuna akaunti, ukusanyaji wa data kwenye tovuti, upakiaji wa faili au mabadiliko ya tovuti halisi
yanayohitajika. Hii ni adapta ya kivinjari yenye mipaka iliyowekwa kimakusudi, si mbadala
wa kila zana katika mradi wa nje wa Playwright MCP.

## Endesha na ukague wakala

1. Fuata [maelekezo ya usanidi wa sampuli](code/README.md#install-and-run) na uendeshe `agent.py`
   bila `--model`.
2. Tafuta `MCP 2026-07-28` na `"resultType": "complete"` katika matokeo.
   Matokeo yaliyopangwa yana kichwa `MCP browser lesson` na
   vichwa vidogo: `Browser automation with MCP`, `Discover`, na `Inspect`.
3. Linganisha maandishi yaliyorejeshwa na [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Badilisha
   maandishi katika nakala yako ya ndani, endesha wakala tena na uangalie jinsi matokeo yalivyobadilika.
   Rejesha maandishi ya awali baadaye.

Fungua [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Muunganisho hubainisha toleo
`mode="2026-07-28"` na hutuma `client.session.send_discover("2026-07-28")`
waziwazi, kisha huthibitisha na kutumia jibu. Matokeo ya ugunduzi yaliyohifadhiwa kwenye akiba au yaliyobuniwa
hayatoshi kuthibitisha kuwa seva ilijibu.
SDK huweka toleo la itifaki na uwezo wa mteja kwenye kila ombi;
hakuna utaratibu wa kuanzisha muunganisho wala kipindi cha itifaki kisicho wazi.

Ujumuishaji wa modeli huorodhesha zana na hupitisha kila `input_schema` kwa mtoa huduma,
hurekodi vitambulishi vya miito ya zana ya msaidizi, huita zana iliyochaguliwa, kisha hurudisha
matokeo kamili yaliyopangwa katika ujumbe unaolingana wa zana. Zana zisizojulikana na
hoja zenye muundo usio sahihi husababisha hitilafu iliyo wazi. Raundi nane za modeli huweka kikomo cha mzunguko.

## Unganisha modeli au mwenyeji wa kuona

Njia ya [hiari ya modeli](code/README.md#optional-microsoft-foundry-inference)
hutumia Azure OpenAI katika Microsoft Foundry Models' `/openai/v1/` API. Toa
jina lako la deployment kupitia `AZURE_OPENAI_DEPLOYMENT`. Kuiendesha kwa kutumia `--model`
kunamaanisha kukubali gharama za inference; uendeshaji chaguomsingi haujumuishi gharama hizo.

Kwa mwenyeji wa kuona wa kompyuta ya mezani, anzisha `browser_server.py http` na uongeze seva maalum ya
Streamable HTTP kwenye `http://127.0.0.1:3001/mcp`. Tumia
[Inspector 2.18.0](../inspector/README.md) au toleo la Toolkit linaloauni
itifaki ya sasa. Usichague kila zana kutoka katalogi ya nje kwa sababu tu
unataka muunganisho ufanye kazi. Thibitisha ugunduzi na uwashe zana inayohitajika pekee
kwa zoezi hili.

Ikiwa mwenyeji bado anatuma `initialize`, hilo halithibitishi kuwa inatumia njia ya sasa ya itifaki ya maabara hii.
Tumia mteja wa Python uliowekewa toleo maalum badala ya kushusha toleo kimyakimya.
Mawakala wanaoendeshwa kwenye Foundry ya mbali hawawezi kufikia endpoint hii ya loopback.

## Jaribu na tafakari

Ukiwa kwenye saraka ya moduli, tumia [amri kamili ya majaribio](../README.md#install-and-test-the-complete-module).
Jaribio la kivinjari huendesha Chromium halisi kwenye ukurasa wa majaribio uliojumuishwa; majaribio ya mtoa huduma
hutumia OpenAI SDK halisi pamoja na majibu ya HTTP yenye aina na uelekezaji halisi wa zana za MCP.
Hakuna kitambulisho cha wingu kinachotumika.

Eleza ni mpaka gani unaozuia maudhui ya ukurasa kutumika kama maagizo,
kwa nini zana hii haina kigezo cha URL kiholela, na jinsi sehemu za
`resultType`/`structuredContent` zinavyotofautiana na ujumbe wa mazungumzo wa mtoa huduma.

**Ukaguzi:** Modeli hupokea maandishi ya ukurasa kama data isiyoaminika ya zana, huku
seva ikiwekea urambazaji mipaka kwenye ukurasa wake uliojumuishwa. Matokeo ya MCP hufafanua
mwito wa zana; ujumbe wa mtoa huduma hubeba mazungumzo na jibu la zana.
Maagizo ya modeli pekee hayawezi kuweka mpaka wa utekelezaji.

Ikiwa Chromium haipo, endesha tena amri ya usakinishaji wa kivinjari katika mazingira ya
sampuli. Kwa makosa ya muunganisho au mtoa huduma, angalia
[mwongozo wa utatuzi wa matatizo wa sampuli](code/README.md#troubleshooting).

Umegundua seva na kukagua ukurasa wenye mipaka. Rudi kwenye
somo la [awali: Maabara ya 1](../lab1/README.md), au endelea hadi
[Maabara ya 3: Jenga na utatue hitilafu za seva ya hali ya hewa](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->