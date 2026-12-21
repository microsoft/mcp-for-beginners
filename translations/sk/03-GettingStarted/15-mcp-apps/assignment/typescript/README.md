# Zadanie: aplikácia Kameň, papier, nožnice

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto je úvodný projekt pre stdio, nie súbor na skopírovanie do iného projektu.

## Čo sa naučíte

Rozšírte prezentáciu výsledku nástroja v aplikácii MCP.

## Predpoklady

Preštudujte si [lekciu MCP Apps](../../README.md) a použite Node.js 26.14.0 LTS
s úplným klonom repozitára.

## Zostavenie a spustenie

Z tohto adresára:

```sh
cd my-app
npm ci
npm run build
```

Z `my-app`, nakonfigurujte moderného hostiteľa s podporou MCP Apps na spustenie servera
pomocou `node --import tsx main.ts`, alebo použite Inspector na jeho spustenie a zavolanie:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Výsledok uvádza výhru, prehru alebo remízu; voľba servera je náhodná.
Hostiteľ alebo Inspector spustí server cez štandardný vstup a výstup
(stdio), preto nespúšťajte samostatný `npm start` pre toto pripojenie.

## Rozšíriť aplikáciu

Nástroj `play-rps` odkazuje na pribalený `ui://get-time/mcp-app.html` zdroj.
Rozšírte prezentáciu výsledkov v `src/mcp-app.ts`, potom znova zostavte. Použite
[úplný príklad HTTP](../../code/typescript/README.md) na pripojenie k
pribalenému hostiteľovi prehliadača namiesto konfigurácie hostiteľa stdio pre počítač.

## Riešenie problémov

Ak sa nepodarí načítať zdroj UI, znova ho zostavte z `my-app` na vygenerovanie jeho HTML.
Ak sa Inspector nepodarí nainštalovať z vášho registra, pozrite si
[alternatívu v podobe zostavenia zo zdrojového kódu](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Overte si, čo ste pochopili

Obsahuje tento štartovací projekt stdio hostiteľa prehliadača? Nie. Na testovanie v prehliadači použite prepojený príklad HTTP
a jeho hostiteľa.

## Zhrnutie

Hostiteľ vykresľuje zdroj aplikácie prepojený s `play-rps` nástrojom.

## Čo ďalej

Porovnajte svoje zmeny s [kompletným príkladom HTTP](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->