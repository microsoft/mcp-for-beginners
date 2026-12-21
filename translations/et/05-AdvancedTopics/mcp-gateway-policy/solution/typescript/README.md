# Lüüsi poliitika TypeScriptis

> See õppetund põhineb [MCP spetsifikatsioonil 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Selle [Pythoni testnäidise pordiversioon](../python/README.md) kasutab modulaarset
TypeScript SDK-d 2.4.0 (`@modelcontextprotocol/client` ja
`@modelcontextprotocol/server`). Selles on ainult testid, juhendavat skripti pole
Loe kõigepealt [õppetunni ülevaadet](../../README.md) .

## Eeldused ja seadistus

Kasuta Node.js-i versiooni 26.14.0. Selles kataloogis:

```powershell
npm ci
```

`npm ci` installib failis määratud täpsed versioonid `package-lock.json`. SDK paketid
on lukustatud versioonile 2.4.0. Labor kasutab ka `jose` labori tunnuste allkirjastamiseks ja kontrollimiseks
ning `zod` tööriista sisendskeemide jaoks.

## Kontrollimine

```powershell
npm test
npm run build
```

Oodata on 27 edukalt läbitud testi: kokkuvõttes kuvatakse `tests 27`, `pass 27`, ja
`fail 0`. `npm run build`
kontrollib lähtefaile ja teste ranges režiimis ning kirjutab väljundi faili `dist/`.

Testid ei vaja võrguühendust. Loopback-pordil kuulab ainult lüüs ja selle valib
operatsioonisüsteem. Lüüs kutsub MCP-serverit ja pakkuja aseesindajat
protsessi sees, seega pole sellel pordil eraldi serverit ega pakkujat kuulamas.

| Testirühm | Kriteerium |
| --- | --- |
| „marsruutimise päised peavad ühtima päringu sisuga“ | `Mcp-Method`, `Mcp-Name`, ja protokolli versioon peab ühtima päringu sisuga; `tools/list` ei lähe `Mcp-Name` läbi. |
| „Mcp-Param-Region peegeldab annoteeritud piirkonna argumenti“ | SDK klient peegeldab `Region`; vigased annotatsioonid ja päise/sisu mittevastavused lükatakse tagasi. |
| „autoriseerimine lähtub tunnusest, mitte kunagi päistest“ | Väljastaja, auditooriumi ja aegumise vead (401) on ulatuse vigadest eraldi (403); identiteet saadakse ainult tunnusest. |
| „tugevdatud autoriseerimine“ | Väljakutse, nõusolek, ulatuste ühend, üks korduskatse, keeldumine, piiratud korduskatsed ja RFC 9207 `iss`. |
| „W3C jäljekontekst liigub läbi MCP-hüppe“ | Sama jälje ID, uued spanni ID-d, alles jäetud `tracestate`ja eemaldatud tundlik pagas. |
| „kaotatud vastuse korral tehakse korduskatse ilma teise kõrvalmõjuta“ | Uus päringu ID sama toimingu võtmega loob ühe broneeringu. |

Õppetunni [Käitumise kontrollimise](../../README.md#verify-the-behavior) tabel
seob iga testi nime selle kriteeriumiga.

## Failid

| Fail | Sisu |
| --- | --- |
| `src/gateway.ts` | Poliitikalüüs, `startStack()`ja kaotatud vastuse tõrge. |
| `src/mcpParams.ts` | `x-mcp-header` skannimine, `Mcp-Param-*` kodeerimine ja päise/sisu valideerimine. |
| `src/server.ts` | `McpServer` koos `get_forecast` ja `book_slot`, idempotentne `BookingStore`ja `ProviderStub`. |
| `src/client.ts` | `HostClient`: päiste peegeldamine, piiratud tugevdatud autoriseerimine, jäljekontekst ja turvalised korduskatsed. |
| `src/tokens.ts` | Labori väljastaja: HS256 tunnused, ulatuste hierarhia, nõusolek ja koodivahetus `iss`. |
| `src/tracing.ts` | W3C `traceparent` parsimine, pagasi filtreerimine ja mälus hoitav spannide logi. |
| `test/gateway.test.ts` | 27 `node:test` testid käivitatakse käsuga `tsx`. |

## Erinevused Pythoni testnäidisest

- TypeScript SDK 2.4.0 väljastab vigase annotatsiooni korral hoiatuse `x-mcp-header`
  ja registreerib tööriista sellest hoolimata. Python tekitab vea `InvalidSignature`.
  Seetõttu `src/mcpParams.ts` skannib annotatsioone ise ja lüüs kasutab seda
  skannimist.
- SDK hoiab marsruutimise päiste kontrollid enda sees, seega `src/gateway.ts` kontrollib
  `Mcp-Method`, `Mcp-Name`ja protokolli versiooni ise.
- Ainult Pythoni testid hõlmavad `resources/read` URI kontrolli, `Origin`
  ning GET-päringute tagasilükkamist ja uue võtmega topeltbroneerimise näidet. Ka
  TypeScripti lüüs lükkab tagasi `Origin` päised ja POST-päringutest erinevad päringud, kuid
  ükski TypeScripti test neid juhtumeid ei kontrolli.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->