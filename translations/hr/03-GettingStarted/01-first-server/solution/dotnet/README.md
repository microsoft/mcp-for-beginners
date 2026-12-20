# Prvi .NET poslužitelj

Ova je lekcija namijenjena [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) uz službeni C# SDK 2.4.1.

Pokrenite lokalni .NET poslužitelj koji izlaže alat za zbrajanje.

## Što ćete naučiti

Pokrenuti poslužitelj putem stdio sučelja i pregledati njegov alat.

## Preduvjeti

Upotrijebite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Za Inspector 2.18.0 instalirajte [Node.js 26.14.0 LTS](https://nodejs.org/).
Pokrenite naredbe u nastavku iz ovog direktorija.
Proučite [lekciju o prvom poslužitelju](../../README.md).

SDK obrađuje `server/discover`, verziju i metapodatke o mogućnostima za svaki zahtjev te `resultType` polja. Automatizirani test fiksira verziju protokola kako se ne bi neprimjetno prešlo na starije rukovanje povezivanjem.

## -1- Instalirajte ovisnosti

```bash
dotnet restore
```

## -2- Pokrenite primjer

```bash
dotnet run
```

Poslužitelj upotrebljava stdio transport: čeka klijenta na stdin i zapisuje poruke zapisnika na stderr. Pritisnite `Ctrl+C` da biste ga zaustavili.

## -3- Testirajte primjer

Inspektor pokreće vlastitu kopiju poslužitelja pa ne morate ostaviti pokrenutu onu iz 2. koraka. Pokrenite sljedeću naredbu:

Najprije izgradite projekt, a zatim pokrenite prevedeni poslužitelj kako vraćanje paketa ili izlaz izgradnje ne bi ometali protokol:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Time bi se trebao pokrenuti web-poslužitelj s vizualnim sučeljem koje omogućuje testiranje primjera.

Kad se poslužitelj poveže, pokušajte izlistati alate i pokrenite `add`, s argumentima 2 i 4; trebali biste vidjeti `Sum 6` u rezultatu.

### Testiranje u CLI načinu rada

Možete ga izravno pokrenuti u CLI načinu rada tako da pokrenete sljedeću naredbu:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Popis bi trebao sadržavati `add` i njegove cjelobrojne argumente `a` i `b`. Cjeloviti
odgovori uključuju polja protokola kao što su `resultType`, `ttlMs`, i
`cacheScope`. Zapisnici poslužitelja mogu se pojaviti i na stderr.

> [!NOTE]
> Metoda C# poziva se `Add`, ali MCP C# SDK objavljuje nazive alata u snake_case, pa se alat naziva `add`.

Da biste pozvali alat, upišite:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Rezultat alata trebao bi sadržavati `Sum 3`.

> [!TIP]
> Pročitajte više o alatu [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automatizirani test protokola

U potpunom klonu repozitorija slijedite [upute za testiranje .NET-a](../../../tests/dotnet/README.md). One izgrađuju ovaj poslužitelj i provjeravaju otkrivanje, izlistavanje alata, `add`, kao i odbijanje nepodržane verzije protokola.

Ako vaš npm registar ne sadrži fiksirano izdanje Inspectora, u povezanim
uputama za testiranje objašnjeno je kako ga izgraditi iz izvornog koda. Zadržite
`--protocol-era modern` kako biste izbjegli zadanu zastarjelu vrijednost CLI-ja.

## Otklanjanje poteškoća

Ako Inspector ne može pokrenuti poslužitelj, provjerite je li `dotnet build` dovršen i postoji li
prevedena DLL datoteka na prethodno navedenoj putanji.

## Provjerite svoje razumijevanje

Zašto izgraditi projekt prije pokretanja Inspectora? Pokretanjem prevedenog poslužitelja izbjegava se
zapisivanje izlaza izgradnje u tok stdio protokola.

## Sažetak

Inspector pokreće poslužitelj i poziva njegov alat za zbrajanje putem stdio sučelja.

## Što slijedi

Nastavite uz [svoj prvi klijent](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->