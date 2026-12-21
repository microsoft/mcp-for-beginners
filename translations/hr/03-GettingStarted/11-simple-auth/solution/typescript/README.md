# Lokalno JWT autoriziranje

Ova je lekcija usklađena sa specifikacijom [MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pokrenite lokalni poslužitelj koji provjerava potpisani nastavni token i njegov opseg.

## Što ćete naučiti

Generirajte token, pozovite zaštićeni alat i istražite odbijanje zahtjeva zbog nedovoljnog opsega.

## Preduvjeti

Upotrijebite Node.js 26.14.0 LTS. Ova lokalna vježba s HS256 uči provjeri tokena i
provjeri opsega, a ne produkcijskom OAuthu. Nemojte ga javno izlagati niti ponovno upotrebljavati njegove
nastavne tokene.
Najprije proučite [lekciju o autentifikaciji](../../README.md) .

## Postavljanje i pokretanje

U ovom direktoriju instalirajte ovisnosti i izgradite projekt:

```sh
npm ci
npm run build
```

Generirajte tajnu za potpisivanje u PowerShellu, a zatim kratkotrajni token:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Generator pohranjuje token u zanemarenu `.env.token` datoteku, a da ga ne
ispisuje niti mijenja `.env`. Generiranje drugog tokena zamjenjuje `.env.token`.
Nemojte dijeliti token niti predavati datoteku u repozitorij. Ograničite pristup datoteci pomoću
dozvola operacijskog sustava. Token istječe nakon jednog sata.
Na sustavima POSIX generator postavlja dozvole samo za vlasnika prije zapisivanja,
čak i pri zamjeni postojeće datoteke. U sustavu Windows sami konfigurirajte ACL datoteke;
POSIX bitovi načina rada ne pružaju zaštitu ACL-ovima sustava Windows.
U drugom terminalu u ovom direktoriju pokrenite `npm run client`. Klijent čita
ovaj token i fiksno određuje `2026-07-28`;
poslužitelj pri svakom zahtjevu provjerava HS256, istek, izdavatelja, publiku, korisnika i `User.Read` opseg
pri svakom zahtjevu. Postavite isti `JWT_SECRET` pri ponovnom pokretanju poslužitelja.

Poslužitelj se povezuje na `127.0.0.1:8000/mcp`, odbacuje nepouzdane vrijednosti zaglavlja Host/i Origin,
a ne održava prijenose sesija. `process-files` prima svoj popis datoteka
izričito umjesto da pohranjuje skriveno stanje po sesijama. Klijent
prikazuje `Files processed: 3`: primjer prebrojava navedene nazive; ne
čita te datoteke. U `src/server.ts`promijenite obvezni opseg iz `User.Read`
u `User.Write`, ponovno izgradite projekt i pokrenite poslužitelj da biste vidjeli `403`. Kad završite, vratite izvorni
opseg i ponovno izgradite projekt.

## Pojmovi

JSON web-token (JWT) sadrži tvrdnje kao što su izdavatelj i publika.
HS256 potpisuje token zajedničkom tajnom; opseg označava dopuštenje.
Ova lokalna vježba nije OAuth autorizacijski poslužitelj.

## Otklanjanje poteškoća

Ako klijent ili skripta za provjeru tokena prijavi `Run npm run generate first`,
pokrenite `npm run generate` iz ovog direktorija da biste izradili `.env.token`, a zatim pokušajte ponovno.

Ako klijent primi `401`generirajte novi token s istim `JWT_SECRET`
koji upotrebljava pokrenuti poslužitelj. Ako je veza odbijena, provjerite radi li
poslužitelj.

## Pokretanje regresijskih testova

Pokrenite `npm test` iz ovog direktorija za regresijske testove generiranja tokena i datoteke tokena
. Zajednički paket za provjeru valjanosti JavaScripta također pokreće te testove.
Test dozvola POSIX-a preskače se u sustavu Windows i ne provjerava ACL-ove sustava Windows.

## Provjerite svoje razumijevanje

Omogućuje li valjan potpis sam po sebi pristup? Ne. Ovaj poslužitelj provjerava i
tvrdnje tokena te obvezni opseg.

## Sažetak

Poslužitelj provjerava potpis tokena, njegove tvrdnje i obvezni opseg.

## Što slijedi

Nastavite na [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->