# Skaičiuotuvo serveris .NET klientui

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) su oficialiu C# SDK 2.4.1.

Sukurkite skaičiuotuvo serverį, kurį naudoja .NET klientas.

## Ko išmoksite

Paleisti stdio serverį ir prijungti jį prie papildomo kliento.

## Būtinosios sąlygos

Naudokite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) ir visą saugyklos kloną.
Peržiūrėkite [pirmąją pamoką apie klientą](../../README.md).

## Sukurkite ir paleiskite

Šiame kataloge:

```shell
dotnet build
dotnet run --no-build
```

Serveris laukia stdio užklausų ir rašo žurnalus į stderr. SDK tvarko aptikimą, kiekvienos užklausos protokolo metaduomenis ir rezultatų apvalkalus. Jo `add` įrankis priima sveikųjų skaičių argumentus `a` ir `b`; `a=2, b=4` grąžina `Sum 6`.

Paprastas [klientas](../dotnet/README.md) automatiškai paleidžia sukurtą serverį. Nepalikite veikti atskiro serverio proceso.

## Testavimas

Saugyklos šakniniame kataloge vadovaukitės [.NET testavimo instrukcijomis](../../../tests/dotnet/README.md). Testų rinkinys naudoja griežtą `2026-07-28` klientą, kad aptiktų serverį, išvardytų ir iškviestų `add`bei patikrintų nepalaikomos versijos klaidas neatlikdamas inicijavimo pasikeitimo.

## Trikčių šalinimas

Jei klientas negali paleisti serverio, vykdykite `dotnet build` šiame kataloge
ir patikrinkite, ar pasirinktas .NET 10 SDK.

## Pasitikrinkite, ką išmokote

Ar .NET klientui reikia atskiro serverio proceso? Ne. Klientas
automatiškai paleidžia sukompiliuotą serverį.

## Santrauka

Papildomas klientas paleidžia šį sukompiliuotą serverį kaip antrinį procesą.

## Kas toliau

Paleiskite [paprastąjį .NET klientą](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->