# Kontroly protokolu JavaScriptu a TypeScriptu

Táto lekcia vychádza zo špecifikácie [špecifikácia MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Čo sa naučíte

Túto voliteľnú referenčnú príručku pre mierne pokročilých použite spolu s lekciou
[Testovanie a ladenie](../../08-testing/README.md).
Je zahrnutá v odhade 45–90 minút pre túto lekciu, bez času na prípravu.
Spustíte ukážkové testy a potom overíte, či servery správne odpovedajú
skutočnému klientovi MCP.

## Predpoklady

Dokončite lekciu [Prvý server v TypeScripte](../../01-first-server/solution/typescript/README.md).
Ak si chcete osviežiť znalosti nástrojov, zdrojov a výziev, pozrite si
[Základné koncepty](../../../01-CoreConcepts/README.md).
Použite Node.js 26.14.0 LTS a npm. Nasledujúce príkazy používajú Bash (Git Bash v systéme
Windows) z koreňového adresára úložiska. Prečítajte si [Modul 02](../../../02-Security/README.md)
pred prácou s ukážkami autentifikácie. Testy nevyžadujú skutočné prihlasovacie údaje.

## Ako kontroly fungujú

Každá ukážka má vlastné závislosti. Zdieľaný spúšťač importuje SDK 2.4.0
z ukážky first-server namiesto inštalácie ďalšej kópie. Adaptér Node
má verziu 2.1.2; ukážky používajúce rozšírenie MCP Apps určujú verziu 2.0.4.

## Krok 1: Inštalácia a zostavenie

Pred zostavením nainštalujte presné balíky uvedené v každom súbore lock. Nadriadený
[MCP Apps](../../15-mcp-apps/README.md) spúšťač zostavuje `my-app` tiež, takže oba
najprv potrebujú svoje balíky. Spustite tento blok v Bash:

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

Spustite vlastné testy ukážok z koreňového adresára úložiska:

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

## Krok 3: Testovanie serverov spoločne

Spustite zdieľanú sadu protokolových testov raz z koreňového adresára úložiska:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

V záverečnom súhrne testov Node hľadajte nulový počet zlyhaní. Ak spúšťač nahlási
chýbajúci balík SDK alebo `build/index.js`, skontrolujte, ktorú ukážku chyba
uvádza. Pred opätovným spustením kroku 3 dokončite oba cykly v kroku 1.

Spúšťač spustí deväť serverov, ktoré používajú štandardný vstup a výstup (stdio),
tri ciele HTTP a testovací hostiteľ pre MCP Apps. Ich klienti používajú
`2026-07-28` revíziu bez toho, aby prešli na staršiu verziu. Zisťujú
funkcie, vypisujú a volajú nástroje a čítajú zdroje, šablóny a výzvy,
ak sú k dispozícii. Ďalšie kontroly priamo preverujú správy: napríklad
nepodporovaná verzia vráti `-32022` a chýbajúci zdroj vráti `-32602`.

Tá istá sada prekladá a spúšťa skutočný samostatný
`02-client/client_example_typescript.ts`, ako aj spúšťa zostaveného základného
klienta.

Kontroly HTTP zahŕňajú smerovacie hlavičky, kontroly miestnych hodnôt Host a Origin,
zlyhania autentifikácie a kontroly tokenov z
[Jednoduchá autentifikácia](../../11-simple-auth/README.md):
rozsah, používateľa, vydavateľa, cieľovú skupinu a platnosť. Kontrolujú tiež
neprítomnosť hlavičiek protokolovej relácie a overujú, že neexistuje samostatný
stream GET.
Cvičenie s JWT používa výslovne zadané názvy súborov, nie stav pripojenia.
Samostatné laboratórium JWT je cvičením na podpisovanie tokenov, nie serverom MCP.

Testy klienta modelu simulujú poskytovateľa a pritom spúšťajú skutočný server
MCP. Nevyžadujú sa cloudové prihlasovacie údaje, nasadenie ani spoplatnené služby.
Vykresľovanie v prehliadači, živé volania poskytovateľa, externé integrácie editorov a
kontajnerové/cloudové nasadenie vyžadujú samostatné overenie.

## Inspector

Použite Inspector 2.18.0 s verziou `--protocol-era modern`. Ak register vráti chybu 404
pre túto verziu, zostavte
[oficiálne vydanie](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
namiesto náhrady starším balíkom. Testy SDK nie sú spusteniami Inspectora.

Inspector zjednodušuje výstup, ktorý zobrazuje. Zdieľané testy kontrolujú aj
polia v pôvodných protokolových správach.

## Overte si porozumenie

Znamená úspešný test klienta modelu, že váš živý poskytovateľ je nakonfigurovaný?
Nie. Odpoveď modelu je simulovaná; klient stále volá skutočný lokálny
server MCP.

## Zhrnutie a ďalší krok

Cielené testy kontrolujú jednotlivé ukážky. Zdieľaná sada kontroluje
správy, ktoré si klienti a servery vymieňajú. Vráťte sa k
[Testovaniu a ladeniu](../../08-testing/README.md) a naplánujte si vlastný test.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->