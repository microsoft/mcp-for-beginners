# Būsenos neturintis branduolys su .NET

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sužinokite apie tikrąjį aptikimą, kiekvienos užklausos metaduomenis, aiškias rankenas ir tarp replikų vykdomą
autorizavimą. Prieš paleisdami HTTP režimą, perskaitykite [pamoką ir įspėjimą dėl tapatybės, naudojamos tik vietoje](../../README.md)
.

## Būtinosios sąlygos ir paruošimas

Standartinės bibliotekos testų vykdyklei naudokite .NET SDK 10.0.404 ir Python 3.13.17.
Šiame kataloge:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` ir `ModelContextProtocol.AspNetCore` yra fiksuoti ties
2.4.1, taikant `net10.0`. Minimali palaikoma SDK versija yra 2.0.0; šiame pavyzdyje naudojama
naujesnė repozitorijos tikslinė versija. Kompiliuojant įspėjimai laikomi klaidomis.

## Paleiskite

```powershell
dotnet run --no-build -- --client
```

Tikėkitės `Discovered 2026-07-28`, abiejų įrankių pavadinimų ir rezultato, kuriame yra `guide`.
Klientas fiksuoja reviziją ir atlieka tikrąjį aptikimą, nenaudodamas pasenusio atsarginio varianto.

Naudodami HTTP režimą, palikite šį serverį veikti:

```powershell
dotnet run --no-build -- --http
```

Kitame terminale:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Tikėkitės JSON rezultato, kuriame yra `guide`. Testai patikrina, kad sukūrimas ir
tęsinys vyksta naudojant skirtingas replikas. Sustabdykite serverį paspausdami Ctrl+C.

## Patikrinkite

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Tikėkitės, kad bus sėkmingai atlikti penki testai ir pateikti du įrankiai. Testai paleidžia ir sustabdo savo
serverius. Informacija apie API kilmę ir įrodymų ribotumus pateikta [pamokoje](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->