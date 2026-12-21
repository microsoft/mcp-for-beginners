# Seva ya vitendo ya TypeScript

Somo hili linalenga [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`na Zod
`4.6.7`. Hili ni chaguo moja kati ya
[somo la utekelezaji wa vitendo](../../README.md), linalokadiriwa kuchukua dakika 60–120
bila kujumuisha usanidi na upakuaji. Fahamu misingi ya TypeScript na zana za MCP.
Utaunda na kuendesha seva, kujaribu zana na rasilimali zake zenye aina maalum, na
kubaini ni majibu yapi yaliyoigwa.
SDK ni maktaba inayotumiwa kuunda seva. Kiolezo cha rasilimali hufafanua
anwani zenye sehemu inayobadilika, na uthibitishaji hukagua aina za hoja za zana.
Matukio ya ufuatiliaji ni ujumbe ambao programu hutoa ili kurekodi yaliyotokea.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) huonyesha usajili wa zana zenye aina maalum, uthibitishaji,
matukio ya ufuatiliaji, na `test://{query}` kiolezo cha rasilimali. Matokeo yake ya `demo-model`
ukamilishaji na utafutaji yameigwa; hakuna taarifa za utambulisho za mtoa huduma
zinazohitajika. Chaguo za ukamilishaji si utekelezaji halisi wa utiririshaji au
utengenezaji wa modeli.

## Sakinisha, jenga na endesha

Kutoka kwenye saraka hii:

```powershell
npm ci
npm run build
npm start
```

ingizo la kawaida/toleo la kawaida (stdio). Inatumia
`serveStdio` kuanzisha itifaki ya sasa na kukataa miunganisho ya zamani.
Kumbukumbu huenda kwenye hitilafu ya kawaida (stderr), si kwenye toleo la kawaida (stdout),
ambalo hubeba ujumbe wa itifaki.
Bonyeza Ctrl+C kuisimamisha. Ili kuijaribu bila Inspector, isimamishe kisha uendeshe
majaribio ya pamoja yaliyo hapa chini; yanaanzisha seva zao wenyewe.

## Jaribu utekelezaji wote wa Node

Seti ya majaribio ya pamoja iko katika
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Sakinisha pia utegemezi wa mteja:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Ugunduzi humwezesha mteja kujua uwezo wa seva. Ukaguzi huo nne huanzisha
seva zote mbili na hushughulikia ugunduzi, utendakazi wa zana na rasilimali, modeli batili,
na matoleo yasiyotumika. Pia hukagua
metadata ya matokeo na akiba: metadata ya akiba hueleza iwapo matokeo yanaweza
kuhifadhiwa na kutumiwa tena.
Tarajia majaribio manne kufaulu bila hitilafu. Ikiwa utegemezi haupo, hakikisha
kwamba `npm ci` ilifaulu katika saraka zote mbili. Ikiwa build haipo, endesha tena
`npm run build` katika saraka hii.

## Kagua seva iliyokusanywa

Fuata [usanidi wa Inspector CLI](../../README.md#inspector-cli-setup) kwanza:

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Mfano huu hauna msikilizaji wa HTTP wala utekelezaji wa OAuth. OAuth ni
mfumo wa kutoa ruhusa ya kufikia huduma. Usifichue usafirishaji huu wa subprocess
kama huduma ya mbali isiyohitaji uthibitishaji.

## Kagua na uendelee

Tafuta usajili wa zana wenye aina maalum `completion` katika [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Hurejesha nini bila kuwasiliana na modeli?

Seva hutumia usajili wa zana zenye aina maalum na kuthibitisha ingizo. Matokeo yake ya ukamilishaji
na rasilimali yameigwa; hakuna mtoa huduma anayewasiliana. Rudi kwenye zoezi la
[somo](../../README.md#exercise) au jaribu
[ugawaji wa kurasa](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->