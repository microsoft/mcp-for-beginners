# Server TypeScriptu pre stdio

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite lokálny server MCP, ktorý komunikuje cez štandardný vstup a výstup.
Hostiteľ spustí server ako podproces a vymieňa si štruktúrované požiadavky JSON-RPC
a odpovede prostredníctvom týchto streamov.

## Čo sa naučíte

Objavovať a volať nástroje pomocou prenosu stdio.

## Predpoklady

Použite Node.js 26.14.0 LTS a modulárne SDK 2.4.0.
Táto ukážka sprevádza [lekciu o stdio](../../README.md).

## Nastavenie a spustenie

V tomto adresári:

```sh
npm ci
npm run build
npm run inspector
```

V Inspectore vyberte modernú éru protokolu. Ak chcete kontrolu iba cez CLI:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Zoznam nástrojov obsahuje `add`, `multiply`, `get_greeting`, a `get_server_info`.
Napríklad, `add` s `a` nastaveným na `2` a `b` nastaveným na `3` vráti
`2 + 3 = 5`.

Ak sa vo vašom registri balíkov nedá nájsť Inspector 2.18.0, použite
[pokyny na zostavenie zo zdrojového kódu](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ako alternatívu určenú iba pre CLI.

Zavolajte `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, a `get_server_info()`.
`serveStdio(createServer)` zabezpečuje zisťovanie a moderné obálky požiadaviek
(informácie sprevádzajúce každú požiadavku). SDK pridáva do prenosového formátu `resultType`
a do vyrovnávacej pamäte polia opisujúce úplnosť a opätovné použitie odpovede; volajúci neinicializujú
reláciu MCP. Diagnostické správy pri spustení smerujú na stderr, nikdy nie na stdout.

`npm start` čaká na vstup JSON-RPC a neotvára port HTTP. Hostiteľ
zvyčajne spúšťa tento proces sám. Použite hostiteľa, ktorý podporuje `2026-07-28`
zisťovanie, a pripnite túto verziu namiesto predpokladu, že sa použije predvolená verzia SDK.

## Riešenie problémov

Ak Inspector nedokáže spustiť server, skontrolujte, či sa `npm ci` a `npm run build`
v tomto adresári dokončili, a až potom to skúste znova.

## Overte si, čo ste sa naučili

Otvára `npm start` port HTTP? Nie. Server čaká na správy cez stdio.

## Zhrnutie

Hostiteľ MCP spustí server ako podproces a vymieňa si správy cez stdio.

## Čo ďalej

Pokračujte témou [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->