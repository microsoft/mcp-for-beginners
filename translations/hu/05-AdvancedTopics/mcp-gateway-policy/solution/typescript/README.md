# Átjáróházirend TypeScriptben

> Ez a lecke a következőre irányul: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

A [Python-fixture](../python/README.md) moduláris
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` és
`@modelcontextprotocol/server`). Csak teszteket tartalmaz, útmutató
szkript nélkül. Először olvasd el a [lecke áttekintését](../../README.md) .

## Előfeltételek és beállítás

Használd a Node.js 26.14.0 verzióját. Ebben a könyvtárban:

```powershell
npm ci
```

`npm ci` telepíti a pontos verziókat a `package-lock.json`fájlban. Az SDK-csomagok
2.4.0 verzióra vannak rögzítve. A labor a következőt is használja: `jose` labor-tokenek aláírásához és ellenőrzéséhez
valamint `zod` az eszköz bemeneti sémáihoz.

## Ellenőrzés

```powershell
npm test
npm run build
```

Várhatóan 27 teszt sikeres: az összefoglalóban ez látható: `tests 27`, `pass 27`, és
`fail 0`. `npm run build`
szigorú módban ellenőrzi a forrásokat és a teszteket, majd kiírja a `dist/`.

A tesztek offline futnak. Csak az átjáró figyel egy loopback porton, amelyet az
operációs rendszer választ ki. Az átjáró folyamaton belül hívja meg az MCP-kiszolgálót és a szolgáltató
helyettesítőjét, így ezen a porton nincs külön kiszolgáló vagy szolgáltató figyelőfolyamat.

| Tesztcsoport | Kritérium |
| --- | --- |
| „az útválasztási fejléceknek egyezniük kell a törzzsel” | `Mcp-Method`, `Mcp-Name`, és a protokollverziónak is egyeznie kell a törzzsel; `tools/list` nélkül `Mcp-Name` sikeres. |
| „az Mcp-Param-Region a megjegyzéssel ellátott régióargumentumot tükrözi” | Az SDK-kliens tükrözi a `Region`; az érvénytelen megjegyzéseket és a fejléc/és a törzs közötti eltéréseket elutasítja. |
| „a hitelesítés a tokenből származik, soha nem a fejlécekből” | A kibocsátóval, a célközönséggel és a lejárattal kapcsolatos hibák (401) elkülönülnek a hatókörrel kapcsolatos hibáktól (403); az identitás kizárólag a tokenből származik. |
| „megerősített hitelesítés” | Kihívás, hozzájárulás, hatókörök egyesítése, egy újrapróbálkozás, elutasítás, korlátozott számú újrapróbálkozás és az RFC 9207 `iss`. |
| „a W3C trace context áthalad az MCP-ugráson” | Azonos trace ID, új span ID-k, megőrzött `tracestate`és eldobott bizalmas baggage. |
| „az eldobott választ újrapróbáljuk második mellékhatás nélkül” | Azonos műveleti kulccsal küldött új kérés egyetlen foglalást eredményez. |

A lecke [Viselkedés ellenőrzése](../../README.md#verify-the-behavior) táblázata
minden teszt nevét a hozzá tartozó kritériumhoz rendeli.

## Fájlok

| Fájl | Tartalma |
| --- | --- |
| `src/gateway.ts` | Az irányelveket kezelő átjáró, `startStack()`és az eldobott válasz hibája. |
| `src/mcpParams.ts` | `x-mcp-header` feldolgozás, `Mcp-Param-*` kódolás és fejléc/törzsének ellenőrzése. |
| `src/server.ts` | `McpServer` valamint `get_forecast` és `book_slot`az idempotens `BookingStore`és `ProviderStub`. |
| `src/client.ts` | `HostClient`: fejléc-tükrözés, korlátozott megerősített hitelesítés, trace context és biztonságos újrapróbálkozások. |
| `src/tokens.ts` | A labor kibocsátója: HS256-tokenek, hatóköri hierarchia, hozzájárulás és kódcsere a következővel: `iss`. |
| `src/tracing.ts` | W3C `traceparent` feldolgozás, baggage-szűrés és memóriabeli span-napló. |
| `test/gateway.test.ts` | 27 `node:test` a tesztek ezen keresztül futnak: `tsx`. |

## Eltérések a Python-fixture-től

- A TypeScript SDK 2.4.0 figyelmeztetést naplóz egy érvénytelen `x-mcp-header`
  megjegyzés esetén, és ennek ellenére regisztrálja az eszközt. A Python kivételt dob. `InvalidSignature`.
  Ezért `src/mcpParams.ts` maga dolgozza fel a megjegyzéseket, az átjáró pedig ezt a
  feldolgozást használja.
- Az SDK belsőleg kezeli az útválasztási fejlécek ellenőrzését, ezért `src/gateway.ts` maga ellenőrzi
  `Mcp-Method`, `Mcp-Name`és magát a protokollverziót.
- Csak a Python-tesztek fedik le az `resources/read` URI-ellenőrzést, a `Origin`
  valamint a GET-kérések elutasítását és az új kulccsal végzett dupla foglalási bemutatót. A
  TypeScript-átjáró szintén elutasítja a `Origin` fejléceket és a nem POST-kéréseket, de
  ezeket az eseteket egyetlen TypeScript-teszt sem ellenőrzi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->