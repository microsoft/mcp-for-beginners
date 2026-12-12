# Zásady brány v TypeScripte

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Port [testovacieho prostredia Pythonu](../python/README.md) používa modulárny
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` a
`@modelcontextprotocol/server`). Obsahuje iba testy, bez podrobného návodu
skript. Najprv si prečítajte [prehľad lekcie](../../README.md) .

## Predpoklady a nastavenie

Použite Node.js 26.14.0. V tomto adresári:

```powershell
npm ci
```

`npm ci` nainštaluje presné verzie `package-lock.json`. Balíky SDK
sú pripnuté na verziu 2.4.0. Laboratórium tiež používa `jose` na podpisovanie a overovanie tokenov laboratória
a `zod` pre schémy vstupov nástrojov.

## Overenie

```powershell
npm test
npm run build
```

Očakáva sa 27 úspešných testov: súhrn zobrazuje `tests 27`, `pass 27`a
`fail 0`. `npm run build`
kontroluje typy zdrojových súborov aj testov v prísnom režime a zapisuje `dist/`.

Testy prebiehajú offline. Iba brána počúva na porte loopback, ktorý vyberá
operačný systém. Brána volá server MCP a testovací poskytovateľ
v tom istom procese, takže tento port nemá samostatný server ani poslucháč poskytovateľa.

| Skupina testov | Kritérium |
| --- | --- |
| „hlavičky smerovania sa musia zhodovať s telom“ | `Mcp-Method`, `Mcp-Name`, a verzia protokolu musí zodpovedať telu; `tools/list` bez `Mcp-Name` prejde. |
| „Mcp-Param-Region zodpovedá anotovanému argumentu regiónu“ | Klient SDK zrkadlí `Region`; neplatné anotácie a nesúlad/tela hlavičky sa odmietajú. |
| „autorizácia vychádza z tokenu, nikdy nie z hlavičiek“ | Zlyhania vydavateľa, publika a platnosti (401) sa odlišujú od zlyhaní rozsahu oprávnení (403); identita sa určuje výlučne podľa tokenu. |
| „autorizácia so zvýšenou úrovňou oprávnení“ | Výzva, súhlas, zjednotenie rozsahov oprávnení, jeden opakovaný pokus, odmietnutie, obmedzený počet opakovaných pokusov a RFC 9207 `iss`. |
| „kontext trasovania W3C prechádza cez spojenie MCP“ | Rovnaké ID stopy, nové ID spanov, zachované `tracestate`a odstránené citlivé údaje v baggage. |
| „zahodená odpoveď sa zopakuje bez druhého vedľajšieho účinku“ | Nové ID požiadavky s rovnakým kľúčom operácie vytvorí jednu rezerváciu. |

Tabuľka lekcie [Overenie správania](../../README.md#verify-the-behavior) mapuje
každý názov testu na príslušné kritérium.

## Súbory

| Súbor | Obsah |
| --- | --- |
| `src/gateway.ts` | Brána so zásadami, `startStack()`, a chyba so zahodenou odpoveďou. |
| `src/mcpParams.ts` | `x-mcp-header` skenovanie, `Mcp-Param-*` kódovanie a validáciu hlavičiek/a tiel. |
| `src/server.ts` | `McpServer` s `get_forecast` a `book_slot`, idempotentný `BookingStore`a `ProviderStub`. |
| `src/client.ts` | `HostClient`: zrkadlenie hlavičiek, obmedzené zvýšenie oprávnení, kontext trasovania a bezpečné opakovanie pokusov. |
| `src/tokens.ts` | Vydavateľ tokenov laboratória: tokeny HS256, hierarchia rozsahov oprávnení, súhlas a výmena kódu s `iss`. |
| `src/tracing.ts` | W3C `traceparent` parsovanie, filtrovanie baggage a protokol spanov v pamäti. |
| `test/gateway.test.ts` | 27 `node:test` testy sa spúšťajú cez `tsx`. |

## Rozdiely oproti testovaciemu prostrediu Pythonu

- TypeScript SDK 2.4.0 zaznamená upozornenie na neplatnú `x-mcp-header`
  anotáciu, ale aj tak zaregistruje nástroj. Python vyvolá `InvalidSignature`.
  Preto `src/mcpParams.ts` skenuje anotácie samo a brána používa toto
  skenovanie.
- SDK ponecháva kontroly hlavičiek smerovania interne, preto `src/gateway.ts` kontroluje
  `Mcp-Method`, `Mcp-Name`, ako aj samotnú verziu protokolu.
- Iba testy Pythonu pokrývajú `resources/read` kontrolu URI, `Origin`
  odmietanie požiadaviek a GET a ukážku dvojitej rezervácie s novým kľúčom. Brána
  Brána TypeScriptu tiež odmieta `Origin` hlavičky a požiadavky iné ako POST, ale
  žiadny test TypeScriptu tieto prípady netestuje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->