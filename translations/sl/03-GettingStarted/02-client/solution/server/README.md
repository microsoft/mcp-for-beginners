# Strežnik kalkulatorja za odjemalca .NET

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) z uradnim C# SDK 2.4.1.

Izdelajte strežnik kalkulatorja, ki ga uporablja odjemalec .NET.

## Kaj se boste naučili

Zaženite strežnik stdio in ga povežite s spremljevalnim odjemalcem.

## Predpogoji

Uporabite [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (izvajalno okolje 10.0.15) in celoten klon repozitorija.
Oglejte si [prvo lekcijo za odjemalca](../../README.md).

## Izdelava in zagon

V tem imeniku:

```shell
dotnet build
dotnet run --no-build
```

Strežnik čaka na zahteve prek stdio in beleži sporočila v stderr. SDK poskrbi za odkrivanje, metapodatke protokola za vsako zahtevo in ovojnice rezultatov. Njegovo `add` orodje sprejema celoštevilske argumente `a` in `b`; `a=2, b=4` vrne `Sum 6`.

Osnovni [odjemalec](../dotnet/README.md) samodejno zažene zgrajeni strežnik. Ne puščajte ločenega procesa strežnika v teku, ko ga uporabljate.

## Preizkus

V korenu repozitorija upoštevajte [navodila za testiranje .NET](../../../tests/dotnet/README.md). Zbirka testov uporablja strogega `2026-07-28` odjemalca za odkrivanje strežnika, izpis in klic `add`, ter preveri napake zaradi nepodprtih različic brez rokovanja za inicializacijo.

## Odpravljanje težav

Če odjemalec ne more zagnati strežnika, zaženite `dotnet build` v tem imeniku
in preverite, ali je izbran SDK .NET 10.

## Preverite svoje razumevanje

Ali odjemalec .NET potrebuje ločen proces strežnika? Ne. Odjemalec
samodejno zažene prevedeni strežnik.

## Povzetek

Spremljevalni odjemalec zažene ta prevedeni strežnik kot podproces.

## Kaj sledi

Zaženite [osnovnega odjemalca .NET](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->