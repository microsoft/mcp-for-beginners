# Pokrenite ovaj primjer

Ova je lekcija namijenjena specifikaciji [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) uz službeni C# SDK 2.4.1.

Pokrenite .NET klijent koji povezuje model s lokalnim poslužiteljem kalkulatora.

## Što ćete naučiti

Pretvoriti MCP alate u definicije alata za model i izvršiti odabrani alat.

## Preduvjeti

> [!NOTE]
> Implementirajte aktivni model, primjerice `gpt-5.1` u Microsoft Foundryju i konfigurirajte
> njegovu krajnju točku, API ključ i naziv implementacije.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Koristite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (okruženje izvođenja 10.0.15).
Koristite potpuni klon repozitorija i pokrenite naredbe iz ovog direktorija. Zahtjevi prema davatelju
mogu uzrokovati troškove. Fiksni aritmetički upit i definicije alata
šalju se davatelju modela; ako ih izmijenite, koristite primjere koji ne sadrže osjetljive podatke.
Argumenti poziva alata ispisuju se, stoga pregledajte izlaz prije dijeljenja.

MCP klijent fiksira verziju protokola `2026-07-28` kako otkrivanje i metapodaci za pojedinačne zahtjeve ne bi neprimjetno prešli na zastarjeli postupak rukovanja. OpenAI klijent poziva model izravno; ovaj primjer ne koristi MCP uzorkovanje koje pokreće poslužitelj.

## Izgradnja poslužitelja

Klijent pokreće prevedeni .NET poslužitelj iz direktorija `02-client/solution/server`stoga ga najprije izgradite:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Instalacija biblioteka

```sh
dotnet restore
```

Time se instaliraju OpenAI .NET klijent i Model Context Protocol SDK.

## Pokretanje

```sh
dotnet run
```

Ako model odabere alat `add` pregledajte njegov naziv i argumente pa
unesite `y` za odobrenje. Odbijanje ili unos u neinteraktivnom načinu rada sigurno se odbija. Izlaz
može izgledati ovako; odabir i odgovor modela mogu se razlikovati.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

Klijent dohvaća popis alata poslužitelja, prosljeđuje njihove definicije modelu
i ispisuje rezultat kada model odabere alat. Ovaj primjer ne šalje
rezultat alata natrag modelu radi dobivanja dodatnog odgovora.

## Testiranje bez vjerodajnica za oblak

U potpunom klonu repozitorija slijedite upute za [testiranje .NET aplikacija](../../../tests/dotnet/README.md). Paket testova pokreće lokalnu krajnju točku lažnog modela, provjerava generiranu definiciju alata i potvrđuje da se neinteraktivni poziv alata odbija. Ne upućuje pozive u oblak i ne zahtijeva vjerodajnice.

Za izvršavanje u Microsoft Foundryju uživo potrebne su vjerodajnice i aktivna implementacija.
Lažni model ne provjerava autorizaciju za oblak ni dostupnost modela.

## Rješavanje problema

Ako klijent ne može pokrenuti poslužitelj, provjerite je li `dotnet build` dovršeno u
direktoriju poslužitelja. U slučaju pogrešaka davatelja provjerite krajnju točku, naziv implementacije
i API ključ u istom terminalu; nemojte dijeliti ključ.

## Provjerite svoje razumijevanje

Provjerava li izvanmrežni lažni model pristup vašoj implementaciji u oblaku? Ne. Testira
klijent i MCP poslužitelj bez upućivanja zahtjeva prema oblaku.

## Sažetak

Klijent prosljeđuje definicije MCP alata modelu i poziva poslužitelj.

## Sljedeći korak

Nastavite s [korištenjem poslužitelja u VS Codeu](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->