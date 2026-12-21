# MCP stdio-kiszolgáló megoldások

Ez a lecke a [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

A [stdio-lecke](../README.md), válasszon egy megoldást. Minden útmutató ismerteti
a futtatókörnyezet előfeltételeit és a futtatás módját. A stdio ((szabványos bemenet és kimenet))
egy klienst kapcsol egy helyi folyamathoz. Külön
üzemeltetett kiszolgálóhoz használja a Streamable HTTP-t; az elavult HTTP+SSE nem ajánlott.

Válasszon futtatókörnyezetet:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

A megoldások eszközöket mutatnak be stdio-n keresztül. A stdio elkerüli a helyi HTTP-figyelő használatát,
de nem helyettesíti az eszközök biztonságos megvalósítását vagy az engedélyezést. Kövesse az egyes
útmutatók utasításait olyan kliens esetén, amely támogatja a célprotokollt.

## Mi következik

Folytassa a [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->