# Több oda-vissza kört tartalmazó bemenet .NET-tel

A lecke a következő specifikációt célozza: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ismerje meg a(z) `InputRequiredException`, az időkorlátos védett állapotot és az SDK-alapú
elicitation-kezelőt, amely valódi felhasználói döntést kér. Olvassa el a
[személyazonosság és az újrajátszás határait](../../README.md#protect-continuation-state).

## Előfeltételek és beállítás

A szabványos könyvtárat használó tesztfuttatóhoz a .NET SDK 10.0.404 és a Python 3.13.17 szükséges.
Ebben a könyvtárban:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` és `ModelContextProtocol.AspNetCore` verzióját
-re rögzítettük, a célkeretrendszer pedig `net10.0`.
A minimálisan támogatott SDK-verzió 2.0.0; ez a minta az újabb, a tárolóban használt célverziót használja. A fordítás során a figyelmeztetések hibának számítanak.

## Futtassa

```powershell
dotnet run --no-build -- --client
```

A várt kimenet: `input_required: original request has ended`Írja be `brief` amikor a rendszer kéri, majd várja a(z)
Ismételje meg ezzel: `complete: brief note about MCP`vagy `decline`
vagy `cancel`; ne várjon megjegyzést. Az SDK visszaadja az állapotot, és csak azután próbálkozik újra, hogy a
kezelő visszaadja a felhasználó döntését.

HTTP esetén hagyja futni ezt a kiszolgálót:

```powershell
dotnet run --no-build -- --http
```

Egy másik terminálban:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Az interakció ugyanaz. Állítsa le a kiszolgálót a Ctrl+C billentyűkombinációval.

## Ellenőrzés

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Öt sikeres tesztre és a `preview_note` eszközre számítson. A tesztek elindítják és leállítják
a saját kiszolgálóikat. Az Inspector ellenőrzi a felderítést; az SDK-ügyfél tesztjei a teljes oda-vissza kört vizsgálják. Lásd:
Lásd [API-forráskód és bizonyítékok](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->