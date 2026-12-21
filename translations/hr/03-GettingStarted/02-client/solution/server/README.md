# Poslužitelj kalkulatora za .NET klijent

Ova lekcija odnosi se na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) uz službeni C# SDK 2.4.1.

Izradite poslužitelj kalkulatora koji upotrebljava .NET klijent.

## Što ćete naučiti

Pokrenuti stdio poslužitelj i povezati ga s pratećim klijentom.

## Preduvjeti

Upotrijebite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) i potpunu kopiju repozitorija.
Pogledajte [prvu lekciju o klijentu](../../README.md).

## Izrada i pokretanje

U ovom direktoriju:

```shell
dotnet build
dotnet run --no-build
```

Poslužitelj čeka zahtjeve putem stdio sučelja i zapisuje zapisnike u stderr. SDK obrađuje otkrivanje, metapodatke protokola za svaki zahtjev i omotnice rezultata. Njegov `add` alat prima cjelobrojne argumente `a` i `b`; `a=2, b=4` vraća `Sum 6`.

Taj [osnovni klijent](../dotnet/README.md) automatski pokreće izrađeni poslužitelj. Nemojte ostavljati zaseban proces poslužitelja pokrenutim za njega.

## Testiranje

U korijenu repozitorija slijedite [upute za .NET testiranje](../../../tests/dotnet/README.md). Testni paket upotrebljava strogog `2026-07-28` klijenta za otkrivanje poslužitelja, popisivanje i pozivanje `add`, a zatim provjerava pogreške zbog nepodržane verzije bez rukovanja inicijalizacijom.

## Otklanjanje poteškoća

Ako klijent ne može pokrenuti poslužitelj, pokrenite `dotnet build` u ovom direktoriju
i provjerite je li odabran .NET 10 SDK.

## Provjerite svoje razumijevanje

Treba li .NET klijentu zaseban proces poslužitelja? Ne. Klijent
automatski pokreće kompilirani poslužitelj.

## Sažetak

Prateći klijent pokreće ovaj kompilirani poslužitelj kao podproces.

## Što slijedi

Pokrenite [osnovni .NET klijent](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->