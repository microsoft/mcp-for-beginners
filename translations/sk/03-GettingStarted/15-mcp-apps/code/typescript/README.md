# Spustenie ukážky aplikácie MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite lokálny server MCP, ktorý poskytuje interaktívne rozhrania aplikácií kompatibilnému
hostiteľovi.

## Čo sa naučíte

Spustite server, pripojte hostiteľa a preskúmajte výsledok nástroja a jeho rozhranie.

## Predpoklady

Dokončite [lekciu MCP Apps](../../README.md), používajte Node.js 26.14.0 LTS a
začnite úplným klonom repozitára. Budete potrebovať VS Code s Copilotom alebo
pribaleného základného hostiteľa a prehliadač.

## Inštalácia

1. Prejdite do priečinka *my-app* .
1. Spustite `npm ci` na inštaláciu uzamknutých závislostí frontendu a backendu.

Pred spustením servera zostavte deklarácie backendu a používateľské rozhranie frontendu:

```sh
npm run build
```

Zostavenie skontroluje typy backendu a zapíše balík UI do `dist/mcp-app.html`.
Vygenerovaný výstup sa neukladá do repozitára. Spustite `npm test` na opätovné zostavenie a otestovanie
servera bez hostiteľa podporujúceho UI.

## Spustenie backendu

`npm start` spustí dva procesy: Vite pri zmenách znovu zostaví používateľské rozhranie aplikácie (`mcp-app.html`)
a `tsx` spustí server (`main.ts`). Skript funguje aj v systéme
Windows.

Táto aplikácia má dve časti: backend a hostiteľskú časť.

Spustite backend príkazom:

```sh
npm start
```

Tým sa spustí backend na adrese `http://127.0.0.1:3001/mcp`. Sprístupňuje `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`, ako aj aplikačný
nástroj s názvom `ping` (, nie odstránenú metódu ping protokolu). Všetky okrem `ping`
odkazujú na zdroj UI (`ui://...`) , ktorý hostiteľ vykreslí.

Ukážka je obmedzená na loopback a povoľuje originy prehliadača `http://127.0.0.1:8080`
a `http://localhost:8080`. Nesprístupňujte presmerovaný port verejne. Vzdialené
nasadenie vyžaduje výslovne dôveryhodné nastavenia Host/a Origin, HTTPS a
overovanie; nasadenie nie je súčasťou tohto lokálneho cvičenia.

## Možnosť 1: Otestujte aplikáciu vo Visual Studio Code

Keď backend beží, vyberte **Copilot** ako cieľ relácie VS Code.
Spustite **MCP: Add Server**, vyberte **HTTP**, a zadajte
`http://127.0.0.1:3001/mcp`. Pomenujte server, vyberte **Global** >
**Copilot Global**, a skontrolujte prípadné výzvy na potvrdenie dôvery.

Požiadajte Copilot, aby použil `get-faq` nástroj servera a skontrolujte výsledok nástroja.
Hostiteľ podporujúci MCP Apps dokáže vykresliť súvisiace rozhranie, ako v tomto
predchádzajúcom príklade vo VS Code:

![Rozhranie FAQ zobrazujúce odpoveď o záruke a pole na zadanie otázky.](../../../../../../translated_images/sk/vscode-ui.f2771dcfce25ca0f.webp)

## Možnosť 2: Otestujte aplikáciu pomocou hostiteľa

Táto lekcia obsahuje kópiu základného hostiteľa z
<https://github.com/modelcontextprotocol/ext-apps> v
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Nainštaluje sa a zostaví samostatne, takže nemusíte klonovať nadradený
repozitár. Tento repozitár obsahuje ďalších hostiteľov, ak chcete vyskúšať aj iných.

Nechajte backend z predchádzajúceho kroku spustený a potom v samostatnom termináli:

1. Prejdite do *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Nainštalujte závislosti:

    ```sh
    npm ci
    ```

1. Zostavte a spustite hostiteľa:

    ```sh
    npm start
    ```

    Hostiteľ je dostupný na adrese `http://localhost:8080` (a jeho sandbox na porte
    8081). Otvorte ho v prehliadači; pripojí sa k backendu na adrese
    `http://127.0.0.1:3001/mcp`. Hostiteľ zobrazuje výber servera a nástroja:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/sk/mcp-app.50dd20a779bea32f.webp)

Pribalený hostiteľ používa pevne určenú verziu `2026-07-28` a pri zlyhaní neopakuje požiadavku pomocou staršieho prenosu SSE
. Používajte Node.js 26.14.0 LTS a hostiteľa MCP Apps, ktorý podporuje túto
revíziu protokolu.

## Vyskúšajte aplikáciu

Vyskúšajte aplikáciu takto:

- Vyberte **tlačidlo Call Tool** s vybratou možnosťou `get-time` . Vrátená
  časová pečiatka sa mení:

    ![Výsledok nástroja zobrazujúci časovú pečiatku a indikátor načítavania rozhrania.](../../../../../../translated_images/sk/tool-result.cfec4814ce8e0146.webp)

Pred pokračovaním skontrolujte výsledok nástroja a vykreslené rozhranie.

## Riešenie problémov

Ak sa hostiteľ nedokáže pripojiť, skontrolujte, či backend stále beží na adrese
`http://127.0.0.1:3001/mcp`. Ak sa rozhranie nezobrazí, overte, či
váš hostiteľ podporuje MCP Apps, a skontrolujte výsledok nástroja.

## Overte svoje porozumenie

Poskytuje príklad lokálnej aplikácie overovanie určené na produkciu? Nie. Viaže sa na
loopback a pred vzdialeným nasadením potrebuje ďalšie bezpečnostné opatrenia.

## Zhrnutie

Hostiteľ MCP Apps dokáže vykresliť zdroj UI priradený k nástroju.

## Ďalší postup

Prezrite si [základného hostiteľa](../../ext-apps/examples/basic-host/README.md) a zistite,
ako vykresľuje rozhrania aplikácií.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->