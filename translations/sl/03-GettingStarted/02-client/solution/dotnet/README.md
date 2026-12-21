# .NET calculator client

Ta lekcija je namenjena specifikaciji [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) z uradnim C## SDK 2.4.1.

Zaženite odjemalca, ki zažene lokalni strežnik kalkulatorja .NET.

## Kaj se boste naučili

Odkrijte strežnik in prek stdio pokličite njegovo orodje za seštevanje.

## Predpogoji

Uporabite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (izvajalno okolje 10.0.15).
Uporabite polni klon repozitorija in ukaze izvajajte iz tega imenika.
Oglejte si [prvo lekcijo o odjemalcu](../../README.md).

Odjemalec zaklene `McpClientOptions.ProtocolVersion` na `2026-07-28`, kar preprečuje prehod na zastarelo rokovanje. SDK odkrije strežnik ter z vsako zahtevo pošlje metapodatke o različici in zmožnostih.

## -1- Zgradite strežnik

Odjemalec zažene prevedeni strežnik iz projekta
[strežnika](../server/README.md) v sosednjem imeniku, zato ga najprej zgradite:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Namestite odvisnosti

```bash
dotnet restore
```

## -3- Zaženite vzorec

```bash
dotnet run
```

Odjemalec izpiše `add` orodje in sporoči `Result: Sum 4`. Dnevniška sporočila strežnika se lahko izpišejo tudi na stderr.
Sporočila se lahko izpišejo tudi na stderr.

## Samodejni preizkus

V polnem klonu repozitorija upoštevajte [navodila za testiranje .NET](../../../tests/dotnet/README.md). Zbirka preizkusov zažene tega odjemalca in preveri `Result: Sum 4` poleg odgovorov strežnika na protokol.

## Odpravljanje težav

Če odjemalec ne more zagnati strežnika, zgradite sosednji `server` projekt, kot je
prikazano zgoraj, in preverite različico SDK-ja. Nato zaženite odjemalca iz tega imenika.

## Preverite svoje razumevanje

Zakaj je treba najprej zgraditi strežnik? Ta odjemalec zažene prevedeni strežniški sklop.

## Povzetek

Odjemalec zažene strežnik, odkrije njegovo orodje in ga pokliče.

## Kaj sledi

Nadaljujte z lekcijo o [odjemalcu LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->