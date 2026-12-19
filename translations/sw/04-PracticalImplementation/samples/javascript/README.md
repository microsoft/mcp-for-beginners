# Seva ya vitendo ya JavaScript

Somo hili linalenga [Vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia Node.js `26.14.0`, `@modelcontextprotocol/server` na kiteja cha majaribio `2.4.0`,
na Zod `4.6.7`. Hili ni chaguo moja katika
[somo la vitendo la utekelezaji](../../README.md), linalokadiriwa kuchukua dakika 60–120
bila kujumuisha usanidi na upakuaji. Fahamu misingi ya JavaScript na zana za MCP.
Utaendesha seva, utajaribu zana na rasilimali, na utabaini ni majibu gani
yameigwa.
SDK ni maktaba inayotumiwa kuunda seva. Kiolezo cha rasilimali hufafanua
anwani zenye sehemu inayobadilika; uthibitishaji wa skima hukagua kuwa hoja za zana
zina muundo unaotarajiwa. Tukio la ufuatiliaji ni ujumbe unaotolewa na programu
ili kurekodi kilichotokea.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) inaonyesha zana ya ukamilishaji, rasilimali yenye kiolezo,
`search://{query}` uthibitishaji wa skima na matukio ya ufuatiliaji ya ndani.
Kitambulishi cha modeli ni `demo-model`: majibu, idadi ya tokeni na ucheleweshaji
yameigwa. Hakuna mtoa huduma wa AI au utafutaji anayewasiliana naye, na huu si mfano wa utengenezaji wa matokeo kwa utiririshaji.
Tokeni ni vipande vya maandishi vinavyotumiwa na modeli; idadi ya tokeni katika mfano huu
imeigwa, si vipimo vya matumizi ya modeli.

## Sakinisha na uendeshe

Kutoka kwenye saraka hii:

```powershell
npm ci
npm start
```

Seva husubiri kiteja kupitia ingizo la kawaida/na matokeo (stdio). Usiandike
amri za ganda ndani yake. Kumbukumbu hutumwa kwenye kosa la kawaida (stderr); matokeo ya kawaida
(stdout) yamehifadhiwa kwa ajili ya ujumbe wa MCP.
Bonyeza Ctrl+C ili kusimamisha seva. Ili kuijaribu bila Inspector, isimamishe
kisha endesha kundi la majaribio la pamoja hapa chini; kundi hilo huanzisha seva yake lenyewe.

Utekelezaji hutumia mbinu za `registerTool` na `registerResource`
za SDK. `serveStdio` huanzisha mawasiliano kwa kutumia itifaki ya sasa na
hukataa miunganisho ya zamani. Orodha ya matoleo yanayotumika pekee
haichagui jinsi ujumbe unavyotumwa.

## Endesha majaribio ya itifaki ya pamoja

Kundi hili huanzisha seva hii na toleo lililoundwa la TypeScript:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Ugunduzi huwezesha kiteja kujua uwezo wa seva. Majaribio manne
hujaribu ugunduzi halisi, zana ya ukamilishaji, ingizo batili la modeli,
violezo na usomaji wa rasilimali, uorodheshaji thabiti wa zana, ombi na
metadata ya akiba, matoleo yasiyotumika na kutokuwepo kwa miunganisho ya zamani. Metadata ya akiba
hufafanua ikiwa matokeo yanaweza kuhifadhiwa na kutumiwa tena.
Yanatumia SDK rasmi halisi na ujumbe ghafi wa stdio, si itifaki ya kuigiza.
Tarajia majaribio manne kufaulu bila hitilafu. Ikiwa `npm ci` itashindwa, angalia
toleo la Node na muunganisho wa sajili ya vifurushi. Ikiwa kundi la majaribio haliwezi kupata
muundo wa TypeScript, rudia hatua za usakinishaji na uundaji kabla ya kuendesha `npm test`.

## Kagua seva

Fuata [maelekezo ya usanidi wa Inspector CLI](../../README.md#inspector-cli-setup) kwanza.
Kutoka kwenye saraka hii:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Vinginevyo, amri za Inspector za mara moja hutumia itifaki ya zamani kwa chaguomsingi.
Sampuli hii haina kisikilizaji cha mbali wala utekelezaji wa OAuth. OAuth ni
mfumo wa kutoa ruhusa ya kufikia huduma; hapa, mpaka wa uaminifu ni
mchakato wa ndani unaoanzisha seva.

## Kagua na uendelee

Tafuta `completion` usajili katika [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Hurudisha nini
bila kuwasiliana na modeli?

Seva huthibitisha ingizo la zana na hutoa kiolezo cha rasilimali; majibu yake ya
ukamilishaji na utafutaji yote yameigwa. Rudi kwenye
[zoezi la somo](../../README.md#exercise) au ujaribu
[uwekaji kurasa](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->