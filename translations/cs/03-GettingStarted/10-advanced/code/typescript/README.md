# Obslužné rutiny nástrojů na nízké úrovni

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spusťte místní server s typovaným registrem nástrojů a obslužnými rutinami požadavků na nízké úrovni.

## Co se naučíte

Vypsat nástroje a ověřit jejich argumenty před zavoláním obslužné rutiny.

## Předpoklady

Použijte Node.js 26.14.0 LTS a modulární SDK 2.4.0. Tento příklad obsahuje typovaný
registr nástrojů a instaluje obslužné rutiny metod řetězců na nízké úrovni pro `tools/list`
a `tools/call` až po `McpServer.server`. Zod ověřuje argumenty před tím, než
se spustí zpětná volání; SDK přidává moderní obálku požadavku a odpovědi.
Než budete pokračovat, projděte si [pokročilou lekci o serveru](../../README.md) .

## Instalace, sestavení a spuštění

V tomto adresáři spusťte:

```sh
npm ci
npm run build
npm start
```

Server zapisuje diagnostické zprávy při spuštění na stderr a čeká na JSON-RPC na
stdin. To, že na stdout nic nevypisuje, neznamená chybu. Zastavte ho pomocí **Ctrl+C**.

## Testování

```sh
npm test
```

Test sestaví ukázku, ověří aritmetická zpětná volání a schémata JSON
a zavolá oba nástroje prostřednictvím oficiálního klienta SDK připnutého na verzi `2026-07-28`.

Pomocí Inspectoru 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Seznam obsahuje `add` a `subtract`, přičemž každý vyžaduje číselné hodnoty `a` a `b`.
Volání vrátí textový výsledek obsahující odpověď zpětného volání `3`.
Výsledek nástroje obsahuje také zadané argumenty; při zkoušení příkladu používejte
necitelné hodnoty.

Použijte `--tool-name add2` k vyzkoušení neznámého nástroje nebo `--tool-arg a=1 c=2`
k vynechání povinných `b`. Inspector může neznámé názvy odmítnout ještě před předáním požadavku;
přímé volání dosáhne výsledku serveru `isError: true` . Neplatné
argumenty vrátí chybu nástroje s diagnostickou zprávou Zod, nikoli úspěšný
aritmetický výsledek.

Informace o [sdílené sadě testů protokolu](../../../tests/javascript/README.md) a
kontroly surových dat na drátě a záložní postup Inspectoru z oficiálního zdroje pro případ, že registr
neobsahuje připnuté vydání.

## Řešení potíží

Pokud příkaz nemůže najít sestavený soubor nebo balíček, spusťte `npm ci` a
`npm run build` v tomto adresáři a zkuste to znovu.

## Ověřte si, co jste se naučili

Co se stane, když volající vynechá povinný argument? Validátor ohlásí
chybu nástroje namísto vrácení aritmetického výsledku.

## Shrnutí

Registr popisuje nástroje a ověřuje jejich argumenty před předáním požadavku.

## Co dál

Vraťte se k [pokročilé lekci o serveru](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->