# .NET skaičiuotuvo klientas

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) su oficialiu C# SDK 2.4.1.

Paleiskite klientą, kuris paleidžia vietinį .NET skaičiuotuvo serverį.

## Ko išmoksite

Atraskite serverį ir iškvieskite jo sudėties įrankį per stdio.

## Būtinosios sąlygos

Naudokite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (10.0.15 vykdymo aplinką).
Naudokite visą saugyklos kloną ir komandas vykdykite iš šio katalogo.
Peržiūrėkite [pirmąją kliento pamoką](../../README.md).

Klientas nustato `McpClientOptions.ProtocolVersion` ties `2026-07-28`, todėl negalima grįžti prie senojo rankos paspaudimo protokolo. SDK aptinka serverį ir su kiekviena užklausa siunčia versijos bei galimybių metaduomenis.

## -1- Sukurkite serverį

Klientas paleidžia sukompiliuotą serverį iš gretimo
[serverio](../server/README.md) projekto, todėl pirmiausia jį sukurkite:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Įdiekite priklausomybes

```bash
dotnet restore
```

## -3- Paleiskite pavyzdį

```bash
dotnet run
```

Klientas išvardija `add` įrankį ir pateikia `Result: Sum 4`. Serverio žurnalo
pranešimai taip pat gali būti rodomi stderr.

## Automatinis testavimas

Jei turite visą saugyklos kloną, vadovaukitės [.NET testavimo instrukcijomis](../../../tests/dotnet/README.md). Testų rinkinys paleidžia šį klientą ir patikrina `Result: Sum 4` be serverio protokolo atsakymų.

## Trikčių šalinimas

Jei klientas negali paleisti serverio, sukurkite gretimą `server` projektą, kaip
parodyta pirmiau, ir patikrinkite SDK versiją. Tada paleiskite klientą iš šio katalogo.

## Pasitikrinkite, ar supratote

Kodėl pirmiausia reikia sukurti serverį? Šis klientas paleidžia sukompiliuotą serverio rinkinį.

## Santrauka

Klientas paleidžia serverį, aptinka jo įrankį ir jį iškviečia.

## Kas toliau

Tęskite skaitydami [LLM kliento pamoką](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->