# .NET: prvi strežnik

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) z uradnim C# SDK 2.4.1.

Zaženite lokalni strežnik .NET, ki ponuja orodje za seštevanje.

## Kaj se boste naučili

Zaženite strežnik prek stdio in preglejte njegovo orodje.

## Predpogoji

Uporabite [SDK za .NET 10 različice 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Za Inspector 2.18.0 namestite [Node.js 26.14.0 LTS](https://nodejs.org/).
Spodnje ukaze zaženite iz tega imenika.
Oglejte si [lekcijo o prvem strežniku](../../README.md).

SDK poskrbi za `server/discover`, metapodatke o različici in zmogljivostih za vsako zahtevo ter `resultType` polja. Samodejni test določi različico protokola, da se ta ne more tiho vrniti na starejše rokovanje.

## -1- Namestitev odvisnosti

```bash
dotnet restore
```

## -2- Zagon vzorca

```bash
dotnet run
```

Strežnik uporablja prenos stdio: na stdin čaka na odjemalca, dnevniška sporočila pa zapisuje na stderr. Pritisnite `Ctrl+C` za zaustavitev.

## -3- Preizkus vzorca

Inspector zažene svojo kopijo strežnika, zato vam ni treba pustiti delujočega strežnika iz 2. koraka. Zaženite naslednji ukaz:

Najprej izvedite gradnjo, nato pa zaženite prevedeni strežnik, da obnavljanje paketov ali izpis gradnje ne bo motil protokola:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

S tem bi se moral zagnati spletni strežnik z vizualnim vmesnikom, ki omogoča preizkus vzorca.

Ko je strežnik povezan, poskusite prikazati seznam orodij in zagnati `add`, z argumentoma 2 in 4 bi morali videti `Sum 6` v rezultatu.

### Preizkušanje v načinu CLI

Zaženete ga lahko neposredno v načinu CLI, tako da zaženete naslednji ukaz:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Seznam mora vsebovati `add` in njegova celoštevilska argumenta `a` ter `b`. Celotni
odgovori vključujejo polja protokola, kot sta `resultType`, `ttlMs`in
`cacheScope`. Dnevniška sporočila strežnika se lahko prikažejo tudi na stderr.

> [!NOTE]
> Metoda C# se kliče `Add`, vendar SDK MCP C# imena orodij objavlja v obliki snake_case, zato se orodje imenuje `add`.

Če želite priklicati orodje, vnesite:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Rezultat orodja mora vsebovati `Sum 3`.

> [!TIP]
> Več o tem si preberite v dokumentaciji za [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Samodejni preizkus protokola

V celotnem klonu repozitorija upoštevajte [navodila za preizkušanje .NET](../../../tests/dotnet/README.md). Z njimi zgradite ta strežnik ter preverite odkrivanje, seznam orodij, `add`in zavrnitev nepodprte različice protokola.

Če vaš register npm ne vsebuje določene izdaje Inspectorja, povezana
navodila za preizkušanje pojasnjujejo, kako ga zgraditi iz izvorne kode. Ohranite
`--protocol-era modern` da se izognete zastavljeni privzeti nastavitvi CLI.

## Odpravljanje težav

Če Inspector ne more zagnati strežnika, preverite, ali se je `dotnet build` končal in ali
prevedena datoteka DLL obstaja na zgoraj prikazani poti.

## Preverite svoje razumevanje

Zakaj je treba izvesti gradnjo, preden zaženete Inspector? Z zagonom prevedenega strežnika se izognete
zapisovanju izpisa gradnje v tok protokola stdio.

## Povzetek

Inspector zažene strežnik in prek stdio pokliče njegovo orodje za seštevanje.

## Kaj sledi

Nadaljujte z [svojim prvim odjemalcem](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->