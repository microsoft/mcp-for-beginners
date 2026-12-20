# Vježba sa zastarjelim peerom u TypeScriptu

> Ova lekcija cilja na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ovo je TypeScript verzija lekcijine vježbe sa zastarjelim peerom/i modernim peerom.
Povezujete službeni TypeScript klijent s istim zamrznutim peerovima koje
[rješenje u Pythonu](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) koristi, a zatim iz prometa dokazujete koja je revizija protokola korištena.
Testovi pokazuju gdje se SDK 2.4.0 vraća na 2025-11-25, gdje
odbija povezivanje i kako osigurati da tiha degradacija ne prođe neopaženo.

Najprije pročitajte [lekciju](../../README.md) i
[karticu za migraciju TypeScripta](../../cards/typescript.md) . U njima su objašnjena
pravila koja ovaj paket testova provjerava.

## Što vam je potrebno

- Node.js 26.14.0.
- Python 3.10 ili noviji na vašem `PATH` kao `python`. Peerovi koriste samo
  standardnu biblioteku Pythona pa za njih ne morate ništa instalirati. Ako se vaš
  tumač `python3`zove `PYTHON=python3` prije pokretanja
  testova.

Klijent je `@modelcontextprotocol/client` zaključan na verziju 2.4.0. TypeScript je
zaključan na verziju 6.0.3, a `@types/node` na verziju 26.0.0. Nadjačavanje `cross-spawn` zaključava
izdanje uzvodnog repozitorija 7.1.1 na konkretni commit, `f408280b07671b1c24d22c7282259016da80403a`,
prema istoj konvenciji repozitorija koju koristi [rješenje sa stateless jezgrom](../../../17-stateless-core/solution/typescript/README.md)
. npm provjerava integritet arhive u datoteci lock.

## Pokretanje testova

Iz ove mape pokrenite:

```powershell
npm ci
npm run build
npm test
```

Očekujte da će `tests 30`, `pass 30` i `fail 0` završiti za manje od 15 sekundi. Svaki test
pokreće vlastiti proces peera i zaustavlja ga po završetku testa.

## Kako paket testova funkcionira

Testovi ne uključuju MCP poslužitelj. Pokreću Python peerove iz
`../python` s `python <peer>.py`:

| Peer | Opis |
| --- | --- |
| `auth_error_peer.py` | Strogi stdio poslužitelj za 2026-07-28. `get_forecast` zahtijeva `WEATHER_TOKEN=let-me-in`, inače vraća `-32010`. Odgovara `initialize` s `-32022`. |
| `legacy_peer.py` | Zamrznuti stdio poslužitelj za 2025-11-25. `--discover-error` Odabire način odgovaranja `server/discover`. |
| `broken_peer.py` | Mrtvi peer koji šuti ili šalje besmislice. |
| `http_peer.py` | Zamrznuti Streamable HTTP poslužitelj za 2025-11-25 koji odgovara `server/discover` statusom 400, 401 ili 403. |

Pomoćne funkcije u `src` obavljaju posao laboratorijske vježbe:

- `trace.ts` bilježi svaku poruku JSON-RPC-a, preko stdioa (`recordTransport`) ili
  HTTP-a (`recordingFetch`). `proveRevision()` određuje samo na temelju traga
  koja je revizija protokola korištena. `requireModern()` izbacuje iznimku `SilentDowngradeError` osim ako
  trag ne pokazuje uspješan `server/discover` i svaki kasniji zahtjev
  sadrži `2026-07-28` u `_meta`. Koristite ga kao provjeru u CI-ju.
- `peers.ts` pokreće peerove. `InPlaceStdioClientTransport` prazna je
  podklasa od `StdioClientTransport`. SDK 2.4.0 pokreće stdio provjeru u zasebnom kratkotrajnom procesu samo za osnovnu klasu, pa podklasa zadržava
  provjeru u procesu sesije, gdje je trag može zabilježiti.
  izvješćuje
- `outcomes.ts` kada peer ne oglašava `unsupported` mogućnost ili ne navodi alat, a da ne šalje zahtjev. Izvješćuje
  kada je zahtjev poslan i nije uspio.
  `failed` sadrži pravilo dopuštenja laboratorijske vježbe, opisano u
