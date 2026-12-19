# Server stdio v TypeScriptu

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spusťte místní server MCP, který komunikuje prostřednictvím standardního vstupu a výstupu.
Hostitel spustí server jako podproces a vyměňuje si strukturované požadavky JSON-RPC
a odpovědi prostřednictvím těchto proudů.

## Co se naučíte

Vyhledávat nástroje a volat je pomocí přenosu stdio.

## Požadavky

Použijte Node.js 26.14.0 LTS a modulární SDK 2.4.0.
Tento příklad doprovází [lekci o stdio](../../README.md).

## Nastavení a spuštění

V tomto adresáři:

```sh
npm ci
npm run build
npm run inspector
```

V Inspectoru vyberte moderní éru protokolu. Pro kontrolu pouze pomocí CLI:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Seznam nástrojů obsahuje `add`, `multiply`, `get_greeting`, a `get_server_info`.
Například `add` s `a` nastaveným na `2` a `b` nastaveným na `3` vrátí
`2 + 3 = 5`.

Pokud váš registr balíčků nemůže najít Inspector 2.18.0, použijte
[pokyny k sestavení ze zdrojových kódů](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
jako alternativu pouze pro CLI.

Zavolejte `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, a `get_server_info()`.
`serveStdio(createServer)` zpracovává vyhledávání a moderní obálky požadavků
(informace doprovázející každý požadavek). SDK přidává do přenosu `resultType`
a pole mezipaměti, která popisují úplnost a opětovné použití odpovědí; volající ne
inicializují relaci MCP. Diagnostika při spuštění se zapisuje na stderr, nikdy ne na stdout.

`npm start` čeká na vstup JSON-RPC a neotevírá port HTTP. Hostitel
obvykle tento proces spouští sám. Použijte hostitele, který podporuje `2026-07-28`
vyhledávání, a připněte tuto verzi místo toho, abyste spoléhali na výchozí verzi SDK.

## Řešení potíží

Pokud Inspector nemůže spustit server, zkontrolujte, zda `npm ci` a `npm run build`
bylo v tomto adresáři dokončeno, a pak to zkuste znovu.

## Ověřte si, co jste se naučili

Otevírá `npm start` port HTTP? Ne. Server čeká na zprávy přes stdio.

## Shrnutí

Hostitel MCP spustí server jako podproces a vyměňuje si zprávy prostřednictvím stdio.

## Co dál

Pokračujte tématem [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->