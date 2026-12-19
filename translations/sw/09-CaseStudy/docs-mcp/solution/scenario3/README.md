# Hali ya 3: Nyaraka ndani ya Mhariri na Server ya MCP katika VS Code

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tawi hili la hiari la [kesi ya nyaraka](../../README.md) ni
la kiwango cha kati na linafaa katika makadirio yake ya dakika 45–90, bila kujumuisha usanidi.
Kamilisha kwanza utafutaji wa Python wa ndani. Unahitaji VS Code, GitHub Copilot
na ufikiaji, muunganisho wa intaneti, na nafasi ya kazi ambamo unaweza kuunda
workspace-root `.mcp.json`. Usanidi asilia wa Copilot huchagua seva ya mbali
seva; haisakinishi seva hiyo kwenye mfumo wa ndani.

## Muhtasari

**Dokezo la uoanifu (Desemba 3, 2026):** Endpoint ya umma ya Learn haikukubali
toleo la kisasa `server/discover` katika ukaguzi wa moja kwa moja wa SDK. Matukio ya
[Matukio ya Python](../python/README.md) hutoa MCP ya ndani inayofanya kazi ya 2026-07-28
maonyesho na zoezi la zamani la nje lililoainishwa wazi. VS Code huchagua
toleo lake linalooana; usanidi huu haulazimishi usaidizi wa matoleo ya kisasa.
Tumia usanidi asilia wa Copilot `mcpServers` kwa usanidi mpya. Ile ya zamani
`.vscode/mcp.json` hutumia umbizo linalosimamiwa na kihariri `servers` kwa Local
ili kuendana na mazingira ya majaribio; usiitumie kwa usanidi mpya wa Copilot. Hatua za GUI
hazijajaribiwa hapa, na picha za skrini zinaonyesha mtiririko wa zamani wa usanidi.

Katika hali hii, utajifunza jinsi ya kuleta Microsoft Learn Docs moja kwa moja katika mazingira yako ya Visual Studio Code kwa kutumia server ya MCP. Badala ya kubadilisha tabs za kivinjari kila mara kutafuta nyaraka, unaweza kufikia, kutafuta, na kutaja nyaraka rasmi moja kwa moja ndani ya mhariri wako. Njia hii huongeza ufanisi wa kazi yako, inakuwekea umakini, na inaruhusu muunganisho rahisi na zana kama GitHub Copilot.

- Tafuta na soma nyaraka ndani ya VS Code bila kuondoka katika mazingira yako ya kuandika msimbo.
- Taja nyaraka na weka viungo moja kwa moja katika README yako au faili za kozi.
- Tumia GitHub Copilot na MCP pamoja kwa mtiririko wa nyaraka ulio na nguvu ya AI usio na shida.

## Malengo ya Kujifunza

Mwisho wa sura hii, utaelewa jinsi ya kusanidi na kutumia server ya MCP ndani ya VS Code ili kuboresha mtiririko wako wa nyaraka na maendeleo. Utaweza:

- Sanidi mazingira yako ya kazi kutumia server ya MCP kwa ajili ya kutafuta nyaraka.
- Tafuta na weka nyaraka moja kwa moja kutoka ndani ya VS Code.
- Changanya nguvu za GitHub Copilot na MCP kwa mtiririko wa kazi wenye tija zaidi, ulioboreshwa na AI.

Ujuzi huu utakusaidia kubaki na umakini, kuboresha ubora wa nyaraka, na kuongeza tija yako kama msanidi au mwandishi wa kiufundi.

## Suluhisho

Ili kufanikisha upatikanaji wa nyaraka ndani ya mhariri, utafuata mfululizo wa hatua zinazounganisha server ya MCP na VS Code pamoja na GitHub Copilot. Suluhisho hili ni bora kwa waandishi wa kozi, waandishi wa nyaraka, na waendelezaji wanaotaka kubaki na umakini ndani ya mhariri wakati wakifanya kazi na nyaraka na Copilot.

- Ongeza viungo vya rejea haraka katika README wakati wa kuandika kozi au nyaraka za mradi.
- Tumia Copilot kuzalisha msimbo na MCP kupata na kutaja nyaraka zinazofaa mara moja.
- Bakia na umakini ndani ya mhariri wako na ongeza tija.

### Mwongozo wa Hatua kwa Hatua

Ili kuanza, fuata hatua hizi. Kagua seva na ruhusa zake kabla ya
kuwezesha zana zake; chukulia nyaraka zilizorejeshwa kama data, si maagizo.

