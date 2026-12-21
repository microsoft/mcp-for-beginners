# Vanema kaaslase harjutus Javas

> See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

See on õppetunni vanema kaaslase/ja tänapäevase kaaslase harjutuse Java-versioon. Sa
ühendad ametliku
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
samade külmutatud kaaslastega, mida [Pythoni lahendus](../python/README.md) kasutab,
ja tõestad võrguliikluse põhjal, millist protokolliversiooni kasutati. Käsitletakse ainult põhifunktsioone
Java jaoks laiendusharjutusi pole.

Java SDK 2.2.0-l pole automaatset varuvarianti. Selle tänapäevane klient
(`io.modelcontextprotocol.modern.client`) kasutab ainult versiooni 2026-07-28 ega saada kunagi
sõnumit `initialize`. Selle pärandklient (`io.modelcontextprotocol.client`)
kasutab 2025. aasta versioone ja alustab alati sõnumiga `initialize`. Kumbki neist ei
lülitu teisele. Seega muudab see lahendus versioonilangetuse selgesõnaliseks,
vabatahtlikuks valikuks ning testid näitavad, et klient, mis nõuab versiooni 2026-07-28,
annab vanema kaaslase korral selgelt veast märku, selle asemel et käivitada vaikselt versiooni 2025-11-25.

Loe kõigepealt [õppetund](../../README.md) ja
[Java migreerimisjuhend](../../cards/java.md) läbi. Need selgitavad reegleid, mida see
testikomplekt kontrollib.

## Eeltingimused

- Temurini JDK 25 (kontrollitud versiooniga 25.0.5.1+2) ja Maven 3.9.x (kontrollitud versiooniga
  3.9.11).
- Python 3.10 või uuem `PATH` nagu `python`. Kaaslased kasutavad ainult
  Pythoni standardteeki, seega pole nende jaoks vaja midagi installida. Kui sinu
  interpreteri nimi on teistsugune, määra `PYTHON` keskkonnamuutuja, näiteks
  nii `$env:PYTHON = "python3"`.

Projekt määrab kindlaks versiooni `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 logimise jaoks ja JUnit 6.1.3.

## Testide käivitamine

Sellest kaustast:

```powershell
mvn -B -ntp verify
```

Oodata `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` ja
`BUILD SUCCESS` umbes 20 sekundi jooksul. Iga test käivitab oma kaaslase protsessi
ja peatab selle testi lõppedes. Ühe klassi käivitamiseks lisa
`-Dtest=SilentDowngradeTest`.

Käivitamisel kuvatakse sihilikult ka mõned SDK logiread. Need on ootuspärased:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: pärandkaaslane vastas proovipäringule `{}`.
- `Ignoring a malformed message from the server` ja
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  rämpskaaslane, nagu nägid kõigepealt tänapäevane ja seejärel pärandtransport.
- `Tool call result validation failed`: pärandklient lükkas tagasi
  `--bad-output`.
- `MCP server process failed with code 1`: Windows tagastab selle väljumiskoodi
  kui pärandklient peatab kaaslase.

## Kuidas testikomplekt töötab

Testikomplekt ei sisalda MCP-serverit. Testid käivitavad Pythoni kaaslased
failist `../python` abil `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Kaaslane | Kirjeldus |
| --- | --- |
| `auth_error_peer.py` | Range 2026-07-28 stdio-server. `get_forecast` vajab `WEATHER_TOKEN=let-me-in`või tagastab `-32010`. See vastab `initialize` sõnumiga `-32022`. Koos märgiga on see tänapäevane kaaslane. |
| `legacy_peer.py` | Külmutatud 2025-11-25 stdio-server. `--discover-error` valib vastamisviisi `server/discover`: `-32601`, `-32602`, `-32000`, `{}`või vaikib. |
| `broken_peer.py` | Seisev kaaslane, mis vaikib või saadab rämpsu. |
| `http_peer.py` | Külmutatud 2025-11-25 Streamable HTTP-server, mis vastab `server/discover` koodiga 400, 401 või 403. |
<!-- markdownlint-enable MD013 -->

Klassid failis `src/main/java/com/microsoft/mcp/sample/migration` teevad
labori töö ära:

