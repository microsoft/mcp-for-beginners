# .NET-számológép-kliens

Ez a lecke a következőt célozza meg: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) a hivatalos C# SDK 2.4.1.

Futtass egy klienst, amely elindít egy helyi .NET-számológép-kiszolgálót.

## Amit megtanulsz

Fedezd fel a kiszolgálót, és hívd meg az összeadási eszközét stdio-n keresztül.

## Előfeltételek

Használd a [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (10.0.15-ös futtatókörnyezetet).
Használj teljes repository-klónt, és a parancsokat ebből a könyvtárból futtasd.
Tekintsd át az [első kliensleckét](../../README.md).

Az ügyfél a `McpClientOptions.ProtocolVersion` értékre állítja `2026-07-28`, ezzel megakadályozza a visszaállást egy régi kézfogásra. Az SDK felderíti a kiszolgálót, és minden kéréssel együtt elküldi a verzió- és képességmetaadatokat.

## -1- A kiszolgáló lefordítása

A kliens a szomszédos
[server](../server/README.md) projektből indítja el a lefordított kiszolgálót, ezért előbb fordítsd le:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- A függőségek telepítése

```bash
dotnet restore
```

## -3- A példa futtatása

```bash
dotnet run
```

Az ügyfél felsorolja a `add` eszközt, és a következőt adja vissza `Result: Sum 4`. A kiszolgáló naplóüzenetei
az stderr kimeneten is megjelenhetnek.

## Automatizált teszt

Teljes repository-klónból kiindulva kövesd [a .NET-tesztekre vonatkozó utasításokat](../../../tests/dotnet/README.md). A tesztcsomag futtatja ezt a klienst, és ellenőrzi `Result: Sum 4` a kiszolgáló protokollválaszai mellett.

## Hibaelhárítás

Ha az ügyfél nem tudja elindítani a kiszolgálót, fordítsd le a szomszédos `server` projektet a
fentiek szerint, és ellenőrizd az SDK verzióját. Ezután ebből a könyvtárból futtasd az ügyfelet.

## Ellenőrizd, hogy megértetted-e

Miért kell először lefordítani a kiszolgálót? Ez az ügyfél a lefordított kiszolgáló-assemblyt indítja el.

## Összefoglalás

Az ügyfél elindítja a kiszolgálót, felderíti az eszközét, majd meghívja azt.

## Mi következik?

Folytasd az [LLM-kliens leckével](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->