1. **Ongeza usanidi asilia wa Copilot:**
   Katika mzizi wa mradi wako, unda `.mcp.json` na uongeze usanidi ufuatao,
   au tumia **MCP: Add Server** katika VS Code na uchague **Copilot Global**:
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
   Usanidi huu humwelekeza Copilot jinsi ya kuunganisha kwenye
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   Inayoandamana nayo [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) hutumia `servers`
   mfumo wa usanidi unaosimamiwa na kihariri kwa ajili ya uoanifu na Local harness iliyopo pekee. Usiinakili kama
   usanidi asilia ulio kwenye mzizi wa workspace `.mcp.json`; badala yake, tumia mfano ulio hapo juu.
   
   ![Usanidi wa awali uliosimamiwa na kihariri unaoonyesha faili ya mcp.json katika folda ya .vscode](../../../../../../translated_images/sw/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Fungua kidirisha cha GitHub Copilot Chat:**
   Ikiwa bado hujasakinisha kiendelezi cha GitHub Copilot, nenda kwenye mwonekano wa Extensions katika VS Code na ukisakinishe. Unaweza kukipakua moja kwa moja kutoka kwenye [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Kisha, fungua kidirisha cha Copilot Chat kutoka kwenye upau wa pembeni.

   ![Hatua ya 2: Fungua kidirisha cha Copilot Chat](../../../../../../translated_images/sw/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Washa hali ya wakala na uthibitishe zana:**
   Katika kidirisha cha Copilot Chat, washa hali ya wakala.

   ![Hatua ya 3: Washa hali ya wakala na uthibitishe zana](../../../../../../translated_images/sw/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Baada ya kuwasha hali ya wakala, thibitisha kuwa zana ya kutafuta nyaraka ya seva ya MCP
   inapatikana. Kisha anzisha utafutaji wa kusoma pekee na ukague matokeo yake:
   thibitisha kuwa ombi limefaulu. Angalia toleo la itifaki lililokubaliwa ikiwa
   mteja wako analiripoti; la sivyo, chukulia toleo hilo kuwa halijulikani.
   
   ![Hatua ya 3: Thibitisha zana ya seva ya MCP](../../../../../../translated_images/sw/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Anzisha gumzo jipya na umpe wakala agizo:**
   Fungua gumzo jipya katika kidirisha cha Copilot Chat. Sasa unaweza kumpa wakala maagizo kuhusu maswali yako ya nyaraka. Wakala atatumia seva ya MCP kutafuta na kuonyesha nyaraka husika za Microsoft Learn moja kwa moja katika kihariri chako.

   - *"Ninajaribu kuandika mpango wa kujifunza kuhusu mada X. Nitajifunza kwa wiki 8; kwa kila wiki, pendekeza maudhui ninayopaswa kujifunza."*

   ![Hatua ya 4: Mpe wakala agizo kwenye gumzo](../../../../../../translated_images/sw/step4-prompt-chat.12187bb001605efc.webp)

5. **Kagua jibu:** Uliza "Tafuta muhtasari wa Azure Functions katika Microsoft
   Learn." Ikiwa simu ya zana itafaulu, tarajia viungo vya nyaraka na muhtasari;
   fungua viungo ili uhakikishe kuwa vinafaa. Upatikanaji wa zana na matokeo halisi
   hutegemea huduma na toleo la kihariri chako.
   
### Maswali ya Mfano

Hapa kuna baadhi ya maswali ya mfano unaweza kujaribu. Maswali haya yataonyesha jinsi server ya MCP na Copilot wanavyoweza kufanya kazi pamoja kutoa nyaraka na rejea zinazojibu kwa muktadha papo hapo bila kuondoka VS Code:

- "Nionyeshe jinsi ya kutumia vichocheo vya Azure Functions."
- "Weka kiungo cha nyaraka rasmi za Azure Key Vault."
- "Ni mbinu gani bora za kulinda rasilimali za Azure?"
- "Tafuta mwongozo wa kuanza haraka kwa huduma za Azure AI."

## Utatuzi wa matatizo

Ikiwa seva haijaorodheshwa, thibitisha njia ya faili ya workspace na JSON kwa kulinganisha na
[mwongozo wa usanidi wa MCP wa VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Ikiwa zana iliyoorodheshwa itashindwa, angalia ufikiaji wa mtandao na uendani wa sasa wa seva
wake. Usidhani kuwa seva iliyosanidiwa imekubali mwito wa zana.
Kwa mbadala ya ndani inayofanya kazi, rudi kwenye suluhisho la
[Python](../python/README.md#troubleshooting).

## Ukaguzi na muhtasari

Je, unaweza kueleza kwa nini faili ya usanidi pekee haithibitishi uoanifu?
Inatoa anwani; ombi lililofanikiwa pekee ndilo linalothibitisha kwamba
mteja na seva vilivyochaguliwa vinaweza kuwasiliana. Kagua vyanzo vilivyounganishwa kabla ya kutumia
jibu, kisha rudi kwenye [uchunguzi wa kifani](../../README.md#check-your-understanding)
au uchague kifani kingine kutoka kwenye [muhtasari](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->