# Politika prehoda v TypeScriptu

> Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ta predelava [testne priprave v Pythonu](../python/README.md) uporablja modularni
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` in
`@modelcontextprotocol/server`). Vsebuje samo teste, brez vodnika po korakih
skripta. Preberite [pregled lekcije](../../README.md) najprej.

## Predpogoji in nastavitev

Uporabite Node.js 26.14.0. V tem imeniku:

```powershell
npm ci
```

`npm ci` namesti natančno določene različice v `package-lock.json`. Paketi SDK
so pripeti na različico 2.4.0. Laboratorijska vaja uporablja tudi `jose` za podpisovanje in preverjanje žetonov za laboratorijsko vajo
in `zod` za sheme vhodov orodij.

## Preverjanje

```powershell
npm test
npm run build
```

Pričakujte 27 uspešno opravljenih testov: povzetek prikazuje `tests 27`, `pass 27`, in
`fail 0`. `npm run build`
preveri vrste izvorne kode in testov v strogem načinu ter zapiše `dist/`.

Testi ne potrebujejo omrežne povezave. Na povratnih vratih posluša samo prehod, vrata pa izbere
operacijski sistem. Prehod kliče strežnik MCP in nadomestni ponudnik
znotraj procesa, zato ta vrata nimajo ločenega poslušalnika strežnika ali ponudnika.

| Skupina testov | Merilo |
| --- | --- |
| »glave za usmerjanje se morajo ujemati s telesom« | `Mcp-Method`, `Mcp-Name`, različica protokola pa se mora ujemati s telesom; `tools/list` brez `Mcp-Name` uspešno opravi. |
| »Mcp-Param-Region odraža označeni argument regije« | Odjemalec SDK odraža `Region`; neveljavne oznake in neujemanje med glavo/in telesom se zavrnejo. |
| »avtorizacija izhaja iz žetona, nikoli iz glav« | Napake izdajatelja, občinstva in poteka veljavnosti (401) so ločene od napak obsega dovoljenj (403); identiteta izhaja samo iz žetona. |
| »avtorizacija z dodatnim korakom« | Izziv, soglasje, združitev obsegov dovoljenj, en ponovni poskus, zavrnitev, omejeno število ponovnih poskusov in RFC 9207 `iss`. |
| »kontekst sledenja W3C prečka povezavo MCP« | Isti ID sledenja, novi ID-ji razponov, ohranjeno `tracestate`, občutljiva prtljaga pa je odstranjena. |
| »zavrnjeni odgovor se znova poskusi brez drugega stranskega učinka« | Nov ID zahteve z istim ključem operacije ustvari eno rezervacijo. |

Lekcijska [Preverjanje delovanja](../../README.md#verify-the-behavior) tabela
povezuje vsako ime testa z njegovim merilom.

## Datoteke

| Datoteka | Vsebina |
| --- | --- |
| `src/gateway.ts` | Prehod za pravilnike, `startStack()`, in napaka zaradi zavrženega odgovora. |
| `src/mcpParams.ts` | `x-mcp-header` pregledovanje, `Mcp-Param-*` kodiranje in preverjanje/telesa. |
| `src/server.ts` | `McpServer` z `get_forecast` in `book_slot`, idempotentni `BookingStore`, in `ProviderStub`. |
| `src/client.ts` | `HostClient`: zrcaljenje glav, omejen dodatni korak, kontekst sledenja in varni ponovni poskusi. |
| `src/tokens.ts` | Izdajatelj laboratorijske vaje: žetoni HS256, hierarhija obsegov dovoljenj, soglasje in izmenjava kode z `iss`. |
| `src/tracing.ts` | W3C `traceparent` razčlenjevanje, filtriranje prtljage in dnevnik razponov v pomnilniku. |
| `test/gateway.test.ts` | 27 `node:test` se testi izvajajo prek `tsx`. |

## Razlike v primerjavi s testno pripravo Python

- TypeScript SDK 2.4.0 zabeleži opozorilo za neveljavno `x-mcp-header`
  oznako in kljub temu registrira orodje. Python sproži izjemo `InvalidSignature`.
  Zato `src/mcpParams.ts` sam pregleda oznake, prehod pa uporabi to
  pregledovanje.
- SDK interno izvaja preverjanja glav za usmerjanje, zato `src/gateway.ts` preveri
  `Mcp-Method`, `Mcp-Name`, pa tudi samo različico protokola.
- Samo testi Python preverjajo `resources/read` preverjanje URI-ja, `Origin`
  zavrnitve zahtev GET in prikaz dvojne rezervacije z novim ključem. Prehod v
  TypeScriptu zavrne tudi `Origin` glave in zahteve, ki niso POST, vendar
  noben test v TypeScriptu ne preverja teh poti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->