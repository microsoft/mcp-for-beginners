# Kontroly protokolu JavaScriptu a TypeScriptu

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Co se naučíte

Tento volitelný referenční materiál pro pokročilé použijte společně s
[Testováním a laděním](../../08-testing/README.md).
Je součástí odhadu 45–90 minut pro tuto lekci, bez započítání nastavení.
Spustíte ukázkové testy a poté ověříte, zda servery správně odpovídají
skutečnému klientovi MCP.

## Předpoklady

Dokončete kurz [První server v TypeScriptu](../../01-first-server/solution/typescript/README.md).
Opakování témat nástrojů, zdrojů a promptů najdete v části
[Základní pojmy](../../../01-CoreConcepts/README.md).
Použijte Node.js 26.14.0 LTS a npm. Níže uvedené příkazy používají Bash (Git Bash v systému
Windows) z kořene repozitáře. Před prací s ukázkami ověřování si přečtěte [Modul 02](../../../02-Security/README.md)
. Testy nevyžadují skutečné přihlašovací údaje.

## Jak kontroly fungují

Každá ukázka má vlastní závislosti. Sdílený runner importuje SDK 2.4.0
z ukázky first-server, místo aby instaloval další kopii. Adaptér Node
má verzi 2.1.2; ukázky používající rozšíření MCP Apps mají připnutou verzi 2.0.4.

## Krok 1: Instalace a sestavení

Před sestavením nainstalujte přesné balíčky uvedené v každém lockfile. Nadřazený
[MCP Apps](../../15-mcp-apps/README.md) launcher se také sestavuje `my-app` , takže oba
nejprve potřebují své balíčky. Tento blok spusťte v Bash:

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

## Krok 2: Testování jednotlivých ukázek

Spusťte vlastní testy ukázek z kořene repozitáře:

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

## Krok 3: Testování serverů společně

Spusťte sdílenou sadu protokolových testů jednou z kořene repozitáře:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

V závěrečném souhrnu testů Node hledejte nulový počet chyb. Pokud runner nahlásí
chybějící balíček SDK nebo `build/index.js`, zkontrolujte, kterou ukázku chyba
uvádí. Před opětovným spuštěním kroku 3 dokončete obě smyčky v kroku 1.

Runner spouští devět serverů, které používají standardní vstup a výstup (stdio),
tři cíle HTTP a testovací hostitel pro MCP Apps. Jejich klienti používají
`2026-07-28` revizi, aniž by přešli na starší verzi. Vyhledávají
funkce, vypisují a volají nástroje a čtou zdroje, šablony a prompty,
pokud jsou k dispozici. Další kontroly přímo zkoumají zprávy: například
nepodporovaná verze vrací `-32022` a chybějící zdroj vrací `-32602`.

Stejná sada také transpiluju a spouští skutečný samostatný
`02-client/client_example_typescript.ts`a také spouští sestavený základní
klient.

Kontroly HTTP pokrývají směrovací hlavičky, místní kontroly Host a Origin,
selhání ověřování a kontroly tokenů z
[Jednoduché ověřování](../../11-simple-auth/README.md):
rozsah, uživatele, vydavatele, cílovou skupinu a dobu platnosti. Kontrolují také
nepřítomnost hlaviček protokolové relace a ověřují, že neexistuje samostatný
stream GET.
Cvičení s JWT používá výslovně zadané názvy souborů, nikoli stav připojení.
Samostatná laboratoř JWT je cvičení na podepisování tokenů, nikoli server MCP.

Testy klienta modelu simulují poskytovatele a přitom spouštějí skutečný server MCP.
Nejsou potřeba cloudové přihlašovací údaje, nasazení ani zpoplatněné služby.
Vykreslování v prohlížeči, živá volání poskytovatele, externí integrace editorů a
kontejnerové/nasazení do cloudu vyžadují samostatné ověření.

## Inspector

Použijte Inspector 2.18.0 s `--protocol-era modern`. Pokud registr vrací pro tuto verzi chybu 404, sestavte
místo toho
[oficiální vydání](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
namísto použití staršího balíčku. Testy SDK nejsou spuštěním Inspectoru.

Inspector zjednodušuje výstup, který zobrazuje. Sdílené testy také kontrolují
pole v původních zprávách protokolu.

## Ověřte si porozumění

Znamená úspěšný test klienta modelu, že je váš živý poskytovatel nakonfigurován?
Ne. Odpověď modelu je simulovaná; klient přesto volá skutečný místní
server MCP.

## Shrnutí a další krok

Zaměřené testy kontrolují jednotlivé ukázky. Sdílená sada kontroluje
zprávy, které si klienti a servery vyměňují. Vraťte se k části
[Testování a ladění](../../08-testing/README.md) a naplánujte si vlastní test.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->