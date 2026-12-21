# Rješenja MCP poslužitelja stdio

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Nakon [lekcije o stdio](../README.md), odaberite rješenje. Svaki vodič objašnjava
njegove preduvjete za izvođenje i kako ga pokrenuti. Stdio (standardni ulaz i izlaz)
povezuje klijenta s lokalnim procesom. Upotrijebite Streamable HTTP za zasebno
hostirani poslužitelj; zastarjeli HTTP+SSE više se ne preporučuje.

Odaberite izvršno okruženje:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Rješenja prikazuju alate putem stdio. Stdio ne zahtijeva lokalni HTTP osluškivač,
ali ne zamjenjuje sigurnu implementaciju alata ni autorizaciju. Slijedite upute svakog
vodiča za klijent koji podržava ciljni protokol.

## Što slijedi

Nastavite s [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->