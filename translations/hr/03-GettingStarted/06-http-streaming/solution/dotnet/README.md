# Poslužitelj .NET za Streamable HTTP

Ova je lekcija namijenjena specifikaciji [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) uz službeni C# SDK 2.4.1.

Pokrenite lokalni poslužitelj kalkulatora putem Streamable HTTP-a.

## Što ćete naučiti

Otkriti i pozvati alat za zbrajanje HTTP poslužitelja.

## Preduvjeti

Upotrijebite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) i [Node.js 26.14.0 LTS](https://nodejs.org/) (za Inspector 2.18.0).
Pokrenite naredbe u nastavku iz ovog direktorija.
Pregledajte lekciju o [Streamable HTTP](../../README.md).

SDK poslužuje zahtjeve bez stanja s `server/discover`, metapodacima o verziji i mogućnostima za svaki zahtjev te `resultType` poljima. Trenutačni HTTP klijenti šalju `Mcp-Method` i, za pozive alata, `Mcp-Name`; nema rukovanja inicijalizacijom ni sesije protokola.

## -1- Instalirajte ovisnosti

```bash
dotnet restore
```

## -2- Pokrenite primjer

```bash
dotnet run
```

Poslužitelj se veže na `127.0.0.1:3001` prema zadanim postavkama i poslužuje MCP putem Streamable
HTTP-a na `/mcp`. Zadani popis dopuštenih vrijednosti zaglavlja Host dopušta samo nazive loopback adresa i
adrese. Zahtjevi bez zaglavlja `Origin` prihvaćaju se; ako je zaglavlje navedeno, njegova vrijednost
`Origin` mora točno odgovarati shemi i autoritetu zahtjeva. Ovaj lokalni
demo nema autentifikaciju. Dodajte HTTPS i autorizaciju te konfigurirajte
`AllowedHosts` za naziv hosta u svojoj implementaciji prije nego što ga izložite internetu.

## -3- Testirajte primjer

Prije pokretanja u nastavku otvorite zaseban terminal (i provjerite je li poslužitelj i dalje pokrenut).

Dok je poslužitelj pokrenut u jednom terminalu, otvorite drugi terminal i pokrenite sljedeću naredbu:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Time bi se trebao pokrenuti web-poslužitelj s vizualnim sučeljem koje vam omogućuje testiranje primjera.

> Odaberite **Streamable HTTP** kao vrstu transporta i postavite URL na `http://127.0.0.1:3001/mcp`.

Nakon povezivanja s poslužiteljem: 

- pokušajte izlistati alate i pokrenite `add_numbers`, s argumentima 2 i 4, rezultat bi trebao biti 6.

> [!NOTE]
> U jeziku C# metoda se zove `AddNumbers`; MCP C# SDK objavljuje je u snake_case kao `add_numbers`.

### Testiranje u načinu rada CLI-ja

Možete ga pokrenuti izravno u CLI načinu rada pokretanjem sljedeće naredbe:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

Popis bi trebao sadržavati `add_numbers` s cjelobrojnim ulazima `a` i `b`. Potpuni
odgovori također uključuju `resultType`, `ttlMs`, i `cacheScope`.

Za pozivanje alata upišite:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Rezultat alata trebao bi sadržavati `3`.

> [!TIP]
> Pročitajte više o [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automatizirani test protokola

U punom klonu repozitorija slijedite [upute za testiranje za .NET](../../../tests/dotnet/README.md). Paket testova provjerava otkrivanje, izlistavanje, `add_numbers`, pogreške zbog nepodržane verzije, HTTP metapodatke u zaglavljima, odsutnost sesija protokola te odbijanje nepouzdanih izvora, nedopuštenih hostova i samostalnih GET tokova.

Ako vaš registar npm paketa ne sadrži odabrano izdanje Inspectora, povezane
upute za testiranje objašnjavaju kako ga izgraditi iz izvornog koda. Zadržite
`--protocol-era modern` kako biste izbjegli naslijeđenu zadanu vrijednost CLI-ja.

## Rješavanje problema

Ako se Inspector ne može povezati, provjerite radi li poslužitelj na priključku 3001 i
jeste li odabrali Streamable HTTP s gore navedenom krajnjom točkom.

## Provjerite svoje razumijevanje

Autentificira li ovaj demo s loopbackom pozivatelje? Ne. Dodajte odgovarajuću autorizaciju
i kontrole implementacije prije nego što ga učinite dostupnim na daljinu.

## Sažetak

Lokalni poslužitelj obrađuje pozive alata kalkulatora putem Streamable HTTP-a.

## Što slijedi

Nastavite s [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->