# Tiririsha maendeleo ya MCP kupitia HTTP

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Endesha seva ya HTTP ya ndani na mteja anayeripoti maendeleo wakati wa mwito wa zana.

## Utajifunza nini

Pokea arifa za maendeleo zinazohusishwa na ombi kupitia Streamable HTTP.
Arifa hizi zinahusiana na ombi la zana lililozianzisha.

## Mahitaji ya awali

Tumia CPython **3.13.17** na **mcp==2.3.0**.

## Sanidi na uendeshe

Kutoka kwenye saraka hii:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Kwenye macOS au Linux, washa kwa kutumia `source .venv/bin/activate`.
Katika terminal ya pili ukitumia mazingira yaleyale, endesha `python client.py`.
Mwisho wa huduma ni `http://127.0.0.1:8000/mcp`.
Tarajia ripoti za maendeleo zinazoongezeka `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, zikifuatiwa
na majina ya faili zilizochakatwa pamoja na ujumbe `hello`.

## Unachojifunza

`process_files` huiga kazi; haisomi faili kutoka kwenye diski.
`ctx.report_progress` hutuma arifa kama matukio ya Server-Sent Events (SSE) katika
jibu la HTTP POST. Njia ya kawaida ya FastAPI `/stream` si utekelezaji wa MCP
Ya zamani `welcome.html` haitolewi na
sampuli hii.

Seva haina hali: kila ombi hubeba muktadha wake wa itifaki. Hii
hufungamana na anwani ya loopback pekee (mashine ya ndani) na hukagua Host na Origin
vichwa ili kupunguza anwani na asili za vivinjari inazokubali.
Mteja hutumia ugunduzi wa kisasa na metadata kwa kila ombi. Hautumi
`initialize`, hautumii kichwa cha session, wala kufungua mtiririko huru wa GET.
Usiwashe `json_response=True` wakati unahitaji maendeleo yanayotiririshwa.
Somo hili la ndani lisilo na uthibitishaji halikusudiwi kutumika kwenye intaneti; endelea na
somo la uidhinishaji kabla ya kufanya mwisho wa huduma upatikane kwa watumiaji wengine.

Endesha [majaribio ya Python yanayotumiwa pamoja](../../../tests/python/README.md) kutoka kwenye
mzizi wa hazina. Yanathibitisha maendeleo halisi ya HTTP, vichwa vya uelekezaji, makosa ya toleo
na thamani za Host zilizokataliwa/na Origin.

Miundo ya chanzo: [maendeleo ya SDK](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
na [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Utatuzi wa matatizo

Ikiwa mteja hawezi kuunganisha, hakikisha seva bado inaendelea kwenye
terminal ya kwanza na kwamba porti 8000 haitumiki tayari. Ikiwa uingizaji wa moduli utashindwa,
washe mazingira ambamo ulisakinisha mahitaji.

## Pima uelewa wako

Je, `process_files` husoma faili kutoka kwenye diski? Hapana. Huiga kazi na kuripoti
maendeleo ya majina yaliyotolewa.

## Muhtasari

Mteja hupokea maendeleo yanayohusishwa na ombi wakati seva ya ndani ya HTTP inaendelea.

## Kinachofuata

Endelea na [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->