# .NET klijent za kalkulator

Ova je lekcija usklađena sa specifikacijom [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) uz službeni C# SDK 2.4.1.

Pokrenite klijent koji pokreće lokalni .NET poslužitelj kalkulatora.

## Što ćete naučiti

Otkrijte poslužitelj i pozovite njegov alat za zbrajanje putem stdio sučelja.

## Preduvjeti

Koristite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (izvršno okruženje 10.0.15).
Koristite puni klon repozitorija i pokrećite naredbe iz ovog direktorija.
Pogledajte [prvu lekciju o klijentu](../../README.md).

Klijent fiksira verziju protokola `McpClientOptions.ProtocolVersion` na `2026-07-28`, čime se sprječava povratak na naslijeđeno rukovanje uspostavom veze. SDK otkriva poslužitelj i uz svaki zahtjev šalje metapodatke o verziji i mogućnostima.

## -1- Izgradite poslužitelj

Klijent pokreće prevedeni poslužitelj iz susjednog projekta
[poslužitelj](../server/README.md) pa ga najprije izgradite:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Instalirajte ovisnosti

```bash
dotnet restore
```

## -3- Pokrenite primjer

```bash
dotnet run
```

Klijent prikazuje alat `add` i prijavljuje `Result: Sum 4`. Poruke zapisnika poslužitelja
mogu se pojaviti i na stderr-u.

## Automatizirani test

U punom klonu repozitorija slijedite [upute za testiranje u .NET-u](../../../tests/dotnet/README.md). Testni paket pokreće ovaj klijent i provjerava `Result: Sum 4` uz odgovore poslužitelja na protokol.

## Otklanjanje poteškoća

Ako klijent ne može pokrenuti poslužitelj, izgradite susjedni projekt `server` kao što je
prikazano iznad i provjerite verziju SDK-a. Zatim pokrenite klijent iz ovog direktorija.

## Provjerite svoje razumijevanje

Zašto najprije izgraditi poslužitelj? Ovaj klijent pokreće prevedeni sklop poslužitelja.

## Sažetak

Klijent pokreće poslužitelj, otkriva njegov alat i poziva ga.

## Što slijedi

Nastavite s [lekcijom o LLM klijentu](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->