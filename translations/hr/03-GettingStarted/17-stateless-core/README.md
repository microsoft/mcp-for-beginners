# Bezstatusni zahtjevi i eksplicitni identifikatori

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Stvorite košaricu na poslužitelju A, a zatim dodajte dokument na poslužitelju B. Obični
gateway s kružnim raspoređivanjem izmjenjuje zahtjeve bez ljepljivog usmjeravanja. Košarica je
podatak aplikacije, a ne sesija protokola.

## Ciljevi učenja

- Otkrijte poslužitelj putem STDIO-a i odaberite podržanu reviziju protokola.
- Šaljite neovisne metapodatke zahtjeva i odgovarajuća HTTP zaglavlja za usmjeravanje.
- Proslijedite identifikator koji je izdao poslužitelj između poziva i autorizirajte svako njegovo korištenje.
- Zamijenite Roots argumentom dokumenta s popisa dopuštenih.
- Promatrajte `resultType`, privatne naznake predmemorije i pogreške verzije na žici.

## Preduvjeti

Dovršite vodiče [za svoj prvi poslužitelj](../01-first-server/README.md) i
[za svoj prvi klijent](../02-client/README.md). Odaberite jednu lokalnu implementaciju:

| Jezik | Okruženje izvođenja | Zaključana verzija SDK-a | Upute |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Rješenje u Pythonu](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modularni paketi 2.4.0; adapter za Node 2.1.2 | [Rješenje u TypeScriptu](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` i integracija ASP.NET Core 2.4.1 | [Rješenje za C# za C](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (moderni API) | [Rješenje u Javi](solution/java/README.md) |
| Rust | Rust 1.100.1, izdanje 2024. | `rmcp` 3.12.1 | [Rješenje u Rustu](solution/rust/README.md) |

Nisu potrebni resursi u oblaku, API modela ni privatni vjerodajni podaci. Prva
stabilna izdanja SDK-a s podrškom dokumentirana su u
[tablici minimalnih podržanih verzija](../../working/mcp-2026-07-28-migration.md#sdk-support).
Ovi primjeri koriste novije ciljne verzije repozitorija umjesto da se vrate na te
minimalne verzije. Svih pet poslužitelja prolazi iste provjere `test_protocol.py` i
`test_transcript.py` na žici. Prijenosi za Javu i Rust obuhvaćaju samo osnovnu
razmjenu: otkrivanje, po zahtjevu `_meta`, `-32022`, uređene `tools/list`,
i identifikator košarice. Njihove datoteke README navode što nije obuhvaćeno.

## Pokretanje vježbe

U mapi odabranog rješenja slijedite naredbe za postavljanje. Najprije pokrenite klijent:
on pokreće pravi STDIO poslužitelj i provjerava otkrivanje, umjesto da pretpostavlja kako
zaključana verzija paketa dokazuje kompatibilnost. U HTTP načinu rada pokrenite poslužitelj u jednom terminalu
i pokrenite klijent s `--url http://127.0.0.1:8017/mcp` u drugom.

HTTP program pokreće dva neovisna MCP presluškivača i gateway u jednom
procesu. Oba presluškivača dijele ograničenu pohranu aplikacije. Ispisuje se:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Klijent stvara košaricu i prosljeđuje njezin nepredvidljivi `basket_id` u
`add_document` s `document: "guide"`. Izlaz uključuje `guide`; Python također
ispisuje `Created on A; continued on B` (redoslijed se može obrnuti).
Testovi protokola potvrđuju da stvaranje i nastavak u svakom jeziku stižu do
različitih replika.

Svaki HTTP zahtjev sadrži `Mcp-Method`, `MCP-Protocol-Version`, a za
`tools/call`, `Mcp-Name`. Gateway čuva ta zaglavlja; SDK ih provjerava
u odnosu na omotnicu JSON-RPC-a. Metapodaci sadrže verziju protokola, mogućnosti klijenta
i podatke o klijentu u **svakom** pozivu.

## Važne granice

> [!WARNING]
> Javni nizovi `Bearer local-alice` i `Bearer local-bob` predstavljaju identitete za potrebe poučavanja, a ne autentifikaciju za produkciju.
> Svaki lokalni korisnik koji ih zna može se lažno predstaviti kao jedan od tih identiteta.
> Svi presluškivači vežu se uz loopback, ograničavaju Host
> i prihvaćaju samo `http` zaglavlja Origin za `localhost` ili `127.0.0.1`.
> Prazni, neispravni i drugi Origin podaci odbacuju se. Nemojte izlagati ove krajnje točke
> niti ih tunelirati.

Granica procesa STDIO-a osigurava fiksni identitet `local-process`.
Ni `clientInfo` ni argument alata ne utvrđuje identitet. Nepoznata
HTTP vjerodajnica za potrebe poučavanja odbacuje se prije rukovatelja SDK-a.

Košarica pripada korisniku koji ju je stvorio, istječe nakon pet minuta i sadrži samo
ključeve dokumenata s popisa dopuštenih. Drugi identitet ne može je koristiti. Smatrajte
`basket_id` ulaznicom za preuzimanje, a ne ključem za tuđu košaricu: ona govori
poslužitelju na koju košaricu mislite, ali ne dokazuje da je smijete koristiti. Poslužitelj
pri svakom pozivu provjerava odgovara li identitet pozivatelja vlasniku košarice.
`../private.txt`
nije putanja koju treba otvoriti, nego nepoznat ključ. Ponavljanje dodavanja ne stvara
duplikate. Pohrana sadrži najviše 100 aktivnih košarica i nestaje pri ponovnom pokretanju.

Ovo **nije** primjer distribuirane trajnosti: zasebnim procesima bila bi potrebna
zajednička baza podataka s atomskom autorizacijom i ažuriranjima. Stvaranje identifikatora
nije idempotentno; nemojte ga naslijepo ponavljati nakon neizvjesnog odgovora.

## Promatrajte kompatibilnost, predmemoriranje i pogreške

Uobičajeni rezultati sadrže `resultType: "complete"`. Rezultati otkrivanja/popisa izlažu
naznake predmemorije SDK-a; ova vježba zadržava popise alata na `ttlMs: 0`,
`cacheScope: "private"`. Ne implementira predmemoriju niti jamči izolaciju
pogodaka u predmemoriji. Nikada ne dijelite podatke iz predmemorije specifične za pozivatelja samo zato što se naziv metode
podudara.

Testovi šalju nepodržanu reviziju u novom STDIO procesu i očekuju
`-32022`, a zatim demonstriraju valjani HTTP zahtjev nakon odbijanja verzije.
Klijent za Python dodatno izravno demonstrira taj oporavak samo za čitanje.
Automatsko pregovaranje u TypeScriptu dopušta samo `2026-07-28`; C# zaključava tu reviziju.
Nijedna implementacija ne vraća se neprimjetno na zastarjelo rukovanje rukovanjem.

Isti testovi provjeravaju stabilan redoslijed alata, nedostajuće metapodatke (`-32602`),
i nepodudarna imenovana zaglavlja (`-32020`), privatno vlasništvo, nedopuštene ključeve
dokumenata, ponovljena dodavanja i metapodatke HTTP-a stvarnih klijenata SDK-a. Prozirni
snimač testova prosljeđuje zahtjeve stvarnim poslužiteljima SDK-a; ne
zamjenjuje ih lažnim MCP poslužiteljem. Zasebni segmentirani zahtjevi prolaze izravno kroz
gateway bez snimača. Prilikom međuspremanja zahtjeva, gateway za TypeScript
uklanja zaglavlja dolaznog uokvirivanja kako bi `fetch` uokvirio sljedeći skok.

## Inspector i podrijetlo izvornog koda

Upotrijebite naredbe za Inspector 2.18.0 navedene u datoteci README za taj jezik. Izričito odaberite moderni način rada
jer je zadani način rada Inspectora zastarjeli način. `tools/list` trebao bi prikazati
`create_basket` i `add_document`; `tools/call create_basket` vraća identifikator.
Naredba Inspectora pokreće novi STDIO proces, pa identifikator ne traje
između zasebnih poziva CLI-ja. Za taj tijek rada upotrijebite klijenta SDK-a ili testove.

Izvorne API-je potkrepljuju:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` i
  `src/mcp/server/mcpserver/server.py`
  ([izdanje](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([izvorni kod](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([izvorni kod](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Pogledajte [pravila određivanja verzija](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
i [registar zastarjelih značajki](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Zabilježena pokretanja i ograničenja navedeni su u [izvješću o migraciji](../../working/mcp-2026-07-28-migration.md).

## Što slijedi

Nastavite s [unosom korisnika u više ciklusa razmjene](../18-multi-round-trip/README.md),
vratite se na [put učenja modula](../README.md#your-learning-path), ili proučite
[klijente za izravne pružatelje](../03-llm-client/README.md) za integraciju modela.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->