# Laboratorij za autentikaciju u poslovnom okruženju: rješenje za TypeScript

> Ova lekcija prati [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ova inačica izvodi osnovni ugovor laboratorija unutar procesa, s istim lokalnim izdavateljima,
ciljnim publikama i ID-ovima klijenata kao [rješenje za Python](../python/README.md). Ne
treba MCP SDK jer obuhvaća izdavanje i provjere tokena, a ne
MCP transport. Pri svakom se pokretanju generiraju ključevi za potpisivanje pa repozitorij ne sadrži
ključeve.

## Preduvjeti

- Node.js 26.14.0
- Nisu potrebni resursi u oblaku, računi ni pristup mreži

## Pokretanje

Iz ove mape pokrenite:

```powershell
npm ci
npm run build
npm test
```

Očekujte `tests 13`, `pass 13`i `fail 0`. Za ispis sažetka svakog scenarija bez tokena pokrenite
za ispis sažetka svakog scenarija bez tokena pokrenite `npm start`.

## Što testovi dokazuju

Svaki test završava revizijom, u `src/audit.ts`kojoj se provjerava svaki token
koji je izdan ili prihvaćen te se prekida izvršavanje ako je bilo koji tijek proširio pristup. Tijek koji se mora zaustaviti
također nema odgovora s tokenom ni rezultata alata.

| Kriterij | Test |
| --- | --- |
| Tri različite ciljne publike u razmjeni ID-JAG-a, a MCP poslužitelj odbacuje ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Token s vjerodajnicama klijenta nema korisnički subjekt i ne može pozvati alat delegiran korisniku | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Token s pogrešnom ciljnom publikom se odbacuje, uz kontrolni token s ispravnom ciljnom publikom | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Povratak na delegiranje korisniku kada EMA nije oglašen | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Čista pogreška kada je EMA obavezan ili nema povratka na drugu mogućnost | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Nepodudaranje prema RFC-u 9207 `iss` zaustavlja klijenta prije bilo kakvog zahtjeva za token | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Odbijeni token za osvježavanje dovodi do ponovne autorizacije s istim opsezima | `handles a declined refresh token by re-authorizing with the same scopes` |
| Nema zahtjeva za `offline_access` kada ga AS ne navede | `doesn't ask for offline_access when the AS doesn't list it` |
| Osvježavanje nikad ne dodaje opsege | `never lets a refresh add scopes` |
| URL-ovi metapodataka s putanjom, redoslijedom SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Vjerodajnice su indeksirane prema izdavatelju | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Delegiranje korisniku uz PKCE, `resource`i pojačanu autentikaciju | `user delegation steps up to notes:write and acts for Alice` |

Ako uklonite `iss` usporedbu iz `checkAuthorizationResponse` u
`src/client.ts`, dva testa za RFC 9207 padaju.

## Što ova inačica ne ponavlja

Laboratorij za Python obuhvaća i sljedeće, a ova ih inačica ne obuhvaća:

- Autentikacijske pružatelje MCP Python SDK-a uz testne podatke
- Registraciju CIMD-a i DCR-a nakon premještanja poslužitelja te DCR `application_type`
- Tablice kršenja zahtjeva za tvrdnje ID-JAG-a i pravila grupnih pravila IdP-a
- Test koji šalje neusklađena `Mcp-Method` ili `Mcp-Name` zaglavlja. Poslužitelj resursa ih provjerava, ali nijedan test u ovoj inačici ne šalje nepodudaranje.
  Poslužitelj resursa ih provjerava, ali nijedan test u ovoj inačici ne šalje nepodudaranje.
- Provjere dosljednosti transkripta i README-a

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->