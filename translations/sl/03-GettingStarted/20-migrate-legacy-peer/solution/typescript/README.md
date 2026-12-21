# Vaja s starim vrstnikom v TypeScriptu

> Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

To je različica lekcije v TypeScriptu za vajo s starim vrstnikom/vajo s sodobnim vrstnikom.
Uradni odjemalec TypeScript povežete z istimi zamrznjenimi vrstniki, ki jih uporablja
[rešitev v Pythonu](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) , nato pa iz prometa dokažete, katera različica protokola se je
uporabljala. Preizkusi pokažejo, kje SDK 2.4.0 preide nazaj na različico 2025-11-25, kje
jo zavrne in kako doseči, da tiha vrnitev na starejšo različico ne uspe.

Najprej preberite [lekcijo](../../README.md) in
[kartico za migracijo TypeScripta](../../cards/typescript.md) . Pojasnjujeta
pravila, ki jih preverja ta zbirka preizkusov.

## Kaj potrebujete

- Node.js 26.14.0.
- Python 3.10 ali novejši v imeniku `PATH` kot `python`. Vrstniki uporabljajo samo
  standardno knjižnico Pythona, zato vam zanje ni treba ničesar namestiti. Če se vaš
  tolmač imenuje `python3`, nastavite `PYTHON=python3` , preden zaženete
  preizkuse.

Odjemalec je `@modelcontextprotocol/client` pripet na različico 2.4.0. TypeScript je
pripet na različico 6.0.3, `@types/node` pa na 26.0.0. Z `cross-spawn` prepisom se pripne
izdaja izvorne kode različice 7.1.1 `f408280b07671b1c24d22c7282259016da80403a`,
v skladu z enakim dogovorom v repozitoriju kot pri rešitvi [brezstanjskega jedra](../../../17-stateless-core/solution/typescript/README.md)
. npm preveri celovitost arhiva iz datoteke lock.

## Zagon preizkusov

V tej mapi zaženite:

```powershell
npm ci
npm run build
npm test
```

Pričakujte `tests 30`, `pass 30` in `fail 0` v manj kot 15 sekundah. Vsak preizkus
zažene svoj proces vrstnika in ga zaustavi, ko se preizkus konča.

## Kako deluje zbirka preizkusov

Preizkusi ne vključujejo strežnika MCP. Zaženejo vrstnike Python iz
`../python` z uporabo `python <peer>.py`:

| Vrstnik | Kaj je |
| --- | --- |
| `auth_error_peer.py` | Strogi strežnik stdio za različico 2026-07-28. `get_forecast` zahteva `WEATHER_TOKEN=let-me-in`, sicer vrne `-32010`. Odgovarja `initialize` z `-32022`. |
| `legacy_peer.py` | Zamrznjeni strežnik stdio za različico 2025-11-25. `--discover-error` izbere način odgovarjanja `server/discover`. |
| `broken_peer.py` | Mrtvi vrstnik, ki molči ali piše neveljavne podatke. |
| `http_peer.py` | Zamrznjeni strežnik Streamable HTTP za različico 2025-11-25, ki odgovarja `server/discover` s statusno kodo 400, 401 ali 403. |

Pomožne funkcije v `src` opravijo delo v laboratoriju:

- `trace.ts` zabeleži vsako sporočilo JSON-RPC prek stdio (`recordTransport`) ali
  HTTP (`recordingFetch`). `proveRevision()` samo na podlagi sledi ugotovi
  katera različica se je uporabljala. `requireModern()` vrže izjemo `SilentDowngradeError` če
  sled ne prikazuje uspešnega `server/discover` in vsaka poznejša zahteva ni vsebovala
  v `2026-07-28` . Uporabite ga kot varovalo CI. `_meta`zažene vrstnike.
- `peers.ts` je prazen `InPlaceStdioClientTransport` podrazred razreda
  . SDK 2.4.0 izvede preizkus stdio v `StdioClientTransport`kratkotrajnem sorodnem procesu samo za osnovni razred, zato podrazred ohrani
  preizkus v procesu seje, kjer ga je mogoče zaznati v sledi.
  poroča
- `outcomes.ts` kadar vrstnik ne oglašuje `unsupported` zmožnosti ali ne navede orodja, ne da bi poslal zahtevo. Poroča
  kadar je bila zahteva poslana in se je ponesrečila.
  `failed` vsebuje pravilo dovoljenj za laboratorij, opisano v
