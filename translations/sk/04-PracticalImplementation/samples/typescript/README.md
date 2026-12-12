# Praktický server v TypeScripte

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`a Zod
`4.6.7`. Toto je jedna z možností v rámci
[praktickej lekcie implementácie](../../README.md), ktorá zaberie približne 60–120
minút bez času na nastavenie a sťahovanie. Ovládajte základy TypeScriptu a nástrojov MCP.
Vytvoríte a spustíte server, vyskúšate jeho typovaný nástroj a zdroj
a zistíte, ktoré odpovede sú simulované.
SDK je knižnica používaná na vytváranie servera. Šablóna zdroja definuje
adresy s premennou časťou a validácia kontroluje typy argumentov nástrojov.
Udalosti monitorovania sú správy, ktoré program vysiela na zaznamenanie toho, čo sa stalo.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) ukazuje typovanú registráciu nástrojov, validáciu,
udalosti monitorovania a `test://{query}` šablónu zdroja. Jeho `demo-model`
výsledky dokončovania a vyhľadávania sú simulované; prihlasovacie údaje poskytovateľa nie sú
potrebné. Možnosti dokončovania nepredstavujú skutočnú implementáciu streamovania ani
generovania modelom.

## Inštalácia, zostavenie a spustenie

V tomto adresári:

```powershell
npm ci
npm run build
npm start
```

Server čaká na klienta cez štandardný vstup/výstup (stdio). Používa
`serveStdio` na spustenie aktuálneho protokolu a odmietnutie starších nadväzovaní spojenia
Otvorenia. Záznamy sa zapisujú na štandardný chybový výstup (stderr), nie na štandardný výstup (stdout),
, ktorý prenáša správy protokolu.
Zastavte ho stlačením Ctrl+C. Ak ho chcete vyskúšať bez nástroja Inspector, zastavte ho a spustite
nižšie uvedené spoločné testy; tie spúšťajú vlastný server.

## Otestovanie oboch implementácií Node

Spoločná testovacia súprava sa nachádza v súbore
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Nainštalujte aj jeho závislosť pre klienta:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Vďaka zisťovaniu môže klient zistiť, čo server podporuje. Štyri kontroly spustia
oba servery a pokrývajú zisťovanie, operácie s nástrojmi a zdrojmi, neplatné modely
a nepodporované verzie. Kontrolujú aj
metadáta výsledku a vyrovnávacej pamäte: metadáta vyrovnávacej pamäte opisujú, či možno výsledok
uložiť a znova použiť.
Očakávajte štyri úspešné testy a žiadne zlyhania. Ak chýba závislosť, skontrolujte,
či sa `npm ci` úspešne dokončilo v oboch adresároch. Ak chýba zostavenie, zopakujte
`npm run build` v tomto adresári.

## Kontrola skompilovaného servera

Najprv postupujte podľa pokynov na [nastavenie CLI nástroja Inspector](../../README.md#inspector-cli-setup) :

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Ukážka nemá HTTP listener ani implementáciu OAuth. OAuth je
rámec na udeľovanie prístupu k službám. Nevystavujte tento prenosový mechanizmus podprocesu
ako vzdialenú službu bez overovania.

## Kontrola a pokračovanie

Nájdite typovanú `completion` registráciu v súbore [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Čo server vráti bez kontaktovania modelu?

Server používa typovanú registráciu nástrojov a overuje vstupy. Výsledky dokončovania
a zdroja sú simulované; žiadny poskytovateľ sa nekontaktuje. Vráťte sa k
[praktickému cvičeniu lekcie](../../README.md#exercise) alebo vyskúšajte
[stránkovanie](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->