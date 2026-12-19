# Régi partneres gyakorlat TypeScriptben

> Ez a lecke a következőt célozza: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ez a lecke TypeScript-változata a lecke régi partneres/modern partneres gyakorlatának.
A hivatalos TypeScript-klienst ugyanazokhoz a befagyasztott partnerekhez csatlakoztatod, amelyeket a
[Python-megoldás](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) használ, majd a vezetéken keresztül bizonyítod, melyik protokoll
revízió futott. A tesztek megmutatják, hol vált vissza az SDK 2.4.0 a 2025-11-25-re, hol
utasítja el, és hogyan teheted sikertelenné a csendes visszaminősítést.

Először olvasd el a [leckét](../../README.md) és a
[TypeScript-migrációs kártyát](../../cards/typescript.md) . Ezek ismertetik azokat a
szabályokat, amelyeket ez a tesztkészlet ellenőriz.

## Amire szükséged lesz

- Node.js 26.14.0.
- Python 3.10 vagy újabb a `PATH` útvonalon `python`néven. A partnerek csak a
  Python szabványos könyvtárát használják, ezért nem kell semmit telepítened hozzájuk. Ha az
  értelmeződ neve `python3`, állítsd be a `PYTHON=python3` értéket a
  tesztek futtatása előtt.

A kliens verziója `@modelcontextprotocol/client` 2.4.0-ra van rögzítve. A TypeScript
6.0.3-ra, a `@types/node` pedig 26.0.0-ra van rögzítve. Az `cross-spawn` felülbírálás rögzíti
a 7.1.1-es upstream kiadás commitját `f408280b07671b1c24d22c7282259016da80403a`,
ugyanazt a tárházkonvenciót követve, amelyet a [állapot nélküli magmegoldás](../../../17-stateless-core/solution/typescript/README.md)
is használ. Az npm ellenőrzi a lockfile archívumának integritását.

## A tesztek futtatása

Ebből a mappából:

```powershell
npm ci
npm run build
npm test
```

Várhatóan `tests 30`, `pass 30` és `fail 0` kevesebb mint 15 másodperc alatt. Minden teszt
elindítja a saját partnerfolyamatát, majd a teszt végén leállítja.

## A tesztkészlet működése

A tesztek nem tartalmaznak MCP-szervert. A Python-partnereket innen indítják el:
`../python` a `python <peer>.py`:

| Partner | Leírás |
| --- | --- |
| `auth_error_peer.py` | Szigorú 2026-07-28-as stdio-szerver. `get_forecast` megköveteli `WEATHER_TOKEN=let-me-in`, különben ezt adja vissza: `-32010`. A választ `initialize` a `-32022`. |
| `legacy_peer.py` | Befagyasztott 2025-11-25-ös stdio-szerver. `--discover-error` határozza meg, hogyan válaszol `server/discover`. |
| `broken_peer.py` | Egy halott partner, amely néma marad vagy értelmetlen adatot ír ki. |
| `http_peer.py` | Befagyasztott 2025-11-25-ös Streamable HTTP-szerver, amely 400-as, 401-es vagy 403-as kóddal válaszol. `server/discover` 400-as, 401-es vagy 403-as kóddal |

A `src` segédfüggvények végzik a laborfeladatot:

- `trace.ts` rögzíti az összes JSON-RPC-üzenetet stdio-n (`recordTransport`) vagy
  HTTP-n (`recordingFetch`). `proveRevision()` kizárólag a nyomkövetésből állapítja meg,
  melyik verzió futott. `requireModern()` hibát dob `SilentDowngradeError` kivéve, ha
  a nyomkövetés sikeres `server/discover` eredményt mutat, és minden későbbi kérés
  tartalmazza a `2026-07-28` mezőt `_meta`. Használd CI-ellenőrzésként.
