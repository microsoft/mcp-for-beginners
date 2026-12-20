# Lokalna autentikacija tokenom nositelja

Ova lekcija namijenjena je [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pokrenite lokalni poslužitelj zaštićen tokenom nositelja.

## Što ćete naučiti

Poslati token za potrebe poduke uz zahtjev i vidjeti kako se nevažeći token odbija.

## Preduvjeti

Koristite Node.js 26.14.0 LTS. Ovo je lokalna vjerodajnica za potrebe poduke, a ne
autorizacijski poslužitelj ni rješenje za autentikaciju namijenjeno produkciji. Za udaljena okruženja
potrebni su HTTPS i tijek autorizacije definiran specifikacijom.
Najprije proučite [lekciju o autentikaciji](../../../README.md) .

## Postavljanje i pokretanje

U ovom direktoriju instalirajte ovisnosti i izgradite primjer:

```sh
npm ci
npm run build
```

U PowerShellu generirajte nasumični token za potrebe poduke i pokrenite poslužitelj:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Privatno kopirajte prikazani token; nemojte ga pohranjivati u repozitorij ni dijeliti izlaz terminala.
U drugom terminalu PowerShella u ovom direktoriju postavite
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` i pokrenite
`npm run client`.
Fiksirani klijent otkriva poslužitelj i poziva `get-current-time`.
Izlaz prikazuje taj alat i uključuje trenutačno vrijeme u UTC-u; vrijeme se mijenja.
Poslužitelj se povezuje samo na `127.0.0.1:8000`, provjerava Host i Origin te provjerava valjanost
vjerodajnice nositelja pri svakom zahtjevu. Ne stvara MCP sesiju.

Promijenite vrijednost okruženja klijenta da biste provjerili `401 Unauthorized`. Nedostajuće
vjerodajnice i vjerodajnice bez prefiksa `Bearer` također se odbijaju.

## Pojmovi

Vjerodajnica nositelja daje pristup svakome tko je predoči. Čuvajte je u tajnosti.
Ovaj primjer uspoređuje lokalni token; ne izdaje niti provjerava OAuth tokene.

## Otklanjanje poteškoća

Ako se klijent ne može povezati, provjerite radi li poslužitelj i dalje, koriste li oba
terminala isti token i koristi li neki drugi proces priključak 8000.

## Provjerite svoje razumijevanje

Je li token za potrebe poduke produkcijska implementacija OAutha? Ne. Ovaj primjer
koristi lokalnu vjerodajnicu nositelja i ne implementira autorizacijski poslužitelj.

## Sažetak

Klijent uz svaki zahtjev poslužitelju šalje lokalni token za potrebe poduke.

## Što slijedi

Nastavite s [rješenjem za autentikaciju](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->