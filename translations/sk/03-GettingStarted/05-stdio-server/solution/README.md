# Riešenia serverov MCP stdio

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Po [lekcii stdio](../README.md), vyberte si riešenie. Každá príručka vysvetľuje
jej predpoklady týkajúce sa runtime prostredia a spôsob spustenia. Stdio (štandardný vstup a výstup)
spája klienta s lokálnym procesom. Pre samostatne
hostovaný server použite Streamable HTTP; zastaraný protokol HTTP+SSE sa neodporúča.

Vyberte runtime:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Riešenia demonštrujú nástroje cez stdio. Stdio nevyžaduje lokálny HTTP poslucháč,
no nenahrádza bezpečnú implementáciu nástrojov ani autorizáciu. Postupujte podľa
pokynov v príručke pre klienta, ktorý podporuje cieľový protokol.

## Čo ďalej

Pokračujte témou [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->