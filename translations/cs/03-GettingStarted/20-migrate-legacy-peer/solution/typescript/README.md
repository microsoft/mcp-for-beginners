# Test starého protějšku v TypeScriptu

> Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto je TypeScriptová verze cvičení lekce se starým/a moderním protějškem.
Oficiálního klienta TypeScriptu připojíte ke stejným zmrazeným protějškům jako
[řešení v Pythonu](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) a pak z komunikace prokážete, která revize protokolu
se použila. Testy ukazují, kdy SDK 2.4.0 přejde na 2025-11-25, kdy
připojení odmítne a jak zajistit, aby se tiché snížení verze projevilo jako chyba.

Nejprve si přečtěte [lekci](../../README.md) a
[kartu migrace TypeScriptu](../../cards/typescript.md) . Vysvětlují
pravidla, která tato sada testuje.

## Co budete potřebovat

- Node.js 26.14.0.
- Python 3.10 nebo novější ve vašem `PATH` jako `python`. Protějšky používají pouze standardní knihovnu Pythonu, takže pro ně nemusíte nic instalovat. Pokud se váš interpret jmenuje
  pro něj nemusíte nic instalovat. Pokud se váš interpret jmenuje
  n `python3`nastavte `PYTHON=python3` před spuštěním
  testů.

Klient je `@modelcontextprotocol/client` připnutý na verzi 2.4.0. TypeScript je
připnutý na verzi 6.0.3 a `@types/node` na verzi 26.0.0. Přepsání `cross-spawn` připíná
revizi upstreamového vydání 7.1.1 podle `f408280b07671b1c24d22c7282259016da80403a`,
stejné konvence repozitáře, kterou používá [řešení se stavovým jádrem](../../../17-stateless-core/solution/typescript/README.md)
. npm ověřuje integritu archivu v souboru lock.

## Spuštění testů

V této složce spusťte:

```powershell
npm ci
npm run build
npm test
```

Očekávejte `tests 30`, `pass 30` a `fail 0` za méně než 15 sekund. Každý test
spustí vlastní proces protějšku a po skončení testu jej ukončí.

## Jak sada funguje

Testy neobsahují server MCP. Spouštějí protějšky v Pythonu z
`../python` pomocí `python <peer>.py`:

| Protějšek | Co to je |
| --- | --- |
| `auth_error_peer.py` | Přísný server stdio pro verzi 2026-07-28. `get_forecast` vyžaduje `WEATHER_TOKEN=let-me-in`nebo vrátí `-32010`. Odpovídá `initialize` pomocí `-32022`. |
| `legacy_peer.py` | Zmrazený server stdio pro verzi 2025-11-25. `--discover-error` zvolí, jak odpoví `server/discover`. |
| `broken_peer.py` | Nečinný protějšek, který mlčí nebo zapisuje nesmysly. |
| `http_peer.py` | Zmrazený server Streamable HTTP pro verzi 2025-11-25, který odpovídá `server/discover` stavovým kódem 400, 401 nebo 403. |

Pomocné funkce v `src` zajišťují práci laboratoře:

- `trace.ts` zaznamenává každou zprávu JSON-RPC přes stdio (`recordTransport`) nebo
  HTTP (`recordingFetch`). `proveRevision()` určuje pouze podle trasování
  která revize se použila. `requireModern()` vyvolá výjimku `SilentDowngradeError` pokud
  trasování neukazuje úspěšné `server/discover` a každý pozdější požadavek
  neobsahuje `2026-07-28` v `_meta`. Použijte to jako pojistku v CI.
- `peers.ts` spouští protějšky. `InPlaceStdioClientTransport` je prázdná
  podtřída `StdioClientTransport`. SDK 2.4.0 spouští sondu stdio pouze pro základní třídu v
  krátce žijícím sourozeneckém procesu, takže podtřída ponechá
  sondu v procesu relace, kde ji trasování může zaznamenat.
- `outcomes.ts` hlásí `unsupported` situaci, kdy protějšek neoznamuje
  schopnost ani neuvádí nástroj, aniž by odeslalo požadavek. Hlásí
  `failed` situaci, kdy byl požadavek odeslán a selhal.
