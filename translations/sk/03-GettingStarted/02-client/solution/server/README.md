# Kalkulačný server pre klienta .NET

Táto lekcia sa zameriava na špecifikáciu [špecifikácia MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s oficiálnym C# SDK 2.4.1.

Vytvorte kalkulačný server používaný klientom .NET.

## Čo sa naučíte

Spustite server stdio a pripojte ho k sprievodnému klientovi.

## Predpoklady

Použite [súpravu .NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) a úplný klon repozitára.
Pozrite si [prvú lekciu o klientovi](../../README.md).

## Zostavenie a spustenie

V tomto adresári spustite:

```shell
dotnet build
dotnet run --no-build
```

Server čaká na požiadavky cez stdio a zapisuje protokol do stderr. SDK zabezpečuje zisťovanie, metadáta protokolu pre jednotlivé požiadavky a obálky výsledkov. Jeho `add` nástroj prijíma celočíselné argumenty `a` a `b`; `a=2, b=4` vracia `Sum 6`.

Základný [klient](../dotnet/README.md) automaticky spustí zostavený server. Nenechávajte preň spustený samostatný proces servera.

## Testovanie

V koreňovom adresári repozitára postupujte podľa [pokynov na testovanie .NET](../../../tests/dotnet/README.md). Súprava používa prísneho `2026-07-28` klienta na vyhľadanie servera, vypísanie a volanie `add`a overuje chyby nepodporovanej verzie bez inicializačného podania ruky.

## Riešenie problémov

Ak sa klientovi nedarí spustiť server, spustite `dotnet build` v tomto adresári
a skontrolujte, či je vybratá súprava .NET 10 SDK.

## Overte si, čo ste sa naučili

Potrebuje klient .NET samostatný serverový proces? Nie. Klient
automaticky spustí zostavený server.

## Zhrnutie

Sprievodný klient spúšťa tento zostavený server ako podproces.

## Čo ďalej

Spustite [základného klienta .NET](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->