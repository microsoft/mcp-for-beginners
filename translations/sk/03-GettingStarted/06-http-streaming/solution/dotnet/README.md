# Server Streamable HTTP pre .NET

Táto lekcia používa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s oficiálnym C# SDK 2.4.1.

Spustite lokálny kalkulačkový server cez Streamable HTTP.

## Čo sa naučíte

Nájdete a zavoláte nástroj na sčítanie na HTTP serveri.

## Predpoklady

Použite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) a [Node.js 26.14.0 LTS](https://nodejs.org/) (pre Inspector 2.18.0).
Spustite nižšie uvedené príkazy z tohto adresára.
Pozrite si [lekciu Streamable HTTP](../../README.md).

SDK obsluhuje bezstavové požiadavky s `server/discover`, metadátami verzie a možností pre každú požiadavku a `resultType` polia. Súčasní HTTP klienti odosielajú `Mcp-Method` a pri volaniach nástrojov aj `Mcp-Name`; neprebieha inicializačné nadviazanie spojenia ani nevzniká protokolová relácia.

## -1- Inštalácia závislostí

```bash
dotnet restore
```

## -2- Spustenie ukážky

```bash
dotnet run
```

Server sa predvolene viaže na `127.0.0.1:3001` a obsluhuje MCP cez Streamable
HTTP na `/mcp`. Predvolený zoznam povolených hostiteľov povoľuje iba názvy loopbacku a
adresy. Požiadavky bez hlavičky `Origin` sa prijímajú; poskytnutá hlavička
`Origin` sa musí presne zhodovať so schémou a autoritou požiadavky. Táto lokálna
ukážka nemá autentifikáciu. Pred vzdialeným sprístupnením pridajte HTTPS a autorizáciu a nakonfigurujte
`AllowedHosts` pre názov hostiteľa, na ktorom bude nasadená.

## -3- Testovanie ukážky

Pred spustením nižšie uvedeného príkazu otvorte samostatný terminál a (uistite sa, že server stále beží).

Keď server beží v jednom termináli, otvorte ďalší terminál a spustite nasledujúci príkaz:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Tým by sa mal spustiť webový server s vizuálnym rozhraním, ktoré vám umožní otestovať ukážku.

> Vyberte **Streamable HTTP** ako typ prenosu a nastavte URL na `http://127.0.0.1:3001/mcp`.

Po pripojení servera: 

- skúste vypísať zoznam nástrojov a spustiť `add_numbers`, s argumentmi 2 a 4 by ste mali vo výsledku vidieť 6.

> [!NOTE]
> Metóda C# sa volá `AddNumbers`; MCP C# SDK ju zverejňuje v snake_case ako `add_numbers`.

### Testovanie v režime CLI

Môžete ho spustiť priamo v režime CLI spustením nasledujúceho príkazu:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

Zoznam by mal obsahovať `add_numbers` so vstupnými celočíselnými hodnotami `a` a `b`. Úplné
odpovede zahŕňajú aj `resultType`, `ttlMs`, a `cacheScope`.

Ak chcete zavolať nástroj, zadajte:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Výsledok nástroja by mal obsahovať `3`.

> [!TIP]
> Ďalšie informácie o [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automatizovaný test protokolu

V úplnej kópii repozitára postupujte podľa [pokynov na testovanie .NET](../../../tests/dotnet/README.md). Testovacia súprava overuje zisťovanie, výpis, `add_numbers`, chyby nepodporovanej verzie, hlavičky metadát HTTP, absenciu protokolových relácií a odmietanie nedôveryhodných zdrojov, neuvedených hostiteľov a samostatných streamov GET.

Ak váš register npm neobsahuje pripnuté vydanie Inspectora, v odkazovaných
pokynoch na testovanie sa vysvetľuje, ako ho zostaviť zo zdrojového kódu. Ponechajte
`--protocol-era modern` aby ste sa vyhli zastaranému predvolenému nastaveniu CLI.

## Riešenie problémov

Ak sa Inspector nedokáže pripojiť, skontrolujte, či server beží na porte 3001 a
či ste vybrali Streamable HTTP s vyššie uvedeným koncovým bodom.

## Overte si porozumenie

Vyžaduje táto ukážka na loopbacke overenie totožnosti volajúcich? Nie. Pridajte vhodnú autorizáciu
a opatrenia pre nasadenie pred jej vzdialeným sprístupnením.

## Zhrnutie

Lokálny server spracúva volania kalkulačkového nástroja cez Streamable HTTP.

## Čo ďalej

Pokračujte s [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->