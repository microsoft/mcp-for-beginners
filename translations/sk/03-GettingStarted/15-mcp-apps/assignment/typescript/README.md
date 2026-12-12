# Zadanie: aplikácia Kameň, papier, nožnice

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto je štartovací projekt pre stdio, nie súbor, ktorý treba skopírovať do iného projektu.

## Čo sa naučíte

Rozšírte prezentáciu výsledku nástroja v aplikácii MCP.

## Predpoklady

Pozrite si [lekciu MCP Apps](../../README.md) a použite Node.js 26.14.0 LTS
s úplným klonom repozitára.

## Zostavenie a spustenie

Z tohto adresára:

```sh
cd my-app
npm ci
npm run build
```

Od `my-app`, nakonfigurujte moderného hostiteľa s podporou MCP Apps, aby spustil server
pomocou `node --import tsx main.ts`, alebo použite Inspector na spustenie servera a volanie jeho nástrojov:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Výsledok uvádza výhru, prehru alebo remízu; výber servera je náhodný.
Hostiteľ alebo Inspector spustí server cez štandardný vstup a výstup
(stdio), preto nespúšťajte samostatný `npm start` pre toto pripojenie.

## Rozšírte aplikáciu

Tento `play-rps` nástroj odkazuje na pribalený `ui://get-time/mcp-app.html` zdroj.
Rozšírte prezentáciu výsledkov v `src/mcp-app.ts`, potom znova zostavte. Použite
[úplný príklad HTTP](../../code/typescript/README.md) na pripojenie k
zahrnutému hostiteľovi prehliadača namiesto konfigurácie desktopového hostiteľa stdio.

## Riešenie problémov

Ak sa zdroj používateľského rozhrania nedá načítať, znova ho zostavte z `my-app` na vygenerovanie jeho HTML.
Ak sa Inspector nedá nainštalovať z vášho registra, pozrite si
[alternatívu zostavenia zo zdrojového kódu](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Overte si svoje porozumenie

Obsahuje tento stdio starter hostiteľa prehliadača? Nie. Použite prepojený HTTP
príklad a jeho hostiteľa na testovanie v prehliadači.

## Zhrnutie

Hostiteľ vykresľuje zdroj aplikácie prepojený s `play-rps` nástrojom.

## Čo ďalej

Porovnajte svoje zmeny s [úplným príkladom HTTP](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->