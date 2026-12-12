# Riešenia serverov MCP stdio

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Po [lekcii o stdio](../README.md), vyberte riešenie. Každá príručka vysvetľuje
jej požiadavky na behové prostredie a spôsob spustenia. Stdio (štandardný vstup a výstup)
spája klienta s lokálnym procesom. Streamable HTTP použite pre samostatne
hostovaný server; starší HTTP+SSE je zastaraný.

Vyberte si behové prostredie:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Riešenia ukazujú používanie nástrojov cez stdio. Stdio nevyžaduje lokálny HTTP listener,
ale nenahrádza bezpečnú implementáciu nástrojov ani autorizáciu. Postupujte podľa pokynov každej
príručky pre klienta, ktorý podporuje cieľový protokol.

## Čo ďalej

Pokračujte témou [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->