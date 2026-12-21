# JavaScripti praktiline server

See õppetund lähtub [MCP spetsifikatsioonist 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasuta Node.js-i `26.14.0`, `@modelcontextprotocol/server` ja testklienti `2.4.0`,
ja Zodi `4.6.7`. See on üks võimalus
[praktilise teostuse õppetunnis](../../README.md), mille kestuseks on hinnanguliselt 60–120
minutit, millele ei arvestata paigaldamisele ja allalaadimisele kuluvat aega. Tunned JavaScripti ja MCP tööriistade põhitõdesid.
Käivitad serveri, kasutad tööriista ja ressurssi ning teed kindlaks, millised
vastused on simuleeritud.
SDK on teek serveri loomiseks. Ressursimall määratleb muutuvate osadega
aadresse; skeemi valideerimine kontrollib, kas tööriista argumentidel
on eeldatud kuju. Seiresündmus on teade, mille programm väljastab
toimunu salvestamiseks.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) näitab täiendustööriista ja malliga määratletud
`search://{query}` ressurssi, skeemi valideerimist ning kohalikke seiresündmusi.
Mudeli identifikaator on `demo-model`: vastused, tokenite arv ja viivitused on
simuleeritud. AI- ega otsinguteenuse pakkujaga ühendust ei võeta ning see pole voogedastusega
genereerimise näide. Tokenid on tekstiosad, mida mudel kasutab; selle näite
tokenite arv on simuleeritud, mitte mudeli kasutuse mõõtmistulemus.

## Paigalda ja käivita

Sellest kataloogist:

```powershell
npm ci
npm start
```

Server ootab klienti standardsisendi kaudu/väljund (stdio). Ära sisesta sinna
shellikäske. Logid väljastatakse standardveavoogu (stderr); standardväljund
(stdout) on reserveeritud MCP-sõnumitele.
Serveri peatamiseks vajuta Ctrl+C. Inspectorit kasutamata proovimiseks peata server
ja käivita allpool toodud ühine testikomplekt; see käivitab oma serveri.

Teostuses kasutatakse SDK `registerTool` ja `registerResource`
meetodeid. `serveStdio` alustab suhtlust praeguse protokolli abil ja
lükkab tagasi vanemad ühenduse loomise viisid. Toetatud versioonide loend üksi
ei määra, kuidas sõnumeid saadetakse.

## Käivita ühised protokollitestid

Testikomplekt käivitab nii selle serveri kui ka TypeScripti variandi:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Avastamine võimaldab kliendil teada saada, mida server toetab. Neli testi
kontrollivad tegelikku avastamist, täiendustööriista, vigast mudeli
sisendit, ressursimalle ja nende lugemist, tööriistade loendi järjepidevust, päringu- ja
vahemälu metaandmeid, toetamata versioone ning vanemate käepigistuste puudumist. Vahemälu
metaandmed kirjeldavad, kas tulemust võib salvestada ja taaskasutada.
Testides kasutatakse päris ametlikku SDK-d ja algseid stdio-sõnumeid, mitte protokolli maketti.
Oodata on nelja edukat testi ja mitte ühtegi tõrget. Kui `npm ci` nurjub, kontrolli Node'i
versiooni ja ühendust paketiregistriga. Kui testikomplekt ei leia
TypeScripti järku, korda enne käivitamist selle paigaldamise ja järgu loomise samme `npm test`.

## Uuri serverit

Kõigepealt järgi [Inspectori CLI seadistusjuhiseid](../../README.md#inspector-cli-setup) .
Sellest kataloogist:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Ajutised Inspectori käsud kasutavad muidu vaikimisi pärandprotokolli ajastut.
Selles näites pole kaugkuulajat ega OAuthi teostust. OAuth on
raamistik teenustele juurdepääsu andmiseks; siin määrab usalduspiiri
serveri käivitav kohalik protsess.

## Kontrolli ja jätka

Leia `completion` registreering failis [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Mida see
tagastab mudeliga ühendust võtmata?

Server valideerib tööriista sisendid ja pakub ressursimalli; nii selle
täiendamis- kui ka otsinguvastused on simuleeritud. Naase
[õppetunni harjutuse juurde](../../README.md#exercise) või proovi
[lehekülgede kaupa laadimist](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->