# Praktický server v JavaScripte

Táto lekcia je zameraná na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite Node.js `26.14.0`, `@modelcontextprotocol/server` a testovacieho klienta `2.4.0`,
a Zod `4.6.7`. Toto je jedna z možností v
[lekcii o praktickej implementácii](../../README.md), ktorej absolvovanie sa odhaduje na 60–120
minút bez započítania nastavenia a sťahovania. Ovládajte základy JavaScriptu a nástrojov MCP.
Spustíte server, otestujete nástroj a zdroj a zistíte, ktoré
odpovede sú simulované.
SDK je knižnica používaná na vytváranie servera. Šablóna zdroja definuje
adresy s premennou časťou; validácia schémy kontroluje, či majú argumenty nástroja
očakávaný tvar. Monitorovacia udalosť je správa, ktorú program vyšle
na zaznamenanie toho, čo sa stalo.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) predvádza nástroj na dopĺňanie, šablónovaný
`search://{query}` zdroj, validáciu schémy a lokálne monitorovacie udalosti.
Identifikátor modelu je `demo-model`: odpovede, počty tokenov a oneskorenia sú
simulované. Nekontaktuje sa žiadny poskytovateľ AI ani vyhľadávania a nejde o príklad generovania
streamovaného obsahu. Tokeny sú časti textu používané modelom; počty tokenov v tomto príklade
sú simulované, nejde o merania využitia modelu.

## Inštalácia a spustenie

V tomto adresári:

```powershell
npm ci
npm start
```

Server čaká na klienta cez štandardný vstup/a výstup ((stdio)). Nevpisujte
doň príkazy shellu. Záznamy sa zapisujú na štandardný chybový výstup ((stderr)); štandardný výstup
((stdout)) je vyhradený pre správy MCP.
Server zastavíte stlačením Ctrl+C. Ak ho chcete otestovať bez nástroja Inspector, zastavte ho
a spustite nižšie uvedenú spoločnú testovaciu sadu; tá spustí vlastný server.

Implementácia používa metódy SDK `registerTool` a `registerResource`
Metóda `serveStdio` začína komunikáciu pomocou aktuálneho protokolu a
odmieta staršie nadviazania spojenia. Samotný zoznam podporovaných verzií
neurčuje spôsob odosielania správ.

## Spustenie spoločných testov protokolu

Testovacia sada spustí tento server aj zostavenú variantu v TypeScripte:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Zisťovanie umožňuje klientovi zistiť, čo server podporuje. Štyri testy
overujú skutočné zisťovanie, nástroj na dopĺňanie, neplatný vstup modelu,
šablóny zdrojov a ich čítanie, konzistentný zoznam nástrojov, požiadavku a
metadáta vyrovnávacej pamäte, nepodporované verzie a absenciu starších nadviazaní spojenia. Metadáta vyrovnávacej pamäte
opisujú, či možno výsledok uložiť a znova použiť.
Používajú skutočné oficiálne SDK a surové správy stdio, nie napodobeninu protokolu.
Očakávajte štyri úspešné testy a žiadne zlyhania. Ak `npm ci` zlyhá, skontrolujte verziu Node.js a
pripojenie k registru balíkov. Ak testovacia sada nenájde
zostavenie TypeScriptu, pred spustením zopakujte kroky inštalácie a zostavenia `npm test`.

## Kontrola servera

Najprv postupujte podľa pokynov na [nastavenie CLI nástroja Inspector](../../README.md#inspector-cli-setup) .
V tomto adresári:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Príkazy nástroja Inspector spúšťané samostatne inak predvolene používajú staršiu éru protokolu.
Táto ukážka nemá vzdialený poslucháč ani implementáciu OAuth. OAuth je
rámec na udeľovanie prístupu k službám; hranicu dôvery tu tvorí
lokálny proces, ktorý spúšťa server.

## Overenie a pokračovanie

Nájdite `completion` registráciu v súbore [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Čo
vracia bez kontaktovania modelu?

Server overuje vstupy nástroja a poskytuje šablónu zdroja; jeho odpovede na dopĺňanie
aj vyhľadávanie sú simulované. Vráťte sa k
[praktickému cvičeniu lekcie](../../README.md#exercise) alebo vyskúšajte
[stránkovanie](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->