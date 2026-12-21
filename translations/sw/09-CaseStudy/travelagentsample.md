# Uchunguzi kifani: Mawakala wa Usafiri wa Azure AI

## Muhtasari

[Mawakala wa Usafiri wa Azure AI](https://github.com/Azure-Samples/azure-ai-travel-agents)
ni programu ya marejeleo ya mawakala wengi. Kipanga shughuli chake hufasiri ombi la usafiri
na kuita zana maalum kupitia klienti za MCP. MCP husanifisha mwingiliano huo wa
zana; yenyewe hairatibu mawakala wala kuhifadhi mazungumzo.

Somo hili linalenga [vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Wastani. **Muda:** dakika 20–40, bila kujumuisha usanidi, upakuaji,
na ugavi wa rasilimali za wingu. Kamilisha [kesi ya nyaraka](./docs-mcp/README.md)
kwanza. Uchunguzi huu unahitaji kivinjari na chanzo kilichounganishwa; kuendesha
programu ni hiari.

Huyu *mratibu* ni msimbo wa programu unaoratibu hatua. Mteja wa MCP
huunganisha programu hiyo na seva, ambayo hutoa shughuli zinazoitwa zana.

Maelezo haya yanafuata chanzo asilia
[README katika marekebisho c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
iliyokaguliwa tarehe 3 Desemba 2026. Utangamano wa programu ya nje na
MCP 2026-07-28 haujathibitishwa hapa. Maelezo ya usanifu si uthibitisho wa
usaidizi wa itifaki au utayari wa matumizi ya uzalishaji.

## Malengo ya kujifunza

- Tofautisha uratibu wa programu na ufikiaji wa zana za MCP.
- Fuatilia ombi la mtumiaji kupitia huduma maalum hadi kwenye kiolesura cha mtumiaji.
- Linganisha mifumo ya uratibu huku ukidumisha mpaka thabiti wa zana.
- Tambua mahali ambapo uwekaji, utambulisho, inferensi ya modeli na uangalizi vinapaswa kuwekwa.

## Mimarisho

![Kiolesura cha programu ya usafiri, vipangaji kazi, na seva za zana za MCP zinazopangishwa kivyake](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

Programu ya upstream inaeleza chaguo tatu za uratibu zinazojitegemea:
**LangChain.js**, **LlamaIndex.TS**, na **Microsoft Agent Framework**. Kila
mratibu huratibu mawakala na wateja wa MCP. Seva za MCP hutekelezwa
kwa kujitegemea katika Python, Node.js, Java, na .NET.

Majukumu ya wakala yaliyoandikwa ni:

| Kipengele | Wajibu |
|---|---|
| Uelewa wa maswali ya wateja | Toa mapendeleo ya usafiri kutoka kwa ombi la mtumiaji. |
| Mapendekezo ya maeneo ya kwenda | Pendekeza maeneo ya kwenda kulingana na mapendeleo hayo. |
| Upangaji wa ratiba ya safari | Tengeneza ratiba na mpango wa safari. |
| Echo Ping | Toa mfano mdogo wa seva ya MCP kwa ajili ya ukaguzi wa muunganisho. |

Kontena zinaunga mkono usambazaji kwenye Azure Container Apps. README ya upstream
pia inaeleza uwekaji ala wa OpenTelemetry na Aspire Dashboard. Kuhusu
kipanga, mtoa huduma wa modeli, na seva za MCP, ni masuala tofauti: kubadilisha
endpoint ya modeli si lazima kubadilishe schema ya ingizo ya zana.

Usidhani kwamba kila uwekaji unajumuisha Azure AI Search, kwamba MCP
server inasimamia mazungumzo, au kwamba vidhibiti vya utambulisho vimewezeshwa kwa sababu tu
programu inaendeshwa kwenye Azure. Kagua toleo lililochaguliwa la upstream
na usanidi wa uwekaji ili kubaini sifa hizo.

## Fuata ombi la usafiri

Fikiria ombi: "Panga ziara ya siku tatu jijini Paris yenye makumbusho na ya umma
usafiri."

1. Kiolesura cha UI hutuma ombi kwa mratibu wa programu iliyochaguliwa.
2. Kipengele cha kuelewa hoja hutoa lengwa, muda, na
   mapendeleo. Mfumo mwenyeji huhifadhi hali yoyote ya mazungumzo inayohitaji.
3. Mratibu hutumia wateja wa MCP kuita zana zinazofaa za lengwa na
   ratiba ya safari. Kila seva huthibitisha hoja za zana zake kivyake.
4. Mratibu huchanganya matokeo ya zana na matokeo ya modeli na kurudisha mpango
   kwenye UI.
5. Ufuatiliaji hurekodi miito mahususi ili hitilafu ziweze
   kutofautishwa na pendekezo lisilokamilika au lisiloungwa mkono.

Huu ni muhtasari wa kimawazo wa vipengele vilivyoandikwa, si rekodi ya
utekelezaji. Mapendekezo ya usafiri si nafasi zilizowekwa zilizothibitishwa. Kiendelezi chochote
kinachoweka nafasi au kulipia kinahitaji idhini ya wazi na uidhinishaji upande wa seva;
maelezo ya zana ni vidokezo, si utekelezaji wa udhibiti wa ruhusa.

## Uchunguzi wa vitendo

Tumia maelekezo ya upstream ya
[usanidi na usanifu](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
kwa toleo lililochaguliwa badala ya kunakili hati ya zamani ya uwekaji.

1. Katika README iliyounganishwa, tafuta mchoro wa usanifu na uchague
   orchestrator mmoja. Tambua UI, orchestrator na seva za zana kwenye mchoro.
2. Rekodi njia ambayo ombi la Paris linafuata kutoka kwa mtumiaji hadi huduma ya ratiba ya safari
   na kurudi. Linganisha na [mfuatano wa dhana hapo juu](#follow-a-travel-request).
3. Hiari: kagua utekelezaji uliochaguliwa ili kufuatilia schema ya zana na
   utekelezaji wake. Rekodi ingizo lake, matokeo, vyanzo vya data na hitilafu.
4. Ikiwa unaiendesha katika mazingira yako mwenyewe, kagua toleo halisi la itifaki.
   Kwa MCP 2026-07-28, tuma ombi lenye `2026-07-28` toleo katika
   `_meta` (kwa mfano `server/discover`, kisha uangalie `supportedVersions`),
   kisha orodhesha na uite zana ya kusoma pekee. Mafanikio ya `initialize` yanathibitisha
   utangamano wa zamani pekee, si usaidizi wa itifaki ya sasa.
5. Linganisha mpaka huohuo wa zana katika lahaja nyingine ya upangaji. Tofautisha
   hali mahususi za mfumo wa kazi na ujumbe wa itifaki na mantiki ya biashara.

Onyesho la awali la ndani la upstream hutumia Docker Model Runner na modeli kubwa;
si sehemu ya seti ya majaribio ya Python ya nje ya mtandao ya moduli hii. Usambazaji wa Azure unaweza kuunda
rasilimali zinazotozwa. Kagua mahitaji ya awali, makadirio ya gharama, mipangilio ya utambulisho,
na maagizo ya kusafisha kabla ya kuiendesha.

Ikiwa njia ya chanzo imebadilika, tumia README iliyobandikwa hapo juu badala ya kudhani
kwamba tawi la hivi karibuni linafanana. Ikiwa modeli ya ndani au kontena itashindwa kuanza,
angalia mahitaji ya awali ya mradi wa chanzo na kumbukumbu za matukio; zoezi la mchoro halihitaji
usambazaji.

## Angalia uelewa wako

Ni kipengele gani kinachoratibu mawakala? Orchestrator hufanya hivyo; MCP hubeba
maombi ya zana kati ya mteja na seva. Pendekezo si nafasi iliyothibitishwa.
Kwa zana ya kuweka nafasi, hitaji idhini ya wazi na utekeleze uidhinishaji kwenye
seva, si kwenye prompt pekee.

## Miundo inayoweza kuhamishwa

Weka uratibu ndani ya programu, weka wazi violesura finyu vya zana, na
thibitisha data kwenye mpaka wa seva. Tumia utambulisho na uidhinishaji kwa kila ombi
kwa zana za HTTP zilizolindwa badala ya kutegemea muunganisho wa awali au kitambulisho cha
kipindi. Pendelea
[mtiririko wa sasa wa uidhinishaji wa MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
kwa seva za mbali zilizolindwa; pata vitambulisho vya stdio kutoka kwenye mazingira.

Haya ni mapendekezo ya usanifu kwa utekelezaji wako, si madai kwamba
kila lahaja ya upstream tayari imeyatekeleza.

## Marejeleo

- [Chanzo cha Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Uwekaji matoleo wa MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Mteja wa kisasa wa ndani wa nyaraka za MCP](./docs-mcp/solution/python/README.md)

## Nini kinafuata

- Iliyotangulia: [Urejeshaji wa nyaraka](./docs-mcp/README.md)
- Kisa kinachofuata cha hiari: [Kusasisha vipengee vya Azure DevOps kutoka YouTube](./UpdateADOItemsFromYT.md)
- Rudi kwa: [Muhtasari wa visa](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->