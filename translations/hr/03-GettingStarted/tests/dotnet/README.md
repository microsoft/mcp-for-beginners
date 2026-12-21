# Lokalno testiranje primjera za .NET

Ova je lekcija namijenjena [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Koristi službeni C# SDK 2.4.1.

## Što ćete naučiti

Upotrijebite ovu neobaveznu referencu za srednju razinu uz
[Testiranje i otklanjanje pogrešaka](../../08-testing/README.md).
Dio je procjene trajanja te lekcije od 45 do 90 minuta, bez vremena za postavljanje.
Izgradit ćete primjere, pokrenuti jednu lokalnu provjeru na pet poslužitelja i razlikovati
rezultat alata od testa modela uživo.

## Preduvjeti

Dovršite [prvi .NET poslužitelj](../../01-first-server/solution/dotnet/README.md).
Za osvježenje znanja o klijentima, alatima i transportima pogledajte
[Osnovni koncepti](../../../01-CoreConcepts/README.md).
Upotrijebite potpuni klon repozitorija, PowerShell 7 i
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15). Iz samog runtimea ne možete izgraditi primjere.

Ako SDK nije na `PATH`, postavite `DOTNET_HOST_PATH` na njegovu `dotnet`
izvršnu datoteku, a `DOTNET_ROOT` na direktorij instalacije.

## Kako funkcionira provjera

A *brzi test* provjerava nekoliko ključnih operacija od početka do kraja. Ovaj pokreće
kompilirane sklopove za ispravljanje pogrešaka (DLL datoteke), otkriva značajke svakog poslužitelja i
poziva njegove alate. Lokalni zamjenski model odgovara na zahtjev modela; nisu potrebne vjerodajnice
za oblak.

## Izgradnja i pokretanje

### Korak 1: Izgradite primjere

U korijenu repozitorija pokrenite ovaj blok PowerShella:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### Korak 2: Pokrenite brzi test

U istom terminalu pokrenite:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Posljednja dva retka uspješnog pokretanja glase:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Ako PowerShell ne može pronaći SDK, pokrenite `& $dotnet --list-sdks` i potražite
`10.0.404`. Ako DLL nedostaje, ponovite 1. korak iz korijena repozitorija:
pokretač traži `bin/Debug/net10.0`, a ne međuverziju za izdanje.

## Što testovi obuhvaćaju

Klijent zahtijeva `2026-07-28` bez vraćanja na stariju verziju.
Koristi `server/discover` kako bi saznao što svaki poslužitelj podržava, `tools/list`
za popis njegovih alata i `tools/call` za pozivanje svakog od njih. Testovi također provjeravaju
vrste rezultata, podatke o predmemoriji, ponovljiv redoslijed i pogrešku za nepodržanu
verziju (`-32022`). HTTP zahtjevi nose vlastite informacije za usmjeravanje;
ne trebaju zastarjelo rukovanje inicijalizacijom ni zaglavlje sesije.

Jedinični testovi aritmetike izravno provjeravaju kalkulator, uključujući proste brojeve
i dijeljenje s nulom. Osnovni klijent mora ispisati `Result: Sum 4`. Za
klijent modela, zamjenski model traži pozivanje `add`; bez interaktivnog odobrenja
klijent odbija poziv prije slanja MCP poslužitelju.

Pokretač također kompajlira stvarni `02-client/client_example_csharp.cs`
u privremenom projektu i izvršava ga uz stvarni stdio poslužitelj.

Tri provjere ugovora određuju ponašanje SDK-a koje bi nadogradnja verzije mogla promijeniti.
Svaka pokreće poslužitelj i klijent unutar procesa te čita JSON na žici:

- **Ograničenje protokola.** Klijent s `McpClientOptions.ProtocolVersion` postavljenim na
  `2026-07-28` šalje tu verziju u svakom zahtjevu u `_meta`. U odnosu na poslužitelj
  koji podržava samo `2025-11-25`, ne uspijeva umjesto da se vrati na
  `initialize`.
- **Strukturirani izlaz s mogućnošću null vrijednosti.** A `null` član koji izlazna
  shema alata zahtijeva zapisuje se kao `null`, a skalarni `null` rezultat se
  prihvaća. Shema koja ne dopušta `null` odbacuje ga.
- **Sadržaj s anotacijama.** Sadržaj `annotations` (publika i prioritet) te
  poveznica na resurs `icons` prolaze kružno. Nepoznata uloga publike se odbacuje.

Provjere null vrijednosti i anotacija ne prolaze na C# SDK 2.4.0, koji je izostavljao
obavezne `null` članove i vraćao `-32603` za sadržaj s anotacijama. Verzija
2.4.1 ispravila je oboje.

Ti poslužitelji oglašavaju alate, a ne resurse ili upite. Paket testova ne
provjerava pozive usluga u oblaku uživo, Docker, implementaciju, interaktivne uređivače ni
objavljivanje unaprijed u izvornom obliku (izgradnju samostalne izvršne datoteke).
Nisu potrebne vjerodajnice ni usluge koje se naplaćuju.

## Provjere Inspector CLI-ja

Da biste sami pregledali pojedinačni rezultat, upotrijebite Node.js 26.14.0 LTS i
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Ovaj neobavezni korak odvojen je od testova SDK-a.

Proslijedite `--protocol-era modern` za testiranje protokola ove lekcije. Pokrenite
kompilirani DLL umjesto `dotnet run` kako se izlaz međuverzije ne bi pojavio
na vezi. Ako vaš registar nema fiksiranu verziju Inspectora
, upotrijebite odgovarajuće izdanje izvornog koda, a ne stariju verziju.

Slijedite [vodič za izgradnju Inspectora iz izvornog koda](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
do provjere verzije. U toj sesiji PowerShella, `$inspector` sadrži
apsolutnu putanju do izgrađene CLI datoteke. Vratite se u korijen ovog repozitorija,
zatim izlistajte alate prvog poslužitelja i pozovite `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

Popis sadrži `add`; poziv vraća tekst `Sum 6`. Za HTTP najprije pokrenite
HTTP primjer i zamijenite argumente izvršne datoteke i DLL-a s
`http://127.0.0.1:3001/mcp --transport http`. Upotrijebite naziv alata `add_numbers`;
tekst njegova rezultata je `6`. JSON izlaz CLI-ja obavija podatke alata u `result`.
Ove naredbe ne provjeravaju interaktivno korisničko sučelje Inspectora.

## Skeniranje izvornih ovisnosti

Da biste provjerili projekte i pakete o kojima ovise, upotrijebite istu
sesiju PowerShella kao u 1. koraku:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Pročitajte izlaz skenera kao i njegov izlazni kod. Uspješna naredba i dalje može
prijaviti ranjive pakete; nedostupan izvor sigurnosnih savjeta ne znači da je
skeniranje čisto.

## Provjera razumijevanja

Zašto se poziv simuliranog modela ne pokreće? Test se izvodi bez
interaktivnog odobrenja pa klijent odbija predloženi poziv.

## Sažetak i sljedeći korak

Lokalne provjere povezuju stvarni klijent s primjerima bez pozivanja modela
uživo. Vratite se na [Testiranje i otklanjanje pogrešaka](../../08-testing/README.md) kako biste
odabrali provjeru za vlastiti poslužitelj.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->