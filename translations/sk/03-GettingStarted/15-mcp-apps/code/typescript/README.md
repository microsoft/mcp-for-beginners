# Spustenie ukážky aplikácie MCP

Táto lekcia sa riadi špecifikáciou [špecifikácia MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite lokálny server MCP, ktorý poskytuje interaktívne rozhrania aplikácií kompatibilnému
hostiteľovi.

## Čo sa naučíte

Spustíte server, pripojíte hostiteľa a prezriete si výsledok nástroja aj jeho rozhranie.

## Predpoklady

Dokončite [lekciu MCP Apps](../../README.md), použite Node.js 26.14.0 LTS a
začnite úplným klonom repozitára. Budete potrebovať VS Code s Copilotom alebo
zahrnutého základného hostiteľa a prehliadač.

## Inštalácia

1. Prejdite do priečinka *my-app* .
1. Spustite `npm ci` a nainštalujte uzamknuté závislosti frontendu a backendu.

Pred spustením servera vytvorte deklarácie backendu a používateľské rozhranie frontendu:

```sh
npm run build
```

Zostavenie skontroluje typy backendu a zapíše balík používateľského rozhrania do `dist/mcp-app.html`.
Vygenerovaný výstup sa neukladá do repozitára. Spustite `npm test` na opätovné zostavenie a vyskúšanie
servera bez hostiteľa, ktorý podporuje používateľské rozhranie.

## Spustenie backendu

`npm start` spustí dva procesy: Vite pri zmenách opätovne zostavuje používateľské rozhranie aplikácie (`mcp-app.html`)
a `tsx` spúšťa server (`main.ts`). Skript funguje aj v systéme
Windows.

Táto aplikácia má dve časti: backend a hostiteľa.

Backend spustíte takto:

```sh
npm start
```

Tým sa spustí backend na adrese `http://127.0.0.1:3001/mcp`. Sprístupňuje `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`a nástroj aplikácie
s názvom `ping` (nie odstránenú metódu ping protokolu). Všetky okrem `ping`
odkazujú na zdroj používateľského rozhrania (`ui://...`) ktorý hostiteľ vykresľuje.

Ukážka prijíma iba spojenia zo slučkovej adresy a povoľuje pôvody prehliadača `http://127.0.0.1:8080`
a `http://localhost:8080`. Nesprístupňujte preposlaný port verejne. Vzdialené
nasadenie vyžaduje explicitné dôveryhodné nastavenia Host/a Origin, HTTPS a
overenie; nasadenie nie je súčasťou tohto lokálneho cvičenia.

## Možnosť 1: Otestovanie aplikácie vo Visual Studio Code

Keď backend beží, vyberte **Copilot** ako cieľ relácie vo VS Code.
Spustite **MCP: Add Server**, vyberte **HTTP**, a zadajte
`http://127.0.0.1:3001/mcp`. Pomenujte server a vyberte **Globálne** >
**Copilot Global**, a skontrolujte prípadné výzvy na potvrdenie dôvery.

Požiadajte Copilota, aby použil nástroj servera `get-faq` a skontrolujte výsledok nástroja.
Hostiteľ podporujúci MCP Apps dokáže vykresliť súvisiace rozhranie, ako v tomto
predchádzajúcom príklade vo VS Code:

![Rozhranie často kladených otázok zobrazuje odpoveď o záruke a pole na zadanie otázky.](../../../../../../translated_images/sk/vscode-ui.f2771dcfce25ca0f.webp)

## Možnosť 2: Otestovanie aplikácie pomocou hostiteľa

Táto lekcia obsahuje kópiu základného hostiteľa z projektu
<https://github.com/modelcontextprotocol/ext-apps> v priečinku
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Inštaluje sa a zostavuje samostatne, takže nemusíte klonovať nadradený
repozitár. Obsahuje aj ďalších hostiteľov, ak chcete vyskúšať iných.

Nechajte backend z predchádzajúceho kroku spustený a v samostatnom termináli:

1. Prejdite do priečinka *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Nainštalujte závislosti:

    ```sh
    npm ci
    ```

1. Zostavte a spustite hostiteľa:

    ```sh
    npm start
    ```

    Tým sa hostiteľ sprístupní na adrese `http://localhost:8080` (a jeho sandbox na porte
    8081). Otvorte ho v prehliadači; pripojí sa k backendu na adrese
    `http://127.0.0.1:3001/mcp`. Hostiteľ zobrazuje výber servera a nástroja:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/sk/mcp-app.50dd20a779bea32f.webp)

Zahrnutý hostiteľ používa pevnú verziu `2026-07-28` a neskúša opätovné pripojenie pomocou staršieho prenosu SSE
. Použite Node.js 26.14.0 LTS a hostiteľa MCP Apps, ktorý podporuje túto
revíziu protokolu.

## Vyskúšanie aplikácie

Vyskúšajte aplikáciu takto:

- Vyberte **tlačidlo Call Tool** s vybratou možnosťou `get-time` . Vrátená hodnota
  časovej značky sa mení:

    ![Výsledok nástroja zobrazuje časovú značku a indikátor načítavania rozhrania.](../../../../../../translated_images/sk/tool-result.cfec4814ce8e0146.webp)

Pred pokračovaním skontrolujte výsledok nástroja a vykreslené rozhranie.

## Riešenie problémov

Ak sa hostiteľ nedokáže pripojiť, skontrolujte, či backend stále beží na adrese
`http://127.0.0.1:3001/mcp`. Ak sa rozhranie nezobrazí, overte, či
váš hostiteľ podporuje MCP Apps, a skontrolujte výsledok nástroja.

## Overte si porozumenie

Poskytuje príklad lokálnej aplikácie overovanie vhodné pre produkčné prostredie? Nie. Viaže sa na
slučkovú adresu a pred vzdialeným nasadením vyžaduje ďalšie bezpečnostné opatrenia.

## Zhrnutie

Hostiteľ MCP Apps dokáže vykresliť zdroj používateľského rozhrania priradený k nástroju.

## Čo ďalej

Prezrite si [základného hostiteľa](../../ext-apps/examples/basic-host/README.md) a zistite,
ako vykresľuje rozhrania aplikácií.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->