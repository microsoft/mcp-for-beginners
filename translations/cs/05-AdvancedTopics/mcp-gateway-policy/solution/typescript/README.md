# Zásady gateway v TypeScriptu

> Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tento port [Python fixture](../python/README.md) využívá modulární
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` a
`@modelcontextprotocol/server`). Obsahuje pouze testy, bez průvodce
skript. Nejprve si přečtěte [přehled lekce](../../README.md) jako první.

## Předpoklady a nastavení

Použijte Node.js 26.14.0. V tomto adresáři:

```powershell
npm ci
```

`npm ci` nainstaluje přesné verze uvedené v `package-lock.json`. Balíčky SDK
jsou připnuty na verzi 2.4.0. Laboratoř také používá `jose` k podepisování a ověřování tokenů laboratoře
a `zod` pro schémata vstupů nástrojů.

## Ověření

```powershell
npm test
npm run build
```

Očekávejte 27 úspěšných testů: souhrn zobrazuje `tests 27`, `pass 27`, a
`fail 0`. `npm run build`
kontroluje typy zdrojových souborů a testů v přísném režimu a zapisuje `dist/`.

Testy nevyžadují připojení k síti. Naslouchá pouze gateway na portu loopback, který vybere
operační systém. Gateway volá server MCP a stub poskytovatele
v rámci procesu, takže tento port nemá samostatný server ani naslouchajícího poskytovatele.

| Skupina testů | Kritérium |
| --- | --- |
| „směrovací hlavičky musí odpovídat tělu“ | `Mcp-Method`, `Mcp-Name`, a verze protokolu musí odpovídat tělu; `tools/list` bez `Mcp-Name` projde. |
| „Mcp-Param-Region zrcadlí anotovaný argument region“ | Klient SDK zrcadlí `Region`; neplatné anotace a nesoulad hlavičky/s tělem jsou odmítnuty. |
| „autorizace vychází z tokenu, nikdy z hlaviček“ | Selhání vydavatele, cílové skupiny a vypršení platnosti (401) jsou oddělena od selhání rozsahu oprávnění (403); identita se odvozuje pouze z tokenu. |
| „autorizace se zvýšenými oprávněními“ | Výzva, souhlas, sjednocení rozsahů oprávnění, jeden opakovaný pokus, odmítnutí, omezený počet opakovaných pokusů a RFC 9207 `iss`. |
| „kontext trasování W3C prochází přes spojení MCP“ | Stejné ID trasování, nová ID rozpětí, zachované `tracestate`a odstraněné citlivé baggage. |
| „zahozená odpověď se zopakuje bez druhého vedlejšího účinku“ | Nové ID požadavku se stejným klíčem operace vytvoří jednu rezervaci. |

Lekce obsahuje [Ověření chování](../../README.md#verify-the-behavior) tabulka
která přiřazuje každému názvu testu jeho kritérium.

## Soubory

| Soubor | Obsah |
| --- | --- |
| `src/gateway.ts` | Gateway se zásadami, `startStack()`a chyba zahozené odpovědi. |
| `src/mcpParams.ts` | `x-mcp-header` skenování, `Mcp-Param-*` kódování a validace hlaviček/a těla. |
| `src/server.ts` | `McpServer` s `get_forecast` a `book_slot`, idempotentní `BookingStore`a `ProviderStub`. |
| `src/client.ts` | `HostClient`: zrcadlení hlaviček, omezený počet kroků se zvýšenými oprávněními, kontext trasování a bezpečné opakování požadavků. |
| `src/tokens.ts` | Vydavatel tokenů v laboratoři: tokeny HS256, hierarchie rozsahů oprávnění, souhlas a výměna kódu pomocí `iss`. |
| `src/tracing.ts` | W3C `traceparent` analýza, filtrování baggage a protokol rozpětí v paměti. |
| `test/gateway.test.ts` | 27 `node:test` testy se spouštějí přes `tsx`. |

## Rozdíly oproti Python fixture

- TypeScript SDK 2.4.0 zaznamená varování při neplatné `x-mcp-header`
  anotaci a přesto zaregistruje nástroj. Python vyvolá `InvalidSignature`.
  Proto `src/mcpParams.ts` skenuje anotace samo a gateway toto
  skenování používá.
- SDK provádí kontroly směrovacích hlaviček interně, takže `src/gateway.ts` kontroluje
  `Mcp-Method`, `Mcp-Name`a také samotnou verzi protokolu.
- Pouze testy v Pythonu pokrývají `resources/read` kontrolu URI, `Origin`
  odmítnutí metod HEAD a GET a demonstraci dvojité rezervace s novým klíčem. Brána
  v TypeScriptu také odmítá `Origin` hlavičky a požadavky, které nepoužívají metodu POST, ale
  žádný test v TypeScriptu tyto cesty neprocvičuje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->