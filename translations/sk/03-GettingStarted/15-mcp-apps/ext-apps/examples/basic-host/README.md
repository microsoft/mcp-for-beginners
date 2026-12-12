# Príklad: Základný hostiteľ

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lokálny referenčný hostiteľ, ktorý sa pripája k aktuálnym serverom MCP a vykresľuje
používateľské rozhrania nástrojov v izolovanom iframe s odlišným pôvodom. Nie je to produkčná
bezpečnostná hranica pre ľubovoľné nedôveryhodné aplikácie.

Tento základný hostiteľ možno tiež použiť na testovanie MCP aplikácií počas lokálneho vývoja.

## Čo sa naučíte

Pripojte hostiteľa k lokálnemu aplikačnému serveru a preskúmajte, ako vykresľuje používateľské rozhranie nástroja.

## Predpoklady

Použite Node.js 26.14.0 LTS a prehliadač. Začnite úplným klonom repozitára a
preštudujte si [lekciu MCP Apps](../../../README.md).

## Kľúčové súbory

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - Hostiteľ React
  na výber nástrojov, parametrov a správu iframe.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Vonkajší
  proxy iframe s validáciou a obojsmerným preposielaním správ.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Pripojenie k serveru,
  volanie nástrojov a nastavenie AppBridge.

## Začíname

Spustite `npm test` na regresnú kontrolu témy pomocou Vitest 4 a
`npm run build` na kontrolu typov a zostavenie oboch hostiteľských stránok.
Najprv zostavte a spustite [server aplikácie](../../../code/typescript/README.md).
Potom z tohto adresára spustite hostiteľa:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Predvolene sa hostiteľ pripája k `http://127.0.0.1:3001/mcp` pomocou pripnutého
`2026-07-28` vyhľadávania, bez SSE alebo staršej záložnej možnosti. Oba porty hostiteľa
8080 a 8081 musia byť voľné. Servery sa viažu iba na `127.0.0.1` a odmietajú
neuvedené hlavičky Host a Origin. Nakonfigurujte rôzne koncové body MCP pomocou JSON
poľa v `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

V prehliadači vyberte server a `get-time` nástroj, potom vyberte **Zavolať
nástroj**. Skontrolujte vrátenú časovú značku a vykreslené rozhranie; časová značka
sa líši.

## Architektúra

Tento príklad používa vzor sandboxu s dvojitým prvkom iframe na izoláciu používateľského rozhrania:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Prečo dva iframy?**

- Vonkajší iframe funguje na samostatnom origine (port 8081), čím sa zabraňuje priamemu
  prístupu k hostiteľovi.
- Vnútorný iframe prijíma HTML prostredníctvom `srcdoc` a obmedzujú ho sandbox
  atribúty.
- Správy prechádzajú cez vonkajší iframe, ktorý ich overuje a preposiela.

Oddelenie pôvodu a obmedzenia sandboxu obmedzujú prístup k DOM hostiteľa.
Skontrolujte validáciu správ, CSP, povolené domény zdrojov, autorizáciu,
a konfiguráciu nasadenia predtým, než začnete dôverovať obsahu externej aplikácie.

## Riešenie problémov

Ak sa hostiteľ nedokáže pripojiť, skontrolujte, či je aplikačný server spustený na
`http://127.0.0.1:3001/mcp` a či sú porty 8080 a 8081 voľné.
Ak sa rozhranie nezobrazí, skontrolujte výsledok nástroja a znova zostavte používateľské rozhranie aplikačného
servera.

## Overte si, čomu rozumiete

Nahrádzajú obmedzenia iframe kontrolu bezpečnostných opatrení aplikácie? Nie.
Skontrolujte aj validáciu správ, povolenia a nastavenia nasadenia.

## Zhrnutie

Hostiteľ sa pripája k serveru MCP a vykresľuje jeho prepojený aplikačný zdroj.

## Čo ďalej

Vráťte sa k [lekcii MCP Apps](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->