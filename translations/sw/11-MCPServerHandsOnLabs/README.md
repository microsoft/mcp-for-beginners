# Maabara za hifadhidata ya MCP na urejeshaji

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Njia hii ya hiari ya kiwango cha juu inafuata moduli ya 10 na kutumia dhana za awali za MCP
katika hali ya rejareja. Jenga seva ya uchanganuzi wa rejareja ya kusoma pekee kwa PostgreSQL,
usalama wa kiwango cha safu (RLS), na urejeshaji wa bidhaa kwa kutumia Azure OpenAI katika Microsoft
Foundry. Tumia **CPython 3.13.17**, **mcp 2.3.0**, na, kwa hiari,
**MCP Inspector 2.18.0**.
Vitegemezi [vilivyobainishwa](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) na
[suluhisho linaloweza kuendeshwa](./solution/README.md) ni sehemu ya mtaala huu.
Uzalishaji ulioboreshwa kwa urejeshaji (RAG) hutumia data iliyorejeshwa kuweka msingi wa
Jibu la ombi lenye mizunguko mingi ya kwenda na kurudi (MRTR) huruhusu seva kumwomba mteja
ingizo linalokosekana kabla ya kukamilisha operesheni.

## Chagua maabara yako inayofuata

Maabara hizi 13 hutumia programu moja ya pamoja; si seva tofauti. Panga
dakika 45–90 kwa kila maabara, bila kujumuisha usanidi, upakuaji na utoaji wa rasilimali za wingu.
Maabara za mwanzo hufafanua muundo; zinazofuata hutegemea usanidi na kazi za hifadhidata
zilizofanywa. Mazoezi ya wingu na mashine mwenyeji ni ya hiari na yanahitaji huduma za ziada.
Sampuli hii ya kufundishia si uthibitisho wa matumizi ya uzalishaji.

| Somo | Lengo | Chanzo au zoezi |
| --- | --- | --- |
| [00 Utangulizi](./00-Introduction/README.md) | Manufaa ya MCP, mahitaji ya rejareja, usanifu, mifumo ya biashara, teknolojia | Sababu za kibiashara na mipaka ya uaminifu |
| [01 Usanifu](./01-Architecture/README.md) | Tabaka, matumizi ya wapangaji wengi, kuunganisha, muda wa maisha wa rasilimali, hitilafu na mabadilishano | `server.py`, `retail.py`, `schema.sql` |
| [02 Usalama](./02-Security/README.md) | RLS, utambulisho wa Azure, uidhinishaji, ukaguzi, majaribio na mwitikio wa vitisho | Ukaguzi wa mhusika mkuu, muktadha wa ndani ya muamala, muundo wa sasa wa uidhinishaji wa HTTP |
| [03 Usanidi](./03-Setup/README.md) | Zana, utoaji wa rasilimali za Azure, kontena, muunganisho, utatuzi wa matatizo, mtiririko wa kazi | Anza na usanidi wa nje ya mtandao; huduma za hiari zinazodhibitiwa na mwendeshaji |
| [04 Hifadhidata](./04-Database/README.md) | Muundo wa rejareja, pgvector, RLS, data sintetiki, utendaji, nakala rudufu na urejeshaji | `schema.sql`, `seed.sql`, uthibitishaji wa hifadhidata halisi |
| [05 Seva](./05-MCP-Server/README.md) | Seva ya SDK, kuunganisha, utambuzi wa muundo, utekelezaji wa hoja, muktadha, hali ya afya, majaribio ya ndani | Rasmi `MCPServer`, ugunduzi, utungaji wa stdio |
| [06 Zana](./06-Tools/README.md) | Uthibitishaji, hoja salama, utambuzi wa muundo, uchanganuzi, hitilafu, uboreshaji | Zana tano zinazoelekezwa na uteuzi wa duka wa MRTR |
| [07 Utafutaji](./07-Semantic-Search/README.md) | Embeddings, pgvector, utafutaji wa kisemantiki/mseto, uboreshaji, mapendekezo | Adapta ya mtoa huduma, uingizaji, upangaji na zana za mapendekezo |
| [08 Majaribio](./08-Testing/README.md) | Majaribio ya kitengo/na ya muunganisho, utatuzi wa hitilafu, mzigo halisi, ufuatiliaji, CI | Majaribio ya SDK ya nje ya mtandao/ya itifaki pamoja na jaribio la RLS la moja kwa moja la hiari |
| [09 VS Code](./09-VS-Code/README.md) | Mipangilio ya mashine mwenyeji, gumzo, utatuzi wa hitilafu, vidokezo, nafasi ya kazi na seva nyingi | Usanidi wa sasa wa stdio na hoja za ombi zilizo wazi |
| [10 Uwekaji](./10-Deployment/README.md) | Kontena la hatua nyingi, Container Apps, mitandao, upatikanaji wa juu wa PostgreSQL, CI/CD, upanuzi, ufuatiliaji | Kontena la Stdio na zoezi la hiari la uwekaji wa mbali lenye masharti; la kuchagua [maabara ya nakala mbili](./10-Deployment/two-replicas/README.md) |
| [11 Ufuatiliaji](./11-Monitoring/README.md) | Application Insights, kumbukumbu, vipimo, arifa, dashibodi, miongozo ya utendaji | Vipimo vya ndani na mazoezi ya hiari ya uangalizi wa wingu |
| [12 Mbinu bora](./12-Best-Practices/README.md) | Utendaji, uimarishaji wa usalama, upanuzi, uendeshaji, gharama, jumuiya | Mradi wa mwisho unaopimika na vigezo vya kukubali matumizi ya uzalishaji |

