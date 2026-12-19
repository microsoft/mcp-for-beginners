# Somo la Maabara la 3: Jenga na utatue hitilafu za seva ya hali ya hewa

Chapisha zana, rasilimali na kidokezo cha hali ya hewa vilivyo na aina maalum kwa kutumia MCP SDK **2.3.0**,
kisha kagua tabia zake kupitia stdio na Streamable HTTP.
Somo hili linatumia [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Kiwango:** Cha kati. **Muda:** Dakika 45–90, bila kujumuisha usanidi, upakuaji,
na utoaji wa rasilimali za wingu.

## Malengo ya kujifunza

- Bainisha vizuizi vya ingizo na matokeo ya zana yaliyo na muundo.
- Tofautisha hitilafu za utekelezaji wa zana na hitilafu za itifaki ya JSON-RPC.
- Fichua rasilimali na kidokezo pamoja na zana.
- Tatua hitilafu za seva ya itifaki ya sasa bila handshake ya zamani.
- Unganisha mwenyeji wa kompyuta ya mezani anayeoana bila kudhani kuwa faili za Toolkit zimetengenezwa.

## Masharti ya awali

Kamilisha [Somo la Maabara la 2](../lab2/README.md). Tumia CPython **3.13.17**, hiari
debugpy **1.8.22**, na Inspector, ambayo pia ni hiari, **2.18.0** pamoja na Node.js **26.14.0 LTS**.
Amri zote za usakinishaji na/uendeshaji ziko katika [README ya sampuli ya hali ya hewa](code/weather_mcp/README.md).

## Chunguza seva

MCP **zana** huendesha operesheni, **rasilimali** hutoa data inayotambuliwa na
URI, na **kidokezo** ni kiolezo cha ujumbe kinachoweza kutumiwa tena. Schema hufafanua
sehemu na vizuizi ambavyo mteja anaweza kukagua kabla ya kuita zana.

Fungua [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` ndilo darasa la seva la kiwango cha juu katika SDK 2.x; linachukua nafasi ya jina la
`FastMCP` 1.x. Jina la `get_weather` kazi hupokea eneo lisilo tupu lenye urefu usiozidi kikomo
na kurudisha `Weather` muundo wa Pydantic. SDK hutengeneza schema za ingizo na
matokeo zote mbili na kutoa `structuredContent`.

Zana hurejesha data ya mfano ya kufundishia iliyo bainifu, badala ya utabiri wa nasibu.
Sehemu yake ya `source` inasema kuwa matokeo si hali ya hewa ya moja kwa moja. Maeneo yasiyo na kitu au yenye nafasi tupu pekee
husababisha hitilafu; hitilafu hairudishwi kama mfuatano uliofanikiwa.

Rasilimali hii `weather://guide` inaeleza kizuizi hiki. Kidokezo `weather_report`
huiomba modeli ikifichue. Orodhesha na uite aina zote tatu za uwezo
kwa kutumia Inspector; usichanganye kiolezo cha kidokezo na agizo la kuendesha
zana kiotomatiki.

## Endesha na uunganishe

Fuata [usanidi wa sampuli](code/weather_mcp/README.md#install-and-run).
Sehemu ya kuingilia hutumia `stdio`, `http`, na jina mbadala la `streamable-http` .
HTTP husikiliza katika `http://127.0.0.1:3001/mcp`, ikiwa na ukaguzi dhahiri wa Host/na Origin,
majibu ya JSON, na maombi yasiyo na hali.

Katika Toolkit Agent Builder inayotumia itifaki ya sasa, ongeza mwisho huu kama seva maalum ya MCP ya
Streamable HTTP na uchague utumaji wa modeli unaopatikana. Uliza:
`What does the Seattle weather fixture say, and is it a live forecast?`
Thibitisha kuwa jibu linafichua kwamba data ni ya kubuni.

Ikiwa huna utumaji ulioidhinishwa, ruka Agent Builder na utumie
Inspector au majaribio ya kiotomatiki yaliyo hapa chini. Sampuli hii haitoi
wasifu wa kiotomatiki wa kuzindua Agent Builder.

## Tatua hitilafu na uhakikishe

Tumia [usanidi wa chanzo wa Inspector na amri za CLI](../inspector/README.md).
Gundua seva, orodhesha zana/rasilimali/na vidokezo, ita `get_weather`, soma
`weather://guide`, na upate `weather_report` kwa hoja ya eneo.
Kagua maudhui ya zana yenye muundo na vidokezo vya akiba vinavyopatikana. CLI ya Inspector
huenda ikaacha bahasha ya waya ya `resultType: "complete"`.
Kwa Seattle, tarajia `temperature_c` 21, `condition` `Sunny`, na `source`
inayotambua matokeo kama data ya mfano ya kufundishia. Thamani hizo hizo si
utabiri wa jiji lolote.

Maelekezo ya [kutatua hitilafu ya sampuli](code/weather_mcp/README.md#debug-and-test)
huwasha debugpy kwenye loopback pekee. Weka sehemu ya kusimama katika `get_weather`, unganisha
VS Code, kisha uite kutoka kwa mteja wako. Kuanzishwa kwa mchakato wa kitatuzi si
uthibitisho kwamba mwenyeji wa picha ameunganika.

Kutoka katika mazingira ya uthibitishaji wa mzizi wa moduli, endesha:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Hizi ni njia halisi za SDK, si miito ya kazi ya Python pekee. Majaribio hufunika
metadata ya sasa na vichwa vya uelekezaji, rasilimali/vidokezo, ingizo batili,
hitilafu ya rasilimali inayokosekana `-32602`, na maombi huru ya HTTP bila
uanzishaji au kitambulisho cha kipindi.

## Kagua na utatue matatizo

Kwa nini ufichue zana na rasilimali zote mbili? Zana hurejesha uchunguzi
wenye muundo wa eneo; rasilimali inaeleza jinsi ya kuutafsiri. Kidokezo
ni kiolezo na hakiiti zana chenyewe. Eneo tupu ni
hitilafu, si utabiri.

Ikiwa mlango wa HTTP unatumika au Inspector haiwezi kuunganisha, simamisha kisikilizaji kingine
na ukague URL na usafirishaji katika
[mwongozo wa utatuzi wa sampuli](code/weather_mcp/README.md#troubleshooting).

Umechunguza aina zote tatu za uwezo na mipaka yake. Rudi kwenye
[somo lililotangulia: Somo la Maabara la 2](../lab2/README.md), au endelea hadi
[Somo la Maabara la 4: Otomatisha mtiririko wa kazi wa uendelezaji](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->