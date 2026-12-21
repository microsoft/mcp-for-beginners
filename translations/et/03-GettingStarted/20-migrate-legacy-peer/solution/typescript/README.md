# Vana partneri harjutus TypeScriptis

> See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

See on õppetunni vana partneri/ja kaasaegse partneri harjutuse TypeScripti versioon.
Ühendad ametliku TypeScripti kliendi samade fikseeritud partneritega, mida
[Pythoni lahendus](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) kasutab, ja tõendad juhtmest lähtudes, milline protokolli
versioon käivitati. Testid näitavad, millal SDK 2.4.0 kasutab varuvariandina versiooni 2025-11-25, millal
see keeldub ja kuidas vaikne versioonilangetus läbi kukkuma panna.

Loe kõigepealt [õppetund](../../README.md) ja
[TypeScripti migratsioonikaart](../../cards/typescript.md) . Need selgitavad
reegleid, mida see testikomplekt kontrollib.

## Vajalikud eeldused

- Node.js 26.14.0.
- Python 3.10 või uuem sinu `PATH` väärtusena `python`. Partnerid kasutavad ainult
  Pythoni standardteeki, nii et nende jaoks pole vaja midagi installida. Kui sinu
  interpreteri nimi on `python3`, määra `PYTHON=python3` enne testide käivitamist
  .

Klient on `@modelcontextprotocol/client` fikseeritud versioonile 2.4.0. TypeScript on
fikseeritud versioonile 6.0.3 ja `@types/node` versioonile 26.0.0. Ülekirjutus `cross-spawn` fikseerib
ülesvoolu versiooni 7.1.1 väljalaskekinnituse `f408280b07671b1c24d22c7282259016da80403a`,
järgi sama hoidla tava, mida kasutab [olekuta tuuma lahendus](../../../17-stateless-core/solution/typescript/README.md)
. npm kontrollib lukufaili arhiivi terviklust.

## Testide käivitamine

Käivita selles kaustas:

```powershell
npm ci
npm run build
npm test
```

Oota tulemuseks `tests 30`, `pass 30` ja `fail 0` vähem kui 15 sekundiga. Iga test
käivitab oma partneriprotsessi ja peatab selle testi lõppedes.

## Testikomplekti tööpõhimõte

Testid ei sisalda MCP-serverit. Need käivitavad Pythoni partnerid failist
`../python` koos `python <peer>.py`:

| Partner | Kirjeldus |
| --- | --- |
| `auth_error_peer.py` | Range 2026-07-28 stdio-server. `get_forecast` vajab `WEATHER_TOKEN=let-me-in`või tagastab `-32010`. See vastab `initialize` abil `-32022`. |
| `legacy_peer.py` | Fikseeritud 2025-11-25 stdio-server. `--discover-error` valib vastamise viisi `server/discover`. |
| `broken_peer.py` | Surnud partner, mis vaikib või väljastab rämpsu. |
| `http_peer.py` | Fikseeritud 2025-11-25 Streamable HTTP-server, mis vastab `server/discover` olekukoodiga 400, 401 või 403. |

Failis `src` olevad abifunktsioonid teevad laboritöö ära:

- `trace.ts` salvestab kõik JSON-RPC-sõnumid stdio kaudu (`recordTransport`) või
  HTTP kaudu (`recordingFetch`). `proveRevision()` määrab ainult jälje põhjal
  milline versioon käivitati. `requireModern()` annab vea `SilentDowngradeError` kui
  jälg ei näita edukat `server/discover` ja kõik järgnevad päringud pole
  kaasa toonud `2026-07-28` väärtust `_meta`. Kasuta seda CI-kontrollina.
- `peers.ts` käivitab partnerid. `InPlaceStdioClientTransport` on tühi
  alamklass `StdioClientTransport`. SDK 2.4.0 käivitab stdio-sondi baasklassi puhul ainult
  lühiajalises kõrvalprotsessis, nii et alamklass hoiab
  sondi seansiprotsessis, kus jälg saab seda näha.
- `outcomes.ts` annab teada `unsupported` kui partner ei reklaami
  võimekust ega loetle tööriista, päringut saatmata. See annab teada
  `failed` kui päring saadeti ja ebaõnnestus.
