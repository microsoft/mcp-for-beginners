# Kontroly protokolu JavaScriptu a TypeScriptu

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Čo sa naučíte

Túto voliteľnú referenčnú príručku pre pokročilých použite spolu s
[Testovanie a ladenie](../../08-testing/README.md).
Je súčasťou odhadu 45 až 90 minút na túto lekciu, bez času na nastavenie prostredia.
Spustíte ukážkové testy a potom skontrolujete, či servery správne odpovedajú
skutočnému klientovi MCP.

## Požiadavky

Dokončite [prvý server v TypeScripte](../../01-first-server/solution/typescript/README.md).
Ak si chcete osviežiť znalosti nástrojov, zdrojov a výziev, pozrite si
[Základné koncepty](../../../01-CoreConcepts/README.md).
Použite Node.js 26.14.0 LTS a npm. Nižšie uvedené príkazy používajú Bash (Git Bash v
systéme Windows) z koreňového adresára repozitára. Pred prácou s ukážkami autentifikácie si prečítajte [Modul 02](../../../02-Security/README.md)
Testy nevyžadujú skutočné prihlasovacie údaje.

## Ako kontroly fungujú

Každá ukážka má vlastné závislosti. Spoločný spúšťač importuje SDK 2.4.0
z ukážky first-server namiesto inštalácie ďalšej kópie. Adaptér Node
má verziu 2.1.2; ukážky, ktoré používajú rozšírenie MCP Apps, pripínajú verziu 2.0.4.

## Krok 1: Inštalácia a zostavenie

Pred zostavením nainštalujte presné balíky uvedené v každom súbore lockfile. Zostavuje sa aj nadradený
[MCP Apps](../../15-mcp-apps/README.md) spúšťač `my-app` sa tiež, takže oba
najprv potrebujú svoje balíky. Tento blok spustite v prostredí Bash:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## Krok 2: Testovanie jednotlivých ukážok

Spustite vlastné testy ukážok z koreňového adresára repozitára:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## Krok 3: Spustenie testov serverov spoločne

Spoločnú sadu protokolových testov spustite raz z koreňového adresára repozitára:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

V záverečnom súhrne testov Node hľadajte nulový počet zlyhaní. Ak spúšťač nahlási
chýbajúci balík SDK alebo `build/index.js`skontrolujte, ktorú ukážku chyba
uvádza. Pred opätovným spustením kroku 3 dokončite oba cykly v kroku 1.

Spúšťač spustí deväť serverov, ktoré používajú štandardný vstup a výstup (stdio),
tri HTTP ciele a testovacieho hostiteľa pre MCP Apps. Ich klienti používajú
`2026-07-28` revíziu bez prechodu na staršiu verziu. Vyhľadávajú
funkcie, vypisujú a volajú nástroje a čítajú zdroje, šablóny a výzvy
ak sú dostupné. Ďalšie kontroly priamo skúmajú správy: napríklad
nepodporovaná verzia vráti `-32022` a chýbajúci zdroj vráti `-32602`.

Tá istá sada testov transpiluje a spúšťa skutočný samostatný
`02-client/client_example_typescript.ts`, a zároveň spúšťa zostaveného základného
klienta.

Testy HTTP pokrývajú hlavičky smerovania, kontroly lokálnych hlavičiek Host a Origin,
zlyhania autentifikácie a kontroly tokenov z cvičenia
[Jednoduchá autentifikácia](../../11-simple-auth/README.md):
rozsahu, používateľa, vydavateľa, publika a platnosti. Kontrolujú tiež
neprítomnosť hlavičiek protokolovej relácie a overujú, že neexistuje samostatný
stream GET.
Cvičenie JWT používa výslovne zadané názvy súborov, nie stav pripojenia.
Samostatné laboratórne cvičenie JWT je cvičením na podpisovanie tokenov, nie serverom MCP.

Testy klienta modelu simulujú poskytovateľa a pritom spúšťajú skutočný server MCP.
Nie sú potrebné cloudové prihlasovacie údaje, nasadenie ani spoplatnené služby.
Vykresľovanie v prehliadači, živé volania poskytovateľa, integrácie s externými editormi a
kontajnerové/nasadenie do cloudu si vyžadujú samostatné overenie.

## Inspector

Použite Inspector 2.18.0 s `--protocol-era modern`Ak register vráti chybu 404
pre túto verziu, zostavte
[oficiálne vydanie](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
namiesto použitia staršieho balíka. Testy SDK nie sú spusteniami Inspectora.

Inspector zjednodušuje výstup, ktorý zobrazuje. Spoločné testy kontrolujú aj
polia v pôvodných protokolových správach.

## Overte si, čo ste sa naučili

Znamená úspešný test klienta modelu, že máte nakonfigurovaného živého poskytovateľa?
Nie. Odpoveď modelu je simulovaná; klient však stále volá skutočný lokálny
server MCP.

## Zhrnutie a ďalší krok

Cielené testy kontrolujú jednotlivé ukážky. Spoločná sada kontroluje
správy, ktoré si vymieňajú klienti a servery. Vráťte sa k časti
[Testovanie a ladenie](../../08-testing/README.md) a naplánujte si vlastný test.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->