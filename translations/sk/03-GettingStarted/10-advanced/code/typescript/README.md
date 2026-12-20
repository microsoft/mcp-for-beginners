# Nízkoúrovňové obslužné funkcie nástrojov

Táto lekcia sa zameriava na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite lokálny server s typovaným registrom nástrojov a nízkoúrovňovými obslužnými funkciami požiadaviek.

## Čo sa naučíte

Vypísať nástroje a overiť ich argumenty pred vyvolaním obslužnej funkcie.

## Predpoklady

Použite Node.js 26.14.0 LTS a modulárny SDK 2.4.0. Tento príklad zachováva typovaný
register nástrojov a inštaluje nízkoúrovňové obslužné funkcie reťazcových metód pre `tools/list`
a `tools/call` prostredníctvom `McpServer.server`. Zod overuje argumenty predtým, než sa spustia
spätné volania; SDK pridáva moderný obal požiadavky a odpovede.
Prečítajte si [lekciu o pokročilom serveri](../../README.md) najprv.

## Inštalácia, zostavenie a spustenie

V tomto adresári:

```sh
npm ci
npm run build
npm start
```

Server zapisuje diagnostické hlásenia pri spustení do stderr a čaká na JSON-RPC na
stdin. Ticho na stdout neznamená zlyhanie. Zastavte ho stlačením **Ctrl+C**.

## Testovanie

```sh
npm test
```

Test zostaví ukážku, skontroluje aritmetické spätné volania a schémy JSON,
a zavolá oba nástroje prostredníctvom oficiálneho klienta SDK pripnutého na `2026-07-28`.

S Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Zoznam obsahuje `add` a `subtract`, pričom každý vyžaduje číselné `a` a `b`.
Volanie vráti textový výsledok obsahujúci odpoveď spätného volania `3`.
Výsledok nástroja obsahuje aj zadané argumenty; pri skúšaní príkladu používajte necitlivé
hodnoty.

Použite `--tool-name add2` na vyskúšanie neznámeho nástroja alebo `--tool-arg a=1 c=2`
na vynechanie povinného `b`. Inspector môže odmietnuť neznáme názvy ešte pred odovzdaním požiadavky;
priame volanie dosiahne `isError: true` výsledok. Neplatné
argumenty vrátia chybu nástroja s diagnostickou správou Zod, nie úspešný
aritmetický výsledok.

Pozrite si [spoločnú sadu testov protokolu](../../../tests/javascript/README.md) pre
kontroly nespracovaných dát na linkovej vrstve a náhradný postup s Inspectorom z oficiálneho zdroja, keď register
neobsahuje pripnuté vydanie.

## Riešenie problémov

Ak príkaz nenájde zostavený súbor alebo balík, spustite `npm ci` a
`npm run build` v tomto adresári a potom to skúste znova.

## Overte svoje porozumenie

Čo sa stane, ak volajúci vynechá povinný argument? Validátor nahlási
chybu nástroja namiesto vrátenia aritmetického výsledku.

## Zhrnutie

Register opisuje nástroje a overuje ich argumenty pred odovzdaním požiadavky.

## Čo ďalej

Vráťte sa k [lekcii o pokročilom serveri.](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->