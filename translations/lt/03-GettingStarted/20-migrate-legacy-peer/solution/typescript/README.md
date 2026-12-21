# Senų lygiaverčių mazgų bandymas TypeScript kalba

> Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tai TypeScript versija pamokos senojo lygiaverčio mazgo/šiuolaikinio lygiaverčio mazgo bandymo.
Oficialiu TypeScript klientu jungiatės prie tų pačių užfiksuotų lygiaverčių mazgų, kuriuos
[Python sprendimas](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) naudoja, o tada pagal perduodamus duomenis įrodote, kuri protokolo
versija buvo naudojama. Testai parodo, kada SDK 2.4.0 grįžta prie 2025-11-25 versijos, kada
atsisako veikti ir kaip užtikrinti, kad tylus versijos grąžinimas būtų laikomas klaida.

Pirmiausia perskaitykite [pamoką](../../README.md) ir
[TypeScript migravimo kortelę](../../cards/typescript.md) . Jose paaiškinamos
taisyklės, kurias tikrina šis testų rinkinys.

## Ko reikia

- Node.js 26.14.0.
- Python 3.10 arba naujesnė versija jūsų `PATH` kaip `python`. Lygiaverčiai mazgai naudoja tik
  Python standartinę biblioteką, todėl jums nereikia nieko jiems diegti. Jei jūsų
  interpreteris vadinasi `python3`, nustatykite `PYTHON=python3` prieš paleisdami
  testus.

Klientas yra `@modelcontextprotocol/client` užfiksuotas ties 2.4.0 versija. TypeScript yra
užfiksuotas ties 6.0.3 versija, o `@types/node` – ties 26.0.0 versija. Šis `cross-spawn` perrašo
aukštesnės versijos 7.1.1 leidimo įrašą `f408280b07671b1c24d22c7282259016da80403a`,
pagal tą pačią saugyklos konvenciją, kurią naudoja [būsenos nelaikantis pagrindinis sprendimas](../../../17-stateless-core/solution/typescript/README.md)
. npm patikrina archyvo vientisumą pagal užrakinimo failą.

## Testų paleidimas

Iš šio aplanko:

```powershell
npm ci
npm run build
npm test
```

Tikėkitės, kad `tests 30`, `pass 30` ir `fail 0` bus atlikti greičiau nei per 15 sekundžių. Kiekvienas testas
paleidžia atskirą lygiaverčio mazgo procesą ir jį sustabdo pasibaigus testui.

## Kaip veikia testų rinkinys

Testuose nėra MCP serverio. Jie paleidžia Python lygiaverčius mazgus iš
`../python` su `python <peer>.py`:

| Lygiavertis mazgas | Aprašymas |
| --- | --- |
| `auth_error_peer.py` | Griežtas 2026-07-28 stdio serveris. `get_forecast` reikalauja `WEATHER_TOKEN=let-me-in`, antraip grąžina `-32010`. Jis atsako `initialize` naudodamas `-32022`. |
| `legacy_peer.py` | Užfiksuotas 2025-11-25 stdio serveris. `--discover-error` pasirenka, kaip atsakyti `server/discover`. |
| `broken_peer.py` | Neveikiantis lygiavertis mazgas, kuris tyli arba rašo netaisyklingus duomenis. |
| `http_peer.py` | Užfiksuotas 2025-11-25 Streamable HTTP serveris, atsakantis `server/discover` su 400, 401 arba 403 kodu. |

Pagalbinės funkcijos faile `src` atlieka laboratorinio darbo užduotis:

- `trace.ts` įrašo kiekvieną JSON-RPC pranešimą per stdio (`recordTransport`) arba
  HTTP (`recordingFetch`). `proveRevision()` vien pagal seką nustato,
  kuri versija buvo naudojama. `requireModern()` meta klaidą `SilentDowngradeError` nebent
  seka rodo sėkmingą `server/discover` ir kiekvienoje paskesnėje užklausoje
  buvo pateiktas `2026-07-28` per `_meta`. Naudokite tai kaip CI apsaugą.
