# Višestruki ciklus zahtjev-odgovor u TypeScriptu

Ova lekcija cilja [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučite pomoćnike za tipizirano dohvaćanje, potpisano stanje, izričit korisnički unos i ponovni pokušaj
s novim ID-jem. Pročitajte [granice identiteta i ponovne reprodukcije](../../README.md#protect-continuation-state).

## Preduvjeti i postavljanje

Koristite Node.js 26.14.0 i Python 3.13.17 za testni pokretač iz standardne biblioteke.
U ovom direktoriju:

```powershell
npm ci
npm run build
```

Paketi modularnog klijenta//poslužitelja//core fiksirani su na 2.4.0, a adapter za Node na
2.1.2, Zod na 4.6.7 i TypeScript na 6.0.3. Minimalna podržana verzija modularnog SDK-a
je 2.0.0; ovaj primjer koristi noviji cilj repozitorija.

Postavka `cross-spawn` fiksira commit izdanja upstreama 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, slijedeći konvenciju repozitorija
za zakrpanu ovisnost za stvaranje procesa u sustavu Windows. npm provjerava
integritet arhive lockfilea; nije potrebno zaobilaziti TLS.

## Pokrenite

```powershell
npm run client
```

Očekujte `input_required: original request has ended`. Upišite `brief` kada
se to zatraži. Niz `complete:` content sadrži `brief note about MCP`.
Ponovite s `decline` ili `cancel`; očekujte rezultat pogreške bez napomene.

Za HTTP ostavite ovaj poslužitelj pokrenut:

```powershell
npm start -- --http
```

U drugom terminalu:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

Interakcija je ista. Zaustavite poslužitelj pomoću Ctrl+C.

## Provjerite

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Očekujte pet testova koji prolaze i `preview_note` alat. Testovi pokreću i zaustavljaju
vlastite poslužitelje. Inspector provjerava otkrivanje; testovi klijenta SDK-a provode
cijeli ciklus zahtjev-odgovor. Pogledajte [izvore API-ja i dokaze](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->