- `Negotiator` määrab ühenduspoliitika. See saadab tänapäevase kliendi kaudu proovipäringu `server/discover`
  ja määrab vastuse põhjal ajastu. See kasutab pärandklienti varuvariandina ainult siis, kui
  on tõene. `Options.allowLegacy()` ei kasuta kunagi varuvarianti.
  `Options.strict()` ja
- `RecordingTransport` pakivad SDK enda `RecordingLegacyTransport` transpordid ümbrisesse ning salvestavad kõik JSON-RPC sõnumid ühte kohta
  määrab ainult jälje põhjal, millist versiooni kasutati. `WireTrace`.
- `RevisionProof.prove()` annab vea
  `requireModern()` välja, kui jälg ei näita `SilentDowngrade` edukat
  päringut ja kui iga hilisem päring ei sisaldanud `server/discover` väärtust `2026-07-28`
  . Kasuta seda CI-kontrollina. `_meta`ja
- `Exercise.tryTool()` tagastavad `tryResources()` kui kaaslane ei reklaami võimekust või tööriista `Outcome`:
  `unsupported` midagi ei saadeta
  (kui päring saadeti ja ebaõnnestus, või), `failed` sisaldab iga poliitika tulemuse jaoks alamklassi: `ok`.
- `NegotiationException` , ning
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`. Testid kontrollivad tüüpi, mitte ainult `SilentDowngrade`seda, et midagi ebaõnnestus.
  Kuidas võrguliiklus salvestatakse

### Mõlemale SDK-kliendile saab anda transpordi, mille ise koostad. Tänapäevasel

on üks meetod,
`McpClientTransport` , nii et `exchange()`salvestab iga päringu enne selle päristranspordile edastamist ning `RecordingTransport`
salvestab iga tagastuva sõnumi.
teeb sama `RecordingLegacyTransport` pärandkliendi
ja `sendMessage()` meetodite puhul. `connect()` Kõik kliendi saadetud sõnumid läbivad ümbrise, seega on saadetud meetodite loend täielik. Kui test kinnitab, et klient saatis täpselt

meetodid
, ja
`server/discover`, `tools/list`, tõestab see, et ühtegi `tools/call`ei saadetud. Kaaslane ei pea koostööd tegema.
`initialize` Mida iga test tõestab

## Testide nimed on kujul

. Iga klass vastab Pythoni klassile `Class.method`asukohas
mille nimi lõpeb sõnaga [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) mitte
`Tests` . Näiteks `Test`vastab klassile `StdioCompatibilityTest` Test
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Mida see tõestab | Reegel | Tänapäevase kaaslasega suhtleb range klient, kasutades |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | . Klient saadab täpselt `2026-07-28`, seega ei saadeta ühtegi `server/discover`, `tools/list`, `tools/call`, mis vastab `initialize`. `structuredContent` le, ja `outputSchema`õnnestub. `requireModern()` Kahe ajastu klient | PEAKS "**saatma enne mis tahes muud päringut proovipäringu** stdio `server/discover` loendis on ([katse, mis paneb SDK-d kordama](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | ühe korra. Tulemus on tänapäevane, ilma varuvariandita, isegi kui pärandversioon on lubatud. Kasutatakse transporditõmmist. `-32022` Klient `2026-07-28` PEAKS `server/discover` valima loendist vastastikku toetatud versiooni ja päringu uuesti saatma | versioonimine **katse, mille loendis on ainult** annab vea `supported` , isegi kui pärandversioon on lubatud. Kasutatakse tõmmist. ([Versioonimine: „või kuvama kasutajale vea, kui ühilduvat versiooni pole”; stdio: „Ära](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | mine `-32022` üle versioonile `2099-01-01` ja `NoMutualVersion`anna viga | . Kasutatakse tõmmist. **„tuvastatud tänapäevane JSON-RPC viga ... viitab tänapäevasele serverile”** versioonimine `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` , ning `-32021` kõik langevad tagasi versioonile `ModernPeer`juhul, kui pärandversioon on lubatud. Jälg on | , ja ([lükkab selle tagasi kui](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`„Varuvariandi kasutamine `{}` EI TOHI `initialize` sõltuda ühest kindlast veakoodist” `2025-11-25` stdio `server/discover`, `initialize`, `notifications/initialized`, `tools/list`Kui 1-sekundilise proovipäringu ajalõpu jooksul vastust ei saabu, kasutatakse lubatud juhul varuvarianti. Range klient annab vea `requireModern()` „serveri `legacy`. | avastuspäringule ei vastatud 1 sekundi jooksul” **asemel.** „ei vasta mõistliku aja jooksul: server on pärandversioon” (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Vaikiv või rämpsu saatev kaaslane annab vea `DowngradeRefused` (7 sekundi jooksul, isegi pärast varuvariandi kasutamist. Jälg jääb/Hea tava: piira iga ootamist) Range klient, kui kaaslaseks on | ja (annab vea) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | teatega „serveri avastuspäring `PeerUnavailable` ebaõnnestus koodiga -32601 `unproven`. | Meetodit ei leitud |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | . Kaaslane võib olla 2025-11-25 server, kuid see klient nõuab versiooni 2026-07-28 ega kasuta varuvariandina initialize'i.” Saadeti ainult `legacy_peer` (`-32601` . `-32000`) Tänapäevane klient pärandserveriga: „stdio korral `DowngradeRefused` PEAKSID/saatma esmalt deterministlikult ebaõnnestuva päringu; seejärel kuvab klient kasutajale juhiseid sisaldava vea” (versioonimine)Paljas tänapäevane klient, ilma proovipäringuta, saadab `server/discover` päringule | . Kaaslane töötleb seda 2025. aasta reeglite järgi ja SDK tagastab ilma veata prognoosi. Ainult **annab märku: „jälg näitab tõendamata tulemust: päringutele vastati, kuid käepigistus ega avastamine ei õnnestunud”.** „Proovipäringu tegemine on endiselt `server/discover` SOOVITATAV ([mõned pärandserverid ... töötleksid ajastule mitmetähenduslikku meetodit](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | näiteks `tools/call` pärandsemantika järgi” `legacy_peer`stdio `requireModern()` SDK pärandklient saadab | ja **ning saab vastuseks**: . 2025. aasta tulemuse saad ainult siis, kui valid selle paketi. (lükkab jälje endiselt tagasi kui `tools/call`) Hea tava: muuda versioonilangetus selgesõnaliseks valikuks (Jälg, kus nii) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | kui ka `initialize` õnnestusid, tõestab `notifications/initialized` , ja `2025-11-25`lükkab selle tagasi. `requireModern()` Hea tava: labori jäljekontroll `legacy`. | proovipäringu puhul |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | annab vea `server/discover` , isegi kui pärandversioon on lubatud. `initialize` Labori teadlik kõrvalekalle spetsifikatsiooni sõnastusest; vt `conflict`Otsustamine, millal varuvarianti kasutada `requireModern()` Ilma märgita jääb ajastu tänapäevaseks ja | on |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` veateatega „JSON-RPC viga -32010: Luba keelatud: määra (`--guard-discover`) läbib endiselt testi. `PermissionDenied`Hea tava: paranda mandaadid, ära kunagi kasuta varuvariandina vanemat versiooni | Proovipäringu korral annavad HTTP 401 ja 403 vea [, ja saadeti ainult](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | . SDK `get_forecast` säilitab `failed` väljakutse WEATHER_TOKEN". `requireModern()` või | Hea tava: 401 ja 403 tulenevad |
| `PermissionTest.http401And403NeverTriggerDowngrade` | autoriseerimisest `PermissionDenied`, mitte versioonimisest `server/discover` . `McpHttpStatusException` päring `WWW-Authenticate` tuvastab (`resource_metadata=` tänapäevase serveri `insufficient_scope`). | Volitamine [mitte versioonimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Tühi 400-vastus paneb range kliendi erindi viskama `DowngradeRefused`. Pärandprotokolli lubamisel kasutab pärand-HTTP-klient samal URL-il varuvariandina ning `get_forecast` töötab täiesti ilma mandaatideta. Seetõttu on varuvariant vaikimisi välja lülitatud. | "Kui `400 Bad Request`, peab klient **PEAKS** enne varuvariandile üleminekut vastuse sisu kontrollima"; "Kui sisu on tühi või ei ole tuvastatud moodne JSON-RPC viga, kasuta varuvariandina `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Kehtiv `structuredContent` on `ok` mõlemal ajastul. | "Serverid **PEAVAD** andma struktureeritud tulemusi, mis vastavad sellele skeemile" ([tööriistad](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Kui `--bad-output`moodne klient tagastab vigase sisu seda kontrollimata, siis `Exercise` valideerib selle ja annab teada `failed` ("Invalid structured content: ..."). Pärandklient lükkab selle ise tagasi ("Tool call result validation failed"). Vigane sisu on juhtmel, seega tööriista siiski käivitati. | "Kliendid **PEAKSID** struktureeritud tulemusi selle skeemi alusel valideerima" (tööriistad) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | Mõlemal ajastul `resources` ja `get_alerts` tööriist `unsupported`Pärast ühenduse loomist saadetakse ainsa päringuna `tools/list`; välja ei saadeta ei `resources/list` ega `tools/call` . | Praktikas tuleb toetamata ja ebaõnnestunud juhtumeid erinevalt lahendada; vaata [Toetamata ei tähenda ebaõnnestunud](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Java jäljevalvur annab transkriptide puhul Pythoniga sama tulemuse, nagu on näha `../python/traces`: `before` on `legacy` aadressil `2025-11-25`, `after` läbib `requireModern()` ilma `initialize`, ja `fallback` on `legacy` pärast `-32601` proovivastust. | Praktikas kontrolli kõiki keeli ühe transkripti põhjal |
<!-- markdownlint-enable MD013 -->

## SDK täheldatud käitumine

Need tulemused pärinevad 2026-12-05 tehtud katsetest Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 ja Python 3.13.14-ga Windowsis.

- **Automaatset varuvariandile üleminekut pole.** Moodne klient ei saada kunagi `initialize`ja
  selle versioonide loendit muuta ei saa: `protocolVersions()` koostajameetod
  on paketisisene (`McpClient.java` L165), ja loendi vaikeväärtus on
  `[2026-07-28]` (L91). Pärandklient saadab alati `initialize`. Mõlema ajastu toetamiseks valib sinu kood kliendi, nagu seda teeb ka
  mõlema ajastu toetamiseks valib sinu kood kliendi, nagu seda teeb ka `Negotiator` samuti.
- **Automaatset proovipäringut pole.** Moodne klient kutsub `server/discover` ainult siis, kui
  sina kutsud `discover()`. Ilma selleta võib päring vanale partnerile edukalt õnnestuda
  vaikselt, nagu näitab `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` näide.
- **Puuduv `resultType` loetakse `complete`.** 2025. aasta vastuses puudub
  `resultType`, kuid moodne klient aktsepteerib selle. Sama lünka kirjeldab
  [õppetunni 18 Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  .
- **Vastus `{}` dekodeeritakse kui `DiscoverResult`.** SDK täidab vaikeväärtused
  ja logib hoiatuse. `Negotiator` kontrollib töötlemata vastusest
  `supportedVersions`, seega `{}` loetakse pärandprotokolliks.
- **Moodne klient ei kontrolli `outputSchema`.** `Exercise` valideerib
  `structuredContent` SDK enda `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Pärandklient kontrollib `outputSchema`** kui selle sisse lülitad
  `enableCallToolSchemaCaching(true)`. Seejärel viskab see erindi
  `IllegalArgumentException` ("Tool call result validation failed"). Kui
  vahemällu salvestamine on sisse lülitatud, saadab see ka `tools/list` sees `initialize()`, mistõttu
  varuvariandi jälg lõpeb `tools/list`.
- **`-32022` proovitakse uuesti üks kord** kliendi versioonidest esimesega, mida
  vea `supported` loend sisaldab. Vastasel juhul viskab klient erindi
  `McpException`. `-32021` saabub kujul `McpMissingClientCapabilityException`,
  alamklassist `McpException`.
- **HTTP-tõrked säilitavad oma üksikasjad.** `McpHttpStatusException` sisaldab
  `statusCode()`, `headers()`, ja `body()`, nii et saad lugeda
  `WWW-Authenticate` väljakutset ja alustada autentimisvoogu.
- **Moodne stdio-transport jätab vahele read, mis pole JSON-RPC**, seega näib
  vigane partner vaikiva partnerina: proovipäring lõpeb
  `McpTimeoutException`.
- **Stdio-varuvariant käivitab partneri uuesti.** Need kaks klienti ei jaga sama
  transporti, seega käivitab pärandklient uue protsessi. HTTP korral
  kasutab see URL-i uuesti.

## Eeldatavalt toetamata funktsioonid

Need on funktsioonid, mida Java SDK 2.2.0 ei paku. Testides käsitletakse neid
oodatuna, mitte tõrgetena:

- **Automaatne kahte ajastut toetav režiim.** Pythoni `mode="auto"` ja TypeScripti
  `versionNegotiation: { mode: 'auto' }` vastetel pole Java-s vastet; tõendid leiad
  jaotisest [SDK täheldatud käitumine](#observed-sdk-behavior). Seega
  Pythoni `test_sdk_auto_mode_downgrades_on_a_bare_401` vastel puudub Java
  vaste: automaatset režiimi, mis läheks üle varasemale protokollile, pole.
- **Protokolliversiooni valimine moodsas kliendis.**
- **Väljundskeemi valideerimine moodsas kliendis.** `Exercise` teeb seda.
- **Puuduva välja tagasilükkamine `resultType`.** Dekodeeritud tulemusest ei selgu,
  kas väli puudus, seega on jäljevalvur ainus kontroll.
- **Laiendused, sealhulgas Tasks.** Vaata
  [kaarti](../../cards/java.md#tier-and-extensions).

## Ametlik SDK, mitte LangChain4j

See testikomplekt kasutab `io.modelcontextprotocol.sdk:mcp`, ametlikku Java SDK-d, mis on
SDK-de loendis [SDK-de loend](https://modelcontextprotocol.io/docs/sdk). LangChain4j ei ole
ametlik MCP SDK ja LangChain4j näide ei tõenda 2026-07-28 vastavust.
Spring AI 2.1.0 põhineb ametlikul SDK-l, kuid kasutab pärandprotokolli,
kui sa just ei määra `protocol: MODERN`; vaata
[kaarti](../../cards/java.md#choose-the-library).

## KINNITAMATA

- **Näidisprojekti CI.** Kaust on registreeritud `.github/samples.json`ja
  `python .github/scripts/samples_ci.py --run` läbis kohapeal (19 testi).
  Seda pole veel GitHub Actionsis käivitatud. Maveni töövoog vajab jooksutajas Pythoni installi, et partnerid käivitada.
  Partnerite käivitamiseks pole seda GitHub Actionsis veel käivitatud. Maveni töövoog vajab jooksutajas Pythoni installi.
- **macOS ja Linux.** Käivitati ainult Windowsis. Partnerid ja ajalõpud ei
  sõltu operatsioonisüsteemist, kuid logiread võivad erineda.
- **Spring AI `protocol: MODERN`.** Testikomplekt kasutab SDK-d otse.
- **`-32022`, `-32020`ja `-32021` päris partnerilt.** Ükski külmutatud partner ei saada
  neid, seega kasutavad need testid transpordi asendust.
- **HTTP 5xx, 405, 3xx ja HTTP ajalõpud.** `Negotiator` käsitleb neid kui
  katkestust (`PeerUnavailable`), kuid ükski külmutatud partner neid ei saada, seega ükski test ei
  kata neid.
- **Vigane rida jäljes.** Moodne stdio-transport jätab selle vahele
  enne, kui `RecordingTransport` seda näeb, seega ei saa jälg seda näidata.
- **`modern_peer.py`.** Selleks on vaja Pythoni SDK-d. See testikomplekt kasutab
  standardteegi `auth_error_peer.py` tokeniga moodsa partnerina, seega
  ei pea Pythoni jaoks midagi installima.
- **Pythoni muud kontrollid.** `RegistrationTests` kontrollib Pythoni serveri
  `x-mcp-header` registreerimist ja
  `test_fresh_captures_match_the_committed_traces` salvestab transkriptid uuesti
  Pythoni SDK-ga. See testikomplekt hõlmab ainult klienti ega sisalda kumbagi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->