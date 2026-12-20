# Naučte sa pracovať s podpísanými nárokmi JWT v TypeScripte

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto miestne cvičenie podpisuje a overuje JSON Web Token (JWT) pomocou pevného
výučbového tajomstva. Nespúšťa server MCP ani neimplementuje OAuth. Nepoužívajte
tajomstvo ani vygenerované tokeny na skutočnú autentifikáciu.

## Čo sa naučíte

Podpísať JWT a skontrolovať nároky vrátené pri overení.

## Predpoklady

Použite Node.js 26.14.0 LTS a najprv si prečítajte
[lekciu o autentifikácii](../../../README.md) najprv. V tomto adresári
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

Výstup obsahuje vygenerovaný token a dekódované nároky. Časy vydania a uplynutia platnosti
sa líšia. Ak overenie zlyhá, skontrolujte chybu vypísanú programom; pri žiadosti o pomoc
nezdieľajte skutočné prihlasovacie údaje ani tokeny.

## Pojmy

JWT prenáša nároky, napríklad subjekt a dátum uplynutia platnosti. Jeho podpis pomáha odhaliť
zmeny týchto nárokov; podpísanie tokenu neimplementuje prihlásenie cez OAuth.

## Overte si porozumenie

Mali by ste používať pevné tajomstvo z tohto laboratória na skutočnú autentifikáciu? Nie. Je
určené iba na výučbu.

## Zhrnutie

Príklad podpisuje a overuje výučbový token pomocou zdieľaného tajomstva.

## Čo ďalej

Preskúmajte [miestne riešenie autorizácie JWT](../../../solution/typescript/README.md),
ktoré používa vygenerované tajomstvo a kontroluje rozsah oprávnení.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->