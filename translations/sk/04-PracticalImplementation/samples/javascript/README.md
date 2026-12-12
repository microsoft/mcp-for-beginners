# Praktický server v JavaScripte

Táto lekcia je zameraná na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite Node.js `26.14.0`, `@modelcontextprotocol/server` a testovacieho klienta `2.4.0`,
a Zod `4.6.7`. Toto je jedna z možností v
[praktickej lekcii implementácie](../../README.md), odhadovanej na 60–120
minút bez času na inštaláciu a sťahovanie. Ovládajte základy JavaScriptu a nástrojov MCP.
Spustíte server, vyskúšate nástroj a zdroj a zistíte, ktoré
odpovede sú simulované.
SDK je knižnica používaná na vytváranie servera. Šablóna zdroja definuje
adresy s premenlivou časťou; overovanie schémy kontroluje, či majú argumenty nástroja
očakávaný tvar. Udalosť monitorovania je správa, ktorú program odošle
na zaznamenanie toho, čo sa stalo.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) ukazuje nástroj na dopĺňanie, šablónový
`search://{query}` zdroj, overovanie schémy a lokálne udalosti monitorovania.
Identifikátor modelu je `demo-model`: odpovede, počty tokenov a oneskorenia sú
simulované. Nekontaktuje sa žiadny poskytovateľ AI ani vyhľadávania a nejde o príklad generovania
streamovaného výstupu. Tokeny sú časti textu, ktoré používa model; počty tokenov v tomto príklade sú
simulované, nejde o merania používania modelu.

## Inštalácia a spustenie

V tomto adresári:

```powershell
npm ci
npm start
```

štandardný vstup/výstup (stdio). Nezadávajte doň
príkazy shellu. Záznamy sa zapisujú na štandardný chybový výstup (stderr); štandardný výstup
(stdout) je vyhradený pre správy MCP.
Server zastavíte stlačením Ctrl+C. Ak ho chcete vyskúšať bez nástroja Inspector, zastavte ho
a spustite nižšie uvedenú spoločnú testovaciu súpravu; tá spustí vlastný server.

Implementácia používa metódy SDK `registerTool` a `registerResource`
metódy. `serveStdio` spúšťa komunikáciu pomocou aktuálneho protokolu a
odmieta staršie spôsoby nadviazania spojenia. Samotný zoznam podporovaných verzií
neurčuje spôsob odosielania správ.

## Spustenie spoločných testov protokolu

Testovacia súprava spustí tento server aj zostavenú variantu v TypeScripte:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Vďaka zisťovaniu môže klient zistiť, čo server podporuje. Štyri testy
overujú skutočné zisťovanie, nástroj na dopĺňanie, neplatný vstup modelu,
šablóny a načítanie zdrojov, konzistentný zoznam nástrojov, metadáta požiadaviek a
vyrovnávacej pamäte, nepodporované verzie a absenciu starších nadviazaní spojenia. Metadáta vyrovnávacej pamäte
opisujú, či možno výsledok uložiť a opätovne použiť.
Používajú skutočné oficiálne SDK a nespracované správy stdio, nie simulovaný protokol.
Očakávajte štyri úspešné testy a žiadne zlyhania. Ak `npm ci` zlyhá, skontrolujte verziu Node.js a
pripojenie k registru balíkov. Ak testovacia súprava nenájde zostavenie
v TypeScripte, pred spustením zopakujte kroky inštalácie a zostavenia `npm test`.

## Kontrola a pokračovanie

Postupujte podľa pokynov na [nastavenie nástroja Inspector CLI](../../README.md#inspector-cli-setup) najskôr.
V tomto adresári:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Príkazy nástroja Inspector spúšťané ad hoc inak predvolene používajú starší protokol.
Táto ukážka nemá vzdialený poslucháč ani implementáciu OAuth. OAuth je
rámec na udeľovanie prístupu k službám; hranicu dôvery tu tvorí
lokálny proces, ktorý spúšťa server.

## Overenie a pokračovanie

Nájdite `completion` registráciu v súbore [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Čo vráti
bez kontaktovania modelu?

Server overuje vstupy nástrojov a poskytuje šablónu zdroja; jeho odpovede nástroja na dopĺňanie aj vyhľadávania sú simulované. Vráťte sa k
cvičeniu lekcie
[alebo vyskúšajte](../../README.md#exercise) stránkovanie
[.](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->