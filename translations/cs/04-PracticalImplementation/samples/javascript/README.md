# Praktický server v JavaScriptu

Tato lekce vychází ze specifikace [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použijte Node.js `26.14.0`, `@modelcontextprotocol/server` a testovacího klienta `2.4.0`,
a Zod `4.6.7`. Jde o jednu z možností v
[praktické lekci implementace](../../README.md), která zabere přibližně 60–120
minut bez započítání instalace a stahování. Znáte základy JavaScriptu a nástroje MCP.
Spustíte server, vyzkoušíte nástroj a prostředek a zjistíte, které
odpovědi jsou simulované.
SDK je knihovna používaná k vytváření serveru. Šablona prostředku definuje
adresy s proměnnou částí; validace schématu kontroluje, zda mají argumenty nástroje
očekávaný tvar. Monitorovací událost je zpráva, kterou program vyšle, aby
zaznamenal, co se stalo.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) předvádí nástroj pro doplňování, šablonovaný
`search://{query}` prostředek, validaci schématu a místní monitorovací události.
Identifikátor modelu je `demo-model`: odpovědi, počty tokenů a prodlevy jsou
simulované. Není kontaktován žádný poskytovatel AI ani vyhledávání a nejde o příklad generování
textu po částech. Tokeny jsou části textu, které model používá; počty tokenů v tomto příkladu jsou
simulované, nejde o měření využití modelu.

## Nainstalujte a spusťte

V tomto adresáři:

```powershell
npm ci
npm start
```

Server čeká na klienta přes standardní vstup/výstup (stdio). Nezadávejte do něj
příkazy shellu. Protokoly se zapisují na standardní chybový výstup (stderr); standardní výstup
(stdout) je vyhrazen pro zprávy MCP.
Server zastavíte stisknutím Ctrl+C. Chcete-li ho vyzkoušet bez Inspectoru, zastavte ho
a spusťte níže uvedenou sdílenou testovací sadu; ta spustí vlastní server.

Implementace používá metody SDK `registerTool` a `registerResource`
metody. `serveStdio` zahajuje komunikaci pomocí aktuálního protokolu a
odmítá navázání starších připojení. Samotný seznam podporovaných verzí
neurčuje způsob odesílání zpráv.

## Spuštění sdílených testů protokolu

Testovací sada spustí tento server i sestavenou variantu v TypeScriptu:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Zjišťování umožňuje klientovi zjistit, co server podporuje. Čtyři testy
ověřují skutečné zjišťování, nástroj pro doplňování, neplatný vstup modelu,
šablony prostředků a jejich načítání, konzistentní výpis nástrojů, metadata požadavků a
mezipaměti, nepodporované verze a absenci starších handshaků. Metadata mezipaměti
popisují, zda lze výsledek uložit a znovu použít.
Používají skutečné oficiální SDK a nezpracované zprávy stdio, nikoli simulovaný protokol.
Očekávejte čtyři úspěšné testy a žádná selhání. Pokud `npm ci` selže, zkontrolujte
verzi Node.js a připojení k registru balíčků. Pokud testovací sada nenajde sestavení
v TypeScriptu, před spuštěním zopakujte kroky instalace a sestavení `npm test`.

## Prověřte server

Nejprve postupujte podle pokynů pro [nastavení Inspector CLI](../../README.md#inspector-cli-setup) .
V tomto adresáři:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Příkazy Inspectoru spouštěné ad hoc jinak standardně používají protokol ze starší éry.
Tento příklad nemá vzdálený naslouchající server ani implementaci OAuth. OAuth je
rámec pro udělování přístupu ke službám; zde hranici důvěry tvoří
místní proces, který server spouští.

## Ověřte a pokračujte

Najděte `completion` registraci v souboru [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Co
vrací, aniž by kontaktoval model?

Server ověřuje vstupy nástrojů a poskytuje šablonu prostředku; odpovědi nástrojů pro doplňování
i vyhledávání jsou simulované. Vraťte se ke cvičení
[v lekci](../../README.md#exercise) nebo vyzkoušejte
[stránkování](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->