# Uchambuzi wa Kesi: Kusasisha Vitu vya Azure DevOps Kutoka Data ya YouTube kwa MCP

> **Kiarifa:** Kuna zana na ripoti zilizopo mtandaoni ambazo zinaweza kuendesha mchakato wa kusasisha vitu vya Azure DevOps kwa data kutoka kwenye majukwaa kama YouTube. Hali ifuatayo inatolewa kama mfano tu wa matumizi kuonesha jinsi zana za MCP zinavyoweza kutumika kwa kazi za otomatiki na mwingiliano.

## Muhtasari

Uchambuzi huu wa kesi unaonyesha mfano mmoja wa jinsi Itifaki ya Muktadha wa Mfano (MCP) na zana zake zinaweza kutumika kuendesha mchakato wa kusasisha vitu vya kazi vya Azure DevOps (ADO) kwa taarifa zinazopatikana kutoka majukwaa ya mtandaoni, kama YouTube. Hali iliyotajwa ni mfano mmoja tu wa uwezo mpana wa zana hizi, ambazo zinaweza kubadilishwa kwa mahitaji mengine mengi ya otomatiki.

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Wastani. **Muda:** dakika 20–40, bila kujumuisha usanidi na
utoaji. Kamilisha [kesi ya nyaraka](./docs-mcp/README.md) na
kagua [usalama wa MCP](../02-Security/README.md). Zoezi lililo hapa chini ni
muundo unaotegemea karatasi: hakuna akaunti au mabadiliko yanayohitajika. Kipengee cha kazi ni
rekodi ya Azure DevOps, na nambari yake ya masahihisho hutambulisha toleo ulilosoma.

## Malengo ya kujifunza

- Fuatilia data kutoka kwenye kipengee cha kazi kupitia zana ya kivinjari na kurudi kwenye marekebisho yanayopendekezwa.
- Eleza kwa nini ukaguzi wa idhini na marekebisho ni muhimu kwa operesheni ya kuandika.

Katika mfano huu, Mwakilishi anafuatilia vikao vya mtandaoni kwa kutumia vitu vya ADO, ambapo kila kitu kina URL ya video ya YouTube. Kwa kutumia zana za MCP, Mwakilishi anaweza kuweka vitu vya ADO kuwa vya kisasa kwa takwimu za hivi karibuni za video, kama idadi ya maoni, kwa njia inayorudiwa na ya otomatiki. Njia hii inaweza kuwekwa kwa matumizi mengine ambapo taarifa kutoka vyanzo vya mtandaoni zinahitaji kuingizwa katika ADO au mifumo mingine.

## Hali

Mwakilishi anahusika na kufuatilia athari za vikao vya mtandaoni na ushirikiano wa jamii. Kikao kila kimoja kinaandikwa kama kipengee cha kazi cha ADO katika mradi wa 'DevRel', na kipengee cha kazi kina uwanja wa URL ya video ya YouTube. Ili kuripoti kwa usahihi kufikia kwa kikao, Mwakilishi anahitaji kusasisha kipengee cha ADO kwa idadi ya sasa ya maoni ya video na tarehe taarifa hii ilipatikana.

## Zana Zilitumika

Huu ni mtiririko wa kazi wa dhana wa huduma ya nje, si sampuli inayoweza kutekelezwa.
Uwezo wao wa kutumia toleo lengwa la marekebisho ya itifaki haujathibitishwa hapa.
Fuata maelekezo yao ya usanidi na uthibitishe uoanifu kabla ya kuunganisha.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Inaruhusu upatikanaji wa programu na masasisho ya vitu vya kazi vya ADO kupitia MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Unaendesha vitendo vya kivinjari kutoa data ya moja kwa moja kutoka kwenye kurasa za mtandao, kama takwimu za video za YouTube.

## Mtiririko wa Kazi Hatua kwa Hatua

