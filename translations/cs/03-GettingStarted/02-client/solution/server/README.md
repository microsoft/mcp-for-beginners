# Server kalkulačky pro klienta .NET

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s oficiálním C# SDK 2.4.1.

Sestavte server kalkulačky používaný klientem .NET.

## Co se naučíte

Spusťte server přes stdio a připojte jej k doprovodnému klientovi.

## Předpoklady

Použijte [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) a úplnou kopii repozitáře.
Projděte si [první lekci o klientovi](../../README.md).

## Sestavení a spuštění

Z tohoto adresáře:

```shell
dotnet build
dotnet run --no-build
```

Server čeká na požadavky přes stdio a zapisuje protokol do stderr. SDK zajišťuje zjišťování, metadata protokolu pro každý požadavek a obálky výsledků. Jeho `add` nástroj přijímá celočíselné argumenty `a` a `b`; `a=2, b=4` vrací `Sum 6`.

Základní [klient](../dotnet/README.md) spouští sestavený server automaticky. Nenechávejte kvůli němu běžet samostatný proces serveru.

## Testování

V kořeni repozitáře postupujte podle [pokynů k testování .NET](../../../tests/dotnet/README.md). Testovací sada používá přísného `2026-07-28` klienta ke zjištění serveru, výpisu a volání `add`, a ověření chyb nepodporované verze bez inicializačního handshaku.

## Řešení potíží

Pokud klient nedokáže spustit server, spusťte `dotnet build` v tomto adresáři
a zkontrolujte, zda je vybráno .NET 10 SDK.

## Ověřte si porozumění

Potřebujete pro klienta .NET samostatný proces serveru? Ne. Klient
spouští zkompilovaný server automaticky.

## Shrnutí

Doprovodný klient spouští tento zkompilovaný server jako podřízený proces.

## Co dál

Spusťte [základního klienta .NET](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->