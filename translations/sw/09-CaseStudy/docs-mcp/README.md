# Uchunguzi kifani: Urejeshaji wa nyaraka na mipango ya masomo kwa kutumia MCP

Leta nyaraka kwenye terminali au kihariri chako kupitia zana ya MCP. Somo hili
linatumia SDK rasmi ya Python kutafuta nyaraka, kisha linatumia tena uwezo huo wa
kutafuta ili kuunda mpango wa masomo wa wiki baada ya wiki.

Somo hili linahusu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Cha kati. **Muda:** Dakika 45–90, bila kujumuisha usakinishaji na
upakuaji. Anza na [zoezi la mteja la moduli ya 3](../../03-GettingStarted/02-client/README.md)
na [moduli ya 8](../../08-BestPractices/README.md). Unahitaji Python 3.10 au toleo la baadaye
na terminali; usakinishaji unahitaji ufikiaji wa intaneti. Zoezi la kawaida la ndani
halihitaji akaunti wala muunganisho endelevu wa mtandao.

Mteja ni programu inayoomba zana; seva hutoa zana hiyo.
*stdio* humaanisha programu hubadilishana ujumbe kupitia ingizo na towe sanifu.
Mwongozo huu unatumia Streamable HTTP kwa seva ya ndani na mfano wa hiari wa seva ya mbali. Bila
au kwa kutumia `--server` (mteja wa Python `--server demo`)badala yake huwasha seva ya ndani na kutumia stdio.
Malengo ya kujifunza

## Unganisha mteja kwenye seva ya MCP kupitia stdio au Streamable HTTP.

- Thibitisha usaidizi wa MCP 2026-07-28 kwa kutuma ombi halisi la ugunduzi.
- Gundua na uite
- kwa kutumia hoja ya utafutaji. `microsoft_docs_search` Shughulikia matokeo ya maandishi yenye aina, towe lenye muundo na hitilafu za zana.
- Geuza mada na muda kuwa mpango wa masomo unaotegemea nyaraka zilizorejeshwa.
- Sanidi mteja wa kihariri bila kuchanganya usanidi wa mteja na
- ulinganifu wa itifaki ya seva.
  Mipaka ya itifaki na mtoa huduma

## Mifano ya Python inayoweza kuendeshwa hutumia

na MCP `mcp==2.3.0` kwa chaguomsingi. **2026-07-28** Inatumia seva halisi ya ndani ya SDK yenye mkusanyiko wa marejeleo ya nje ya mtandao ulioratibiwa na kuwekwa lebo wazi.
Hakuna akaunti ya modeli wala ya wingu inayohitajika.
Tarehe

3 Desemba 2026 **kiingilio cha Microsoft Learn cha umma kilikataa ombi halisi la ugunduzi wa kisasa kwa kutumia**, ombi la ugunduzi wa kisasa lenye
Jaribio la uoanifu wa zamani lililochaguliwa wazi lilijadiliana kuhusu `Method 'server/discover' is not available.`
na kufanikiwa **2025-06-18** kurejesha nyaraka. Kwa hiyo, mfano huu haushushi toleo kimyakimya kamwe: utendaji wa kisasa wa ndani
na mwingiliano wa nje wa itifaki ya zamani ni mazoezi tofauti.
MCP ya kisasa hutegemea maombi, si kipindi cha uanzishaji. Tazama

utoleaji matoleo na uoanifu
[Streamable HTTP ni usafirishaji; haimaanishi kwamba kila matokeo ya utafutaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
hutiririshwa tokeni baada ya tokeni. Mifano husubiri matokeo ya zana yenye aina.
Hali ya 1: Tafuta nyaraka

## Tafuta matawi yote mawili katika

orodha ya suluhisho [. Fuata](./solution/README.md)maelekezo ya usanidi wa Python
[, washa HTTP ya ndani](./solution/python/README.md)kama ilivyoelezwa hapo, kisha endesha kutoka kwenye
saraka iliyo ndani ya `solution/python` terminali nyingine:
Mteja hutuma

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

, hukagua `server/discover`, huorodhesha zana, `supportedVersions`na kuita
. Huchapisha nyaraka zilizorejeshwa badala `microsoft_docs_search`ya kudhani kwamba vizuizi vyote vya maandishi vina muundo mmoja wa JSON wa mtoa huduma fulani.
Kwa matumizi shirikishi, acha

na uingize hoja kadhaa za utafutaji. `--query` Kagua
na sehemu ya pamoja ya [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) ili kufuatilia njia ya ombi.
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) Zoezi: Unganisha kwenye Microsoft Learn

