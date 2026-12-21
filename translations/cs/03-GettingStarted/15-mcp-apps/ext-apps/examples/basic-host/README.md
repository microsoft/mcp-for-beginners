# Příklad: Základní Hostitel

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lokální referenční hostitel, který se připojuje k aktuálním serverům MCP a vykresluje
uživatelská rozhraní nástrojů v sandboxu iframe s odděleným původem. Nejde o produkční
bezpečnostní hranici pro libovolné nedůvěryhodné aplikace.

Tento základní hostitel může být také použit k testování MCP aplikací během lokálního vývoje.

## Co se naučíte

Připojte hostitele k lokálnímu aplikačnímu serveru a prozkoumejte, jak vykresluje uživatelské rozhraní nástroje.

## Předpoklady

Použijte Node.js 26.14.0 LTS a prohlížeč. Začněte úplným klonem repozitáře a
projděte si [lekci MCP Apps](../../../README.md).

## Klíčové soubory

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - Hostitel Reactu
  pro výběr nástrojů, parametry a správu iframe.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Vnější
  proxy iframe s validací a obousměrným předáváním zpráv.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Připojení k serveru,
  volání nástrojů a nastavení AppBridge.

## Začínáme

Spusťte `npm test` pro regresní kontrolu motivu pomocí Vitest 4 a
`npm run build` pro kontrolu typů a sestavení obou hostitelských stránek.
Nejprve sestavte a spusťte [server aplikace](../../../code/typescript/README.md).
Poté z tohoto adresáře spusťte hostitele:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Ve výchozím nastavení se hostitel připojuje k `http://127.0.0.1:3001/mcp` pomocí připnutého
`2026-07-28` vyhledávání, bez SSE nebo staršího záložního mechanismu. Oba porty hostitele
8080 a 8081 musí být volné. Servery naslouchají pouze na `127.0.0.1` a odmítají
neuvedené hodnoty Hosts a Origins. Různé koncové body MCP nakonfigurujte pomocí JSON
pole v `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

V prohlížeči vyberte server a `get-time` nástroj, poté vyberte **Zavolat
nástroj**. Zkontrolujte vrácené časové razítko a vykreslené rozhraní; časové razítko
se liší.

## Architektura

Tento příklad používá k izolaci uživatelského rozhraní vzor sandboxu s dvojitým iframe:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Proč dva iframy?**

- Vnější iframe běží na samostatném originu (port 8081), čímž brání přímému
  přístupu k hostiteli.
- Vnitřní iframe přijímá HTML prostřednictvím `srcdoc` a jeho chování je omezeno pomocí sandbox
  atributů.
- Zprávy procházejí přes vnější iframe, který je ověřuje a předává dál.

Oddělení původů a omezení sandboxu snižují přístup k DOM hostitele.
Před důvěřováním obsahu externí aplikace zkontrolujte validaci zpráv, CSP, povolené domény zdrojů, autorizaci
a konfiguraci nasazení.

## Řešení problémů

Pokud se hostitel nemůže připojit, zkontrolujte, zda aplikační server běží na
`http://127.0.0.1:3001/mcp` a zda jsou porty 8080 a 8081 volné.
Pokud se rozhraní nezobrazí, zkontrolujte výsledek nástroje a znovu sestavte uživatelské rozhraní aplikačního
serveru.

## Ověřte si, jak látce rozumíte

Nahrazují omezení iframe kontrolu bezpečnostních opatření aplikace? Ne.
Zkontrolujte také validaci zpráv, oprávnění a nastavení nasazení.

## Shrnutí

Hostitel se připojí k serveru MCP a vykreslí jeho propojený zdroj aplikace.

## Co dál

Vraťte se k [lekci MCP Apps](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->