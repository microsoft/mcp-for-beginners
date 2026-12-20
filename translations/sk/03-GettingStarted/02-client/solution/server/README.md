# Kalkulačný server pre klienta .NET

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s oficiálnym C# SDK 2.4.1.

Vytvorte kalkulačný server, ktorý používa klient .NET.

## Čo sa naučíte

Spustite server cez stdio a pripojte ho k sprievodnému klientovi.

## Predpoklady

Použite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (prostredie runtime 10.0.15) a úplný klon repozitára.
Pozrite si [prvú lekciu o klientovi](../../README.md).

## Vytvorenie a spustenie

V tomto adresári:

```shell
dotnet build
dotnet run --no-build
```

Server čaká na požiadavky cez stdio a zapisuje protokol do stderr. SDK sa stará o zisťovanie, protokolové metadáta pre každú požiadavku a obálky výsledkov. Jeho `add` nástroj prijíma celočíselné argumenty `a` a `b`; `a=2, b=4` vracia `Sum 6`.

Základný [klient](../dotnet/README.md) automaticky spustí zostavený server. Nenechávajte kvôli nemu spustený samostatný proces servera.

## Testovanie

V koreňovom adresári repozitára postupujte podľa [pokynov na testovanie .NET](../../../tests/dotnet/README.md). Testovacia súprava používa prísneho `2026-07-28` klienta na vyhľadanie servera, vypísanie a volanie `add`a overenie chýb nepodporovanej verzie bez inicializačného handshaku.

## Riešenie problémov

Ak klient nedokáže spustiť server, spustite `dotnet build` v tomto adresári
a skontrolujte, či je vybraté rozhranie .NET 10 SDK.

## Overte si, čo ste sa naučili

Potrebuje klient .NET samostatný proces servera? Nie. Klient
automaticky spustí skompilovaný server.

## Zhrnutie

Sprievodný klient spúšťa tento skompilovaný server ako podproces.

## Čo ďalej

Spustite [základného klienta .NET](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->