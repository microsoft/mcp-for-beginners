# Kuendesha mfano huu

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mteja huyu hutumia modeli kubwa ya lugha (LLM) kutoka kwa mtoa huduma: huorodhesha
zana za seva ya MCP, huzipitisha kwa modeli, na kuita zana ambayo modeli imechagua.

## Utajifunza nini

Pitisha fasili za zana za MCP kwa modeli na utekeleze zana iliyoichagua.

## Mahitaji ya awali

Unahitaji [Node.js](https://nodejs.org/) 26.14.0 LTS na uwekaji wa modeli katika
Microsoft Foundry (Azure OpenAI). Tumia toleo linalotumika la Node.js LTS.
Endesha amri zilizo hapa chini kutoka kwenye saraka hii. Maombi kwa mtoa huduma yanaweza kutozwa.

## -1- Sakinisha vitegemezi

```bash
npm ci
```

## -2- Sanidi Microsoft Foundry

Ili kufanya ukaguzi nje ya mtandao, endesha `npm test`. Huunda mfano, huiga
endpoint ya modeli kwenye localhost, na hujaribu idhini na kukataa bila mwingiliano. Hili
halihakikishi kuwa uwekaji wa Microsoft Foundry unafanya kazi moja kwa moja.

Weka modeli inayotumika kama vile `gpt-5.1` katika Microsoft Foundry, kisha weka:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Katika PowerShell, weka thamani hizohizo kwa kutumia:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Badilisha vishikilia nafasi kwa thamani zako mwenyewe. `AZURE_OPENAI_DEPLOYMENT` ni
jina la uwekaji, ambalo linaweza kutofautiana na jina la modeli. Usikabidhi funguo.
Mtoa huduma hupokea kidokezo na maelezo ya zana. Tumia mifano isiyo na taarifa nyeti
na kagua sera za mtoa huduma wako kuhusu utunzaji wa data.

## -3- Jenga mfano

```bash
npm run build
```

## -4- Endesha mteja

```sh
npm run client
```

Mteja huanzisha seva (`build/index.js`) kupitia ingizo sanifu na
matokeo (stdio) na hutoka inapomaliza. Unapaswa kuona matokeo yanayofanana na:
Ikiwa modeli itachagua zana, kagua jina na hoja zake kisha uandike `y` ili
kuikubali. Kukataa au ingizo lisilo la mwingiliano husababisha operesheni kushindwa kwa usalama. Huenda modeli
ikajibu bila kuchagua zana.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Mfano huu huchapisha matokeo ya zana; hauyarudishi matokeo hayo kwa
modeli ili itoe jibu la mwisho. Kumbukumbu zinajumuisha hoja na matokeo ya zana, kwa hiyo tumia
ingizo lisilo na taarifa nyeti na kagua kumbukumbu kabla ya kuzishiriki.

## Utatuzi wa matatizo

Ikiwa mteja ataarifu kwamba `AZURE_OPENAI_ENDPOINT` na
`AZURE_OPENAI_API_KEY` zinahitajika, ziweke zote mbili kwenye terminal unayotumia kuendesha
mteja. Ikiwa uwekaji haupatikani, hakikisha endpoint na
`AZURE_OPENAI_DEPLOYMENT` vinaendana na uwekaji wako wa Foundry.

## Kagua uelewa wako

Je, jaribio la nje ya mtandao linathibitisha kuwa uwekaji wako wa Foundry unafanya kazi? Hapana. Huiga
endpoint ya modeli na halikagui uidhinishaji wa wingu.

## Muhtasari

Modeli huchagua zana na mteja wa MCP huitumia.

## Hatua inayofuata

Endelea na [kutumia seva katika VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->