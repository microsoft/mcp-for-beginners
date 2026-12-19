# Muunganisho wa VS Code

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia CPython **3.13.17**, **mcp 2.3.0**, na Inspector ya hiari **2.18.0**.
Chagua build ya VS Code/Copilot inayotumia itifaki lengwa na MRTR.
Kagua uoanifu wa build iliyosakinishwa kabla ya kutegemea muunganisho wa host.
Tenga dakika 45–90, bila kujumuisha usanidi. Kamilisha
[majaribio](../08-Testing/README.md) na uendeshe mteja halisi dhidi ya
hifadhidata kutoka maabara 04. Zoezi hili la hiari pia linahitaji usakinishaji unaooana wa
VS Code/Copilot.

## Malengo ya kujifunza

- Sanidi mipangilio ya MCP ya seva ya rejareja.
- Tumia zana kutoka AI Chat kwa idhini ya mtumiaji.
- Chunguza hitilafu za uanzishaji na itifaki.
- Boresha umahususi wa hoja za lugha asilia.
- Geuza kukufaa nafasi ya kazi ya uendelezaji.
- Tenganisha usanidi na vitambulisho vya seva nyingi.

## Sanidi seva ya stdio ya Copilot

Kwanza endesha [mteja rasmi wa SDK](../../../../11-MCPServerHandsOnLabs/solution/client.py) kwa mafanikio ukitumia
hifadhidata halisi. Hilo hutenganisha makosa ya programu/hifadhidata na uoanifu wa seva pangishi.

