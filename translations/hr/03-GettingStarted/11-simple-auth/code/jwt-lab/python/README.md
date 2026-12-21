# Upoznajte potpisane JWT tvrdnje

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Potpišite i provjerite lokalni nastavni token bez pokretanja MCP poslužitelja.

## Što ćete naučiti

Prepoznati uobičajene JWT tvrdnje i objasniti što se provjerava potpisom.

## Preduvjeti

Upotrijebite CPython **3.13.17** i **PyJWT[crypto]==2.15.1**.
U okolnim primjerima MCP-a upotrebljava se **mcp==2.3.0**; ovaj laboratorij s preduvjetima ne
poslužuje MCP krajnju točku.

## Postavljanje i pokretanje

Iz ovog direktorija:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

Na macOS-u ili Linuxu aktivirajte okruženje naredbom `source .venv/bin/activate`.
Program generira privremeni RSA ključ, potpisuje JWT RS256 valjan pet minuta
i provjerava potpis, izdavatelja, publiku i istek prije ispisa tvrdnji.
Ključ i token ne spremaju se na disk.

Izlaz je Pythonov rječnik koji sadrži `iss` (izdavatelja), `aud` (namijenjenu
publiku), `sub` (subjekt), `client_id`, `scope`, `iat` (vrijeme izdavanja), i
`exp` (istek). Vremena se mijenjaju pri svakom pokretanju.

## Što ćete naučiti

JSON web tokeni (JWT-ovi) sadrže tvrdnje: izjave poput one o tome tko je izdao token i
kome je namijenjen. RS256 je algoritam za potpisivanje koji upotrebljava privatni ključ
za potpisivanje, a javni ključ za provjeru. JWKS je objavljeni skup javnih ključeva koji
verifikator može upotrijebiti za provjeru potpisa.

Potpisivanje JWT-a pokazuje cjelovitost, a ne implementira OAuth prijavu ili autorizacijski
poslužitelj. Generirani ključ u primjeru služi samo za učenje; nemojte upotrebljavati ovaj laboratorij
za izdavanje tokena za zaštićeni poslužitelj.
Umjesto toga, [osnovni MCP poslužitelj](../../basic/python/README.md) vjeruje vanjskom
izdavatelju JWKS-a i zahtijeva pristupni token vezan uz resurs.

Pokrenite [zajedničke Pythonove testove](../../../../tests/python/README.md) iz
korijena repozitorija za ovaj laboratorij i slučajeve neuspjeha stvarnog HTTP verifikatora.
Interaktivna prijava i PKCE nisu implementirani u ovom laboratoriju.

Referenca: [upotreba PyJWT-a](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Rješavanje problema

Ako Python ne može uvesti `jwt` ili `cryptography`, aktivirajte virtualno okruženje
i ponovno pokrenite `python -m pip install -r requirements.txt` iz ovog direktorija.

## Provjerite svoje razumijevanje

Implementira li potpisivanje JWT-a OAuth prijavu? Ne. Potpisivanje pokazuje cjelovitost;
za prijavu i autorizaciju potrebni su dodatni mehanizmi.

## Sažetak

Potpis JWT-a štiti tvrdnje od neotkrivenih izmjena; ne implementira
prijavu.

## Što slijedi

Nastavite s [osnovnim MCP poslužiteljem](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->