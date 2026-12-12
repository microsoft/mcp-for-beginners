# Nízkoúrovňové obslužné programy nástrojov

Táto lekcia sa riadi [špecifikáciou MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite miestny server s typovaným registrom nástrojov a nízkoúrovňovými obslužnými programami požiadaviek.

## Čo sa naučíte

Vypisovať nástroje a overovať ich argumenty pred vyvolaním obslužného programu.

## Predpoklady

Použite Node.js 26.14.0 LTS a modulárny SDK 2.4.0. Tento príklad zachováva typovaný
register nástrojov a inštaluje nízkoúrovňové obslužné programy metód reťazcov pre `tools/list`
a `tools/call` až po `McpServer.server`. Zod overuje argumenty ešte predtým, ako
sa spustia callbacky; SDK pridáva modernú obálku požiadavky a odpovede.
Najprv si pozrite [pokročilú lekciu o serveroch](../../README.md) .

## Inštalácia, zostavenie a spustenie

V tomto adresári:

```sh
npm ci
npm run build
npm start
```

Server zapisuje diagnostické informácie pri spustení na stderr a čaká na JSON-RPC na
stdin. Ticho na stdout neznamená zlyhanie. Zastavte ho pomocou **Ctrl+C**.

## Testovanie

```sh
npm test
```

Test zostaví ukážku, overí aritmetické callbacky a schémy JSON
a zavolá oba nástroje prostredníctvom oficiálneho klienta SDK pripnutého na verziu `2026-07-28`.

S Inspectorom 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Zoznam obsahuje `add` a `subtract`, pričom každý vyžaduje číselné `a` a `b`.
Volanie vráti textový výsledok obsahujúci odpoveď callbacku `3`.
Výsledok nástroja obsahuje aj zadané argumenty; pri skúšaní príkladu používajte necitlivé
hodnoty.

Použite `--tool-name add2` na vyskúšanie neznámeho nástroja alebo `--tool-arg a=1 c=2`
na vynechanie povinných `b`. Inspector môže odmietnuť neznáme názvy ešte pred odoslaním;
priame volanie sa dostane k serverovému `isError: true` výsledku. Neplatné
argumenty vrátia chybu nástroja s diagnostickou správou Zod, nie úspešný
aritmetický výsledok.

Pozrite si [zdieľanú sadu testov protokolu](../../../tests/javascript/README.md) pre
kontroly nespracovanej komunikácie a záložné riešenie Inspectoru z oficiálneho zdroja, keď register
neobsahuje pripnuté vydanie.

## Riešenie problémov

Ak príkaz nenájde zostavený súbor alebo balík, spustite `npm ci` a
`npm run build` v tomto adresári pred ďalším pokusom.

## Overte si porozumenie

Čo sa stane, keď volajúci vynechá povinný argument? Validátor nahlási
chybu nástroja namiesto vrátenia aritmetického výsledku.

## Zhrnutie

Register opisuje nástroje a overuje ich argumenty pred odoslaním.

## Čo ďalej

Vráťte sa k [pokročilej lekcii o serveroch](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->