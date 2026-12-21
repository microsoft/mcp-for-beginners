# Klient kalkulačky .NET

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s oficiálnym C# SDK 2.4.1.

Spustite klienta, ktorý spúšťa lokálny server kalkulačky .NET.

## Čo sa naučíte

Vyhľadáte server a zavoláte jeho nástroj na sčítanie cez stdio.

## Predpoklady

Použite [súpravu .NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Použite úplnú kópiu repozitára a príkazy spúšťajte z tohto adresára.
Pozrite si [prvú lekciu o klientoch](../../README.md).

Klient napevno nastavuje verziu `McpClientOptions.ProtocolVersion` na `2026-07-28`, čím zabraňuje prechodu na starší spôsob nadviazania spojenia. SDK vyhľadá server a ku každej požiadavke odošle metadáta o verzii a možnostiach.

## -1- Zostavte server

Klient spúšťa zostavený server zo súrodeneckého projektu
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

Klient vypíše zoznam nástrojov a uvedie `add` nástroj a oznámi `Result: Sum 4`. Správy zo serverového denníka
sa môžu zobraziť aj na stderr.

## Automatizovaný test

V úplnej kópii repozitára postupujte podľa pokynov na [testovanie .NET](../../../tests/dotnet/README.md). Sada testov spustí tohto klienta a overí `Result: Sum 4` okrem odpovedí servera na úrovni protokolu.

## Riešenie problémov

Ak klient nedokáže spustiť server, zostavte súrodenecký projekt `server` tak, ako je
uvedené vyššie, a skontrolujte verziu SDK. Potom spustite klienta z tohto adresára.

## Overte si porozumenie

Prečo treba najprv zostaviť server? Tento klient spúšťa zostavenú zostavu servera.

## Zhrnutie

Klient spustí server, vyhľadá jeho nástroj a zavolá ho.

## Čo ďalej

Pokračujte lekciou o [klientovi LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->