- `policy.ts` obsahuje pravidlo oprávnění laboratoře popsané v
  [Pozorované chování SDK](#observed-sdk-behavior).

## Co každý test prokazuje

Názvy testů jsou uvedeny jako `suite > test`.

| Test | Co prokazuje | Pravidlo |
| --- | --- | --- |
| protějšek 2026-07-28 v automatickém režimu > zjistí verzi 2026-07-28, nikdy neodešle initialize a získá obsah se strukturou odpovídající schématu | `mode: 'auto'` vrátí `getProtocolEra() === 'modern'` a `2026-07-28`. Trasování je `server/discover`, `tools/list`, `tools/call`, každý požadavek obsahuje `2026-07-28` v `_meta`a `requireModern()` projde. | stdio: klient pro obě éry "**BY MĚL** před odesláním jakéhokoli jiného požadavku provést sondu pomocí `server/discover` " ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| protějšek 2026-07-28 v automatickém režimu > sonduje v sourozeneckém procesu pomocí základního StdioClientTransport, takže trasování relace nemůže prokázat éru | U základního `StdioClientTransport`začíná trasování relace od `tools/list`, takže `proveRevision()` říká `unproven` a `requireModern()` vyvolá výjimku, přestože `getProtocolEra()` říká `modern`. | Procvičení: prokažte éru záznamem komunikace |
| protějšek 2025-11-25 v automatickém režimu > přejde k initialize, když server při/zjišťování vrátí chybu method-not-found, invalid-params, výsledek definovaný implementací nebo prázdný výsledek (ve 4 testech) | `-32601`, `-32602`, `-32000` a prázdný výsledek způsobí přechod na `initialize` v `2025-11-25`. Volání přesto funguje a `requireModern()` vyvolá výjimku. | stdio: „Přechod na starší verzi **NESMÍ** záviset na jednom konkrétním chybovém kódu“ |
| protějšek 2025-11-25 v automatickém režimu > ukazuje initialize, ale nikoli sondu, když základní StdioClientTransport sonduje v sourozeneckém procesu | Při použití sourozenecké sondy trasování relace ukazuje `initialize` a `notifications/initialized` ale žádné `server/discover`. | Procvičení jako výše |
| tiché snížení verze způsobí selhání > režim pin odmítne protějšek 2025-11-25 ještě před initialize | `{ pin: '2026-07-28' }` odmítne s kódem `SdkError` chyby `EraNegotiationFailed`. Odesláno bylo pouze `server/discover` to. | [Správa verzí](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): moderní klient vůči staršímu serveru: „Klienti by na stdio **MĚLI** nejprve odeslat `server/discover` kvůli deterministickému selhání“ |
| tiché snížení verze způsobí selhání > režim pin se sourozeneckou sondou nikdy nespustí vlastní proces relace | Při použití sourozenecké sondy režim pin selže dříve, než proces relace cokoli odešle. | Správa verzí, jako výše |
| tiché snížení verze způsobí selhání > výchozí režim komunikuje s verzí 2025-11-25 bez sondy a pojistka trasování to zachytí | Výchozí režim (`'legacy'`) odešle `initialize` nejprve a připojí se k verzi `2025-11-25`, přičemž volání funguje. Všimne si toho pouze `requireModern()` . | Procvičení: pojistka trasování v laboratoři |
| tiché snížení verze způsobí selhání > výchozí režim hlasitě selže vůči protějšku podporujícímu pouze verzi 2026-07-28 | Přísný protějšek odmítne `initialize` pomocí `UnsupportedProtocolVersionError` (`-32022`) a `supported: ['2026-07-28']`, takže `connect()` odmítne připojení. | [Správa verzí](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): starší klient vůči modernímu serveru selže a chybový kód určuje implementace. Server podporující pouze moderní verze "**BY MĚL** v každé chybové odpovědi uvést podporované verze protokolu pro požadavek `initialize` " |
| protějšek, který na sondu nikdy neodpoví > se při práci přes stdio po uplynutí 500ms časového limitu sondy v automatickém režimu považuje za starší | Pokud nepřijde odpověď do `probe.timeoutMs` přejde se k `initialize`. | stdio: „neodpoví v přiměřeném časovém limitu: server je starší“ |
| protějšek, který na sondu nikdy neodpoví > v režimu pin selže místo přechodu na starší verzi | Stejné mlčení vede v režimu pin k odmítnutí s `EraNegotiationFailed` . | Správa verzí jako výše: deterministické selhání |
| protějšek, který na sondu nikdy neodpoví > selže v rámci stanoveného limitu, pokud je protějšek mrtvý (nečinný nebo zapisuje nesmysly) | Mrtvý protějšek je odmítnut s `SdkError` kódem `RequestTimeout` během časových limitů sondy a požadavku. Trasování zůstává `unproven`. | Procvičení: omezte čekání časovým limitem |
| ověřování nikdy neurčuje éru přes Streamable HTTP > odpověď 401 na sondu odmítne připojení() a nikdy neodešle initialize | Odpověď 401 je odmítnuta s `SdkHttpError` kódem `ClientHttpAuthentication`, stav 401. Jedinou výměnou přes HTTP je sonda. | Procvičení: odpovědi 401 a 403 pocházejí z [autorizace](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nikoli ze správy verzí |
| ověřování nikdy neurčuje éru přes Streamable HTTP > odpověď 403 s insufficient_scope se projeví jako InsufficientScopeError a nikdy neodešle initialize | Odpověď 403 s `WWW-Authenticate: Bearer error="insufficient_scope"` je odmítnuta s `InsufficientScopeError`, což není `SdkError`. Žádný `initialize`. | Stejné jako výše |
| ověřování nikdy neurčuje éru přes Streamable HTTP > samotná odpověď 403 na sondu je odmítnuta jako ClientHttpForbidden | Odpověď 403 bez této hlavičky je odmítnuta s `SdkHttpError` kódem `ClientHttpForbidden`. Test odpovídá na sondu pomocí místního `fetch` stubového serveru. | Stejné jako výše |
| výpadek není důkazem éry přes Streamable HTTP > odpověď 500 na sondu je odmítnuta jako EraNegotiationFailed | Odpověď 500 je odmítnuta s `SdkHttpError` kódem `EraNegotiationFailed`, stav 500. Používá stubový server. | Procvičení: výpadek není důkazem éry |
| výpadek není důkazem éry přes Streamable HTTP > neodpovězení v časovém limitu sondy je odmítnuto jako RequestTimeout | Zavěšená sonda je odmítnuta s `SdkError` kódem `RequestTimeout` přes HTTP. Nedojde k přechodu na starší verzi. Používá stubový server. | Stejné jako výše |
| prázdná odpověď 400 na sondu > v automatickém režimu přejde na verzi 2025-11-25 | Prázdná odpověď 400 způsobí přechod na `initialize`, pak `tools/list` a `tools/call` fungují. | Streamable HTTP: při odpovědi 400 by klient "**MĚL** zkontrolovat tělo odpovědi“; prázdné tělo znamená „přejít na `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| prázdná odpověď 400 na sondu > v režimu pin selže místo přechodu na starší verzi | Stejná odpověď 400 je v režimu pin odmítnuta s `EraNegotiationFailed` . | Stejné jako výše |
| nepodporováno neznamená selhání > oznámí chybějící schopnost a chybějící nástroj jako nepodporované, aniž by je odeslalo | `resources` a `get_alerts` jsou `unsupported`. Ani `resources/list` ani `tools/call` nejsou odeslány. | Procvičení: nepodporované a neúspěšné vyžadují odlišné opravy |
| chyba oprávnění znamená selhání, nikdy přechod na starší verzi > zamítnuté volání tools/selže a relace zůstane na verzi 2026-07-28 | `-32010` na `tools/call` je `failed`, éra zůstane `modern`a žádné `initialize` není odesláno. S tokenem je volání `ok`. | Procvičení: opravte přihlašovací údaje, nikdy nepřecházejte na starší verzi |
| chyba oprávnění znamená selhání, nikdy přechod na starší verzi > automatický režim SDK 2.4.0 považuje zamítnutou sondu stdio za starší verzi a odešle initialize | S `--guard-discover`sonda obdrží `-32010`a `'auto'` přesto odešle `initialize` . Zaznamenává chování SDK. | stdio, doslovně: „jakákoli jiná chyba ... server je starší“ |
| chyba oprávnění znamená selhání, nikdy přechod na starší verzi > pojistka laboratoře zastaví zamítnutou sondu stdio před odesláním initialize | `refusePermissionFallback()` odmítne `connect()` pomocí `PermissionDeniedError` ještě před odesláním `initialize` . | Procvičení: záměrná odchylka laboratoře od doslovného znění |
| chyba oprávnění znamená selhání, nikdy přechod na starší verzi > režim pin také zastaví zamítnutou sondu stdio před odesláním initialize | Režim pin odmítne připojení s `EraNegotiationFailed`a odesláno bylo pouze `server/discover` . | Správa verzí jako výše: deterministické selhání |
| strukturovaný obsah, který neodpovídá výstupnímu schématu > klient odmítne a nahlásí jako neúspěšný (modern, legacy) | Pomocí `--bad-output`, `callTool()` vyvolá chybu `ProtocolError` `-32602` „Strukturovaný obsah neodpovídá výstupnímu schématu“, v obou érách. Chybný obsah je na přenosové vrstvě, takže nástroj skutečně běžel. | [Nástroje](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): „Servery **MUSÍ** poskytovat strukturované výsledky odpovídající tomuto schématu“ a „klienti **BY MĚLI** ověřovat strukturované výsledky podle tohoto schématu“ |
| strukturovaný obsah, který neodpovídá výstupnímu schématu > SDK 2.4.0 nekontroluje, když callTool() běží před listTools() | Bez dřívějšího `listTools()`, `callTool()` vrátí chybný obsah bez chyby. Zaznamenává chování SDK. | Stejné jako výše |

## Pozorované chování SDK

Tyto poznatky pocházejí z testovacích běhů dne 2026-12-05 se SDK 2.4.0, Node.js 26.14.0
a Pythonem 3.13.14 ve Windows.

- **Sonda stdio běží v sourozeneckém procesu.** Základní
  `StdioClientTransport` sonduje v krátkodobém druhém procesu, takže vaše
  stopa relace nikdy nezobrazuje `server/discover`Použijte podtřídu, například
  `InPlaceStdioClientTransport`pokud potřebujete sondu ve stejné stopě.
- **Autentizace přes HTTP nikdy neurčuje éru.** 401 vrací
  `SdkHttpError(ClientHttpAuthentication)` a samotná 403 vrací
  `SdkHttpError(ClientHttpForbidden)`403 s
  `error="insufficient_scope"` vrací `InsufficientScopeError` místo toho: cesta
  pro navýšení scope v transportní vrstvě ji vyvolá, pokud jste nenakonfigurovali
  poskytovatele OAuth a chyba se dostane `connect()` beze změny. Zachyťte obě, pokud
  obsluhujete 403. Python SDK 2.3.0 při samotné 401 provede fallback; TypeScript SDK
  2.4.0 ne.
- **Chyba oprávnění při sondě stdio vybírá éru.** `'auto'`
  považuje `-32010` za jakoukoli jinou nerozpoznanou chybu a odešle `initialize`.
  To odpovídá doslovnému znění pravidla pro stdio, ale skrývá to skutečný problém.
  Použijte režim pin nebo ochranný prvek, například `refusePermissionFallback()`.
- **Ověření výstupu vyžaduje zahřátou cache.** `callTool()` kontroluje
  `structuredContent` podle `outputSchema` uložené v cache při dřívějším
  `listTools()`, v obou érách. Bez tohoto volání ověření neprovádí. Proto
  je důvod, proč `tryTool()` nejprve vypíše nástroje.
- **Nereagující protějšek stdio dospěje k `initialize`.** Ticho na sondě stdio
  znamená legacy, takže `'auto'` odešle `initialize` a pak vyprší časový limit s
  `RequestTimeout`Předejte `{ timeout }` pro `connect()` pro omezení čekání.

## Nepokryto

**NEOVĚŘENO:**

- **Linux a macOS.** Sada testů běžela pouze ve Windows. Ukázkové CI ji spouští v systému
  Linux, ale žádné spuštění CI ji zatím neprovedlo.
- **Opakovaný `-32022` opravný pokus.** kontroluje, že klient
  jednou opakuje pokus s verzí podporovanou oběma stranami po `-32022`. Tento port to nedělá, protože
  by to vyžadovalo klienta, který nejprve nabídne neznámou verzi. Možnost
  `supportedProtocolVersions` v SDK by to možná umožňovala, ale nebylo to vyzkoušeno.
- **`-32020` a `-32021` na sondě.** Žádný simulovaný protějšek je neposílá, takže
  zpracování ze strany SDK nebylo otestováno.
- **Veřejný `npm ci`.** Zamykací soubor zaznamenává interní npm proxy, kterou používají
  ostatní commitované zamykací soubory. `npm ci` z veřejného registru nebylo
  spuštěno.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->