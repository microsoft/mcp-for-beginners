# Politika brány v TypeScripte

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tento port [testovacieho príkladu v Pythone](../python/README.md) používa modulárny
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` a
`@modelcontextprotocol/server`). Obsahuje iba testy, bez návodu
Najprv si prečítajte [prehľad lekcie](../../README.md) .

## Požiadavky a nastavenie

Použite Node.js 26.14.0. V tomto adresári:

```powershell
npm ci
```

`npm ci` nainštaluje presné verzie uvedené v `package-lock.json`. Balíky SDK
sú pripnuté na verziu 2.4.0. Laboratórium tiež používa `jose` na podpisovanie a overovanie tokenov laboratória
a `zod` pre schémy vstupov nástrojov.

## Overenie

```powershell
npm test
npm run build
```

Očakávajte 27 úspešných testov: súhrn zobrazuje `tests 27`, `pass 27`, a
`fail 0`. `npm run build`
kontroluje typy zdrojových súborov a testov v prísnom režime a zapisuje `dist/`.

Testy fungujú offline. Počúva iba brána na porte loopback, ktorý vyberie
operačný systém. Brána volá server MCP a zástupnú implementáciu poskytovateľa
v tom istom procese, takže tento port nemá samostatný server ani poslucháč poskytovateľa.

| Skupina testov | Kritérium |
| --- | --- |
| „hlavičky smerovania sa musia zhodovať s telom“ | `Mcp-Method`, `Mcp-Name`, a verzia protokolu sa musí zhodovať s telom; `tools/list` bez `Mcp-Name` prejde. |
| „Mcp-Param-Region zodpovedá anotovanému argumentu regiónu“ | Klient SDK zrkadlí `Region`; neplatné anotácie a nezhody medzi hlavičkou/a telom sa odmietnu. |
| „autorizácia vychádza z tokenu, nikdy nie z hlavičiek“ | Chyby vydavateľa, publika a platnosti (401) sa odlišujú od chýb rozsahu oprávnení (403); identita sa určuje výhradne podľa tokenu. |
| „autorizácia s dodatočným overením“ | Výzva, súhlas, zjednotenie rozsahov oprávnení, jedno opakovanie, odmietnutie, obmedzený počet opakovaní a RFC 9207 `iss`. |
| „kontext sledovania W3C prechádza cez spojenie MCP“ | Rovnaké ID stopy, nové ID úsekov, zachované `tracestate`, a odstránené citlivé údaje v baggage. |
| „zahodená odpoveď sa zopakuje bez druhého vedľajšieho účinku“ | Nové ID požiadavky s rovnakým kľúčom operácie vytvorí jednu rezerváciu. |

V lekcii uvedená [Overenie správania](../../README.md#verify-the-behavior) tabuľka
priraďuje každému názvu testu jeho kritérium.

## Súbory

| Súbor | Obsah |
| --- | --- |
| `src/gateway.ts` | Brána politík, `startStack()`, a simulácia zahodených odpovedí. |
| `src/mcpParams.ts` | `x-mcp-header` skenovanie, `Mcp-Param-*` kódovanie a/validácia tela hlavičky. |
| `src/server.ts` | `McpServer` s `get_forecast` a `book_slot`, idempotentné `BookingStore`, a `ProviderStub`. |
| `src/client.ts` | `HostClient`: zrkadlenie hlavičiek, obmedzené dodatočné overenie, kontext sledovania a bezpečné opakovanie. |
| `src/tokens.ts` | Vydavateľ tokenov laboratória: tokeny HS256, hierarchia rozsahov oprávnení, súhlas a výmena kódu s `iss`. |
| `src/tracing.ts` | W3C `traceparent` spracovanie, filtrovanie údajov baggage a protokol úsekov v pamäti. |
| `test/gateway.test.ts` | 27 `node:test` testy spúšťané cez `tsx`. |

## Rozdiely oproti testovaciemu príkladu v Pythone

- TypeScript SDK 2.4.0 zaznamená upozornenie na neplatnú `x-mcp-header`
  anotáciu, no nástroj aj tak zaregistruje. Python vyvolá `InvalidSignature`.
  Preto `src/mcpParams.ts` skenuje anotácie samo a brána používa toto
  skenovanie.
- SDK interne kontroluje hlavičky smerovania, takže `src/gateway.ts` kontroluje
  `Mcp-Method`, `Mcp-Name`, ako aj samotnú verziu protokolu.
- Iba testy v Pythone pokrývajú kontrolu `resources/read` URI, `Origin`
  a odmietanie požiadaviek GET, ako aj ukážku dvojitej rezervácie s novým kľúčom. Brána v
  TypeScripte tiež odmieta `Origin` hlavičky a požiadavky, ktoré nie sú typu POST, ale
  žiadny test v TypeScripte tieto prípady neskúša.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->