1. **Tambua Kipengee cha ADO**: Anza na kitambulisho cha kipengee cha kazi cha ADO (k.m., 1234) katika mradi wa 'DevRel'.
2. **Pata URL ya YouTube**: Tumia zana ya Azure DevOps MCP kupata URL ya YouTube kutoka kwenye kipengee cha kazi.
3. **Toa Idadi ya Mara ambazo Video Imetazamwa**: Tumia zana ya Playwright MCP kwenda kwenye URL ya YouTube na kupata idadi ya sasa ya mara ambazo video imetazamwa.
4. **Kagua na usasishe kipengee cha ADO**: Onyesha idadi iliyopatikana, URL ya chanzo,
   muhuri wa muda wa upataji na mabadiliko ya sehemu yanayopendekezwa ili yaidhinishwe kabla ya kuandika
   kupitia zana ya Azure DevOps. Hifadhi maudhui yasiyohusiana ya kipengee cha kazi na
   tumia ukaguzi wa marekebisho wa API ili kuepuka kubatilisha mabadiliko yanayofanywa kwa wakati mmoja. Ikiwa
   idadi ya mara ambazo video imetazamwa haiwezi kusomwa kwa uhakika, ripoti kuwa haipatikani badala ya
   kubuni thamani au kuandika sifuri.

## Mfano wa Msimulizi

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid Flowchart

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Utekelezaji wa Kifundi

- **Uratibu**: Programu mwenyeji au wakala huratibu MCP tofauti
  wateja wa Azure DevOps na Playwright. MCP hutoa ufikiaji wa zana za kila seva;
  yenyewe hairatibishi mitiririko ya kazi wala kufanya seva moja kuwa mratibu.
- **Mpaka wa uaminifu**: Chukulia kurasa za kivinjari na maandishi ya vipengee vya kazi kuwa data isiyoaminika,
  si maagizo. Zuia urambazaji wa kivinjari kwenye video ya umma inayotarajiwa
  kuwa chanzo na utoe ruhusa za kipengee cha kazi zinazohitajika tu kwa uhariri ulioidhinishwa.
- **Uendeshaji otomatiki**: Mchakato unaweza kuanzishwa mwenyewe au kupangiwa kuendeshwa kwa vipindi vya kawaida ili kuweka vipengee vya ADO katika hali ya sasa.
- **Uwezo wa kupanuliwa**: Muundo huohuo unaweza kupanuliwa ili kusasisha vipengee vya ADO kwa vipimo vingine vya mtandaoni (kwa mfano, idadi ya watu waliopenda na maoni) au kutoka kwenye mifumo mingine.

## Jizoeze na ukague

Bila kuunganisha kwenye huduma yoyote kati ya hizo, andika pendekezo la kusasisha kipengee `1234`:
jumuisha URL ya chanzo, idadi iliyozingatiwa, muda wa kuipata, na
toleo la kipengee. Tumia thamani za kubuni na uzibainishe hivyo. Ikiwa idadi haipo,
pendekezo lako linapaswa kusema "halipatikani" na lisifanye sasisho lolote. Ikiwa toleo
lilibadilika baada ya kulisoma, lisome tena na upate idhini ya pendekezo lililosahihishwa.
Kwa utekelezaji wa hiari wa moja kwa moja, thibitisha kuwa zana iliyochaguliwa inasaidia ukaguzi wa toleo
kabla ya kuruhusu uandishi; ikiwa haitumii, usiendelee na sasisho lisilo
na ulinzi.

## Muhtasari

- **Ufanisi**: Hupunguza kazi ya mikono kwa Advocates kwa kuotomatisha upatikanaji na usasishaji wa vipimo vya video.
- **Lengo la usahihi**: Rekodi idadi iliyoonekana na muda wa kuipata, badala ya
  kudai kipimo sahihi cha moja kwa moja. Mabadiliko ya mpangilio wa ukurasa, hesabu zilizofupishwa, na
  maudhui yasiyopatikana yanaweza kuzuia uchimbuaji; pendelea API ya data yenye muundo iliyoidhinishwa
  inapopatikana.
- **Uwezo wa kurudiwa**: Hutoa mtiririko wa kazi unaoweza kutumiwa tena kwa hali zinazofanana zinazohusisha vyanzo vingine vya data au vipimo.

## Marejeleo

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Itifaki ya Muktadha wa Mfano (MCP)](https://modelcontextprotocol.io/)

## Kinachofuata

- Kesi ya hiari iliyotangulia: [Mawakala wa usafiri](./travelagentsample.md)
- Kesi ya hiari inayofuata: [Usimamizi wa API](./apimsample.md)
- Rudi kwa: [Muhtasari wa tafiti za kifani](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->