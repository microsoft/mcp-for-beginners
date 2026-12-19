# Számológépszerver a .NET-ügyfélhez

Ez a lecke a következőre épül: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) a hivatalos C# SDK 2.4.1.

Készítsd el a .NET-ügyfél által használt számológépszervert.

## Amit megtanulsz

Indíts el egy stdio-kiszolgálót, és csatlakoztasd a hozzá tartozó ügyfélhez.

## Előfeltételek

Használd a [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (futtatókörnyezetet (10.0.15)) és a teljes adattár klónját.
Tekintsd át az [első ügyfélről szóló leckét](../../README.md).

## Összeállítás és futtatás

Ebből a könyvtárból:

```shell
dotnet build
dotnet run --no-build
```

A kiszolgáló stdio-kérésekre vár, és a stderr kimenetre naplóz. Az SDK kezeli a felderítést, a kérésenkénti protokollmetaadatokat és az eredményburkolókat. A `add` eszköz egész szám típusú argumentumokat fogad `a` és `b`; `a=2, b=4` ad vissza `Sum 6`.

Az [alapvető ügyfél](../dotnet/README.md) automatikusan elindítja az összeállított kiszolgálót. Ne hagyj külön kiszolgálófolyamatot futni hozzá.

## Tesztelés

Az adattár gyökeréből kövesd [a .NET tesztelési útmutatót](../../../tests/dotnet/README.md). A tesztcsomag egy szigorú `2026-07-28` ügyfelet használ a kiszolgáló felderítésére, a felsorolásra és a hívásra `add`, továbbá inicializálási kézfogás nélkül ellenőrzi a nem támogatott verziókra vonatkozó hibákat.

## Hibaelhárítás

Ha az ügyfél nem tudja elindítani a kiszolgálót, futtasd a következőt `dotnet build` ebben a könyvtárban
és ellenőrizd, hogy a .NET 10 SDK van-e kiválasztva.

## Ellenőrizd, hogy érted-e

Szükség van külön kiszolgálófolyamatra a .NET-ügyfélhez? Nem. Az ügyfél
automatikusan elindítja a lefordított kiszolgálót.

## Összefoglalás

A hozzá tartozó ügyfél alfolyamatként indítja el ezt a lefordított kiszolgálót.

## Mi következik?

Futtasd az [alapvető .NET-ügyfelet](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->