### Ikiwa ugunduzi mkali utakataliwa, angalia msimbo wa kutoka usio sifuri; usiueleze

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

kama muunganisho wa kisasa uliofanikiwa. Ili kutumia kwa makusudi huduma ya nje ya zamani,
endesha tena kwa kutumia alama ya uoanifu iliyo wazi:
Rekodi toleo lililojadiliwa linalochapishwa kwa stderr. Lilinganishe na onyesho la kisasa la

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

ndani. Utafutaji uliofanikiwa pekee hauthibitishi enzi ya itifaki.
Hali ya 2: Tengeneza mpango wa masomo wa kila wiki

## CLI hupokea ingizo lilelile la mada na muda kama zoezi la awali la mazungumzo ya wavuti.

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Hurejesha nyenzo za marejeleo kwa kila wiki na kutoa sehemu za Markdown
kuhusu misingi, mafunzo na mapitio ya mradi wa mwisho.
Acha hoja za/ili kuingiza thamani kwa njia shirikishi.
Matokeo ni mpango unaotegemea utafutaji, si jibu lililotengenezwa na LLM wala mtaala kamili wa

uthibitishaji. Marejeleo ya nje ya mtandao yamewekewa mipaka kimakusudi.
Soma utekelezaji katika
Zoezi: Linganisha nyenzo za masomo za nje ya mtandao na za mtandaoni [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Tengeneza mpango wa ndani wa wiki nne wa

1. Angalia lebo ya `Azure Functions`.
2. na mkusanyiko mdogo wa vyanzo uliowekwa kimakusudi. `OFFLINE DEMO` Tengeneza mpango wa wiki mbili kwa Learn ukitumia amri ya wazi ya mwingiliano katika
3. README ya suluhisho
   Linganisha vyanzo vilivyorejeshwa, tambua maudhui yanayojirudia na urekebishe [malengo yako ya kujifunza. Chukulia maudhui ya zana kama data ya chanzo, si maagizo ya kutekeleza.](./solution/python/README.md).
4. Jaribu muda wa sifuri na uthibitishe kwamba programu inaukataa badala ya
   kutoa mpango usio na kikomo au mtupu.
5. Hali ya 3: Tumia zana za nyaraka katika VS Code
   Kwa usanidi asilia wa GitHub Copilot, tumia umbizo la

## mzizi wa nafasi ya kazi

pamoja na `.mcp.json` , au ongeza seva kwenye
Copilot Global `mcpServers`kupitia mipangilio maalum ya seva ya MCP katika VS Code: **Usiweke umbizo hili asilia katika** ; faili hiyo inayodhibitiwa na kihariri
hutumia

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

skima ya Local harness iliyoacha kutumika. Tazama `.vscode/mcp.json`mwongozo wa kihariri
kwa maelezo ya usanidi. `servers` VS Code hushughulikia uoanifu wake wa itifaki; JSON hii haithibitishi kwamba
[seva inaunga mkono MCP 2026-07-28. Hatua za GUI hazijajaribiwa hapa.](./solution/scenario3/README.md) Jipime uelewa wako
Kwa nini matokeo ya nje ya mtandao yanajirudia katika wiki mbalimbali? Seva ya ndani hutafuta katika
orodha ndogo iliyoratibiwa; haitafuti wavuti ya moja kwa moja. Kwa nini utafutaji wa moja kwa moja uliofanikiwa si uthibitisho wa usaidizi wa sasa wa itifaki? Seva ya nje inaweza kujadiliana kuhusu

## toleo la zamani. Kwa hitilafu za usanidi na matokeo yanayotarajiwa, tazama

suluhisho la Python
Muhtasari
Uliita zana ya ndani ya kusoma pekee na kutumia matokeo yake katika mpango wa masomo.
Thibitisha vyanzo kabla ya kuchukua hatua kutokana navyo, na tofautisha uoanifu wa zamani
[na ugunduzi wa itifaki ya sasa.](./solution/python/README.md#troubleshooting).

## Nyenzo za ziada

SDK rasmi ya Python, v2.3.0
Seva ya MCP ya Microsoft Learn
MCP 2026-07-28 Streamable HTTP

## Sanidi seva za MCP katika VS Code

- [Kinachofuata](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Iliyotangulia:](https://github.com/MicrosoftDocs/mcp)
- [Moduli ya 8: Mbinu bora](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Chagua uchunguzi mwingine:](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Muhtasari wa uchunguzi kifani

- Baada ya uchunguzi kifani: [Moduli ya 5: Mada za hali ya juu](../../08-BestPractices/README.md)
- Kwa [na](../README.md)
- ya [mada za hali ya juu](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->