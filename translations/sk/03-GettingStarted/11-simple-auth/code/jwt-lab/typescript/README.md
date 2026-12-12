# Naučte sa pracovať s podpísanými nárokmi JWT v TypeScripte

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto lokálne cvičenie podpisuje a overuje JSON Web Token ((JWT)) pomocou pevne stanoveného
výučbového tajného kľúča. Nespúšťa server MCP ani neimplementuje OAuth. Nepoužívajte
tento tajný kľúč ani vygenerované tokeny na skutočné overovanie.

## Čo sa naučíte

Podpísať JWT a prezrieť si nároky vrátené pri overovaní.

## Predpoklady

Použite Node.js 26.14.0 LTS a najprv si prečítajte
[lekciu o autentifikácii](../../../README.md) Potom v tomto adresári
nainštalujte uzamknuté závislosti:

```sh
npm ci
```

## Spustenie kódu

```sh
npm run build
```

```sh
npm start
```

Výstup obsahuje vygenerovaný token a dekódované nároky. Časy vydania a vypršania platnosti
sa líšia. Ak overenie zlyhá, skontrolujte chybové hlásenie vypísané programom; pri žiadosti o pomoc nezdieľajte
skutočné prihlasovacie údaje ani tokeny.

## Pojmy

JWT obsahuje nároky, napríklad subjekt a čas vypršania platnosti. Jeho podpis pomáha odhaliť
zmeny týchto nárokov; podpísanie tokenu neimplementuje prihlásenie cez OAuth.

## Overte si porozumenie

Mali by ste použiť pevne stanovený tajný kľúč z tohto cvičenia na skutočné overovanie? Nie. Je to
iba hodnota určená na výučbu.

## Zhrnutie

Príklad podpisuje a overuje výučbový token pomocou zdieľaného tajného kľúča.

## Čo ďalej

Preskúmajte [lokálne riešenie autorizácie JWT](../../../solution/typescript/README.md),
ktoré používa vygenerovaný tajný kľúč a kontroluje rozsah oprávnení.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->