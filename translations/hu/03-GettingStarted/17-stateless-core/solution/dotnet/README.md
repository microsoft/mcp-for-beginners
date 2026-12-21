# Állapotmentes mag .NET-tel

Ez a lecke a következőre épül: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ismerd meg a valódi felderítést, a kérésenkénti metaadatokat, az explicit handle-öket és a replikák közötti
engedélyezést. Olvasd el a [leckét és a csak helyi identitásra vonatkozó figyelmeztetést](../../README.md)
mielőtt HTTP-módban futtatnád.

## Előfeltételek és beállítás

A szabványos könyvtárat használó tesztfuttatóhoz a .NET SDK 10.0.404-es és a Python 3.13.17-es verzióját használd.
Ebben a könyvtárban:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` és `ModelContextProtocol.AspNetCore` verziója rögzítve
2.4.1, célként a `net10.0`. Az SDK által támogatott legalacsonyabb verzió a 2.0.0; ez a példa
az újabb, adattárban megadott célkeretrendszert használja. A fordítás során a figyelmeztetések hibának számítanak.

## Futtasd

```powershell
dotnet run --no-build -- --client
```

A várt eredmény: `Discovered 2026-07-28`, mindkét eszköz neve, valamint egy eredmény, amely tartalmazza `guide`.
A kliens rögzíti a verziót, és valódi felderítést végez örökölt tartalékmegoldás nélkül.

HTTP használatakor hagyd futni ezt a kiszolgálót:

```powershell
dotnet run --no-build -- --http
```

Egy másik terminálban:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

A várt eredmény egy JSON-eredmény, amely tartalmazza `guide`. A tesztek ellenőrzik, hogy a létrehozás és a
folytatás különböző replikákat használ-e. Állítsd le a kiszolgálót a Ctrl+C billentyűkombinációval.

## Ellenőrzés

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Öt sikeres tesztet és két felsorolt eszközt kell látnod. A tesztek elindítják, majd leállítják a saját kiszolgálóikat. Az API eredetével és a bizonyítékok korlátaival kapcsolatban lásd a
saját kiszolgálóikat. Az API eredetével és a bizonyítékok korlátaival kapcsolatban lásd a [leckét](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->