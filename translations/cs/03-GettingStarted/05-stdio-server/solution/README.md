# Řešení MCP serverů používajících stdio

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Po [lekci o stdio](../README.md), vyberte řešení. Každý průvodce vysvětluje
požadavky na běhové prostředí a způsob spuštění. Stdio (standardní vstup a výstup)
propojuje klienta s místním procesem. Použijte Streamable HTTP pro samostatně
hostovaný server; zastaralé HTTP+SSE se již nedoporučuje.

Vyberte běhové prostředí:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Řešení ukazují nástroje používající stdio. Stdio nevyžaduje místní naslouchající HTTP server,
ale nenahrazuje bezpečnou implementaci nástrojů ani autorizaci. Řiďte se pokyny v každém
průvodci pro klienta, který podporuje cílový protokol.

## Co dál

Pokračujte k [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->