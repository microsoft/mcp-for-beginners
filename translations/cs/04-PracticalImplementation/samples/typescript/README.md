# Praktický server v TypeScriptu

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použijte Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`, a Zod
`4.6.7`. Toto je jedna z možností v rámci
[praktické implementační lekce](../../README.md), jejíž odhadovaná délka je 60–120
minut bez započítání instalace a stahování. Měli byste znát základy TypeScriptu a nástroje MCP.
Vytvoříte a spustíte server, vyzkoušíte jeho typovaný nástroj a prostředek a
zjistíte, které odpovědi jsou simulované.
SDK je knihovna používaná k vytváření serveru. Šablona prostředku definuje
adresy s proměnnou částí a validace kontroluje typy argumentů nástroje.
Události monitorování jsou zprávy, které program vysílá, aby zaznamenal, co se stalo.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) ukazuje registraci typovaného nástroje, validaci,
události monitorování a `test://{query}` šablonu prostředku. Jeho `demo-model`
dokončení a výsledky vyhledávání jsou simulované; nejsou potřeba přihlašovací údaje poskytovatele.
Možnosti dokončování nepředstavují skutečnou implementaci streamování ani generování
modelu.

## Instalace, sestavení a spuštění

V tomto adresáři spusťte:

```powershell
npm ci
npm run build
npm start
```

Server čeká na klienta přes standardní vstup/výstup (stdio). Používá
`serveStdio` ke spuštění aktuálního protokolu a odmítnutí starších navázání spojení.
Protokolové záznamy se zapisují na standardní chybový výstup (stderr), nikoli na standardní výstup (stdout),
, který přenáší zprávy protokolu.
Zastavíte ho stisknutím Ctrl+C. Chcete-li ho vyzkoušet bez nástroje Inspector, zastavte ho a spusťte
níže uvedené sdílené testy; ty spustí vlastní server.

## Otestujte obě implementace pro Node.js

Sdílená sada testů se nachází v souboru
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Nainstalujte také jeho závislost pro klienta:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Zjišťování umožňuje klientovi poznat, co server podporuje. Čtyři kontroly spustí
oba servery a pokrývají zjišťování, operace s nástrojem a prostředkem, neplatné modely
a nepodporované verze. Kontrolují také
výsledky a metadata mezipaměti: metadata mezipaměti popisují, zda lze výsledek
uložit a znovu použít.
Očekávejte čtyři úspěšné testy a žádná selhání. Pokud chybí nějaká závislost, ověřte,
že `npm ci` proběhlo úspěšně v obou adresářích. Pokud chybí sestavení, spusťte znovu
`npm run build` v tomto adresáři.

## Prohlédněte si zkompilovaný server

Nejprve postupujte podle pokynů pro [nastavení CLI nástroje Inspector](../../README.md#inspector-cli-setup) :

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Ukázka neobsahuje naslouchající HTTP server ani implementaci OAuth. OAuth je
framework pro udělování přístupu ke službám. Nevystavujte tento přenosový mechanismus podprocesu
jako vzdálenou službu bez ověřování.

## Ověřte a pokračujte

Najděte typovanou `completion` registraci v souboru [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Co vrací, aniž by kontaktoval model?

Server používá typovanou registraci nástrojů a ověřuje vstupy. Jeho výsledky dokončování
a prostředků jsou simulované; žádný poskytovatel není kontaktován. Vraťte se k
[praktickému cvičení lekce](../../README.md#exercise) nebo vyzkoušejte
[stránkování](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->