- `peers.ts` paleidžia lygiaverčius mazgus. `InPlaceStdioClientTransport` yra tuščia
  klasės `StdioClientTransport`. SDK 2.4.0 vykdo stdio zondavimą atskirame trumpalaikiame procese tik pagrindinei klasei, todėl poklasis išlaiko
  zondavimą sesijos procese, kuriame jį gali užfiksuoti seka.
  praneša
- `outcomes.ts` kai lygiavertis mazgas nepaskelbia `unsupported` galimybės arba neišvardija įrankio, nesiųsdamas užklausos. Pranešama
  kai užklausa buvo išsiųsta ir nepavyko.
  `failed` pateiktos
- `policy.ts` aprašyta
  [Skyriuje „Pastebėtas SDK veikimas“](#observed-sdk-behavior).

## Ką įrodo kiekvienas testas

Testų pavadinimai pateikiami kaip `suite > test`.

| Testas | Ką įrodo | Taisyklė |
| --- | --- | --- |
| 2026-07-28 lygiavertis mazgas automatiniu režimu > aptinka 2026-07-28 versiją, niekada nesiunčia initialize ir gauna schemą atitinkantį struktūrinį turinį | `mode: 'auto'` pateikia `getProtocolEra() === 'modern'` ir `2026-07-28`. Seka yra `server/discover`, `tools/list`, `tools/call`, kiekvienoje užklausoje pateikiamas `2026-07-28` per `_meta`ir `requireModern()` pavyksta. | stdio: abiejų laikotarpių klientas "**TURI** zonduoti naudodamas `server/discover` prieš siųsdamas bet kokią kitą užklausą“ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| 2026-07-28 lygiavertis mazgas automatiniu režimu > zonduoja atskirame procese naudodamas pagrindinį StdioClientTransport, todėl sesijos seka negali įrodyti laikotarpio | Naudojant pagrindinį `StdioClientTransport`, sesijos seka prasideda nuo `tools/list`, todėl `proveRevision()` teigia `unproven` ir `requireModern()` meta klaidą, nors `getProtocolEra()` teigia `modern`. | Praktika: įrodykite laikotarpį pagal užfiksuotus perduodamus duomenis |
| 2025-11-25 lygiavertis mazgas automatiniu režimu > grįžta prie initialize, kai serverio/discover grąžina method-not-found, invalid-params, implementacijos nurodytą arba tuščią rezultatą (4 bandymai) | `-32601`, `-32602`, `-32000` ir tuščias rezultatas – visais atvejais grįžtama prie `initialize` naudojant `2025-11-25`. Iškvietimas vis tiek veikia, o `requireModern()` meta klaidą. | stdio: „Grįžimas atgal **NEGALI** priklausyti nuo vieno konkretaus klaidos kodo“ |
| 2025-11-25 lygiavertis mazgas automatiniu režimu > rodo initialize, bet ne zondą, kai pagrindinis StdioClientTransport zondą vykdo atskirame procese | Kai zondas vykdomas atskirame procese, sesijos seka rodo `initialize` ir `notifications/initialized` bet ne `server/discover`. | Praktika, kaip nurodyta pirmiau |
| tylus versijos grąžinimas laikomas klaida > fiksuotos versijos režimas atsisako naudoti 2025-11-25 lygiavertį mazgą dar prieš initialize | `{ pin: '2026-07-28' }` atmeta su `SdkError` kodu `EraNegotiationFailed`. Buvo išsiųstas tik `server/discover` . | [Versijų valdymas](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): šiuolaikinis klientas su senu serveriu: „Naudodami stdio klientai **TURI** siųsti `server/discover` pirmiausia, kad klaida būtų deterministinė“ |
| tylus versijos grąžinimas laikomas klaida > fiksuotos versijos režimas su atskirame procese vykdomu zondu niekada nepaleidžia sesijos proceso | Kai zondas vykdomas atskirame procese, fiksuotos versijos režimas baigiasi dar prieš sesijos procesui ką nors išsiunčiant. | Versijų valdymas, kaip nurodyta pirmiau |
| tylus versijos grąžinimas laikomas klaida > numatytasis režimas be zondavimo naudoja 2025-11-25 versiją, o sekos apsauga tai aptinka | Numatytasis režimas (`'legacy'`) pirmiausia siunčia `initialize` ir prisijungia naudodamas `2025-11-25`, o iškvietimas veikia. Tai pastebi tik `requireModern()` . | Praktika: laboratorinio darbo sekos apsauga |
| tylus versijos grąžinimas laikomas klaida > numatytasis režimas aiškiai parodo klaidą su tik 2026-07-28 versiją palaikančiu lygiaverčiu mazgu | Griežtas lygiavertis mazgas atmeta `initialize` su `UnsupportedProtocolVersionError` (`-32022`) ir `supported: ['2026-07-28']`, todėl `connect()` atmeta. | [Versijų valdymas](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): senas klientas su šiuolaikiniu serveriu neveikia, o klaidos kodą apibrėžia realizacija. Tik šiuolaikines versijas palaikantis serveris "**TURI** nurodyti palaikomas protokolo versijas bet kokioje grąžinamoje klaidoje, susijusioje su `initialize` užklausa“ |
| lygiavertis mazgas, niekada neatsakantis į zondą > stdio aplinkoje laikomas senu, kai automatiniu režimu zondo laukta 500 ms | Negavus atsakymo per `probe.timeoutMs` grįžtama prie `initialize`. | stdio: „neatsako per pagrįstą laiką: serveris yra senas“ |
| lygiavertis mazgas, niekada neatsakantis į zondą > fiksuotos versijos režimu nepavyksta, užuot grįžus prie ankstesnės versijos | Ta pati tyla fiksuotos versijos režimu atmetama su `EraNegotiationFailed` . | Versijų valdymas, kaip nurodyta pirmiau: klaida deterministinė |
| lygiavertis mazgas, niekada neatsakantis į zondą > greitai nepavyksta, kai lygiavertis mazgas neveikia (tylus arba pateikia netaisyklingus duomenis) | Neveikiantis lygiavertis mazgas atmetamas su `SdkError` kodu `RequestTimeout` per zondo ir užklausos laukimo laiką. Seka lieka `unproven`. | Praktika: apribokite kiekvieną laukimą |
| per Streamable HTTP autentifikavimas niekada nenustato laikotarpio > 401 atsakas į zondą atmeta prisijungimą() ir initialize nesiunčiamas | 401 atsakas atmetamas su `SdkHttpError` kodu `ClientHttpAuthentication`, HTTP būsena 401. Vienintelis HTTP apsikeitimas duomenimis yra zondas. | Praktika: 401 ir 403 atsakai gaunami iš [autorizavimo](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), o ne versijų valdymo |
| per Streamable HTTP autentifikavimas niekada nenustato laikotarpio > 403 atsakas su insufficient_scope perteikiamas kaip InsufficientScopeError ir initialize nesiunčiamas | 403 atsakas su `WWW-Authenticate: Bearer error="insufficient_scope"` atmetamas su `InsufficientScopeError`, tai nėra `SdkError`. Nėra `initialize`. | Kaip nurodyta pirmiau |
| per Streamable HTTP autentifikavimas niekada nenustato laikotarpio > paprastas 403 atsakas į zondą atmetamas su ClientHttpForbidden | 403 atsakas be šios antraštės atmetamas su `SdkHttpError` kodu `ClientHttpForbidden`. Testas atsako į zondą naudodamas vietinį `fetch` imitatorių. | Kaip nurodyta pirmiau |
| per Streamable HTTP sutrikimas nėra laikotarpio įrodymas > 500 atsakas į zondą atmetamas su EraNegotiationFailed | 500 atsakas atmetamas su `SdkHttpError` kodu `EraNegotiationFailed`, HTTP būsena 500. Naudojamas imitatorius. | Praktika: sutrikimas nėra laikotarpio įrodymas |
| per Streamable HTTP sutrikimas nėra laikotarpio įrodymas > neatsakius per zondo laukimo laiką atmetama su RequestTimeout | Užstrigęs zondas atmetamas su `SdkError` kodu `RequestTimeout` per HTTP. Grįžtama prie ankstesnės versijos. Naudojamas imitatorius. | Kaip nurodyta pirmiau |
| tuščias 400 atsakas į zondą > automatiniu režimu grįžta prie 2025-11-25 versijos | Tuščias 400 atsakas grąžina prie `initialize`, tada `tools/list` ir `tools/call` veikia. | Streamable HTTP: gavęs 400 atsaką klientas "**TURI** patikrinti atsakymo turinį“; tuščias turinys reiškia „grįžti prie `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| tuščias 400 atsakas į zondą > fiksuotos versijos režimu nepavyksta, užuot grįžus prie ankstesnės versijos | Tas pats 400 atsakas fiksuotos versijos režimu atmetamas su `EraNegotiationFailed` . | Kaip nurodyta pirmiau |
| nepalaikoma nėra tas pats, kas nepavyko > praneša apie trūkstamą galimybę ir įrankį kaip apie nepalaikomus, jų nesiųsdamas | `resources` ir `get_alerts` yra `unsupported`. Nei `resources/list` nei `tools/call` neišsiunčiami. | Praktika: nepalaikomoms funkcijoms ir nesėkmėms reikia skirtingų sprendimų |
| leidimo klaida reiškia nesėkmę, o ne versijos grąžinimą > uždraustas tools/iškvietimas laikomas nesėkme, o sesijoje lieka 2026-07-28 versija | `-32010` naudojant `tools/call` yra `failed`, laikotarpis išlieka `modern`, o `initialize` neišsiunčiamas. Su prieigos raktu iškvietimas `ok`. | Praktika: taisykite prisijungimo duomenis, o ne grąžinkite versiją |
| leidimo klaida reiškia nesėkmę, o ne versijos grąžinimą > SDK 2.4.0 automatiniu režimu uždraustą stdio zondą laiko senu serveriu ir siunčia initialize | Naudojant `--guard-discover`, zondas gauna `-32010`, o `'auto'` vis tiek siunčia `initialize` . Užfiksuojamas SDK veikimas. | stdio, pažodžiui: „bet kokia kita klaida ... reiškia, kad serveris yra senas“ |
| leidimo klaida reiškia nesėkmę, o ne versijos grąžinimą > laboratorijos apsauga sustabdo uždraustą stdio zondą prieš initialize | `refusePermissionFallback()` atmeta `connect()` su `PermissionDeniedError` prieš išsiunčiant `initialize` . | Praktika: sąmoningas nukrypimas nuo pažodinės taisyklės |
| leidimo klaida reiškia nesėkmę, o ne versijos grąžinimą > fiksuotos versijos režimas taip pat sustabdo uždraustą stdio zondą prieš initialize | Fiksuotos versijos režimas atmeta su `EraNegotiationFailed`, ir buvo išsiųstas tik `server/discover` . | Versijų valdymas, kaip nurodyta pirmiau: klaida deterministinė |
| išvesties schemą pažeidžiantis struktūruotas turinys > kliento atmetamas ir pažymimas kaip nepavykęs (moderniojoje, senojoje) | Naudojant `--bad-output`, `callTool()` išmeta `ProtocolError` `-32602` "Structured content does not match the tool's output schema" abiejose epochose. Netinkamas turinys perduodamas, vadinasi, įrankis buvo vykdomas. | [Įrankiai](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): „Serveriai **MUST** pateikti struktūruotus rezultatus, atitinkančius šią schemą“ ir „Klientai **SHOULD** patikrinti struktūruotus rezultatus pagal šią schemą“ |
| išvesties schemą pažeidžiantis struktūruotas turinys > SDK 2.4.0 netikrina, kai callTool() vykdomas prieš listTools() | Ankstesnio `listTools()`, `callTool()` grąžina netinkamą turinį be klaidos. Užfiksuota SDK elgsena. | Kaip pirmiau |

## Stebėta SDK elgsena

Tai nustatyta per 2026-12-05 vykdytus bandymus su SDK 2.4.0, Node.js 26.14.0
ir Python 3.13.14 sistemoje Windows.

- **stdio patikra vykdoma atskirame procese.** Pagrindinis
  `StdioClientTransport` patikros įrankis veikia trumpai gyvuojančiame antrame procese, todėl jūsų
  seanso sekimo žurnale niekada nerodoma `server/discover`. Naudokite poklasį, pavyzdžiui
  `InPlaceStdioClientTransport`, jei patikrą norite matyti tame pačiame sekimo žurnale.
- **HTTP autentifikavimas niekada neparenka eros.** pateikia
  `SdkHttpError(ClientHttpAuthentication)` o paprastas 403 pateikia
  `SdkHttpError(ClientHttpForbidden)`. 403 atsakymas su
  `error="insufficient_scope"` pateikia `InsufficientScopeError` vietoj to:
  transporto scope eskalavimo kelias išmeta šią klaidą, jei nesukonfigūravote
  OAuth teikėjo, o klaida pasiekia `connect()` nepakeista. Jei
  apdorojate 403, gaudykite abu atvejus. Python SDK 2.3.0 naudoja atsarginį variantą su paprastu 401; TypeScript SDK
  2.4.0 – ne.
- **Leidimų klaida stdio patikroje parenka erą.** `'auto'`
  laiko `-32010` kaip bet kurią kitą neatpažintą klaidą ir siunčia `initialize`.
  Tai atitinka pažodinę stdio taisyklę, bet paslepia tikrąją problemą.
  Naudokite prisegimo režimą arba tokią apsaugą kaip `refusePermissionFallback()`.
- **Išvesties tikrinimui reikia užpildytos talpyklos.** `callTool()` patikrina
  `structuredContent` pagal `outputSchema` kurį ankstesnis
  `listTools()`, abiejose epochose. Be šio iškvietimo tikrinimas nevyksta. Štai
  kodėl `tryTool()` pirmiausia išvardija įrankius.
- **Nutrūkus ryšiui su stdio procesu, pasiekiama `initialize`.** Tyla per stdio patikrą
  reiškia senąją epochą, todėl `'auto'` siunčia `initialize` ir tada baigiasi laikas, pateikiant
  `RequestTimeout`. Perduokite `{ timeout }` į `connect()` kad apribotumėte laukimo trukmę.

## Neaptarta

**NEPATVIRTINTA:**

- **Linux ir macOS.** Testų rinkinys buvo vykdomas tik sistemoje Windows. Pavyzdinis CI jį vykdo sistemoje
  Linux, o CI jo dar nevykdė.
- **Pakartotinis `-32022` taisomasis bandymas.** patikrina, ar klientas
  vieną kartą bando dar kartą, pasirinkęs abiem pusėms priimtiną versiją, po `-32022`. Šis perkėlimas to nedaro, nes
  tam reikėtų kliento, kuris pirmiausia pasiūlytų nežinomą versiją. SDK
  `supportedProtocolVersions` parinktis galėtų tai leisti, bet tai nebuvo išbandyta.
- **`-32020` ir `-32021` per patikrą.** Joks fiksuotas bendraamžis jų nesiunčia, todėl
  SDK elgsena juos apdorojant nebuvo išbandyta.
- **Viešasis `npm ci`.** užrakinimo failas nurodo vidinį npm tarpinį serverį, kurį
  naudoja kiti į repozitoriją įtraukti užrakinimo failai. `npm ci` iš viešojo registro nebuvo
  vykdomas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->