- `peers.ts` elindítja a partnereket. `InPlaceStdioClientTransport` üres
  a `StdioClientTransport`alosztálya. Az SDK 2.4.0 csak az alaposztály esetén futtatja az stdio-próbát egy
  rövid életű, különálló folyamatban, ezért az alosztály a munkamenet saját folyamatában tartja
  a próbát, ahol a nyomkövetés észlelheti.
- `outcomes.ts` jelzi `unsupported` ha a partner nem hirdet meg egy
  képességet, vagy nem sorol fel egy eszközt, kérés elküldése nélkül. Azt is jelzi,
  `failed` ha egy kérés kiment, és hibát okozott.
- `policy.ts` tartalmazza a labor jogosultsági szabályát, amelyet itt ismertetünk:
  [A megfigyelt SDK-viselkedés](#observed-sdk-behavior).

## Mit bizonyítanak az egyes tesztek

A tesztek neve ilyen formában szerepel: `suite > test`.

| Teszt | Mit bizonyít | Szabály |
| --- | --- | --- |
| egy 2026-07-28-as partner automatikus módban > felismeri a 2026-07-28-as verziót, soha nem küld initialize kérést, és sémának megfelelő strukturált tartalmat kap | `mode: 'auto'` megadja a `getProtocolEra() === 'modern'` és a `2026-07-28`értékét. A nyomkövetés `server/discover`, `tools/list`, `tools/call`minden kérés tartalmazza a `2026-07-28` mezőt `_meta`, és a `requireModern()` sikeres. | stdio: egy két korszakot támogató kliens "**KELL** előbb a `server/discover` próbát lefuttatnia, mielőtt bármilyen más kérést küldene ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| egy 2026-07-28-as partner automatikus módban > az alaposztályú StdioClientTransport segítségével egy különálló folyamatban futtatja a próbát, ezért a munkamenet nyomkövetése nem bizonyíthatja, melyik korszakot használja | Az alaposztályú `StdioClientTransport`esetén a munkamenet nyomkövetése a `tools/list`értéknél kezdődik, így a `proveRevision()` ezt jelzi, `unproven` majd `requireModern()` hibát dob, noha a `getProtocolEra()` ezt jelzi `modern`. | Gyakorlat: bizonyítsd a verziót egy rögzített vezetéki nyomkövetésből |
| egy 2025-11-25-ös partner automatikus módban > az initialize hívásra vált vissza, ha a szerver/felderítése method-not-found, invalid-params, implementációfüggő vagy üres eredményt ad (4 tesztben) | `-32601`, `-32602`, `-32000` és üres eredmény esetén is visszavált erre: `initialize` az `2025-11-25`értéknél. A hívás ettől még működik, a `requireModern()` pedig hibát dob. | stdio: „A visszaváltást **NEM SZABAD** egyetlen konkrét hibakódhoz kötni” |
| egy 2025-11-25-ös partner automatikus módban > initialize-t mutat, de a próbát nem, ha az alaposztályú StdioClientTransport különálló folyamatban futtatja a próbát | A különálló próbával a munkamenet nyomkövetése ezt mutatja: `initialize` és `notifications/initialized` , valamint azt, hogy nincs `server/discover`. | Gyakorlat, mint fent |
| a csendes visszaminősítés sikertelen > a rögzített mód elutasítja a 2025-11-25-ös partnert az initialize előtt | `{ pin: '2026-07-28' }` elutasítja ezzel: `SdkError` kód `EraNegotiationFailed`. Csak a `server/discover` ment ki. | [Verziókezelés](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix), modern kliens régi szerverrel: „stdio esetén az ügyfeleknek **KELL** először ezt küldeniük: `server/discover` így a hiba determinisztikusan előidézhető” |
| a csendes visszaminősítés sikertelen > a rögzített mód különálló próbával soha nem indítja el a munkamenet saját folyamatát | Különálló próbával a rögzített mód még azelőtt hibázik, hogy a munkamenet folyamata bármit küldene. | Verziókezelés, mint fent |
| a csendes visszaminősítés sikertelen > az alapértelmezett mód próba nélkül a 2025-11-25-ös verziót használja, és ezt a nyomkövetés-ellenőrző észleli | Az alapértelmezett mód (`'legacy'`) először ezt küldi: `initialize` , majd ezen a verzión csatlakozik: `2025-11-25`, a hívás pedig működik. Csak a `requireModern()` veszi észre. | Gyakorlat: a labor nyomkövetés-ellenőrzője |
| a csendes visszaminősítés sikertelen > az alapértelmezett mód hangosan hibázik egy kizárólag 2026-07-28-as partnert használva | A szigorú partner elutasítja a `initialize` kérést ezzel: `UnsupportedProtocolVersionError` (`-32022`) és `supported: ['2026-07-28']`hibakódokkal, ezért a `connect()` elutasítja. | [Verziókezelés](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): egy régi kliens modern szerverrel meghiúsul, a hibakód pedig implementációfüggő. Egy kizárólag modern verziókat támogató szerver "**KELL** megnevezze a támogatott protokollverziókat minden olyan hibaüzenetben, amelyet egy `initialize` kérésre ad vissza” |
| egy partner, amely soha nem válaszol a próbára > automatikus módban, a 500 ms-os próbaidőkorlát után stdio-n régi verziónak számít | Ha `probe.timeoutMs` időn belül nem érkezik válasz, visszavált erre: `initialize`. | stdio: „nem válaszol ésszerű időkorláton belül: a szerver régi” |
| egy partner, amely soha nem válaszol a próbára > rögzített módban visszaváltás helyett hibázik | Ugyanez a csend elutasítást eredményez ezzel: `EraNegotiationFailed` rögzített módban. | Verziókezelés, mint fent: determinisztikus hiba |
| egy partner, amely soha nem válaszol a próbára > a korláton belül hibázik, ha a partner halott (és néma vagy értelmetlen adatot küld) | Egy halott partner elutasítja a kérést ezzel: `SdkError` kód `RequestTimeout` a próba és a kérés időkorlátján belül. A nyomkövetés `unproven`. | Gyakorlat: korlátozz minden várakozást |
| a hitelesítés Streamable HTTP-n soha nem választ verziót > a próbára kapott 401-es válasz elutasítja a kapcsolódást() és soha nem küld initialize kérést | A 401-es válasz elutasítást eredményez ezzel: `SdkHttpError` kód `ClientHttpAuthentication`, 401-es állapotkóddal. Az egyetlen HTTP-kommunikáció a próba. | Gyakorlat: a 401-es és 403-as válasz a [engedélyezésből](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)ered, nem a verziókezelésből |
| a hitelesítés Streamable HTTP-n soha nem választ verziót > egy 403-as válasz, amelynek fejléce insufficient_scope InsufficientScopeError hibaként jelenik meg, és soha nem küld initialize kérést | A fejlécében `WWW-Authenticate: Bearer error="insufficient_scope"` szereplő 403-as válasz ezzel utasítja el a kérést: `InsufficientScopeError`, ami nem `SdkError`hiba. Nem küld `initialize`. | Ugyanaz, mint fent |
| a hitelesítés Streamable HTTP-n soha nem választ verziót > a próbára kapott, fejléctől mentes 403-as válasz ClientHttpForbidden hibával utasítja el a kérést | Az adott fejléc nélküli 403-as válasz ezzel utasítja el a kérést: `SdkHttpError` kód `ClientHttpForbidden`. A teszt egy helyi `fetch` helyettesítővel válaszol a próbára. | Ugyanaz, mint fent |
| a kimaradás Streamable HTTP-n nem bizonyítja, hogy melyik verzió fut > a próbára kapott 500-as válasz EraNegotiationFailed hibával utasítja el a kérést | Az 500-as válasz elutasítást eredményez ezzel: `SdkHttpError` kód `EraNegotiationFailed`, 500-as állapotkóddal. Helyettesítőt használ. | Gyakorlat: a kimaradás nem bizonyítja, hogy melyik verzió fut |
| a kimaradás Streamable HTTP-n nem bizonyítja, hogy melyik verzió fut > ha a próba időkorlátján belül nem érkezik válasz, RequestTimeout hibával utasítja el a kérést | A függőben maradt próba elutasítást eredményez ezzel: `SdkError` kód `RequestTimeout` HTTP-n. Nincs visszaváltás. Helyettesítőt használ. | Ugyanaz, mint fent |
| üres 400-as válasz a próbára > automatikus módban visszavált a 2025-11-25-ös verzióra | Az üres 400-as válasz erre vált vissza: `initialize`, majd a `tools/list` és a `tools/call` működik. | Streamable HTTP: 400-as válasz esetén az ügyfélnek "**KELL** megvizsgálnia a válasz törzsét”; az üres törzs azt jelenti: „visszaváltás erre: `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| üres 400-as válasz a próbára > rögzített módban visszaváltás helyett hibázik | Ugyanez a 400-as válasz ezzel utasítja el a kérést: `EraNegotiationFailed` rögzített módban. | Ugyanaz, mint fent |
| a nem támogatott nem jelent hibát > a hiányzó képességet és eszközt nem támogatottként jelzi anélkül, hogy elküldené a kéréseket | `resources` és a `get_alerts` állapota `unsupported`nem támogatott. Sem a `resources/list` sem a `tools/call` nem megy ki. | Gyakorlat: a nem támogatott és a hibás állapot más-más javítást igényel |
| a jogosultsági hiba hiba, soha nem indokol visszaminősítést > az eszközök tiltott/hívása hibás, a munkamenet pedig a 2026-07-28-as verzión marad | `-32010` a `tools/call` mezőn `failed`a verzió `modern`marad, és nem megy ki a `initialize` kérés. A tokennel a hívás `ok`. | Gyakorlat: a hitelesítő adatokat javítsd, soha ne válts vissza |
| a jogosultsági hiba hiba, soha nem indokol visszaminősítést > az SDK 2.4.0 automatikus módja a tiltott stdio-próbát régi verzióként értelmezi, és initialize kérést küld | A `--guard-discover`esetén a próba ezt kapja: `-32010`, a `'auto'` pedig elküldi `initialize` ennek ellenére. Rögzíti az SDK viselkedését. | stdio, szó szerint: „bármilyen más hiba ... a szerver régi” |
| a jogosultsági hiba hiba, soha nem indokol visszaminősítést > a labor ellenőrzője az initialize előtt leállítja a tiltott stdio-próbát | `refusePermissionFallback()` elutasítja a kérést `connect()` ezzel: `PermissionDeniedError` még azelőtt, hogy a `initialize` el lenne küldve. | Gyakorlat: a labor szándékosan eltér a szó szerinti szabálytól |
| a jogosultsági hiba hiba, soha nem indokol visszaminősítést > a rögzített mód is leállítja a tiltott stdio-próbát az initialize előtt | A rögzített mód ezzel utasítja el a kérést: `EraNegotiationFailed`, és csak a `server/discover` ment ki. | Verziókezelés, mint fent: determinisztikus hiba |
| a kimeneti sémát sértő strukturált tartalom > az ügyfél elutasítja, és sikertelenként jelenti (modern, örökölt) | A `--bad-output`, `callTool()` kivételt dobja `ProtocolError` `-32602` „Structured content does not match the tool's output schema”, mindkét korszakban. A hibás tartalom a vezetéken van, tehát az eszköz valóban lefutott. | [Eszközök](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): A szerverek **KÖTELESEK** strukturált eredményeket adni, amelyek megfelelnek ennek a sémának” és „az ügyfeleknek **KELLENE** ellenőrizniük a strukturált eredményeket e séma alapján” |
| a kimeneti sémát sértő strukturált tartalom > az SDK 2.4.0 nem ellenőrzi, amikor a callTool() a listTools előtt fut() | Korábbi `listTools()`, `callTool()` hiba nélkül adja vissza a hibás tartalmat. Rögzíti az SDK viselkedését. | Ugyanaz, mint fent |

## Megfigyelt SDK-viselkedés

Ezek a 2026-12-05-én, az SDK 2.4.0-val, Node.js 26.14.0-val
és Python 3.13.14-gyel Windows rendszeren végzett tesztfuttatások eredményei.

- **A stdio-próba egy testvérfolyamatban fut.** Az alap
  `StdioClientTransport` rövid életű második folyamaton futtatja a próbákat, ezért a
  munkameneted nyomkövetése soha nem mutatja `server/discover`. Használj alosztályt, például
  `InPlaceStdioClientTransport`, ha a próbát ugyanabban a nyomkövetésben szeretnéd látni.
- **A HTTP-hitelesítés soha nem választ korszakot.** A 401-es válasz ezt adja
  `SdkHttpError(ClientHttpAuthentication)` a puszta 403-as válasz pedig ezt adja
  `SdkHttpError(ClientHttpForbidden)`A ...-t tartalmazó 403-as válasz
  `error="insufficient_scope"` ezt adja `InsufficientScopeError` helyette: a
  transzport scope-step-up útvonala akkor dobja ezt, ha nem konfiguráltál
  OAuth-szolgáltatót, és a hiba változatlanul eljut a `connect()` változatlanul. Kezeld mindkettőt, ha
  403-as választ kezelsz. A Python SDK 2.3.0 visszaesik puszta 401-es válasz esetén; a TypeScript SDK
  2.4.0 nem.
- **A stdio-próbán jelentkező engedélyhiba választ korszakot.** `'auto'`
  a `-32010` ugyanúgy kezeli, mint bármely más fel nem ismert hibát, és elküldi a `initialize`.
  Ez megfelel a stdio-szabály betűjének, de elrejti a valódi problémát.
  Használd a pin módot vagy egy ilyen őrfeltételt: `refusePermissionFallback()`.
- **A kimenet ellenőrzéséhez előmelegített gyorsítótár szükséges.** `callTool()` ellenőrzi
  `structuredContent` a `outputSchema` egy korábbi hívás által gyorsítótárazott
  `listTools()`, mindkét korszakban. Az adott hívás nélkül nem végez ellenőrzést. Ezért
  az `tryTool()` először listázza az eszközöket.
- **Egy halott stdio-partner eljut `initialize`.** A stdio-próba csendje
  örököltet jelent, ezért `'auto'` elküldi a `initialize` majd időtúllépéssel leáll, ezzel:
  `RequestTimeout`Add át a `{ timeout }` nek `connect()` a várakozási idő korlátozásához.

## Nem tárgyalt esetek

**NEM ELLENŐRZÖTT:**

- **Linux és macOS.** A tesztcsomag csak Windowson futott. A mintabeli CI a
  Linux rendszeren futtatja, de egyetlen CI-futtatás sem hajtotta még végre.
- **A `-32022` korrekciós újrapróbálkozás.** A Python tesztcsomag ellenőrzi, hogy az ügyfél
  egyszer újrapróbálkozik egy közösen támogatott verzióval, miután `-32022`. Ez a port nem teszi, mert
  ehhez olyan ügyfélre lenne szükség, amely először egy ismeretlen verziót ajánl fel. Az SDK
  `supportedProtocolVersions` opciója lehetővé teheti ezt, de ezt nem próbálták ki.
- **`-32020` és `-32021` a próbánál.** Egyetlen rögzített partner sem küldi el ezeket, ezért az
  SDK ezekkel kapcsolatos viselkedését nem tesztelték.
- **Nyilvános `npm ci`.** A lockfile a belső npm-proxyt rögzíti, amelyet a
  többi commitolt lockfile is használ. `npm ci` a nyilvános registryből nem
  futtatták.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->