# Soluții pentru servere MCP stdio

Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

După [lecția despre stdio](../README.md), alegeți o soluție. Fiecare ghid explică
cerințele preliminare ale mediului de execuție și cum să îl rulați. Stdio (intrarea și ieșirea standard)
conectează un client la un proces local. Folosiți Streamable HTTP pentru un server găzduit separat; HTTP+SSE, varianta veche,
este depreciat.

Alegeți un mediu de execuție:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Soluțiile demonstrează utilizarea instrumentelor prin stdio. Stdio evită un ascultător HTTP local
dar nu înlocuiește implementarea sigură a instrumentelor sau autorizarea. Urmați
instrucțiunile fiecărui ghid pentru un client care acceptă protocolul vizat.

## Ce urmează

Continuați cu [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->