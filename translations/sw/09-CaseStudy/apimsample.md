# Uchunguzi kifani: Kufichua API ya REST katika API Management kama seva ya MCP

Somo hili linahusu [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Cha kati. **Muda:** dakika 20–40, bila kujumuisha usanidi wa akaunti na
utoaji wa rasilimali za wingu. Kamilisha [uchunguzi kifani wa nyaraka](./docs-mcp/README.md)
na upitie [usalama](../02-Security/README.md) kwanza. Zoezi lisilolipishwa
hapa chini linahitaji tu mfano wa hali; mwongozo wa hiari wa portal
unahitaji usajili wa Azure, mfano wa API Management, API ya REST iliyoingizwa,
VS Code, na ufikiaji wa Copilot. Rasilimali za Azure zinaweza kutozwa.

Endpoint ya API ni anwani ya operesheni. Lango hukaa mbele ya
API na hutumia sheria zilizosanidiwa kwa maombi. Tokeni ya Wavuti ya JSON (JWT) inaweza kubeba
dai zinazotumika kwa uidhinishaji; kikomo cha kiwango huweka ukomo wa maombi ndani ya kipindi fulani.

## Malengo ya kujifunza

- Eleza jinsi operesheni ya API inavyokuwa zana ya MCP kupitia lango.
- Chagua operesheni ya kusoma pekee na utambue mahitaji yake ya ufikiaji na kikomo cha kiwango.

Azure API Management huweka lango mbele ya API. Kulingana na
usanidi wako, inaweza kukagua vitambulisho, kuweka ukomo wa viwango vya maombi, na kuelekeza
maombi kwenye endpoint za sehemu za nyuma. Pia hutoa
[uwezo wa lango la AI](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Kwa nini MCP + Azure API Management?

Zana ya MCP inaweza kutumia operesheni iliyopo ya API. API Management hufichua operesheni zilizochaguliwa
kupitia seva ya MCP huku ikitumia sera za lango unazosanidi.

## Muhtasari

Uchunguzi huu unachunguza jinsi ya kufichua operesheni zilizochaguliwa za API kama zana za MCP.

Mtiririko wa hiari wa portal unafuata
[maelekezo ya API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Uwezo wa utumiaji wa toleo lengwa kwenye usambazaji wako lazima ujaribiwe kivyake.
Ili kuthibitisha usaidizi wa MCP 2026-07-28 kwa endpoint ya Streamable HTTP,
tumia mteja wa kisasa wa SDK mwenye masharti madhubuti
kutuma `server/discover`, kukagua `supportedVersions`na kujaribu
`tools/list` na ya kusoma pekee `tools/call`.
[Mteja wa nyaraka](./docs-mcp/solution/python/README.md) anaonyesha
mipaka ya ugunduzi; usambazaji wa APIM pia unahitaji usanidi wake wa uthibitishaji.

## Vipengele muhimu

- Chagua operesheni zitakazofichuliwa kama zana.
- Sanidi sera, kama vile kikomo cha kiwango, kwa operesheni hizo.

## Fanya mazoezi bila kusambaza

Fikiria API yenye `GET /orders/{id}` na `DELETE /orders/{id}`. Chagua operesheni ya
kusoma pekee `GET` kwa zana ya kwanza. Andika nambari ya oda inayohitajika,
ruhusa inayohitajika ya mpigaji simu, na kinachopaswa kutokea oda ikiwa
haipo. Kikomo cha kiwango hulinda uwezo lakini hakiidhinishi ufikiaji; usifichue
operesheni ya kufuta bila hitaji la wazi la biashara na idhini.

## Hiari: Ingiza API

Ikiwa mfano wako wa API Management hauna API, fuata
[Ingiza na uchapishe API ya sehemu ya nyuma](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Hiari: Fichua API kama seva ya MCP

Ili kufichua endpoint za API, fuata hatua hizi:

1. Nenda kwenye Azure Portal na anwani ifuatayo <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Nenda kwenye mfano wako wa API Management.

1. Kwenye menyu ya kushoto, chagua APIs > MCP Servers > + Unda MCP Server mpya.

1. Katika API, chagua API ya REST ya kufichua kama seva ya MCP.

1. Chagua operesheni moja au zaidi za API za kufichua kama zana. Unaweza kuchagua operesheni zote au operesheni mahususi pekee.

    ![Chagua mbinu za kufichua](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Chagua **Unda**.

1. Nenda kwenye chaguo la menyu **APIs** na **MCP Servers**, unapaswa kuona yafuatayo:

    ![Tazama MCP Server katika kidirisha kikuu](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    Seva ya MCP imeundwa na operesheni za API zimefichuliwa kama zana. Seva ya MCP imeorodheshwa kwenye kidirisha cha MCP Servers. Safu wima ya URL inaonyesha endpoint ya seva ya MCP unayoweza kuita kwa majaribio au kuitumia ndani ya programu ya mteja.

## Hiari: Sanidi sera

Sera ni sheria za XML zinazotumika kwa maombi. Mfano ufuatao huweka ukomo wa miito
kulingana na anwani ya IP ya mteja. Kikomo cha kiwango hakichukui nafasi ya uthibitishaji au uidhinishaji.

Hivi ndivyo unavyoweza kusanidi sera ya kuweka kikomo cha kiwango kwa MCP Server yako:

1. Kwenye portal, chini ya APIs, chagua **MCP Servers**.

1. Chagua seva ya MCP uliyounda.

1. Kwenye menyu ya kushoto, chini ya MCP, chagua **Policies**.

1. Kwenye kihariri cha sera, ongeza au hariri sera unazotaka kutumia kwa zana za seva ya MCP. Sera hufafanuliwa kwa umbizo la XML. Kwa mfano, unaweza kuongeza sera ya kuweka ukomo wa miito kwa zana za seva ya MCP (katika mfano huu, miito 5 kila sekunde 30 kwa kila anwani ya IP ya mteja). Hii hapa XML itakayoweka kikomo cha kiwango:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Hii hapa picha ya kihariri cha sera:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Ijaribu

Tuhakikishe kuwa MCP Server yetu inafanya kazi kama ilivyokusudiwa.

> [!NOTE]
> Kwa sasa Azure API Management hufichua seva hii kupitia endpoint ya Streamable
> HTTP `/mcp` Usafirishaji wa zamani wa HTTP+SSE `/sse` umepitwa na wakati na
> unapaswa kutumiwa na wateja wa urithi pekee.

VS Code yenye GitHub Copilot ndiyo programu mwenyeji; huunda mteja wa MCP
kwa kila seva iliyosanidiwa. Kwa usanidi asilia, tumia **MCP: Add Server** na uhifadhi
seva kwenye **Copilot Global** au, ikitolewa, kwenye mzizi wa nafasi ya kazi `.mcp.json`.
Maeneo haya asilia hutumia `mcpServers` schema:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp"
    }
  }
}
```

Usitumie `.vscode/mcp.json` kwa usanidi mpya wa Copilot. Faili hiyo inayodhibitiwa na kihariri
hutumia `servers` schema ya Local harness iliyopitwa na wakati. Tazama
[mwongozo wa usanidi wa MCP wa VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
kwa maelezo ya maeneo ya sasa na uoanifu.

Ikiwa bidhaa yako ya APIM inahitaji ufunguo wa usajili, sanidi
**Ocp-Apim-Subscription-Key**. Mbinu hii ya ufikiaji mahususi kwa APIM si
tokeni ya OAuth bearer. Toa ufunguo bila kiambishi awali, na usiuhifadhi `Bearer` kwenye faili ya usanidi inayoshirikiwa.
Usanidi asilia unaweza kurejelea kigezo cha mazingira:
Kigezo cha mazingira kinaweza kurejelewa kwenye usanidi asilia:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp",
      "headers": {
        "Ocp-Apim-Subscription-Key": "${APIM_KEY}"
      }
    }
  }
}
```

Weka `APIM_KEY` katika mazingira yanayopatikana kwa mwenyeji wa Copilot. Kwa
usambazaji wa MCP unaolindwa na OAuth, fuata
[mwongozo wa usalama wa MCP wa APIM](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
na [vipimo vya sasa vya uidhinishaji vya MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
ufunguo wa usajili hauwezi kuchukua nafasi ya uidhinishaji wa mtumiaji.

Picha za skrini za APIM zilizounganishwa zinaonyesha usanidi wa awali unaodhibitiwa na kihariri na huenda
zisilingane na kiolesura cha sasa cha Copilot. Hatua za kiolesura cha VS Code na endpoint ya mbali
hazijajaribiwa katika somo hili.

### Tumia hali ya Agent

Baada ya kuongeza seva kupitia eneo asilia la Copilot, fungua hali ya Agent
na uangalie kama zana zake zimeorodheshwa. Kiolesura cha sasa kinaweza kutofautiana na
picha za skrini zilizounganishwa, zinazoonyesha mtiririko wa awali wa usanidi.

Kunapaswa kuwa na ikoni ya Tools kama hii, ambamo zana zilizofichuliwa kutoka kwa seva yako zimeorodheshwa:

![Zana kutoka kwenye seva](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Bofya ikoni ya zana na unapaswa kuona orodha ya zana kama hii:

    ![Zana](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Andika kidokezo kwenye gumzo ili kuita zana. Kwa mfano, ukichagua zana ya kupata maelezo kuhusu oda, unaweza kumuuliza wakala kuhusu oda. Huu hapa mfano wa kidokezo:

    ```text
    get information from order 2
    ```

    Sasa utaonyeshwa ikoni ya zana inayokuomba uendelee kwa kuita zana. Chagua ili kuendelea kuiendesha; unapaswa kuona matokeo kama haya:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Kagua na utatue matatizo

Kwa zana ya oda ya kusoma pekee, tarajia jibu la oda ambayo mpigaji simu ameidhinishwa
kuisoma, au hitilafu iliyo wazi ikiwa haipo. Jibu kamili
hutegemea sehemu ya nyuma; hakuna uhakikisho kuwa nambari ya oda ya mfano ipo.
Ikiwa seva haijaorodheshwa kwenye VS Code, linganisha URL na usanidi na
[mwongozo wa usanidi wa MCP wa VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Kwa ombi lililokataliwa, kagua usajili wa APIM na sera ya uidhinishaji;
usiwahi kubandika funguo kwenye faili zinazodhibitiwa na mfumo wa kudhibiti matoleo. Ugunduzi ukishindwa, thibitisha
toleo la itifaki linaloungwa mkono na lango lililosambazwa badala ya kudhani kuwa endpoint ya HTTP
ni ya sasa.

## Muhtasari

Lango hufichua operesheni za API zilizochaguliwa kama zana na kutumia sera
zilizosaniwa. Uteuzi, uidhinishaji na kuweka kikomo cha kiwango ni maamuzi tofauti.
Ondoa rasilimali zozote zilizoundwa kwa ajili ya zoezi hili wakati hazihitajiki tena, kwa kufuata
sera za shirika lako za usafishaji na uhifadhi.


## Marejeo

Hivi ndivyo unavyoweza kupata maelezo zaidi:

- [Mafunzo kuhusu Azure API Management na MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Mfano wa Python: Linda seva za MCP za mbali kwa kutumia Azure API Management (ya majaribio)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [Warsha ya uidhinishaji wa mteja wa MCP](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Tumia kiendelezi cha Azure API Management cha VS Code kuingiza na kudhibiti API](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Sajili na ugundue seva za MCP za mbali katika Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [Lango la AI](https://github.com/Azure-Samples/AI-Gateway) Hazina nzuri inayoonyesha uwezo mwingi wa AI kwa kutumia Azure API Management
- [Warsha za Lango la AI](https://azure-samples.github.io/AI-Gateway/)  Ina warsha zinazotumia Azure Portal, ambayo ni njia nzuri ya kuanza kutathmini uwezo wa AI.

## Hatua inayofuata

- Uchunguzi kifani wa hiari uliotangulia: [Azure DevOps na YouTube](./UpdateADOItemsFromYT.md)
- Uchunguzi kifani wa hiari unaofuata: [Uchapishaji wa kijamii](./publora-social-publishing.md)
- Rudi kwenye: [Muhtasari wa tafiti kifani](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->