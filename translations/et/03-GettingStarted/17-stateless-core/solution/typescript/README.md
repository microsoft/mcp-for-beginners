# Olekuta tuum TypeScriptis

See õppetund käsitleb [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Õpi tänapäevast läbirääkimist, päringupõhiseid metaandmeid, selgesõnalisi käepidemeid ja voorupõhist
suunamist. Loe [õppetundi ja ainult kohaliku identiteedi hoiatust](../../README.md)
enne HTTP-režiimi käivitamist.

## Eeltingimused ja seadistus

Kasuta Node.js 26.14.0 ja Python 3.13.17 standardteegi testikäivitaja jaoks.
Selles kataloogis:

```powershell
npm ci
npm run build
```

Modulaarse kliendi/serveri/tuuma paketid on fikseeritud versioonile 2.4.0, Node'i adapter versioonile
2.1.2, Zod versioonile 4.6.7 ja TypeScript versioonile 6.0.3. Modulaarse SDK toe alampiir
on 2.0.0; näidis kasutab uuemat hoidla sihtversiooni.

See `cross-spawn` override fikseerib upstreami 7.1.1 väljalaske commiti
`f408280b07671b1c24d22c7282259016da80403a`, järgides hoidla tava
parandatud Windowsi protsesside käivitamise sõltuvuse jaoks. npm kontrollib
lukufaili arhiivi terviklust; TLS-i möödahiilimine pole vajalik.

## Käivita

```powershell
npm run client
```

Klient uurib päris STDIO-serverit, kasutades ainult tänapäevast automaatset läbirääkimist.
Oota avastustulemusi, kahe tööriista nime ja tulemust, mis sisaldab `guide`.

HTTP jaoks jäta see server tööle:

```powershell
npm start -- --http
```

Teises terminalis:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Oota `guide` tulemuses. Testid kontrollivad, et tagastatud koopia erineb
loomisel saadud koopiast. Peata server klahvikombinatsiooniga Ctrl+C.

## Kontrolli

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Oota viit edukat testi käsust `test_protocol.py`, seejärel üht edukat testi käsust
ühist `test_transcript.py`ja kahte loetletud tööriista. Testid käivitavad ja peatavad
oma serverid. API päritolu ja tõendite piirangud on kirjas [õppetunnis](../../README.md#inspector-and-source-provenance).

## Miks server ümbritseb STDIO-transporti

Spetsifikatsioon ütleb, et server **PEAB** vastama päringule, mille protokolliversiooni ta
ei toeta, vastusega `UnsupportedProtocolVersionError` (`-32022`), ning et
ta võtab iga päringu iseseisvalt vastu või lükkab selle tagasi
([Protokolliversiooni läbirääkimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK 2.4.0 `serveStdio` kontrollib versiooni ainult ühenduse avamisel.
Pärast esimest tänapäevast päringut edastab see hilisemad päringud kontrollimata.

`server.ts` seetõttu annab see väikese `VersionCheckedStdio` transpordi üle
`serveStdio`. See tagastab `-32022` iga päringu puhul, mis väidab toetamata
versiooni, ja edastab kõik muu edasi. Ühise transkriptsiooni
`unsupported-version` samm ebaõnnestub ilma selleta. HTTP-käsitleja kontrollib juba iga
päringut, seega ei vaja see ümbriskihti.
[TypeScripti migratsioonikaart](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
sisaldab üksikasju.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->