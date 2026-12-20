# Bezdržavna jezgra u TypeScriptu

Ova je lekcija namijenjena specifikaciji [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučite suvremeno pregovaranje, metapodatke po pozivu, eksplicitne ručice i kružno
usmjeravanje. Pročitajte [lekciju i upozorenje o identitetu ograničenom samo na lokalno računalo](../../README.md)
prije pokretanja HTTP načina rada.

## Preduvjeti i postavljanje

Za standardni testni pokretač koristite Node.js 26.14.0 i Python 3.13.17.
U ovom direktoriju:

```powershell
npm ci
npm run build
```

Modularni klijent/poslužitelj/i osnovni paketi fiksirani su na verziju 2.4.0, Node adapter na
2.1.2, Zod na 4.6.7, a TypeScript na 6.0.3. Minimalna podržana verzija modularnog SDK-a
je 2.0.0; primjer koristi noviji cilj repozitorija.

To `cross-spawn` nadjačavanje fiksira commit izvornog izdanja 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, u skladu s konvencijom repozitorija
za zakrpanu ovisnost o pokretanju procesa u sustavu Windows. npm provjerava integritet arhive u
lock-datoteci; zaobilazno rješenje za TLS nije potrebno.

## Pokrenite

```powershell
npm run client
```

Klijent ispituje stvarni STDIO poslužitelj uz automatsko pregovaranje samo za moderne verzije.
Očekujte otkrivanje, nazive dvaju alata i rezultat koji sadrži `guide`.

Za HTTP ostavite ovaj poslužitelj pokrenutim:

```powershell
npm start -- --http
```

U drugom terminalu:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Očekujte `guide` u rezultatu. Testovi potvrđuju da se vraćena replika razlikuje
od replike pri stvaranju. Zaustavite poslužitelj pomoću Ctrl+C.

## Provjera

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Očekujte pet uspješnih testova iz `test_protocol.py`, zatim jedan uspješan test iz
zajedničkog `test_transcript.py`, kao i dva navedena alata. Testovi pokreću i zaustavljaju
vlastite poslužitelje. Podrijetlo API-ja i ograničenja dokaza opisani su u [lekciji](../../README.md#inspector-and-source-provenance).

## Zašto poslužitelj obavija STDIO transport

Specifikacija kaže da poslužitelj **MUST** odgovoriti na zahtjev s verzijom protokola koju
ne implementira, uz `UnsupportedProtocolVersionError` (`-32022`), te da
svaki zahtjev prihvaća ili odbija zasebno
([Dogovaranje verzije protokola](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
U SDK-u 2.4.0 `serveStdio` provjerava verziju samo pri otvaranju veze.
Nakon prvog modernog zahtjeva, prosljeđuje kasnije zahtjeve bez provjere.

`server.ts` stoga prosljeđuje mali `VersionCheckedStdio` transport do
`serveStdio`. Vraća `-32022` za svaki zahtjev koji navodi nepodržanu
verziju, a sve ostalo prosljeđuje. Bez njega ne uspijeva korak u zajedničkom transkriptu:
`unsupported-version` HTTP rukovatelj već provjerava svaki
zahtjev, pa mu nije potreban omotač. Kartica za migraciju
[TypeScripta](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
sadrži pojedinosti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->