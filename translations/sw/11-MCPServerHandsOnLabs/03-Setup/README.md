# Usanidi wa mazingira

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia CPython **3.13.17**, **mcp 2.3.0**, na Inspector ya hiari **2.18.0**.
Mwongozo wa [usanidi wa suluhisho](../solution/README.md) ndio mwongozo rasmi wa kutekeleza.
Tenga dakika 45–90 kwa maabara, bila kujumuisha upakuaji na utoaji wa rasilimali za wingu.
Soma [usalama](../02-Security/README.md) kwanza, na uwe na Python, Git na
kihariri tayari. Hifadhidata na Azure ni vya hiari kwa zoezi la nje ya mtandao.

## Malengo ya kujifunza

- Sakinisha na usanidi zana za ukuzaji.
- Toa rasilimali za Azure zinazohitajika kwa mazoezi ya hiari ya watoa huduma.
- Sanidi PostgreSQL na kontena za hiari.
- Thibitisha muunganisho kabla ya kutumia MCP.
- Tatua matatizo ya usanidi na hitilafu za vitegemezi.
- Elewa muundo wa faili na mtiririko wa kazi wa ukuzaji.

## Anza nje ya mtandao

Sakinisha toleo la CPython linalotumika kutoka
[Vipakuliwa vya Python](https://www.python.org/downloads/release/python-31317/).
Tumia Git na kihariri. Ukiwa kwenye mzizi wa hifadhi katika PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Thibitisha kuwa mkalimani anaripoti `3.13.17`. Kifurushi cha majaribio ya nje ya mtandao hutumia vitegemezi vya majaribio pekee pamoja na MCP SDK halisi. Hakihitaji
vitegemezi vya nje pamoja na MCP SDK halisi. Hakihitaji hifadhidata ya/wingu
vitambulisho vya kuingia. Inatarajiwa kuwa jaribio la moja kwa moja la RLS limeachwa wazi bila
`TEST_DATABASE_URL`; kuachwa huko si uthibitisho wa kufaulu kwa RLS.

Kwenye macOS/Linux, tumia amri zilezile pamoja na `.venv/bin/python` badala ya
njia ya kitekelezi cha Windows na sintaksia ya mazingira ya saraka ya ganda lako./sintaksia ya mazingira ya saraka ya ganda lako.
Usizime uthibitishaji wa cheti ili kurekebisha upakuaji wa kifurushi.

## Sanidi hifadhidata halisi

Tumia hifadhidata ya **PostgreSQL ya muda, iliyotengwa** ambayo pgvector imesakinishwa.
Upatikanaji wa matoleo ya PostgreSQL na pgvector hutofautiana kulingana na mtoa huduma na
usakinishaji. Tumia
[maabara ya hifadhidata](../04-Database/README.md) kuunda skima, kuijaza data na
kuunda akaunti ya kuingia yenye ruhusa zilizowekewa mipaka. Usalama wa Tabaka la Usafirishaji (TLS) hulinda trafiki ya mtandao
kati ya programu na huduma ya hifadhidata.

Nakili `.env.example` kwenda `.env` kwa marejeleo ya usanidi wako mwenyewe. Python
haipakii faili hii kiotomatiki. Toa thamani kupitia ganda au utaratibu wa
mazingira wa seva pangishi yako/wa siri. `.env` hupuuzwa na Git na haijumuishwi katika
muktadha wa uundaji wa kontena. Kigezo cha mazingira ni thamani yenye jina inayotolewa
kwa mchakato; jina la chanzo cha data (DSN) ni mfuatano wa muunganisho unaotambulisha
hifadhidata na akaunti ya kuingia.

Weka `DATABASE_URL` kuwa DSN ya akaunti ya muda ya kuendeshea programu yenye ruhusa zilizowekewa mipaka, na uweke
`ALLOWED_STORES=seattle` katika usanidi unaoaminika wa mchakato. Usiweke nywila
kwenye historia ya amri au faili inayofuatiliwa. Katika VS Code, tumia usanidi unaotegemea kidokezo ulio katika
usanidi katika [maabara ya 09](../09-VS-Code/README.md).

## Ongeza Microsoft Foundry pale tu inapohitajika

Zana za afya za/skima ya mauzo/hazihitaji uwekaji wa embedding. Utafutaji na
uingizaji wa data vinauhitaji. Kwa kutumia utaratibu wa utoaji rasilimali ulioidhinishwa na shirika lako:

1. Chagua usajili, eneo, kikundi cha rasilimali na bajeti ya Azure inayokusudiwa.
1. Toa rasilimali ya Azure OpenAI katika Microsoft Foundry na utekeleze
   muundo wa embedding unaotumia vipimo 1536 vinavyoombwa na sampuli.
1. Toa kwa/utambulisho wa uingizaji wa data ruhusa za kiwango cha chini zinazohitajika, kama vile
   `Cognitive Services OpenAI User`, zikiwa zimewekewa upeo wa rasilimali hiyo.
1. Weka `AZURE_OPENAI_ENDPOINT` kuwa mwisho wa rasilimali na
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` kuwa **jina la uwekaji wako**.
1. Ingia katika mazingira ya ndani kwa kutumia utambulisho wako wa Azure CLI ulioidhinishwa, au utumie
   utambulisho unaodhibitiwa katika mazingira ya Azure yaliyoidhinishwa.

Mwisho wa rasilimali si URL ya mradi wa Foundry. Usikisie jina la
uwekaji wa modeli, upatikanaji, vikomo vya tokeni au gharama kutokana na mfano.
Fuata [mwongozo wa sasa wa embeddings](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Utoaji wa rasilimali za wingu na simu zinazotozwa ni mazoezi ya hiari, si sehemu ya
amri chaguomsingi ya majaribio.

## Mtiririko wa kazi wa hiari wa kontena

Tumia [Dockerfile iliyotolewa](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) kama zoezi la ndani la ufungashaji wa stdio.
Soma [vikwazo vya uwekaji](../10-Deployment/README.md)
kabla ya kuiendesha. Kusakinisha Docker, kuwasha uhalisia pepe au kupeleka
miundombinu ya wingu hakuhitajiki kwa njia ya nje ya mtandao.

## Tatua tatizo katika tabaka moja kwa wakati

| Dalili | Kagua |
| --- | --- |
| Hitilafu ya kuingiza SDK | Thibitisha mkalimani aliyechaguliwa na `mcp==2.3.0` katika mazingira hayo. |
| Kigezo cha mazingira kinakosekana | Toa thamani zinazoaminika za `DATABASE_URL` na `ALLOWED_STORES`; usiongeze thamani chaguomsingi zinazoruhusu ruhusa nyingi. |
| Ufikiaji wa hifadhidata unashindwa | Thibitisha nywila, TLS, njia ya mtandao, uanachama wa jukumu, skima na usakinishaji wa pgvector kila kimoja kivyake. |
| Ripoti tupu | Thibitisha data ya majaribio ya kubuniwa, tarehe na duka lililoidhinishwa. Usizime RLS. |
| 401 ya mtoa huduma/403 | Kagua hadhira tofauti ya tokeni ya mtoa huduma na jukumu la utambulisho lililowekewa upeo wa rasilimali. |
| 404 ya mtoa huduma | Kagua mwisho wa rasilimali na jina halisi la uwekaji. |
| Hitilafu ya vipimo vya vekta | Linganisha skima, uingizaji wa data, vekta za hoja na usanidi wa uwekaji. Ingiza data upya baada ya kubadilisha modeli. |
| Seva pangishi hutumia itifaki ya zamani | Sasisha seva pangishi au tumia kiteja rasmi; usibadilishe sampuli hii irudi kwenye kupeana mkono. |

## Zoezi

Tekeleza njia ya nje ya mtandao katika mazingira mapya ya mtandaoni. Rekodi mkalimani,
toleo la SDK, matokeo ya amri na vipengee vilivyoachwa wazi. Kisha amua iwapo
utatoa huduma za nje; weka matokeo hayo tofauti na ushahidi wa nje ya mtandao.

Kagua matokeo yako: pytest inapaswa kukamilika bila hitilafu. Bila
`TEST_DATABASE_URL`, jaribio la hifadhidata la moja kwa moja hurukwa; kurukwa huko si uthibitisho
kuwa utenganishaji wa PostgreSQL unafanya kazi.

## Ulichofunza

Usanidi wenye manufaa huanza kwa ukaguzi wa ndani unaoweza kurudiwa, si kwa uwekaji wa wingu.
[Iliyotangulia: usalama](../02-Security/README.md) |
[Inayofuata: usanifu wa hifadhidata](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->