## Anza hapa

**Safari iliyotangulia:** [moduli ya 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Ikiwa tayari una uzoefu unaolingana wa kuendesha seva na mteja wa MCP,
endelea na hatua hii ya hiari. Uzoefu wa Python, terminali, SQL ya msingi
na vigezo vya mazingira ni muhimu.
Soma [utangulizi](./00-Introduction/README.md), kisha fuata maabara
kwa mpangilio. Anza na [majaribio ya nje ya mtandao](./solution/README.md#run-without-external-services)
kabla ya kutoa rasilimali zozote. Python na upakuaji wa vitegemezi vinahitajika;
Azure, PostgreSQL, Docker na VS Code hazihitajiki kwa majaribio ya nje ya mtandao.

Programu hutoa operesheni za kusoma zilizopewa majina na vigezo badala ya SQL isiyozuiliwa iliyoandikwa na
modeli. Somo kuhusu hoja salama bado linaeleza utambuzi wa muundo na
uchanganuzi bila kudokeza kuwa kichujio cha maneno muhimu cha SQL ni mpaka wa usalama.
Uteuzi wa duka hubainishwa wazi katika kila mwito; ikiwa hakuna uteuzi, hutumika ombi la
mizunguko mingi ya kwenda na kurudi (MRTR), wala si hali ya muunganisho.

## Chagua ukaguzi unaofaa

Majaribio ya nje ya mtandao hujaribu **SDK rasmi halisi**, ugunduzi, stdio ya JSON-RPC,
lazima `resultType`, kukataa matoleo, zana zote tano, MRTR, uthibitishaji wa hoja
na mipaka ya mtoa huduma wa hifadhidata iliyoingizwa./ya mtoa huduma wa hifadhidata iliyoingizwa.
Haya **hayafanyi** uthibitisho wa RLS ya PostgreSQL, ubora wa upangaji wa pgvector, utambulisho wa Azure,
upatikanaji wa uwekaji wa Foundry, mwingiliano na VS Code, ujenzi wa kontena,
au miundombinu ya Azure.

Jaribio la hifadhidata ya moja kwa moja huendeshwa tu pale `TEST_DATABASE_URL` inapotambua hifadhidata ya maabara iliyokwisha
andaliwa, kupandwa data na inayoweza kutupwa. Bila mpangilio huo, pytest
huruka jaribio la moja kwa moja; tumia hifadhidata halisi kukagua RLS. Amri chaguomsingi ya majaribio
haitoi rasilimali za wingu, haiwashi Docker wala kusababisha gharama za wingu.

## Marejeo rasmi

- [Kumbukumbu ya mabadiliko ya marekebisho](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Mbinu bora za usalama](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Jumuiya ya MCP](https://modelcontextprotocol.io/community/communication)

Baada ya mradi wa mwisho, endelea hadi [moduli ya 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->