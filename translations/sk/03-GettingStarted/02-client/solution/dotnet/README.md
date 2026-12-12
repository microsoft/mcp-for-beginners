# .NET klient kalkulačky

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s oficiálnym C# SDK 2.4.1.

Spustite klienta, ktorý spúšťa lokálny server kalkulačky .NET.

## Čo sa naučíte

Objavíte server a cez stdio zavoláte jeho nástroj na sčítanie.

## Predpoklady

Použite [súpravu .NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Použite úplný klon repozitára a spúšťajte príkazy z tohto adresára.
Pozrite si [prvú lekciu o klientovi](../../README.md).

Klient pevne nastavuje `McpClientOptions.ProtocolVersion` na `2026-07-28`, čím sa zabraňuje návratu k zastaranému nadviazaniu spojenia. SDK objaví server a pri každej požiadavke odošle metadáta o verzii a schopnostiach.

## -1- Zostavte server

Klient spúšťa skompilovaný server zo susedného
[server](../server/README.md) projektu, preto ho najprv zostavte:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Nainštalujte závislosti

```bash
dotnet restore
```

## -3- Spustite ukážku

```bash
dotnet run
```

Klient vypíše `add` a nahlási `Result: Sum 4`. Správy servera sa môžu zobrazovať aj na stderr.
Správy servera sa môžu zobrazovať aj na stderr.

## Automatizované testovanie

V úplnom klone repozitára postupujte podľa [pokynov na testovanie .NET](../../../tests/dotnet/README.md). Súprava testov spúšťa tohto klienta a kontroluje `Result: Sum 4` okrem odpovedí servera na protokol.

## Riešenie problémov

Ak klient nedokáže spustiť server, zostavte susedný `server` projekt podľa
pokynov vyššie a skontrolujte verziu SDK. Potom spustite klienta z tohto adresára.

## Overte si svoje znalosti

Prečo treba najprv zostaviť server? Tento klient spúšťa skompilovanú zostavu servera.

## Zhrnutie

Klient spustí server, objaví jeho nástroj a zavolá ho.

## Čo ďalej

Pokračujte [lekciou o klientovi LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->