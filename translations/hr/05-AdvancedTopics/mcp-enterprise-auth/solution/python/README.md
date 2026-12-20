# Autentifikacija za poduzeća u Pythonu

> Ova je lekcija namijenjena specifikaciji [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pokrenite delegiranje korisnika, proširenje vjerodajnica klijenta i autorizaciju kojom upravlja poduzeće
prema lokalnom IdP-u, lokalnom MCP autorizacijskom poslužitelju i dvama
lokalnim MCP poslužiteljima. Najprije pročitajte [pregled lekcije](../../README.md) .

> [!CAUTION]
> Ovo su ogledni primjeri za učenje, a ne produkcijski kod. Potpisuju tokene pomoću
> privremenih ključeva ES256 generiranih u memoriji, koriste fiksni sat i usmjeravaju
> „HTTP” zahtjeve putem poziva funkcija. Ne objavljuju JWKS, ne rotiraju
> ključeve, ne pohranjuju tajne na siguran način niti otvaraju utičnicu. U stvarnim implementacijama koristite svojeg davatelja identiteta i
> OAuth podršku MCP SDK-a.

## Preduvjeti i postavljanje

Koristite Python 3.13.17. U ovom direktoriju:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Na macOS-u//Linuxu aktivirajte pomoću `source .venv/bin/activate` umjesto toga.
Jedina je fiksirana verzija MCP SDK 2.3.0. Instalira i PyJWT te `cryptography`, koje
primjeri koriste za potpisivanje tokena. Za pokretanje testova s pytestom instalirajte i
`"pytest>=9.2.0,<10"`. Može poslužiti i `unittest` izvršivač iz standardne biblioteke.

## Pokretanje

```powershell
python -W error demo.py
```

Demonstracija pokreće osam scenarija i ispisuje jedno JSON izvješće. Izvješće nikad ne
sadrži token. Usporedite ga s
[očekivanim izlazom](../../README.md#expected-output).

Za ponovno generiranje HTTP transkripata u `../../transcripts`, pokrenite:

```powershell
python -W error demo.py --write-transcripts
```

Test uspoređuje pohranjene transkripte sa svježe generiranim izlazom, stoga ih ponovno generirajte
kad god promijenite ogledni primjer.

## Provjera

```powershell
python -W error -m pytest -q
```

Ili, bez pytesta:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Očekujte 33 uspješna testa. Ne trebaju mrežu: jedan test onemogućuje utičnice i
pokreće svaki scenarij. Svaki test završava revizijom koja provjerava svaki izdani ili
prihvaćeni token u odnosu na ograničenja preuzeta iz konfiguracije, pa će tok koji proširi
pristup uzrokovati neuspjeh testa koji ga je pokrenuo. Pogledajte
[Provjera ponašanja](../../README.md#verify-the-behavior) za testove povezane
sa svakim kriterijem.

## Sadržaj ovog direktorija

| Datoteka | Namjena |
| --- | --- |
| `idp.py` | Enterprise IdP. Prijavljuje korisnike, a zatim zamjenjuje ID token za ID-JAG (RFC 8693) prema pravilima grupe. |
| `authorization_server.py` | MCP autorizacijski poslužitelj s izdavateljem koji sadrži putanju. Podržava `authorization_code` uz PKCE, `refresh_token`, `client_credentials`, kao i dodjelu JWT bearer za ID-JAG-ove. Odbija tokene za osvježavanje ako nisu konfigurirani. |
| `resource_server.py` | HTTP sloj MCP poslužitelja. Provjerava `typ`, `iss`, `aud`i zaglavlja, a poslužuje metapodatke zaštićenog resursa. `Mcp-Method` i `Mcp-Name` zaglavlja te poslužuje metapodatke zaštićenog resursa. |
| `discovery.py` | Izrađuje URL-ove metapodataka redoslijedom iz SEP-2351 i provjerava metapodatke `issuer`. |
| `client.py` | Tri klijenta: delegiranje korisnika, servis i EMA agent. Također provjera RFC 9207, pregovaranje o proširenjima, zamjenski mehanizam i vjerodajnice vezane uz izdavatelja. |
| `world.py` | Povezuje sudionike u jedan svijet u memoriji, usmjerava zahtjeve prema hostu i putanji te odbija svaki host koji nije njegov. |
| `tokens.py` | Pomoćne funkcije za potpisivanje i provjeru JWT-ova namijenjene samo za učenje. |
| `wire.py` | Jednostavni tipovi zahtjeva i odgovora u obliku HTTP-a. |
| `asgi.py` | ASGI adapter koji omogućuje OAuth davateljima MCP SDK-a da pozivaju ogledne primjere unutar procesa. |
| `demo.py` | Pokreće scenarije, ispisuje izvješće i prikazuje transkripte. |
| `test_enterprise_auth.py` | Testovi. |

## Isprobajte drukčiju postavku oglednog primjera

`world.build_world()` prima imenovane argumente koji mijenjaju samo jednu stvar odjednom.
Na primjer, isključite profil ID-JAG u metapodacima autorizacijskog poslužitelja
i dodijelite EMA agentu zamjenskog klijenta. Iz ovog direktorija:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Očekivani izlaz:

```text
200 ['fallback:authorization_code']
```

Bez `fallback=`, agent podiže `ExtensionUnavailable` prije nego što pošalje
bilo kakav zahtjev za token. Pročitajte `build_world` u `world.py` za ostale postavke, kao što su
primjerice `metadata_location`, `issue_refresh_tokens`, `include_iss`, i
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->