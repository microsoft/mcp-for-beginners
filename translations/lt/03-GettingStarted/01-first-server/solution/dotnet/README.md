# Pirmasis .NET serveris

Šioje pamokoje naudojama [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) su oficialiu C# SDK 2.4.1.

Paleiskite vietinį .NET serverį, kuriame pateikiamas sudėties įrankis.

## Ko išmoksite

Paleisti serverį per stdio ir patikrinti jo įrankį.

## Būtinosios sąlygos

Naudokite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (vykdymo aplinką 10.0.15). Jei norite naudoti Inspector 2.18.0, įdiekite [Node.js 26.14.0 LTS](https://nodejs.org/).
Toliau pateiktas komandas vykdykite iš šio katalogo.
Peržiūrėkite [pirmosios serverio pamoką](../../README.md).

SDK pasirūpina `server/discover`kiekvienos užklausos versijos ir galimybių metaduomenimis bei `resultType` laukais. Automatiniame teste nustatyta protokolo versija, kad nebūtų tyliai grįžtama prie senesnio susitarimo.

## -1- Įdiekite priklausomybes

```bash
dotnet restore
```

## -2- Paleiskite pavyzdį

```bash
dotnet run
```

Serveris naudoja stdio transportą: jis laukia kliento stdin įvestyje, o žurnalo pranešimus siunčia į stderr. Paspauskite `Ctrl+C` norėdami jį sustabdyti.

## -3- Išbandykite pavyzdį

Inspector paleidžia atskirą serverio kopiją, todėl nereikia palikti veikiančio serverio, kurį paleidote atlikdami 2 veiksmą. Vykdykite šią komandą:

Pirmiausia sukurkite vykdomąjį failą, o tada paleiskite sukompiliuotą serverį, kad paketų atkūrimo ar kompiliavimo išvestis netrukdytų protokolui:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Turėtų pasileisti žiniatinklio serveris su vaizdine sąsaja, leidžiančia išbandyti pavyzdį.

Prisijungus serveriui, pabandykite išvardyti įrankius ir paleiskite `add`su argumentais 2 ir 4 – rezultate turėtumėte matyti `Sum 6` .

### Testavimas CLI režimu

Galite jį paleisti tiesiogiai CLI režimu, vykdydami šią komandą:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Sąraše turėtų būti `add` ir jo sveikųjų skaičių argumentai `a` bei `b`. Išsamiuose
atsakymuose yra protokolo laukų, tokių kaip `resultType`, `ttlMs`ir
`cacheScope`. Serverio žurnalai taip pat gali būti rodomi stderr sraute.

> [!NOTE]
> C# metodas iškviečiamas `Add`, tačiau MCP C# SDK įrankių pavadinimus pateikia snake_case, todėl įrankis vadinamas `add`.

Norėdami iškviesti įrankį, įveskite:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Įrankio rezultate turėtų būti `Sum 3`.

> [!TIP]
> Daugiau informacijos apie [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automatinis protokolo testas

Turėdami visą saugyklos kloną, vadovaukitės [.NET testavimo instrukcijomis](../../../tests/dotnet/README.md). Jomis sukuriamas šis serveris ir patikrinamas jo aptikimas, įrankių sąrašas, `add`ir nepalaikomos protokolo versijos atmetimas.

Jei jūsų npm registre nėra nurodytos Inspector laidos, susietose
testavimo instrukcijose paaiškinama, kaip ją sukurti iš pradinio kodo. Palikite
`--protocol-era modern` kad nebūtų naudojama senoji numatytoji CLI reikšmė.

## Trikčių šalinimas

Jei Inspector nepavyksta paleisti serverio, patikrinkite, ar `dotnet build` buvo atliktas ir
sukompiliuotas DLL failas yra anksčiau nurodytame kelyje.

## Pasitikrinkite, ar supratote

Kodėl prieš paleidžiant Inspector reikia sukurti vykdomąjį failą? Paleidus sukompiliuotą serverį, išvengiama
kompiliavimo išvesties įrašymo į stdio protokolo srautą.

## Santrauka

Inspector paleidžia serverį ir per stdio iškviečia jo sudėties įrankį.

## Kas toliau

Tęskite nuo temos [pirmojo kliento](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->