- `policy.ts` sisaldab labori õiguste reeglit, mida kirjeldatakse jaotises
  [SDK täheldatud käitumine](#observed-sdk-behavior).

## Mida iga test tõestab

Testide nimed on esitatud kujul `suite > test`.

| Test | Mida see tõestab | Reegel |
| --- | --- | --- |
| 2026-07-28 partner automaatrežiimis > avastab versiooni 2026-07-28, ei saada kunagi initialize-päringut ja saab skeemile vastava struktureeritud sisu | `mode: 'auto'` annab `getProtocolEra() === 'modern'` ja `2026-07-28`. Jälg on `server/discover`, `tools/list`, `tools/call`, iga päring kannab väärtust `2026-07-28` ning `_meta`läbib `requireModern()` . | stdio: kahe ajastu klient "**PEAKS** sondima käsuga `server/discover` enne mis tahes muu päringu saatmist" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| 2026-07-28 partner automaatrežiimis > sondib baasklassi StdioClientTransportiga kõrvalprotsessis, nii et seansi jälg ei saa versiooni tõendada | Baasklassi `StdioClientTransport`korral algab seansi jälg väärtusest `tools/list`, nii et `proveRevision()` annab teada `unproven` ja `requireModern()` annab vea, kuigi `getProtocolEra()` annab teada `modern`. | Praktika: tõenda versioon salvestatud juhtmejälje põhjal |
| 2025-11-25 partner automaatrežiimis > kasutab varuvariandina initialize-päringut, kui serveri/discover tagastab meetodit ei leitud, vigased parameetrid, teostuse määratud või tühja tulemuse (4 testis) | `-32601`, `-32602`, `-32000` ja tühi tulemus viivad kõik tagasi versioonile `initialize` asukohas `2025-11-25`. Kutse töötab siiski ja `requireModern()` annab vea. | stdio: „Varuvariant **EI TOHI** sõltuda ühest konkreetsest veakoodist“ |
| 2025-11-25 partner automaatrežiimis > näitab initialize-päringut, kuid mitte sondi, kui baasklassi StdioClientTransport sondib kõrvalprotsessis | Kõrvalprotsessi sondi korral näitab seansi jälg `initialize` ja `notifications/initialized` ning mitte ühtegi `server/discover`. | Praktika, nagu eespool |
| vaikne versioonilangetus põhjustab tõrke > fikseeritud versiooni režiim keeldub 2025-11-25 partnerist enne initialize-päringut | `{ pin: '2026-07-28' }` keeldub veaga `SdkError` koodiga `EraNegotiationFailed`. Välja saadeti ainult `server/discover` päring. | [Versioonimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix), kaasaegne klient pärandserveri vastu: „stdio korral **PEAKSID** saatma `server/discover` esimesena, et tõrge oleks deterministlik“ |
| vaikne versioonilangetus põhjustab tõrke > kõrvalprotsessi sondiga fikseeritud versiooni režiim ei käivita kunagi seansi enda protsessi | Kõrvalprotsessi sondi puhul ebaõnnestub fikseeritud versiooni režiim enne, kui seansiprotsess midagi saadab. | Versioonimine, nagu eespool |
| vaikne versioonilangetus põhjustab tõrke > vaikerežiim kasutab versiooni 2025-11-25 ilma sondita ja jäljekontroll tuvastab selle | Vaikerežiim (`'legacy'`) saadab `initialize` esimesena, loob ühenduse versioonil `2025-11-25`ja kutse töötab. Ainult `requireModern()` paneb seda tähele. | Praktika: labori jäljekontroll |
| vaikne versioonilangetus põhjustab tõrke > vaikerežiim annab tõrke, kui partner toetab ainult versiooni 2026-07-28 | Range partner keeldub `initialize` koodiga `UnsupportedProtocolVersionError` (`-32022`) ja `supported: ['2026-07-28']`, seega `connect()` keeldub. | [Versioonimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): pärandklient ebaõnnestub kaasaegse serveri vastu ja veakood sõltub teostusest. Ainult kaasaegseid versioone toetav server "**PEAKS** nimetama mis tahes tagastatavas veas toetatavad protokolliversioonid `initialize` päring“ |
| partner, mis sondile ei vasta > loetakse stdio puhul automaatrežiimis pärandpartneriks pärast 500 ms sondi ajalõppu | Kui vastust ei tule aja jooksul `probe.timeoutMs` kasutab varuvariandina `initialize`. | stdio: „ei vasta mõistliku ajalõpu jooksul: server on pärandserver“ |
| partner, mis sondile ei vasta > annab fikseeritud versiooni režiimis tõrke, mitte ei kasuta varuvarianti | Sama vaikus põhjustab keeldumise veaga `EraNegotiationFailed` fikseeritud versiooni režiimis. | Versioonimine, nagu eespool: tõrge deterministlikult |
| partner, mis sondile ei vasta > annab surnud partneri korral ajalimiidi sees tõrke (vaikib või väljastab rämpsu) | Surnud partner põhjustab keeldumise veaga `SdkError` koodiga `RequestTimeout` sondi- ja päringuajalõpu jooksul. Jälg jääb `unproven`. | Praktika: piira iga ootuse kestust |
| autentimine ei vali Streamable HTTP kaudu versiooni > sondile saadud 401 põhjustab ühenduse loomise tõrke() ega saada kunagi initialize-päringut | 401 põhjustab keeldumise veaga `SdkHttpError` koodiga `ClientHttpAuthentication`, olekukood 401. Ainus HTTP-vahetus on sond. | Praktika: 401 ja 403 tulenevad [autoriseerimisest](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), mitte versioonimisest |
| autentimine ei vali Streamable HTTP kaudu versiooni > sondile saadud 403 koos väärtusega insufficient_scope tõlgendatakse veana InsufficientScopeError ja initialize-päringut ei saadeta | 403 koos väärtusega `WWW-Authenticate: Bearer error="insufficient_scope"` põhjustab keeldumise veaga `InsufficientScopeError`, mis ei ole `SdkError`. Ei `initialize`. | Sama mis eespool |
| autentimine ei vali Streamable HTTP kaudu versiooni > sondile saadud paljas 403 põhjustab keeldumise veaga ClientHttpForbidden | 403 ilma selle päiseta põhjustab keeldumise veaga `SdkHttpError` koodiga `ClientHttpForbidden`. Test vastab sondile kohaliku `fetch` asendusteenuse abil. | Sama mis eespool |
| tõrge ei ole Streamable HTTP kaudu tõend versiooni kohta > sondile saadud 500 põhjustab keeldumise veaga EraNegotiationFailed | 500 põhjustab keeldumise veaga `SdkHttpError` koodiga `EraNegotiationFailed`, olekukood 500. Kasutab asendusteenust. | Praktika: katkestus ei tõenda versiooni |
| tõrge ei ole Streamable HTTP kaudu tõend versiooni kohta > sondi ajalõpu jooksul vastuse puudumine põhjustab keeldumise veaga RequestTimeout | Hangunud sond põhjustab keeldumise veaga `SdkError` koodiga `RequestTimeout` HTTP kaudu. Varuvarianti ei kasutata. Kasutab asendusteenust. | Sama mis eespool |
| sondile saadud tühi 400 > kasutab automaatrežiimis varuvariandina versiooni 2025-11-25 | Tühi 400 kasutab varuvariandina versiooni `initialize`, seejärel `tools/list` ja `tools/call` töötavad. | Streamable HTTP: 400 korral klient "**PEAKS** vastuse sisu kontrollima“; tühi sisu tähendab „kasuta varuvariandina versiooni `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| sondile saadud tühi 400 > annab fikseeritud versiooni režiimis tõrke, selle asemel et kasutada varuvarianti | Sama 400 põhjustab keeldumise veaga `EraNegotiationFailed` fikseeritud versiooni režiimis. | Sama mis eespool |
| toetamata ei tähenda ebaõnnestunud > annab puuduva võimekuse ja puuduva tööriista kohta teate „toetamata“, neid saatmata | `resources` ja `get_alerts` on `unsupported`. Kumbagi neist `resources/list` ega `tools/call` ei saadeta. | Praktika: toetamata ja ebaõnnestunud vajavad erinevaid lahendusi |
| õiguste tõrge tähendab ebaõnnestumist, mitte versioonilangetust > keelatud tööriista/kutse ebaõnnestub ja seanss jääb versioonile 2026-07-28 | `-32010` väärtusel `tools/call` on `failed`, versioon jääb väärtusele `modern`ja ühtegi `initialize` ei saadeta. Loaga õnnestub kutse `ok`. | Praktika: paranda mandaadid, ära kunagi langeta versiooni |
| õiguste tõrge tähendab ebaõnnestumist, mitte versioonilangetust > SDK 2.4.0 automaatrežiim käsitleb keelatud stdio-sondi pärandina ja saadab initialize-päringu | Kui kasutusel on `--guard-discover`, saab sond vastuseks `-32010`ja `'auto'` saadab sellest hoolimata `initialize` . Salvestab SDK käitumise. | stdio, sõnasõnaliselt: „mis tahes muu tõrge ... server on pärandserver“ |
| õiguste tõrge tähendab ebaõnnestumist, mitte versioonilangetust > labori kaitse peatab keelatud stdio-sondi enne initialize-päringut | `refusePermissionFallback()` keeldub `connect()` veaga `PermissionDeniedError` enne, kui `initialize` saadetakse. | Praktika: labori tahtlik kõrvalekalle sõnastusest |
| õiguste tõrge tähendab ebaõnnestumist, mitte versioonilangetust > ka fikseeritud versiooni režiim peatab keelatud stdio-sondi enne initialize-päringut | Fikseeritud versiooni režiim keeldub veaga `EraNegotiationFailed`, ning välja saadeti ainult `server/discover` päring. | Versioonimine, nagu eespool: tõrge deterministlikult |
| väljundskeemi rikkuv struktureeritud sisu > lükatakse kliendi poolt tagasi ja märgitakse nurjunuks (uus, pärand) | Kui `--bad-output`, `callTool()` annab vea `ProtocolError` `-32602` "Structured content does not match the tool's output schema", mõlemal ajastul. Vigane sisu on juhtmel, seega tööriist käivitati. | [Tööriistad](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): Serverid **PEAVAD** esitama sellele skeemile vastavaid struktureeritud tulemusi" ja "kliendid **PEAKSID** valideerima struktureeritud tulemusi selle skeemi alusel" |
| väljundskeemi rikkuvat struktureeritud sisu > ei kontrolli SDK 2.4.0, kui callTool() käivitatakse enne listTools() | Ilma varasema `listTools()`, `callTool()` tagastab vigase sisu ilma veata. SDK käitumise salvestab. | Sama mis eespool |

## Täheldatud SDK käitumine

Need tulemused pärinevad 2026-12-05 testkäivitustest SDK 2.4.0 ja Node.js 26.14.0-ga
ning Python 3.13.14-ga Windowsis.

- **stdio-sond töötab kõrvalprotsessis.** Baasklass
  `StdioClientTransport` sondib lühiajalises teises protsessis, nii et sinu
  seansi jäljes ei kuvata `server/discover`. Kasuta alamklassi, näiteks
  `InPlaceStdioClientTransport`, kui vajad sondi samas jäljes.
- **HTTP autentimine ei vali kunagi ajastut.** 401 annab
  `SdkHttpError(ClientHttpAuthentication)` ja paljas 403 annab
  `SdkHttpError(ClientHttpForbidden)`. 403 koos
  `error="insufficient_scope"` annab `InsufficientScopeError` selle asemel: transpordi
  scope'i õiguste laiendamise tee annab selle vea, kui sa pole seadistanud
  OAuthi pakkujat, ja viga jõuab `connect()` muutumatult kohale. Püüa mõlemad kinni, kui
  käsitled 403 vastuseid. Python SDK 2.3.0 kasutab palja 401 korral varuvarianti; TypeScript SDK
  2.4.0 seda ei tee.
- **Õiguste tõrge stdio-sondil valib ajastu.** `'auto'`
  käsitleb `-32010` nagu iga muud tuvastamata viga ja saadab `initialize`.
  See järgib stdio reegli sõnastust, kuid varjab tegelikku probleemi.
  Kasuta fikseerimisrežiimi või kaitset nagu `refusePermissionFallback()`.
- **Väljundi valideerimiseks peab vahemälu olema eelnevalt täidetud.** `callTool()` kontrollib
  `structuredContent` vastu `outputSchema` varasema päringuga vahemällu salvestatud
  `listTools()`, mõlemal ajastul. Ilma selle kutseta see ei valideeri. Seetõttu
  et `tryTool()` loetleb esmalt tööriistad.
- **Surnud stdio-partner jõuab `initialize`.** Vaikus stdio-sondil
  tähendab pärandajastut, seega `'auto'` saadab `initialize` ja aegub seejärel veaga
  `RequestTimeout`. Anna `{ timeout }` ette `connect()` selle ooteaja piiramiseks.

## Käsitlemata

**KINNITAMATA:**

- **Linux ja macOS.** Testikomplekt käivitati ainult Windowsis. Näidis-CI käivitab selle
  Linuxis, kuid ükski CI käivitus pole seda veel teinud.
- **Parandav `-32022` korduskatse.** Pythoni testikomplekt kontrollib, et klient
  proovib pärast `-32022`korra uuesti vastastikku toetatud versiooniga. See port seda ei tee, sest
  selleks oleks vaja klienti, mis pakub kõigepealt tundmatut versiooni. SDK
  `supportedProtocolVersions` valik võib seda võimaldada, kuid seda ei proovitud.
- **`-32020` ja `-32021` sondi puhul.** Ükski fikseeritud partner neid ei saada, seega SDK
  käsitlemist ei testitud.
- **Avalik `npm ci`.** Lukufail talletab sisemise npm-puhverserveri, mida kasutavad
  teised sissekantuist lukufailid. `npm ci` avalikust registrist pärinevat ei
  käitatud.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->