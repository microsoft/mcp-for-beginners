# Mitme edasi-tagasi vooruga sisend TypeScriptis

See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Õpi kasutama tüübistatud elitsiteerimise abifunktsioone, allkirjastatud olekut ja selgesõnalist kasutajasisendit ning tegema uue katse
uue ID-ga. Loe [identiteedi ja kordusesituse piire](../../README.md#protect-continuation-state).

## Eeldused ja seadistus

Kasuta standardteegi testikäivituseks Node.js-i 26.14.0 ja Pythonit 3.13.17.
Selles kataloogis:

```powershell
npm ci
npm run build
```

Modulaarse kliendi/serveri/põhipakettide versiooniks on määratud 2.4.0, Node'i adapteri versiooniks
2.1.2, Zodi versiooniks 4.6.7 ja TypeScripti versiooniks 6.0.3. Modulaarse SDK minimaalne toetatud versioon
on 2.0.0; selles näites kasutatakse hoidla uuemat sihtversiooni.

See `cross-spawn` override fikseerib ülesvoolu 7.1.1 väljalaske commiti
`f408280b07671b1c24d22c7282259016da80403a`, järgides hoidla tava
paigatud Windowsi protsesside käivitamise sõltuvuse puhul. npm kontrollib
lukufaili arhiivi terviklust; TLS-i kontrollist möödahiilimine pole vajalik.

## Käivita

```powershell
npm run client
```

Oodatav tulemus `input_required: original request has ended`. Sisesta `brief` kui seda küsitakse
küsitakse. Tulemuse `complete:` massiiv sisaldab `brief note about MCP`.
Korda sama katset väärtusega `decline` või `cancel`; oota veatulemust, milles pole märkust.

HTTP puhul jäta see server tööle:

```powershell
npm start -- --http
```

Teises terminalis:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

Toimingud on samad. Peata server klahvikombinatsiooniga Ctrl+C.

## Kontrollimine

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Oodata on viit edukalt läbitud testi ja `preview_note` Testid käivitavad ja peatavad
oma serverid. Inspector kontrollib avastamist; SDK kliendi testid katsetavad
kogu edasi-tagasi vooru. Vaata [API allikaid ja tõendeid](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->