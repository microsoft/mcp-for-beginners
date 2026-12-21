# Kataloogi vahemällu salvestamine TypeScriptis

> See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Selle [vahemällu salvestamise õppetunni](../README.md) port pakub sama kataloogi, kasutades
TypeScripti SDK-d. Selle testid loendavad igas
stsenaariumis serverisse jõudvaid päringuid, nagu on näha
[päringute arvu tabelist](../README.md#count-the-requests-that-reach-the-server),
seega läbige esmalt Pythoni õppetund.

## Eeltingimused ja seadistamine

Kasutage Node.js-i versiooni 26.14.0. Selles kataloogis:

```powershell
npm ci
npm run build
```

Modulaarsed kliendi-, serveri- ja põhikomplektid on fikseeritud versioonile 2.4.0, Zod versioonile
4.6.7, `@types/node` 26.0.0 ja TypeScript versioonile 6.0.3.

See `cross-spawn` override fikseerib ülesvoolu versiooni 7.1.1 väljalaskekommiti
`f408280b07671b1c24d22c7282259016da80403a`, järgides repositooriumi tava
paigatud Windowsi protsesside käivitamise sõltuvuse puhul. npm kontrollib
lukufaili arhiivi terviklust; TLS-i kontrolli pole vaja eirata.

## Käivitage

```powershell
npm run client
```

Klient käivitab serveri stdio kaudu ja kuvab iga lugemise tagastatud väärtuse.
Nagu Pythoni õppetunnis, tähendab vastusenumbri kordumine, et klient edastas
selle lugemise vahemälust:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

Tegelik väljund on mitmele reale taandega vormindatud. Iga aruande lugemine teeb kaks
päringut: ühe `input_required` vooru, seejärel vastust kandva korduspäringu.
Kumbagi ei salvestata vahemällu, seega numbrid jätavad vahele.

`npm start` pakub sama kataloogi stdio kaudu igale MCP-kliendile.

## Tutvuge failidega

| Fail | Funktsioon |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Kataloogiserver, iga `RequestLog` selle serverisse jõudva päringu loendur ning protsessisisene Streamable HTTP lõpp-punkt fiktiivsete kandjatõendite taga. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` autoriseerimiskonteksti jaoks `createCatalogClient()`, ja `readWithInput()` MRTR-voorude jaoks. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) ja [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Ülaltoodud stdio-demonstratsioon. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Üks test iga päringute arvu stsenaariumi kohta. |

Server kasutab madala taseme `Server` kuna kataloog haldab ise oma
lehekülgi. See määrab loendi vihje serveriüleselt käsuga `cacheHints` ja tagastab
`ttlMs` ning `cacheScope` iga lugemise korral, nagu Pythoni server.

`createCatalogClient()` fikseerib `2026-07-28`, edastab `cachePartition` ja valikulise jagatud
ning lülitab MRTR-i automaatse täitmise välja. `responseCacheStore`Järgmises jaotises selgitatakse, miks.
Järgmises jaotises selgitatakse, miks.

## Kuidas TypeScripti klient vahemällu salvestab

TypeScripti klient salvestab vaikimisi vahemällu ning igal kliendil on oma
privaatne mälusisene salvestus. See erineb Pythoni kliendist viisidel, mida testid esile toovad:

| Käitumine | Python `mcp` 2.3.0 | TypeScripti klient 2.4.0 |
| --- | --- | --- |
| Kursorita loend | Salvestab vahemällu ainult esimese lehe. | Läbib kõik lehed ja salvestab koondtulemuse vahemällu esimese lehe vihjete põhjal. Tühi vahemälu tekitab siin kaks päringut. |
| Kursoriga loend, sealhulgas `""` | Jõuab alati serverisse. `-32602` viga eemaldab vahemälust esimese lehe. | Jõuab alati serverisse. `-32602` viga ei eemalda midagi vahemälust, seega saab labori uuesti käivitada käsuga `cacheMode: 'refresh'` . |
| Privaatne partitsioon | `CacheConfig(partition=...)` | Valik `cachePartition` . |
| Kell | `CacheConfig(clock=...)` | `Date.now`, mida loetakse kliendi loomisel. Testides matkib `Date` seda. |
| Loendi muutmine või ressursi uuendamine `subscriptions/listen` voos | SDK eemaldab kirje vahemälust automaatselt. | SDK eemaldab kirje vahemälust automaatselt. |
| Tulemus, mis saadi päringuga `input_required`või eelnevalt ettevalmistatud korduspäringuga | Ei salvestata kunagi vahemällu. | `readResource()` salvestab automaatselt täidetud vahetuse lõpptulemuse vahemällu ainult URI järgi ning edastab selle hilisema ettevalmistatud korduspäringu korral. |

Spetsifikatsiooni järgi ei tohi vastuseid, mis pärinevad korduspäringust, mis kannab `inputResponses` või
`requestState` **EI TOHI** vahemällu salvestada. Samuti on spetsifikatsioonis öeldud, et kliendid **EI TOHI** edastada
vahemällu salvestatud vastust päringule, mille meetod või parameetrid erinevad selle päringu omadest, mille põhjal vastus saadi. Viimane rida rikub mõlemat reeglit. Seda
tõestab canary-test: ettevalmistatud
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` korduspäring saab vahemällu salvestatud `json` aruande. `csv` Seetõttu määrab labori klient

nii. Seejärel `inputRequired: { autoFulfill: false }`lükkab tagasi
`readResource()` tulemuse, millel on `input_required` , ning
`UNSUPPORTED_RESULT_TYPE`teostab kõik voorud käsuga `readWithInput()` , mis ei loe vastuse vahemälu ega kirjuta sinna. Kui
`client.request()`canary-test hakkab pärast SDK uuendamist läbi kukkuma, vaadake väljalaskemärkmeid, enne kui
selle kaitse eemaldate.
selle kaitse eemaldate.

Spetsifikatsioon käsitleb iga lehte eraldi vahemällu salvestatava vastusena.
Koondtulemus on SDK kujundusvalik; siin on see ohutu, sest
server rakendab kõigile lehtedele sama `cacheScope` nõuet, nagu spetsifikatsioon
ette näeb.

## Kontrollimine

```powershell
npm test
```

Eeldatavad väljundid on `pass 8` ja `fail 0`. Testid käivitavad serveri protsessis, kasutades
Streamable HTTP-d kohandatud `fetch`abil, seega ükski port ei jää kuulama. Need
test-tokenid `Bearer local-alice` ja `Bearer local-bob` asendavad
valideeritud mandaate; need pole päris autentimisandmed.

Harjutuseks pange `cachePartition()` tagastama püsiväärtuse ja käivitage
testid uuesti. Helistajate vahetamise test kukub läbi, sest Bobile edastatakse Alice'i
vahemällu salvestatud profiil:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Taastage räsi, enne kui jätkate.

## Allikate päritolu

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` ja
  `ClientResponseCache` avaldatud `dist` komplektis.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` ja `acceptedContent()`.
- [Vahemällu salvestamise spetsifikatsioon](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  ja [lehekülgede kaupa laadimise spetsifikatsioon](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->