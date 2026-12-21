# Rešitve za strežnike MCP stdio

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Po [lekciji o stdio](../README.md), izberite rešitev. Vsak vodnik pojasnjuje
predpogoje za izvajalno okolje in način zagona. Stdio (standardnemu vhodu in izhodu)
poveže odjemalca z lokalnim procesom. Za ločeno
gostovani strežnik uporabite Streamable HTTP; zastareli HTTP+SSE je opuščen.

Izberite izvajalno okolje:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Rešitve prikazujejo orodja prek stdio. Stdio se izogne lokalnemu poslušalniku HTTP,
vendar ne nadomesti varne implementacije orodij ali avtorizacije. Upoštevajte
navodila posameznega vodnika za odjemalca, ki podpira ciljni protokol.

## Kaj sledi

Nadaljujte z [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->