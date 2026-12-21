# Įvestis su keliais užklausos ir atsakymo ciklais naudojant .NET

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sužinokite `InputRequiredException`, ribotos trukmės apsaugotą būseną ir SDK
elicitation tvarkyklę, kuri prašo naudotojo priimti realų sprendimą. Perskaitykite
[tapatybės ir pakartojimo ribas](../../README.md#protect-continuation-state).

## Būtinosios sąlygos ir sąranka

Naudokite .NET SDK 10.0.404 ir Python 3.13.17 standartinės bibliotekos testų vykdyklei.
Šiame kataloge:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` ir `ModelContextProtocol.AspNetCore` yra užfiksuoti ties versija
2.4.1, skirta `net10.0`. Minimali palaikoma SDK versija yra 2.0.0; šiame pavyzdyje naudojama
naujesnė repozitorijaus tikslinė versija. Kompiliuojant įspėjimai laikomi klaidomis.

## Paleiskite

```powershell
dotnet run --no-build -- --client
```

Turėtumėte matyti `input_required: original request has ended`. Įveskite `brief` kai
paraginti, tada turėtumėte matyti `complete: brief note about MCP`. Pakartokite su `decline`
arba `cancel`; pastabos neturėtų būti. SDK grąžina būseną ir bando dar kartą tik po to, kai
tvarkyklė grąžina naudotojo sprendimą.

Jei naudojate HTTP, palikite šį serverį veikiantį:

```powershell
dotnet run --no-build -- --http
```

Kitame terminale:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Sąveika tokia pati. Sustabdykite serverį paspausdami Ctrl+C.

## Patikrinkite

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Turėtumėte matyti penkis sėkmingai išlaikytus testus ir `preview_note` įrankį. Testai paleidžia ir sustabdo
savo serverius. Inspector tikrina aptikimą; SDK kliento testai išbando
visą užklausos ir atsakymo ciklą. Žr. [API šaltinius ir įrodymus](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->