- `policy.ts` Ponašanje SDK-a opaženo u praksi
  [Što svaki test dokazuje](#observed-sdk-behavior).

## Nazivi testova prikazani su kao

Test `suite > test`.

| Što dokazuje | Pravilo | peer za 2026-07-28 u automatskom načinu rada |
| --- | --- | --- |
| otkriva 2026-07-28, nikad ne šalje initialize i dobiva strukturirani sadržaj koji odgovara shemi > vraća | `mode: 'auto'` i `getProtocolEra() === 'modern'` . Trag je `2026-07-28`, svaki zahtjev sadrži `server/discover`, `tools/list`, `tools/call`u `2026-07-28` , a `_meta`prolazi. `requireModern()` stdio: klijent s podrškom za obje generacije | TREBA "**provjeriti s** prije slanja bilo kojeg drugog zahtjeva" `server/discover` stdio ([peer za 2026-07-28 u automatskom načinu rada](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| provjerava u zasebnom procesu pomoću osnovnog StdioClientTransporta, pa trag sesije ne može dokazati generaciju protokola > S osnovnim | , trag sesije počinje od `StdioClientTransport`, pa `tools/list`kaže `proveRevision()` i izbacuje iznimku, iako `unproven` kaže `requireModern()` Vježba: dokažite generaciju protokola na temelju snimljenog prometa `getProtocolEra()` peer za 2025-11-25 u automatskom načinu rada `modern`. | vraća se na initialize kada metoda server |
| discovery vrati method-not-found, invalid-params, pogrešku koju određuje implementacija ili prazan rezultat > 4 testa/i prazan rezultat vraćaju se na (pri) | `-32601`, `-32602`, `-32000` . Poziv ipak funkcionira, a `initialize` izbacuje iznimku. `2025-11-25`stdio: „Rezervni postupak `requireModern()` NE SMIJE | biti vezan uz jedan određeni kôd pogreške” **peer za 2025-11-25 u automatskom načinu rada** prikazuje initialize, ali ne i provjeru kada osnovni StdioClientTransport provjerava u zasebnom procesu |
| Uz provjeru u zasebnom procesu trag sesije prikazuje > i | bez `initialize` Vježba, kao gore `notifications/initialized` tiha degradacija ne prolazi `server/discover`. | način rada s fiksnom verzijom odbija peer za 2025-11-25 prije initialize |
| odbija s > kodom | `{ pin: '2026-07-28' }` . Poslan je samo `SdkError` tiha degradacija ne prolazi `EraNegotiationFailed`u načinu rada s provjerom u zasebnom procesu nikad se ne pokreće vlastiti proces sesije `server/discover` Uz provjeru u zasebnom procesu način rada s fiksnom verzijom ne uspijeva prije nego što proces sesije išta pošalje. | [Upravljanje verzijama, kao gore](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)tiha degradacija ne prolazi **zadani način rada koristi 2025-11-25 bez provjere, a provjera traga to otkriva** Zadani način rada `server/discover` najprije šalje |
| , povezuje se na > i poziv funkcionira. To primjećuje samo | Vježba: provjera traga u laboratorijskoj vježbi | tiha degradacija ne prolazi |
| zadani način rada glasno ne uspijeva s peerom koji podržava samo 2026-07-28 > Strogi peer odbija | s (`'legacy'`) i `initialize` , pa `2025-11-25`odbija. `requireModern()` Upravljanje verzijama: naslijeđeni klijent ne radi s modernim poslužiteljem, a kôd pogreške određuje implementacija. Poslužitelj koji podržava samo modernu verziju | TREBA |
| navesti verzije protokola koje podržava u svakoj pogrešci koju vrati na zahtjev > peer koji nikad ne odgovara na provjeru | smatra se naslijeđenim na stdio sučelju nakon isteka vremena od 500 ms za provjeru u automatskom načinu rada `initialize` Ako nema odgovora unutar `UnsupportedProtocolVersionError` (`-32022`) vraća se na `supported: ['2026-07-28']`stdio: „ne odgovara unutar razumnog vremenskog ograničenja: poslužitelj je naslijeđeni” `connect()` peer koji nikad ne odgovara na provjeru | [u načinu rada s fiksnom verzijom ne uspijeva umjesto da se vrati na stariju verziju](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)Ista tišina uzrokuje odbijanje s "**u načinu rada s fiksnom verzijom.** Upravljanje verzijama, kao gore: pouzdano ne uspjeti `initialize` peer koji nikad ne odgovara na provjeru |
| ne uspijeva unutar zadanog vremena kada je peer nedostupan > tih ili šalje besmislice | Nedostupan peer odbija zahtjev s `probe.timeoutMs` kodom `initialize`. | unutar vremenskih ograničenja za provjeru i zahtjev. Trag ostaje |
| Vježba: ograničite čekanje za svaku operaciju > autentikacija nikad ne odabire generaciju protokola preko Streamable HTTP-a | odbijanje s 401 na provjeri prekida povezivanje `EraNegotiationFailed` i nikad ne šalje initialize | Odbijanje s 401 vraća |
| kôd > , status 401. Jedina HTTP razmjena je provjera. (Vježba: 401 i 403 potječu od) | autorizacije `SdkError` , a ne od upravljanja verzijama `RequestTimeout` autentikacija nikad ne odabire generaciju protokola preko Streamable HTTP-a `unproven`. | 403 s |
| prosljeđuje se kao InsufficientScopeError i nikad ne šalje initialize > 403 s() odbija se s | , što nije `SdkHttpError` . Nema `ClientHttpAuthentication`Isto kao gore | autentikacija nikad ne odabire generaciju protokola preko Streamable HTTP-a [goli 403 na provjeri odbija se s ClientHttpForbidden](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)403 bez tog zaglavlja odbija se s |
| kodom > . Test odgovara na provjeru pomoću lokalnog insufficient_scope zamjenskog objekta. | Isto kao gore `WWW-Authenticate: Bearer error="insufficient_scope"` prekid usluge nije dokaz o generaciji protokola preko Streamable HTTP-a `InsufficientScopeError`500 na provjeri odbija se s EraNegotiationFailed `SdkError`500 se odbija s `initialize`. | kodom |
| , status 500. Koristi zamjenski objekt. > Vježba: prekid usluge nije dokaz o generaciji protokola | prekid usluge nije dokaz o generaciji protokola preko Streamable HTTP-a `SdkHttpError` izostanak odgovora unutar vremenskog ograničenja provjere odbija se s RequestTimeout `ClientHttpForbidden`Obustavljena provjera odbija se s `fetch` kodom | preko HTTP-a. Ne vraća se na stariju verziju. Koristi zamjenski objekt. |
| Isto kao gore > prazan 400 na provjeri | u automatskom načinu rada vraća se na 2025-11-25 `SdkHttpError` Prazan 400 vraća se na `EraNegotiationFailed`, a zatim | i |
| funkcioniraju. > Streamable HTTP: pri odgovoru 400 klijent | TREBA `SdkError` pregledati tijelo odgovora”; prazno tijelo znači „vrati se na `RequestTimeout` Streamable HTTP | prazan 400 na provjeri |
| u načinu rada s fiksnom verzijom ne uspijeva umjesto da se vrati na stariju verziju > Isti odgovor 400 odbija se s | u načinu rada s fiksnom verzijom. `initialize`Isto kao gore `tools/list` nepodržano nije isto što i neuspješno `tools/call` prijavljuje nedostajuću mogućnost i nedostajući alat kao nepodržane, a da ih ne šalje | i "**su** . Ne šalje se ni `initialize`" ([ni](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| Vježba: za nepodržano i neuspješno potrebna su različita rješenja > pogreška dopuštenja znači neuspjeh, nikad degradaciju | zabranjeni poziv tools `EraNegotiationFailed` neuspješan je, a sesija ostaje na 2026-07-28 | na |
| je > , generacija protokola ostaje | `resources` , a zahtjev `get_alerts` se ne šalje. Uz token poziv je `unsupported`Vježba: ispravite vjerodajnice, nemojte degradirati verziju `resources/list` pogreška dopuštenja znači neuspjeh, nikad degradaciju `tools/call` automatski način rada u SDK-u 2.4.0 tumači odbijenu stdio provjeru kao naslijeđenu i šalje initialize | Uz |
| provjera se odbija s > , a/ipak šalje | `-32010` . Bilježi ponašanje SDK-a. `tools/call` stdio, doslovno prema specifikaciji: „svaka druga pogreška ... poslužitelj je naslijeđeni” `failed`pogreška dopuštenja znači neuspjeh, nikad degradaciju `modern`zaštitna provjera laboratorijske vježbe zaustavlja odbijenu stdio provjeru prije initialize `initialize` odbija `ok`. | s |
| prije slanja > . | Vježba: namjerno odstupanje laboratorijske vježbe od doslovnog tumačenja `--guard-discover`pogreška dopuštenja znači neuspjeh, nikad degradaciju `-32010`način rada s fiksnom verzijom također zaustavlja odbijenu stdio provjeru prije initialize `'auto'` Način rada s fiksnom verzijom odbija s `initialize` , a poslan je samo | . |
| Upravljanje verzijama, kao gore: pouzdano ne uspjeti > pogreška dopuštenja znači neuspjeh, nikad degradaciju | `refusePermissionFallback()` SDK 2.4.0 u automatskom načinu rada bilježi odbijenu stdio provjeru kao naslijeđenu i šalje initialize `connect()` Uz `PermissionDeniedError` provjera dobiva `initialize` , a | šalje |
| unatoč tome. Bilježi ponašanje SDK-a. > stdio, doslovno prema specifikaciji: „svaka druga pogreška ... poslužitelj je naslijeđeni” | pogreška dopuštenja znači neuspjeh, nikad degradaciju `EraNegotiationFailed`zaštitna provjera laboratorijske vježbe zaustavlja odbijenu stdio provjeru prije initialize `server/discover` odbija se | s |
| strukturirani sadržaj koji ne odgovara izlaznoj shemi > klijent odbacuje i prijavljuje kao neuspješan (moderni, naslijeđeni) | Uz `--bad-output`, `callTool()` izbacuje `ProtocolError` `-32602` „Strukturirani sadržaj ne odgovara izlaznoj shemi alata”, u oba načina. Neispravan sadržaj nalazi se na žici, dakle alat se izvršio. | [Alati](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): „Poslužitelji **MORAJU** pružati strukturirane rezultate koji su u skladu s ovom shemom” i „Klijenti **TREBALI BI** provjeravati strukturirane rezultate u odnosu na ovu shemu” |
| strukturirani sadržaj koji ne odgovara izlaznoj shemi > SDK 2.4.0 ne provjerava kada se poziv callTool() izvršava prije poziva listTools() | Bez prethodnog `listTools()`, `callTool()` vraća neispravan sadržaj bez pogreške. Bilježi ponašanje SDK-a. | Isto kao gore |

## Uočeno ponašanje SDK-a

Ovi rezultati dobiveni su testiranjima 2026-12-05 sa SDK-om 2.4.0 i Node.jsom 26.14.0
te Pythonom 3.13.14 u sustavu Windows.

- **Provjera stdio-a izvodi se u zasebnom procesu.** Osnovna klasa
  `StdioClientTransport` provjerava u kratkotrajnom drugom procesu, pa se u tragu vaše
  sesije nikad ne prikazuje `server/discover`. Upotrijebite podklasu, kao što je
  `InPlaceStdioClientTransport`, ako želite da se provjera prikaže u istom tragu.
- **Autentifikacija putem HTTP-a nikad ne odabire način.** Odgovor 401 daje
  `SdkHttpError(ClientHttpAuthentication)` a običan odgovor 403 daje
  `SdkHttpError(ClientHttpForbidden)`. Odgovor 403 s
  `error="insufficient_scope"` daje `InsufficientScopeError` umjesto toga:
  transportni put za podizanje razine opsega izbacuje tu pogrešku ako niste konfigurirali pružatelja
  OAuth, a pogreška stiže do `connect()` neizmijenjena. Uhvatite obje pogreške ako
  obrađujete odgovor 403. Python SDK 2.3.0 vraća se na prethodno ponašanje za običan odgovor 401; TypeScript SDK
  2.4.0 to ne čini.
- **Pogreška dopuštenja u provjeri stdio-a ipak odabire način.** `'auto'`
  tretira `-32010` kao bilo koju drugu neprepoznatu pogrešku i šalje `initialize`.
  To je u skladu s doslovnim pravilom za stdio, ali skriva stvarni problem.
  Upotrijebite način fiksiranja verzije ili zaštitni uvjet poput `refusePermissionFallback()`.
- **Provjera izlaza zahtijeva zagrijanu predmemoriju.** `callTool()` provjerava
  `structuredContent` u odnosu na `outputSchema` spremljenu u predmemoriju prethodnim pozivom
  `listTools()`, u oba načina. Bez tog poziva ne provodi provjeru. Zato
  upravo `tryTool()` prvo dohvaća popis alata.
- **Nedostupan stdio peer dolazi do `initialize`.** Šutnja tijekom stdio provjere
  znači naslijeđeni način, pa `'auto'` šalje `initialize` i zatim istječe uz
  `RequestTimeout`u `{ timeout }` kako bi `connect()` ograničili to čekanje.

## Nije obuhvaćeno

**NEPROVJERENO:**

- **Linux i macOS.** Skup testova pokrenut je samo u sustavu Windows. Primjer CI-ja pokreće ga na
  Linuxu, a nijedno pokretanje CI-ja još ga nije izvršilo.
- **Povratni `-32022` pokušaj ispravka.** provjerava da klijent
  ponovno pokuša jednom uz zajedničku verziju nakon `-32022`. Ova inačica to ne čini jer
  za to bi bio potreban klijent koji najprije nudi nepoznatu verziju. Opcija SDK-a
  `supportedProtocolVersions` možda bi to omogućila, ali to nije isprobano.
- **`-32020` i `-32021` tijekom provjere.** Nijedan zamrznuti peer ih ne šalje, stoga
  nije ispitano kako ih SDK obrađuje.
- **Javni `npm ci`.** datoteka lockfile bilježi interni npm proxy koji koriste
  druge predane datoteke lockfile. `npm ci` iz javnog registra nije
  pokrenuto.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->