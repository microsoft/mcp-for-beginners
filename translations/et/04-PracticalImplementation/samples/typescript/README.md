# TypeScripti praktiline server

See õppetund keskendub spetsifikatsioonile [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasuta Node.js-i `26.14.0`, `@modelcontextprotocol/server` `2.4.0`ja Zodit
`4.6.7`. See on üks võimalus
[praktilise rakendamise õppetunnis](../../README.md), mille läbimiseks kulub hinnanguliselt 60–120
minutit, millele ei lisandu seadistamine ja allalaadimised. Sul peaksid olema TypeScripti ja MCP tööriistade algteadmised.
Koostad ja käivitad serveri, katsetad selle tüübistatud tööriista ja ressurssi ning
teed kindlaks, millised vastused on simuleeritud.
SDK on teek serveri koostamiseks. Ressursimall määratleb
muutuva osaga aadressid ning valideerimine kontrollib tööriista argumentide tüüpe.
Seiresündmused on programmi väljastatavad sõnumid, mis salvestavad toimunu.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) näitab tüübistatud tööriista registreerimist, valideerimist,
seiresündmusi ja `test://{query}` ressursimalli. Selle `demo-model`
täitmisvalikud ja otsingutulemused on simuleeritud; teenusepakkuja mandaati pole
vaja. Täitmisvalikud ei tähenda päris voogedastuse ega mudeli
genereerimise teostust.

## Paigaldamine, koostamine ja käivitamine

Selles kataloogis:

```powershell
npm ci
npm run build
npm start
```

Server ootab klienti standardse sisendi/ja väljundi (stdio). Server kasutab
`serveStdio` praeguse protokolli käivitamiseks ja vanemate ühenduse
loomiskatsete tagasilükkamiseks. Logid väljastatakse standardveale (stderr), mitte standardväljundisse (stdout),
mis kannab protokolli sõnumeid.
Peata server klahvikombinatsiooniga Ctrl+C. Et seda ilma Inspectorita katsetada, peata server ja käivita
allpool toodud ühised testid; need käivitavad oma serveri.

## Testi mõlemat Node'i teostust

Ühine testikomplekt asub failis
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Paigalda ka selle kliendisõltuvus:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Avastamine võimaldab kliendil teada saada, mida server toetab. Neli kontrolli käivitavad
mõlemad serverid ning katavad avastamise, tööriista ja ressursi toimingud, vigased mudelid
ja toetamata versioonid. Samuti kontrollitakse
tulemuse ja vahemälu metaandmeid: vahemälu metaandmed kirjeldavad, kas tulemust võib
salvestada ja taaskasutada.
Oodata on nelja läbitud testi ja null tõrget. Kui mõni sõltuvus puudub, kontrolli, kas
käsk `npm ci` õnnestus mõlemas kataloogis. Kui koostatud fail puudub, käivita käsk uuesti
`npm run build` selles kataloogis.

## Tutvu kompileeritud serveriga

Järgi esmalt [Inspector CLI seadistusjuhiseid](../../README.md#inspector-cli-setup) :

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Näidisserveril pole HTTP-kuulajat ega OAuthi teostust. OAuth on
raamistik teenustele juurdepääsu andmiseks. Ära avalda seda alamprotsessi
transporti autentimata kaugteenusena.

## Kontrolli ja jätka

Leia tüübistatud `completion` registreerimine failis [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Mida see tagastab mudeliga ühendust võtmata?

Server kasutab tüübistatud tööriista registreerimist ja valideerib sisendeid. Selle täitmis-
ja ressursitulemused on simuleeritud; teenusepakkujaga ühendust ei võeta. Naase
[õppetunni harjutuse juurde](../../README.md#exercise) või proovi
[lehekülgede kaupa sirvimist](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->