# .NET: prvý server

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s oficiálnym C# SDK 2.4.1.

Spustite lokálny server .NET, ktorý sprístupňuje nástroj na sčítanie.

## Čo sa naučíte

Spustite server cez stdio a prezrite si jeho nástroj.

## Požiadavky

Použite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Pre Inspector 2.18.0 nainštalujte [Node.js 26.14.0 LTS](https://nodejs.org/).
Príkazy uvedené nižšie spustite z tohto adresára.
Prečítajte si [lekciu o prvom serveri](../../README.md).

SDK sa stará o `server/discover`, metadáta verzie a možností pre každú požiadavku a `resultType` polia. Automatizovaný test nastavuje konkrétnu verziu protokolu, aby nedošlo k tichému prechodu na staršiu verziu pri nadviazaní spojenia.

## -1- Nainštalujte závislosti

```bash
dotnet restore
```

## -2- Spustite ukážku

```bash
dotnet run
```

Server používa prenos stdio: čaká na klienta na štandardnom vstupe a zapisuje správy protokolu na štandardný chybový výstup. Stlačením `Ctrl+C` ho zastavíte.

## -3- Otestujte ukážku

Inspector spustí vlastnú kópiu servera, takže nemusíte nechať bežať tú z 2. kroku. Spustite nasledujúci príkaz:

Najskôr zostavte projekt a potom spustite skompilovaný server, aby obnova balíkov alebo výstup zostavovania nezasahovali do protokolu:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Tým by sa mal spustiť webový server s vizuálnym rozhraním, ktoré vám umožní otestovať ukážku.

Po pripojení servera skúste vypísať nástroje a spustiť `add`, s argumentmi 2 a 4 by ste mali vo výsledku vidieť `Sum 6` .

### Testovanie v režime CLI

Môžete ho spustiť priamo v režime CLI spustením nasledujúceho príkazu:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Zoznam by mal obsahovať `add` a jeho celočíselné argumenty `a` a `b`. Úplné
odpovede zahŕňajú polia protokolu, ako sú `resultType`, `ttlMs`, a
`cacheScope`. Správy servera sa môžu zobrazovať aj na štandardnom chybovom výstupe.

> [!NOTE]
> Metóda C# sa volá `Add`, ale MCP C# SDK zverejňuje názvy nástrojov vo formáte snake_casesnake_case, takže nástroj sa volá `add`.

Ak chcete vyvolať nástroj, zadajte:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Výsledok nástroja by mal obsahovať `Sum 3`.

> [!TIP]
> Viac informácií o [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automatizovaný test protokolu

V úplnej kópii repozitára postupujte podľa pokynov na [testovanie .NET](../../../tests/dotnet/README.md). Zostavia tento server a skontrolujú zisťovanie nástrojov, ich výpis, `add`a odmietnutie nepodporovanej verzie protokolu.

Ak váš register npm neobsahuje pripnuté vydanie Inspectora, odkazované
pokyny na testovanie vysvetľujú, ako ho zostaviť zo zdrojového kódu. Ponechajte
`--protocol-era modern` aby ste sa vyhli staršiemu predvolenému nastaveniu CLI.

## Riešenie problémov

Ak Inspector nedokáže spustiť server, skontrolujte, či sa `dotnet build` dokončilo a
či skompilovaný DLL súbor existuje na vyššie uvedenej ceste.

## Overte si, čo ste sa naučili

Prečo treba zostaviť projekt pred spustením Inspectora? Spustením skompilovaného servera sa zabráni
zápisu výstupu zostavovania do prúdu protokolu stdio.

## Zhrnutie

Inspector spustí server a cez stdio zavolá jeho nástroj na sčítanie.

## Čo ďalej

Pokračujte lekciou [o svojom prvom klientovi](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->