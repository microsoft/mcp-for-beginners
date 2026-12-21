# Mooduli 02 migratsiooni tõendid

Täheldatud **3. detsember 2026 (UTC)**. See aruanne hõlmab ingliskeelseid
Mooduli 02 õppetunde ja `samples/cimd-dcr-auth`, mitte kogu õppekava.
Migratsioon põhineb eraldiseisval sõltuvuste uuendusel
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
See ei ühenda, muuda ega asenda seda pull request'i.

## Sihtmärk ja päritolu

- Protokoll: [MCP `2026-07-28`][spec], uusim ametlik stabiilne versioon
  valideerimise kuupäeval täheldatud.
- Käituskeskkond: Node.js **26.14.0**, npm **11.21.3**.
- Ametlik TypeScripti SDK: server/klient/põhiteek **2.4.0**, Node'i adapter
  **2.1.2**, Expressi adapter **2.0.2**.
- Inspector: **2.17.0**, ehitatud ametliku väljalaske lähtekoodist commit'il
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  Ehitatud CLI `--version` tagastab `2.17.0`.

Näidis järgib kontrollitud SDK deklaratsioone ja järgmisi ülesvoolu allikaid:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([kaasaegne serveri loomise tehas][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([primitiivide registreerimine ja ulatuse väljakutsed][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuthi orkestreerimine ja väljastajaga sidumine][oauth]).

Need on lähteviited, mitte väide, et kursuse näidis on kopeeritud
ülesvoolu näidisest. Kursuse testid on algupärane integratsioonikood.

## Natiivsete käskude tulemused

Käivita kataloogist `02-Security/samples/cimd-dcr-auth` ülaltoodud käituskeskkonnaga:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Kontroll | Täheldatud tulemus |
| --- | --- |
| Puhta lockfile'iga installimine | Läbitud |
| TypeScripti range ehitus | Läbitud |
| Natiivsed testid | 21 läbitud, sealhulgas algsed 12 testi |
| Tegelik Inspector CLI integratsioon | 1 läbitud: loetle tööriistad ja kutsu välja mõlemad tööriistad |
| Varasem natiivne npm audit | Väljumiskood 0; leide ei tagastatud |
| Auditi lõplik värskendamine | KINNITAMATA: HTTP 429; otseühenduse registriga TLS-i tõrge |

`test:inspector` vajab `INSPECTOR_CLI` et määrata installitud või
lähtekoodist ehitatud 2.17.0 CLI sisenemispunkt. See käivitab selle faili sama Node'i
käivitatavaga nagu testikäitaja. See ei installi Inspectorit globaalselt ega
kasuta kellegi salvestatud OAuthi mandaate.

Inspectori npm-i artefakti ei valideeritud: seadistatud register
ei pakkunud auditi ettevalmistamise ajal 2.17.0 artefakti. Edukas
käivitamine siin tõendab ametlikku **lähtekoodist ehitamist**, mitte ei tõesta
et `npx` see väljalase lahendatakse igas registris.

Lõplik nõuannete värskendus seadistatud registri vastu tagastas HTTP
`429 Too Many Requests`. Eraldi päring aadressile `registry.npmjs.org` ebaõnnestus
selle TLS-i käepigistus; TLS-i kontrollimist ei keelatud. Varasem edukas
audit ei leidnud ühtegi leidu, kuid kumbki ebaõnnestunud värskendus pole puhas audit.

## Mida testidega kontrollitakse

Ressursiserver kasutab sama rakenduse tehast ja JWT kontrollijat nii
testides kui ka tavalisel käivitamisel. Tootmises pole autentimise möödaviiku.
Eraldatud väljastaja eksisteerib ainult `test/` ja loob iga test-fixture'i jaoks uued allkirjastamis-
võtmed.

- Tegelikud HTTP `server/discover`, `tools/list`ning mõlemad `tools/call`
  toimingud; kaasaegsed päringumetaandmed ja peegeldatud päised.
- `resultType: "complete"`, privaatne discovery/loendi vahemäluvihjed, toetamata
  versiooni `-32022`, pärand-initsialiseerimise tagasilükkamine ja `405` jaoks
  seansilaadsed GET/DELETE-toimingud.
- JWT kontrollimine, puuduv ja vigane autoriseerimine, aegumine, väljastaja,
  sihtrühm, kliendi identiteet, ulatused ning Host-i ja Origin-i käitumine.
- `403 insufficient_scope` leitava ulatuse väljakutsega enne
  `greet` käivitamist; `registration-info` jääb kontrollitud helistajatele kättesaadavaks.
- Ametliku SDK S256 autoriseerimiskoodi vahetus ressursiindikaatoritega.
  Testväljastaja seob koodi väljakutse, kliendi, ümbersuunamise URI
  ja ressursiga ning väljastab seejärel tõelise JWT, mille ressursiserver aktsepteerib.
- RFC 9207 väljastajakontrollid enne vahetust, väljastajate täpne võrdlus ja
  väljastajavõtmega registreerimine teise autoriseerimisserveri valimisel.
- DCR-päringu/vastuse ühilduvus, CIMD identifikaatori/dokumendi struktuur ja
  teenuse tõrgete säilitamine vigadena, mitte autentimise
  õnnestumisena või sobimatu kasutajatõendi varuvariandina.

See näidis ei reklaami ressursse, viipasid, tellimusi, rakenduse oleku käepidemeid ega MRTR-i
toiminguid. Nende turbenõudeid
selgitatakse õppetundides, neid ei esitata rakendatud testikatvusena.

## Dokumentatsioon ja katvuse piirangud

Kõik kuus ingliskeelset turvalisuse õppetundi ja näidise README määratlevad siht-
versiooni ning ajakohased autoriseerimise/turbeallikad. Esitatud viidete
linkide parandused on lisatud. Tõlked ja tõlgitud pildid on muutmata;
tõlketöövoog peab need ingliskeelsetest allikatest uuesti genereerima.

Tõlkeallikad suhtelise asukohaga `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

Tavapärane piiritletud Markdowni lintimine on endiselt **ebaõnnestunud** olemasoleva vormingu tõttu:
659 leidu võrreldes 666-ga muutmata turbe baasversioonis, algse
seitsme dokumendi lõikes. Eraldi võrdluses, kus reavahe pikkus jäetakse välja,
on leide 272 võrreldes 278-ga. Migratsioon ei väida, et lintimise
tulemus oleks puhas, ega vaigista kogu hoidla lintimisreegleid.

Piiritletud Markdowni linkide audit lahendas kõik 37 kohalikku faililinki ja kontrollis
uusi päringumudeli ankruid. 77-st erinevast välis-URL-ist vastas edukalt
75. ISO 27001 leht tagastas HTTP 403 ja lingitud Microsofti
Tech Community artikli API Management kohta tagastas HTTP 400; mõlemad on
**kinnitamata**, mitte kinnitatult katki ega vaikimisi edukaks loetud.
Toored HTML-lingid, koodiplokkides olevad URL-id ja mitteseotud ankrud ei
olnud selle kontrolli osa.

OAuthi testid simuleerivad nõusolekut ja ümbersuunamisi loopback-väljastajaga.
Need ei ole päris identiteedipakkuja/brauseritest. Avalik HTTPS CIMD
majutamine ja hankimine, päris kasutaja nõusolek, pakkuja armatuurlaua sätted,
värskendustõendi poliitika, pilve juurutamine ja tootmise SSRF-i/väljamineva liikluse
jõustamine jäävad **kinnitamata**. Kasutage hooldatavat autoriseerimisteenuse pakkujat
ja järgige [ajakohaseid autoriseerimise][auth] ja [turvajuhiseid][security]
enne juurutamist.

Sõltuvuste audit on paketihalduri hetkeseisu tulemus, mitte
turvakinnitus, GitHubi hoiatuste lahendamine ega iga
tööriista käitumise audit. Algseid hoiatuste kirjeid ja privaatse auditi andmeid ei lisata
sellesse avalikku aruandesse.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->