- `policy.ts` Obnašanje SDK-ja, kot je bilo opaženo
  [Kaj dokazuje posamezni preizkus](#observed-sdk-behavior).

## Imena preizkusov so prikazana kot

Preizkus `suite > test`.

| Kaj dokazuje | Pravilo | vrstnik 2026-07-28 v samodejnem načinu |
| --- | --- | --- |
| zazna različico 2026-07-28, nikoli ne pošlje initialize in prejme vsebino strukturirano po veljavni shemi > vrne | `mode: 'auto'` in `getProtocolEra() === 'modern'` . Sled je `2026-07-28`, vsaka zahteva vsebuje `server/discover`, `tools/list`, `tools/call`v `2026-07-28` , in `_meta`uspe. `requireModern()` stdio: odjemalec, združljiv z obema obdobjema | MORA "**pred pošiljanjem katere koli druge zahteve izvesti preizkus z** pred pošiljanjem katere koli druge zahteve" `server/discover` stdio ([vrstnik 2026-07-28 v samodejnem načinu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| izvede preizkus v sorodnem procesu z osnovnim StdioClientTransport, zato sled seje ne more dokazati obdobja > Z osnovnim | se sled seje začne z `StdioClientTransport`, zato `tools/list`sporoči `proveRevision()` in `unproven` vrže izjemo, čeprav `requireModern()` sporoča `getProtocolEra()` Vaja: dokažite obdobje na podlagi zabeleženega prometa `modern`. | vrstnik 2025-11-25 v samodejnem načinu |
| preide na initialize, ko strežnik pri discover vrne napako method-not-found, invalid-params, napako, določeno z implementacijo, ali prazen rezultat > 4 preizkusi/in prazen rezultat vsi povzročijo prehod na (pri) | `-32601`, `-32602`, `-32000` . Klic vseeno deluje, vendar `initialize` vrže izjemo. `2025-11-25`stdio: »Prehod na starejšo različico `requireModern()` NE SME | biti vezan na eno samo določeno kodo napake« **vrstnik 2025-11-25 v samodejnem načinu** prikaže initialize, ne pa preizkusa, ko osnovni StdioClientTransport izvede preizkus v sorodnem procesu |
| Pri preizkusu v sorodnem procesu sled seje prikazuje > in | , ne pa `initialize` Vaja, kot zgoraj `notifications/initialized` tiha vrnitev na starejšo različico ne uspe `server/discover`. | način pripenjanja zavrne vrstnika 2025-11-25 pred initialize |
| zavrne z > kodo | `{ pin: '2026-07-28' }` . Poslano je bilo samo `SdkError` Različice `EraNegotiationFailed`, sodoben odjemalec proti staremu strežniku: »Odjemalci v stdio `server/discover` MORAJO | [najprej poslati](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)za deterministično napako« **tiha vrnitev na starejšo različico ne uspe** način pripenjanja s preizkusom v sorodnem procesu nikoli ne zažene lastnega procesa seje `server/discover` Pri preizkusu v sorodnem procesu način pripenjanja odpove, še preden proces seje karkoli pošlje. |
| Vaja, kot zgoraj > tiha vrnitev na starejšo različico ne uspe | privzeti način govori 2025-11-25 brez preizkusa, varovalo sledi pa to zazna | Privzeti način |
| najprej pošlje > , vzpostavi povezavo z različico | , klic pa deluje. To opazi samo (`'legacy'`) Vaja: varovalo sledi v laboratoriju `initialize` tiha vrnitev na starejšo različico ne uspe `2025-11-25`privzeti način glasno odpove ob vrstniku, ki podpira samo 2026-07-28 `requireModern()` Strogi vrstnik zavrne | z |
| in > , zato | zavrne. `initialize` Različice `UnsupportedProtocolVersionError` (`-32022`) : stari odjemalec proti sodobnemu strežniku odpove, koda napake pa je določena z implementacijo. Strežnik, ki podpira samo sodobne različice, `supported: ['2026-07-28']`MORA `connect()` v vsaki vrnjeni napaki navesti različice protokola, ki jih podpira, za zahtevo | [vrstnik, ki nikoli ne odgovori na preizkus](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)se po 500-ms časovni omejitvi preizkusa v samodejnem načinu v stdio obravnava kot stara različica "**Če odgovora ni v** preklopi nazaj na `initialize` stdio: »če se ne odzove v razumnem času: strežnik je star« |
| vrstnik, ki nikoli ne odgovori na preizkus > v načinu pripenjanja odpove, namesto da bi prešel na starejšo različico | Enaka tišina v načinu pripenjanja povzroči zavrnitev z `probe.timeoutMs` Različice, kot zgoraj: deterministično odpove `initialize`. | vrstnik, ki nikoli ne odgovori na preizkus |
| odpove v določenem času, kadar je vrstnik nedelujoč > molk, neveljavni podatki | Nedelujoči vrstnik je zavrnjen s `EraNegotiationFailed` kodo | v časovnih omejitvah za preizkus in zahtevo. Sled ostane |
| Vaja: omejite čakanje > preverjanje pristnosti prek Streamable HTTP nikoli ne izbere obdobja (odgovor 401 na preizkus zavrne povezavo) | in nikoli ne pošlje initialize `SdkError` Odgovor 401 je zavrnjen s `RequestTimeout` kodo `unproven`. | , status 401. Edina izmenjava HTTP je preizkus. |
| Vaja: statusni kodi 401 in 403 pomenita težavo z > avtorizacijo() , ne z različico | preverjanje pristnosti prek Streamable HTTP nikoli ne izbere obdobja `SdkHttpError` odgovor 403 z `ClientHttpAuthentication`se pojavi kot InsufficientScopeError in nikoli ne pošlje initialize | Odgovor 403 z [je zavrnjen z](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), ki ni |
| . Ni > Enako kot zgoraj insufficient_scope preverjanje pristnosti prek Streamable HTTP nikoli ne izbere obdobja | osnovni odgovor 403 na preizkus je zavrnjen kot ClientHttpForbidden `WWW-Authenticate: Bearer error="insufficient_scope"` Odgovor 403 brez te glave je zavrnjen s `InsufficientScopeError`kodo `SdkError`. Preizkus odgovori na preizkus z lokalnim `initialize`. | nadomestnim strežnikom. |
| Enako kot zgoraj > izpad ni dokaz o različici prek Streamable HTTP | odgovor 500 na preizkus je zavrnjen kot EraNegotiationFailed `SdkHttpError` Odgovor 500 je zavrnjen s `ClientHttpForbidden`kodo `fetch` , status 500. Uporabi nadomestni strežnik. | Vaja: izpad ni dokaz o različici |
| izpad ni dokaz o različici prek Streamable HTTP > če odgovora ni do izteka časovne omejitve preizkusa, je zahteva zavrnjena kot RequestTimeout | Neodziven preizkus je zavrnjen s `SdkHttpError` kodo `EraNegotiationFailed`prek HTTP. Ne pride do prehoda na starejšo različico. Uporabi nadomestni strežnik. | Enako kot zgoraj |
| prazen odgovor 400 na preizkus > v samodejnem načinu preide na različico 2025-11-25 | Prazen odgovor 400 povzroči prehod na `SdkError` , nato pa `RequestTimeout` in | delujeta. |
| Streamable HTTP: pri odgovoru 400 odjemalec > MORA | pregledati telo odgovora«; prazno telo pomeni »preidi na `initialize`Streamable HTTP `tools/list` prazen odgovor 400 na preizkus `tools/call` v načinu pripenjanja odpove, namesto da bi prešel na starejšo različico | Isti odgovor 400 je v načinu pripenjanja zavrnjen z "**Vaja, kot zgoraj** nepodprto ni isto kot neuspešno `initialize`" ([manjkajoča zmožnost in manjkajoče orodje označi kot nepodprta, ne da bi ju poslal](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| in > sta | . Ne pošlje se ne `EraNegotiationFailed` ne | Vaja: nepodprto in neuspešno zahtevata različna popravila |
| napaka dovoljenj pomeni neuspeh, nikoli prehod na starejšo različico > zavrnjen klic orodja | `resources` je neuspešen, seja pa ostane na različici 2026-07-28 `get_alerts` pri `unsupported`je `resources/list` , različica ostane `tools/call` , in | se ne pošlje. S tokenom je klic |
| Vaja: popravite poverilnice, ne preidite na starejšo različico > napaka dovoljenj pomeni neuspeh, nikoli prehod na starejšo različico/Samodejni način SDK-ja 2.4.0 zavrnjen preizkus stdio razume kot staro različico in pošlje initialize | `-32010` Z `tools/call` preizkus prejme `failed`, nato pa `modern`vseeno pošlje `initialize` . Zabeleži obnašanje SDK-ja. `ok`. | stdio, dobesedno: »vsaka druga napaka ... pomeni, da je strežnik star« |
| napaka dovoljenj pomeni neuspeh, nikoli prehod na starejšo različico > varovalo laboratorija ustavi zavrnjen preizkus stdio pred initialize | zavrne `--guard-discover`z `-32010`pred pošiljanjem `'auto'` . `initialize` Vaja: namerno odstopanje laboratorija od dobesednega besedila | napaka dovoljenj pomeni neuspeh, nikoli prehod na starejšo različico |
| tudi način pripenjanja ustavi zavrnjen preizkus stdio pred initialize > Način pripenjanja zavrne z | `refusePermissionFallback()` , poslano pa je bilo samo `connect()` Različice, kot zgoraj: deterministično odpove. `PermissionDeniedError` tiha vrnitev na starejšo različico ne uspe `initialize` način pripenjanja zavrne vrstnika 2025-11-25 pred initialize | zavrne z |
| kodo > . Poslano je bilo samo | Različice, kot zgoraj: deterministično odpove `EraNegotiationFailed`napaka dovoljenj pomeni neuspeh, nikoli prehod na starejšo različico `server/discover` način pripenjanja tudi ustavi zavrnjen preizkus stdio pred initialize | Način pripenjanja zavrne z |
| strukturirana vsebina, ki ne ustreza izhodni shemi > odjemalec zavrne in prijavi kot neuspešno (sodobni, podedovani) | Z `--bad-output`, `callTool()` sproži izjemo `ProtocolError` `-32602` »Strukturirana vsebina ne ustreza izhodni shemi« v obeh obdobjih. Neveljavna vsebina je bila poslana, torej se je orodje izvedlo. | [Orodja](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): »Strežniki **MORAJO** zagotavljati strukturirane rezultate, ki ustrezajo tej shemi« in »Odjemalci **NAJ** preverijo strukturirane rezultate glede na to shemo« |
| strukturirana vsebina, ki ne ustreza izhodni shemi > ni preverjena v SDK-ju 2.4.0, kadar se callTool() izvede pred listTools() | Brez predhodnega `listTools()`, `callTool()` vrne neveljavno vsebino brez napake. Zabeleži vedenje SDK-ja. | Enako kot zgoraj |

## Opaženo vedenje SDK-ja

To izhaja iz testnih zagonov 5. 12. 2026 s SDK-jem 2.4.0, Node.js 26.14.0
in Python 3.13.14 v sistemu Windows.

- **Preizkus stdio se izvaja v sorodnem procesu.** Osnovni
  `StdioClientTransport` preizkuse izvaja v drugem kratkoživečem procesu, zato se v
  sledi vaše seje nikoli ne prikažejo `server/discover`. Uporabite podrazred, na primer
  `InPlaceStdioClientTransport`, če potrebujete preizkus v isti sledi.
- **Preverjanje pristnosti prek HTTP nikoli ne izbere obdobja.** 401 vrne
  `SdkHttpError(ClientHttpAuthentication)` goli 403 pa vrne
  `SdkHttpError(ClientHttpForbidden)`. 403 z
  `error="insufficient_scope"` vrne `InsufficientScopeError` namesto tega: korak
  transporta za povišanje obsega dostopa sproži izjemo, če niste konfigurirali ponudnika
  OAuth, napaka pa doseže `connect()` nespremenjena. Ujemite obe napaki, če
  obravnavate 403. Python SDK 2.3.0 pri golem 401 uporabi rezervno možnost; TypeScript SDK
  2.4.0 tega ne stori.
- **Napaka zaradi dovoljenj pri preizkusu stdio izbere obdobje.** `'auto'`
  obravnava `-32010` kot vsako drugo neprepoznano napako in pošlje `initialize`.
  To sledi dobesednemu besedilu pravila za stdio, vendar prikrije dejansko težavo.
  Uporabite način pin ali varovalo, kot je `refusePermissionFallback()`.
- **Preverjanje izhoda zahteva ogret predpomnilnik.** `callTool()` preverja
  `structuredContent` glede na `outputSchema` ki ga je v predpomnilnik shranil predhodni
  `listTools()`, v obeh obdobjih. Brez tega klica preverjanja ni. Zato
  najprej `tryTool()` izpiše orodja.
- **Nedelujoč vrstnik stdio privede do `initialize`.** Tišina pri preizkusu stdio
  pomeni podedovani način, zato `'auto'` pošlje `initialize` in nato poteče časovna omejitev z napako
  `RequestTimeout`. Podajte `{ timeout }` za `connect()` omejitev čakanja.

## Ni zajeto

**NEPREVERJENO:**

- **Linux in macOS.** Zbirka testov je bila izvedena samo v sistemu Windows. Vzorčni CI jo izvaja v
  Linuxu, vendar je še ni izvedel noben zagon CI.
- **Ponovni `-32022` popravljalni poskus.** preverja, ali odjemalec
  po poskusu z različico, ki jo podpirata oba, poskus ponovi enkrat `-32022`. Ta prenos tega ne počne, ker
  bi potreboval odjemalca, ki najprej ponudi neznano različico. Možnost
  `supportedProtocolVersions` SDK-ja bi to morda omogočala, vendar tega niso preizkusili.
- **`-32020` in `-32021` pri preizkusu.** Ker jih noben zamrznjeni vrstnik ne pošilja,
  ravnanja SDK-ja z njimi niso preizkusili.
- **Javni `npm ci`.** Zaklepna datoteka beleži notranji npm proxy, ki ga
  uporabljajo druge potrjene zaklepne datoteke. `npm ci` iz javnega registra niso
  izvedli.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->