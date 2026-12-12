# .NET – prvý server

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s oficiálnym# SDK 2.4.1.

Spustite lokálny server .NET, ktorý sprístupňuje nástroj na sčítanie.

## Čo sa naučíte

Spustíte server cez stdio a preskúmate jeho nástroj.

## Požiadavky

Použite [súpravu .NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Pre Inspector 2.18.0 nainštalujte [Node.js 26.14.0 LTS](https://nodejs.org/).
Nasledujúce príkazy spúšťajte z tohto adresára.
Pozrite si [lekciu o prvom serveri](../../README.md).

SDK zabezpečuje `server/discover`, metadáta verzie a schopností pre každú požiadavku a `resultType` polia. Automatizovaný test pevne nastavuje verziu protokolu, aby sa bez povšimnutia nemohol použiť starší handshake.

## -1- Nainštalujte závislosti

```bash
dotnet restore
```

## -2- Spustite ukážku

```bash
dotnet run
```

Server používa prenos stdio: čaká na klienta na stdin a zapisuje svoje protokolové správy na stderr. Stlačením `Ctrl+C` ho zastavíte.

## -3- Otestujte ukážku

Inspector spustí vlastnú kópiu servera, takže server z kroku 2 nemusíte nechať spustený. Spustite nasledujúci príkaz:

Najprv zostavte server a potom spustite skompilovaný server, aby obnovenie balíkov alebo výstup zostavovania nenarušili protokol:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Tým by sa mal spustiť webový server s vizuálnym rozhraním, v ktorom môžete ukážku otestovať.

Po pripojení servera skúste zobraziť zoznam nástrojov a spustiť `add`, s argumentmi 2 a 4. Vo výsledku by ste mali vidieť `Sum 6` vo výsledku.

### Testovanie v režime CLI

Môžete ho spustiť priamo v režime CLI nasledujúcim príkazom:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Zoznam by mal obsahovať `add` a jeho celočíselné argumenty `a` a `b`. Úplné
odpovede obsahujú polia protokolu, ako napríklad `resultType`, `ttlMs`, a
`cacheScope`. Protokolové správy servera sa môžu zobrazovať aj na stderr.

> [!NOTE]
> Metóda C# sa volá `Add`, ale súprava SDK MCP C# zverejňuje názvy nástrojov vo formáte snake_case, takže nástroj sa volá `add`.

Ak chcete vyvolať nástroj, zadajte:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Výsledok nástroja by mal obsahovať `Sum 3`.

> [!TIP]
> Viac informácií o [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automatizovaný test protokolu

V úplnej kópii repozitára postupujte podľa [pokynov na testovanie .NET](../../../tests/dotnet/README.md). Zostavia tento server a overia jeho rozpoznanie, zoznam nástrojov, `add`a odmietnutie nepodporovanej verzie protokolu.

Ak váš register npm neobsahuje pripnuté vydanie Inspectora, v prepojených
pokynoch na testovanie sa vysvetľuje, ako ho zostaviť zo zdrojového kódu. Ponechajte
`--protocol-era modern` , aby ste sa vyhli zastaranému predvolenému nastaveniu CLI.

## Riešenie problémov

Ak sa Inspectoru nepodarí spustiť server, skontrolujte, či sa dokončilo `dotnet build` a či
skompilovaný súbor DLL existuje na vyššie uvedenej ceste.

## Overte si, čo ste sa naučili

Prečo zostaviť server pred spustením Inspectora? Spustením skompilovaného servera sa zabráni
zapisovaniu výstupu zostavovania do prúdu protokolu stdio.

## Zhrnutie

Inspector spustí server a cez stdio zavolá jeho nástroj na sčítanie.

## Čo ďalej

Pokračujte lekciou [o svojom prvom klientovi](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->