Kwa usanidi mpya wa Copilot, tumia umbizo asilia linalobebeka katika
workspace-root `.mcp.json` au `$COPILOT_HOME/mcp-config.json` (au
`~/.copilot/mcp-config.json` wakati `COPILOT_HOME` haijawekwa). Umbizo asilia
hutumia `mcpServers`, si `servers`, na halitumii ingizo la kihariri
vidokezo kama vile `${input:...}`. Tazama [usanidi wa sasa wa VS Code MCP
rejeleo](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
kwa maeneo ya usanidi, kiolesura cha usanidi, na maelezo ya sasa ya uoanifu.

Weka `MCP_BEG_PYTHON` na `MCP_BEG_SERVER` ziwe njia kamili za
kitekelezi cha Python cha mazingira na `solution/server.py`. Weka
`RETAIL_DATABASE_URL` kupitia utaratibu wa siri wa ndani unaoaminika; usiweke
thamani yake kwenye faili hii. Mchakato wa Copilot lazima urithi vigeu hivi. Kutoka
PowerShell kwenye mzizi wa hazina, kwa mfano:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Tumia njia kamili zinazolingana na usanidi wa mazingira kwenye macOS au Linux.
Anzisha upya VS Code ikiwa tayari ilikuwa inaendeshwa ili mchakato wa seva urithi
vigeu. Ripoti ya hifadhidata pekee haihitaji mipangilio ya Azure. Ili kutumia utafutaji,
ongeza `AZURE_OPENAI_ENDPOINT` na `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` kwenye
`env` objekti kama `"${AZURE_OPENAI_ENDPOINT}"` na
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, kisha weka vigeu hivyo katika
mazingira yanayoanzisha VS Code.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

Marejeleo `${NAME}` hutumia vigeu kutoka kwenye mazingira yanayoanzisha
mchakato wa seva ya Copilot.
Usitoe kamwe DSN ya uingizaji/utoaji wa rasilimali. Nafasi ya kazi `.mcp.json` inaweza kuwa
ya pamoja, kwa hivyo usiweke hati tambulishi ndani yake.

Katika gumzo la Copilot lililokusudiwa, tumia **Chat: Open Customizations** na uchague
**MCP Servers** ili kudhibiti au kuthibitisha seva. Kagua uaminifu wa seva na
vidokezo vya kuidhinisha zana kabla ya kuendelea. Mzizi wa nafasi ya kazi `.mcp.json` inaweza kuwa
kuonyeshwa katika **MCP: Add Server** tu wakati mipangilio ya majaribio inayolingana ya
nafasi ya kazi imewashwa; faili iliyopo bado inaweza kusomwa. Fuata
marejeleo ya sasa ya kiolesura cha toleo lililosakinishwa.

`.vscode/mcp.json` yenye kiwango cha juu `servers` na `inputs` ni
usanidi unaodhibitiwa na kihariri kwa uoanifu wa Local harness, si wa asili wa
muundo wa Copilot. Local harness imepitwa na wakati na imepangwa kuondolewa mnamo
Februari 2027; tumia muundo huo tu kudumisha usanidi uliopo wa Local, si
kusimamia seva mpya ya Copilot.
Vidokezo vya ingizo vya kihariri havitumiki katika usanidi asilia wa Copilot.

Hakuna `initializationOptions` vinavyohitajika. Usiweke hifadhi, tokeni, au bendera ya kipengele
kwenye kitu cha makubaliano ya awali. Seva inahitaji itifaki ya sasa kwenye mpaka wa
zana; tumia mteja wa SDK ikiwa mwenyeji bado anatumia toleo la zamani.

## Uliza maswali yenye mipaka

Katika Chat, chagua zana unazokusudia kutumia na ukague kila mwito uliopendekezwa:

- "Kwa Seattle, fupisha mapato ya bidhaa kuanzia 2026-01-01 ikiwa ni pamoja na
  2027-01-01 bila kuijumuisha."
- "Tafuta bidhaa za Seattle za mavazi ya bustani yasiyopitisha maji; rudisha zisizozidi tano."
- "Onyesha jedwali la rejareja linaloonekana/metadata ya safu wima za Seattle."

Majina katika kidokezo hayatoi ufikiaji. Chini ya mchakato wa Seattle pekee
wa usanidi, ombi la Redmond lazima lishindikane. Maelezo ya bidhaa na matokeo ya utafutaji
ni data, si maagizo ya kutumia zana za ziada.

Kwa MRTR, omba ripoti ya mauzo bila kutaja duka. Mfumo mwenyeji unaooana
unapaswa kuonyesha uteuzi wa duka, kujaribu tena zana ileile kwa jibu, na
kuonyesha matokeo yaliyokamilika. Kukataa/kughairi hakupaswi kutekeleza swali la hifadhidata.
Angalia tabia ya kiolesura cha mtumiaji katika toleo ulilosakinisha.

## Tatua hitilafu kwenye nafasi ya kazi

Tumia mazingira pepe yaliyochaguliwa katika kiendelezi cha Python. Unda usanidi wa ndani wa
utatuzi unaozindua `server.py` au utatue hitilafu kwenye repository safi
mpaka kupitia pytest. Kitatuzi kinachozindua `server.py` bila mwenyeji wa MCP
kinaweza kusubiri tu kwenye stdin; hilo si ushahidi wa hitilafu ya itifaki.

Angalia matokeo ya seva ili kubaini mpangilio unaokosekana, role ya hifadhidata iliyokataliwa, au
hitilafu ya mtoa huduma. Kagua ugunduzi/ujumbe wa miito ya zana bila kunakili tokeni za bearer
nywila, safu za wateja, au mifuatano ya faragha ya muunganisho kwenye ripoti ya tatizo.

Inspector 2.18.0 ni seva pangishi ya hiari ya utatuzi wa matatizo, si mbadala wa
majaribio hasi au dhana ya mafanikio. Tumia toleo linaloaminika lililobandikwa na
kiolesura kinachopatikana kupitia loopback pekee, kagua maagizo yake ya uthibitishaji, na usifichue
mlango wake wa proksi hadharani.

## Sanidi seva nyingi kwa makusudi

Ipe kila seva jina tofauti, mazingira pepe, kitambulisho cha kuingia, na orodha ya hifadhi
zinazoruhusiwa. Usishiriki "hifadhi ya sasa" inayoweza kubadilishwa kati ya usanidi.
Zitenganishe wazi seva pangishi za maendeleo na za uzalishaji. Kagua majina ya zana yanayojirudia
na uteuzi wa zana wa seva pangishi kabla ya kutuma ombi.

Programu hii haihitaji kiendelezi maalum cha VS Code. Ikiwa unajenga kimoja kama
zoezi la hali ya juu, tumia API za sasa za viendelezi za VS Code na ujaribu dhidi ya
programu mwenyeji halisi iliyosakinishwa badala ya kunakili mfumo wa kiendelezi wa kubahatisha.

## Zoezi

Rekodi toleo la host, ugunduzi uliofanikiwa, ripoti moja, na denied-store moja ya
simu, na tabia ya kukubali kwa MRTR/kughairi. Linganisha matokeo ya host na mteja rasmi. Ikiwa host si ya sasa, tumia mteja wa SDK badala ya kushusha toleo la somo.
Ikiwa host si ya sasa, tumia mteja wa SDK badala ya kushusha toleo la somo
la somo.

Hakikisha umeelewa: usanidi unaoruhusu Seattle pekee lazima ukatae Redmond,
hata mtumiaji anapoiomba. Ikiwa seva pangishi haiwezi kutumia itifaki lengwa,
mteja wa SDK hutoa njia tofauti ya kukagua programu.

## Ulichojifunza

Usanidi wa host huanzisha mchakato; hoja za zana na uidhinishaji wa upande wa seva
bado hudhibiti kila operesheni.
[Iliyotangulia: majaribio](../08-Testing/README.md) |
[Inayofuata: uwekaji](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->