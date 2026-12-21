# Otkrivanje nije isto što i povjerenje u Python

> Ova je lekcija usmjerena na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Provjerite popis lokalnog registra, fiksirajte definicije alata koje je osoba odobrila,
i zadržite izlaz alata kao citirane podatke. Najprije pročitajte [pregled laboratorijske vježbe](../../README.md)
prvo.

## Preduvjeti i postavljanje

Koristite Python 3.13.17. U ovom direktoriju:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

U macOS-u/i Linuxu aktivirajte pomoću `source .venv/bin/activate` umjesto toga. Jedina
zaključana verzija je MCP SDK 2.3.0. Provjera sheme koristi `jsonschema`, koji SDK
već instalira.

## Pokrenite

```powershell
python -W error client.py
```

Klijent provjerava tri popisa u `fixtures`, pokreće `server.py` preko
stdio tri puta i ispisuje JSON izvješće. Usporedite ga s
[očekivanim izlazom](../../README.md#run-the-lab).

Izborni modul je Beta i nije obvezan. Svako pokretanje pokreće testni primjerak na slobodnom
`127.0.0.1` portu, a zatim ga zaustavlja:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Datoteke

| Datoteka | Svrha |
| --- | --- |
| `trust_gate.py` | Provjera popisa, usklađivanje paketa, popis dopuštenih vezan uz podrijetlo, izračun sažetka definicije, provjera alata i citirani izlaz |
| `server.py` | Taj `MCPServer` testni primjerak. Pokrenite ga pomoću `--variant trusted` ili `--variant changed` preko stdio-a. Za izborni modul, `loopback_http` poslužuje ga na `127.0.0.1` s AI Catalogom i Server Cardom. |
| `client.py` | Vodič kroz tri pokretanja |
| `server_card.py` | Dohvaćanje i provjera kartice izbornog modula Beta te njezina usporedba s `server/discover` |
| `server_card_elective.py` | Pokreće izborni modul za jednu varijantu kartice |
| `skill_gate.py` | Zaštitni mehanizam na strani hosta za izborni modul Skills: provjere manifesta, odobrenja vezana uz podrijetlo, lijeno čitanje uz provjeru i `allowed-tools` dodjele |
| `fixtures/skills.json` | Tri zabilježene `skills/list` snimke stanja: pouzdana, s dodanom datotekom i s promijenjenim opisom |
| `test_discover_vs_trust.py` | 37 izvanmrežnih testova |
| `fixtures/` | Valjan popis, nevaljan popis, popis s pogrešnim prostorom naziva te lokalni metapodaci paketa s njegovom `mcp-name` oznakom |
| `schema/` | Zaključane sheme registra i Server Carda, njihove licence i [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) s URL-ovima, commitovima i SHA-256 sažecima |

## Provjera

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Očekuje se 37 uspješnih testova. Možete ih pokrenuti i pomoću
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Testovi ne koriste mrežu osim za `127.0.0.1` i ne koriste vjerodajnice, a testni primjerak
nigdje ništa ne zapisuje. Većina se povezuje s poslužiteljem unutar procesa. Testovi izbornog modula
pokreću HTTP testni primjerak na slobodnom lokalnom loopback portu, a testovi dokumentirane skripte
pokreću `client.py` i `server_card_elective.py` kao podprocese uz
upozorenja tretirana kao pogreške.

| Klasa testova | Što dokazuje |
| --- | --- |
| `ListingTests` | Valjani popis prolazi. Nevaljani popis ne prolazi provjeru zaključane sheme, a popis s pogrešnim prostorom naziva ne prolazi provjeru prostora naziva i vlasništva. Odbacuju se slični prostori naziva, nepodudaranja paketa, pogrešne npm ili OCI oznake, rasponi verzija i izmijenjeni bajtovi sheme. |
| `DiscoveryIsNotPermissionTests` | Otkiveni alat ne može se pozvati dok nije na popisu dopuštenih. `readOnlyHint` ne daje odobrenje. Odobrenje se temelji na konfiguriranom podrijetlu, a ne na `serverInfo`. |
| `ToolPoisoningTests` | Nepromijenjena definicija prolazi. Izmijenjeni opis, novi alat ili promjena samo napomena blokiraju se dok ih osoba ne odobri. Izmijenjeni izlaz i umetnuti tekst ostaju citirani podaci s navedenim podrijetlom. |
| `ServerCardElectiveTests` | Izborni modul Beta: točna kartica podudara se s `server/discover` i ne daje nikakva odobrenja, a kartica s odstupanjima gubi prednost pred `server/discover`, nevaljana kartica ne prolazi provjeru sheme, obični HTTP izvan loopbacka odbija se, a unos kataloga mora imati točno jedno od `url` ili `data`. |
| `DocumentedScriptsTests` | Obje skripte rade s `-W error`, ne ispisuju ništa na stderr i prikazuju ključne rezultate. |

Povratak na [pregled laboratorijske vježbe](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->